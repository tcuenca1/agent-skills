#!/usr/bin/env python3
"""Mide la sincronizacion audio/imagen del video final contra los clips ORIGINALES.

Uso: python verify_sync.py --timeline Video_final.timeline.json
(build.py escribe ese .timeline.json junto al video)

Por cada clip:
  - audio: correlacion cruzada (8 kHz) entre 6 s de voz del original y el audio final.
  - imagen: desplazamiento de fotogramas que minimiza la diferencia entre el original y el final.
Desfase A/V = audio - imagen. Se acepta hasta 40 ms (1 fotograma = 33 ms). Sale con codigo 1 si falla.
NUNCA midas contra archivos intermedios: pueden tener el mismo error y ocultarlo.
"""
import argparse, json, subprocess, sys
import numpy as np

SR = 8000


def pcm(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True).stdout, dtype=np.float32)


def frames(p, t0, n):
    vf = f'fps=30,trim=start={t0:.3f}:duration={n / 30:.3f},setpts=PTS-STARTPTS,scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:black,crop=400:300:440:200,scale=100:75,format=gray'
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', vf, '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(out, dtype=np.uint8).reshape(-1, 75, 100).astype(float)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--timeline', required=True)
    tl = json.load(open(ap.parse_args().timeline)); F = tl['salida']
    fin = pcm(F); bad = False
    for c in tl['clips']:
        src = pcm(c['archivo']); win = 6 * SR
        if len(src) < win + SR: print(f"{c['nombre']}: clip demasiado corto para medir"); continue
        energy = [np.sum(src[i:i + win] ** 2) for i in range(SR, len(src) - win, SR // 2)]      # ventana con mas voz
        s = SR + int(np.argmax(energy)) * (SR // 2)
        ref = src[s:s + win]; t0 = s / SR
        lo = int((c['off'] + t0 - 1) * SR); seg = fin[max(lo, 0):int((c['off'] + t0 + 7) * SR)]
        k = int(np.argmax(np.abs(np.correlate(seg, ref, 'valid')))); a_ms = ((k + max(lo, 0)) / SR - (c['off'] + t0)) * 1000
        r = frames(c['archivo'], t0, 20); f = frames(F, c['off'] + t0 - 0.5, 50)
        e = [np.mean([np.abs(f[j + i] - r[i]).mean() for i in range(len(r))]) for j in range(len(f) - len(r))]
        v_ms = (int(np.argmin(e)) / 30 - 0.5) * 1000
        ok = abs(a_ms - v_ms) <= 40 and abs(a_ms) <= 40 and abs(v_ms) <= 40
        bad |= not ok
        print(f"{c['nombre']:10s} audio {a_ms:+6.0f} ms | imagen {v_ms:+6.0f} ms | desfase A/V {a_ms - v_ms:+5.0f} ms  {'OK' if ok else 'REVISAR'}")
    d = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', p, '-show_entries', 'stream=duration', '-of', 'csv=p=0', F],
                                       capture_output=True, text=True).stdout.strip() or 0)
    print(f"duracion video {d('v:0'):.2f} s | audio {d('a:0'):.2f} s")
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
