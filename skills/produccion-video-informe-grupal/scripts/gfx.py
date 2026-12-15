"""Graficos para el video: sprites, iconos animados y tarjetas de portada/cierre.

Todo se dibuja con Pillow cuadro a cuadro. Fuente preferida: Poppins (Bold/Medium).
Si no esta instalada se usa Arial o DejaVu. Puedes indicar otra carpeta con la
variable de entorno FUENTE_DIR (debe contener Poppins-Bold.ttf y Poppins-Medium.ttf).
"""
import math, os, re, subprocess, unicodedata
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 30

COLORS = {'teal': (56, 189, 248), 'green': (52, 211, 153), 'amber': (251, 191, 36),
          'violet': (167, 139, 250), 'rose': (251, 113, 133), 'orange': (251, 146, 60)}
WHITE = (255, 255, 255)
SOFT = (203, 213, 225)


def color(c):
    """'teal' | '#38bdf8' | [56,189,248] -> (r, g, b)"""
    if isinstance(c, (list, tuple)): return tuple(int(x) for x in c)
    if c in COLORS: return COLORS[c]
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


FONT_DIRS = [os.environ.get('FUENTE_DIR', ''), '/usr/share/fonts/truetype/google-fonts/',
             os.path.expanduser('~/.fonts'), 'C:/Windows/Fonts/']
FALLBACK = {'Bold': ['arialbd.ttf', 'DejaVuSans-Bold.ttf', 'Arial Bold.ttf'],
            'Medium': ['arial.ttf', 'DejaVuSans.ttf', 'Arial.ttf']}


@lru_cache(None)
def font(name, size):
    size = int(size)
    for d in FONT_DIRS:
        if d and os.path.exists(os.path.join(d, f'Poppins-{name}.ttf')):
            return ImageFont.truetype(os.path.join(d, f'Poppins-{name}.ttf'), size)
    for f in FALLBACK.get(name, FALLBACK['Medium']):
        try: return ImageFont.truetype(f, size)
        except OSError: pass
    return ImageFont.load_default()


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in(x): x = clamp(x); return x ** 3
def ease_back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def norm(s):
    """minusculas, sin tildes ni puntuacion (para comparar palabras)"""
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', s)


# ---------------- sprites ----------------
SS = 2


def sprite(w, h, fn):
    im = Image.new('RGBA', (int(w * SS), int(h * SS)), (0, 0, 0, 0))
    fn(ImageDraw.Draw(im), SS)
    return im.resize((int(w), int(h)), Image.LANCZOS)


def put(base, spr, x, y, a=1.0):
    """pega un sprite RGBA con opacidad a, recortando lo que salga del cuadro"""
    if a <= 0.004: return
    x, y = int(x), int(y)
    if a < 1:
        spr = spr.copy(); spr.putalpha(spr.getchannel('A').point(lambda v: int(v * a)))
    if x + spr.width <= 0 or y + spr.height <= 0 or x >= base.width or y >= base.height: return
    if x < 0: spr = spr.crop((-x, 0, spr.width, spr.height)); x = 0
    if y < 0: spr = spr.crop((0, -y, spr.width, spr.height)); y = 0
    if x + spr.width > base.width: spr = spr.crop((0, 0, base.width - x, spr.height))
    if y + spr.height > base.height: spr = spr.crop((0, 0, spr.width, base.height - y))
    if spr.width <= 0 or spr.height <= 0: return
    base.alpha_composite(spr, (x, y))


@lru_cache(None)
def chip(text, accent, style='n'):
    """etiqueta redondeada. style: n (normal) | hl (resaltada) | muted (atenuada)"""
    f1 = font('Bold', 24)
    w = int(f1.getlength(text)) + 36 + 26; h = 56

    def fn(d, s):
        f = font('Bold', 24 * s)
        if style == 'hl':
            fill = tuple(int(c * 0.45) for c in accent) + (238,)
            d.rounded_rectangle((0, 0, w * s - 1, h * s - 1), radius=14 * s, fill=fill, outline=accent + (255,), width=2 * s)
        else:
            d.rounded_rectangle((0, 0, w * s - 1, h * s - 1), radius=14 * s, fill=(7, 11, 22, 208))
        bar = accent if style != 'muted' else (148, 163, 184)
        d.rounded_rectangle((15 * s, 14 * s, 21 * s, (h - 14) * s), radius=3 * s, fill=bar + (255,))
        col = WHITE if style != 'muted' else SOFT
        d.text((36 * s, h * s / 2 - 1 * s), text, font=f, fill=col + (255,), anchor='lm')
    return sprite(w, h, fn)


