---
name: local-doc-tools
description: >-
  Usa esta skill siempre que el usuario pida transcribir o analizar PDFs con imagenes sin resumir,
  convertir documentos de Office/PDF a Markdown con censura de privacidad, unir/fusionar varios
  documentos en un unico PDF, o renombrar inteligentemente lotes de PDFs academicos usando las
  herramientas locales instaladas en C:\Tools.
---

# Herramientas Locales de Procesamiento Documental (`C:\Tools`)

Este entorno cuenta con 4 herramientas de automatización en `C:\Tools` ejecutadas con `py -3.14`.
**Regla de eficiencia de tokens**: Nunca leas directamente archivos PDF extensos o documentos pesados con el modelo principal si puedes procesarlos primero con estas herramientas locales.

## 1. Analizar y Transcribir PDF con Imágenes a Markdown (`AnalizarPDF`)
- **Cuándo usarlo**: Cuando el usuario adjunte o mencione un PDF (especialmente con gráficos, diagramas, tablas o escaneos) y necesite analizarlo a fondo sin perder contexto ni resumir.
- **Qué hace**: Divide el PDF en bloques de 3 páginas, los sube a Google File API usando `gemini-3.5-flash-lite` (configurado en `C:\Tools\.env`), transcribe literalmente palabra por palabra e inserta descripciones técnicas exhaustivas de cada imagen (`[IMAGEN: ...]`), eliminando luego el archivo remoto.
- **Comando**:
  ```powershell
  py -3.14 "C:\Tools\AnalizarPDF\analizar_pdf.py" "<ruta_archivo_o_carpeta>"
  ```
- **Salida**: Genera `<nombre_original>_contexto.md` en la misma carpeta del PDF. Una vez termine el comando, lee ese archivo `.md` para responder al usuario.

## 2. Convertir Documentos a Markdown con Privacidad (`ConvertirMD`)
- **Cuándo usarlo**: Conversión rápida local (sin consumir cuota de API de IA) de `.pdf`, `.docx`, `.pptx`, `.xlsx`, `.csv`, `.html` o `.txt` a `.md`, aplicando censura automática de nombres propios (`[ELIMINADO]`) insensible a tildes y orden de apellidos.
- **Comando**:
  ```powershell
  py -3.14 "C:\Tools\ConvertirMD\convertir_md.py" "<ruta_archivo_o_carpeta>"
  ```
- **Salida**: Genera `<nombre_original>.md` en la misma carpeta sin sobrescribir archivos previos.

## 3. Unir Documentos Multiformato en un único PDF (`UnirPDFs`)
- **Cuándo usarlo**: Cuando el usuario pida combinar o fusionar múltiples archivos (`.pdf`, `.doc`, `.docx`, `.ppt`, `.pptx`, `.md`) o una carpeta entera en un solo PDF ordenado naturalmente.
- **Comando**:
  ```powershell
  py -3.14 "C:\Tools\UnirPDFs\unir_pdfs.py" "<rutas_archivos_o_carpeta>"
  ```
- **Salida**: Genera `Docs_Merge.pdf` en el directorio padre de la carpeta o archivos procesados (`/raiz/carpeta` → `/raiz/Docs_Merge.pdf`).

## 4. Renombrador Inteligente de PDFs con IA (`RenombradorPDF`)
- **Cuándo usarlo**: Cuando el usuario pida organizar o renombrar artículos/documentos PDF bajo el estándar `ApellidoAño_TemaCorto.pdf`.
- **Comando**:
  ```powershell
  py -3.14 "C:\Tools\RenombradorPDF\renombrador_pdfs.py" "<rutas_archivos_o_carpeta>"
  ```
- **Salida**: Crea copias renombradas dentro de `<CarpetaOrigen>_Renombrados\` sin modificar ni borrar los PDFs originales.
