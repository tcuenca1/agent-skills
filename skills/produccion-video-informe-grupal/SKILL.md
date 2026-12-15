---
name: produccion-video-informe-grupal
description: >-
  Flujo integral y general para producir videos grupales e informes académicos o técnicos:
  distribución paralela de roles y tiempos, guiones maestros y de lectura para WhatsApp,
  transcripción con marcas de tiempo, edición y ensamblaje de video con audio sincronizado en
  numpy (modo exposición con subtítulos/etiquetas o modo práctico limpio con hstack cámara+pantalla),
  generación de miniaturas, títulos y descripciones con capítulos, elaboración de informes DOCX/PDF
  desde plantilla y limpieza post-entrega. Usar para cualquier proyecto o asignatura que requiera
  coordinar, editar videos grupales, crear miniaturas/títulos o elaborar informes con evidencias.
---

# Producción Integral de Videos Grupales e Informes

Skill general y agnóstica de asignatura para planificar, distribuir, grabar en paralelo, editar videos grupales profesionales, generar miniaturas/títulos de publicación y elaborar informes técnicos en Word y PDF listos para entrega.

---

## 1. Estructura estándar de carpetas

Adaptar el prefijo (`Proyecto_X`, `AD#`, `Video_#`, etc.) manteniendo esta jerarquía limpia:

```text
<Proyecto_o_Actividad>/
├── 01_guiones/
│   ├── guion_maestro.md              # Objetivo, duración, entorno, reparto de video e informe
│   └── lectura/
│       ├── checklist_previo.txt      # Checklist en texto plano listo para WhatsApp
│       └── <Integrante>_lectura.txt  # 1 archivo por expositor listo para leer en celular
├── 02_materiales/                    # Código probado, modelos, diapositivas (.pptx), gráficos
├── 03_informe/
│   ├── Informe_<ID>_<Tema>.docx      # Informe editable basado en plantilla institucional
│   ├── Informe_<ID>_<Tema>.pdf       # Exportación final verificada
│   └── capturas_informe/             # Evidencias numeradas (cap1_...jpg, cap2_...jpg)
└── 04_video/
    ├── 01_raw/                       # Clips crudos recibidos + transcripciones JSON
    ├── 02_edicion/                   # config.json o build.py, work/, preview_frames/
    └── 03_final/                     # Video_final_<ID>.mp4, miniatura_<ID>.jpg, .srt, .timeline.json
```

> Si solo se produce un **video corto sin informe**, usar directamente `guion.md`, `01_raw/`, `02_edicion/` y `03_final/`.

---

## 2. Distribución de roles y guiones (grabación en paralelo)

### 2.1 Principios de reparto
- Confirmar con el usuario: **tema**, **duración objetivo**, **número y orden de integrantes**, **herramientas/prácticas obligatorias** y si requiere **informe**.
- Asignar un **color de acento fijo** por expositor para identidad visual coherente en portada, rótulos e íconos: `teal`, `violet`, `amber`, `green`, `rose`, `orange` (o hex `#38bdf8`).
- **Regla de paralelismo:** Diseñar los materiales en `02_materiales/` (scripts independientes, semillas fijas, diapositivas listas) para que todos los integrantes puedan **grabar en paralelo sin bloquearse entre sí**.
- **Probar antes de guionar:** Ejecutar siempre el código, comandos o modelos reales antes de redactar los guiones para que los datos citados coincidan 100% con lo que aparecerá en pantalla.

### 2.2 Entregables de guion (`01_guiones/`)
1. **`guion_maestro.md`**:
   - Resumen del enunciado, objetivo, duración total y requisitos críticos evaluados.
   - Tabla de **reparto de grabación** (Orden, Integrante, Color, Duración objetivo, Qué demuestra).
   - Tabla de **reparto del informe** (Sección, Responsable, Capturas esperadas).
2. **`lectura/checklist_previo.txt`** (texto plano para copiar/pegar en WhatsApp):
   - Bloque `0. TODOS`: OBS/grabador a 1920×1080 (o 1280×720), cámara en esquina superior derecha (o separada si es móvil), micrófono probado, modo "No molestar", guion abierto en segundo monitor o celular.
   - Bloques `1..N` por integrante: qué archivos/ventanas abrir, pasos exactos a probar antes de grabar y qué capturas guardar para `03_informe/capturas_informe/`.
3. **`lectura/<Integrante>_lectura.txt`** (uno por persona):
   - Encabezado con nombre, parte asignada, duración estimada y aviso: `NOTA: Lo que está entre [corchetes] NO se lee; indica qué mostrar en pantalla.`
   - Dividido en 4–6 bloques (`--- BLOQUE 1 ---`) con prosa natural hablada (sin sintaxis Markdown ni viñetas cortadas) y transición limpia hacia el siguiente expositor.

---

## 3. Recepción, inspección y transcripción (`04_video/01_raw/`)

