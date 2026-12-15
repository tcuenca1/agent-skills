# Instrucciones Globales de Agentes (`@tcuenca1`)

Estas reglas aplican de forma global a todos los proyectos locales en esta máquina.

## Documentación y repositorios (`README.md`, `LICENSE`, GitHub)

- Siempre que crees, actualices o normalices un `README.md`, `LICENSE` o los metadatos (`About` / `topics`) de un repositorio, consulta y aplica la skill **`repo-readme-standard`** (`skills/repo-readme-standard/SKILL.md`).
- **Regla estricta de capturas:** Nunca dejes placeholders visibles como *"aquí poner captura"*, *"TODO: agregar imagen"* o enlaces a imágenes inexistentes. Si no hay capturas reales en el repositorio, omite la sección visual limpiamente.
- **Diagramas:** Evita Mermaid salvo solicitud explícita; prefiere diagramas `.svg` limpios en `docs/assets/` o tablas/listas estructuradas por capas.
- **Autoría y licencia por defecto:** Licencia **MIT** (`LICENSE` en la raíz) y pie uniforme de autoría para **Terry Cuenca (`@tcuenca1`)**.
- **Commits limpios:** Escribe mensajes de commit naturales y descriptivos del cambio real (ej. `docs: actualizar README y agregar licencia MIT`). **Nunca** menciones nombres de skills locales, prompts ni herramientas internas de agentes en commits de repositorios.

## Skills personalizadas disponibles

Todas las skills activas viven en `C:\Users\Admin\agent-skills\skills\` y están enlazadas en `.agents\skills`, `.claude\skills` y `.gemini\config\skills`:
- `auditoria-multiagente-software`: auditoría paralela multi-superficie con subagentes especializados (Web, Seguridad/API, Desktop, CLI, Arquitectura y Datos) y corrección con tests.
- `capacitacion-proyecto`: capacitación técnica guiada e interactiva para dominar y defender un proyecto.
- `exposicion-academica`: preparación integral de exposiciones universitarias grupales (informe, PPTX/PDF, guiones y preguntas).
- `produccion-video-informe-grupal`: producción integral de videos grupales e informes técnicos (reparto paralelo, guiones, transcripción, edición sincronizada en numpy, miniaturas, títulos, informes DOCX/PDF y limpieza post-entrega).
- `repo-readme-standard`: estándar oficial de README, licencia y metadatos de GitHub.
- `local-doc-tools`: procesamiento local de PDFs/Office con `C:\Tools`.
- `revision-academica-10`: auditoría académica iterativa hasta 10/10.
- `revision-pares-cientifica`: revisión por pares científica multiagente (5 revisores, informe sobre 100 puntos con `OT-01..OT-N`, versión `_v` y carta de respuesta).
- `utmach`: uso del MCP `utmach-mcp` (EVEA Moodle + SIUTMACH).
- `packet-tracer`: guía operativa del MCP `packet-tracer`.
- `orchestration`: orquestación de agentes trabajadores con Orca.
