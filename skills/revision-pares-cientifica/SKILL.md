---
name: revision-pares-cientifica
description: >-
  Revisión por pares externa, rigurosa y multiagente de inicio a fin para
  artículos científicos, revisiones sistemáticas (PRISMA 2020), ponencias y
  proyectos de investigación. Audita el proyecto completo (manuscrito,
  protocolo, registros de búsqueda/cribado, fuentes primarias, tablas, figuras
  y plantilla de revista) desde cinco ángulos técnicos independientes, emite un
  informe formal de arbitraje sobre 100 puntos con observaciones técnicas
  codificadas (OT-01..OT-N) y, si se solicita, aplica correcciones en una nueva
  versión (_v) junto con una carta de respuesta punto por punto. Úsala cuando
  el usuario pida revisar un artículo científico, simular una revisión por
  pares, auditar un proyecto de investigación o corregir observaciones de
  árbitros/revisores.
---

# Revisión por Pares Científica Multiagente (End-to-End)

Procedimiento estructurado para auditar un proyecto de artículo científico o revisión sistemática de inicio a fin con el estándar de un **revisor par externo estricto**, combinando verificación programática sobre archivos reales y una arquitectura de **5 agentes revisores especializados**.

## 1. Inventario Completo del Proyecto (antes de evaluar)

Antes de emitir cualquier juicio, inspeccionar la estructura real en disco para no evaluar el manuscrito en el vacío:

1. **Manuscrito actual:** `.docx`, `.pdf`, `.tex` o borradores `.md`. Extraer texto, tablas, estilos, encabezados/pies de página y metadatos editoriales (con Python `python-docx` / `pypdf` cuando aplique).
2. **Evidencia metodológica y de soporte:** protocolos (PRISMA/PICO/PEO), cadenas de búsqueda por base, archivos Excel/CSV de búsqueda, cribado, exclusiones o experimentos, y scripts de análisis.
3. **Fuentes primarias o fichas de extracción:** PDFs incluidos/excluidos y resúmenes estructurados para auditar **fuente a fuente** cifras, modelos, datasets y conclusiones atribuidas.
4. **Plantilla y normas de la revista destino:** plantilla `.docx`, ejemplo publicado, estilo bibliográfico (APA 7, IEEE, Vancouver) y requisitos de portada/ORCID/declaraciones.
5. **Figuras y tablas:** verificar existencia, legibilidad, leyendas, notas de siglas y coherencia con el cuerpo del texto.

## 2. Principios de Arbitraje Estricto

* **Imparcialidad absoluta:** evaluar como un árbitro externo de revista indexada, no como coautor. No suavizar fallos metodológicos ni inflar puntuaciones.
* **Prohibición de fabricar datos:** nunca inventar recuentos PRISMA, cifras experimentales, DOI ni resultados no verificados en las fuentes. Si falta evidencia documental (p. ej., lista de excluidos o puntuaciones de calidad), señalar la omisión como observación técnica mayor.
* **Trazabilidad fuente a fuente:** toda cifra clave, comparación o afirmación categórica ("bloqueo completo", "100%", "ineficaz") debe contrastarse contra el estudio primario o los datos del proyecto.
* **Separación evaluador vs. editor:** los agentes que auditan deben operar en modo **solo lectura** sin sesgo de confirmación. Si luego se generan correcciones en una nueva versión (`_vN+1`), volver a auditar el archivo final en disco.

## 3. Arquitectura Multiagente (5 Revisores Especializados)

Para proyectos completos o revisiones profundas, lanzar los **5 revisores en paralelo** mediante `invoke_subagent` (tipo `research`, solo lectura) usando los briefs de [agentes-revisores.md](./references/agentes-revisores.md):

