# Plantillas de briefs para subagentes especializados

Adapta las rutas, URLs y credenciales de prueba al proyecto antes de invocar cada subagente con `invoke_subagent`.

---

## 1. Auditor Web UX, Móvil y Accesibilidad (`TypeName: "browser"`, `Model: "flash"`)

```text
Audita la aplicación web corriendo en <URL_LOCAL> (instancia temporal de pruebas con datos de ejemplo y sin APIs de pago).

Flujo a verificar:
1. Acceso público (si existe): título de pestaña, portada, enlaces legales/públicos y formulario de acceso.
2. Autenticación (si existe): iniciar sesión con <USUARIO_DEMO> / <CLAVE_DEMO>.
3. Recorrer las vistas principales en escritorio (1280x800) y móvil (375x812), en tema claro y tema oscuro:
   - Verificar ausencia de desborde horizontal (`document.documentElement.scrollWidth <= window.innerWidth`).
   - Verificar botones, formularios, modales/paneles (apertura, cierre con Escape, foco visible) e imágenes sin 404.
   - Capturar cualquier error de consola JS o respuesta HTTP 4xx/5xx inesperada.

Condición de cierre: devuelve un informe conciso solo en texto clasificando hallazgos reales en Graves, Medios y Leves, con ruta, viewport y evidencia exacta. Incluye una lista breve de verificaciones correctas.
```

---

## 2. Auditor Seguridad y API (`TypeName: "research"`)

```text
Actúa como auditor de seguridad y API en el workspace <WORKSPACE>. Lee en paralelo los archivos clave de routers, autenticación, clientes HTTP salientes y middlewares:
<LISTA_DE_ARCHIVOS>

Busca exclusivamente vulnerabilidades y fallos reales (evita falsos positivos):
1. Clientes HTTP salientes: ¿siguen redirecciones 3xx que puedan filtrar cookies/tokens o permitir SSRF? ¿Exigen HTTPS fuera de localhost? ¿Acotan el tamaño máximo de respuesta?
2. Endpoints de entrada/importación: ¿hay límites de tamaño, cantidad de elementos y longitud de claves contra DoS? ¿Se validan esquemas antes de escribir?
3. Autorización y aislamiento: ¿puede un usuario leer o modificar datos de otro? ¿Hay fugas de rutas internas del servidor o errores 500 evitables?
4. Middlewares: CSP, CORS/mismo origen, rate limiting y manejo seguro de sesiones/cookies.

Devuelve hallazgos reales clasificados en Grave, Medio y Leve con archivo, línea exacta, riesgo y solución concreta.
```

---

## 3. Auditor Desktop y Empaquetado (`TypeName: "research"`)

```text
Actúa como auditor de la aplicación de escritorio en el workspace <WORKSPACE>. Lee en paralelo los archivos de arranque, entorno, servidor embebido, puente nativo, build y empaquetador:
<LISTA_DE_ARCHIVOS>

Audita concretamente:
1. Empaquetado (PyInstaller / Electron / Tauri / Inno Setup / DMG): ¿se incluyen todos los estáticos, fuentes, iconos y módulos nuevos? ¿El instalador maneja procesos en uso al actualizar?
2. Ciclo de vida (abrir/cerrar): ¿hay condiciones de carrera entre hilos de inicio, servidor embebido y tareas de cierre? ¿Se limpian variables de entorno heredadas del sistema o del CWD?
3. Puente nativo y descargas: ¿las rutas de descarga/apertura restringen carpeta y extensiones seguras? ¿El actualizador verifica integridad (SHA-256) y valida redirecciones?

Devuelve hallazgos reales clasificados en Grave, Medio y Leve con archivo, línea exacta y solución concreta.
```

---

## 4. Auditor CLI y Arquitectura (`TypeName: "research"`)

```text
Actúa como auditor de CLI y arquitectura en el workspace <WORKSPACE>. Lee en paralelo los puntos de entrada de la CLI y los servicios principales del núcleo:
<LISTA_DE_ARCHIVOS>

Audita concretamente:
1. Arquitectura y contratos: ¿el dominio/núcleo permanece libre de I/O directo, prints, configuración global o imports de infraestructura/UI?
2. Consistencia de la CLI: ¿los comandos reflejan las funcionalidades recientes del núcleo? ¿Los códigos de salida ante error son consistentes (distintos de 0)?
3. Casos borde del núcleo: deserialización ante `null` o JSON corrupto, idempotencia, comparaciones con cadenas vacías, límites de colecciones y tipado.

Devuelve hallazgos reales clasificados en Grave, Medio y Leve con archivo, línea exacta y recomendación concreta.
```

---

## 5. Auditor Datos y Rendimiento (`TypeName: "research"`) *(opcional para proyectos con BD)*

```text
Actúa como auditor de persistencia y rendimiento en el workspace <WORKSPACE>. Lee en paralelo los repositorios, migraciones y consultas principales:
<LISTA_DE_ARCHIVOS>

Busca:
1. Consultas N+1, copias completas innecesarias en memoria bajo locks globales o falta de índices.
2. Operaciones leer-modificar-escribir sin transacción ni bloqueo atómico.
3. Migraciones destructivas o falta de respaldos ante corrupción de datos.

Devuelve hallazgos reales clasificados en Grave, Medio y Leve con archivo, línea exacta y solución concreta.
```