@lru_cache(None)
def lower_third(name, tema, accent):
    w, h = 520, 98
    def fn(d, s):
        d.rounded_rectangle((0, 0, w * s - 1, h * s - 1), radius=16 * s, fill=(7, 11, 22, 222))
        d.rounded_rectangle((16 * s, 16 * s, 23 * s, (h - 16) * s), radius=3 * s, fill=accent + (255,))
        d.text((40 * s, 12 * s), name, font=font('Bold', 34 * s), fill=WHITE + (255,))
        d.text((40 * s, 56 * s), tema, font=font('Medium', 19 * s), fill=accent + (255,))
    return sprite(w, h, fn)


@lru_cache(None)
def sub_sprite(text):
    f = font('Bold', 31)
    bb = f.getbbox(text, stroke_width=4)
    w, h = bb[2] - bb[0] + 16, bb[3] - bb[1] + 22
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((8 - bb[0], 8 - bb[1]), text, font=f, fill=WHITE + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    return im


# ---------------- iconos animados ----------------
def partial_line(d, pts, p, col, width):
    segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    L = sum(segs) * clamp(p); out = [pts[0]]
    for i, sl in enumerate(segs):
        if L >= sl: out.append(pts[i + 1]); L -= sl
        else:
            r = L / sl if sl else 0
            out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * r, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * r)); break
    if len(out) > 1: d.line(out, fill=col, width=width, joint='curve')


def _disc(n):
    im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=(7, 11, 22, 190))
    return im, d


def shield_icon(size, t, accent, t0=0.0):
    """escudo con check que se dibuja (seguridad)"""
    prog = clamp((t - t0 - 0.35) / 0.6)
    S = 3; n = size * S; im, d = _disc(n)
    pts = [(0.5, 0.15), (0.77, 0.26), (0.77, 0.50), (0.5, 0.83), (0.23, 0.50), (0.23, 0.26)]
    P = [(x * n, y * n) for x, y in pts]
    d.polygon(P, fill=accent + (80,))
    d.line(P + [P[0]], fill=accent + (255,), width=int(0.045 * n), joint='curve')
    ck = [(0.37 * n, 0.49 * n), (0.47 * n, 0.60 * n), (0.64 * n, 0.38 * n)]
    partial_line(d, ck, prog, WHITE + (255,), int(0.06 * n))
    return im.resize((size, size), Image.LANCZOS)


def _star4(d, cx, cy, R, fill):
    r = R * 0.28; pts = []
    for k in range(8):
        a = math.pi / 4 * k - math.pi / 2; rad = R if k % 2 == 0 else r
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    d.polygon(pts, fill=fill)


def spark_icon(size, t, accent, t0=0.0):
    """destellos (calidad, limpieza, prevencion)"""
    t = t - t0
    S = 3; n = size * S; im, d = _disc(n)
    d.ellipse((int(0.06 * n), int(0.06 * n), int(0.94 * n) - 1, int(0.94 * n) - 1), outline=accent + (255,), width=int(0.035 * n))
    _star4(d, 0.5 * n, 0.5 * n, 0.27 * n * (1 + 0.07 * math.sin(2 * math.pi * t * 0.9)), WHITE + (255,))
    _star4(d, 0.73 * n, 0.30 * n, 0.10 * n * (1 + 0.45 * math.sin(2 * math.pi * t * 1.3 + 1)), accent + (255,))
    _star4(d, 0.29 * n, 0.70 * n, 0.08 * n * (1 + 0.45 * math.sin(2 * math.pi * t * 1.1 + 2)), accent + (255,))
    return im.resize((size, size), Image.LANCZOS)


def gauge_icon(size, t, accent, t0=0.0):
    """medidor con aguja (metricas, confiabilidad, rendimiento)"""
    t = t - t0
    S = 3; n = size * S; im, d = _disc(n)
    m = 0.2 * n; box = (m, m + 0.06 * n, n - m, n - m + 0.06 * n)
    d.arc(box, 180, 360, fill=(255, 255, 255, 70), width=int(0.07 * n))
    v = clamp(0.55 + 0.4 * math.sin(t * 1.3) * (0.6 + 0.4 * math.sin(t * 0.37)), 0.05, 0.98)
    d.arc(box, 180, 180 + 180 * v, fill=accent + (255,), width=int(0.07 * n))
    cx, cy = n / 2, (box[1] + box[3]) / 2; r = (box[2] - box[0]) / 2 * 0.78
    ang = math.pi + math.pi * v
    d.line([(cx, cy), (cx + r * math.cos(ang), cy + r * math.sin(ang))], fill=WHITE + (255,), width=int(0.045 * n))
    d.ellipse((cx - 0.06 * n, cy - 0.06 * n, cx + 0.06 * n, cy + 0.06 * n), fill=WHITE + (255,))
    return im.resize((size, size), Image.LANCZOS)


ICONS = {'shield': shield_icon, 'spark': spark_icon, 'gauge': gauge_icon}


