---
name: revision-academica-10
description: >-
  Revisión académica imparcial e iterativa para trabajos, informes, talleres,
  casos de estudio y actividades de cualquier materia universitaria. Audita
  alineación con la consigna y material de clase, consistencia técnica interna
  y formato editorial, calificando estrictamente sobre 10 y corrigiendo en
  bucle hasta alcanzar 10/10 verificado en disco. Úsala cuando el usuario pida
  revisar, calificar, auditar o mejorar una tarea/entregable académico.
---

# Revisión Académica Imparcial hasta 10/10

Procedimiento generalizado para auditar y perfeccionar cualquier entregable académico (ingeniería, ciencias, programación, redes, ensayos, informes, casos de estudio) con **imparcialidad total** y verificación real sobre archivo.

## 1. Recolección de insumos (antes de opinar)

1. **Entregable actual:** leer el archivo real en disco (`.docx`, `.pdf`, `.md`, código, etc.). Si está bloqueado por Word/Excel, avisar al usuario para que lo guarde y cierre antes de editarlo.
2. **Consigna y requisitos de entrega:** obtener el enunciado exacto, entregables obligatorios, formato requerido y fecha límite (si aplica en UTMACH, consultar `evea_get_task_detail` mediante la skill `utmach`).
3. **Material de referencia de clase:** diapositivas, guías, sílabo o apuntes provistos por el usuario para verificar pertinencia temática.

## 2. Principios de Imparcialidad Total

* **Cero condescendencia:** evaluar como un docente/ingeniero calificador estricto, no como el autor del texto. Nunca inflar notas ni omitir defectos para "quedar bien".
* **Separación autor vs. evaluador (anti-sesgo):** cuando el agente edite el documento para corregir fallos, la re-evaluación debe hacerse **releyendo el archivo completo desde cero** (y preferiblemente delegando la calificación a un subagente independiente con `invoke_subagent` usando los roles de [actores.md](./references/actores.md) para eliminar el sesgo de confirmación).
* **Evidencia verificable:** todo defecto señalado debe citar sección, tabla, página o línea exacta. En matrices, grafos, cálculos o código, **verificar programáticamente** con un script (Python) siempre que sea posible.
* **Respeto al formato del usuario:** al corregir documentos `.docx`, modificar sobre el archivo base o una copia `vN` preservando encabezados institucionales, estilos, tablas y fuentes.

## 3. Arquitectura de Actores

Para cada ronda de evaluación, aplicar los **3 actores independientes** definidos en [actores.md](./references/actores.md):

1. **Actor A — Auditor de Consigna y Pertinencia:** comprueba cobertura del 100 % de los entregables pedidos y alineación con lo visto en clase (sin temas ajenos ni omisiones clave).
2. **Actor B — Evaluador Técnico-Disciplinar Imparcial:** audita rigor conceptual, exactitud de cálculos/código/diagramas, consistencia cruzada entre secciones y tablas, y emite la nota estricta sobre 10 según [rubrica.md](./references/rubrica.md).
3. **Actor C — Corrector Editorial y de Formato:** detecta títulos faltantes, párrafos duplicados, numeración rota, contradicciones en encabezados/leyendas y problemas visuales antes de exportar a PDF.

> Para revisiones profundas o cuando se hayan aplicado múltiples ediciones, invocar a los actores en paralelo como subagentes (`research` o `self`) pasándoles únicamente la ruta del archivo, la consigna y el material de clase — sin mostrarles el historial de ediciones previas.

## 4. Bucle Iterativo hasta 10/10

Ejecutar este ciclo hasta cumplir la condición de parada (**máximo 5 rondas**):

1. **Auditar (Ronda $k$):** ejecutar los 3 actores sobre el archivo actual en disco.
2. **Calificar:** construir la tabla de rúbrica sobre **10.0 puntos** ([rubrica.md](./references/rubrica.md)) y clasificar hallazgos en:
   * **Críticos** (errores conceptuales, contradicciones graves, entregables faltantes).
   * **Moderados** (inconsistencias entre tablas/secciones, omisiones de clase, rigor incompleto).
   * **Menores** (formato, viñetas, ortografía, claridad).
3. **Evaluar condición de parada:**
   * **Si nota = `10.0 / 10` Y `0` críticos Y `0` moderados Y `0` errores de formato:** detener el bucle y emitir el veredicto final de aprobación para entrega.
   * **Si el usuario solo pidió diagnóstico** (sin autorizar edición todavía): presentar el informe imparcial, la nota actual y las correcciones concretas, y preguntar si desea aplicarlas.
   * **Si el usuario autorizó corregir/iterar hasta 10/10:** pasar al paso 4.
4. **Corregir:** aplicar todas las correcciones priorizadas (Críticos → Moderados → Menores) y guardar el archivo.
5. **Verificar en disco:** releer el archivo guardado (estructura completa + validación automática de tablas/cálculos/enlaces) y volver al paso 1 (Ronda $k+1$).

Si tras 5 rondas no se alcanza `10/10` (por ejemplo, falta información que solo el estudiante tiene, como capturas reales de laboratorio o datos propios), detener el bucle e informar exactamente qué dato externo bloquea el puntaje perfecto.

## 5. Formato de Salida al Usuario

Al cerrar (o al pausar para aprobación), presentar de forma concisa:
1. **Veredicto y nota final (`/10`)** con tabla de rúbrica por criterio.
2. **Resumen de rondas ejecutadas** (ej. Ronda 1: 7.8/10 → Ronda 2: 9.2/10 → Ronda 3: 10/10).
3. **Confirmación de requisitos de entrega** (archivo/formato exacto a subir y checklist final).