1. **Inspeccionar todos los clips con `ffprobe`**:
   - Verificar resolución, FPS (WhatsApp/móvil suelen entregar FPS variable), duración y pistas de audio.
   - Avisar al usuario si algún clip viene por debajo de 720p o con audio muy bajo/desfasado.
   - Detectar si un integrante envió **pantalla y cámara por separado** (ej. `Nombre_pantalla.mp4` + `Nombre_camara.mp4`) o múltiples tomas (`Nombre_1.mp4`, `Nombre_2.mp4`).
2. **Transcribir con marcas de tiempo por palabra** usando el script incluido en esta skill:
   ```bash
   python scripts/transcribe.py --carpeta <ruta_01_raw> --modelo small --prompt "<términos técnicos del tema>"
   ```
   - Genera `transcripcion.json` con tiempos exactos por palabra.
   - Permite identificar con precisión: segundos de silencio inicial/final, tomas repetidas, cortes limpios y diferencias respecto al guion.

---

## 4. Edición y ensamblaje de video (`04_video/02_edicion/` → `03_final/`)

Todos los scripts base están incluidos en `scripts/` de esta skill (`gfx.py`, `build.py`, `transcribe.py`, `verify_sync.py`). **No reescribir la lógica de gráficos ni de mezcla de audio desde cero.**

### 4.1 Elegir el modo de edición

| Modo | Cuándo usarlo | Herramienta | Elementos visuales |
|---|---|---|---|
| **A. Exposición con subtítulos y etiquetas** | Videos conceptuales/cortos donde el expositor habla a cámara o con fondo simple | `scripts/build.py --config config.json` (ver `references/config.ejemplo.json`) | Portada animada, rótulo, ícono animado, etiquetas sincronizadas a palabras clave (máx. 4 simultáneas), barra de progreso, subtítulos `.srt` quemados y cierre con créditos |
| **B. Video técnico/práctico limpio** | Demostraciones de código, terminal, herramientas, dashboards o laboratorios | Script `build_<ID>.py` que importa `scripts/gfx.py` | Portada animada (5 s), rótulo inferior breve por expositor (~5 s con fade in/out), transiciones suaves (`fadeblack`/`wipeleft`/`fade`) y cierre con créditos. **Sin** subtítulos quemados ni etiquetas flotantes que tapen el código |

### 4.2 Composición cámara + pantalla separadas (`hstack`)
Cuando un expositor graba pantalla horizontal (ej. 1600×900 o 1920×1080) y cámara vertical aparte:
- **Izquierda (`844×720`):** pantalla con `scale=844:720:force_original_aspect_ratio=decrease:flags=lanczos,pad=844:720:(ow-iw)/2:(oh-ih)/2:#0F172A` (nunca recortar ventanas de código/navegador).
- **Derecha (`436×720`):** cámara vertical escalada y centrada (`crop=436:720`).
- Unir con `[panl][camr]hstack=inputs=2,format=yuv420p[vout]`, recortando segundos iniciales de minimización de OBS y ajustando `setpts` de pantalla a la duración real del audio de cámara.

### 4.3 Reglas técnicas obligatorias (probadas en producción)
1. **Audio ensamblado en `numpy` (0 ms de desfase A/V):**
   - Nunca usar `acrossfade` ni `adelay` encadenados con AAC en FFmpeg (introducen desfases de 0.5–0.6 s por unión).
   - Decodificar cada voz a PCM `float32` 48 kHz estéreo pasando por `loudnorm=I=-16:TP=-1.5:LRA=11`, aplicar micro-fade de 50 ms en extremos y sumar cada voz en su muestra exacta `int(round(offset * 48000))`.
   - Mezclar música de fondo con envolvente suave: `[0.36–0.40]` en portada/cierre y `[0.00–0.10]` bajo la voz (0.00 en videos técnicos largos para máxima claridad).
   - Limitar pico a `0.97`, escribir `mix.wav` y codificar a AAC `192k` una sola vez en el render final (`-movflags +faststart`).
2. **Colchón congelado (`tpad` de 0.5–0.6 s)** al inicio y final de cada clip: garantiza que `xfade` ocurra sobre imagen quieta sin cortar ninguna sílaba.
3. **Tipografía:** Poppins (Bold/Medium) recomendada (o fallback Arial/DejaVu). Evitar flechas Unicode que falten en la fuente; usar `·`, `×` o `+`.
4. **Verificación obligatoria antes de entregar:**
   - Ejecutar `python scripts/verify_sync.py --timeline <Video_final.timeline.json>` (debe reportar `OK` dentro de ±40 ms contra los clips originales, nunca contra intermedios).
   - Extraer fotogramas de control (`01_portada.jpg`, uno por expositor, `cierre.jpg`) en `preview_frames/` e inspeccionarlos visualmente.

---

## 5. Miniaturas, títulos y metadatos de publicación

