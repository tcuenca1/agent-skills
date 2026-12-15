# Agent Skills

[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-blue.svg?style=flat)](./LICENSE)
[![PowerShell](https://img.shields.io/badge/PowerShell-5.1%2B-5391FE.svg?style=flat)](https://learn.microsoft.com/powershell/)
[![Agent Skills](https://img.shields.io/badge/Skills-11%20activas-6E56CF.svg?style=flat)](./skills)

Repositorio privado y fuente única de verdad para mis **skills personalizadas de agentes de IA** (Antigravity, Claude Code, Codex, etc.).

Todas las carpetas de agentes locales apuntan a `skills/` mediante *directory junctions* generados por `sync-links.ps1`, evitando copias duplicadas o desfasadas al cambiar entre agentes.

---

## Catálogo de skills (`skills/`)

| Skill | Carpeta | Qué hace | Extras incluidos |
| :--- | :--- | :--- | :--- |
| **Auditoría Multiagente Software** | `skills/auditoria-multiagente-software/` | Audita cualquier proyecto de software (web, API, desktop, móvil, CLI o librería) desplegando subagentes especializados en paralelo (UX/navegador real, Seguridad/API, Desktop, CLI, Arquitectura y Datos), consolidando hallazgos por severidad y corrigiendo los críticos con tests antes de una release. | `references/briefs-roles.md`, `references/plantilla-informe.md` |
| **Capacitación Proyecto** | `skills/capacitacion-proyecto/` | Capacitación técnica guiada e interactiva sobre un proyecto existente (software con código, teórico/analítico o híbrido) para dominar su arquitectura, flujo, decisiones de diseño y defensa sin memorizar documentación ni leer todo línea por línea. | — |
| **Exposición Académica** | `skills/exposicion-academica/` | Guía paso a paso para preparar exposiciones universitarias grupales completas: informe interno en PDF (Times New Roman), diapositivas formales en PPTX editable y PDF verificado visualmente, guiones TXT por integrante, guía práctica de demo y banco de preguntas en PDF por integrante. | — |
| **Local Doc Tools** | `skills/local-doc-tools/` | Automatiza el procesamiento documental local con las herramientas en `C:\Tools` (`py -3.14`): transcripción/análisis de PDFs con imágenes a Markdown sin resumir, conversión Office/PDF a Markdown con censura de privacidad, fusión de PDFs y renombrado inteligente de lotes académicos. | — |
| **Orchestration** | `skills/orchestration/` | Orquesta agentes trabajadores separados con **Orca** (`orca-cli`): DAGs de tareas, delegación entre distintos agentes (ej. Codex desde Claude), workspaces/worktrees aislados, supervisión y control de terminales. | — |
| **Packet Tracer** | `skills/packet-tracer/` | Guía operativa para el servidor MCP **`packet-tracer`** (`pt_*`, 96 herramientas): diseño, despliegue en vivo, configuración IOS (ACL, NAT, VLAN, HSRP, BGP, QoS, EtherChannel, voz CME, Wi-Fi), lectura/verificación de topologías y Script Engine JS en Cisco Packet Tracer. | `reference/tools.md`, `reference/script-engine-api.md`, `reference/rough-edges.md` |
| **Producción Video e Informe Grupal** | `skills/produccion-video-informe-grupal/` | Flujo integral para producir videos grupales e informes técnicos/académicos: reparto paralelo de roles, guiones para WhatsApp, transcripción con marcas de tiempo, ensamblaje de video sincronizado en numpy, miniaturas/títulos con capítulos, informes DOCX/PDF desde plantilla y limpieza post-entrega. | `references/config.ejemplo.json`, `references/exportar_pdf.ps1`, `scripts/{build,gfx,transcribe,verify_sync}.py` |
| **Repo README Standard** | `skills/repo-readme-standard/` | Estándar oficial de `@tcuenca1` para redactar y normalizar `README.md`, `LICENSE` y metadatos (About/topics) en GitHub: badges uniformes, cero placeholders de capturas, preferencia por SVG/tablas sobre Mermaid y bloque estándar de autoría/licencia. | `references/template.md` |
| **Revisión Académica 10** | `skills/revision-academica-10/` | Auditoría académica imparcial e iterativa para trabajos, informes, talleres y casos de estudio universitarios. Evalúa alineación con la consigna, consistencia técnica y formato editorial sobre 10, corrigiendo en bucle hasta alcanzar 10/10 verificado en disco. | `references/actores.md`, `references/rubrica.md` |
| **Revisión por Pares Científica** | `skills/revision-pares-cientifica/` | Revisión por pares externa, rigurosa y multiagente de inicio a fin para artículos científicos, revisiones sistemáticas PRISMA 2020 y proyectos de investigación. Despliega 5 revisores especializados (Metodología, Rigor Técnico, Métricas/Tablas, Originalidad/Brechas y Editorial/APA 7), emite informe formal sobre 100 puntos con observaciones `OT-01..OT-N` y genera versión `_v` corregida con carta de respuesta punto por punto. | `references/agentes-revisores.md`, `references/rubrica-100.md` |
| **UTMACH** | `skills/utmach/` | Guía de agente para el servidor MCP **`utmach-mcp`** (EVEA Moodle + SIUTMACH, solo lectura): consultas de cursos, tareas, calificaciones oficiales (70% proceso / 30% examen), materiales, horarios, asistencias y avance de malla en la Universidad Técnica de Machala. | — |

---

## Estructura del repositorio

```text
agent-skills/
├── global/
│   └── AGENTS.md            # Instrucciones globales (enlazadas a CLAUDE.md, GEMINI.md y AGENTS.md)
├── skills/                  # Skills activas (se sincronizan con todos los agentes)
│   ├── auditoria-multiagente-software/
│   ├── capacitacion-proyecto/
│   ├── exposicion-academica/
│   ├── local-doc-tools/
│   ├── orchestration/
│   ├── packet-tracer/
│   ├── produccion-video-informe-grupal/
│   ├── repo-readme-standard/
│   ├── revision-academica-10/
│   ├── revision-pares-cientifica/
│   └── utmach/
├── drafts/                  # Bases o skills en experimentación (no se enlazan todavía)
├── sync-links.ps1           # Script de sincronización hacia .agents, .claude y .gemini
└── README.md
```

---

## Uso y sincronización

### Enlazar skills en este equipo (o en uno nuevo)
Ejecuta desde PowerShell dentro del repositorio (no requiere permisos de administrador porque usa *directory junctions*):

```powershell
.\sync-links.ps1
```

Por defecto enlaza todas las carpetas de `skills/` en:
* `%USERPROFILE%\.agents\skills`
* `%USERPROFILE%\.claude\skills`
* `%USERPROFILE%\.gemini\config\skills`

*(No toca ni borra carpetas administradas por otros clientes, como `.claude\skills\synced`.)*

### Flujo recomendado para modificar o crear una skill
1. **Ajuste rápido a una skill existente:** edita directamente en `skills/<nombre>/SKILL.md` (el cambio se refleja al instante en todos tus agentes) y haz `git commit && git push`.
2. **Experimentar sobre una base sin romper la activa:** crea una rama o copia la base a `drafts/<nombre>/`; cuando esté lista, muévela a `skills/` y corre `.\sync-links.ps1`.

---

## Licencia y autoría

Distribuido bajo licencia **MIT**. Consulta el archivo [LICENSE](./LICENSE) para más detalles.

Desarrollado por **Terry Cuenca** ([@tcuenca1](https://github.com/tcuenca1)).
