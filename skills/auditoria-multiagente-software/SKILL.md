---
name: auditoria-multiagente-software
description: >-
  Audita cualquier proyecto de software (web, API, desktop, móvil, CLI o
  librería) desplegando una ronda paralela de subagentes especializados por
  superficie (UX/navegador real, Seguridad/API, Desktop/empaquetado, CLI,
  Arquitectura y Datos), consolidando hallazgos reales por severidad (Grave,
  Medio, Leve) en un informe local y corrigiendo sistemáticamente los fallos
  críticos con tests verificados antes de una release o cambio mayor. Úsala
  cuando el usuario pida auditar, revisar a fondo o desplegar agentes sobre un
  proyecto de software.
---

# Auditoría Multiagente para Proyectos de Software

Procedimiento generalizado para ejecutar rondas de auditoría técnica y funcional en **cualquier proyecto de software** combinando múltiples subagentes especializados en paralelo, eliminando sesgos y corrigiendo los hallazgos reales con pruebas automatizadas.

## 1. Reglas de seguridad e higiene (obligatorias antes de empezar)

1. **Nunca tocar datos de producción ni gastar cuotas reales:**
   - Si el proyecto usa datos locales, base de datos o APIs de pago (LLMs, pagos, correo), levantar siempre un **entorno temporal aislado** (copia de datos de ejemplo/fixtures, base efímera y claves externas vacías/simuladas), salvo que el usuario autorice explícitamente pruebas con credenciales reales.
2. **Aislamiento de informes locales:**
   - Guardar los informes consolidados en `docs/revision_agentes/rondaN/resumen.md` (o similar) y comprobar que dicha carpeta esté en `.gitignore` si el repositorio es público y no se desean versionar reportes internos.
3. **Cero falsos positivos ni cambios sin reproducir:**
   - Exigir a cada subagente archivo, línea exacta y evidencia reproducible.
   - Antes de corregir un hallazgo, verificarlo en el código o reproducirlo con un test.
4. **Rama dedicada para correcciones:**
   - Crear una rama descriptiva (ej. `fix/auditoria-rondaN`) para aplicar las correcciones sin ensuciar `main`, y respetar si el usuario pide dejar los commits en local o subirlos.

---

## 2. Fase 1 — Detección de superficies y selección de subagentes

Antes de lanzar agentes, inspeccionar la estructura del repositorio para elegir **solo los roles que aplican** (habitualmente entre 3 y 5 en paralelo):

| Superficie detectada | Subagente recomendado | Tipo / Modelo | Foco principal |
| :--- | :--- | :--- | :--- |
| Frontend web (React, Vue, Next, HTML/SPA) | **Auditor Web UX, Móvil y a11y** | `browser` (`Model: "flash"`) | Recorrido real en escritorio (`1280×800`) y móvil (`375×812`), tema claro/oscuro, consola JS, errores HTTP 4xx/5xx, desbordes horizontales, foco y accesibilidad |
| Backend / API HTTP / Auth / Sync | **Auditor Seguridad y API** | `research` | Autenticación, aislamiento multi-usuario, SSRF/redirecciones con cookies, DoS/límites de tamaño, CSRF/origen, validación de entrada, fuga de rutas o errores 500 |
| App Desktop (PyInstaller, Electron, Tauri, Qt) | **Auditor Desktop y Empaquetado** | `research` | Arranque/cierre limpio, condiciones de carrera, recursos empaquetados, instalador/actualizador (hashes, archivos en uso), rutas de SO, puente nativo y modo offline |
| CLI / Scripts de terminal | **Auditor CLI y Ergonomía** | `research` + ejecución en carpeta temporal | Comandos `--help`, códigos de salida consistentes (`!= 0` en error), paridad con el núcleo, mensajes claros y compatibilidad de shell (PowerShell/Bash) |
| Núcleo / Dominio / Múltiples capas | **Auditor Arquitectura y Concurrencia** | `research` | Contratos entre capas (hexagonal/clean), ausencia de I/O en dominio, serialización/deserialización ante `null`/corrupción, locks y casos borde |
| Base de datos / Consultas pesadas | **Auditor Datos y Rendimiento** | `research` | Índices, N+1, migraciones reversibles, transacciones atómicas y copias de seguridad |

