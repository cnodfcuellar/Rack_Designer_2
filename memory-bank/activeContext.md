# Active Context

## Current Work Focus
Se implementó con éxito **`M-25A: Responsive Laptop & Modo Móvil Integral (Drawers, Bottom Sheet, Filtro Lupa, Scroll Horizontal y Modales Opacos)`**, y tras la alineación del runner web, el Grupo 26 de paridad y el Grupo 27 de sincronización de memoria, la suite de integridad está en **391/391 pruebas web ejecutadas + 401/401 CLI (27 grupos, 0 fallos)**. Paridad de messages: 0 únicas en ambos sentidos. Service Worker actual: **`rack-designer-next-cache-v56`**.

El sistema cuenta ahora con:
- Off-Canvas Drawers para Catálogo (`#sidebar`) e Inspector (`#right-panel`) con backdrop oscuro (`#mobile-overlay`) y jerarquía de capas optimizada (`z-index: 10000`).
- Bottom Sheet reactivo en el panel inferior (`#bottom`), iniciando compacto a 38px y expandiéndose fluidamente a 72vh (`.sheet-expanded`).
- Filtro de tabla inferior móvil modo solo lupa (`#btn-toggle-table-search`) con popover flotante, autofoco y limpieza rápida `✕`.
- Scroll horizontal táctil fluido en la cabecera inferior (`.bottom-header`) con scrollbar delgada de 4px y menús desacoplados (`position: fixed`).
- Todas las ventanas modales adaptadas al 100% para móviles (≤ 768px y ≤ 480px), eliminando transparencias con fondo sólido `var(--bg-card)` y colapsando formularios a 1 columna.

El ciclo activo de propuestas de mejora (`mejoras.md`) ha sido formalmente concluido y archivado en [`doc/doc_md/historico/mejoras_archivadas.md`](../doc/doc_md/historico/mejoras_archivadas.md). El archivo activo de la raíz ha sido eliminado y se retiraron las reglas de recordatorio automático en `.agents/AGENTS.md`.

## Recent Changes (Octubre–Diciembre 2026)
- **[2026-12-21] Topología — Nuevo patrón de fondo «Isométrico (30°)» (SW v55 → v56):** Añadida la opción `isometric` en `index.html` (`#topo-pattern-select`) y su trazado en `js/ui/topology/TopologyRenderer.js` con líneas a ±30° en un solo `stroke()` para alinear con los skins isométricos de `assets/img/`.
- **[2026-12-21] Topología — Corregido fondo hexagonal (SW v54 → v55):** En `js/ui/topology/TopologyRenderer.js`, se rotó el ángulo de los vértices en `- Math.PI / 6` (30°) para alinear la orientación *pointy-top* con la grilla `hexW/hexH` y lograr teselado tipo panal sin solapamientos.
- **[2026-12-21] Gobernanza & Calidad — GRUPO 27 (sincronización automática de `memory-bank/`):** Añadido checklist concreto en `.agents/AGENTS.md` y 2 verificaciones en `tests/integrity_check.cjs` (`CACHE_NAME` y conteo de `<script src=` en `index.html`). Suite CLI en **401/401 (27 grupos)**.
- **[2026-12-12] Calidad — Runner web alineado con CLI (390→391 ejecutadas):** Eliminados 7 guards condicionales en `tests/index.html` (M-Cat, M-36 y Doble Cara) para que siempre se ejecuten. Estado verificado: CLI **399/399** (26 grupos, incluye Grupo 26 de paridad), paridad de messages sin diferencias.
- **[2026-11-30] Calidad & Store — `M-13` corregida y duplicados eliminados (SW v53 → v54):**
  - `tests/integrity_check.cjs` y `tests/index.html`: aserción `M-13` actualizada al contrato real de `.floor-section` (`width: fit-content` y `min-width: 280px`).
  - `js/store.js`: eliminadas las definiciones duplicadas de `addCustomCatalogItem` y `deleteCustomCatalogItem` (62 métodos, 0 duplicados), preservando el flag `isCustom: true` y la emisión de `item`.
  - `service-worker.js`: `CACHE_NAME` actualizado a **`rack-designer-next-cache-v54`**.
- **[2026-11-30] PWA & Design Tokens — Service Worker reparado y acento unificado:**
  - `service-worker.js`: eliminadas 3 rutas inexistentes del precache (rompían `cache.addAll()` y con ello todo el modo offline), añadidos 5 módulos de arranque que faltaban (`auth/crypto.js`, `modals/Globals.js`, `modals/ImportModal.js`, `topology/TopologySkins.js`, `topology/TopologyOrchestrator.js`), manifiesto corregido a `json/manifest.json`, `ignoreSearch` en `caches.match` y caché v53 (luego v54 el mismo día).
  - `css/variables.css`: `--accent` pasa de `#0ea5e9` a `#38bdf8`, alineado con DESIGN.md y los SVG. `style.css` a `?v=52` y `index.html` a `css/style.css?v=57`.
- **[2026-11-30] UI & Design System — Colores hardcodeados erradicados:** 18 hex en `js/ui/**` sustituidos por variables semánticas; DESIGN.md corregido (iconos SVG propios en vez de FontAwesome, excepción documentada para colores-dato).
- **[2026-11-30] Gobernanza — Revisión integral de `.agents/AGENTS.md`:**
  - Regenerado el manual de agentes contra el código real: 33 scripts, 8 archivos en `js/ui/modals/`, 6 módulos de topología, caché v52, `main.js?v=56`.
  - Corregidos datos obsoletos: **25 grupos de prueba** (no 50) y estado actualizado: web **391/391** ejecutados, CLI **399/399** (398 originales + Grupo 26 paridad).
  - **Deuda conocida entonces:** `M-13` fallaba por una aserción no actualizada tras el cambio de CSS del 2026-10-13 (`min-width: 280px`). **Corregida el mismo 2026-11-30** en ambos runners; la suite está en **398/398**.