### 5.1 Miniatura (`04_video/03_final/miniatura_<ID>.jpg`, 1280×720)
- **Opción rápida y coherente:** extraer el fotograma en estado estable de la portada animada:
  ```bash
  ffmpeg -y -v error -ss 2.5 -i Video_final.mp4 -frames:v 1 -q:v 2 miniatura.jpg
  ```
- **Opción personalizada (Pillow 1280×720):** fondo oscuro corporativo (`#0B1220` / `#0F172A`), badge superior con el identificador de actividad/módulo, título en 2 líneas máximo (6–8 palabras grandes y legibles en móvil), subtítulo o herramienta principal en color de acento y franja inferior limpia sin texto saturado.

### 5.2 Títulos y descripción para publicar (YouTube / EVEA / Drive)
Al entregar el video final, incluir siempre en la respuesta:
1. **3 propuestas de título** (≤70 caracteres, claros, con tema + herramienta/enfoque):
   - *Formal académico*: ideal para entrega institucional/EVEA.
   - *Técnico descriptivo*: ideal para YouTube/portafolio.
   - *Conciso*: ideal para listas de reproducción.
2. **Descripción lista para copiar** con:
   - Resumen en 2–3 líneas del objetivo y resultados logrados.
   - **Capítulos con marcas de tiempo exactas** extraídas de `.timeline.json` (formato `00:00 Introducción`, `00:05 ...`).
   - Herramientas/tecnologías usadas y créditos del equipo.

---

## 6. Elaboración del informe técnico/académico (`03_informe/`)

### 6.1 Generación en Word (`.docx`) con `python-docx`
- Partir siempre de la **plantilla institucional** del usuario (`.dotx` o `.docx` de referencia) para heredar portada, logos, márgenes y encabezados/pies de página sin romperlos.
- Estándar visual limpio:
  - Paleta sobria (ej. Azul Marino `#0F2544` para títulos y cabeceras de tabla, Gris Oscuro `#1E293B` para subtítulos, `#F1F5F9` para filas alternas y bordes `#CBD5E1`).
  - `keep_with_next = True` en todos los títulos, subtítulos y párrafos de imagen para evitar títulos o figuras huérfanas.
  - Cabecera repetible en tablas multipágina (`w:tblHeader`) y márgenes internos de celda (`w:tcMar`).
  - Figuras centradas (`width ~ 5.85 in`) con pie numerado en cursiva (`Figura 1. ...`) usando únicamente capturas reales verificadas en `capturas_informe/`.
- Estructura recomendada de informe técnico:
  1. Portada institucional (integrantes, asignatura, docente, fecha, enlace al video/repositorio).
  2. Introducción y objetivos.
  3. Marco teórico / fundamentos (breve y directo).
  4. Desarrollo práctico y evidencias (subsecciones por ejercicio/módulo con tablas y figuras reales).
  5. Análisis de resultados / hallazgos / mejoras propuestas.
  6. Conclusiones y referencias bibliográficas (APA 7).

### 6.2 Exportación a PDF y verificación
- En Windows con Microsoft Word instalado, usar el script `references/exportar_pdf.ps1` (Word COM `ExportAsFixedFormat(..., 17)`) para fidelidad 100% con la plantilla; como alternativa multiplataforma, usar LibreOffice (`soffice --headless --convert-to pdf`).
- Inspeccionar el PDF resultante para confirmar que no hay tablas cortadas, saltos de página vacíos ni imágenes desbordadas.
- Si el usuario especifica una carpeta de entregas centralizada, copiar allí el PDF final con nombre claro (`Informe_<ID>_<Tema>.pdf`).

---

## 7. Limpieza post-entrega y archivado

Al cerrar una actividad ya calificada o culminar la asignatura:
- **Conservar:** `03_final/` (video final `.mp4`, miniatura `.jpg`, `.srt` si aplica) y `03_informe/` (informe final `.docx` y `.pdf`).
- **Eliminar para liberar espacio:** `01_raw/` (clips crudos), `02_edicion/work/` (renders temporales y `mix.wav`), `preview_frames/`, `capturas_informe/` (ya embebidas en DOCX/PDF), `01_guiones/` y `02_materiales/` de entregas cerradas.
- **Excepción útil:** conservar completo el proyecto o actividad **más reciente** como plantilla viva de referencia (`build.py`, `generar_informe.py`, estructura) para futuras producciones.

---

## 8. Checklist final antes de entregar

- [ ] Video final reproduce con 0 ms de desfase verificado (`verify_sync.py` = `OK`).
- [ ] Fotogramas de portada, cada expositor y cierre inspeccionados visualmente (sin recortes ni textos montados).
- [ ] Miniatura `1280×720` generada y legible.
- [ ] 3 opciones de título + descripción con capítulos exactos entregados al usuario.
- [ ] Informe `.docx` y `.pdf` generados sin errores visuales y copiados a la carpeta destino si aplica.
