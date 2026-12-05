---
name: repo-readme-standard
description: >-
  Estándar oficial de Terry Cuenca (@tcuenca1) para redactar, normalizar y auditar
  archivos README.md, LICENSE y metadatos (About/topics) en repositorios de GitHub.
  Úsala siempre que se cree un proyecto nuevo, se publique un repositorio o se pida
  documentar, pulir o normalizar un README.md.
---

# Estándar Oficial de README y Documentación (`@tcuenca1`)

Esta skill define el formato consistente para los repositorios públicos de **Terry Cuenca (`@tcuenca1`)**. El contenido siempre debe ser específico y fiel al código real del proyecto, pero manteniendo una estructura, tono y presentación visual uniformes.

## Reglas editoriales obligatorias

1. **Cero placeholders visibles:**
   - **NUNCA** escribas textos como *"Aquí poner captura"*, *"TODO: agregar imagen"*, *"Próximamente capturas"* o enlaces rotos a imágenes inexistentes.
   - Si el proyecto aún no tiene capturas o diagramas gráficos reales en el repositorio, **omite la sección visual** por completo.
2. **Idioma y tono:**
   - Por defecto en **español técnico claro y directo** (o inglés si el proyecto es open-source internacional y el usuario lo indica).
   - Evitar relleno corporativo o frases genéricas; ir directo a qué hace el proyecto, qué problema resuelve y cómo se ejecuta.
3. **Diagramas:**
   - Preferir diagramas vectoriales limpios (`.svg` hechos en Excalidraw, draw.io o SVG propio) guardados en `docs/assets/`.
   - **Evitar diagramas Mermaid** salvo que el usuario los pida explícitamente. Cuando no exista un SVG todavía, explicar la arquitectura con una **lista estructurada por capas** o una **tabla de componentes** clara.
4. **Badges uniformes:**
   - Estilo `flat` (`?style=flat`) de Shields.io, **siempre clicables** (con enlace), colocados en una sola fila inmediatamente debajo del título `# Nombre del Proyecto`.
   - El **primer badge** debe ser siempre la licencia en español: `[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-blue.svg?style=flat)](./LICENSE)`.
   - Máximo 3–5 badges relevantes: **Licencia**, **Stack / Lenguaje principal**, **Runtime / Versión mínima** (y protocolo/estándar o npm/CI si aplica).
5. **Separadores y encabezados uniformes:**
   - Colocar una línea horizontal `---` **antes de cada sección `##`** para mantener consistencia visual.
   - Respetar los nombres troncales de sección: `## Características principales`, `## Arquitectura`, `## Puesta en marcha` (con `### Requisitos` y `### Instalación y ejecución`), `## Estructura del proyecto` y `## Licencia y autoría`.
6. **Veracidad técnica:**
   - Cada comando de instalación, variable de entorno, ruta y versión debe verificarse directamente contra los archivos reales del repositorio (`package.json`, `pyproject.toml`, `flows.json`, etc.).
7. **Licencia y autoría consistentes (texto exacto):**
   - Todos los repositorios públicos deben incluir archivo `LICENSE` (por defecto **MIT**) y cerrar el `README.md` con este bloque exacto:
     ```markdown
     ---

     ## Licencia y autoría

     Distribuido bajo licencia **MIT**. Consulta el archivo [LICENSE](./LICENSE) para más detalles.

     Desarrollado por **Terry Cuenca** ([@tcuenca1](https://github.com/tcuenca1)).
     ```
   - Si el proyecto tuvo coautores, acreditarlos en la última línea manteniendo el enlace de `@tcuenca1` (ej. `Desarrollado por **Terry Cuenca** ([@tcuenca1](https://github.com/tcuenca1)) y **Juan**.`).

## Estructura modular estándar

Usa las secciones en este orden exacto (omite cualquiera que no aplique al proyecto, sin dejar encabezados vacíos):

1. **Cabecera:** `# Nombre` + fila de badges + 1 párrafo corto (2–3 líneas) explicando qué es y qué problema resuelve.
2. **Vista previa** *(solo si existen capturas o GIFs reales en `docs/assets/` o `docs/capturas/`)*.
3. **Características principales:** 4–6 bullets concretos orientados a capacidades reales.
4. **Arquitectura / Cómo funciona:** diagrama SVG (si existe) + resumen por capas/componentes o tabla de contrato (ej. tópicos MQTT, endpoints, herramientas MCP).
5. **Requisitos y puesta en marcha:** pasos mínimos copy-pasteables para ejecutarlo en local.
6. **Estructura del proyecto:** árbol corto de 1–2 niveles con comentarios claros.
7. **Licencia y autoría:** bloque unificado del autor.

Consulta la plantilla exacta en [references/template.md](references/template.md).

## Checklist de publicación en GitHub

Al normalizar un repositorio público, verificar también:
- **About (Description):** 1 frase clara (< 160 caracteres) con las palabras clave principales del proyecto.
- **Topics:** 6–10 tags relevantes en minúsculas y kebab-case.
- **Archivo `LICENSE`:** presente en la raíz (MIT por defecto).
- **Higiene:** `.gitignore` correcto, sin `.env` ni credenciales reales, sin archivos temporales o internos sueltos.
- **Mensajes de commit limpios:** usar mensajes convencionales y naturales sobre el cambio real (p. ej. `docs: actualizar README y agregar licencia MIT`), **nunca** mencionar nombres de skills locales, prompts ni herramientas internas de agentes en el historial de Git.