# ---------------- tarjetas (portada y cierre) ----------------
def make_bg():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    top = np.array([12, 20, 44], float); bot = np.array([4, 7, 16], float)
    img = top[None, None, :] * (1 - y[..., None]) + bot[None, None, :] * y[..., None]
    glow = np.exp(-(((x - 0.2) ** 2) / 0.12 + ((y - 0.25) ** 2) / 0.2))[..., None] * np.array([18, 40, 70], float)
    glow2 = np.exp(-(((x - 0.85) ** 2) / 0.1 + ((y - 0.85) ** 2) / 0.15))[..., None] * np.array([10, 45, 40], float)
    return Image.fromarray(np.clip(img + glow + glow2, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')


BG = make_bg()
_rng = np.random.default_rng(7)
PART = [(_rng.uniform(0, W), _rng.uniform(0, H), _rng.uniform(6, 22), _rng.uniform(-14, -4), _rng.uniform(1.5, 3.6), _rng.integers(40, 110)) for _ in range(46)]


def bg_frame(t, accent):
    im = BG.copy(); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    off = (t * 26) % 80
    for k in range(-10, 26):
        x = k * 80 + off
        d.line([(x, 0), (x - 300, H)], fill=(120, 160, 220, 16), width=1)
    for k in range(0, 10):
        y = k * 80 + (t * 12) % 80
        d.line([(0, y), (W, y)], fill=(120, 160, 220, 11), width=1)
    for x0, y0, vx, vy, r, al in PART:
        x = (x0 + vx * t) % W; y = (y0 + vy * t) % H
        d.ellipse((x - r, y - r, x + r, y + r), fill=accent + (int(al),))
    im.alpha_composite(lay)
    return im


@lru_cache(None)
def tsprite(text, fname, size, col, maxw=W - 120):
    size = int(size)
    while size > 18 and font(fname, size).getlength(text) > maxw: size -= 2   # se achica si no cabe
    f = font(fname, size); bb = f.getbbox(text)
    w, h = bb[2] - bb[0] + 12, bb[3] - bb[1] + 18
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((6 - bb[0], 6 - bb[1]), text, font=f, fill=col + (255,))
    return im


@lru_cache(None)
def agenda_row(name, tema, accent):
    nl = font('Bold', 30).getlength(name)
    w = int(44 + nl + 18 + font('Medium', 25).getlength('—  ' + tema) + 24); h = 56
    def fn(d, s):
        d.ellipse((0, 16 * s, 24 * s, 40 * s), fill=accent + (255,))
        d.text((44 * s, h * s / 2), name, font=font('Bold', 30 * s), fill=WHITE + (255,), anchor='lm')
        d.text(((44 + nl + 18) * s, h * s / 2 + 1 * s), '—  ' + tema, font=font('Medium', 25 * s), fill=SOFT + (255,), anchor='lm')
    return sprite(w, h, fn)


def intro_frame(t, title, agenda, accent):
    """title: 1 o 2 lineas | agenda: [(nombre, tema, (r,g,b))]"""
    im = bg_frame(t, accent)
    for i, line in enumerate(title[:2]):
        s = tsprite(line, 'Bold', 64, WHITE if i == 0 else accent)
        p = ease_out((t - 0.15 - 0.2 * i) / 0.7)
        put(im, s, (W - s.width) // 2, 98 + i * 82 + (1 - p) * 40, p)
    lw = int(360 * ease_out((t - 0.8) / 0.6))
    if lw > 0: put(im, Image.new('RGBA', (lw, 5), accent + (255,)), (W - lw) // 2, 275)
    step = min(72, 300 // max(len(agenda) - 1, 1))
    for i, (n, tm, c) in enumerate(agenda):
        p = ease_out((t - 1.1 - 0.38 * i) / 0.5)
        put(im, agenda_row(n, tm, c), 190 - (1 - p) * 90, 340 + i * step, p)
    return im.convert('RGB').tobytes()


def outro_frame(t, lines, credits, accent):
    """lines: 1 a 3 frases (la ultima va en el color de acento)"""
    im = bg_frame(t + 3, accent)
    p = ease_back((t - 0.1) / 0.6); sz = max(8, int(128 * p))
    if sz > 8: put(im, shield_icon(sz, t, accent, t0=0.15), W // 2 - sz // 2, 70 + (128 - sz) // 2, clamp(p * 2))
    for i, tx in enumerate(lines[:3]):
        p = ease_out((t - 0.55 - 0.45 * i) / 0.6)
        s = tsprite(tx, 'Bold', 54, accent if i == len(lines[:3]) - 1 else WHITE)
        put(im, s, (W - s.width) // 2, 235 + i * 80 + (1 - p) * 34, p)
    p = ease_out((t - 2.3) / 0.7)
    s = tsprite(credits, 'Medium', 30, SOFT)
    put(im, s, (W - s.width) // 2, 560, p)
    return im.convert('RGB').tobytes()


def render_card(fn, dur, out):
    """fn(t) -> bytes RGB 1280x720; genera un mp4 con audio silencioso"""
    n = int(round(dur * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f'{dur}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', out], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(i / FPS))
    p.stdin.close(); p.wait()
