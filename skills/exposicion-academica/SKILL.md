---
name: exposicion-academica
description: >-
  Guía paso a paso para preparar exposiciones universitarias grupales completas:
  informe breve de uso interno del grupo en PDF (Times New Roman, fuente negra),
  diapositivas formales en PPTX editable y PDF verificado visualmente con gráficos
  representativos, guiones en TXT para cada integrante (y guía práctica en PDF si
  hay demostración en vivo), y banco de posibles preguntas en PDF dividido en orden
  por integrante. Usar cuando el usuario pida preparar, diseñar o actualizar una
  exposición grupal académica.
---

# Skill: Preparación Integral de Exposiciones Académicas

Esta skill estandariza el flujo completo para preparar exposiciones grupales formales, limpias y verificadas visualmente.

## 1. Recolección Inicial y Alcance

Antes de generar archivos, confirmar (o identificar del temario entregado):
- **Tema asignado exacto** (respetar los límites del temario para no invadir temas de otros grupos).
- **Integrantes en orden** y **repartición de roles**:
  - Si hay componente práctico/simulación en vivo (ej. Cisco Packet Tracer, código o laboratorio), recomendar ubicar la práctica **al final** y asignar un integrante dedicado a ejecutarla + cerrar con conclusiones, mientras los demás cubren la teoría.
- **Duración objetivo** (ej. 30–40 minutos) y **número de diapositivas por integrante**.
- **Carpeta destino** donde el usuario desea revisar los archivos (por defecto crear un subdirectorio ordenado y copiar los entregables a la ruta solicitada).

## 2. Entregables Obligatorios

### A. Informe Breve en PDF (Uso Interno del Grupo)
- **Propósito:** Resumen ejecutivo de la investigación y plan operativo de exposición **para uso interno del grupo** (no es un informe extenso de entrega formal al docente, salvo que el usuario indique lo contrario).
- **Formato obligatorio:**
  - Tipografía **Times New Roman** real (`C:\Windows\Fonts\times.ttf`, `timesbd.ttf`, `timesi.ttf`).
  - **Fuente negra pura (`#000000`)** en todo el documento (incluidos encabezados, líneas y tablas).
  - `keepWithNext=True` en todos los títulos para evitar encabezados huérfanos.
  - Extensión breve y equilibrada (idealmente 2 páginas exactas sin líneas sueltas).
- **Contenido:** Resumen técnico estructurado por subtemas, tabla de distribución de diapositivas/tiempos por integrante y checklist de coordinación previa.

### B. Gráficos Representativos + Diapositivas en `.pptx` y `.pdf`
- **Estilo por defecto:** Formal, limpio, sobrio (fondo blanco, paleta corporativa como Azul Marino `#1B365D` + Azul Acero `#2B6CB0`, relación 16:9, tipografía `Calibri` o similar).
- **Densidad visual:** Poco texto por diapositiva (frases cortas, máximo 3–4 viñetas concisas por tarjeta, tablas claras) y **2 a 3 gráficos/diagramas vectoriales** generados a 300 DPI (`matplotlib` / `Pillow`) que expliquen visualmente los conceptos clave.
- **Verificación obligatoria antes de entregar el `.pdf`:**
  1. Generar el `.pptx` editable con `python-pptx`.
  2. Exportar el `.pptx` a `.pdf` mediante PowerPoint COM (`SaveAs(pdfPath, 32)`) o LibreOffice.
  3. **Inspeccionar visualmente todas las páginas del `.pdf` generado** con `read_file` para confirmar al 100% que no hay texto cortado, imágenes superpuestas sobre tarjetas ni desbordes.
  4. Si se detecta cualquier fallo visual, corregir el `.pptx`, re-exportar el `.pdf` y volver a verificar antes de darlo por terminado.
- **Opciones de personalización:** Al finalizar la primera versión de las diapositivas, incluir un listado breve con las características usadas (fuente, paleta, fondo, proporción, diseño de portada, estructura, gráficos) y sus alternativas concretas para que el usuario pueda ajustar detalles.

### C. Guiones en `.txt` para Cada Integrante
- Crear un archivo `.txt` individual por integrante nombrado con orden y nombre real (ej. `guion_1_Nombre_Apellido.txt`).
- Incluir:
  - **Texto literal** listo para exponer de forma natural y formal.
  - **Indicaciones breves entre corchetes** sin exagerar (ej. `[Señalar el gráfico de canales]`, `[Cambiar a la Diapositiva 6]`, `[Ceder la palabra a ...]`).
- **Si hay práctica en vivo:** Crear un **guion separado** para el encargado de la práctica indicando qué decir mientras ejecuta cada paso, acompañado de una **Guía Práctica en PDF** (Times New Roman, fuente negra) con los comandos exactos, el orden de ejecución y una breve explicación técnica de cada paso.

### D. Banco de Posibles Preguntas en PDF
- Formato: **Times New Roman**, **fuente negra pura**.
- Estructura: **En orden de exposición, dividido por cada integrante** (3 a 5 preguntas técnicas probables por integrante).
- Cada pregunta debe incluir una **respuesta sugerida breve, precisa y directa** alineada con las diapositivas y la práctica.

## 3. Checklist Final de Verificación

Antes de responder al usuario, verificar:
- [ ] Todos los PDFs están en Times New Roman real y texto negro, sin páginas huérfanas.
- [ ] El `.pptx` fue convertido a `.pdf` y **todas sus diapositivas fueron revisadas visualmente** (sin solapamientos).
- [ ] Existen los `.txt` individuales para cada integrante con nombres correctos y coherentes con la numeración de diapositivas.
- [ ] Existe el PDF de posibles preguntas ordenado por integrante.
- [ ] Todos los archivos finales fueron copiados a la carpeta destino solicitada por el usuario.