Consulta las plantillas de brief listas para usar en [briefs-roles.md](./references/briefs-roles.md).

---

## 3. Fase 2 — Preparación y despliegue paralelo

1. **Si hay subagente `browser`:**
   - Levantar primero el servidor local en un puerto dedicado con datos temporales y sin claves externas (`IsDaemon: true`), verificar que responde y **solo entonces** invocar al subagente `browser`.
   - Recordar que el mensaje `BROWSER_HOST_FACTS` del host es la fuente de verdad de orígenes visitados/bloqueados; nunca afirmar hallazgos no respaldados.
2. **Si hay CLI o scripts ejecutables:**
   - Correr comandos no destructivos (`--help`, `stats`, `status`, dry-run) sobre una carpeta temporal con datos de ejemplo.
3. **Lanzamiento simultáneo:**
   - Invocar todos los subagentes seleccionados **en paralelo en un mismo turno** usando `invoke_subagent`, indicando a los subagentes de código:
     - Leer archivos completos en paralelo (`<= 800` líneas) y devolver únicamente texto conciso.
     - Clasificar estrictamente en **Grave**, **Medio** y **Leve** (evitando relleno o sugerencias puramente estilísticas).
   - Esperar reactivamente a que lleguen todos los reportes (sin hacer polling en bucle).
4. **Cierre del entorno temporal:**
   - En cuanto termine el subagente `browser`, detener el servidor temporal (`manage_task(kill)`).

---

## 4. Fase 3 — Consolidación del informe

Unificar todos los reportes en `docs/revision_agentes/rondaN/resumen.md` siguiendo [plantilla-informe.md](./references/plantilla-informe.md):

1. **Deduplicar** hallazgos repetidos entre dos subagentes (anotando qué roles coincidieron).
2. **Asignar IDs secuenciales** (`RN-G01`, `RN-M01`, `RN-L01`) y severidad real:
   - **Grave:** pérdida de datos, vulnerabilidad de seguridad (fuga de credenciales/cookie, SSRF, bypass de auth, DoS), crash/500 en flujo principal o corrupción de estado.
   - **Medio:** fallo funcional en caso borde, carrera de concurrencia menor, incoherencia entre capas, problema serio de usabilidad/empaquetado o falta de validación.
   - **Leve:** detalle visual menor, deuda técnica sin impacto funcional inmediato, mejoras de tipado o ergonomía.
3. Registrar siempre una sección explícita **«Qué no cubrió esta ronda»** (ej. IA real, despliegue en nube, hardware externo).

---

## 5. Fase 4 — Corrección sistemática y verificación

1. **Alcance por defecto (salvo indicación distinta del usuario):**
   - Corregir **todos los Graves y Medios** + los **Leves triviales** que no introduzcan riesgo.
   - Diferir mejoras mayores de diseño/refactor a `PENDIENTES.md` o backlog.
2. **Disciplina de corrección:**
   - Cada hallazgo Grave o Medio corregido debe traer **su propio test automatizado** (unitario o de integración) que falle sin el arreglo y pase con él.
   - Agrupar las correcciones en bloques lógicos coherentes y actualizar el estado en `docs/revision_agentes/rondaN/resumen.md` (`Pendiente` → `Corregido`).
3. **Verificación integral obligatoria antes de cerrar:**
   - Ejecutar linters, formateadores, chequeos de contratos/arquitectura, tests unitarios/integración y build de producción de todas las capas tocadas.
   - Confirmar `git status` limpio (sin archivos temporales ni reportes gitignored añadidos por error).
   - Reportar al usuario: tabla de hallazgos encontrados vs. corregidos, resultados reales de cada verificación, qué **no** se verificó y estado de la rama (commits en local o subidos según lo pedido).
