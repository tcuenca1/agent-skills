#!/usr/bin/env python3
"""Arma el video final de una exposicion grupal a partir de un config.json.

Uso:
  python build.py --config config.json [--carpeta DIR_CLIPS] [--transcripcion t.json]
                  [--salida video.mp4] [--dry]

--dry solo calcula la linea de tiempo, imprime los cambios respecto al guion y
escribe el .srt (no genera video).
Requisitos: ffmpeg/ffprobe en el PATH, Python 3.9+, pillow, numpy.
"""
import argparse, difflib, json, math, os, re, subprocess, sys, tempfile, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gfx import *  # noqa: F401,F403

T = 0.6                  # duracion de cada transicion
PIN = POUT = 0.6         # colchon congelado antes/despues de cada clip (la transicion cae ahi)
CARD_IN, CARD_OUT = 4.6, 4.2
SR = 48000


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:]); sys.exit(1)
    return r.stdout


def duration(path):
    return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).strip())


# ---------------- subtitulos: guion corregido con lo que se dijo ----------------
def merge(script, ws, protected, fixes):
    """alinea el guion con la transcripcion. Devuelve (tokens, t0s, t1s, cambios)."""
    st = script.split(); ns = [norm(x) for x in st]; nw = [w[0] for w in ws]
    sm = difflib.SequenceMatcher(None, ns, nw, autojunk=False)
    toks, t0s, t1s, changes = [], [], [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':                         # igual: palabra del guion (con su tilde y puntuacion)
            for k in range(i2 - i1):
                toks.append(st[i1 + k]); t0s.append(ws[j1 + k][1]); t1s.append(ws[j1 + k][2])
        else:                                     # distinto: lo que de verdad se dijo
            spoken = [ws[j][3] for j in range(j1, j2)]
            changes.append((' '.join(st[i1:i2]) or '(nada)', ' '.join(spoken) or '(omitido)'))
            for j in range(j1, j2):
                w = ws[j][3]
                if j == j2 - 1 and i2 > i1 and re.search(r'[.?:;,]$', st[i2 - 1]) and not re.search(r'[.?:;,]$', w):
                    w += st[i2 - 1][-1]           # conserva la puntuacion del guion
                toks.append(w); t0s.append(ws[j][1]); t1s.append(ws[j][2])
    for i in range(len(toks)):                    # mayuscula despues de punto
        if i == 0 or re.search(r'[.?]$', toks[i - 1]):
            toks[i] = toks[i] if toks[i].startswith('¿') else toks[i][0].upper() + toks[i][1:]
    for i in range(1, len(toks)):                 # minuscula en medio de la frase (salvo nombres propios)
        tk = toks[i]
        if (not re.search(r'[.?]$', toks[i - 1]) and norm(tk) not in protected
                and tk[:1].isupper() and tk[1:].islower()):
            toks[i] = tk.lower()
    for fx in fixes:                              # correcciones manuales (misma cantidad de palabras)
        de, a = fx['de'], fx['a']
        for i in range(len(toks) - len(de) + 1):
            if toks[i:i + len(de)] == de: toks[i:i + len(de)] = a
    return toks, t0s, t1s, changes


def chunks(toks):
    groups, cur = [], []
    for i, tk in enumerate(toks):
        cur.append(i)
        if re.search(r'[.?:;]$', tk) or (tk.endswith(',') and len(cur) >= 5):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    out = []
    for g in groups:
        n = len(g); k = math.ceil(n / 9); sz = math.ceil(n / k)
        for s in range(0, n, sz): out.append(g[s:s + sz])
    return out


def srt_ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace('.', ',')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--carpeta'); ap.add_argument('--transcripcion'); ap.add_argument('--salida')
    ap.add_argument('--tmp'); ap.add_argument('--dry', action='store_true')
    a = ap.parse_args()
    cfgdir = os.path.dirname(os.path.abspath(a.config))
    cfg = json.load(open(a.config, encoding='utf-8'))
    rel = lambda p: p if os.path.isabs(p) else os.path.join(cfgdir, p)
    UP = a.carpeta or rel(cfg.get('carpeta_clips', '.'))
    trfile = a.transcripcion or rel(cfg.get('transcripcion', os.path.join(UP, 'transcripcion.json')))
    final = a.salida or rel(cfg.get('salida', os.path.join(UP, 'Video_final.mp4')))
    TMP = a.tmp or tempfile.mkdtemp(prefix='expo_')
    os.makedirs(TMP, exist_ok=True); os.makedirs(os.path.dirname(os.path.abspath(final)), exist_ok=True)
    music = cfg.get('musica'); music = (music if os.path.isabs(music) else os.path.join(UP, music)) if music else None
    mhi, mlo = cfg.get('musica_volumen', [0.40, 0.10])

    E = cfg['expositores']; ORDER = [e['nombre'] for e in E]
    PE = {e['nombre']: e for e in E}
    for e in E: e['_color'] = color(e.get('color', 'teal'))
    src = {n: os.path.join(UP, PE[n]['archivo']) for n in ORDER}
    DUR = {n: duration(src[n]) for n in ORDER}

    # ---- linea de tiempo ----
    START, L = {}, {}
    t = CARD_IN - T
    for n in ORDER:
        START[n] = t; L[n] = DUR[n] + PIN + POUT; t = t + L[n] - T
    O_START = t; TOTAL = O_START + CARD_OUT
    OFF = {n: START[n] + PIN for n in ORDER}                      # donde cae el segundo 0 de cada clip
    VIS = [(START[n] + T, START[n] + L[n] - T) for n in ORDER]    # cuando se ven los graficos
    SEC_END = {n: START[n] + L[n] - T - 0.2 for n in ORDER}

    # ---- transcripcion ----
    if not os.path.exists(trfile):
        sys.exit(f'No existe {trfile}. Ejecuta primero: python transcribe.py --carpeta "{UP}"')
    tr = json.load(open(trfile, encoding='utf-8'))
    WS = {}
    for n in ORDER:
        key = os.path.splitext(PE[n]['archivo'])[0]
        words = tr.get(key) or tr.get(n)
        if not words: sys.exit(f'La transcripcion no tiene a "{key}"')
        WS[n] = [(norm(w[0]), w[1], w[2], w[0].strip()) for w in words if norm(w[0])]

    def find(n, tok, k=0):
        c = 0
        for w in WS[n]:
            if w[0].startswith(tok):
                if c == k: return w[1] + OFF[n] - 0.05
                c += 1
        sys.exit(f'No encuentro la palabra "{tok}" (aparicion {k}) en lo que dijo {n}. Revisa el config.')

    # ---- subtitulos ----
    SUBS = []; print('--- cambios respecto al guion (guion -> dicho) ---')
    for n in ORDER:
        script = PE[n]['guion']; sts = script.split()
        protected = {norm(tk) for i, tk in enumerate(sts) if i > 0 and not re.search(r'[.?!]$', sts[i - 1]) and tk[:1].isupper()}
        protected |= {norm(x) for x in cfg.get('palabras_propias', [])}
        toks, st, en, changes = merge(script, WS[n], protected, PE[n].get('correcciones', []))
        for c in changes: print(f'  {n}: "{c[0]}" -> "{c[1]}"')
        ch = chunks(toks)
        for ci, g in enumerate(ch):
            s0 = st[g[0]] - 0.05; e0 = max(en[g[-1]] + 0.25, s0 + 0.9)
            if ci + 1 < len(ch): e0 = min(e0, st[ch[ci + 1][0]] - 0.07)
            else: e0 = min(e0, DUR[n] + POUT - 0.1)
            SUBS.append((s0 + OFF[n], e0 + OFF[n], ' '.join(toks[i] for i in g)))
    srt = os.path.splitext(final)[0] + '.srt'
    with open(srt, 'w', encoding='utf-8') as f:
        for i, (x, y, tx) in enumerate(SUBS, 1): f.write(f"{i}\n{srt_ts(x)} --> {srt_ts(y)}\n{tx}\n\n")
    print(f'TOTAL {TOTAL:.2f}s | inicios {{{", ".join(f"{n}: {START[n]:.2f}" for n in ORDER)}}} | cierre {O_START:.2f}')
    print('subtitulos ->', srt)
    json.dump({'salida': final, 'carpeta': UP, 'clips': [{'nombre': n, 'archivo': src[n], 'off': OFF[n]} for n in ORDER]},
              open(os.path.splitext(final)[0] + '.timeline.json', 'w'), indent=1)
    if a.dry: return

    # ---- elementos graficos ----
    RIGHT, Y0, DY = 1240, 150, 70; ICON_C = (1180, 78)
    ITEMS = []
    for n in ORDER:
        e = PE[n]
        for q in e.get('etiquetas', []):
            t0 = find(n, q['palabra'], q.get('n', 0)) + q.get('retraso', 0)
            hasta = q.get('hasta', 'fin')
            t1 = SEC_END[n] if hasta == 'fin' else find(n, hasta, q.get('hasta_n', 0))
            ITEMS.append(dict(t0=t0, t1=t1, spr=chip(q['texto'], e['_color'], q.get('estilo', 'n')), slot=q.get('slot', 0)))
    SECTIONS = []
    for n in ORDER:
        s0 = WS[n][0][1] + OFF[n]; s1 = WS[n][-1][2] + OFF[n]
        SECTIONS.append(dict(name=n, tema=PE[n]['tema'], accent=PE[n]['_color'], icon=PE[n].get('icono', 'spark'),
                             lt0=s0 - 0.3, s0=s0, s1=s1, end=SEC_END[n]))
    BLANK = bytes(W * H * 4)

    def overlay_frame(t):
        if not any(x <= t <= y for x, y in VIS): return BLANK
        base = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        for sec in SECTIONS:                                                   # barra de progreso
            if sec['s0'] - 0.2 <= t <= sec['end']:
                p = clamp((t - sec['s0']) / (sec['s1'] - sec['s0']))
                al = clamp((t - (sec['s0'] - 0.2)) / 0.3) * clamp((sec['end'] - t) / 0.4)
                put(base, Image.new('RGBA', (max(1, int(W * p)), 6), sec['accent'] + (255,)), 0, 0, 0.9 * al)
        for sec in SECTIONS:                                                   # icono
            ti = sec['lt0'] + 0.35
            if ti <= t <= sec['end']:
                p = (t - ti) / 0.55
                sc = ease_back(p) * (1 + 0.035 * math.sin((t - ti) * 3.2))
                al = clamp(p * 2) * clamp((sec['end'] - t) / 0.4)
                size = max(8, int(112 * sc))
                ic = ICONS.get(sec['icon'], spark_icon)(size, t, sec['accent'], ti)
                put(base, ic, ICON_C[0] - size // 2, ICON_C[1] - size // 2, al)
        for it in ITEMS:                                                       # etiquetas
            if t < it['t0'] or t > it['t1'] + 0.35: continue
            pin = ease_out((t - it['t0']) / 0.45); pout = clamp((t - it['t1']) / 0.3)
            al = clamp((t - it['t0']) / 0.25) * (1 - pout)
            slide = (1 - pin) * 80 + ease_in(pout) * 40
            put(base, it['spr'], RIGHT - it['spr'].width + slide, Y0 + 40 + it['slot'] * DY, al)
        for sec in SECTIONS:                                                   # rotulo de nombre
            d0, d1 = sec['lt0'], sec['lt0'] + 5.2
            if d0 <= t <= d1:
                spr = lower_third(sec['name'], sec['tema'], sec['accent'])
                pin = ease_out((t - d0) / 0.5); pout = ease_in((t - (d1 - 0.45)) / 0.45)
                put(base, spr, 40 + (-(spr.width + 50)) * ((1 - pin) + pout), 38)
        for x, y, tx in SUBS:                                                  # subtitulos
            if x - 0.01 <= t <= y:
                spr = sub_sprite(tx)
                al = clamp((t - x) / 0.12) * clamp((y - t) / 0.1 + 0.2)
                put(base, spr, (W - spr.width) // 2, H - 50 - spr.height, al)
                break
        return base.tobytes()

    # ---- tarjetas ----
    acc_in = color(cfg.get('color_portada', 'teal')); acc_out = color(cfg.get('color_cierre', 'green'))
    agenda = [(x['nombre'], x['tema'], color(x.get('color', 'teal'))) for x in cfg.get('agenda', [])] or \
             [(e['nombre'], e['tema'], e['_color']) for e in E]
    title = cfg.get('titulo', ['Exposición'])
    cierre = cfg.get('cierre', []); creditos = cfg.get('creditos', '  ·  '.join(x[0] for x in agenda))
    render_card(lambda t: intro_frame(t, title, agenda, acc_in), CARD_IN, os.path.join(TMP, 'intro.mp4'))
    render_card(lambda t: outro_frame(t, cierre, creditos, acc_out), CARD_OUT, os.path.join(TMP, 'outro.mp4'))

    # ---- video de cada clip (sin audio) ----
    VF = (f'scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,'
          f'pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black,setsar=1,fps={FPS},format=yuv420p,'
          f'tpad=start_mode=clone:start_duration={PIN}:stop_mode=clone:stop_duration={POUT + 0.2}')
    for n in ORDER:
        run(['ffmpeg', '-y', '-v', 'error', '-i', src[n], '-vf', VF, '-t', f'{L[n]:.3f}', '-an',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', os.path.join(TMP, n + '.mp4')])

    # ---- audio: se arma en numpy (NO usar adelay/acrossfade + AAC: desfasan) ----
    def dec(path, af='anull'):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-af', af, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
        return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).copy()
    N = int(round(TOTAL * SR)); mix = np.zeros((N, 2), np.float32)
    for n in ORDER:
        v = dec(src[n], 'loudnorm=I=-16:TP=-1.5:LRA=11')
        fd = int(0.05 * SR); v[:fd] *= np.linspace(0, 1, fd)[:, None]; v[-fd:] *= np.linspace(1, 0, fd)[:, None]
        i0 = int(round(OFF[n] * SR)); i1 = min(N, i0 + len(v)); mix[i0:i1] += v[:i1 - i0]
    if music and os.path.exists(music):
        m = dec(music)[:N]; tt = np.arange(len(m)) / SR
        g = np.interp(tt, [0, CARD_IN - 0.4, CARD_IN + 0.6, O_START - 0.2, O_START + 0.8, TOTAL - 1.8, TOTAL], [mhi, mhi, mlo, mlo, mhi, mhi, 0])
        g[:int(0.8 * SR)] *= np.linspace(0, 1, int(0.8 * SR))
        mix[:len(m)] += m * g[:, None]
    peak = np.abs(mix).max()
    if peak > 0.97: mix *= 0.97 / peak
    wav = os.path.join(TMP, 'mix.wav')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())

    # ---- composicion ----
    ins = [os.path.join(TMP, 'intro.mp4')] + [os.path.join(TMP, n + '.mp4') for n in ORDER] + [os.path.join(TMP, 'outro.mp4')]
    k = len(ins)
    trans = ['fadeblack'] + ['wipeleft'] * (len(ORDER) - 1) + ['fade']
    offs = [START[n] for n in ORDER] + [O_START]
    fc = ''; prev = '0:v'
    for i in range(k - 1):
        fc += f'[{prev}][{i+1}:v]xfade=transition={trans[i]}:duration={T}:offset={offs[i]:.3f}[v{i}];'; prev = f'v{i}'
    fc += f'[{prev}][{k}:v]overlay=format=auto:eof_action=pass[v]'
    args = ['ffmpeg', '-y', '-v', 'error']
    for x in ins: args += ['-i', x]
    args += ['-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-framerate', str(FPS), '-i', '-', '-i', wav,
             '-filter_complex', fc, '-map', '[v]', '-map', f'{k+1}:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
             '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', final]
    p = subprocess.Popen(args, stdin=subprocess.PIPE)
    for i in range(int(math.ceil(TOTAL * FPS))): p.stdin.write(overlay_frame(i / FPS))
    p.stdin.close(); rc = p.wait()
    print('ffmpeg rc', rc, '->', final)
    sys.exit(rc)


if __name__ == '__main__':
    main()
