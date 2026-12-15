#!/usr/bin/env python3
"""Transcribe cada clip de una carpeta con marcas de tiempo por palabra (faster-whisper).

Uso:
  python transcribe.py --carpeta DIR [--modelo small] [--idioma es] [--prompt "MTTF, Cleanroom"]
Escribe DIR/transcripcion.json -> {"Terry": [["palabra", inicio_s, fin_s], ...], ...}
(la clave es el nombre del archivo sin extension).

Requisitos: pip install faster-whisper numpy ; ffmpeg en el PATH.
--modelo acepta un nombre (tiny, base, small, medium, large-v3) o la ruta a un modelo
ya descargado en formato CTranslate2.
El audio se decodifica con ffmpeg y se pasa como array: asi se evita el error de PyAV
("metadata_errors") que aparece con algunas versiones.
"""
import argparse, json, os, subprocess, sys
import numpy as np

EXT = ('.mp4', '.mov', '.mkv', '.m4a', '.wav', '.mp3', '.webm')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--carpeta', required=True)
    ap.add_argument('--modelo', default='small')
    ap.add_argument('--idioma', default='es')
    ap.add_argument('--prompt', default='')
    ap.add_argument('--archivos', nargs='*', help='solo estos archivos (por defecto, todos los videos de la carpeta)')
    ap.add_argument('--salida')
    a = ap.parse_args()
    from faster_whisper import WhisperModel
    m = WhisperModel(a.modelo, device='cpu', compute_type='int8')
    files = a.archivos or sorted(f for f in os.listdir(a.carpeta) if f.lower().endswith(EXT))
    res = {}
    for f in files:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(a.carpeta, f), '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                             capture_output=True).stdout
        audio = np.frombuffer(raw, dtype=np.float32)
        segs, _ = m.transcribe(audio, language=a.idioma, beam_size=5, vad_filter=True, word_timestamps=True,
                               initial_prompt=a.prompt or None)
        words = []
        print('==', f)
        for s in segs:
            print(f'[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}')
            words += [[w.word, round(w.start, 2), round(w.end, 2)] for w in s.words]
        res[os.path.splitext(f)[0]] = words
    out = a.salida or os.path.join(a.carpeta, 'transcripcion.json')
    json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
    print('->', out)


if __name__ == '__main__':
    sys.exit(main())
