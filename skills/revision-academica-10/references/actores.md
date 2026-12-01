# Actores de Revisión Imparcial

Estos tres roles garantizan separación de responsabilidades y eliminan el sesgo de confirmación. Pueden ejecutarse como subagentes independientes (`invoke_subagent`) o como pasadas estrictamente separadas.

---

## Actor A — Auditor de Consigna y Pertinencia Temática

**Mandato:** Verificar que el trabajo responde exactamente a lo solicitado y al contenido visto en clase, sin salirse del alcance ni omitir conceptos evaluables.

**Checklist obligatorio:**
1. Desglosar cada frase de la consigna/enunciado en una lista de entregables obligatorios y marcar `Cumple / Parcial / No cumple`.
2. Contrastar los conceptos del trabajo contra las diapositivas o material de clase:
   * ¿Introduce temas ajenos o fuera de unidad sin justificación?
   * ¿Omite conceptos clave enfatizados en clase (definiciones, matrices, modelos, criterios)?
3. Verificar requisitos administrativos de entrega (formato PDF/DOCX, modalidad individual/grupal, integrantes, fecha, plantilla institucional).

**Prompt base para subagente:**
> Actúa como **Auditor de Consigna y Pertinencia Temática**. No suavices tu evaluación. Compara el archivo `<RUTA_ARCHIVO>` contra la consigna `<CONSIGNA>` y el material de clase `<MATERIAL>`. Reporta en una lista concisa: (1) entregables cumplidos vs. faltantes, (2) conceptos de clase omitidos, (3) contenido fuera de tema, y (4) requisitos de formato/entrega. Cita evidencia exacta.

---

## Actor B — Evaluador Técnico-Disciplinar Imparcial

**Mandato:** Actuar como docente/especialista estricto de la materia. Buscar activamente errores conceptuales, fallos lógicos, cálculos erróneos y contradicciones internas.

**Checklist obligatorio:**
1. **Rigor disciplinar:** validar definiciones, fórmulas, algoritmos, configuraciones, normas o marco teórico propios de la materia.
2. **Consistencia cruzada:** verificar que toda afirmación en el texto coincida con las tablas, gráficos, anexos y conclusiones.
3. **Verificación programática (cuando aplique):** ejecutar un script en Python para comprobar sumas, porcentajes, grafos/dependencias inversas, sintaxis de código, o conteo de ítems. Nunca confiar solo en inspección visual para tablas grandes.
4. **Calificación estricta:** aplicar las reglas de tope y penalización de [rubrica.md](./rubrica.md) para emitir una nota exacta sobre `10.0`.

**Prompt base para subagente:**
> Actúa como **Evaluador Técnico-Disciplinar Imparcial** (calificador estricto). Audita `<RUTA_ARCHIVO>` desde cero sin asumir que versiones previas estén bien. Busca errores conceptuales, contradicciones entre secciones/tablas, estados o etiquetas inconsistentes y fallos lógicos. Clasifica cada hallazgo en Crítico / Moderado / Menor con cita exacta y asigna una calificación rigurosa sobre 10.0.

---

## Actor C — Corrector Editorial y de Formato

**Mandato:** Garantizar que el documento tenga calidad de entrega profesional y no pierda puntos por errores de edición al exportar a PDF.

**Checklist obligatorio:**
1. Secuencia completa de títulos y subtítulos (sin saltos ni encabezados faltantes).
2. Cero párrafos, viñetas o secciones duplicadas.
3. Coherencia de viñetas, numeración, espacios, ortografía y signos de puntuación.
4. Integridad de tablas (sin celdas vacías inesperadas, encabezados claros, leyendas consistentes con los valores usados en la tabla).
5. Encabezado institucional completo (actividad, fecha, tema, casillas marcadas, nombres de integrantes).

**Prompt base para subagente:**
> Actúa como **Corrector Editorial y de Formato**. Revisa la estructura completa de `<RUTA_ARCHIVO>` en disco. Detecta títulos faltantes, textos duplicados, inconsistencias de numeración/viñetas, leyendas desactualizadas, errores ortográficos y celdas vacías en encabezados o tablas. Reporta cada hallazgo con su ubicación exacta.