- **[2026-10-11] Arquitectura & Documentación — Modernización Integral de ARCHITECTURE_GUIDE.md (v3.0 Master):**
  - Reestructuración formal como Documento Maestro de Arquitectura de Sistemas (SAD / C4 Model).
  - Eliminación de etiquetas HTML incompatibles (`div`) y reemplazo de ASCII art por diagramas Mermaid nativos y tablas estructuradas.
  - Incrustación de 23 planos vectoriales oficiales SVG (`architecture/`, `flows/`, `erd/`, `layout/`, `propuestas/`).
  - Sincronización de métricas reales del sistema: 391 pruebas web (100% ejecutadas), 399 CLI (100% éxito), Service Worker v52, 30 plantillas en 8 familias y backlog histórico M-01 a M-41 archivado.
- **[2026-10-11] Documentación & Portabilidad — Relativización Total de Rutas en la Documentación:**
  - Creación de `.py/fix_local_links.py` y corrección de 209 enlaces en 15 documentos de `file:///c:/...` a rutas relativas portables (`../doc_img/...`).
- **[2026-10-11] Infraestructura & Git — Optimización de .gitignore y Auditoría de Repositorio:**
  - Configuración exhaustiva de `.gitignore` para producción y repositorios públicos (filtrado de cachés Python, `.tempmediaStorage/`, artefactos OS y logs).
  - Creación de `.py/read_all_files.py` con verificación exitosa de 276 archivos al 100%.
  - Suite de integridad 100% OK: web **391/391** ejecutadas, CLI **399/399** (398 + Grupo 26 paridad), 0 mensajes únicos divergentes en ambos sentidos.
- **[2026-10-10] Cierre y Archivo Histórico de Mejoras (mejoras.md):**
  - Archivo histórico resguardado en `doc/doc_md/historico/mejoras_archivadas.md`.
  - Eliminación de `mejoras.md` en la raíz.
  - Eliminación del recordatorio de inicio en `.agents/AGENTS.md`.
- **[2026-10-10] Implementación de Modo Móvil Integral y Optimización Responsiva (M-25A / M-25B):**
  - **Cajones Laterales Móviles:** Off-Canvas Drawers para Catálogo (`#sidebar`) e Inspector (`#right-panel`) con backdrop interactivo `#mobile-overlay`.
  - **Hoja Inferior Táctil (Bottom Sheet):** `#bottom` compacto a 38px por defecto con expansión suave a 72vh al pulsar pestañas, tirador o botón `▲`.
  - **Filtro de Lupa en Barra Inferior:** `#btn-toggle-table-search` con popover flotante anclado, filtrado reactivo y botón de limpieza `✕`.
  - **Scroll Horizontal Táctil en Cabecera Inferior:** `overflow-x: auto` con scrollbar delgada y desacoplamiento de menús flotantes (`position: fixed`).
  - **Modales 100% Opacos y Responsivos:** Sustitución de `var(--bg-panel)` por `var(--bg-card)` (eliminando transparencias), `min-width: 0 !important`, y colapso de grids a 1 columna.
  - **Testing Automatizado:** Grupo 25 incorporado con 15 nuevas pruebas en `tests/integrity_check.cjs` (391 web + 399 CLI, 0 mensajes únicos divergentes). Paridad de messages: 0 en ambos sentidos.
- **[2026-10-09] Implementación de M-33: Cableado Frontal vs. Trasero:**
  - **Extensión del Modelo (`js/store.js`):** Soporte de `sourceSide` y `targetSide` en conexiones, método `isPortOccupied` con discriminación de cara `portSide`, validación de colisiones con etiquetas de cara (`[Frontal]` / `[Trasero]`), método `swapConnectionDirection` con transposición simétrica de caras y `getDevicePorts` con atributo `side`.
  - **Formulario Interactivo (`index.html` y `CableModal.js`):** Selectores `#cable-src-side` y `#cable-dst-side`, sincronización automática según `mountSide`, soporte en botón Swap `#btn-cable-swap` y badges de estado en el selector de puertos.
  - **Tabla de Conexiones (`tables.js`):** Badges visuales de cara en las columnas de puerto para equipos de doble cara.
  - **Trazado Físico (`rack.js`):** Conexión SVG adaptativa a la cara activa (frontal vs. `.rear-port-jack`).
  - **Testing Automatizado:** Grupo 23 incorporado con 10 nuevas pruebas en `tests/integrity_check.cjs` y `tests/index.html` (370 pruebas al 100% de éxito).

## Next Steps
1. Mantenimiento del sistema y atención a nuevos requerimientos funcionales del usuario.
2. Mantener la suite en **401/401 CLI (27 grupos)** y **391/391 web**, actualizando ambos runners cuando aplique (`tests/integrity_check.cjs` y `tests/index.html`).

## Active Decisions & Considerations
- **100% Vanilla JS + CSS3 + HTML5:** Arquitectura reactiva con Proxy nativo ES6 sin dependencias de compilación.
- **Cero Diálogos Bloqueantes:** Modales HTML5 interactivos accesibles para todas las operaciones.
- **Suite de Integridad:** web **391/391** ejecutadas, CLI **399/399** (26 grupos, incluye Grupo 26 de paridad), 0 mensajes únicos divergentes. Comprobaciones estáticas + runner web ejecutable (antes 7 tests saltaban por guards).
- **Actualización Obligatoria de Documentación:** Mantener sincronizados `memory-bank/` y `doc/log/CHANGELOG.md` en cada hito de desarrollo.