| Agente | Rol | Qué audita en concreto |
|---|---|---|
| **R1** | **Auditor de Metodología y Auditabilidad** | Reproducibilidad de búsquedas (cadenas exactas, campos, filtros, fechas), sesgos de selección/corte por relevancia, flujo PRISMA o diseño experimental, matriz de exclusiones con códigos verificables, evaluación de calidad por estudio y reglas efectivas de ponderación. |
| **R2** | **Evaluador Técnico-Disciplinar y Trazabilidad** | Exactitud conceptual y taxonomías técnicas (p. ej., diferenciación de capas de red/protocolos), verificación fuente a fuente de cifras/modelos/datasets, detección de sobre-generalizaciones, separación entre ataque real vs. prueba acotada, y validez externa (simulación vs. emulación vs. hardware físico). |
| **R3** | **Auditor Estadístico, de Métricas y Tablas/Figuras** | Homologabilidad de métricas (evitar rangos globales entre propiedades distintas), presencia de denominadores/líneas base/repeticiones, coherencia de conteos y superposiciones (unidad de recuento explícita), precisión en costes temporales/computacionales y correspondencia texto↔tablas↔figuras. |
| **R4** | **Evaluador de Originalidad, Aporte y Brechas** | Delimitación del problema y preguntas de investigación (PICO/PEO), contraste estructurado con revisiones o trabajos previos (tabla de brechas), coherencia entre objetivos, resultados, discusión y conclusiones, y fuerza de las inferencias. |
| **R5** | **Corrector Editorial, Plantilla y Normas (APA 7)** | Integridad cronológica (fechas de número/revista vs. fechas de búsqueda o experimentos), marcadores de plantilla residuales en portada y encabezados, estilos de Word/LaTeX corruptos, cursivas y formato bibliográfico (APA 7/IEEE), correspondencia citas↔referencias, ORCID, afiliaciones y redacción. |

> **Nota operativa:** En artículos cortos o revisiones rápidas, el agente coordinador puede ejecutar los 5 ejes secuencialmente o agruparlos en 2–3 subagentes, pero **siempre** cubriendo los 5 ejes completos sin omitir ninguno.

## 4. Consolidación del Informe de Revisión por Pares

Integrar los hallazgos de los 5 revisores eliminando duplicados y generando un **Informe Formal de Revisión por Pares Externos** siguiendo la estructura y rúbrica de [rubrica-100.md](./references/rubrica-100.md):

1. **Encabezado del dictamen:** manuscrito, área, tipo de estudio, fecha y recomendación editorial con puntaje `/100`.
2. **Valoración general del manuscrito:** síntesis equilibrada de fortalezas reales y limitación central.
3. **Evaluación por los 6 criterios del formulario:** Originalidad (10), Planteamiento (10), Marco teórico (10), Metodología (35), Resultados/Discusión/Conclusiones (20) y Redacción/Presentación (15) — cada uno con *Valoración*, *Fortalezas*, *Debilidades* y *Mejoras requeridas*.
4. **Observaciones técnicas específicas (`OT-01` .. `OT-N`):** cada una con título corto, ubicación exacta (sección/página/tabla), diagnóstico técnico verificable y acción correctiva concreta.
5. **Correcciones indispensables para una nueva versión:** lista numerada accionable de requisitos bloqueantes.
6. **Matriz de calificación (`/100`) y recomendación final.**
7. **Observación confidencial para el editor** (breve síntesis de control documental para la siguiente ronda).

## 5. Flujo de Corrección y Re-evaluación (cuando el usuario pide aplicar cambios)

Si el usuario solicita corregir el artículo con base en una revisión existente o en el informe recién generado:

1. **Plan de mapeo `OT → cambio`:** mapear cada observación (`OT-01..OT-N`) y hallazgo adicional propio a secciones, tablas y anexos concretos.
2. **Generación de nueva versión (`_vN+1`):** editar sobre una copia del manuscrito original preservando plantilla, márgenes, estilos e imágenes embebidas. Actualizar también los archivos fuente del proyecto (p. ej., Excel de cribado/calidad) para mantener consistencia bidireccional.
3. **Verificación programática en disco:** ejecutar un script de comprobación que valide ausencia de marcadores de plantilla, integridad de tablas/figuras, estilos correctos, cursivas APA 7 y conteos coherentes.
4. **Carta de respuesta punto por punto (`Respuesta_Revision_Pares_vN+1.md`):** tabla de trazabilidad con cada observación del revisor, acción ejecutada y ubicación exacta en la nueva versión.
5. **Re-auditoría (opcional/recomendada):** re-evaluar la versión `_vN+1` con al menos un subagente independiente para confirmar que el puntaje supera el umbral de aceptación (`>= 90/100`) sin observaciones mayores pendientes.
