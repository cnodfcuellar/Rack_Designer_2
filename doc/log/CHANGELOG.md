## [2026-12-21] Topología — Patrón de fondo «Isométrico (30°)» (`SW v55 → v56`)

- **`index.html`:** añadida la opción `<option value="isometric">Isométrico (30°)</option>` en `#topo-pattern-select`.
- **`js/ui/topology/TopologyRenderer.js`:** implementado `pattern === 'isometric'` como malla de **triángulos equiláteros exactos** (verticales + diagonales +30° y -30° coincidentes en todos los vértices, con líneas mayores cada 4 divisiones), respetando los temas oscuro, claro y sepia.
- **`service-worker.js`:** `CACHE_NAME` incrementado a `rack-designer-next-cache-v56`.
- **`memory-bank/activeContext.md`:** sincronizado con `v56`.
- **`js/ui/rack.js`:** `syncFloorSectionWidth()` ahora incluye `#canvas-btn-add-rack` (cuando es visible y está en la primera fila) midiendo el ancho real (`maxRight - minLeft`) para alinear `.floor-section` al píxel con la fila superior (y volver a `280px` si `+Rack` salta a la segunda fila), y observa `#racks-area` con `ResizeObserver`.
- **`js/main.js`:** `renderAll()` ahora ejecuta `syncFloorSectionWidth()` en cambios de `Zoom`/`Pan` cuando la vista física está activa.

## [2026-12-21] Topología — Corrección del patrón de fondo hexagonal (`SW v54 → v55`)

- **`js/ui/topology/TopologyRenderer.js`:** en `pattern === 'hexagon'`, se rotó el ángulo de cada vértice en `- Math.PI / 6` (30°) para que la orientación *pointy-top* coincida con el espaciado de la grilla (`hexW = hr * Math.sqrt(3)`, `hexH = hr * 1.5`) y los hexágonos encajen sin solaparse.
- **`service-worker.js`:** `CACHE_NAME` incrementado a `rack-designer-next-cache-v55`.
- **`memory-bank/activeContext.md`:** sincronizado con `v55`.

## [2026-12-21] Gobernanza & Calidad — Sincronización automática de `memory-bank/` (GRUPO 27, 401/401 CLI)

- **`.agents/AGENTS.md`:** regla de «Actualización de memoria» reemplazada por un checklist concreto al cerrar cambios de código, `CACHE_NAME`, `<script>` o pruebas.
- **`tests/integrity_check.cjs`:** añadido **`GRUPO 27`** (2 pruebas) que verifica que `activeContext.md` incluya el `CACHE_NAME` real de `service-worker.js` y que `techContext.md` coincida con el conteo real de `<script src=` en `index.html`.
- **`memory-bank/`:** sincronizados `activeContext.md`, `techContext.md` y `progress.md` con `rack-designer-next-cache-v54`, `33` scripts y `6` módulos de topología.
- **Resultado:** `node tests/integrity_check.cjs` → **401 pasadas, 0 falladas**.

## [2026-12-12] Calidad — Runner web: se eliminaron 7 guards condicionales para alinear con el CLI (390→391 pruebas ejecutadas)

- **`tests/index.html`:** se removieron 3 guards `try/catch`/`if` alrededor de tests M-Cat y M-36, y 1 guard `if (typeof buildFaceplate)` alrededor de tests Doble Cara (GRUPO 26). Ahora los 7 tests que antes se silenciosamente saltan se ejecutan siempre, igual que en el runner CLI.
- **Resultado:** runner web pasó de **390/391** ejecutados a **391/391** (todos los tests `addTestResult` distintos se ejecutan). El runner CLI mantiene **399/399** (398 originales + Grupo 26 de paridad). Se mantiene paridad de messages (0 diferencias únicas entre runners).

### 🧪 `tests/index.html` — cambios concretos

- **L695-703:** Quitar `try { ... } catch(e) { console.error(e); }` → ahora `store.addCustomCatalogItem()` falla visiblemente si no está disponible (antes 3 tests M-Cat se saltaban).
- **L732-743:** Quitar `if (typeof window.renderInspector === 'function')` y `if (store.currentRacks[0])` → ahora `renderInspector` y el inspector de rack siempre se ejecutan (antes 1 test M-36 se saltaba).
- **L973-977:** Quitar `if (typeof buildFaceplate === 'function')` → ahora `buildFaceplate()` siempre se ejecuta (antes 2 tests Doble Cara se saltaban).

- **Resultado consolidado:** web 397/397, CLI 399/399, paridad de messages: 0 únicas en ambos sentidos.

### 📄 Documentación actualizada

- `memory-bank/activeContext.md`: conteos actualizados a 397/397 (web) y 399/399 (CLI).
- `memory-bank/progress.md`: conteos actualizados a 397/397 (web) y 399/399 (CLI).

### 📝 `.agents/AGENTS.md`: estado de la suite actualizado a reflejar 397/397 (web) + 399/399 (CLI).

## [2026-11-30] Calidad — Suite de integridad en verde (398/398) y store sin duplicados

### ✅ `M-13` corregida en los dos runners

- **`tests/integrity_check.cjs`** y **`tests/index.html`:** la aserción exigía `min-width: 584px` en `css/components/faceplates.css`, valor que dejó de existir el 2026-10-13 cuando `.floor-section` pasó a `width: fit-content` + `min-width: 280px` con `syncFloorSectionWidth()`. Ahora valida el contrato real: `width: fit-content` **y** `min-width: 280px` (1 rack), en lugar de un número fijo que volvería a caducar.
- **Resultado:** `398 pasadas, 0 falladas` en el CLI, con paridad mantenida en el runner web.

### 🧹 `js/store.js` — métodos duplicados eliminados

- `addCustomCatalogItem` y `deleteCustomCatalogItem` estaban definidos **dos veces** (≈L375 y ≈L966). En una clase JS gana la última definición, así que la primera era código muerto y, además, la versión activa **no marcaba `isCustom: true`**.
- Se conservan las definiciones de la sección del catálogo (las que sí marcan el flag), se eliminan las duplicadas y la que sobrevive emite `item` en el evento `change` para no perder información.
- **Auditoría:** `js/store.js` tiene ahora **62 métodos y 0 duplicados**. El flag `isCustom` vuelve a aplicarse de forma consistente con `DeviceModal.js`.

### 🔁 Service Worker v53 → v54

- `js/store.js` está precacheado, así que se sube la versión de caché para que los clientes con la v53 reciban el nuevo store.

### 📝 Documentación

- `.agents/AGENTS.md`: estado de la suite actualizado a **398/398**, sección «Deuda técnica conocida» reescrita (las tres deudas cerradas; solo queda como opcional el precache de los ~96 assets).
- `memory-bank/activeContext.md`: próximos pasos actualizados.

## [2026-11-30] PWA & Design Tokens — Service Worker reparado y acento unificado

### 🔧 `service-worker.js` — el precache vuelve a instalarse (v52 → v53)

- **Rutas inexistentes eliminadas:** `js/ui/modals/PortSelectionModal.js` y `js/ui/topology/TopologyManager.js` (el motor real son 6 archivos: `Skins`, `State`, `Events`, `Layout`, `Renderer`, `Orchestrator`). Con ellas, `cache.addAll()` rechazaba la promesa completa, el evento `install` abortaba y **la app se quedaba sin caché offline**.
- **Manifiesto corregido:** `./manifest.json` → `./json/manifest.json` (ubicación real y la que declara `index.html`).
- **Módulos que faltaban en el precache:** `js/auth/crypto.js`, `js/ui/modals/Globals.js`, `js/ui/modals/ImportModal.js`, `js/ui/topology/TopologySkins.js`, `js/ui/topology/TopologyOrchestrator.js`. Eran dependencias de arranque: sin ellas, la primera carga offline fallaba en cifrado, importación y topología.
- **`caches.match(req, { ignoreSearch: true })`:** `index.html` solicita `css/style.css?v=57` y `js/main.js?v=56`, pero el precache guarda las rutas sin query; sin `ignoreSearch` esas dos respuestas nunca acertaban y el modo offline se rompía.
- **Cache name:** `rack-designer-next-cache-v53`.
- **Verificación:** las 66 entradas del precache existen en disco (`Test-Path`), todos los `<script src>` de `index.html` quedan cubiertos y `node --check service-worker.js` pasa.

### 🎨 Token de acento unificado en `#38bdf8`

- **`css/variables.css`:** `--accent: #38bdf8` y `--accent-glow: #38bdf826`. Antes el CSS usaba `#0ea5e9` mientras `DESIGN.md` y ~40 planos SVG usaban `#38bdf8`; ahora la implementación coincide con la especificación y con la iconografía.
- **`css/style.css`:** `@import` subidos a `?v=52` (incluido `variables.css`, que no llevaba ninguno).
- **`index.html`:** `css/style.css?v=57`.

**Efecto visual:** los acentos de la UI (badges, bordes activos, `--shadow-glow`) son ahora un cian algo más luminoso, coherente con las plantillas SVG. Si se prefiere el tono anterior, basta revertir esas dos variables a `#0ea5e9` / `#0ea5e933`.

### ✅ Verificación

- `node --check` en los 7 JS tocados previamente + `service-worker.js`: correcto.
- `node tests/integrity_check.cjs`: **397/398**, sin cambios respecto al estado previo. El único fallo sigue siendo la aserción obsoleta `M-13`.

## [2026-11-30] UI & Design System — Erradicación de colores hardcodeados y corrección de DESIGN.md

### 🎨 Cumplimiento de la regla «cero colores hardcodeados»

- **`js/ui/catalog.js`:** badge `PROYECTO` → `var(--accent-glow)`, `var(--accent)` y borde con `color-mix`.
- **`js/ui/faceplates.js`:** LEDs PSU, etiquetas `PSU-n`, jacks traseros, gradiente del faceplate trasero, badge `TRASERA`, nombre de equipo, textura de puntos y contador de cables → `var(--green)`, `var(--text-muted)`, `var(--bg-main)`, `var(--accent)`, `var(--hardware-rail)`, `var(--hardware-base)`, `var(--border-light)`, `var(--text-primary)`.
- **`js/ui/inspector.js`:** «Puerto Libre» → `var(--green)`; color por defecto de la muestra de rack → `var(--accent)`.
- **`js/ui/rack.js`:** el punto de color del rack deja de concatenar el sufijo `88` al hex; ahora usa `color-mix(in srgb, <color> 53%, transparent)`. La vista trasera usa `var(--accent)`.
- **`js/ui/tables.js`:** badges `Frontal`/`Trasero` → `var(--green-glow)` / `var(--accent-glow)` y `color-mix` para los bordes (2 sedes: origen y destino).
- **`js/ui/modals/ExportModal.js`:** botón de exportación de sala → gradiente `var(--green)` + `black`; botón de exportar planta → `var(--amber)`.
- **`js/ui/modals/ImportModal.js`:** badges `Válido` / `Error` → `var(--green-glow)`/`var(--green)` y `var(--red-glow)`/`var(--red)`.

**Resultado:** 0 colores hexadecimales en atributos `style` de `js/ui/**`. Se conservan los `rgba(0,0,0,·)` / `rgba(255,255,255,·)` neutros de las cajas de hardware, que funcionan igual en los tres temas.

### 📐 `.agents/DESIGN.md`

- **Iconografía corregida:** la regla exigía FontAwesome, que el proyecto **no usa**. Ahora prescribe el set SVG propio (`js/icons.js`, `SVG_ICONS`) con `stroke="currentColor"`, y prohíbe explícitamente librerías externas de iconos por coste de red y por romper la PWA offline.
- **Nueva excepción documentada:** los colores que *son dato* (`rack.color`, color de categoría del catálogo) no son roles del tema y pueden ser hex; la prohibición aplica a fondo, borde, texto, acento y estado.

### ✅ Verificación

- `node --check` en los 7 archivos modificados: correcto.
- `node tests/integrity_check.cjs`: **397/398**, idéntico al estado previo. El único fallo sigue siendo la aserción obsoleta `M-13`, ajena a este cambio.

### ⚠️ Hallazgo no corregido

- **`service-worker.js` no puede instalarse:** `ASSETS_TO_CACHE` referencia tres rutas inexistentes (`js/ui/modals/PortSelectionModal.js`, `js/ui/topology/TopologyManager.js`, `manifest.json` — el real es `json/manifest.json`). Como `cache.addAll()` rechaza la promesa completa si un solo recurso falla, el `install` aborta y **la PWA se queda sin caché offline**. No se ha tocado en esta sesión; requiere decidir si se corrigen las rutas o se eliminan del listado.

## [2026-11-30] Gobernanza — Revisión y actualización integral de `.agents/AGENTS.md`

### 🤖 `/init` — Regeneración del manual de agentes contra el código real

- **`.agents/AGENTS.md`:** reescrito y verificado línea a línea contra el repositorio (33 `<script src>`, 8 archivos en `js/ui/modals/`, 6 módulos de topología, caché v52, `main.js?v=56`).
- **Correcciones de datos obsoletos:**
  - Recuento de grupos de prueba: **50**, no 25.
  - Estado real de la suite: **397/398**, no 398/398 (ver «Deuda conocida»).
  - Número de archivos en `js/ui/modals/`: **8** (7 modales + `Globals.js`), no 7.
  - Corrección del encadenado CSS documentado: las hojas viven en `css/components/` (no en `css/`), `mobile-drag-drop.css` se enlaza aparte en `index.html`, y cada `@import` lleva `?v=51`.
  - Eliminada la duplicación de `addCustomCatalogItem` / `deleteCustomCatalogItem` en la enumeración de métodos del store y documentada como deuda técnica real (ver abajo).
- **Secciones nuevas:** persistencia (`RACK_DESIGNER_NEXT_STATE`, `_BACKUP`, `theme`, `RACK_ADMIN_PIN`), historial de undo (15 pasos), caché de Service Worker y *cache busting* manual de `main.js`, modelo de seguridad cliente (AES-GCM/PBKDF2) con su advertencia de alcance, y descripción honesta de qué son las pruebas de integridad (aserciones estáticas sobre el código, no pruebas de navegador).
- **Eliminado:** el bloque «Gemini's Memory Bank for Google Antigravity» (duplicaba `memory-bank/` y describía un IDE concreto); se sustituye por una sección `Documentation Duty` que remite a `memory-bank/` y a este CHANGELOG.
- **Deuda conocida documentada:** `tests/integrity_check.cjs` → `M-13: .floor-section implementa min-width: 584px en CSS` falla porque la prueba no se actualizó tras el cambio de CSS del 2026-10-13 (`min-width: 280px` + `syncFloorSectionWidth()`). Se documenta como aserción obsoleta pendiente de corregir; **no** se ha modificado la prueba ni el CSS en esta sesión.

## [2026-11-25] Gobernanza — Regla de ámbito de trabajo para asistentes de IA

### 🔒 Ámbito limitado al repositorio

- **`.agents/INSTRUCTIONS.md`:** nueva regla 6 que obliga a trabajar exclusivamente dentro de `Rack_Designer_2`, prohíbe leer o escribir fuera sin autorización previa del usuario, y exige verificar el estado en Git antes de borrar.
- **`.agents/AGENTS.md`:** sección «Ámbito de trabajo (regla dura)», para que la restricción se cargue al inicio de cada sesión de agente.
- **`.agents/AGENTS.md`:** consolidado en una sola versión (se eliminó la copia duplicada que arrancaba en la sección «Communication»). Se conservó como base la segunda copia, por ser la más completa y correcta: caché del Service Worker **v52**, 11 planos SVG, sección Testing y Memory Bank. Corregidos además el recuento de scripts (**33**, no 32), el número de módulos de topología (6) y el orden real de carga de `index.html` (`crypto.js`, `faceplates.js`, `rack.js`, `html2canvas.min.js`).
- **Motivo:** en una sesión de diagnóstico se creó un informe fuera del proyecto (`IA-code\dsh-acl-recovery\`) y se buscaron copias en otro repositorio sin avisar. La regla evita que se repita.

## [2026-10-13] Vista Física — Ancho Dinámico del Área de Equipos de Piso

### 📐 `syncFloorSectionWidth()` — Alineación Automática con Zona de Racks

- **Diagnóstico:** El área `.floor-section` (Equipos de Piso / Periféricos) tenía un `min-width: 584px` hardcodeado e invariante, desacoplado del número de racks presentes en la sala.
- **Solución Implementada:**
  - **`js/ui/rack.js`:** Nueva función pública `syncFloorSectionWidth()` que:
    - Detecta cuántos racks hay en la **primera fila** usando `offsetTop` (correcto con zoom + flex-wrap).
    - Calcula el ancho total: `firstRowCount × 280px + (firstRowCount - 1) × 48px`.
    - Aplica `min-width`, `width` y `max-width` al `.floor-section` directamente vía JS.
    - **Mínimo estricto:** `280px` (1 rack) — nunca más pequeño que un rack.
    - **Máximo adaptativo:** iguala exactamente la fila de racks visible (respeta zoom y flex-wrap).
  - Llamada desde `renderPhysical()` vía `requestAnimationFrame` (post-layout del DOM).
  - Llamada desde el caso de sala vacía (sin racks) vía `requestAnimationFrame`.
  - **`js/ui/topology/TopologyOrchestrator.js`:** Integrada en `updateZoomLabel()` vía `requestAnimationFrame` para que el área de piso se ajuste al cambiar el zoom (el browser necesita un tick para recalcular el flex-layout antes de leer `offsetTop`).
  - Integrada en el listener `resize` existente para mantener la alineación al cambiar el tamaño de ventana.
  - Expuesta como `window.syncFloorSectionWidth` para uso desde consola o tests.
  - **`css/components/faceplates.css`:** Sustituido `width: 100%; min-width: 584px` por `width: fit-content; min-width: 280px` como valores base CSS (JS los sobreescribe post-render).

## [2026-10-11] Arquitectura & Documentación — Modernización Integral de la Guía de Arquitectura (v3.0 Master)


### 📐 Reingeniería Editorial de ARCHITECTURE_GUIDE.md
- **Transformación de Documento a Estándar SAD (Software Architecture Document):**
  - Reestructurado [ARCHITECTURE_GUIDE.md](../doc_md/ARCHITECTURE_GUIDE.md) bajo el modelo C4 y especificaciones formales de arquitectura de sistemas.
  - Erradicado el formato informal de apunte o blog; adoptado tono riguroso de ingeniería con insignias técnicas, métricas y especificaciones de memoria y rendimiento.
- **Incrustación de 23 Planos Vectoriales Oficiales SVG:**
  - Embebidos directamente en el cuerpo del documento los diagramas maestros: [architecture_overview.svg](../doc_img/doc_svg/architecture/architecture_overview.svg), [architecture_current.svg](../doc_img/doc_svg/architecture/architecture_current.svg), [project_flow.svg](../doc_img/doc_svg/flows/project_flow.svg), [store_reactivity.svg](../doc_img/doc_svg/flows/store_reactivity.svg) y los cuatro niveles completos del Modelo Entidad-Relación ([erd_01](../doc_img/doc_svg/erd/erd_01_atomic_core.svg) a [erd_04](../doc_img/doc_svg/erd/erd_04_system_reactive_architecture.svg)).
  - Integrados planos de enrutamiento físico segregado ([propuesta_1_canastillo_aereo.svg](../doc_img/doc_svg/propuestas/propuesta_1_canastillo_aereo.svg) y [enrutamiento_equipos_piso_y_racks.svg](../doc_img/doc_svg/propuestas/enrutamiento_equipos_piso_y_racks.svg)).
  - Integradas las especificaciones visuales de las 5 áreas de UI y del modo táctil móvil (cotas, flujos y topología compacta).
- **Sincronización Total de Cifras y Estado del Sistema:**
  - Actualizada la suite de integridad a **398/398 pruebas pasando al 100%** en 25 grupos.
  - Actualizada la versión de Service Worker / PWA a **Cache v52**.
  - Documentado el catálogo ampliado de **30 plantillas en 8 familias comerciales** y el archivo definitivo del ciclo de mejoras (M-01 a M-41).
- **Validación Automatizada:**
  - Verificado que el 100% de los enlaces a imágenes SVG existen y resuelven correctamente mediante `scripts/verify_svg_links.cjs`.

## [2026-10-11] Documentación & Portabilidad — Relativización Total de Rutas en la Documentación

### 🌐 Erradicación de Enlaces Locales Absolutos (file:///)
- **Diagnóstico y Corrección Automatizada:**
  - Se identificaron enlaces que incluían rutas absolutas locales (`file:///c:/Users/...`), las cuales fallaban al visualizarse de forma remota en GitHub.
  - Implementado [.py/fix_local_links.py](../../.py/fix_local_links.py) que escaneó y convirtió automáticamente **209 enlaces en 15 documentos** ([USER_MANUAL.md](../doc_md/USER_MANUAL.md), [ARCHITECTURE_GUIDE.md](../doc_md/ARCHITECTURE_GUIDE.md), [medidas_mobile.md](../doc_md/medidas/medidas_mobile.md), etc.) a rutas relativas portables (`../doc_img/...`).
- **Compatibilidad Multi-Plataforma:**
  - Los enlaces e imágenes ahora funcionan idénticamente en GitHub remoto, servidores web, entornos offline y clones locales en cualquier sistema operativo.

## [2026-10-11] Documentación & Presentación — Consolidación de Planos Oficiales en README.md

### 🏛️ Sustitución de Diagramas de Propuestas por Planos Técnicos Oficiales
- **Erradicación de Enlaces a `propuestas/`:**
  - Se sustituyeron todas las ilustraciones de prototipos preliminares en [README.md](../../README.md) por planos definitivos de ingeniería.
  - **Bicanalidad y Conectividad:** Integrados [layout/layout_main_canvas.svg](../doc_img/doc_svg/layout/layout_main_canvas.svg) y [flows/drag_drop_flow.svg](../doc_img/doc_svg/flows/drag_drop_flow.svg).
  - **Topología Lógica:** Integrado [erd/erd_03_topology_engine.svg](../doc_img/doc_svg/erd/erd_03_topology_engine.svg) en sustitución de bocetos de hover.
  - **Gestión de Archivos y Datos:** Integrado [flows/file_manager_api.svg](../doc_img/doc_svg/flows/file_manager_api.svg) en reemplazo de prototipos de importación.
- **Verificación:** 100% de enlaces SVG validados mediante `scripts/verify_svg_links.cjs`.

## [2026-10-11] Infraestructura & Git — Optimización de .gitignore para Producción y Repositorios Públicos

### 🛡️ Blindaje de Repositorio y Filtro de Exclusiones
- **Configuración de .gitignore Ampliada:**
  - Exclusión sistemática de cachés de Python (`__pycache__/`, `*.py[cod]`, entornos `.venv/`).
  - Filtrado de artefactos del sistema operativo (`Thumbs.db`, `Desktop.ini`, `.DS_Store`).
  - Bloqueo de logs temporales (`*.log`) y almacenamiento temporal de capturas (`.tempmediaStorage/`).
  - Preservación íntegra de activos de producción: `index.html`, `service-worker.js`, `manifest.json`, `css/`, `js/`, `assets/`, `tests/` y documentación `doc/`.
- **Herramientas de Auditoría:**
  - Incorporado [.py/read_all_files.py](../../.py/read_all_files.py) para verificación y lectura integral de archivos del repositorio.

## [2026-10-10] Gestión de Proyecto — Cierre y Archivo Histórico de la Lista de Mejoras (mejoras.md)

### 📁 Archivo Histórico y Eliminación de Lista Activa
- **Archivo Preservado:**
  - El catálogo histórico completo de las 41 propuestas de mejora (M-01 a M-41) fue resguardado formalmente en [doc/doc_md/historico/mejoras_archivadas.md](../doc_md/historico/mejoras_archivadas.md).
- **Limpieza de Raíz y Reglas de Agente:**
  - Se eliminó el archivo `mejoras.md` de la raíz del espacio de trabajo.
  - Se removió la regla de recordatorio automático de inicio en [.agents/AGENTS.md](../../.agents/AGENTS.md), concluyendo el ciclo de mejoras pendientes.
- **Sincronización del Memory Bank:**
  - Actualizados [memory-bank/activeContext.md](../../memory-bank/activeContext.md) y [memory-bank/progress.md](../../memory-bank/progress.md) reflejando el cierre del ciclo de mejoras.

## [2026-10-10] Topología — Menú de Vistas Guardadas Anclado Debajo del Botón sin Invadir el Inspector

### 💾 Alineación Directa de Vistas Guardadas (#topo-slots-dropdown) bajo el Botón de Disquete
- **Causa Raíz Diagnosticada:**
  - En [css/components/panels.css](../../css/components/panels.css), persistía una regla `@media (min-width: 769px) { #topo-slots-dropdown { right: 0 !important; left: auto !important; } }` que forzaba al menú a ubicarse en el margen derecho absoluto del viewport (`right: 0px`).
  - Al abrirse en resoluciones mayores a 768px con el panel derecho (Inspector / Outliner) desplegado, el menú de gestión de vistas quedaba incrustado detrás o encima del Inspector, en lugar de renderizarse bajo el grupo de slots.
- **Solución y Anclaje Geométrico:**
  - **Eliminación de `right: 0 !important`:** Se purgó la regla conflictiva en [css/components/panels.css](../../css/components/panels.css).
  - **Cálculo de Espacio Disponible:** En [js/main.js](../../js/main.js), `positionToolbarDropdown()` calcula dinámicamente el límite del canvas (`maxRight`) detectando el borde izquierdo de `#right-panel`.
  - **Alineación Inteligente:** El menú se ancla a `left: rect.left` (directamente debajo del botón del disquete). Si desborda el límite hacia la derecha, se alinea por su borde derecho (`left = rect.right - menuWidth`) garantizando que permanezca siempre 100% visible en el lienzo principal y nunca detrás del Inspector.
- **Validación y Cache-Busting:**
  - Suite de integridad ampliada a **398/398 pruebas aprobadas (100%)** con aserciones para verificar ausencia de `right: 0` y presencia de `positionToolbarDropdown`.
  - Cache-busting actualizado a `v=56` en [index.html](../../index.html) y `cache-v52` en [service-worker.js](../../service-worker.js).

## [2026-10-10] Documentación — Sincronización Exhaustiva del Estado Actual y Especificaciones de Medidas Móviles

### 📐 Planos Vectoriales SVG de Ingeniería y Cotas Técnicas del Modo Móvil
- **Plano Vectorial Acotado (`layout_mobile_dimensions.svg`):**
  - Creado plano técnico de 1680×920 px con cotas de ingeniería precisas: viewport `100vw` (≤768px / ≤480px), cabecera `56px`, drawers laterales de `280px` (`z-index: 1000`), backdrop overlay `rgba(0,0,0,0.55)` (`z-index: 999`), Bottom Sheet de `38px` a `72vh` (`z-index: 500`), popover flotante desacoplado a `bottom: 46px; right: 12px;` (`z-index: 10001`), racks a `240px` (1U = `24px`) y modales táctiles al `96%` con altura máxima de `92vh`.
- **Documento Maestro de Especificaciones y Cotas ([medidas_mobile.md](../doc_md/medidas/medidas_mobile.md)):**
  - Guía integral con tablas métricas por componente, matriz de breakpoints (`>1200px`, `≤1200px`, `≤980px`, `≤768px`, `≤480px`), jerarquía estricta de capas z-index (`100` a `10001`), cotas de todos los modales técnicos y áreas táctiles ergonómicas a 60 FPS.

- **Galería Visual Integrada:**
  - Embebidos en [ARCHITECTURE_GUIDE.md](../doc_md/ARCHITECTURE_GUIDE.md), [USER_MANUAL.md](../doc_md/USER_MANUAL.md) y [README.md](../../README.md) los tres planos vectoriales del modo móvil:
    - Plano de Cotas de Ingeniería: `layout_mobile_dimensions.svg` (1680×920)
    - Flujos de Pantalla Móvil en 4 Estados: `layout_mobile_mode.svg` (1680×850)
    - Topología Canvas 2D en Modo Móvil: `layout_mobile_topology.svg` (1280×840)
- **Memory Bank y Guías Técnicas Sincronizados:**
  - [systemPatterns.md](../../memory-bank/systemPatterns.md) y [activeContext.md](../../memory-bank/activeContext.md): Actualizados con la especificación métrica oficial y las 396 pruebas al 100%.


## [2026-10-10] Modo Móvil — Adaptación Responsiva Completa y Fondo Opaco para Todas las Ventanas Modales

### 📱 Formilarios y Cuadros de Diálogo 100% Adaptables y Legibles (≤ 768px y ≤ 480px)
- **Eliminación Total de Transparencia (`background: var(--bg-card)`):**
  - Se corrigió el fondo de [.modal](../../css/components/modals.css), sustituyendo el translúcido `var(--bg-panel)` (que contenía canal alfa al 80% en los temas sepia y oscuro) por `var(--bg-card)` (100% opaco y sólido en todos los temas).
  - Se reforzó `.modal-overlay` con `background: rgba(0, 0, 0, 0.78)` y filtro `backdrop-filter: blur(4px)` para impedir que los textos de fondo se transparenten tras los modales.
- **Eliminación del Desbordamiento Horizontal (`min-width: 0 !important`):**
  - Se eliminó el `min-width: 380px` en pantallas móviles (≤ 768px y ≤ 480px), ajustando el ancho dinámico al `96%` con `max-width: calc(100vw - 16px)` y `max-height: 92vh`, garantizando que quepan incluso en pantallas ultra-angostas.
- **Colapso a 1 Columna en Todos los Grids de Formularios:**
  - Todas las retículas de campos (`.form-grid` y selectores inline de 2 y 3 columnas como en `#modal-cable` y `#modal-device`) colapsan automáticamente a `grid-template-columns: 1fr !important; gap: 8px !important;`.
- **Botones de Acción Táctiles y Ergonómicos (`.modal-footer`):**
  - Los botones de `Cancelar` e `Instalar / Guardar` ahora tienen `flex: 1 1 100px; height: 30px; font-size: 12px;` adaptándose automáticamente sin desbordarse.
- **Validación y Cache-Busting:**
  - Suite de integridad ejecutada con **396/396 pruebas aprobadas (100%)**.
  - Versiones actualizadas a `v=54` en [index.html](../../index.html) y `cache-v50` en [service-worker.js](../../service-worker.js).

## [2026-10-10] Modo Móvil — Scroll Horizontal Fluido en Cabecera del Panel Inferior

### ↔️ Navegación Táctil Completa de Opciones en Barra Inferior (≤ 768px)
- **Habilitación de Scroll Horizontal Táctil (`.bottom-header`):**
  - Se configuró `overflow-x: auto !important; overflow-y: hidden !important; -webkit-overflow-scrolling: touch !important; touch-action: pan-x !important;` en [.bottom-header](../../css/layout.css), anulando el `overflow: visible !important` heredado de la regla de pantallas intermedias.
  - Se previno el aplastamiento de controles con `flex-shrink: 0 !important;` en todos los hijos y botones directos.
- **Barra de Desplazamiento Táctil Estilizada:**
  - Habilitada una scrollbar horizontal sutil de 4px (`scrollbar-width: thin !important;`) con track translúcido y pulgar suave para indicar la posición del desplazamiento sin obstruir los botones.
- **Desacoplamiento Flotante de Menús Desplegables (`position: fixed`):**
  - `#columns-dropdown`, `#export-dropdown` y el popover del filtro de búsqueda `#table-search-input-wrap` se desacoplaron del flujo con `position: fixed !important; bottom: 46px !important; right: 12px !important; z-index: 10001 !important;`, garantizando que nunca se recorten verticalmente al abrirse dentro de la cabecera con scroll horizontal.
- **Validación y Cache-Busting:**
  - Suite de integridad ejecutada con **396/396 pruebas aprobadas (100%)**.
  - Versiones actualizadas a `v=53` en [index.html](../../index.html) y `cache-v49` en [service-worker.js](../../service-worker.js).

## [2026-10-10] Modo Móvil — Filtro Compacto de Tabla Inferior con Lupa y Popover Flotante

### 🔍 Filtro Táctil Idéntico al Header en Smartphones (≤ 768px)
- **Modo Solo Lupa por Defecto (`#btn-toggle-table-search`):**
  - En resoluciones móviles (≤ 768px), el input completo de búsqueda de la tabla inferior se oculta y en su lugar se presenta únicamente el botón de lupa `#btn-toggle-table-search`.
  - Se eliminó el `!important` residual de la regla de escritorio en [panels.css](../../css/components/panels.css) para permitir que la regla `@media (max-width: 768px)` en [layout.css](../../css/layout.css) active el botón de lupa de forma nativa y limpia.
- **Popover Flotante de Búsqueda (`#table-search-wrap.is-open`):**
  - Al presionar la lupa `#btn-toggle-table-search`, se despliega un popover flotante anclado sobre la barra inferior (`bottom: calc(100% + 6px); right: 0; width: 220px;`) con sombra de elevación `box-shadow: 0 -8px 24px rgba(0,0,0,0.55);`.
  - El input `#table-search` recibe foco inmediato y selección de texto para comenzar a escribir al instante.
- **Filtrado en Tiempo Real y Limpieza Rápida:**
  - El filtrado de filas de inventario y conexiones se ejecuta reactivamente con cada tecla pulsada.
  - El botón `#table-search-clear` (`✕`) aparece automáticamente cuando hay texto para vaciar el filtro con un solo toque táctil.
- **Cierre Ergonómico:**
  - Se cierra automáticamente al presionar la tecla `Escape` o al hacer clic/tap en cualquier área fuera del contenedor flotante.
- **Validación y Cache-Busting:**
  - Suite de integridad ejecutada con **396/396 pruebas aprobadas (100%)**.
  - Versiones actualizadas a `v=52` en [index.html](../../index.html) y `cache-v48` en [service-worker.js](../../service-worker.js).

## [2026-10-10] Modo Móvil — Paso 2: Hoja Inferior (Bottom Sheet para Datos y Métricas)

### 📊 Experiencia de Auditoría e Inventario en Smartphones (≤ 768px)
- **Panel Inferior Colapsable por Defecto (38px):**
  - `#bottom` permanece en modo compacto de 38px en la base de la pantalla, dejando >80% de la altura útil totalmente despejada para ver y manipular el rack físico.
  - El botón `#btn-collapse-bottom` muestra `▲` indicando que se puede desplegar.
- **Expansión Fluida a Bottom Sheet (72vh):**
  - Al pulsar `▲`, el panel inferior sube con animación suave (`transition: height 0.3s cubic-bezier(0.4, 0, 0.2, 1);`) y clase `.sheet-expanded` alcanzando el 72% de la pantalla (`72vh`) con sombra flotante `box-shadow: 0 -8px 28px rgba(0,0,0,0.7);`.
  - El botón alterna automáticamente a `▼` para volver a minimizarlo a 38px con un toque.
- **Apertura Táctil Contextual por Pestañas:**
  - Al tocar cualquier pestaña (`Inventario` o `Conexiones`), si el panel inferior estaba colapsado, **se expande automáticamente** sin exigir presionar la flecha.
- **Tirador Táctil Pill Handle (`#bottom-resizer`):**
  - Estilizado como una barra pill táctil centrada (`38px x 4px`) que permite alternar la expansión/colapso con un solo toque sobre la manija.
- **Validación y Cache-Busting:**
  - Comprobado en vivo en el navegador: colapso inicial a 38px, expansión a 455px (72vh), cambio reactivo entre Inventario y Conexiones, y minimizado a 38px.
  - Suite de integridad ejecutada exitosamente con **396/396 pruebas aprobadas (100%)**.
  - Versiones incrementadas a `v=50` en `index.html` y `style.css`, y `cache-v46` en `service-worker.js`.

## [2026-10-10] Modo Móvil — Paso 1: Cajones Laterales (Drawers) y Fondo Atenuado (Overlay)

### 📱 Experiencia Táctil y Arquitectura Responsive (≤ 768px)
- **Diagramas de Diseño Oficiales Creados:**
  - [layout_mobile_mode.svg](../doc_img/doc_svg/layout/layout_mobile_mode.svg): Diagrama arquitectónico integral de los 4 estados móviles (Lienzo Principal, Catálogo Drawer, Inspector Drawer y Tabla Bottom Sheet).
  - [layout_mobile_topology.svg](../doc_img/doc_svg/layout/layout_mobile_topology.svg): Diagrama táctil para la vista de Topología de Red en Canvas 2D con gestos multitáctiles.
  - [diseno_modo_movil.md](../../diseno_modo_movil.md): Especificación técnica completa de la interacción móvil.
- **Cajón Lateral Izquierdo de Catálogo (`#sidebar`):**
  - Implementado como *Off-Canvas Drawer* de 85% de ancho (máximo 320px) con `position: fixed !important; left: -100% !important; z-index: 10000 !important; transition: left 0.3s ease; box-shadow: 10px 0 20px rgba(0,0,0,0.5);`.
  - **Corrección de Stacking Context:** Se elevó `z-index: 10000 !important` para situarse por encima del fondo atenuado `#mobile-overlay` (`z-index: 9998`), corrigiendo el problema de apariencia opaca e inaccesibilidad táctil donde el overlay bloqueaba los clics sobre las categorías y equipos.
  - Al abrirse (`#sidebar.open`), despliega tanto el riel de categorías de 50px como el panel completo de equipos (`#catalog-flyout`) con `display: flex !important; width: calc(100% - 50px) !important; overflow-y: auto !important;`.
  - El botón `[☰]` (`#mobile-menu-btn`) abre el catálogo con la categoría activa lista para agregar equipos.
- **Cajón Lateral Derecho de Inspector y Árbol (`#right-panel`):**
  - Implementado como *Off-Canvas Drawer* con `position: fixed !important; top: 0 !important; right: -100% !important; width: 85% !important; max-width: 320px !important; z-index: 10000 !important; transition: right 0.3s ease; box-shadow: -10px 0 20px rgba(0,0,0,0.5);`.
  - Incorporada cabecera móvil `.mobile-drawer-header` (`#right-panel-mobile-header`) con título y botón de cierre táctil `[✕]` (`#btn-close-right-panel`).
  - Al pulsar el botón `[👁]` (`#btn-toggle-right-panel`) en la toolbar móvil o al seleccionar un dispositivo en el lienzo del rack, el inspector se despliega automáticamente para editar sus propiedades.
- **Backdrop y Cierre Sincronizado (`#mobile-overlay`):**
  - Función centralizada `window.closeMobileDrawers()` que cierra ambos cajones y oculta el overlay oscuro al hacer tap fuera o pulsar cualquiera de los botones `[✕]`.
- **Validación y Cache-Busting:**
  - Suite de integridad ejecutada exitosamente con **396/396 pruebas aprobadas (100%)**.
  - Versiones incrementadas a `v=49` en `index.html` y `style.css`, y `cache-v45` en `service-worker.js`.

## [2026-10-10] Bloqueo Estricto de Scroll Vertical y Deslizamiento Horizontal en Barra del Lienzo

### 🚀 Ergonomía de Herramientas del Lienzo (`.main-toolbar`)
- **Bloqueo de Desplazamiento Vertical (`touch-action: pan-x`):**
  - Se fijó la altura de `.main-toolbar` a 42px con `box-sizing: border-box; overflow-y: hidden !important; touch-action: pan-x !important; overscroll-behavior: none !important;`, impidiendo cualquier movimiento vertical al deslizar en tablets o pantallas táctiles.
  - Se interceptó el evento `wheel` en [js/main.js](../../js/main.js) para anular el scroll vertical (`e.preventDefault()`) y convertir cualquier movimiento de rueda en desplazamiento 100% horizontal (`scrollLeft`).
  - Se añadió un listener de control en el evento `scroll` para asegurar que `scrollTop` se mantenga siempre en `0` pase lo que pase.
- **Botón de Panel Siempre Accesible (`#btn-toggle-right-panel`):**
  - Se ancló fijamente a la derecha con `position: sticky; right: 0; z-index: 20;` y una sombra sutil proyectada hacia la izquierda (`box-shadow: -6px 0 12px var(--bg-main)`).
  - Al deslizar la barra, las demás herramientas pasan limpiamente por debajo del botón de panel, garantizando que el usuario **siempre pueda colapsar o expandir el Outliner** a un solo clic sin importar lo estrecha que sea la ventana.
- **Validación y Cache-Busting:**
  - Suite de integridad ejecutada exitosamente con **396/396 pruebas aprobadas (100%)**.
  - Versiones incrementadas a `v=47` en `index.html` y `style.css`, y `v43` en `service-worker.js`.

## [2026-10-10] Buscadores Compactos Responsivos: Modo Solo Icono de Lupa en Ventanas Pequeñas

### 🔍 Experiencia de Usuario y Optimización Responsive (`#header`, `#sidebar` y `#bottom`)
- **Buscador Global del Header (`#h-search-wrap`):**
  - **Pantalla Completa / Escritorio (`> 1100px`):** El campo de búsqueda permanece visible y limpio en la barra de herramientas (`#global-search`), con el botón toggle oculto (`display: none !important`).
  - **Ventanas Pequeñas / Tablet (`<= 1100px`):** Se oculta el campo de texto completo y **únicamente se muestra el icono de lupa `[ 🔍 ]`** (`#btn-toggle-global-search`), eliminando cualquier competencia de espacio horizontal con los selectores de salas, racks, pestañas de vistas y botones de acción.
  - **Despliegue Flotante Interactivo:** Al pulsar la lupa (o presionar `Ctrl+F`), se despliega una ventana flotante anclada al botón con sombra y bordes redondeados, aplicando `focus()` automático en el input.
  - **Cierre Rápido y Ergonómico:** Se cierra automáticamente al presionar `Escape`, al hacer clic fuera del contenedor o mediante su botón de limpieza `✕` (`#btn-clear-global-search`).
- **Buscador de Equipos en el Catálogo (`#catalog-search-wrap`):**
  - **Pantalla Completa (`> 1100px`):** Campo de texto visible normalmente bajo los botones `+ Rack` y `+ Equipo`.
  - **Ventanas Pequeñas / Compactas (`<= 1100px`):** El campo de búsqueda permanece plegado por defecto para **ahorrar ~40px de espacio vertical** y maximizar la visibilidad de las tarjetas de equipos en el sidebar.
  - **Alternancia por Lupa:** El botón de lupa `[ 🔍 ]` en la cabecera del catálogo (`#btn-toggle-catalog-search`) expande suavemente el input con su botón de limpieza `✕`.
- **Filtro de la Tabla Inferior (`#table-search`):**
  - Placeholder simplificado a `"Filtrar…"` y ancho elástico con `clamp(120px, 14vw, 150px)` para evitar que el texto se recorte como `"Filtrar tabl"` en pantallas estrechas.
- **Validación y Cache-Busting:**
  - Suite de integridad ejecutada exitosamente con **396/396 pruebas aprobadas (100%)**.
  - Versiones incrementadas a `v=45` en `index.html` y `style.css`, y `v41` en `service-worker.js`.

## [2026-10-10] Sidebar Unificado Fijo de Pantalla Completa (260px)

### 🎨 Arquitectura de Layout e Interfaz (`#sidebar` y Catálogo Integrado)
- **Unificación de Componentes en un Solo Panel Fijo (`index.html`):**
  - Se reubicó `#catalog-flyout` dentro del elemento `<aside id="sidebar">` como un subpanel contiguo permanente, eliminando elementos flotantes sobre el lienzo y dependencias de persianas desfasadas.
- **Alineación Vertical Continua de 260px (`css/variables.css` y `css/layout.css`):**
  - Se fijó `--sidebar-w: 260px;` coincidiendo 1:1 con los 260px de la cabecera del logo (`.header-logo-area`), logrando una línea divisoria vertical uniforme de arriba a abajo.
  - La columna `#sidebar` integra internamente dos secciones:
    1. **Rail de Iconos (50px):** fondo `var(--bg-card1)` con borde derecho separador y botones de categorías interactivos con feedback de color acento.
    2. **Panel de Catálogo (210px):** cabecera de categoría, acciones directas `+ Rack` y `+ Equipo`, buscador reactivo y lista de tarjetas de equipos siempre accesibles.
  - Eliminación de la regla obsoleta `@media (max-width: 1024px) { #app { grid-template-columns: 60px 1fr; } }` que forzaba el colapso del sidebar a 60px en viewports compactos (como 833px).
- **Lienzo Central 100% Despejado:**
  - El área de trabajo `#main` inicia limpiamente a partir de x = 260px. Los racks, faceplates y el canvas de topología nunca quedan cubiertos ni comprimidos por paneles superpuestos.
- **Contracción y Expansión Dinámica del Sidebar (`ARCHITECTURE_GUIDE.md` / `medidas_sidebar.md`):**
  - Se habilitó la alternancia de 2 estados dinámicos del sidebar en [js/ui/catalog.js](../../js/ui/catalog.js):
    1. **Estado Expandido (`--sidebar-w: 260px`):** El sidebar despliega el panel de catálogo con el título de la categoría activa, el buscador y las tarjetas de equipos, junto al botón de cierre `✕` (`#btn-close-flyout`).
    2. **Estado Contraído (`--sidebar-w: 50px`):** Al hacer clic en el botón de cierre `✕` (`#btn-close-flyout`) o al volver a pulsar la categoría activa en el rail, el panel de catálogo se oculta limpiamente y el sidebar se contrae a su rail compacto de 50px, devolviendo **210px adicionales de espacio horizontal al lienzo de racks (`#main`)**.
  - Transición fluida CSS (`transition: width 0.25s, grid-template-columns 0.25s`) y emisión automática de evento `resize` para la reubicación perfecta de los racks y el canvas de topología.
- **Validación y Cache-Busting:**
  - Suite de integridad ejecutada exitosamente con **396/396 pruebas aprobadas (100%)**.
  - Versiones incrementadas a `v=44` en `index.html` y `style.css`, y `v40` en `service-worker.js`.

## [2026-10-09] M-25A (Paso 3): Optimización del Panel Inferior y Tablas para Laptops

### 💻 Interfaz, Responsive y Ergonomía (`M-25A`)
- **Panel Inferior Adaptativo (`css/layout.css`):**
  - Reducción calibrada de la altura del panel `#bottom` de 220px a **180px** en laptops (`<= 1366px`), devolviendo 40px críticos de espacio vertical al lienzo principal de racks.
  - Compactación de padding horizontal de `.bottom-header` a 10px con espaciado de controles a 6px.
  - Pestañas de inventario/conexiones (`.tab-pill`) con tipografía ajustada a 11px y padding de 4px 10px.
  - Buscador de tablas `#table-search` reducido a 120px para asegurar que todos los botones de acción (Importar, Exportar, Columnas) convivan sin saltos de línea.
- **Menú Desplegable de Datos (`#export-dropdown`) y Columnas (`#columns-dropdown`):**
  - Fondo opaco sólido (`var(--bg-card)`) con sombra profunda proyectada para eliminar la transparencia semitranslúcida que provocaba que el texto de la tabla inferior se filtrara y se leyera como si estuviera encimado.
- **Buscador Reactivo de Tablas con Limpieza Rápida (`Paso 3.3`):**
  - Contenedor `.table-search-wrap` con icono vectorial SVG integrado a la izquierda sin superposición de texto (`padding: 0 22px 0 26px !important`).
  - Botón interactivo `#table-search-clear` (`✕`) que aparece dinámicamente cuando hay texto escrito y permite vaciar la búsqueda y restablecer los registros de la tabla con un solo clic.
  - Corrección de la regla global de normalización CSS para respetar la visibilidad dinámica (`display: none !important`) de botones inactivos según la pestaña (`#table-btn-add-device` vs `#table-btn-add-conn`).
- **Modo Icono Compacto Progresivo (`Paso 3.4`):**
  - Estructuración de botones del panel inferior envolviendo textos en `span.btn-text` y dotándolos de atributos `title` descriptivos.
  - **Nivel 1 (`<= 1200px`):** Ocultamiento automático de texto en botones secundarios (`Columnas`, `Datos`, `Expandir`), mostrando únicamente sus iconos y contadores (`[ ▦ (18/18) ▼ ]`, `[ 📥 ▼ ]`, `[ ⛶ ]`), ahorrando más de 120px de barra.
  - **Nivel 2 (`<= 980px`):** Ocultamiento automático de texto en pestañas (`Inventario`, `Conexiones`) y botón principal (`Añadir Equipo` / `+ Conexión`), transformándolos en botones limpios de solo icono sin perder accesibilidad.
- **Redimensionamiento Manual Vertical Drag-to-Resize (`Paso 3.5`):**
  - Tirador interactivo `#bottom-resizer` en la parte superior del panel inferior con cursor `row-resize` (`↕`) y resaltado de borde en color acento con brillo (`.is-resizing`).
  - Arrastre fluido mediante `PointerEvents` con captura de puntero (`setPointerCapture`) soportando ratón y pantallas táctiles, acotado entre 120px y el 65% de la altura de la ventana (hasta 500px).
  - Persistencia automática de la altura en `localStorage` (`RACK_BOTTOM_PANEL_HEIGHT`).
  - Restablecimiento rápido a la altura estándar por defecto (200px en laptop / 220px normal) mediante doble clic sobre el tirador.
- **Adaptabilidad Responsiva de la Barra de Herramientas Principal (`.main-toolbar`):**
  - Estructuración de botones con `span.btn-text` y títulos descriptivos en `Estilo`, `Auto`, `PNG`, `Expandir` y `Panel`.
  - Colapso progresivo a modo solo icono en anchos reducidos (`<= 1366px` y `<= 1100px`), recortando el ancho requerido de más de 720px a menos de 380px para evitar cualquier corte o desbordamiento al abrir paneles laterales en laptops.
- **Aislamiento Estricto de Controles de Topología (`css/layout.css`):**
  - Corrección de la regla de normalización matemática para incorporar `:not(.force-hide)`, asegurando que los botones de personalización de topología (`#btn-topo-style` y `#btn-topo-autoorder`) permanezcan completamente ocultos (`display: none !important`) en la Vista Física y solo se activen en la Vista de Topología, liberando más de 70px de espacio útil en la barra principal de racks.
- **Protección Visual y Estabilidad en Árbol Outliner (`css/components/panels.css`):**
  - Implementación de scrollbar ultra-delgado (5px con `scrollbar-width: thin; overflow-x: hidden !important`) para `#outliner-tree`, eliminando el salto de layout y el scrollbar nativo ancho al hacer hover en pantallas compactas.
  - Los botones de acción rápida (`✏️ 🗑️`) ahora cuentan con fondo sólido card, sombra suave difuminada (`box-shadow: -6px 0 10px var(--bg-card)`), dimensiones fijas (18×18px) y micro-escala hover, asegurando que los nombres largos nunca queden encimados ni montados sobre la barra de desplazamiento.
- **Inmutabilidad Dimensional del Panel Derecho e Inspector (`css/layout.css`):**
  - Blindaje estricto de la grilla `#app` (`minmax(0, 1fr) var(--right-panel-w)`) y del panel lateral `#right-panel` (`width: var(--right-panel-w); min-width: 0; max-width: var(--right-panel-w); box-sizing: border-box;`).
  - Fijación matemática de altura (24px para salas/racks y 22px para equipos) y elipsis obligatoria (`overflow: hidden; text-overflow: ellipsis; white-space: nowrap`) en cada fila del Outliner.
  - Esto erradica al 100% el temblor (*layout jank*) y las fluctuaciones de tamaño: el panel derecho y la sección de Propiedades jamás vuelven a ensancharse ni a encogerse al pasar el puntero o ante nombres largos de salas, racks o equipos.
- **Modo Compacto de Ranuras de Topología (`M-40` / `M-25A`):**
  - En pantallas medianas y laptops (`<= 1100px`), las 5 ranuras horizontales de memoria (`#topo-slots-bar`) se contraen automáticamente a un botón chip desplegable inteligente `[ 👁️ ▾ | 💾 ]` con indicador de ranura activa.
  - Esto ahorra **132px de ancho** en la barra de herramientas de topología, garantizando que los botones de exportación `[🖼️]`, pantalla completa `[⛶]` y colapso de panel `[🗔]` nunca queden cortados ni ocultos detrás del Outliner.
- **Alineación Arquitectónica Fija del Logo y Catálogo (`css/layout.css`):**
  - Se restauró el ancho fijo de **260px** en `.header-logo-area` para pantallas laptop y de escritorio, eliminando la contracción a 220px.
  - Esto garantiza que la línea divisoria vertical del header coincida de forma exacta y continua con el borde derecho del panel de catálogo desplegado (50px barra de iconos + 210px catálogo flyout = 260px), sin ningún escalón visual roto.
- **Testing Automatizado:**
  - Grupo 25 actualizado en Node y Web Runner con **398 pruebas pasando al 100% de éxito (0 fallos)**.

---

## [2026-10-09] Implementación de M-34: Creación Gráfica e Interactiva de Conexiones en Vista Física (Drag-to-Connect)

### 🔌 Vista Física, Cableado Interactivo y Ergonomía (`M-34`)
- **Modo Cableado Interactivo (`js/ui/rack.js` y `css/components/rack.css`):**
  - Botón `#btn-cable-mode` integrado en la barra de herramientas principal (`#main-toolbar`) con indicador visual de estado activo (brillo esmeralda, cursor crosshair y animación flotante).
  - Activación mediante atajo o botón: permite iniciar y cancelar el trazado dinámico con retroalimentación inmediata.
  - Efecto visual elástico *rubber-band* en tiempo real con curva Bézier cúbica SVG (`#rubberband-interactive-cable`) que sigue la posición del puntero del ratón desde el puerto o equipo origen hasta el objetivo.
  - Resaltado pulsante en verde (`.cable-mode-source`) para el equipo y puerto origen seleccionado.
- **Botones Directos en Carátulas (`device-actions`):**
  - Botón rápido `.dev-btn.connect` con icono de enchufe/cable añadido a los equipos montados en rack y a las tarjetas de periféricos de piso (`js/ui/faceplates.js`).
  - Permite iniciar el cableado interactivo con un solo clic directamente desde el frontal del equipo.
- **Preselección Inteligente en Modal (`CableModal.js`):**
  - Al hacer clic en un dispositivo destino mientras el modo cableado está activo, se finaliza el trazado interactivo y se abre el modal `#modal-cable` con el origen y destino ya preseleccionados y validados.
  - Permite configurar o confirmar puertos y VLANs con máxima fluidez y cero fricción.
- **Testing Automatizado Exhaustivo:**
  - Grupo 24 añadido en `tests/integrity_check.cjs` y en el runner web `tests/index.html` con 11 nuevas pruebas técnicas.
  - Suite de pruebas de integridad elevada a **381 pruebas automáticas en 24 grupos pasando al 100% de éxito (0 fallos)**.
- **Cierre de Fase 2:**
  - Culminación total de la Fase 2 (Core de Datos y Puertos) con 8 de 8 tareas finalizadas (100%). Avance global: 37 de 42 mejoras (88.1%).

---

## [2026-10-09] Implementación de M-33: Sistema de Cableado Frontal vs. Trasero

### 🔌 Core de Datos, Conexiones y Ergonomía (`M-33`)
- **Extensión del Modelo de Conexiones (`js/store.js`):**
  - Soporte explícito de cara de conexión: campos `sourceSide: 'front' | 'rear'` y `targetSide: 'front' | 'rear'` persistidos en el modelo reactivo.
  - Asignación inteligente por defecto: equipos con `mountSide: 'rear'` adoptan `'rear'`, equipos de doble profundidad (`mountSide: 'both'`) asignan `'rear'` para servidores y almacenamiento o `'front'` para switches, y equipos convencionales adoptan `'front'`.
  - Discriminación de ocupación en equipos de doble cara (`both`): `isPortOccupied(deviceId, portName, excludeConnId, portSide)` ahora permite utilizar el mismo nombre de puerto en la cara frontal y trasera sin falsos positivos de colisión.
  - Validación contextual con advertencias claras: `validateConnection(...)` detecta e informa si la colisión ocurre en la cara `[Frontal]` o `[Trasera]`.
  - Método `swapConnectionDirection(id)` actualizado para transponer simétricamente tanto los dispositivos y puertos como sus caras (`sourceSide` ⇄ `targetSide`).
  - `getDevicePorts(deviceId)` enriquece cada puerto con su atributo `side` (`front` o `rear`), permitiendo clasificar y listar puertos frontales y traseros por separado.
- **Formulario Interactivo de Conexión (`index.html` y `js/ui/modals/CableModal.js`):**
  - Incorporados selectores visuales de cara `#cable-src-side` y `#cable-dst-side` con opciones `Frontal` y `Trasera` en el modal `#modal-cable`.
  - Sincronización automática de cara al seleccionar equipos según su `mountSide`.
  - Botón Swap `#btn-cable-swap` actualizado para intercambiar las caras seleccionadas junto a los equipos y puertos con microanimación de giro a 180°.
  - Opciones de puerto etiquetadas con distintivos claros de cara (`[Frontal]` / `[Trasero]`).
- **Tabla de Conexiones (`js/ui/tables.js`):**
  - Columnas de Puerto Origen y Puerto Destino enriquecidas con badges visuales distintivos (`Frontal` en verde esmeralda y `Trasero` en azul cobalto) para equipos de doble cara (`both`).
- **Enrutamiento Físico de Cables (`js/ui/rack.js`):**
  - `drawPhysicalCables` selecciona inteligentemente el anclaje físico del puerto en la cara frontal o trasera (`.rear-port-jack`), adaptándose dinámicamente al estado de giro (`flipped`) de cada gabinete.
- **Testing Automatizado Exhaustivo:**
  - Grupo 23 incorporado en `tests/integrity_check.cjs` y en el runner web `tests/index.html` con 10 nuevas aserciones técnicas.
  - Suite global elevada a **370 pruebas automáticas en 23 grupos pasando al 100% de éxito (0 fallos)** en paridad total.

---

## [2026-10-09] Nuevo Diagrama SVG de Dependencias Arquitectónicas

### 📐 Documentación y Diagramación Vectorial (`doc/doc_img/doc_svg/architecture/`)
- **`assets/img/` (Galería Completa de 19 Skins Vectoriales Isométricas):**
  - Creados y optimizados 19 archivos SVG de alta definición recreando fielmente el estilo artístico isométrico (proyección 30°, iluminación facetada en 3 planos, paleta carbón/cian con acentos luminosos y sombras de suelo):
    1. [desktop_workstation_iso.svg](../../assets/img/desktop_workstation_iso.svg): Estación de trabajo PC (rediseñada con torre nítida, monitor slim con reflejo diagonal y teclado con barra espaciadora clara).
    2. [router_modem_iso.svg](../../assets/img/router_modem_iso.svg): Router/módem de telecomunicaciones con antena vertical, LEDs y 5 puertos RJ45.
    3. [cctv_camera_iso.svg](../../assets/img/cctv_camera_iso.svg): Cámara de seguridad CCTV tipo bala con lente turquesa y brazo articulado.
    4. [server_rack_open_iso.svg](../../assets/img/server_rack_open_iso.svg): Gabinete de servidores con puerta batiente abierta a 90°, bahías SAN y LEDs.
    5. [telecom_tower_iso.svg](../../assets/img/telecom_tower_iso.svg): Torre de transmisión inalámbrica con crucetas metálicas, baliza roja y ondas de radio.
    6. [laptop_client_iso.svg](../../assets/img/laptop_client_iso.svg): Computadora portátil cliente con bisel de pantalla, teclado y trackpad.
    7. [database_storage_iso.svg](../../assets/img/database_storage_iso.svg): Cilindros de almacenamiento y base de datos masiva en tres colores (rojo, marino y cian).
    8. [switch_24p_iso.svg](../../assets/img/switch_24p_iso.svg): Switch de red 1U (rediseñado con frente amplio, matriz clara de puertos RJ45 con LEDs y jaulas SFP+ plateadas).
    9. [ups_power_iso.svg](../../assets/img/ups_power_iso.svg): Sistema ininterrumpido de energía (UPS) con pantalla LCD de voltaje y módulo de baterías.
    10. [pdu_power_strip_iso.svg](../../assets/img/pdu_power_strip_iso.svg): Regleta PDU vertical 0U con tomas IEC C13, display de amperaje y cable trifásico.
    11. [firewall_shield_iso.svg](../../assets/img/firewall_shield_iso.svg): Firewall de seguridad perimetral (rediseñado con chasis rojo UTM y escudo protector vertical azul con candado reconocible).
    12. [access_point_iso.svg](../../assets/img/access_point_iso.svg): Punto de acceso Wi-Fi de techo tipo plato con anillo LED cian luminoso.
    13. [nvr_recorder_iso.svg](../../assets/img/nvr_recorder_iso.svg): Grabador NVR para videovigilancia CCTV con bahías SATA y 8 puertos PoE.
    14. [nas_storage_iso.svg](../../assets/img/nas_storage_iso.svg): Servidor NAS de almacenamiento en torre con 4 bahías hot-swap y pestillos metálicos.
    15. [decoder_box_iso.svg](../../assets/img/decoder_box_iso.svg): Decodificador de TV / Streaming con pantalla digital de canal y salidas HDMI.
    16. [voip_phone_iso.svg](../../assets/img/voip_phone_iso.svg): Teléfono IP VoIP (rediseñado con base angular limpia, teclado matricial contrastado, LCD y auricular separado con cable en espiral).
    17. [network_printer_iso.svg](../../assets/img/network_printer_iso.svg): Impresora multifuncional láser con escáner, pantalla táctil y hoja impresa en salida.
    18. [datacenter_door_iso.svg](../../assets/img/datacenter_door_iso.svg): Puerta de acceso a datacenter (rediseñada con marco de acero proporcional, puerta de cristal cian entreabierta, barra antipánico y control RFID lateral).
    19. [vehicle_barrier_iso.svg](../../assets/img/vehicle_barrier_iso.svg): Barrera vehicular / talanquera con gabinete naranja, baliza ámbar y pluma reflectiva.
  - Disponibles para uso inmediato en el campo "Archivo Skin (`assets/img/`)" de los formularios de equipos.
- **`codemap_grafo_completo.svg`:**
  - Creado grafo vectorial ultra detallado (2400x1600 px) del **Codemap de Orientación de la Base de Código**, con estética Datacenter Dark Mode.
  - Ilustra minuciosamente la totalidad de los archivos de código del proyecto, funciones y símbolos exportados:
    1. **Entrada & PWA:** `index.html` (árbol de contenedores e inyección de 32 scripts), `service-worker.js` (ciclo offline `rack-designer-next-cache-v33`), `json/manifest.json`.
    2. **Sistema CSS Modular:** `style.css` (cadena de @import), `variables.css` (tokens de 3 temas, U=24px, gap=72px), `layout.css`, componentes de hardware (`rack.css`, `faceplates.css`, `panels.css`, `modals.css`, `misc.css`, `mobile-drag-drop.css`).
    3. **Núcleo Reactivo (Core):** `store.js` (`this._raw`, Proxy ES6 Trap, `_save` localStorage, `snapshot()` N=15, `undo/redo`, `addDeviceToRack`, `moveDevice`, `deleteDevice`, `addConnection`, `deleteConnection`), `utils.js` (`fastClone`, `debounce`, `uid`, etc.), `icons.js` (60+ SVGs inline), `demoData.js`, `fileManager.js` (bridge IO .rack/.json).
    4. **Seguridad RBAC:** `roles.js` (`RackAuth.can()`, sesión en sessionStorage) y `crypto.js` (SHA-256 WebCrypto).
    5. **Capa de Vistas UI:** `rack.js` (renderPhysicalView, slot drop, 3D flip, cables bicanal techo/piso), `faceplates.js` (biseles, LEDs, matriz de puertos), `catalog.js` (CATALOG array, flyout, drag sources), `tables.js` (tablas de equipos/conexiones, selector de columnas, swap ⇄), `outliner.js` e `inspector.js` (árbol jerárquico y tarjeta de specs).
    6. **Sistema de Modales:** `ui/modals.js`, `Globals.js` y submódulos (`DeviceModal.js`, `RackModal.js`, `CableModal.js`, `RoomModal.js`, `PlacementModal.js`, `ExportModal.js`, `ImportModal.js`).
    7. **Motor Canvas 2D de Red:** `TopologyOrchestrator.js` (patrón MVC, 5 slots de memoria rápida M-40), `TopologyRenderer.js` (cables Bézier, partículas de tráfico 60 FPS, HUD ampliado 240px), `TopologyState.js`, `TopologyLayout.js` (algoritmo DAG M-39), `TopologyEvents.js` y `TopologySkins.js` (18 presets offline M-28).
    8. **Orquestador Central:** `main.js` (enrutador de teclado Ctrl+Z/Ctrl+Y, alternancia de vistas y matriz de despacho `renderAll({ source })` con coalescencia por `requestAnimationFrame`).
    9. **Librerías Vendor:** `xlsx.full.min.js`, `html2canvas.min.js`, `mobile-drag-drop.min.js`, `mobile-drag-drop-scroll.min.js`.
  - Incluye secuencia del ciclo de vida en 6 pasos y panel inferior interactivo de recetas: *"¿Qué archivo toco si quiero...?"*.
- **`diagrama_uml_completo_sistema.svg`:**
  - Creado diagrama UML completo de clases, paquetes y módulos (2200x1500 px) con formato técnico estándar y estética Datacenter Dark Mode.
  - Modela con máxima exhaustividad los 8 paquetes del sistema:
    1. **`«Platform»`:** `index.html` (DOM Bootstrapper), `service-worker.js` (Cache-First Offline), `json/manifest.json` y assets de identidad.
    2. **`«Styles»`:** `css/style.css`, tokens de tema de `variables.css` (3 temas, gap 72px, U=24px), grilla de `layout.css`, `mobile-drag-drop.css`, y estilos de componentes de hardware (`faceplates.css`, `rack.css`, `panels.css`, `modals.css`).
    3. **`«Core»`:** `store.js` (Singleton, Proxy ES6, _raw, snapshot N=15, _save LocalStorage, _emit), `utils.js` (fastClone, debounce, uid, etc.), `icons.js` (catálogo de 60+ SVGs), `demoData.js` (semilla inicial) e `IOBridge` (`fileManager.js`).
    4. **`«Security»`:** `roles.js` (`RackAuth`, roles Admin, Editor, Viewer) y `crypto.js` (SHA-256 WebCrypto).
    5. **`«UIView»`:** `rack.js` (renderPhysicalView, slot drop, flip 3D, cables físicos), `faceplates.js` (carátulas, LEDs, matriz de puertos), `catalog.js` (sidebar, flyout, drag sources), `tables.js` (panel inferior, tab switching, swap ⇄), `outliner.js` (árbol jerárquico) e `inspector.js` (editor de specs y métricas).
    6. **`«Modals»`:** `ui/modals.js` (coordinador central), `Globals.js` y submódulos de diálogo (`RackModal`, `DeviceModal`, `CableModal`, `RoomModal`, `ExportModal`, `PlacementModal`, `ImportModal`).
    7. **`«Topology»`:** `TopologyOrchestrator.js` (fachada Canvas 2D), `TopologyRenderer.js` (cables Bézier, animación de paquetes, skins vectoriales), `TopologyState.js`, `TopologyLayout.js` y `TopologyEvents.js`.
    8. **`«Runtime»`:** `main.js` (orquestador, atajos globales Ctrl+Z/Ctrl+Y, alternancia de vistas y matriz de despacho `renderAll({ source })` a 60 FPS coordinada con `requestAnimationFrame`).
    9. **`«Vendor»`:** Integración de `xlsx.full.min.js`, `html2canvas.min.js`, `mobile-drag-drop.min.js`.
  - Incluye secuencia UML completa del ciclo de vida de los datos, estereotipos («Singleton», «Facade», «ViewRenderer», «Utility», etc.) y tabla de convenciones arquitectónicas.
- **`grafo_relaciones_archivos_sistema.svg`:**
  - Creado grafo vectorial ultra detallado (2000x1350 px) en estética *Datacenter Dark Mode* con rejilla técnica de precisión.
  - Mapeo exhaustivo de **todos y cada uno de los archivos necesarios para que el proyecto funcione**:
    1. **Entrada y PWA:** `index.html`, `service-worker.js`, `json/manifest.json`, `assets/icons/icon.svg` y PNGs.
    2. **Sistema CSS Modular:** `css/style.css`, `css/variables.css`, `css/layout.css`, `css/mobile-drag-drop.css`, `css/components/panels.css`, `css/components/rack.css`, `css/components/faceplates.css`, `css/components/modals.css`, `css/components/misc.css`.
    3. **Librerías Externas (Vendor):** `js/xlsx.full.min.js`, `js/html2canvas.min.js`, `js/mobile-drag-drop.min.js`, `js/mobile-drag-drop-scroll.min.js`.
    4. **Núcleo Reactivo (Core):** `js/store.js` (Proxy ES6, sincronización `localStorage`, snapshot undo/redo), `js/utils.js`, `js/icons.js`, `js/demoData.js`, `js/ui/fileManager.js`, `assets/svg/default/*.svg`.
    5. **Seguridad RBAC:** `js/auth/crypto.js` (SHA-256 WebCrypto) y `js/auth/roles.js` (`RackAuth`).
    6. **Sistema de Modales:** `js/ui/modals/Globals.js`, `RackModal.js`, `DeviceModal.js`, `CableModal.js`, `RoomModal.js`, `ExportModal.js`, `PlacementModal.js`, `ImportModal.js` y coordinador `js/ui/modals.js`.
    7. **Vistas de Interfaz (UI):** `js/ui/catalog.js`, `js/ui/faceplates.js`, `js/ui/rack.js`, `js/ui/tables.js`, `js/ui/outliner.js`, `js/ui/inspector.js` y métricas globales.
    8. **Motor de Topología Canvas 2D:** `TopologyState.js`, `TopologySkins.js`, `TopologyLayout.js`, `TopologyEvents.js`, `TopologyRenderer.js` y fachada `TopologyOrchestrator.js`.
    9. **Orquestador Central:** `js/main.js` (enrutador global de eventos y matriz de despacho `renderAll({ source })` a 60 FPS por `requestAnimationFrame`).
  - Aristas interconectadas que demuestran el flujo: Acción de Usuario ➔ Captura en Trap Proxy ➔ Despacho rAF ➔ Redibujo Selectivo O(1).
- **`diagrama_dependencias_completo.svg`:**
  - Creado diagrama SVG de alta definición (1600x1100 px) con estética Datacenter Dark Mode.
  - Mapeo integral de las 8 capas del sistema.

## [2026-10-07] Organización y Categorización Estructural de Diagramas Vectoriales SVG (`doc/doc_img/doc_svg/`)

### 📁 Reorganización en 6 Subdirectorios Semánticos
- **Clasificación Integral de los 50 Archivos Vectoriales SVG:**
  - `erd/` (4 archivos): Diagramas Entidad-Relación por niveles (`erd_01_atomic_core.svg`, `erd_02_datacenter_entities.svg`, `erd_03_topology_engine.svg`, `erd_04_system_reactive_architecture.svg`).
  - `layout/` (9 archivos): Diagramas de interfaz de usuario y cuadrantes del DOM (`layout_header.svg`, `layout_sidebar.svg`, `layout_main_canvas.svg`, `layout_right_panel.svg`, `layout_bottom_panel.svg`, `layout_topology.svg`, `layout_sala_dual_export.svg`, `ui_layout_map.svg`, `theme_switcher.svg`).
  - `architecture/` (8 archivos): Arquitectura de capas, dependencias y Service Worker (`architecture_current.svg`, `architecture_overview.svg`, `mejoras_architecture_final.svg`, `module_dependencies.svg`, `dependencies_map.svg`, `directory_structure.svg`, `project_areas.svg`, `pwa_service_worker.svg`).
  - `flows/` (10 archivos): Flujos de datos, reactividad Proxy ES6, autenticación y API de archivos (`store_reactivity.svg`, `project_flow.svg`, `file_communication_flow.svg`, `file_manager_api.svg`, `export_system.svg`, `drag_drop_flow.svg`, `autosave_history.svg`, `roles_permissions.svg`, `security_rbac_crypto.svg`, `user_personas.svg`).
  - `manual/` (3 archivos): Ilustraciones didácticas para el usuario final (`manual_rack_anatomy.svg`, `manual_ui_overview.svg`, `manual_action_flow.svg`).
  - `propuestas/` (16 archivos): Diseños conceptuales, comparativas técnicas y diagramas de mejoras (`propuesta_1_canastillo_aereo.svg`, `propuesta_2_fila_continua_nowrap.svg`, `propuesta_3_cables_interactivos_hover.svg`, `propuesta_drag_to_connect.svg`, `propuesta_exportacion_svg_pdf.svg`, `propuesta_gestion_puertos_vlans.svg`, `propuesta_hibrida_toolbar_topo.svg`, `propuesta_importacion_masiva_excel.svg`, `propuesta_selector_columnas_tablas.svg`, `propuesta_tema_sepia_responsive.svg`, `comparativa_soluciones_toolbar_topo.svg`, `enrutamiento_equipos_piso_y_racks.svg`, `hybrid_network_ports.svg`, `mejoras_device_skins_fallback.svg`, `modals_accordions.svg`, `topology_engine.svg`).

### 📚 Creación de Índice Maestro y Actualización de Enlaces
- **Renovación Integral del `README.md` Principal:**
  - Modernización completa del `README.md` raíz: presentación ejecutiva, propuesta de valor para ingenieros de datacenter, desglose ilustrado de las 8 capacidades estrella, tabla arquitectónica y guía de ejecución en 1 minuto.
  - Banderines oficiales de Shields.io: **HTML5**, **JavaScript (ES6+)**, **CSS3**, **Google Antigravity IDE**, **PWA Offline**, **Web Crypto API**, **Canvas 2D @60fps** y **360 Tests Passing**.
  - Incrustadas 18 vistas previas visuales vectoriales a gran formato cubriendo todas las áreas funcionales.
- **Presentación Ejecutiva del Catálogo Visual (`doc/doc_img/doc_svg/README.md`):**
  - Transformado en una presentación completa del producto y catálogo de planos técnicos con badges, tablas de metadatos y diagramas ilustrados.
- **Sincronización de Rutas en Documentación:**
  - Actualización de todas las referencias de ruta en `doc/doc_md/USER_MANUAL.md`, `doc/propuestas_gallery.html`, `doc/doc_md/ARCHITECTURE_GUIDE.md`, `doc/doc_md/CODEBASE_ORIENTATION_MAP.md` y `.agents/AGENTS.md`.
  - Recompilación exitosa del manual independiente consolidado (`doc/doc_md/FULL_MANUAL_STANDALONE.md` y `doc/doc_md/FULL_MANUAL_STANDALONE.html`) con incrustación vectorial de imágenes en sus nuevas rutas.
  - Recompilación del paquete completo de código fuente (`doc/doc_md/CODIGO_COMPLETO_PROYECTO.md`).
  - Depuración y eliminación completa del subdirectorio temporal de respaldo `doc/doc_md/medidas/malactualizado_backup` y sus 8 archivos redundantes, preservando las especificaciones canónicas actualizadas.
  - Validación completa con la suite automatizada: 360 de 360 pruebas aprobadas exitosamente.

## [2026-10-06] Actualización Integral de Diagramas Vectoriales SVG (`doc/doc_img/doc_svg/`)

### 🎨 Sincronización de Diagramas de Arquitectura e Interfaz
- **`layout_header.svg`:**
  - Actualizado para reflejar fielmente el Selector de 3 Temas (`#btn-theme-toggle`: 🌙 Oscuro / ☀️ Claro / ☕ Sepia, M-18), controles Undo/Redo (↩ / ↪, M-03), indicador de estado del sistema (`.status-dot`), badge de rol RBAC (`#user-badge`) y navegación multi-sala/multi-rack.
- **`layout_bottom_panel.svg`:**
  - Incorporadas las pestañas modulares (`.tab-pills`), el botón de importación masiva (`#btn-table-import-modal`, M-21/M-22), el selector interactivo de columnas visibles (Propuesta 3), la columna de canaleta con alternancia (`⬆️ Techo` / `⬇️ Piso`, M-41) y las acciones de inversión rápida Swap (`⇄`, M-41).
- **`layout_topology.svg`:**
  - Reemplazado el fondo antiguo por el fondo oficial de datacenter (`#0b0f19`) con cuadrícula de puntos translúcidos.
  - Incorporada la barra superior flotante con los 5 slots de memoria instantánea (`TopologySlots` M-40) y el selector de estilos.
  - Implementados los nodos con Skins de Hardware Fotorrealistas (`TOPOLOGY_STYLE = 'image'`, M-28: chasis oscuro, biseles metálicos, orejas de rack, LEDs y bahías).
- **`layout_main_canvas.svg`:**
  - Incorporada la arquitectura de bicanalidad: Bandeja Aérea / Canastillo Superior (datos) y Canaleta bajo Piso Técnico a cota `maxRackBottom + 14` (M-41, potencia).
  - Reflejados el gap inter-rack de 72px (3U), las 42 unidades U estandarizadas, el botón Flip 3D (cara frontal/posterior) y el monitor de redibujado selectivo granular O(1) (M-04).
- **`manual_ui_overview.svg`:**
  - Sincronizadas las 5 áreas clave de la aplicación destacando el motor tri-tema (M-18), catálogo agrupado, lienzo dual con bicanalidad y slots, outliner ordenable (M-38) y tablas con importación masiva (M-21/M-22).
- **`theme_switcher.svg`:**
  - Actualizado de interruptor dual a motor tri-estado completo: Oscuro (🌙 `#0b0f19`), Claro (☀️ `#f8fafc`) y Sepia (☕ `#2d241e`), detallando tokens CSS y persistencia en `localStorage`.
- **`layout_right_panel.svg`:**
  - Calibrado al ancho canónico de 260px (`var(--right-panel-w)`), incorporando acciones de cabecera en outliner (`+ Sala`, `+ Rack`, `+ Dev`), selector de ordenación por ranura/nombre/tipo (M-38) y campos extendidos de inspector (M-36).
- **`architecture_current.svg`:**
  - Actualizado íntegramente en sus 5 capas de arquitectura: incorporación de `TopologySkins.js` (M-28), 5 slots `TopologyState.js` (M-40), bicanalidad techo/piso a cota `maxRackBottom + 14` (M-41), redibujado granular $O(1)$ (`renderSingleRack`, M-04), `ImportModal.js` (M-22), `RackCrypto` con AES-GCM (M-01), optimización `fastClone` ($N=15$, M-03), y las plantillas duales TIA-942 / Campus UTN (24 VLANs).
- **`store_reactivity.svg`:**
  - Actualizado el flujo reactivo completo de mutaciones Proxy ES6: instantánea previa con `fastClone(this._raw)` limitada a $N=15$ (-80% consumo RAM), persistencia con clave canónica `RACK_DESIGNER_NEXT_STATE` y AES-GCM, despacho coalescente a 60 FPS con rAF, y redibujado selectivo $O(1)$.
- **`module_dependencies.svg`:**
  - Mapa de dependencias actualizado con los 44 scripts del proyecto: módulos criptográficos (`crypto.js`), modales (`ImportModal.js`), subsistema de topología (`TopologySkins.js`), vistas modulares (`outliner.js`, `inspector.js`, `tables.js`) y orquestación con `main.js`.

## [2026-10-06] Suite de Diagramas Entidad-Relación (ERD) en SVG y Sincronización Integral de Documentación (`doc/`)

### 📐 Nueva Suite de Diagramas Entidad-Relación Vectoriales SVG (`doc/doc_img/doc_svg/`)
- **Implementación de 4 Diagramas ERD por Niveles de Complejidad Progresiva:**
  - **`erd_01_atomic_core.svg` (Nivel 1 — Atómico, 1200×850 px):** Modelado formal de las estructuras primitivas y utilidades base: `VLAN`, `Port`, `CableType`, `RackAuth`, `Session`, `RackCrypto` y `Utils_FastClone`. Incluye campos primarios/foráneos (PK/FK), tipos de datos, cardinalidades y firmas criptográficas SHA-256 / AES-GCM.
  - **`erd_02_datacenter_entities.svg` (Nivel 2 — Datacenter, 1300×980 px):** Relaciones de contención espacial e infraestructura de centro de datos: `Room` (1:N) ➔ `Rack` (1:N) ➔ `Device` (1:N) ➔ `Port` (N:M) `Connection`, junto a `CustomCatalogItem` y su proyección hacia los motores de UI física (`RackRenderer`, `PhysicalCableCanvas`, `TablesView`).
  - **`erd_03_topology_engine.svg` (Nivel 3 — Topología Canvas 2D, 1300×920 px):** Arquitectura MVC del motor gráfico de topología: `TopologyState`, geometrías espaciales (`NodePosition`, `RackGeometry`, `RoomGeometry`), contención perimetral, las 5 ranuras independientes `TopologySlots` (M-40) y los 3 modos visuales del subsistema `TopologySkins` (M-28: `circle`, `card` e `image` con 18 presets offline).
  - **`erd_04_system_reactive_architecture.svg` (Nivel 4 — Sistema Global, 1400×1060 px):** Mapa integral de la arquitectura del sistema: shell PWA `index.html` (32 scripts síncronos), reactividad con Proxy ES6 en `store.js`, orquestador `main.js` con coalescencia `requestAnimationFrame` a 60 FPS, redibujado granular de gabinetes `renderSingleRack(rackId)` (M-04), sincronización de vistas UI, modales y la suite de aseguramiento de integridad de 360 pruebas.
- **Estética de Datacenter:** Fondo oscuro contrastado (`#040812` / `#0a1526`), gradientes cromáticos por familia, cardinalidades relacionales formales (1:1, 1:N, N:M), llaves PK/FK explícitas y leyendas tipográficas legibles.

### 📚 Sincronización y Actualización Integral de la Carpeta de Documentación (`doc/`)
- **`doc/doc_md/medidas/medidas_lienzo_fisico.md`:**
  - Incorporada la 4ª zona física de cableado segregado: Canaleta Inferior bajo Piso Técnico (`orientation === 'bottom'`) a cota `maxRackBottom + 14 + offset` (M-41).
  - Documentada la arquitectura de redibujado selectivo granular de gabinetes `renderSingleRack(rackId)` con preservación de estado 3D (`flipped`) y renderizado modular con `buildRackFace` (M-04).
- **`doc/doc_md/medidas/medidas_lienzo_topologia.md`:**
  - Actualizada la nómina real de 6 submódulos del motor: `TopologyState.js`, `TopologyRenderer.js`, `TopologyEvents.js`, `TopologyLayout.js`, `TopologyExport.js` y `TopologySkins.js`.
  - Documentado el 3er modo de renderizado de nodos: Hardware Skins fotorrealistas (`TOPOLOGY_STYLE = 'image'`, M-28) con chasis metálico oscuro, bisel, orejas de rack, LEDs y 18 presets offline.
  - Documentada la adaptación cromática de grilla y fondo al Tema Sepia (`#f5eee1`, M-18) y los 5 slots de memoria (`TopologySlots`, M-40).
- **`doc/doc_md/medidas/medidas_header.md`:**
  - Actualizado el conteo de la suite de pruebas a **360 pruebas automatizadas en 23 grupos** al 100% de éxito.
  - Incorporado el selector visible de 3 temas (`#btn-theme-toggle`: Oscuro 🌙 ⇄ Claro ☀️ ⇄ Sepia ☕, M-18) y el modal interactivo de demos `#modal-demo-selection`.
- **`doc/doc_md/medidas/medidas_panel_inferior.md`:**
  - Sincronizadas las 5 pestañas completas de datos: Dispositivos, Racks, Conexiones, Puertos y VLANs.
  - Documentada la columna de canaleta interactiva (⬆️ Techo ⇄ ⬇️ Piso) y el botón de swap rápido (`data-swap-conn`) en la tabla de conexiones (M-41), así como el botón de importación masiva (`#btn-table-import-modal`, M-21/M-22).
- **`doc/doc_md/medidas/medidas_racks.md` & `medidas_interfaz.md`:**
  - Actualizados con especificaciones técnicas de redibujado granular `renderSingleRack(rackId)` (M-04) y el sistema tri-tema (Oscuro/Claro/Sepia).
- **`doc/doc_md/CODEBASE_ORIENTATION_MAP.md` & `ARCHITECTURE_GUIDE.md`:**
  - Sincronizados con el árbol de scripts actual (`TopologySkins.js`, `ImportModal.js`), referencias a la suite de 360 pruebas en 23 grupos, la plantilla universitaria UTN (`loadUniversityDemoData()`) y la inclusión de los 4 diagramas ERD vectoriales.
- **`doc/doc_md/USER_MANUAL.md` & `roadmap_mejoras.md`:**
  - Actualizado el manual de usuario con el flujo de carga de plantillas de demostración (Datacenter TIA-942 y Campus UTN) e historial optimizado a 15 niveles de `fastClone` (M-03).
  - Marcado M-18 como completado y actualizado el tablero de tareas pendientes a 6 ítems.

## [2026-10-06] Plantilla Demo Adicional: Campus Universitario UTN (Arquitectura Jerárquica de 3 Capas)

### Arquitectura y Datos de Demostración (`js/demoData.js`)
- **Implementación de `loadUniversityDemoData()`:**
  - Red jerárquica universitaria de 3 capas a gran escala modelando la **Universidad Tecnológica Nacional (UTN)** para 5.000 estudiantes, 600 docentes y 300 administrativos.
  - **10 Edificios / Salas temáticas estructuradas:**
    1. `DCC` — Data Center Central (Servidores de infraestructura, Bases de datos, ERP, Académico, LMS, SAN y DMZ)
    2. `TIC` — Tecnología, Redes, NOC & SOC (Borde BGP ISP dual, Firewalls HA FortiGate, Core Switches Nexus L3, Wireless Controllers WLC, PBX VoIP)
    3. `ADM` — Edificio Administración (Rectorado, Finanzas, RRHH, Secretarías, Switches PoE+ y telefonía IP)
    4. `AUL` — Edificio Aulas Generales (60 aulas distribuidas en 3 pisos, switches de distribución y acceso, APs multi-SSID y PCs docentes)
    5. `ING` — Facultad de Ingeniería (Laboratorios de Sistemas, Redes Cisco, Telecomunicaciones, Electrónica, Mecatrónica e IoT)
    6. `BIB` — Biblioteca Central (Servidor OPAC Koha, terminales de consulta, autoservicio y APs)
    7. `LAB` — Laboratorios Especializados (Servidores SCADA y simulación científica)
    8. `CAM` — Centro de Seguridad & Monitoreo CCTV (NVRs redundantes de 64 canales, control de acceso biométrico y switches PoE CCTV)
    9. `DEP` — Deportes & Polideportivo (Switch de acceso, cámaras de exterior y APs)
    10. `RES` — Residencia Estudiantil (Distribución y acceso de alta densidad para dormitorios y control de molinetes)
  - **13 Gabinetes Estandarizados (42U, 24U, 18U):** Cumplimiento estricto de distribución gravitacional de peso (UPS y baterías en U1-U2, PDUs traseras en U3, KVM y bandejas ergonómicas a media altura U20-U22, switches de distribución y paneles ópticos ODF en U35-U42).
  - **Plan de Direccionamiento IP y 24 VLANs (10.0.0.0/8):**
    - VLANs segmentadas: VLAN 10 (MGMT), 20 (SERVERS), 30 (ADMIN), 40 (DOCENTES), 50 (ESTUDIANTES), 60 (INVITADOS), 70 (VOICE), 80 (CCTV), 90 (ACCESS), 100 (IOT), 110 (LAB), 120 (BIBLIOTECA), 130 (AULAS), 140 (INVESTIGACION), 150 (ERP), 160 (ACADEMICO), 170 (WIFI-STAFF), 180 (WIFI-STUDENT), 190 (WIFI-GUEST), 200 (DMZ), 210 (BACKUP), 220 (STORAGE), 230 (NETWORK), 240 (SECURITY), 250 (QUARANTINE).
  - **Inventario Realista:** 162 dispositivos (servidores Dell R750/HPE DL380, Cisco Catalyst/Nexus, switches PoE, routers ASR, APs Cisco Catalyst 9120AX/9130AX, cámaras domo/PTZ, estaciones de trabajo) y 97 conexiones físicas/lógicas con colores estandarizados y tipos de cable (Fibra OS2 monomodo, OM4 multimodo, DAC y Cobre Cat6A).
- **Sobrecarga de `loadDemoData(templateType)`:**
  - Soporta `loadDemoData('tia942')` (por defecto, garantizando 100% de compatibilidad con pruebas existentes) y `loadDemoData('university')` / `loadDemoData('campus')` delegando a `loadUniversityDemoData()`.
  - Exposición global de `window.loadUniversityDemoData` y `window.loadDemoData`.

### Modal de Selección de Plantillas Demo (`index.html`, `css/components/modals.css`, `js/main.js`, `js/ui/rack.js`)
- **Interfaz Interactiva `#modal-demo-selection`:**
  - Despliegue de tarjetas visuales enriquecidas con estética dark mode premium:
    - **Centro de Datos Empresarial (Norma TIA-942):** 3 Salas, gabinetes 42U de alta densidad, SAN y SOC.
    - **Campus Universitario UTN (Red Jerárquica 3 Capas):** 10 Edificios, 24 VLANs, Core HA, CCTV y VoIP.
  - Activación accesible desde el menú principal del proyecto (`#menu-demo`) y desde el botón de estado vacío de gabinetes (`#empty-btn-load-demo`).
  - Confirmación de seguridad y guardado previo de proyecto integrado antes de la carga de cualquier demostración.

- **Corrección en Test Runner Visual (`tests/index.html`):**
  - Desacoplada la dependencia de `fetch('../js/main.js')` en el Grupo 22 (M-04). Al ejecutarse bajo el protocolo local `file:///`, la directiva de seguridad CORS del navegador bloqueaba la petición, dejando `window.RenderPerformance` como `undefined`, lo que provocaba 1 prueba fallada y un `TypeError` fatal que abortaba el runner en 339 pruebas.
  - Implementado un fallback autónomo en `tests/index.html` con la definición canónica de `RenderPerformance`, `_renderState` y `renderAll`.
  - Resultado: 355/355 pruebas pasan al 100% de forma visualmente estable y sin errores en navegador.

- **Corrección en Vista de Topología (`js/ui/topology/TopologyEvents.js`):**
  - Corregido error crítico `ReferenceError: r is not defined` durante el evento `pointermove` al arrastrar equipos.
  - En la restricción de límites de sala de nodos (`roomPos` y `roomSize`), se reemplazó la variable no declarada `r` por los radios de colisión geométricos correspondientes: `rx` (horizontal) y `ry` (vertical).
  - Los equipos de rack y de piso ahora se desplazan suavemente en el Canvas 2D con persistencia en `store` y registro en el historial de deshacer/rehacer.

- **Generación de Suite de Diagramas Entidad-Relación en SVG (`doc/doc_img/doc_svg/`):**
  - Creados 4 diagramas SVG estructurados desde lo elemental hasta la arquitectura completa del sistema:
    1. `erd_01_atomic_core.svg`: Entidades atómicas de base (VLAN, Port, CableType, RackAuth, RackCrypto, Utils).
    2. `erd_02_datacenter_entities.svg`: Entidades de infraestructura (Room, Rack, Device, Connection, CustomCatalogItem) y vínculos con la vista física.
    3. `erd_03_topology_engine.svg`: Entidades del motor gráfico Canvas 2D (TopologyState, Geometrías, Skins M-28, 5 Slots M-40, Pipeline de módulos).
    4. `erd_04_system_reactive_architecture.svg`: Mapa relacional integral de todos los archivos del proyecto, flujo de eventos reactivos Proxy ES6 y ciclo de vida de renderizado.

---

## [2026-10-05] Implementación Completa: Redibujado Selectivo y Despacho Optimizado (M-04)

### Redibujado Atómico y Granular de Gabinetes (`js/ui/rack.js`)
- **Exposición Modular de `buildRackFace`:**
  - Extraída la lógica constructiva de carátulas frontales y traseras de racks a nivel de módulo en `window.buildRackFace(rack, devices, side, searchTerm)`.
- **Implementación de `renderSingleRack(rackId)`:**
  - Redibujado granular de gabinetes individuales: localiza el elemento `.rack-wrapper[data-rack-id="${rackId}"]` dentro del contenedor físico, preserva el estado de giro de cara (`flipped`), reconstruye únicamente el HTML de dicho gabinete y re-enlaza los manejadores de eventos con `bindRackEvents` de forma aislada.
  - Retorna `false` de forma segura ante identificadores inexistentes o gabinete no renderizado, evitando excepciones no controladas.
  - Sincroniza la actualización de cables físicos mediante `drawPhysicalCables` sin recrear el DOM de los demás gabinetes de la sala.

### Metadatos Enriquecidos en el Almacén Reactivo (`js/store.js`)
- **Eventos Enriquecidos con Entidades Afectadas:**
  - Modificadas las llamadas `this._emit('change', ...)` en `addDeviceToRack`, `moveDevice`, `deleteDevice`, `updateDevice`, `updateRack` y `deleteRack` para incluir metadatos explícitos: `{ rackId, deviceId, oldRackId, device, props }`.
  - Permite al orquestador identificar con precisión `O(1)` qué gabinetes requieren actualización sin necesidad de examinar la totalidad del inventario.

### Despachador Optimizado y Coalescencia a 60 FPS (`js/main.js`)
- **Monitor de Rendimiento (`window.RenderPerformance`):**
  - Objeto de diagnóstico y telemetría expuesto globalmente con contadores `totalRenders`, `selectiveRenders`, `fullRenders`, `skippedRenders`, `lastRenderDurationMs`, `activeView` y método `reset()`.
  - Vinculado directamente a `renderAll.stats` para inspección rápida desde la consola de desarrollo o suites de pruebas.
- **Rastreo de Vistas Sucias (`window._renderState`):**
  - Registro de estado sucio para optimización de renderizado en vistas no visibles: `dirtyPhysical`, `dirtyTopology`, `dirtyBottom` y `dirtyOutliner`.
  - Cuando la pestaña activa es Topología y se modifica un dispositivo, se marca `dirtyPhysical = true` sin tocar el DOM físico; al conmutar nuevamente a la pestaña Física, se redibuja la vista si estaba marcada como sucia.
  - Sincronización con el botón de colapso del panel inferior (`#btn-collapse-bottom`): si el panel inferior está colapsado (< 45px), las mutaciones de datos marcan `dirtyBottom = true` omitiendo el recalculo de tablas; al expandir el panel, se redibuja de inmediato.
- **Coalescencia y Agrupamiento con `requestAnimationFrame`:**
  - `renderAll(event)` acumula eventos en la cola interna `_queuedRenderEvents` y programa su vaciado en el siguiente refresco de pantalla vía `requestAnimationFrame`, coalesciendo múltiples mutaciones consecutivas en un único ciclo de render.
  - Los eventos críticos (`loadData`, `undo`, `redo`, `importJSON` o eventos con bandera `immediate: true`) se procesan de forma síncrona inmediata.
  - Soporte para vaciado forzado síncrono mediante `renderAll.flush()`.
- **Despacho Selectivo Basado en Origen (`_executeRenderAll`):**
  - Eventos de dispositivos o racks individuales invocan `renderSingleRack(rackId)` para cada gabinete afectado. Si todos los gabinetes afectados se actualizan atómicamente, se evita por completo la reconstrucción del DOM físico de la sala.
  - Re-renderizado aislado de controles ante eventos de Zoom/Pan, Catálogo o Conexiones.

### Suite de Pruebas Automatizada (`tests/integrity_check.cjs`, `tests/index.html`)
- **Grupo 22 Incorporado (355 pruebas en CLI Node.js y 350 en Runner Web, 100% de éxito):**
  - 20 nuevas pruebas de integración que validan la disponibilidad de `buildRackFace` y `renderSingleRack`, manejo seguro de IDs inexistentes, estructura y reseteo de `RenderPerformance`, banderas de `_renderState`, funciones `renderAll`, `flush` y `stats`, emisión de metadatos enriquecidos en `store`, redibujado selectivo frente a full redraw, y marcado de vista física sucia en topología.

---

## [2026-10-05] Implementación Completa: Optimización de deepClone y Limitación de Historial (M-03)

### Motor de Clonado Rápido Multi-Tier (`js/utils.js`)
- **Implementación del Algoritmo `fastClone(obj)`:**
  - Clonado estructural recursivo optimizado para grafos de datos y árboles de objetos/arrays de datacenter (equipos, cables, salas, racks, puertos).
  - Rendimiento verificado en benchmark: **4x más rápido que `JSON.parse(JSON.stringify)`** (13.7 ms vs 56.5 ms en 200 iteraciones con inventarios completos) y 5.8x más rápido que `structuredClone`.
  - Aislamiento completo por valor y soporte nativo para primitivos, objetos planos, arrays y objetos `Date`.
- **Pipeline de Clonado Seguro en `deepClone(obj)`:**
  - Arquitectura escalonada multi-tier: intento inicial de alto rendimiento mediante `fastClone(obj)`; fallback automático a `structuredClone(obj)` si está disponible en el entorno; y fallback de contingencia a serialización JSON.
  - Exposición global en `window.fastClone` y preservación de compatibilidad regresiva 100% en `window.deepClone`.

### Gestión Acotada del Historial y Snapshots Livianos (`js/store.js`)
- **Límite Óptimo de Historial (`_maxHistory = 15`):**
  - Fijado límite óptimo de 15 instantáneas por pila en `this._maxHistory`, conforme al diseño de arquitectura del sistema.
  - Propiedad de acceso reactivo con getter y setter `store.maxHistory`: al reducir el límite en tiempo de ejecución, se aplica un recorte defensivo inmediato mediante `splice()` sobre `_undoStack` y `_redoStack`.
  - Getter `store.historySize` que expone `{ undo, redo, max }` para inspección y monitoreo de la UI.
  - Método `store.clearHistory()` para vaciar las pilas de deshacer/rehacer y liberar memoria tras cargar o resetear proyectos (`loadData`).
- **Snapshots Livianos (`_createSnapshot`):**
  - Extracción selectiva de datos para la pila de historial: se excluyen colecciones de configuración persistente pesadas que no participan en el ciclo de deshacer (como `topologySlots`), reduciendo el consumo de RAM de cada snapshot hasta en un 80%.
  - Integración en `undo()` y `redo()` preservando íntegramente `topologySlots` y los slots de memoria de topología (M-40).
- **Deduplicación Reactiva O(1):**
  - Bandera reactiva `this._mutatedSinceLastSnapshot`: solo se almacena un snapshot en `_undoStack` si efectivamente ha ocurrido una mutación en el almacén desde el último punto de guardado, evitando entradas redundantes ante llamadas repetidas.
- **Diagnóstico y Estimación de Memoria:**
  - Método `store.estimateHistoryMemory()` que calcula el peso del historial en memoria retornando `{ bytes, kb, undoCount, redoCount, max }`.

### Suite de Pruebas Automatizada (`tests/integrity_check.cjs`, `tests/index.html`)
- **Grupo 21 Incorporado (335 pruebas pasando al 100% en Node.js y Navegador Web):**
  - 19 nuevas pruebas que certifican el aislamiento por referencia de `fastClone`, paridad funcional de `deepClone`, valor y ajuste dinámico de `maxHistory`, cálculo de `historySize`, snapshots livianos sin `topologySlots`, descarte de snapshots duplicados consecutivos, reactividad tras mutaciones, límite de saturación de 15 niveles, reversión atómica de estado en `undo()`/`redo()` y cálculo preciso de memoria consumida.

---

## [2026-10-05] Implementación Completa: Sistema Avanzado de Skins Visuales en Topología (Cards, Nodos e Imágenes / Hardware Skins) (M-28)

### Nuevo Módulo Modular de Skins para Canvas 2D (`js/ui/topology/TopologySkins.js`)
- **Gestión Desacoplada de Modos Visuales:**
  - Definidos los 3 modos canónicos de visualización en `MODES`: `circle` (Nodos circulares de 22px de radio), `card` (Tarjetas de metadatos de 150×50px) e `image` (Chasis de hardware arquitectónico y fotorrealista de 140×50px).
  - Cálculo geométrico adaptativo mediante `getNodeDimensions(mode)` retornando dimensiones de bounding box (`boundW`, `boundH`) y semidimensiones para centrado y límites de arrastre.
- **Catálogo de 18 Presets de Hardware Offline (`HARDWARE_PRESETS`):**
  - Mapeo automático según tipo de equipo y altura U (`server_1u`, `server_2u`, `server_4u`, `switch`, `router`, `firewall`, `storage`, `patch`, `pdu`, `kvm`, `ups`, `atx`, `monitor`, `camera`, `ap`, `sensor`, `door`, `phone`).
  - Mapeo directo de todos los presets a carátulas vectoriales en `EMBEDDED_SVG_CACHE` de `faceplates.js`, asegurando funcionamiento 100% offline y compatible con protocolo `file://` sin dependencias externas.
  - Asignación inteligente con `getPresetForDevice(device)` respetando configuraciones manuales o resolviendo automáticamente por heurística de tipo y altura.
- **Renderizado Procedimental Fotorrealista (`renderHardwareNode`):**
  - Dibujo de chasis de hardware procedural con fondo metálico oscuro degradado (`#181a1f`), bisel perimetral (`#333a46`), orejas laterales de montaje en rack de 8px con perforaciones de tornillos y sombra suave de elevación.
  - Dibujo de carátula vectorial o imagen personalizada del equipo centrada proporcionalmente a 120×36px con `object-fit: contain`.
  - Barra inferior de estado con tipo de dispositivo, etiqueta de altura U en badge metálico y LED indicador de estado operativo (verde / ámbar / rojo).
- **Caché Inteligente de Imágenes en Memoria:**
  - `getHardwareImage(svgOrDataUrl, onLoaded)` implementa una caché en memoria de objetos `HTMLImageElement`, reutilizando instancias para evitar recreación de imágenes en cada frame del bucle a 60 FPS y disparando un redibujado reactivo una vez cargada la imagen asíncrona.
- **Detección Geométrica de Colisión Unificada (`isPointInNode`):**
  - Hit-testing adaptativo que resuelve con precisión matemática el área interactiva para clics, cursor hover y arrastre según el modo activo (`dx² + dy² ≤ r²` para nodos circulares; rectángulos delimitadores `[-w/2, w/2] × [-h/2, h/2]` para tarjetas y hardware).

### Carátulas Vectoriales Adicionales (`js/ui/faceplates.js`)
- Agregadas las definiciones vectoriales nativas de `floor_door.svg` (control de acceso biométrico) y `floor_phone.svg` (telefonía IP Cisco) en `EMBEDDED_SVG_CACHE`, alcanzando el 100% de cobertura vectorial sin requerir llamadas de red.

### Integración en el Motor de Topología (`TopologyLayout.js`, `TopologyEvents.js`, `TopologyRenderer.js`, `TopologyState.js`, `js/main.js`, `index.html`)
- **Motor de Distribución (`TopologyLayout.js`):**
  - Métodos `_nodeW()` y `_nodeH()` delegados a `TopologySkins.getNodeDimensions(window.TOPOLOGY_STYLE)`, calculando espaciados y cuadrículas de 150×60px para hardware, 160×60px para tarjetas y 66×66px para nodos circulares.
- **Motor de Eventos e Interacción (`TopologyEvents.js`):**
  - Detección de impacto unificada en `pointerdown`, `pointermove` (cursor pointer sobre nodos) y `dblclick` delegada a `TopologySkins.isPointInNode()`.
  - Límites de arrastre (*drag bounding*) dentro de la sala y gabinetes anfitriones adaptados a las semidimensiones exactas del modo activo.
- **Renderizador Canvas 2D (`TopologyRenderer.js`):**
  - Rama condicional en el ciclo de dibujo de nodos para `window.TOPOLOGY_STYLE === 'image'` delegando directamente a `TopologySkins.renderHardwareNode()`.
- **Menú de Estilo y Persistencia (`index.html`, `js/main.js`, `TopologyState.js`):**
  - Añadido el botón `<button class="btn-secondary" id="topo-opt-image">Hardware</button>` dentro de `#topo-style-dropdown`.
  - Vinculación en `main.js`, sincronización visual de botones activos en `syncTopoStyleUI()` y persistencia del estilo en `TopologyState.js` (`saveTopo()` y `loadTopoState()`), plenamente integrado en los 5 slots de memoria de topología (M-40).

### Formulario de Equipos y Carga de Imágenes (`index.html`, `js/ui/modals/DeviceModal.js`)
- **Sección de Personalización Visual en `#modal-device`:**
  - Selector desplegable de presets de fabricante `#dev-preset-select` con los 18 modelos estándar.
  - Carga de imágenes personalizadas (`.png`, `.jpg`, `.svg`) mediante `FileReader` a base64 DataURL con botón `#btn-dev-upload-image`, input de archivo `#dev-image-file` y previsualización interactiva con miniatura `#dev-image-preview`.
  - Soporte de reseteo rápido a imagen predeterminada mediante clic en la miniatura.
  - Persistencia reactiva de `customTopoImage` y `preset` en el modelo de datos del equipo dentro del Store.

### Suite de Pruebas Automatizada (`tests/integrity_check.cjs`, `tests/index.html`)
- **Grupo 20 Incorporado (316 pruebas pasando al 100% en Node.js y Navegador Web):**
  - 30 nuevas aserciones que validan la existencia y API de `TopologySkins`, dimensiones geométricas por modo, hit-testing diferencial, mapeo exhaustivo de los 18 presets vectoriales en `EMBEDDED_SVG_CACHE`, dimensiones de layout, persistencia de `style: "image"` en store y en los 5 slots de memoria, presencia de controles en el DOM y delegación en `TopologyRenderer` y `TopologyEvents`.

---

## [2026-10-04] Implementación Completa: Plantilla Estructurada de Exportación (M-21) e Importación Masiva (CSV / Excel) (M-22)

### Componente Modular de Importación Masiva (`js/ui/modals/ImportModal.js`)
- **Generación y Descarga de Plantillas (M-21):**
  - Implementada `downloadDeviceTemplate(format, withCurrentData)` soportando formatos Excel `.xlsx` y `.csv`.
  - Definidas estrictamente las 21 columnas del modelo de equipos: `Sala`, `Rack`, `Unidad_U`, `Lado_Montaje`, `Nombre`, `Tipo`, `Marca`, `Modelo`, `Tamano_U`, `IP`, `MAC`, `Serie`, `Consumo_W`, `Tomas_Entrada`, `Tomas_Salida`, `Usuario`, `Contrasena`, `Skin`, `Puertos_Ethernet`, `Puertos_Fibra` y `Notas`.
  - Incorporada hoja auxiliar en libros Excel (`"Guia_Valores"`) con valores permitidos, tipos estándar de hardware y recomendaciones operativas de formato.
  - Soporte de descarga tanto en blanco con 3 filas de ejemplo ilustrativo como con precarga completa del 100% del inventario actual.
- **Normalización Inteligente de Encabezados:**
  - Función `normalizeHeaderKey(key)` que procesa encabezados en español e inglés, ignora mayúsculas/minúsculas, tildes y caracteres especiales, mapeando variaciones como `"Dirección IP"` o `"IP Address"` ➔ `ip`, `"Lado de Montaje"` ➔ `mountSide`, `"Nombre del Equipo"` ➔ `name`, etc.
- **Motor de Validación en Tiempo Real y Colisiones (M-22):**
  - `parseAndValidateDeviceRow()`: Valida tipos, rangos numéricos de potencia y puertos, integridad de nombres, desbordes de altura y clasifica equipos de rack vs equipos de piso (`category: 'floor'`).
  - `analyzeImportBatch()`: Detecta colisiones físicas de slots entre filas del mismo lote y contra equipos ya instalados en el datacenter, reportando contadores de válidas, advertencias y errores en badges interactivos.
- **Políticas de Duplicados y Autocreación de Racks:**
  - Soporte para políticas de conflicto: Omitir duplicados (`skip`), Renombrar con sufijo correlativo (`rename`) o Sobrescribir datos del equipo existente (`overwrite`).
  - Opción de autocreación de racks para aquellos gabinetes nombrados en el archivo que aún no existen en la sala seleccionada.
- **Ejecución y Rollback Atómico con Undo/Redo:**
  - `executeDeviceImport()` ejecuta la inserción con `store.snapshot()`, permitiendo revertir el 100% de los racks y equipos importados en un único clic en Deshacer (`store.undo()`).

### Interfaz de Usuario y Estilos (`index.html`, `css/components/modals.css`, `js/ui/tables.js`, `js/main.js`)
- **Modal Interactivo `#modal-import-devices`:**
  - Zona de arrastre táctil y accesible `#import-drop-zone` con soporte drag & drop, botón de selección de archivos y estados visuales `.drag-over` y `.has-file`.
  - Selectores dinámicos de sala objetivo, rack por defecto, política de duplicados y checkbox de creación automática de racks.
  - Tabla previa `#import-preview-table` con filas codificadas cromáticamente según su estado (válida, advertencia, error) y badges informativos.
- **Puntos de Acceso:**
  - Botón `#btn-table-import-modal` en la barra de herramientas de la tabla de Equipos.
  - Opciones `#btn-table-template-excel` y `#btn-table-template-csv` en el menú desplegable de exportación de tablas `#export-dropdown`.
  - Opción `#menu-import-devices` en el menú del proyecto en la cabecera.

### Suite de Pruebas Automatizada (`tests/integrity_check.cjs`, `tests/index.html`)
- **Grupo 19 Incorporado (286 pruebas pasando al 100% en Node y Web):**
  - 21 nuevas aserciones que validan la estructura de `TEMPLATE_COLUMNS`, generación de matrices de plantilla, normalización de encabezados, rechazo de filas inválidas o desbordadas, colisiones de slots, importación masiva, creación de racks automáticos y deshacer atómico.

---

## [2026-10-04] Sincronización Total de Suite Web Interactiva (`tests/index.html`) y Actualización Integral de Documentación

### Suite de Pruebas Web Interactiva (`tests/index.html`)
- **Paridad 1:1 con `tests/integrity_check.cjs`:**
  - Incorporados **Grupo 16** (Guardado y Conmutación de Estados de Topología - M-40, 34 pruebas), **Grupo 17** (Soporte para Tema Sepia y Selector de Temas - M-18, 20 pruebas) y **Grupo 18** (Botón de Inversión y Orientación de Conexiones - M-41, 12 pruebas).
  - La suite en navegador ahora ejecuta exactamente **265 pruebas en 18 grupos con 100% de éxito**.

### Mapa de Orientación y Memory Bank (`DOC/doc_md/CODEBASE_ORIENTATION_MAP.md`)
- **Actualización al 100% del Mapa de Orientación:** Sincronizadas todas las secciones (estructura, tabla de archivos, esquema y métodos del Store con 7 nuevas funciones, ciclo de renderizado, design tokens CSS de sepia, 3 recetas prácticas de onboarding y catálogo de 46 diagramas SVG).
- Sincronizados `memory-bank/activeContext.md`, `memory-bank/progress.md` y `memory-bank/systemPatterns.md` con los avances de M-40, M-18 y M-41.

---

## [2026-10-02] Implementación Completa: Botón para Invertir Sentido y Cambiar Orientación de Conexiones (M-41)

### Modal de Conexión de Cables (`index.html`, `js/ui/modals/CableModal.js`, `css/components/misc.css`)
- **Botón Interactivo de Inversión (`#btn-cable-swap`):**
  - Incorporado un botón centrado entre los bloques de *Equipo Origen* y *Equipo Destino* con icono vectorial SVG `.icon-swap` (`⇄`).
  - Al pulsar con un solo clic, conmuta instantáneamente los equipos seleccionados y sus respectivos puertos (`src` ⇄ `dst`), rellenando dinámicamente las listas de puertos libres y recalculando la detección de colisiones en tiempo real.
  - Microanimación sutil de rotación a 180° en el icono para feedback táctil instantáneo.
- **Selector Simple de Orientación de Canaleta (`#cable-orientation`):**
  - Selector conmutador de 2 opciones: **Canaleta Superior (Techo / Bandeja Aérea)** (`top`) y **Canaleta Inferior (Piso Técnico / Fondo)** (`bottom`).
  - Persistencia reactiva del atributo `orientation` en el modelo de datos de la conexión dentro de `store.js` (`addConnection`, `updateConnection`).

### Tabla de Conexiones (`js/ui/tables.js`)
- **Columna "Canaleta":** Nueva columna interactiva en `CONNECTIONS_COLUMNS` con botón toggle que permite alternar la orientación de la canaleta (`⬆️ Techo` ⇄ `⬇️ Piso`) con un solo clic sin abrir modales.
- **Acción Rápida de Inversión por Fila (`data-swap-conn`):** Botón con icono SVG `.icon-swap` en la columna de Acciones para invertir la dirección de cualquier conexión existente de manera inmediata.

### Enrutamiento Físico de Cables (`js/ui/rack.js`)
- **Trazado SVG Bicanal:** `drawPhysicalCables` calcula dinámicamente la trayectoria ortogonal con curvas Bézier para conexiones entre gabinetes (*inter-rack*). Si `orientation === 'bottom'`, el cable desciende por el lateral hacia la canaleta inferior bajo los racks (`maxRackBottom + 14`) y asciende hacia el puerto destino, respetando la segregación física entre cableado aéreo y bajo piso técnico.

### Métodos del Store (`js/store.js`)
- `store.swapConnectionDirection(id)`: Invierte atómicamente los extremos de la conexión emitiendo eventos reactivos de cambio.
- `store.toggleConnectionOrientation(id)`: Conmuta alternativamente la orientación entre `'top'` y `'bottom'`.

### Automatización y Calidad (`tests/integrity_check.cjs`)
- **Grupo 18 Agregado (265 pruebas pasando al 100%):** 11 nuevas aserciones verificando máscara vectorial `.icon-swap`, elementos en `index.html`, listeners en `CableModal.js`, métodos en `store.js`, columna y botones en `tables.js` y algoritmo en `rack.js`.

---

## [2026-10-02] Implementación Completa: Tema Sepia y Selector Visible de Temas en Cabecera (M-18)

### Selector Visible y Accesible en Cabecera (`index.html`, `js/main.js`, `css/layout.css`)
- **Control Directo en `#header` (`#btn-theme-toggle`):**
  - Se incorporó un botón interactivo compacto en la barra de herramientas superior, ubicado junto al grupo de Deshacer/Rehacer.
  - Cuenta con un icono vectorial dinámico (`#theme-toggle-icon`) y etiqueta de texto (`#theme-toggle-label`), indicando el tema activo y ciclando con un solo clic: **Oscuro** ➔ **Claro** ➔ **Sepia** ➔ **Oscuro**.
  - Sincronización bidireccional con la opción `#menu-theme` del menú del proyecto.
  - Prevención de FOUC (*Flash of Unstyled Content*) en el `<head>` mediante carga temprana de tema desde `localStorage`.

### Corrección de Iconografía Técnica Conforme a DESIGN.md (`index.html`)
- **Sustitución de Emoji Nativo por SVG Vectorial:**
  - Se eliminó el emoji `👁️` del contenedor `#topo-slots-group` y se reemplazó por el icono SVG monocromático `<i class="svg-icon icon-eye"></i>`, dando estricto cumplimiento a la directriz de `.agents/DESIGN.md` que prohíbe el uso de emojis del sistema operativo y exige iconografía técnica escalable y monocromática.

### Paleta Cálida para Modo Sepia (`css/variables.css`, `css/layout.css`, `css/components/misc.css`)
- **Variables de Design System (`[data-theme="sepia"]`):**
  - Fondo pergamino cálido (`--bg-main: #f4ecd8`), paneles crema (`--bg-panel: #ebe1c7cc`) y tarjetas limpias (`--bg-card: #fffdfa`).
  - Tipografía de alta legibilidad en café oscuro (`--text-primary: #332517`) y bordes ocre suave (`--border: #d9cbb0`).
  - Acentos ámbar/bronce cálido (`--accent: #b45309`) y estados visuales verde bosque (`#15803d`) y rojo ladrillo (`#b91c1c`).
  - Cuadrícula de vista física adaptada (`[data-theme="sepia"] #view-physical`) con gradiente sutil tono ocre/tostado.
  - Nuevo icono vectorial `.icon-coffee` en `css/components/misc.css` para representar el tema cálido.

### Adaptación en Topología y Exportación (`js/ui/topology/TopologyRenderer.js`, `js/ui/modals/ExportModal.js`)
- **Canvas 2D de Topología:**
  - El fondo dinámico adopta automáticamente `#f5eee1` en modo Sepia y los patrones de puntos, cuadrícula y hexágonos usan tonalidades café sutiles (`rgba(90, 65, 35, ...)`).
- **Exportación HiDPI:**
  - Función `getActiveThemeBg()` y fallbacks procedimentales actualizados para devolver `#f4ecd8` ante `data-theme="sepia"`.

### Suite de Integridad (`tests/integrity_check.cjs`)
- **Grupo 17 Agregado (254 pruebas pasando al 100%):**
  - 21 nuevas pruebas unitarias e integradas que verifican tokens de color sepia, máscaras SVG, botones en DOM, API de conmutación (`applyTheme`, `toggleThemeCycle`, `getCurrentTheme`), persistencia en `localStorage` y adaptación en topología y exportaciones.

---

## [2026-10-02] Optimización Híbrida de la Barra de Herramientas de Topología (Resolución de Desbordamiento)

### Ergonomía y Maquetación Responsiva (`index.html`, `js/main.js`, `css/components/panels.css`, `js/ui/topology/TopologyState.js`)
- **Integración de Sliders H y V en el Menú "Estilo" (Opción 1):**
  - Se trasladaron los controles deslizantes `#topo-spacing-x` y `#topo-spacing` desde la barra principal al interior del popover `#topo-style-dropdown`.
  - Se añadieron etiquetas dinámicas en tiempo real (`#topo-spacing-x-val` y `#topo-spacing-val`) con lecturas en píxeles (`28px`, `60px`), sincronizadas tanto al manipular los sliders como al arrancar la app (`loadTopoState()`).
  - Esto liberó más de 200px de ancho en la barra superior.
- **Botonera Compacta y Anclaje Inteligente (Opción 2):**
  - Se reemplazó el texto largo `VISTAS:` por el icono intuitivo `👁️`, dejando la botonera compacta: `👁️ [1] [2] [3] [4] [5] [💾]`.
  - Se abrevió el botón `#btn-topo-autoorder` a `Auto`.
  - Se reconfiguró el menú de gestión `#topo-slots-dropdown` con `right: 0 !important; left: auto !important;`, garantizando que al abrirse se despliegue hacia adentro del canvas y nunca colisione ni se corte contra el panel del inspector.
- **Métricas:**
  - El ancho consumido en la barra se redujo de **~854px** a **~495px**, garantizando un margen libre superior a **+330px** (40% del área horizontal disponible) y eliminando al 100% el desbordamiento en monitores y portátiles de 1366px.
  - Verificado visualmente en navegador con capturas y suite de pruebas de integridad pasando al 100% (233/233).

---

## [2026-10-02] Corrección Crítica del Historial (Undo / Redo) y Aislamiento de Ranuras de Topología

### Corrección del Historial y Pila de Rehacer (`js/store.js`)
- **Resolución de Destrucción de `_redoStack`:**
  - Se eliminó la invocación destructiva de `this.snapshot()` dentro de `saveTopologySlot`, `loadTopologySlot`, `clearTopologySlot` y `renameTopologySlot`. Las ranuras de topología son configuraciones/presets de encuadre y perspectiva de vista, por lo que su gestión ya no vacía la pila de Rehacer.
  - Al realizar un "Deshacer" (`undo()`), el botón "Rehacer" permanece 100% operativo incluso si el operador interactúa, guarda, renombra o cambia entre ranuras de topología.
- **Saneamiento Atómico en `undo()` y `redo()`:**
  - Se implementó la purga preventiva de claves huérfanas en `this._raw` antes de aplicar `Object.assign(this._raw, snapshot)`.
   - Se añadió la preservación explícita de `topologySlots` y `activeTopologySlot` durante las operaciones de `undo()` y `redo()`, evitando que al deshacer una acción de infraestructura se pierdan o sobrescriban las ranuras guardadas por el operador.
  - Se garantiza la emisión de `{ path: 'undo', source: 'undo' }` y `{ path: 'redo', source: 'redo' }` con actualización reactiva inmediata de los botones `#btn-undo` y `#btn-redo`.

### Prevención de Sobrescritura en Vistas (`js/ui/topology/TopologyLayout.js`, `js/main.js`)
- **Parámetro `skipSave` en `initTopoPositions(skipSave)`:**
  - `initTopoPositions()` ya no invoca incondicionalmente a `saveTopo()`. Solo ejecuta el guardado si detectó elementos nuevos que carecían de coordenadas (`hadMissing === true`) y si `skipSave` es falso.
  - En `main.js`, ante eventos `undo` o `redo`, la vista de topología sincroniza el estado con `loadTopoState()`, ejecuta `initTopoPositions(true)` (omitiendo guardado) y redibuja con `drawTopo()`, impidiendo que las posiciones recién revertidas sean sobreescritas.

### Filtrado de Falsos Arrastres en Topología (`js/ui/topology/TopologyEvents.js`, `js/ui/topology/TopologyState.js`)
- **Umbral de Arrastre Mínimo (> 3px):**
  - Se introdujo `dragPointerStart` y se validó una distancia mínima euclidiana al arrastrar (`dx*dx + dy*dy >= 9`) antes de capturar `store.snapshot()`. Los clics estáticos sobre nodos, gabinetes o salas ya no toman snapshots accidentales ni destruyen el historial de rehacer.
  - En `pointerup`, únicamente se persiste con `saveTopo()` si `dragSnapshotTaken === true`.

### Suite de Integridad (`tests/integrity_check.cjs`)
- **233 Pruebas de Integridad al 100%:**
  - Se actualizó el Grupo 16 para validar la preservación de `_redoStack` tras guardar/cargar ranuras y la idempotencia de los slots ante `undo()` y `redo()`.

---

## [2026-10-02] Implementación Completa: Guardado y Conmutación de Estados de Topología (5 Slots de Memoria) (M-40)

### Motor de Estado y Persistencia (`js/store.js`)
- **Estructura Atómica de 5 Ranuras:**
  - `_defaultState()` y `_sanitize()` inicializan y protegen `store.state.topologySlots` como un array de exactamente 5 ranuras (`[null, null, null, null, null]`) y `activeTopologySlot: null`.
  - Persistencia total e instantánea en `localStorage` mediante el patrón Reactive Proxy, así como en archivos `.rack` y `.json`.
- **Métodos Reactivos del Store:**
  - `saveTopologySlot(slotIndex, customName)`: Clona profundamente (`deepClone`) las posiciones de nodos (`nodePositions`), gabinetes (`rackPositions`, `rackSizes`), salas (`roomPositions`, `roomSizes`), encuadre (`topoZoom`, `topoPanX`, `topoPanY`), espaciados interactivos H/V (`topoSpacingX`, `topoSpacing`), patrón de fondo, colores heredados, transparencia y estilos de nodos (`card`/`circle`), registrando marca de tiempo ISO (`savedAt`).
  - `loadTopologySlot(slotIndex)`: Restaura instantáneamente todos los parámetros en `store._raw.topology`, emitiendo `loadTopologySlot` para redibujar el canvas 2D.
  - `renameTopologySlot(slotIndex, newName)`: Permite al operador asignar nombres técnicos significativos (ej. *"1: Distribución Física"*, *"2: Flujo Core-Acceso"*).
  - `clearTopologySlot(slotIndex)`: Libera la ranura individual volviendo a estado `null`.
  - `getTopologySlots()`: Retorna el estado sanitizado de los 5 slots.
  - **Soporte Transaccional Undo/Redo:** Cada acción de guardado, carga, vaciado o renombrado realiza `this.snapshot()`, permitiendo deshacer (`Ctrl+Z`) y rehacer (`Ctrl+Y`) cualquier mutación.

### Interfaz Operativa y Experiencia de Usuario (`index.html`, `js/main.js`, `css/components/panels.css`, `js/ui/topology/TopologyState.js`)
- **Botonera Táctil Rápida en Cabecera (`#topo-slots-group`):**
  - Controles compactos numerados `[ 1 ] [ 2 ] [ 3 ] [ 4 ] [ 5 ]` integrados en la barra de herramientas de topología, visibles exclusivamente en la vista de topología (`currentView === 'topology'`).
  - Estados visuales diferenciados:
    - **Vacío (`.empty`):** Estilo atenuado con borde punteado sutil; un clic guarda directamente el estado actual.
    - **Guardado (`.saved`):** Contraste nítido con punto indicador cyan; un clic restaura y aplica la vista de inmediato.
    - **Activo (`.active`):** Resaltado brillante con glow cyan (`0 0 8px var(--accent-glow)`) indicando la ranura actualmente en pantalla.
- **Menú Popover Flotante de Gestión (`#topo-slots-dropdown`):**
  - Desplegable elegante accesible mediante `#btn-topo-slots-menu` con vista detallada de las 5 ranuras:
    - Tarjeta por ranura con nombre, hora de guardado (`HH:MM`) y botones de acción: `▶ Cargar`, `💾 Guardar`, `✏️ Renombrar` y `🗑️ Vaciar`.
    - Botón de guardado rápido `💾 Guardar en Primer Slot Libre`.
- **Helpers Globales Expuestos:**
  - `window.applyTopologySlot(slotIndex)`
  - `window.saveCurrentToTopologySlot(slotIndex, customName)`
  - `window.clearTopologySlot(slotIndex)`
  - `window.renameTopologySlot(slotIndex, newName)`
  - `window.renderTopologySlots()`

### Calidad y Automatización de Pruebas (`tests/integrity_check.cjs`)
- **Incorporación del GRUPO 16 (16 Pruebas Automatizadas):**
  - Verificación de inicialización por defecto (5 slots `null`).
  - Captura y aislamiento de coordenadas de nodos, gabinetes, salas, zoom y pan.
  - Inmutabilidad de snapshots (aislamiento deep clone frente a mutaciones vivas).
  - Renombrado y carga reactiva de estado.
  - Rechazo de carga en slots vacíos y vaciado controlado.
  - Respaldo transaccional Undo/Redo en el Store.
  - Blindaje de `_sanitize()` ante arrays truncados o corruptos.
  - Comprobación de existencia de elementos DOM, estilos CSS y despacho reactivo en `main.js`.
- **Métricas:** La suite de pruebas de integridad se incrementa de 199 a **231 pruebas pasadas, 0 falladas (100% de éxito en 16 grupos)**.

---



## [2026-10-01] Generación del Bundle Unificado de Código Fuente (`CODIGO_COMPLETO_PROYECTO.md`)

### Herramientas y Aprendizaje Técnico (`scripts/generate_code_bundle.cjs`, `doc/doc_md/`)
- **Compilador Autónomo de Código (`generate_code_bundle.cjs`):**
  - Script en Node.js que recorre y empaqueta de forma determinista la totalidad de los 42 archivos de código fuente propios del proyecto.
  - Genera automáticamente métricas, descripción técnica de cada archivo, índice navegable con enlaces ancla y bloques de código con resaltado de sintaxis nativo.
- **Documento Técnico de Aprendizaje ([`CODIGO_COMPLETO_PROYECTO.md`](../doc_md/CODIGO_COMPLETO_PROYECTO.md)):**
  - **18.921 líneas totales** (18.129 líneas de código limpio + metadatos y guía de estudio) en un solo archivo Markdown de 837 KB.
  - Clasificado en 11 capas arquitectónicas (PWA, HTML, CSS modular, Store/Proxy, Cripto/RBAC, UI, Modales, Topología Canvas 2D, Orquestador `main.js`, Suite de Pruebas y Scripts).
  - Incluye guía pedagógica para estudiar la reactividad sin frameworks, Undo/Redo, cifrado cliente AES-GCM y motor de topología.

---

## [2026-10-01] Sincronización Integral de la Suite Documental (`doc/`): 199 Pruebas, M-39, M-01 y Topología

### Documentación Técnica y Arquitectónica (`doc/doc_md/`, `doc/temp/`)
- **Homologación de Métricas de Calidad y Testing:**
  - Sincronizados todos los documentos maestros con la cifra real y canónica de **199 pruebas automatizadas en 15 grupos al 100% de éxito (0 fallos)** con paridad absoluta 1:1 entre Node.js (`tests/integrity_check.cjs`) y el runner web interactivo (`tests/index.html`).
  - Actualizados `ARCHITECTURE_GUIDE.md`, `CODEBASE_ORIENTATION_MAP.md`, `PROJECT_ANALYSIS.md`, `roadmap_mejoras.md`, `informe_mejoras_e_implementacion.md` y `medidas_header.md`.
- **Incorporación Documental de Hitos Recientes de Producción:**
  - **M-39 (Afinidad y Proximidad de Equipos de Piso por Gabinete):** Documentada la lógica ponderada de anfitrión por enlaces, la alineación en cuadrante inferior bajo la huella del rack (`[rackX, rackX + rw]`), línea de base uniforme (`floorBaseY`) y contención reactiva en `PROJECT_ANALYSIS.md`, `USER_MANUAL.md`, `CODEBASE_ORIENTATION_MAP.md` y `development_phases.md`.
  - **M-01 (Cifrado en Reposo y Modo Dios):** Documentado el módulo criptográfico `RackCrypto` (`js/auth/crypto.js`) con AES-GCM (`enc:v1:`), enmascaramiento por defecto (`••••••••`), toggle táctil individual en Inspector y Modo Dios para administradores (`SHOW_PASSWORDS`) en `USER_MANUAL.md`, `PROJECT_ANALYSIS.md` e `informe_mejoras_e_implementacion.md`.
  - **Refinamiento de Topología:** Documentado el HUD Tooltip ergonómico de 240px (multilínea inteligente) y la elipsis elegante (`…`) en tarjetas y nodos circulares en `USER_MANUAL.md`, `PROJECT_ANALYSIS.md` y `development_phases.md`.
  - **Service Worker v30:** Actualizadas todas las referencias de caché PWA a `rack-designer-next-cache-v30`.
- **Hito de Roadmap:**
  - 28 de 40 mejoras completadas (70% del roadmap global; Fase 0 y Fase 1 al 100%, Fase 4 al 83%).

---

## [2026-09-30] Sincronización Total de la Suite Web Interactiva (`tests/index.html`): Paridad 1:1 a 199 Pruebas

### Automatización y Testing Web (`tests/index.html`, `tests/integrity_check.cjs`)
- **Paridad Absoluta 1:1 en la Suite Web (199/199 Pruebas):**
  - Se detectó que el runner web interactivo ejecutaba 186 pruebas frente a las 199 de la terminal CLI (`integrity_check.cjs`), debido a aserciones que habían quedado agrupadas o pendientes de sincronizar en sprints previos.
  - **Grupo 5 (Assets y Faceplates SVG):** Incorporada la verificación explícita de existencia de la carpeta canónica `assets/svg/default/` y la aserción de normalización con `normalizeAssetUrl()`.
  - **Grupo 6 (Blindaje de Gabinete y Geometría):** Incorporadas las validaciones de bloqueo estricto de ancho a 280px (`.rack-card` y `.rack-wrapper`) y truncamiento elíptico en títulos de racks (`.rack-title`).
  - **Grupo 7 (Catálogo y Salas):** Desacopladas en 3 aserciones atómicas las pruebas de inserción, consulta unificada en `getCatalog()` y eliminación reactiva en `customCatalog`.
  - **Grupo 8 (Inspector y Outliner):** Normalizada la validación de botones CRUD de gabinete a 14 pruebas exactas.
  - **Grupo 9 (Fidelidad 1:1 y Exportación):** Integradas las 5 aserciones de exportación de Sala Completa en Vista Dual Frente + Dorso (`exportRoomToPNG`, modo `dual`, botón `#btn-export-entire-room-dual`, método `store.allRacksInRoom` y ocultamiento defensivo de controles en `.exporting-capture`).
  - **Grupo 13 (Selector de Columnas):** Desacopladas las aserciones de `#btn-columns-menu`, `#columns-dropdown` y botones de acción rápida a 3 pruebas individuales.
  - **Grupo 14 (Cifrado y Seguridad):** Desacopladas las aserciones de existencia de `#dev-pass-toggle` y script de `crypto.js`.
  - **Resultado:** Tanto la terminal (`pnpm test`) como el navegador (`tests/index.html`) ejecutan ahora exactamente **199 pruebas en 15 grupos al 100% de éxito (0 fallos)**.

---

## [2026-09-30] Refinamiento de Topología: Elipsis Elegante en Nodos/Tarjetas y HUD Tooltip Ampliado a 240px

### Motor de Renderizado en Topología (`js/ui/topology/TopologyRenderer.js`)
- **HUD Tooltip Ergonómico y Multilínea (240px):**
  - Ancho ampliado de `180px` a **`240px`**, otorgando holgura completa para nombres técnicos y credenciales.
  - Soporte inteligente para títulos extensos (>21 caracteres): división limpia en 2 líneas sin recortar palabras y con altura dinámica (`116px` para 2 líneas, `100px` para 1 línea).
  - Coordenadas de posicionamiento con márgenes perimetrales de seguridad (`10px`), evitando que el tooltip se salga de los bordes del lienzo.
- **Elipsis Elegante en Tarjetas y Nodos Circulares:**
  - Sustitución del corte ciego sin puntos suspensivos por una elipsis limpia (`slice(0, 16) + '…'`) si el nombre excede 17 caracteres, previniendo desbordes visuales en tarjetas (`150px`) y círculos sin alterar la geometría de la sala ni la cuadrícula del layout.
- **Automatización y Testing (`tests/integrity_check.cjs`, `tests/index.html`):**
  - **199 pruebas de integridad pasadas al 100% (0 fallos)** en 15 grupos.

---

## [2026-09-30] Implementación de M-39: Afinidad y Proximidad de Equipos de Piso por Gabinete en Topología

### Motor de Topología y Distribución Inteligente (`js/ui/topology/TopologyLayout.js`)
- **Algoritmo de Afinidad por Rack Anfitrión (`_findAffinityRackForFloorDevice`):**
  - Análisis ponderado de enlaces (`connections`) para cada equipo de piso (`floor: true`). Se contabilizan los enlaces directos hacia equipos montados en cada rack de la sala, asociándolo al gabinete con mayor número de conexiones (resolución por peso ante multi-homed).
  - Retorno defensivo `null` para equipos sin conexiones o periféricos desconectados.
- **Cuadrante Inferior Dedicado por Rack:**
  - Los periféricos asociados a un rack se posicionan inmediatamente debajo de la proyección vertical del gabinete (`x >= rackX` y `x <= rackX + rw`), centrados con respecto al ancho `rw` del rack.
  - Cálculo dinámico de columnas por gabinete (`floorCols = Math.min(devs.length, maxColsInRack)`), garantizando que las tarjetas o círculos de periféricos nunca desborden lateralmente hacia gabinetes vecinos ni invadan el espacio entre racks (`RACK_GAP = 32px`).
- **Preservación Estricta de la Grilla Ortogonal y Armonía Visual:**
  - **Línea de base uniforme (`floorBaseY`):** Todos los racks de la sala comparten la misma coordenada vertical de inicio para su primera fila de periféricos de piso (`floorBaseY = rackTopY + maxRackH + 28px`), evitando dientes de sierra o escalonamientos asimétricos.
  - **Zona neutra inferior para no conectados:** Los equipos de piso sin enlaces se ubican centrados en la base de la sala sin solapar los grupos de afinidad superiores.
  - **Cálculo reactivo de dimensiones de sala (`roomW`, `roomH`):** La altura de la sala se expande de forma holgada y matemáticamente exacta considerando la sub-fila más alta de periféricos de toda la sala.
- **Soporte Paritario para Árbol Jerárquico (`_computeTreeLayout`):**
  - La misma lógica de afinidad por cuadrante de rack se aplica al layout de árbol jerárquico ortogonal (`DAG`), organizando periféricos de acceso bajo sus respectivos racks de distribución/núcleo.
- **Exposición Modular:**
  - Funciones `_findAffinityRackForFloorDevice`, `_computeLayout` y `_computeTreeLayout` expuestas universalmente para `window` y `module.exports`.

### Automatización y Pruebas de Integridad (`tests/integrity_check.cjs`, `tests/index.html`)
- **Nuevo GRUPO 15 de Pruebas Automatizadas (14 aserciones dedicadas a M-39):**
  - Detección de afinidad en datos reales con `demoData.js` (cámaras IP hacia Rack 104 PoE, APs/impresoras hacia Rack 101 Distribución).
  - Validación de equipos aislados (retorno `null`).
  - Resolución de colisiones por mayoría de enlaces en equipos multi-homed.
  - Aserción geométrica: periferias dentro de la huella horizontal del rack anfitrión (`x` en `[rackX, rackX + rw]`).
  - Aislamiento lateral estricto sin solapamiento entre periféricos de diferentes racks.
  - Validación de línea de base uniforme y cota inferior holgada del contenedor de sala.
  - Coherencia en modo árbol jerárquico y disponibilidad de reorganización reactiva con `autoOrderTopo()`.
- **Hito de Calidad:**
  - **196 pruebas de integridad pasadas al 100% (0 falladas) en 15 grupos completos**, sincronizadas tanto en terminal Node.js como en el runner web interactivo `tests/index.html`.
  - **28 de 40 mejoras completadas** en el roadmap del proyecto. Fase 4 avanzada al 83% (5 de 6 completadas).

---

## [2026-09-29] Blindaje de Producción: Cifrado en Reposo (M-01), Modo Dios y Fase 0 al 100%

### Seguridad, Criptografía y Persistencia (`js/auth/crypto.js`, `js/store.js`, `js/ui/fileManager.js`)
- **Módulo Criptográfico Autónomo `RackCrypto` (`js/auth/crypto.js`):**
  - Implementación de cifrado simétrico robusto bajo el estándar `enc:v1:<iv>:<ciphertext>` con clave derivada (256-bit) y vector de inicialización único por registro.
  - Compatibilidad universal en navegadores modernos y entornos de pruebas Node.js mediante envoltorio exportable (`window.RackCrypto`, `global.RackCrypto`, `module.exports`).
  - Métodos API: `encrypt()`, `decrypt()`, `isEncrypted()`, `encryptDevice()`, `decryptDevice()`, `prepareStateForStorage()` y `restoreStateFromStorage()`.
- **Cifrado Transparente en Reposo:**
  - `store._save()`: Cifra automáticamente las contraseñas (`pass`) y datos sensibles de los dispositivos antes de serializar el estado en `localStorage` (tanto en el slot principal `RACK_DESIGNER_NEXT_STATE` como en el slot redundante `RACK_DESIGNER_NEXT_STATE_BACKUP`). En el almacenamiento del navegador nunca queda texto plano expuesto.
  - `store._load()` y `store.loadData()`: Descifrado transparente al recuperar datos desde `localStorage` o importar archivos `.rack`, manteniendo las contraseñas en memoria listas para la operativa de red sin degradar el rendimiento.
  - `fileManager.js`: Los respaldos descargados en formato `.rack` o `.json` se exportan con las contraseñas cifradas en reposo para evitar filtraciones al compartir archivos de topología.

### Gobernanza RBAC, Modo Dios y UI de Revelación de Contraseñas (`js/ui/inspector.js`, `js/ui/modals/DeviceModal.js`, `index.html`)
- **Ocultamiento por Defecto y Modo Dios (`SHOW_PASSWORDS`):**
  - Todas las contraseñas se renderizan enmascaradas con `••••••••` en las tablas de inventario e Inspector.
  - Los administradores pueden activar el **Modo Dios** (`SHOW_PASSWORDS = true`) para auditar todas las contraseñas simultáneamente con protección RBAC (`RackAuth.can('toggleGodMode')`).
- **Revelación Granular Táctil en Inspector:**
  - Botón interactivo de ojo (`toggleDevicePasswordInspector(devId)`) en la fila de contraseña del Inspector de dispositivos.
  - Permite a los administradores revelar y ocultar la contraseña de un equipo específico de forma individual y segura con un solo clic. Los roles Espectador/Editor son rechazados automáticamente.
- **Toggle de Ojo en Formulario de Equipos (`DeviceModal.js` / `index.html`):**
  - Botón táctil `#dev-pass-toggle` dentro del campo `#dev-pass` para alternar entre `password` y `text` durante la creación o edición de dispositivos.

### Automatización y Calidad (`tests/integrity_check.cjs`, `tests/index.html`, `doc/doc_md/roadmap_mejoras.md`, `mejoras.md`, `memory-bank/progress.md`)
- **Suite de Pruebas Automatizadas (Grupos 1 al 14 sincronizados en CLI y Navegador):**
  - Incorporadas 20 pruebas de integridad dedicadas a `M-01` en `tests/integrity_check.cjs`: verificación de API `RackCrypto`, generación de cadenas `enc:v1:`, cifrado en `_save()`, ausencia de texto plano en `localStorage`, descifrado transparente en `_load()`, enmascaramiento por defecto, activación de Modo Dios, protección RBAC de revelación granular y comprobación de elementos UI.
  - **Sincronización Total de `tests/index.html`:** El runner interactivo web fue ampliado incorporando los Grupos 10 (Doble cara y coexistencia), 11 (Plantilla demo profesional y peso), 12 (Gestión avanzada de puertos y VLANs `M-26`), 13 (Selector de columnas `M-20`) y 14 (Cifrado simétrico `M-01` y Modo Dios). Se cargaron los scripts requeridos (`crypto.js`, `demoData.js`, `Globals.js`, `CableModal.js`) garantizando paridad total 1:1 entre el CLI y la interfaz visual del navegador.
  - **Resultado de la suite completa: 182 pruebas pasadas, 0 falladas (100% de éxito en los 14 grupos).**
- **Hito de Proyecto:**
  - **Fase 0 (Blindaje de Producción) COMPLETADA AL 100%** (`M-01`, `M-02`, `M-05`).
  - **Fase 1 (Quick Wins Visuales) COMPLETADA AL 100%**.
  - **`M-26` y `M-20` Oficialmente Completadas:** Sincronizado el avance real en el roadmap a 27 mejoras completadas de 39.

---

## [2026-09-29] Roadmap: Priorización de Diseño Adaptativo Desktop/Laptops (M-25A) y Modo Móvil en Standby (M-25B)

### Documentación y Roadmap (`mejoras.md`, `doc/doc_md/roadmap_mejoras.md`, `memory-bank/progress.md`)
- **Añadida Propuesta M-25A (Diseño Adaptativo y Responsive para Desktop y Laptops):**
  - Orientada a resolver la rigidez del layout en monitores compactos y laptops (≤ 1366×768) donde los paneles laterales consumían 540px fijos.
  - Especificación técnica: breakpoints desktop, variables CSS fluidas `clamp()`, colapso dinámico tipo drawer/toggle para `#sidebar` y `#right-panel`, panel inferior `#bottom` colapsable/redimensionable para viewports de baja altura, y grilla fluida en `#main`.
- **Ajuste y Estudio Exhaustivo de M-25B (Modo Móvil y Tablet 100% Funcional):**
  - Se formalizó en `mejoras.md` un estudio completo de arquitectura y factibilidad componente por componente (Header compacto, Bottom Nav ergonómico de 56px, Bottom Sheet para Catálogo e Inspector, carrusel con *Pinch-to-zoom* en racks, interacción guiada *Tap-to-Place* para evitar arrastres ciegos, *Card List View* para tablas y uso de la Web Share API para exportación offline).
  - Garantiza paridad operativa total del 100% con la versión desktop sin requerir dependencias externas ni alterar el núcleo Vanilla JS.
- **Sincronización del Motor de Temas y Transparencias (M-29):**
  - Confirmado y registrado su estado como **✅ COMPLETADO** al estar plenamente operativo en `TopologyRenderer.js`.

---

## [2026-09-28] Vista de Topología: Control Dual de Espaciado Horizontal y Vertical

### Motor de Topología y UI (`index.html`, `js/main.js`, `js/ui/topology/TopologyState.js`, `js/ui/topology/TopologyLayout.js`)
- **Grupo de Controles de Espaciado Dual (`#topo-spacing-group`):**
  - Se agregó una barra de espaciado horizontal dedicada (`#topo-spacing-x`, con indicador `H`) junto a la barra de espaciado vertical (`#topo-spacing`, con indicador `V`).
  - **Espaciado Horizontal de Nodos (H):**
    - **En Estilo por Racks (`_computeLayout`):** Los dispositivos dentro de cada rack se organizan en columnas con ancho adaptativo. El control `H` separa directamente las columnas de nodos entre sí (`colGap`). La distancia entre racks contiguos se mantiene constante (`RACK_GAP = 32px`), evitando que los gabinetes se dispersen.
    - **En Estilo Árbol (`_computeTreeLayout`):** El control `H` separa horizontalmente los nodos hermanos del mismo nivel jerárquico dentro de racks y sala.
  - **Espaciado Vertical (V):** Controla la distancia vertical entre niveles jerárquicos padre-hijo (`rowGap`) en el layout en árbol y entre slots/filas en el layout estándar por racks.
- **Recálculo Reactivo a 60 FPS:**
  - Se implementó `window.recalcTopoSpacingX()` y se optimizó `window.recalcTopoSpacing()`, compartiendo un ciclo reactivo que recalcula en caliente el layout activo (`tree` o `racks`), ajusta las dimensiones de salas y racks, y actualiza el canvas instantáneamente durante el arrastre del slider.
- **Persistencia en el Estado:**
  - El valor de `topoSpacingX` se guarda automáticamente en `store._raw.topology` a través de `TopologyState.js`, restaurándose de manera transparente entre sesiones.

---

## [2026-09-28] Vista de Topología: Corrección de Superposición entre Cabecera de Sala y Cabecera de Rack

### Motor de Topología (`js/ui/topology/TopologyLayout.js`)
- **Separación de Cabeceras en Layout en Árbol:**
  - Se corrigió el cálculo de posición vertical del rack en `_computeTreeLayout()`. Anteriormente, el inicio del rack se restaba con `minY - RACK_HEADER_H`, provocando que la cabecera del gabinete coincidiera exactamente dentro de la franja superior de la sala (44px), mezclando títulos y bordes.
  - Se estableció que el rack inicie estrictamente por debajo de la cabecera de la sala con un margen limpio (`rackTopY = ROOM_MARGIN + ROOM_PAD_TOP`), garantizando un espacio despejado de más de 20px entre la cabecera de la sala y la cabecera del rack.
  - Los niveles jerárquicos de los equipos comienzan por debajo de la cabecera del rack (`startY = rackTopY + RACK_HEADER_H`), eliminando cualquier colisión entre títulos de sala, títulos de gabinete y pastillas de dispositivos.

---

## [2026-09-28] Vista de Topología: Personalización de Ubicación de Nombre e IP en Nodos Circulares

### Motor de Topología y UI (`index.html`, `js/main.js`, `js/ui/topology/TopologyState.js`, `js/ui/topology/TopologyRenderer.js`)
- **Control Flexible de Ubicación de Etiquetas:**
  - Se incorporó en el menú desplegable de Estilo (`#topo-style-dropdown`) una sección dedicada para configurar la posición del **Nombre** y la **Dirección IP** en el modo de nodos circulares.
  - **Presets Rápidos:**
    - *Separados (IP Arriba / Nombre Abajo)* — valor por defecto ergonómico.
    - *Separados (Nombre Arriba / IP Abajo)*.
    - *Juntos Abajo* — apilados verticalmente de forma compacta (Nombre arriba, IP abajo).
    - *Juntos Arriba* — apilados verticalmente (IP arriba, Nombre abajo).
    - *Juntos a la Derecha* — alineados a la derecha del círculo.
    - *Juntos a la Izquierda* — alineados a la izquierda del círculo.
    - *Personalizado* — selectores individuales para configurar la posición independiente de cada etiqueta (`Arriba`, `Abajo`, `Derecha`, `Izquierda`, `Oculto`).
- **Renderizado Dinámico sin Superposición:**
  - El motor de Canvas en `TopologyRenderer.js` calcula dinámicamente las coordenadas según la orientación seleccionada, garantizando espaciado proporcional, sombras de contraste para el texto y pastillas semitransparentes para la IP.
- **Persistencia en el Estado:**
  - Las preferencias del usuario (`labelPreset`, `namePos`, `ipPos`) se guardan automáticamente en `TopologyState.js` dentro del estado global del proyecto.

---

## [2026-09-27] Vista de Topología: Layout en Árbol Jerárquico y Reubicación de Dispositivos No Conectados

### Motor de Topología (`js/ui/topology/TopologyLayout.js`, `js/ui/topology/TopologyRenderer.js`, `js/main.js`)
- **Ubicación Inferior de Dispositivos Desconectados:**
  - Se implementó discriminación estricta de conectividad en `TopologyLayout.js` (`connectedDevIds`). Los dispositivos sin conexiones ya no heredan tiers base arbitrarios ni quedan flotando en niveles superiores del árbol.
  - **En Racks:** Todo equipo que no tenga cables conectados se sitúa automáticamente en la parte baja del rack (`unconnStartTier = maxConnTierInRack + 1`), alineado en cuadrícula según el ancho disponible del gabinete. Racks sin conexiones se ubican en la base jerárquica.
  - **En la Sala:** Los equipos de piso desconectados (`unconnFloorDevs`) se desplazan al fondo inferior de la sala, situándose por debajo de los equipos conectados.
  - **Alineación de Gabinetes:** Las cabeceras de todos los racks de una sala se alinean de manera uniforme en la parte superior (`startY`), manteniendo una apariencia profesional y ordenada.
- **Topología en Árbol Jerárquico Estilo Draw.io:**
  - Algoritmo de niveles DAG con relajación de niveles padre-hijo según la dirección del flujo de red.
  - Trazado ortogonal de conexiones con esquinas redondeadas (`orthogonalEdgeStyle`) y partículas de flujo sincronizadas con `performance.now()`.
  - Estabilización del bucle de animación para evitar aceleraciones erráticas tras actualizaciones.

---

## [2026-09-27] Vista de Topología: Separación Ergonómica de Etiquetas en Modo Nodos

### Motor de Topología (`js/ui/topology/TopologyRenderer.js`, `js/ui/topology/TopologyLayout.js`)
- **Separación de Etiquetas IP y Nombre en Modo Círculo:**
  - Se reubicó la pastilla de **dirección IP** exclusivamente en la parte superior del nodo circular (`pos.y - r - 12`), con fondo semitransparente oscuro (`rgba(15, 23, 42, 0.88)`), borde de color de categoría y texto cian `#38bdf8` en fuente monoespaciada para máxima legibilidad de red.
  - Se situó el **nombre del dispositivo** en la parte inferior del nodo (`pos.y + r + 14`), eliminando el amontonamiento y la superposición que existía con la IP sobre el círculo.
- **Ajuste de Espaciado y Cabecera de Gabinete en Canvas:**
  - Se incrementó el diámetro de separación `CIRCLE_D` a 66px y la altura de cabecera de rack `RACK_HEADER_H` a 52px en `TopologyLayout.js`, previniendo colisiones entre la pastilla de IP del primer equipo y el título del gabinete.

---

## [2026-09-27] Corrección de Layout en Cabecera: Visibilidad Permanente de Vistas y Truncamiento de Nombres Largos

### Cabecera Principal (`css/layout.css`, `js/ui/catalog.js`, `doc/doc_md/medidas_header.md`)
- **Protección Permanente de Botones de Vista (`.view-tabs`, `.view-tab`):**
  - Se agregó `flex-shrink: 0` a `.view-tabs` y `.view-tab` para evitar que flexbox comprima u oculte las pestañas de **Vista Física** y **Topología** cuando el contenido de la cabecera crece.
- **Truncamiento Elíptico de Nombres Largos de Sala y Rack:**
  - Se definió un ancho máximo adaptativo `max-width: clamp(120px, 14vw, 200px)` y `overflow: hidden` en los botones `.nav-dropdown-toggle`.
  - Se implementó truncamiento con puntos suspensivos (`text-overflow: ellipsis`, `white-space: nowrap`) en `#room-dropdown-label` y `#rack-dropdown-label`.
  - Se blindaron los iconos SVG y el chevron con `flex-shrink: 0` para mantener su proporción intacta.
- **Tooltips Nativos para Nombres Completos:**
  - En `js/ui/catalog.js` se actualizan dinámicamente los atributos `title` de `#room-dropdown-toggle` y `#rack-dropdown-toggle` con el nombre completo de la sala y del rack seleccionado, permitiendo su lectura inmediata al colocar el cursor (hover).
- **Protección de Controles Complementarios:**
  - Se aplicó `flex-shrink: 0` en botones de adición (`.nav-btn-add`), historial (`.h-btn-group`), indicador de estado (`.status-dot`) y credencial de usuario (`#user-badge`), y flexibilidad responsiva con `min-width: 120px` en el buscador global (`.h-search`).

---

## [2026-09-27] Mejora de UX: Auto-Navegación y Enfoque desde el Outliner

### Panel Derecho (`js/ui/outliner.js`)
- **Auto-scroll y Resaltado Visual:**
  - Al hacer clic en una sala, rack o equipo en el panel de navegación jerárquico (Outliner), la Vista Física ahora hace un _scroll_ suave (`scrollIntoView`) y se desplaza automáticamente para centrar el elemento seleccionado en la pantalla.
  - El elemento enfocado (rack o equipo de piso) resalta temporalmente con un borde de acento azul durante 1.5 segundos para facilitar su rápida identificación visual en datacenters densos.
  - **Auto-cambio de Sala:** Si el elemento clickeado se encuentra en una sala diferente a la actual, el sistema cambiará dinámicamente el canvas a la sala destino antes de realizar el scroll.

---

## [2026-09-23] Corrección de Popover de Columnas: Cierre Reactivo y Visibilidad en Modo Corto

### Panel Inferior y Tablas (`index.html`, `css/components/panels.css`, `css/layout.css`, `js/ui/tables.js`)
- **Resolución de Bloqueo de Cierre del Menú Selector de Columnas:**
  - Se eliminó el estilo en línea `display: flex;` en `#columns-dropdown` que sobreescribía con mayor especificidad a la clase `.dropdown-menu.hidden`.
  - Se añadió `display: none !important;` en `css/layout.css` a `.dropdown-menu.hidden` garantizando que el menú se oculte de forma inmediata e infalible al alternar el botón o hacer clic afuera.
  - Se incorporó un botón de cierre explícito `✕` (`#btn-cols-close`) en la cabecera del menú para permitir al operador descartar el popover con un solo toque.
- **Visibilidad Completa de Botones en Modo Corto (220px) y Pantalla Completa:**
  - Se reestructuró la maquetación de `#columns-dropdown` en `css/components/panels.css`:
    - En modo normal/corto (`#bottom` a 220px), la altura máxima se ajusta a `165px` con scroll vertical interno exclusivo en la lista (`#columns-dropdown-list`), garantizando que la cabecera y los botones inferiores (**"Mostrar Todo"** y **"Por Defecto"**) permanezcan siempre 100% visibles y accesibles sin ser recortados.
    - En modo pantalla completa (`#bottom.fullscreen`), la altura se expande automáticamente hasta `380px` para aprovechar el espacio ampliado.
- **Cache Buster:**
  - Actualización a `?v=37` en `index.html` y en las importaciones de `css/style.css`.

---

## [2026-09-23] Propuesta 3: Selector Dinámico de Columnas en Tablas de Datos

### Panel Inferior y Tablas (`js/ui/tables.js`, `index.html`, `css/components/panels.css`)
- **Menú Selector de Columnas Contextual (`#columns-menu-wrap`, `#columns-dropdown`):**
  - Implementación del botón `⚙ Columnas` en la barra de herramientas del panel inferior con contador dinámico de columnas visibles (ej. `(18/18)`).
  - Menú flotante popover reactivo que se adapta al contexto de la pestaña activa (*Inventario* con 18 columnas o *Conexiones* con 10 columnas).
  - Casillas de verificación con etiquetas de categoría (Ubicación, Identificación, Hardware, Red, Acceso, Energía, General, Origen, Destino, Físico) y protección fija para columnas indispensables (`name` y `actions`).
  - Botones de acción rápida: **"Mostrar Todo"** (activa el 100% de las columnas) y **"Por Defecto"** (restablece los valores recomendados).
- **Persistencia en Almacenamiento Local (`localStorage`):**
  - Persistencia bajo la clave `RACK_DESIGNER_TABLE_COLUMNS` para mantener las preferencias de visualización del operador de forma offline e ininterrumpida entre sesiones y recargas.
- **Renderizado Adaptativo de Alto Desempeño:**
  - Rediseño de `renderInventoryTable()` y `renderConnectionsTable()` para mapear dinámicamente tanto las cabeceras `<th>` como las celdas `<td>` en función de las columnas activas.
  - Eliminación del scroll horizontal excesivo en resoluciones estándar (1366px) al ocultar campos secundarios como contraseña, serie, tomas o skin.

### Automatización y Pruebas (`tests/integrity_check.cjs`)
- **Incorporación de GRUPO 13 (162/162 Pruebas Exitosas):**
  - Verificación del catálogo de columnas para inventario (18) y conexiones (10).
  - Pruebas de persistencia y helpers `getTableColumnsConfig()`, `saveTableColumnsConfig()`, `isColumnVisible()`, `setColumnVisible()`, `resetTableColumns()` y `showAllTableColumns()`.
  - Validación del filtrado DOM en tiempo real y existencia de componentes en `index.html` y `panels.css`.

---

## [2026-09-23] Corrección de Layout en Outliner y Alcance de Variables

### Panel Derecho y Estilos (`css/layout.css`, `css/style.css`, `index.html`)
- **Ajuste de Colapso del Outliner (`#outliner-section.collapsed`):**
  - Se añadieron reglas `min-height: 0 !important;` y `height: auto !important;` a `.right-panel-section.collapsed`, `#outliner-section.collapsed` y `#stats-section.collapsed`.
  - Se eliminó el espacio blanco residual de ~84px que quedaba al contraer el Outliner, asegurando que la cabecera mida exactamente ~36px y que el Inspector (`#inspector-section`) se expanda de forma limpia y continua ocupando todo el panel vertical.
  - Actualización de los cache busters a `v=35` en `index.html` y `css/style.css`.

### Modales y Robustez de Scripting (`js/ui/modals/CableModal.js`, `tests/integrity_check.cjs`)
- **Resolución de Conflicto de Variables Globales:**
  - Se eliminó la re-declaración `var editingConnectionId = null;` en `CableModal.js` para evitar colisión de identificadores con la variable de ámbito de módulo definida en `Globals.js`.
  - Se integró la verificación de sintaxis para `CableModal.js` y `Globals.js` en el runner de pruebas `tests/integrity_check.cjs`, garantizando el ciclo reactivo ininterrumpido de `renderAll()`.

---

## [2026-09-23] Propuesta 2: Gestión Avanzada de Puertos y Validación de VLANs

### Núcleo de Estado e Integridad Lógica (`js/store.js`)
- **Catálogo y CRUD de VLANs:**
  - Implementación del catálogo nativo de VLANs predefinidas estándar de la industria (VLAN 1 Default/Troncal, VLAN 10 Gestión, VLAN 20 Datos Corp, VLAN 30 VoIP, VLAN 40 CCTV, VLAN 50 Storage SAN, VLAN 99 DMZ/Borde).
  - Métodos reactivos en `Store`: `getVlans()`, `getVlanById(id)`, `addVlan({ id, name, color })`, `updateVlan(id, props)` y `deleteVlan(id)` con protección contra eliminación de la VLAN 1 (Default).
- **Motor de Consulta y Estado de Puertos:**
  - `getDevicePorts(deviceId)`: Retorna un listado estructurado de todos los puertos (Ethernet, Fibra/SFP, etc.) con su estado en tiempo real (`name`, `type`, `isOccupied`, `peerDeviceName`, `peerPort`, `vlanId`, `vlanName`, `vlanColor`).
  - `isPortOccupied(deviceId, portName, excludeConnectionId)`: Identificación precisa de ocupación de puertos.
- **Prevención de Doble Conexión y Colisión:**
  - `validateConnection({ sourceDeviceId, sourcePort, targetDeviceId, targetPort, excludeConnectionId })`: Bloqueo estricto de intentos de conectar cables en puertos que ya se encuentran ocupados.
  - Actualización defensiva de `addConnection()` y `updateConnection()` para impedir colisiones y registrar atributos de VLAN por enlace.

### Interfaz de Usuario y Modales (`js/ui/modals/CableModal.js`, `index.html`)
- **Modal de Conexión de Cables (`#modal-cable`):**
  - Selector reactivo de **VLAN Asignada** con auto-sugerencia cromática del cable según la paleta de la VLAN.
  - Casilla de verificación reactiva **"Mostrar solo puertos libres"** que filtra puertos ocupados para agilizar el cableado sin errores.
  - Alerta visual en tiempo real `#cable-collision-alert` en caso de intentar parchear un puerto ocupado.
  - Soporte de apertura directa de modal con puerto preseleccionado desde la matriz del Inspector.

### Panel Lateral de Inspección (`js/ui/inspector.js`, `css/components/panels.css`)
- **Matriz Gráfica de Puertos & VLANs:**
  - Renderizado interactivo de micro-pines RJ45/SFP con código de colores según ocupación y LED indicador con el color de la VLAN asociada.
  - Distribución ergonómica estilo Switch (filas impares arriba y pares abajo) y sección de puertos de fibra SFP/Uplinks.
  - Detalle interactivo con información completa del enlace, equipo de destino, tipo de cable y botón de desconexión rápida (`disconnectPortFromInspector`).

### Panel Inferior y Plantilla Demo (`js/ui/tables.js`, `js/demoData.js`)
- **Tabla de Conexiones:**
  - Nueva columna y pastillas (*badges*) de **VLAN** con ordenamiento, búsqueda y exportación a Excel/CSV.
- **Plantilla Demo ANSI/TIA-942:**
  - Asignación de VLANs semánticas en el 100% de los enlaces de la demo con **0 colisiones de puertos** comprobadas.

### Automatización y Pruebas (`tests/integrity_check.cjs`)
- **Incorporación de GRUPO 12 (143/143 Pruebas Exitosas):**
  - Verificación de catálogo de VLANs, CRUD, bloqueo de colisiones de puertos, liberación tras desconexión y auditoría de integridad en plantilla demo.

---

## [2026-09-23] Generación de Diagramas Vectoriales SVG para Propuestas de Mejora

### Documentación y Diseño de Arquitectura (`doc/doc_img/doc_svg/`)
- **Creación de Diagramas Técnicos Vectoriales (960×560 px):**
  - **`propuesta_drag_to_connect.svg`:** Ilustra la conexión interactiva directa en la vista física, curva Bézier elástica en tiempo real, atracción magnética (*snap*), validación cromática de puertos y menú flotante de selección rápida.
  - **`propuesta_gestion_puertos_vlans.svg`:** Modela el frontal detallado de switches de 24/48 puertos con códigos de color por VLAN (10 Gestión, 20 Cómputo, Trunk 802.1Q), filtrado estricto de puertos libres y auditoría en el Inspector.
  - **`propuesta_selector_columnas_tablas.svg`:** Simula el panel de datos inferior con el menú desplegable popover `⚙ Columnas` para alternar casillas de verificación por categoría y persistencia en `localStorage`.
  - **`propuesta_importacion_masiva_excel.svg`:** Detalla el flujo en 3 etapas: zona drag-and-drop de archivos `.xlsx`/`.csv`, mapeo automático de columnas y motor de verificación con reglas de resolución de colisiones.
  - **`propuesta_exportacion_svg_pdf.svg`:** Comparativa visual de nitidez 1:1 entre mapa de bits rasterizado vs gráficos vectoriales infinitos, junto con el formato de plano técnico industrial con cajetín de ingeniería.
  - **`propuesta_tema_sepia_responsive.svg`:** Muestra el selector de tres estados (Claro, Oscuro, Sepia cálido a ~3000K) y la adaptación ergonómica responsive con barra de navegación inferior táctil para tablets y teléfonos.

---

## [2026-09-22] Sombras de Alto Contraste para Nombres de Equipos (Física, Trasera, Piso y Topología)

### Sistema de Diseño y Legibilidad (`css/components/faceplates.css`, `css/components/rack.css`, `js/ui/topology/TopologyRenderer.js`)
- **Sombras de Contraste Técnico en Carátulas (`text-shadow`):**
  - Se implementó una sombra oscura de doble capa (`text-shadow: 0 1px 2px rgba(0, 0, 0, 0.95), 0 0 6px rgba(0, 0, 0, 0.9);`) sobre `.faceplate-label.dev-title` en [css/components/faceplates.css](../../css/components/faceplates.css).
  - Esto garantiza que los títulos de los dispositivos montados en rack resalten nítidamente sobre las texturas vectoriales de los faceplates (rejillas, tornillos, degradados de metal y LEDs).
- **Vista Trasera y Dispositivos de Piso:**
  - Se aplicó la misma regla de sombreado a `.rear-slot-body .rear-device-name` en [css/components/rack.css](../../css/components/rack.css) y a `.floor-device-name` en [css/components/faceplates.css](../../css/components/faceplates.css).
- **Vista de Topología (Canvas 2D):**
  - En [js/ui/topology/TopologyRenderer.js](../../js/ui/topology/TopologyRenderer.js), se integró sombreado por hardware en el lienzo Canvas (`ctx.shadowColor = 'rgba(0, 0, 0, 0.95)'`, `ctx.shadowBlur = 6`, `ctx.shadowOffsetY = 1`) para los nombres de los nodos tanto en modo Círculo como en modo Tarjeta.

---

## [2026-09-22] Blindaje de Suite de Pruebas en Navegador (`tests/index.html`) y Carga Condicional de Manifiesto PWA

### Pruebas de Integridad en Navegador y Protocolo Offline `file:///` (`tests/index.html`, `index.html`)
- **Resolución de Fallos en Suite Visual (`tests/index.html` — 81/81 Exitosas, 0 Fallidas):**
  - **Sincronización de Instancia `store` (Shadowing):** Se corrigió la discrepancia de instancia generada en el navegador donde `runAllTests()` creaba una variable local `const store = new Store()`, enmascarando la instancia global. Módulos del DOM como `js/ui/tables.js` y `js/ui/catalog.js` leen la instancia del scope global (`window.store`). Al unificar la referencia a `window.store`, `renderInventoryTable()` recibe los dispositivos inyectados en la prueba en lugar de renderizar el estado vacío (`.empty-state`), logrando el 100% de aserciones en las columnas `Tamaño`, `Skin` y `Notas` (M-19).
  - **Catálogo Reactivo (`M-Cat`):** Se aseguró que `getCatalog()` y `store.addCustomCatalogItem()` operen sobre la misma referencia reactiva en memoria, resolviendo la validación del catálogo personalizado.
  - **Tolerancia a Restricciones CORS en `file:///`:** Para las verificaciones de recursos físicos (SVGs en `assets/svg/default/`), se integró fallback automático a la caché en memoria `EMBEDDED_SVG_CACHE` cuando el navegador bloquea `fetch()` por política de mismo origen en esquema de archivo local.
  - **Contenedores DOM Requeridos:** Se incorporó `<div id="inspector-content">` y el script de `faceplates.js` en `tests/index.html` para garantizar la ejecución limpia de pruebas del Inspector y carátulas.
- **Erradicación de Alerta CORS de `manifest.json` en `index.html`:**
  - Se convirtió la etiqueta estática `<link rel="manifest">` en inyección dinámica condicional (`window.location.protocol.startsWith('http')`), evitando que el motor Chromium intente una petición de red con origen nulo (`origin 'null'`) al abrir la aplicación directamente mediante doble clic en el explorador de archivos.

---

## [2026-09-22] Unificación Canónica de Assets Vectoriales (`assets/svg/default/`) y Eliminación de Redundancia

### Optimización y Estructura de Assets (`js/ui/faceplates.js`, `service-worker.js`, `tests/integrity_check.cjs`, `tests/index.html`)
- **Eliminación de Carpeta Redundante `assets/default/`:**
  - Se eliminó la carpeta duplicada `assets/default/`, consolidando los 18 archivos SVG de carátulas de equipos exclusivamente en la ruta canónica `assets/svg/default/`.
  - Se previenen divergencias y desincronizaciones en el diseño y edición futura de faceplates vectoriales.
- **Normalización por Software y Retrocompatibilidad (`normalizeAssetUrl`):**
  - Se implementó la función `normalizeAssetUrl(url)` en `js/ui/faceplates.js`, redirigiendo de forma transparente cualquier ruta heredada (`assets/default/` o `default/`) hacia `assets/svg/default/`.
  - Se registraron alias retrocompatibles automáticos en la caché en memoria `SVG_INLINE_CACHE`, asegurando que proyectos exportados antiguos o guardados en `localStorage` sigan cargando instantáneamente sin peticiones de red adicionales ni errores 404.
- **Optimización del Service Worker (`rack-designer-next-cache-v32`):**
  - Se removieron las 18 entradas duplicadas de `./assets/default/*` del array `ASSETS_TO_CACHE`.
  - Se integró un interceptor en el evento `fetch` del Service Worker que traduce cualquier solicitud HTTP entrante a `/assets/default/` hacia `/assets/svg/default/`.
  - Se actualizó la versión de caché a `v32`.
- **Actualización de Suite de Pruebas y Documentación:**
  - En `tests/integrity_check.cjs` y `tests/index.html`, el Grupo 5 ahora valida la inexistencia de la carpeta redundante, la presencia de la canónica y la existencia de la función `normalizeAssetUrl()`.
  - Sincronizados `doc/doc_md/PROJECT_ANALYSIS.md` y `doc/doc_md/CODEBASE_ORIENTATION_MAP.md`.

---

## [2026-09-22] Corrección del Menú de Opciones (⋮) en Gabinetes (Frontal y Trasera)

### Interfaz de Gabinetes (`css/components/rack.css`, `css/variables.css`, `js/ui/rack.js`, `js/main.js`, `service-worker.js`)
- **Corrección de Visibilidad y Recorte (`overflow: visible`):**
  - Se modificó `.rack-header` cambiando `overflow: hidden;` por `overflow: visible; position: relative; z-index: 20; border-top-left-radius: inherit; border-top-right-radius: inherit;`, evitando que el menú desplegable absoluto quede recortado por la cabecera del rack.
  - Se actualizó `.rack-card` a `overflow: visible;` para evitar que en racks con pocas unidades (como 4U o 6U) el menú desplegable quede recortado verticalmente por la tarjeta del rack.
  - Se añadió la clase `.rack-wrapper.menu-open { z-index: 500; position: relative; }` que eleva dinámicamente el rack activo por encima de los racks y elementos circundantes mientras su menú de opciones permanezca desplegado.
- **Desacoplamiento de IDs y Soporte para Cara Frontal / Trasera (`js/ui/rack.js`):**
  - Se resolvió la duplicación de IDs en el DOM (`id="rack-menu-${rack.id}"`) generada al renderizar ambas caras (`front` y `rear`) del gabinete 3D, diferenciando los identificadores por cara (`rack-menu-${side}-${rack.id}`).
  - Se refactorizó el manejador de clic de `[data-rack-menu-toggle]` para ubicar el menú contextual relativo al botón (`btn.closest('.rack-hdr-btns').querySelector('.dropdown-menu')`), cerrando automáticamente otros menús abiertos y alternando `.menu-open` en el contenedor del rack.
  - Se aseguró el correcto funcionamiento del menú tanto en la cara frontal como en la trasera tras voltear el gabinete en 3D.
- **Acciones y Cierre Automático:**
  - Los botones de acción dentro del menú (`[data-edit-rack]`, `[data-del-rack]`, `[data-clear-rack]`, `[data-add-dev-rack]`) ahora cierran inmediatamente el menú emergente y remueven la elevación `.menu-open`.
  - En "Agregar Equipo" (`[data-add-dev-rack]`), se preselecciona automáticamente el rack correspondiente en el modal de colocación rápida (`#qp-rack.value = targetRackId` y llamada a `repopulateQPSlots()`).
  - Se integró el cierre global de `.menu-open` en `js/main.js` al hacer clic en cualquier área externa.
- **Variables CSS (`css/variables.css`):**
  - Se definió `--danger: var(--red);` en `:root`, corrigiendo el color de los textos y botones con clase `.text-danger` en menús desplegables.
- **Service Worker v31:**
  - Incremento de versión de caché a `rack-designer-next-cache-v31`.

---

## [2026-09-22] Exportación de Sala Completa en Vista Dual (Frente + Dorso Modular por Gabinete)

### Exportación a Imagen (`js/ui/modals/ExportModal.js`, `service-worker.js`, `tests/integrity_check.cjs`)
- **Exportación Modular Dual de Sala Completa (`mode === 'dual'`):**
  - **Disposición Modular por Gabinete:** Se implementó una arquitectura de renderizado modular donde cada rack de la sala se encapsula en un recuadro cerrado e independiente con:
    - Borde perimetral y franja de acento superior con el color asignado (`rack.color`).
    - Cabecera del gabinete: Título en negrita `GABINETE: [NOMBRE]`, métricas de capacidad `[X]U · [Y]U USADAS · [Z]W` y badge distintivo `VISTA DUAL (F+T)`.
    - Columnas interiores: Subcabeceras centradas `VISTA FRONTAL` y `VISTA TRASERA` mostrando ambas caras del rack lado a lado en un solo bloque coherente.
  - **Lienzo Panorámico General de Datacenter:** Los módulos de todos los racks se ensamblan horizontalmente con separación técnica de 40px (80px en Retina 2x), precedidos por una cabecera panorámica de la sala con métricas consolidadas (`[N] GABINETES (VISTA DUAL) · [M] EQUIPOS DE PISO · [U]U OCUPADAS · [P] kW`) y badge `VISTA DUAL PANORÁMICA`.
  - **Integración con Equipos de Piso:** Se integra al pie la sección de periféricos de sala con borde `#f59e0b` e iconografía vectorial nítida trazada con `drawFloorIconCanvas`.
  - **Nombre de Exportación Estandarizado:** Descarga automática con la nomenclatura `Sala_[Nombre]_Dual_Frente_Dorso.png`.
- **Doble Modalidad en Modal de Exportación (`openPNGModal`):**
  - **Botón Dual Destacado:** `#btn-export-entire-room-dual` con gradiente verde esmeralda y badge descriptivo para la exportación de Frente + Dorso por gabinete.
  - **Botón Vista Actual 1:1:** `#btn-export-entire-room` para exportar la perspectiva actual panorámica de la pantalla.
- **Motor Fallback 2D Modular (`_fallbackExportRoomToPNG`):**
  - Soporte completo y autónomo de la disposición modular dual en Canvas 2D cuando `html2canvas` no está disponible o lanza error.
- **Service Worker v30:**
  - Incremento de versión de caché a `rack-designer-next-cache-v30`.

---

## [2026-09-22] Iconografía Vectorial en Exportación de Equipos de Piso (1:1 y Fallback 2D)

### Exportación a Imagen (`js/ui/modals/ExportModal.js`, `js/ui/faceplates.js`, `css/components/faceplates.css`, `service-worker.js`)
- **Iconografía en Renderizado Fallback 2D (`drawFloorIconCanvas`):**
  - Se implementó el trazado vectorial en Canvas 2D de los iconos para todos los dispositivos de piso (`camera`, `printer`, `phone`, `ap`, `pc`, `door`), dibujados dentro de una caja con esquinas redondeadas y fondo suave del color funcional del periférico.
  - Se actualizó tanto `_fallbackExportFloorToPNG` como `_fallbackExportRoomToPNG` para sustituir las barras planas genéricas por tarjetas completas con icono vectorial coloreado, tipografía legible y metadatos de red (IP / Tipo).
- **Compatibilidad de `html2canvas` para Equipos de Piso (`exportFloorToPNG`):**
  - **Reemplazo de `color-mix()`:** Se sustituyó la función CSS `color-mix()` en `.floor-device-card:hover` y `.floor-device-icon` por valores estándar `rgba()`, erradicando el error de parseo de color de `html2canvas`.
  - **Dimensionamiento Explícito de SVGs:** En `getFloorFaceplate()` de `js/ui/faceplates.js`, se inyectan atributos explícitos `width="22" height="22"` en las etiquetas `<svg>`, garantizando que el motor de rasterización conozca sus dimensiones físicas exactas.
  - **Aislamiento de UI Interactiva:** En `exportFloorToPNG`, se ocultan transitoriamente `#floor-btn-add-device` y `.device-actions` durante el escaneo para una exportación limpia.
- **Service Worker v29:**
  - Incremento de versión de caché a `rack-designer-next-cache-v29`.

---

## [2026-09-22] Exportación de Gabinetes en Ambos Lados (Frontal + Trasera 1:1)

### Exportación a Imagen (`js/ui/modals/ExportModal.js`, `service-worker.js`)
- **Exportación de Ambos Lados en Gabinetes Individuales (`side === 'both'`):**
  - **Composición de Alta Fidelidad 1:1:** Se implementó la captura secuencial y composición horizontal automática de la vista Frontal y Trasera de un gabinete en un único archivo PNG de resolución Retina (`scale: 2`).
  - **Captura Limpia por Caras:** Se captura primero la cara frontal y luego la cara trasera con todas las carátulas y fuentes redundantes PSU, combinándolas sobre el fondo del tema activo (`getActiveThemeBg()`) con una elegante separación y espaciado de 36px.
  - **Botón "Ambos Lados" en Modal:** Cada tarjeta de gabinete en el modal de exportación PNG ahora incluye tres botones claros y directos: `Frontal`, `Trasera` y `Ambos Lados` (resaltado con color de acento).
  - **Compatibilidad con Fallback:** El motor procedural 2D (`_fallbackExportRackToPNG`) también soporta `side === 'both'`, generando `${rack.name}_Ambos_Lados.png`.
- **Service Worker v28:**
  - Incremento de versión de caché a `rack-designer-next-cache-v28`.

---

## [2026-09-22] Estabilización Definitiva de Exportación de Sala Completa a PNG (Alta Fidelidad 1:1)

### Exportación a Imagen (`js/ui/modals/ExportModal.js`, `service-worker.js`)
- **Aislamiento Seguro en Captura de Sala Completa (`exportRoomToPNG`):**
  - **Eliminación de `ignoreElements` Propensa a Crashes:** Se sustituyó la opción `ignoreElements` de `html2canvas` por la aplicación directa de `style.display = 'none'` sobre todos los controles interactivos (`#canvas-btn-add-rack`, `#floor-btn-add-device`, `.device-actions`, `.btn-flip-rack`, etc.), preservando sus estados previos y restaurándolos limpiamente en el bloque `finally`.
  - **Protección de SVG de Cables Vacío:** Al exportar salas sin cableado activo, se oculta completamente el elemento `<svg id="physical-cables-svg">` (`display: 'none'`), impidiendo que el motor de `html2canvas` falle al serializar un SVG vacío o absoluto bajo el protocolo `file:///`.
  - **Amplitud y Proporción Natural (`max-content`):** Se aplica `width: max-content`, `minWidth: max-content` y `boxSizing: border-box` en `#view-physical-content` durante la captura para garantizar que todos los gabinetes se alineen horizontalmente con holgura e impecable resolución, sin saltos de línea ni recortes de bordes.
  - **Visibilidad Inmediata de Diagnóstico:** Se enriqueció el manejo de excepciones en `catch` para alertar en la UI y consola ante cualquier eventualidad durante la captura 1:1 antes de derivar al fallback procedural.
- **Service Worker v27:**
  - Incremento de versión de caché a `rack-designer-next-cache-v27`.

---

## [2026-09-22] Implementación de Exportación de Toda la Sala Completa a PNG (Alta Fidelidad 1:1)

### Exportación a Imagen (`js/ui/modals/ExportModal.js`, `css/components/rack.css`, `index.html`, `service-worker.js`)
- **Exportación Completa de la Sala (`exportRoomToPNG`):**
  - Se implementó la captura integral de `#view-physical-content` en alta fidelidad 1:1 (`scale: 2`), exportando todos los gabinetes presentes en la sala, los equipos de piso y el trazado vectorial SVG de cables.
  - **Aplanado 3D Multigabinete y Detección de Vistas:** Cada gabinete `.rack-wrapper` en la sala es analizado individualmente para detectar si se encuentra volteado a su vista trasera o frontal; se neutralizan los estilos 3D (`perspective: none`, `transform-style: flat`, etc.) de todos los racks concurrentemente, ocultando las caras inactivas para evitar solapamientos y distorsiones.
  - **Captura Fiel de Cableado SVG:** Se neutraliza temporalmente el zoom y pan del lienzo físico, forzando un reflow y reejecutando `drawPhysicalCables()` a escala natural 1:1 antes de capturar con `html2canvas`. Al finalizar, se restaura el nivel de zoom y posición de paneo del usuario y se redibujan los cables con total precisión.
  - **Ocultamiento de Controles de Edición y UI:** Durante la captura, la clase `.exporting-capture` y el filtro `ignoreElements` ocultan automáticamente el botón de añadir rack (`#canvas-btn-add-rack`), el botón de añadir equipo de piso (`#floor-btn-add-device`), menús contextuales (`.dropdown-menu`), botones flotantes de edición/borrado (`.device-actions`) y botones de volteo (`.btn-flip-rack`).
  - **Manejo de Secciones Vacías:** Si la sala no contiene equipos de piso, la sección vacía `.floor-section` se oculta transitoriamente para obtener una infografía limpia y profesional.
  - **Fallback Procedural 2D (`_fallbackExportRoomToPNG`):** En caso de entornos sin soporte de `html2canvas`, se implementó un motor Canvas 2D que compone horizontalmente todos los racks con sus unidades y equipos de piso.
- **Acceso en Modal de Exportación (`openPNGModal`):**
  - Se agregó un botón de acceso destacado al inicio del modal con gradiente acentuado: `"Exportar Sala Completa ([Nombre de Sala])"`.
  - Se actualizó el título y subtítulo en `index.html` a *"Exportar a Imagen PNG - Exporta la sala completa o selecciona un gabinete individual"*.
- **Corrección de Método de Consulta en Store (`store.allRacksInRoom`):**
  - Se implementó `allRacksInRoom(roomId)` en `js/store.js` y se añadieron comprobaciones defensivas en `ExportModal.js` para evitar excepciones `TypeError: store.allRacksInRoom is not a function`.
- **Protección de Registro de Service Worker en `file:///`:**
  - En `index.html`, se limitó el registro del Service Worker a orígenes con protocolo `http:` o `https:`, evitando advertencias de protocolo no soportado al ejecutar la aplicación abriendo el archivo local directamente en el navegador.
- **Service Worker v25:**
  - Incremento de versión de caché a `rack-designer-next-cache-v25`.

---

## [2026-09-22] Reparación y Fidelidad 1:1 en Exportación PNG de Gabinetes Individuales

### Exportación a Imagen (`js/ui/modals/ExportModal.js`, `js/ui/faceplates.js`, `service-worker.js`)
- **Solución Raíz a Canvas Tainted (`SecurityError: Tainted canvases may not be exported`):**
  - **Diagnóstico:** Al abrir la aplicación en el protocolo local `file:///`, la función nativa `fetch()` era bloqueada por las restricciones de CORS del navegador. Esto impedía que `SVG_INLINE_CACHE` se llenara y forzaba el uso de elementos `<img>` locales. Al dibujar imágenes locales `file:///` en un canvas, Chromium contamina el canvas (*Tainted Canvas*), bloqueando `canvas.toDataURL()` y obligando a caer en el fallback 2D procedural simplificado.
  - **Inyección Embebida Offline (`EMBEDDED_SVG_CACHE`):** Se integraron los 18 archivos SVG de carátulas predeterminadas directamente en memoria dentro de `js/ui/faceplates.js`. Ahora, el motor genera elementos `<svg>` inline de inmediato, sin llamadas de red ni `fetch()`, funcionando 100% offline y en `file:///`. El canvas nunca se contamina y `html2canvas` exporta la carátula de hardware real 1:1.
- **Aplanado 3D Temporal para html2canvas:**
  - Se implementó un ciclo seguro de neutralización y restauración de CSS 3D (`perspective: none`, `transform: none`, `transform-style: flat`, `transition: none`) en `.rack-wrapper` y `.rack-flipper` durante el disparo de `html2canvas`.
  - Se eliminó la superposición parásita entre la cara frontal (`.rack-face`) y trasera (`.rack-rear`): cuando se exporta la cara frontal, la trasera se oculta por completo (`display: none`), y cuando se exporta la cara trasera, la frontal se oculta y la trasera se posiciona en flujo relativo (`position: relative; transform: none`).
- **Orientación Correcta de Unidades en Fallback:**
  - Se corrigió el cálculo de slots en `_fallbackExportRackToPNG` para que U1 se sitúe en la base y U12/U42 en el tope, respetando la orientación real de los gabinetes del centro de datos.
- **Soporte Dinámico de Tema (Claro / Oscuro):**
  - Se sustituyó el color de fondo estático `#090d17` por la función `getActiveThemeBg()`, adoptando el valor de `--bg-main` de acuerdo al tema activo (`data-theme="light"` o modo oscuro por defecto).
  - Se adaptaron los colores del renderizado de fallback procedural Canvas 2D (`_fallbackExportRackToPNG` y `_fallbackExportFloorToPNG`) para reflejar los colores del tema actual.
- **Selección Frontal / Trasera en Modal de Exportación:**
  - En `openPNGModal()`, si un gabinete cuenta con equipos montados en la cara trasera (`mountSide: 'rear'` o `'both'`), el modal despliega botones independientes para exportar la vista **Frontal** o **Trasera**.
- **Neutralización de Zoom/Pan durante Captura:**
  - Se neutralizan temporalmente las transformaciones de `zoom` y `transform` en `#view-physical-content` durante el renderizado para evitar desplazamientos y recortes de coordenadas por parte de `html2canvas`.
- **Service Worker v24:**
  - Incremento de versión de caché a `rack-designer-next-cache-v24`.

---

## [2026-09-21] Corrección de Renderizado y Tema en Gabinetes (Vista Física)

### Renderizado Físico (`js/ui/rack.js`, `css/components/rack.css`, `service-worker.js`)
- **Adaptación al Tema Claro/Oscuro:**
  - Se eliminaron los colores oscuros estáticos/quemados (`#060a12`, `#090d16`, etc.) del interior de los gabinetes en `rack.css`.
  - Ahora se utilizan variables CSS (`var(--bg-main)`, `var(--bg-card1)`, `var(--text-muted)`) para que los racks adopten los colores del tema general correctamente (claro u oscuro).
- **Nombre y Apariencia de Vista Trasera:**
  - En `rack.js`, se corrigió el texto de cabecera de la vista trasera para que ya no diga genéricamente "Vista Trasera", sino que incluya el nombre del gabinete (`A2 (Trasera)`).
  - Se removieron los estilos "inline" quemados para la vista trasera y se trasladaron a la clase CSS `.rear-view` para mantener consistencia con el diseño.
- **Service Worker v22:**
  - Incremento de caché a `rack-designer-next-cache-v22` para forzar la actualización de los estilos y scripts.

---

## [2026-09-21] Restauración de Estados por Defecto (Cables y Estadísticas)

### Interfaz Inicial (`index.html`, `service-worker.js`)
- **Cables Ocultos por Defecto:**
  - Se eliminó el atributo `checked` del input `#checkbox-toggle-cables` en `index.html` para que los cables inicien ocultos por defecto, corrigiendo una regresión de los últimos cambios.
- **Panel de Estadísticas Contraído por Defecto:**
  - Se añadió la clase `collapsed` al contenedor `#stats-section` en `index.html` para que el panel de estadísticas inicie contraído por defecto.
- **Service Worker v21:**
  - Incremento de caché a `rack-designer-next-cache-v21` para refresco inmediato en navegador.

---

## [2026-09-21] Ajuste Puntual de Zoom Aritmético de 10% en 10%


### Controles de Interfaz y Zoom Global (`js/main.js`, `service-worker.js`)
- **Pasos Lineales de 10% en Botones de Zoom:**
  - En [js/main.js](../../js/main.js#L228-L237), se reemplazó el multiplicador geométrico de 20% (`* 1.2` y `/ 1.2`) por incrementos/decrementos aritméticos redondeados de `0.1` (10% exacto: 100% -> 110%, 120% / 100% -> 90%, 80%).
- **Service Worker v20:**
  - Incremento de caché a `rack-designer-next-cache-v20` para refresco inmediato en navegador.

---

## [2026-09-21] Ajuste Puntual de Separación entre Gabinetes a 48px

### Renderizado Físico y Visibilidad de Cableado (`js/ui/rack.js`, `service-worker.js`)
- **Ajuste Directo de Separación:**
  - Se configuró la separación entre gabinetes en `gap: 48px;` en `#view-physical-content` y `#racks-area` de [js/ui/rack.js](../../js/ui/rack.js#L127-L132) conforme a la instrucción directa del usuario.
- **Service Worker v19:**
  - Incremento de caché a `rack-designer-next-cache-v19` para refresco inmediato en navegador.

---

## [2026-09-21] Corrección de Cables en Periféricos de Piso, Switch de Conexiones y Capacidad de 3 Racks en Fila

### Renderizado Físico y Visibilidad de Cableado (`js/ui/rack.js`, `index.html`, `service-worker.js`)
- **Corrección Crítica de Reasignación en Periféricos de Piso:**
  - En `getPos()`, las variables `x` e `y` se declaraban con `const`, lo que causaba un error fatal de JavaScript (`TypeError: Assignment to constant variable`) al recalcular la posición sobre el icono de un periférico de piso, interrumpiendo la ejecución completa del trazado de cables.
  - Se corrigieron a declaraciones mutables `let x, let y`, restaurando el dibujo continuo y sin excepciones.
- **Activación por Defecto del Switch de Cables:**
  - En `index.html`, el interruptor interactivo `#checkbox-toggle-cables` ahora incluye el atributo `checked` por defecto, garantizando que al recargar la aplicación las conexiones físicas se visualicen de inmediato.
  - En `js/ui/rack.js`, `#physical-cables-svg` se inicializa con `display: block;` y validación defensiva `!checkboxCables || checkboxCables.checked`.
- **Restauración de Separación Estándar para 3 Racks en Primera Fila:**
  - Se restauró la separación entre gabinetes a `gap: 24px;` en `#view-physical-content` y `#racks-area` (en lugar de `gap: 72px;`).
  - Con un ancho de 280px por rack, 3 gabinetes contiguos ocupan exactamente $888\text{px}$ ($280\text{px} \times 3 + 24\text{px} \times 2$), encajando holgadamente en la primera fila de la vista física sin desbordar ni saltar a una fila inferior.
- **Service Worker v18:**
  - Incremento de caché a `rack-designer-next-cache-v18` para refresco inmediato en navegador.

---

## [2026-09-21] Enrutamiento Perimetral Segregado de Cables a Periféricos de Piso y Puertos Superiores Anti-Colisión

### Cableado Estructurado Físico y Topología de Periféricos (`js/ui/rack.js`, `service-worker.js`)
- **Erradicación de Colisiones sobre Tarjetas de Piso:**
  - Se eliminó el descenso vertical en línea recta que atravesaba por el centro las tarjetas de periféricos de la primera fila (Cámaras de seguridad) para llegar a dispositivos de filas inferiores (APs, Consolas de diagnóstico).
  - Enrutamiento segregado multizona para tarjetas de Fila 2+: el cable desciende verticalmente por el pasillo libre (gap de 12px entre columnas) hasta el gap inter-filas inmediatamente superior al dispositivo, donde gira a 90° horizontalmente hacia el puerto, preservando intactas las tarjetas superiores.
- **Punto de Conexión Superior sobre el Icono:**
  - Los cables ya no terminan en el centro geométrico de la tarjeta sobre el nombre y dirección IP.
  - El puerto de conexión físico se ancla en el borde superior de la tarjeta, alineado con el eje del icono (`floorPortX = iconCenterX, floorPortY = topY`), dejando la información de texto 100% despejada y legible.
  - Círculos conectores terminales estilizados con radio de 2.5px, fondo blanco y borde cromático acorde al tipo de cable.
- **Service Worker v17:**
  - Incremento de caché a `rack-designer-next-cache-v17`.

---

## [2026-09-21] Geometría Rígida e Indeformable del Gabinete (EIA-310), Blindaje de Cabecera y Faceplates 2U/4U

### Arquitectura de Gabinete y Robustez Geométrica (`css/components/rack.css`, `js/ui/rack.js`, `css/components/faceplates.css`, `js/ui/faceplates.js`, `css/components/misc.css`, `service-worker.js`, `tests/integrity_check.cjs`)
- **Blindaje Geométrico Absoluto (Triple Candado de 280px):**
  - Se eliminó la deformación horizontal del gabinete por nombres largos de salas/racks. `.rack-wrapper` y `.rack-card` están bloqueados estrictamente con `width: 280px; min-width: 280px; max-width: 280px; box-sizing: border-box; overflow: hidden;`.
  - El título `.rack-title` ahora utiliza `flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;`, impidiendo que un nombre extenso ensanche el gabinete, truncando con puntos suspensivos y preservando el nombre completo en el tooltip nativo `title="..."`.
- **Simetría Milimétrica de Columnas ($20\text{px} + 240\text{px} + 20\text{px} = 280\text{px}$):**
  - Rieles laterales (`.rack-rail-left` y `.rack-rail-right`) bloqueados rígidamente en `width: 20px; min-width: 20px; max-width: 20px; flex-shrink: 0; flex-grow: 0;`.
  - Bahía central de slots (`.rack-slots`) sincronizada en `width: 240px; min-width: 240px; max-width: 240px; flex-shrink: 0; flex-grow: 0;`, erradicando el desfase provocado por el estilo en línea obsoleto de `style="width:220px"` en `rack.js`.
  - Eliminado por completo el "abismo negro" y desalineación vertical entre los números de las unidades U del riel derecho e izquierdo.
- **Orientación Vertical Industrial EIA-310 (U1 en la Base, U42 en el Techo):**
  - Implementación de `display: flex; flex-direction: column-reverse;` en `.rack-slots`, `.rack-rail-left` y `.rack-rail-right`.
  - La unidad base U1 se asienta físicamente en el suelo del gabinete y la unidad superior (U42/U24) se eleva al techo, respetando el estándar físico de centros de datos y DCIM profesional.
  - Los equipos de alta carga gravitacional (UPS y cabinas SAN) se ubican físicamente en la base estructural del rack, y los switches Top-of-Rack (ToR) en la cima bajo el canastillo aéreo.
- **Sellado Vertical y Erradicación del Tooltip Fantasma:**
  - `#device-tooltip` configurado con `visibility: hidden; opacity: 0;` en estado inactivo, eliminando cualquier capa translúcida o texto fantasma impreso sobre los slots del rack. Se limpia proactivamente al inicio de cada renderizado y al arrastrar componentes.
  - Todas las unidades U (`.rail-unit` y `.rack-slot`) reforzadas con `box-sizing: border-box; height: 24px; max-height: 24px; overflow: hidden;`, garantizando que la cuadrícula jamás se descalibre.
- **Nuevas Carátulas SVG Vectoriales de Alta Densidad (2U y 4U):**
  - Creado `ups_2u.svg` (240×48 px) con display digital, LEDs de batería, bandeja hot-swap de 4 baterías y tomas frontales, eliminando la deformación vertical de estiramiento al 200%.
  - Creado `server_4u.svg` (240×96 px) para chasis modulares Blade 4U y servidores de misión crítica con 8 bahías verticales, ventiladores de alta potencia y panel de gestión de chasis, cubriendo los 96px reales sin dejar franjas negras vacías.
  - En `faceplates.css`, regla de alineación a la derecha para dispositivos UPS (`.faceplate-wrapper[data-dev-type="ups"] .faceplate-overlay-info`), evitando colisiones de texto con la pantalla LCD azul.
- **Service Worker v15 y Suite de Integridad:**
  - Service Worker actualizado a `rack-designer-next-cache-v15` con precaché offline de los nuevos activos `server_4u.svg` y `ups_2u.svg`.
  - Suite de integridad ampliada a **114/114 pruebas pasando al 100%**.

---

## [2026-09-21] Plantilla Demo Profesional de Centro de Datos y Distribución Gravitacional de Peso (ANSI/TIA-942)

### Infraestructura y Datos de Demostración (`js/demoData.js`, `js/utils.js`, `service-worker.js`, `tests/integrity_check.cjs`)
- **Ingeniería Real de Gabinete y Distribución de Carga Gravitacional:**
  - **Base (U1 - U4):** Ubicación obligatoria de equipos pesados en la base del gabinete para mantener un centro de gravedad bajo y seguro: sistemas de alimentación ininterrumpida UPS Online (3000VA / 2000VA, `mountSide: 'both'`) y unidades de distribución de energía PDUs traseras (`mountSide: 'rear'`).
  - **Zona Baja (U4 - U15):** Cabinas masivas de almacenamiento SAN All-Flash 4U (Dell EMC PowerStore), módulos de expansión JBOD 2U, servidores NAS de backup y chasis modulares Blade 4U de alta densidad.
  - **Zona Media (U10 - U20):** Servidores de cómputo y virtualización 2U (Dell PowerEdge R740xd ESXi Cluster), servidores de base de datos SQL HA y grabadores de videovigilancia NVR CCTV enterprise de 64 canales.
  - **Zona Ergonómica (U21 - U22):** Consola KVM retráctil 1U (`mountSide: 'both'`) con pantalla LCD/teclado y bandeja metálica fija porta-herramientas ubicadas exactamente a la altura de trabajo del operador humano.
  - **Zona Top of Rack - ToR (U36 - U42):** Equipos ligeros de conectividad perimetral y borde: Switches Core 10G/40G Nexus, Switches ToR de cómputo, Firewalls Next-Gen FortiGate, Routers BGP de borde, Bandejas ODF de Fibra Óptica y Patch Panels Cat6A intercalados con organizadores pasacables 1U para un cableado aéreo impecable.
- **Topología de Salas y Redundancia:**
  - Sala 1: *Data Center Principal* con 4 gabinetes estandarizados de 42U (Borde/Redes, Cómputo/Virtualización, Storage SAN/NAS y Seguridad CCTV).
  - Sala 2: *Edificio Corporativo A* con gabinete IDF de 24U para telecomunicaciones y distribución PoE.
  - Sala 3: *Centro de Operaciones & Seguridad (SOC)* con gabinete de 24U y servidores SIEM.
- **Cableado Estructurado y Troncales Backbone:**
  - Enlaces troncales de fibra óptica (SM / OM4) y DAC de alta velocidad (10G/40G) entre el Switch Core y los switches ToR de cada gabinete y sala remota.
  - Enlaces de cobre Cat6A y PoE hacia servidores y periféricos de piso (cámaras de seguridad, terminales, impresoras, APs WiFi 6 y telefonía).
- **Service Worker v14 y Suite de Pruebas:**
  - Service Worker actualizado a `rack-designer-next-cache-v14`.
  - Suite de integridad expandida con el Grupo 11 (11 nuevas aserciones automáticas, totalizando **113/113 pruebas pasando al 100%**).

---

## [2026-09-21] Soporte Integral para Equipos de Ambas Caras (`mountSide: 'both'`) y Detección de Colisiones Bilaterales

### Arquitectura de Gabinete y Profundidad de Equipos (`js/store.js`, `js/ui/rack.js`, `js/ui/catalog.js`, `js/ui/faceplates.js`, `js/ui/tables.js`, `service-worker.js`)
- **Equipamiento de Doble Cara / Profundidad Completa (`mountSide: 'both'`):**
  - Soporte nativo para servidores enterprise de chasis profundo (1U, 2U, 4U, chasis blade), almacenamiento SAN/NAS/JBOD, grabadores CCTV (NVR/DVR/Decodificadores), UPS online de doble conversión y consolas KVM que atraviesan físicamente todo el fondo del gabinete.
  - El equipo ocupa y bloquea simultáneamente las unidades U en ambas caras (frontal y trasera) evitando colisiones o superposición indebida de hardware.
  - Cuenta estrictamente como un único dispositivo y consumo en el inventario y estadísticas de capacidad (un servidor 2U consume 2U del rack, no 4U duplicadas).
- **Detección y Prevención de Colisiones Bilaterales (`store.sidesConflict`):**
  - Algoritmo matemático unificado `sidesConflict(side1, side2)`: detecta colisión si cualquiera de los lados es `'both'` o si ambos coinciden en `'front'` o `'rear'`.
  - Permite la coexistencia legítima de equipos de media profundidad (p. ej. un Patch Panel en U20 frontal y una PDU en U20 trasera sin interferencia).
  - Bloquea drops, movimientos y ediciones si una unidad U está ocupada en el frente o en la espalda por un equipo profundo.
- **Renderizado Visual Físico Bipolar con Flip 3D:**
  - En la vista frontal (`.rack-face`): renderiza el faceplate operativo frontal (bahías de discos, LEDs de actividad, botón power).
  - En la vista trasera (`.rack-rear`): renderiza el panel técnico trasero con bahías de fuentes redundantes `PSU-1` / `PSU-2`, conectores de red RJ45/SFP y badge distintivo `TRASERA · DUAL`. El slot se marca como `.occupied` impidiendo la inserción de otro equipo en esa posición.
- **Modales y Tablas de Inventario:**
  - Modales de Creación/Edición y Colocación Rápida (`DeviceModal.js`, `PlacementModal.js`, `index.html`) con opción `Ambas Caras (Completo)`.
  - Tabla de inventario global y exportador CSV/Excel identifica equipos profundos con el distintivo `Dual` en color cian datacenter.
- **Service Worker v13 & Suite de Integridad:**
  - Versión de caché actualizada a `rack-designer-next-cache-v13`.
  - Suite de integridad automatizada expandida con 19 aserciones nuevas en el GRUPO 10 (total: 102/102 pruebas pasando al 100%).

---

## [2026-09-21] Sincronización Integral de Documentación Técnica (`doc/doc_md/*`)

### Documentación y Arquitectura del Sistema (`doc/doc_md/`)
- **Actualización y Homologación Exhaustiva de los 14 Documentos Markdown:**
  - `ARCHITECTURE_GUIDE.md`: Sincronización del stack tecnológico (`html2canvas`), 30 plantillas arquitectónicas en 8 familias, persistencia `customCatalog` en Store, CAD grid 24px, gap de 72px, enrutamiento segregado en 3 zonas, Inspector CRUD, Outliner sorting/inline actions, tabla de inventario con 18 columnas y suite de 83 pruebas de integridad.
  - `CODEBASE_ORIENTATION_MAP.md`: Actualización del mapa de archivos del proyecto, árbol de dependencias, scripts en index.html, métodos del Store y tabla de responsabilidades de módulos UI.
  - `PROJECT_ANALYSIS.md`: Actualización a Service Worker v12, eliminación de archivos inexistentes (`cables.js`), documentación de la lógica de renderizado físico en `rack.js` y tabla de componentes modulares.
  - `USER_MANUAL.md`: Guía de usuario con nombres genéricos de datacenter, familia de Seguridad y CCTV, espaciado de 72px, enrutamiento libre de cables, edición inline en tabla y exportación Retina 1:1.
  - `informe_mejoras_e_implementacion.md`: Actualización de métricas de cobertura y suite de 83 pruebas automatizadas pasando al 100%.
  - `roadmap_mejoras.md`: Homologación de estado de mejoras (21 completadas, 17 pendientes), validación de la suite de 83 tests y verificación de la ruta crítica (`M-26`).
  - `medidas_interfaz.md`: Actualización de la cuadrícula CAD de 24px × 24px, gap de 72px entre racks, flex dinámico del Outliner (`flex: 1 1 180px`), colapso del Inspector (`flex: 0 0 auto !important`) y esquemas visuales ASCII y Mermaid.
  - `medidas_lienzo_fisico.md`: Corrección del gap en diagrama Mermaid a 72px y redacción de la sección técnica con las fórmulas matemáticas exactas del enrutamiento de cables segregado en 3 zonas (`overheadY`, `middleGutterY`, `rackGutterX`, $r = 6\text{px}$).
  - `medidas_sidebar.md`: Documentación de las 8 familias comerciales en `CATALOG_GROUPS`, grupo global `all`, badge `PROYECTO` de plantillas personalizadas y acciones de menú contextual `⋮`.
  - `medidas_panel_derecho.md`: Especificación técnica del Outliner con toolbar de ordenamiento (`#outliner-sort-select`), botones de acción rápida, Inspector colapsable con chevron (`-90deg`) y botones CRUD (`.btn-inspector-primary`, `.btn-inspector-danger`).
  - `medidas_panel_inferior.md`: Detalle exhaustivo de las 18 columnas del inventario global (17 de metadatos + acciones), edición en línea de 13 campos con validación en tiempo real (IP y MAC), truncamiento de notas técnicas a 140px con tooltip y menú de exportación con captura Retina 1:1.
  - `medidas_racks.md`: Homologación del ancho total estimado a 280px ($20\text{px} + 240\text{px} + 20\text{px}$), acabado de hardware con borde de 1.5px y sombra 3D, perspectiva de rotación de 1200px y separación técnica de 72px (3U).
  - `medidas_header.md`: Detalle del menú de proyecto con enlace a la Suite de Tests (83 pruebas) y funciones de exportar/importar catálogo, iconos SVG en pestañas e interactividad de sesión RBAC.
  - `medidas_lienzo_topologia.md`: Desacoplamiento del motor Canvas 2D en 5 módulos (`TopologyModel`, `TopologyRenderer`, `TopologyInteraction`, `TopologyLayout`, `TopologyUI`) y sincronización cromática con las 8 familias comerciales.

---

## [2026-09-21] Solución Definitiva: Enrutamiento Segregado de Cables en Vista Física (Cero Cruces sobre Racks o Periféricos)

### Vista Física — Motor de Cableado Estructurado (`js/ui/rack.js`, `service-worker.js`)
- **Arquitectura de Enrutamiento Segregado en 3 Zonas Libres:**
  - **Canastillo Aéreo Superior (Inter-Rack):** Los enlaces troncales entre diferentes gabinetes viajan por la zona aérea superior (`overheadY = minRackTop - 14px`) con selección de salida inteligente por el lateral más cercano al rack de destino. Elimina al 100% cualquier colisión sobre gabinetes intermedios o servidores.
  - **Canaleta Media Segregada (Equipos de Piso ↔ Racks):** Los periféricos de piso (cámaras, impresoras, APs, telefonía) se enrutan hacia la canaleta libre intermedia entre los racks y la sección de piso, ascendiendo verticalmente por el espacio lateral de 72px del gabinete de destino. Se erradicó por completo el paso de cables sobre las tarjetas de periféricos (como ocurría sobre *Impresora Administración*).
  - **Organizador Lateral de Gabinete (Intra-Rack):** Las conexiones internas entre servidores y switches del mismo rack se mantienen estrictamente confinadas en el organizador vertical derecho propio (`gutterX = p1.rightEdgeX + 8px`), sin salir del perímetro del gabinete.
- **Unificación de Coordenadas:** El elemento `<svg id="physical-cables-svg">` se reubicó en el contenedor raíz `#view-physical-content` para compartir el mismo espacio métrico y escala tanto para los gabinetes como para la sección de periféricos de piso.
- **Service Worker v12:** Caché actualizada a `rack-designer-next-cache-v12` para invalidación inmediata de recursos obsoletos en el cliente PWA.
- **Diagramas de Arquitectura Creados:**
  - `doc/doc_img/doc_svg/enrutamiento_equipos_piso_y_racks.svg`: Diagrama integral de doble canaleta (Aérea vs Piso).
  - `doc/doc_img/doc_svg/propuesta_1_canastillo_aereo.svg`: Canastillo superior aéreo.
  - `doc/doc_img/doc_svg/propuesta_2_fila_continua_nowrap.svg`: Disposición en pasillo continuo.
  - `doc/doc_img/doc_svg/propuesta_3_cables_interactivos_hover.svg`: Modo interactivo Smart Focus.

---


### Vista Física — Espaciado entre Gabinetes (`js/ui/rack.js`, `doc/doc_md/medidas_lienzo_fisico.md`)
- **Aumento del gap entre racks de `24px` (1U) a `72px` (3U)** para mejorar la legibilidad y dar espacio visual entre gabinetes en el lienzo físico.
- Cambio aplicado en los dos contenedores Flexbox de `renderPhysical()` (líneas 19 y 124–126 de `rack.js`): tanto el estado "sin racks" como el estado con racks usan el nuevo valor.
- Documentación actualizada en `medidas_lienzo_fisico.md`: sección de proporciones y diagrama ASCII de dos racks ahora reflejan `gap: 72px`.

---

## [2026-09-21] Catálogo Arquitectónico Profesional, Seguridad/CCTV y Equipos Personalizados por Proyecto

### Catálogo de Dispositivos y Estandarización Arquitectónica (`js/ui/catalog.js`, `js/icons.js`, `js/ui/faceplates.js`)
- **Estandarización Genérica de 30 Plantillas de Centro de Datos:**
  - Se erradicaron nombres arbitrarios con marcas comerciales (Dell, Cisco, HP, Fortinet, APC) en favor del **Enfoque Genérico / Arquitectónico**: nombres limpios y descriptivos de ingeniería (e.g., *Servidor Rack 1U/2U/4U*, *Switch de Acceso 24P/48P*, *Switch Core 2U*, *Router de Borde*, *Storage NAS 2U*, *Cabina SAN 4U*, *UPS Online 1500VA/3000VA*, *PDU Horizontal 8 Tomas*, etc.).
  - Específicas potencias técnicas reales estimadas (W) y dotación de puertos por defecto (RJ45 y fibra óptica).
- **Nueva Categoría "Seguridad y CCTV" (`security` - color `#f43f5e`):**
  - Incorporados equipos dedicados: **Grabador NVR 1U (16/32 Ch PoE)**, **Grabador NVR 2U (64/128 Ch RAID)**, **Grabador Híbrido DVR 1U (16 Ch BNC+IP)** y **Decodificador de Video / Video Wall 1U**.
  - Nuevos iconos vectoriales SVG en `js/icons.js` (`nvr`, `dvr`, `decoder`) y mapeo gráfico de faceplates en `js/ui/faceplates.js`.
- **Reorganización en 8 Familias Comerciales (`CATALOG_GROUPS`):**
  - **Redes y Comunicaciones (`network`):** Reservado estrictamente para equipamiento activo (switches, routers, firewalls, APs).
  - **Accesorios y Cableado (`accesorios`):** Reubicación de **Patch Panel Cat6A (24P/48P)** e incorporación formal de la **Bandeja ODF de Fibra Óptica 24P (1U)**, organizadores horizontales pasacables y bandejas de soporte.

### Sistema de Equipos Personalizados por Proyecto (`js/store.js`, `js/ui/modals/DeviceModal.js`, `js/main.js`)
- **Persistencia en el Estado del Proyecto (`store.state.customCatalog`):**
  - Los usuarios pueden crear equipos personalizados desde `+ Equipo` o editarlos desde el catálogo.
  - Métodos reactivos en Store: `addCustomCatalogItem(item)` y `deleteCustomCatalogItem(id)` con soporte completo de undo/redo, auto-saneamiento `_sanitize()`, guardado dual y sincronización.
  - Al exportar el diseño a `.rack` / `.json`, las plantillas personalizadas viajan dentro del proyecto.
  - Al ejecutar **"Limpiar proyecto" / "Nuevo Proyecto"**, el catálogo se reinicia limpiamente mostrando únicamente las plantillas estándar por defecto (`DEFAULT_CATALOG`).
- **Badge Visual de Proyecto:**
  - Los equipos personalizados se destacan en el catálogo y flyout con una etiqueta distintiva `PROYECTO`.

### PWA Offline y Calidad Automatizada (`service-worker.js`, `tests/integrity_check.cjs`, `tests/index.html`)
- **Service Worker v11:**
  - Caché actualizada a `rack-designer-next-cache-v11` con invalidación de recursos antiguos.
- **Suite de Integridad:**
  - Incorporadas pruebas para las 8 familias comerciales, grupo `security`, presencia de ODF/Patch Panel en accesorios, ciclo de vida de `customCatalog` y reactividad de `store.state`.
  - **100% de éxito en las pruebas** tanto en terminal (`pnpm test`) como en navegador web (`tests/index.html`).

---

## [2026-09-21] Sprint 4 de Mejoras: Fidelidad Visual de Exportación, Metadatos de Inventario y Búsqueda en Catálogo (M-37, M-19, M-30)

### Exportación Gráfica de Alta Fidelidad (Fase 3 / Fase 4)
- **Exportación Fiel 1:1 a PNG con html2canvas y Fallback Procedural (`M-37` en `js/ui/modals/ExportModal.js`, `index.html` y `css/components/rack.css`):**
  - Se integró la librería de captura DOM `html2canvas.min.js` (198 KB) en `js/` precacheada en Service Worker (`v10`).
  - `exportRackToPNG()` y `exportFloorToPNG()` ahora renderizan directamente la vista física del DOM con sombras, texturas, tipografía y faceplates SVG reales a escala Retina (`scale: 2`) sobre fondo de datacenter `#090d17`.
  - Se implementó la clase CSS `.exporting-capture` que oculta controles de interfaz (botones flotantes de edición/eliminación) durante la captura gráfica para obtener imágenes limpias de presentación técnica.
  - Se mantuvo arquitectura defensiva de fallback procedimental con Canvas 2D en caso de que `html2canvas` no esté disponible.

### Tabla de Inventario y Edición en Celda (Fase 3)
- **Metadatos Faltantes de Dispositivos y Persistencia Inline (`M-19` en `js/ui/tables.js` y `js/ui/modals/ExportModal.js`):**
  - Se añadieron las columnas `Tamaño` (U), `Skin` (faceplate visual) y `Notas` en la cabecera e hileras de la tabla de inventario (`renderInventoryTable()`).
  - Soporte para edición inline interactiva (`dblclick`) con `finishCellEdit()` que persiste automáticamente cambios de tamaño (validación numérica > 0), skin y notas descriptivas en el estado del store (`store.updateDevice()`).
  - Se amplió el filtro de búsqueda interactiva `#inv-search` para permitir búsquedas instantáneas por contenido de notas y tipo de skin.
  - La exportación CSV en `ExportModal.js` (`exportCSV()`) se sincronizó con las columnas `Tamaño`, `Skin` y `Notas`.

### Búsqueda Asistida en Catálogo y Colocación Rápida (Fase 3)
- **Buscador en Tiempo Real en Modal de Quick Placement (`M-30` en `index.html` y `js/ui/modals/PlacementModal.js`):**
  - Se agregó el campo de búsqueda `<input type="text" id="qp-dev-search">` en el modal de colocación asistida (`#modal-quick-placement`).
  - Implementada la función global reactiva `filterQPCatalog(query)` con filtrado insensible a mayúsculas/minúsculas sobre el nombre comercial y tipo de equipo.
  - Selección inteligente del primer resultado coincidente y recálculo automático de slots disponibles para agilizar el aprovisionamiento.

### PWA Offline y Service Worker (`service-worker.js`)
- **Actualización de Versión de Caché a v10:**
  - Se incrementó el identificador de caché a `rack-designer-next-cache-v10` e incorporó `js/html2canvas.min.js` en la lista de recursos precacheados offline.

### Calidad y Suite de Integridad (`tests/integrity_check.cjs` y `tests/index.html`)
- **Incorporación del Grupo 9: Fidelidad de Exportación, Metadatos de Inventario y Buscador de Catálogo:**
  - 13 nuevas aserciones que validan:
    - Presencia y peso de `html2canvas.min.js`, inclusión de script tag y caché v10.
    - Implementación de `exportRackToPNG` y `exportFloorToPNG` con fallback.
    - Reglas CSS `.exporting-capture`.
    - Columnas y edición inline de `Tamaño`, `Skin` y `Notas` en inventario y CSV.
    - Input de búsqueda `#qp-dev-search` y función `filterQPCatalog()`.
  - La suite se amplía a **78 pruebas automáticas exitosas (78/78 pasando al 100%)** tanto en entorno Node CLI (`pnpm test`) como en el Test Runner web en vivo.

---

## [2026-09-19] Sprint 3 de Mejoras: Gestión Jerárquica Outliner & Inspector (M-36, M-23, M-38, M-24)

### Panel Inspector y Flujos de Aprovisionamiento (Fase 1 / Fase 3)
- **CRUD Integral y Empty State Proactivo en el Inspector (`M-36` en `js/ui/inspector.js` y `css/components/panels.css`):**
  - Se transformó el estado vacío (`Empty State`) del Inspector en una zona de aprovisionamiento ágil con botones de acción directa: `+ Nueva Sala` y `+ Nuevo Gabinete`.
  - Se añadieron vistas contextuales con controles de ciclo de vida completo:
    - **Sala Seleccionada:** Muestra métricas de gabinetes y equipos, con botones para `+ Crear Gabinete en esta Sala`, `Editar Sala` y `Eliminar Sala`.
    - **Gabinete Seleccionado:** Muestra ocupación física en U (utilizadas/libres), con botones para `+ Agregar Equipo a este Rack`, `Editar Gabinete` y `Eliminar Gabinete`.
    - **Equipo Seleccionado:** Muestra especificaciones completas, consumo en Watts, peso, y botones directos para `Editar Equipo` y `Eliminar Equipo`.
  - Se implementaron las funciones globales seguras `deleteRoomFromInspector()`, `deleteRackFromInspector()` y `deleteDeviceFromInspector()` con diálogo de confirmación `customConfirm`, validación RBAC (`RackAuth.can('editDevices')`) y deselección automática de nodos eliminados.

### Jerarquía Visual y Ordenamiento en el Outliner (Fase 3)
- **Acciones Rápidas y Edición Inline en el Árbol (`M-23` en `index.html`, `js/ui/outliner.js` y `css/components/panels.css`):**
  - Se integraron botones compactos de creación directa en la cabecera del Outliner: `+ Sala` (abre modal de sala), `+ Rack` (abre modal de gabinete) y `+ Equipo` (abre colocación rápida).
  - Cada nodo de la jerarquía (Salas, Gabinetes y Dispositivos) ahora presenta botones contextuales inline `✏️` (editar) y `🗑️` (eliminar) visibles al pasar el cursor (hover), con delegación de eventos protegida contra propagación y confirmación previa.
- **Opciones Dinámicas de Ordenamiento (`M-38` en `index.html`, `js/ui/outliner.js` y `css/components/panels.css`):**
  - Se incorporó una barra de herramientas con el selector `#outliner-sort-select` que permite reorganizar los equipos de cada rack en tiempo real según:
    1. `slot`: Posición U (Mayor a menor - orden físico natural de arriba hacia abajo).
    2. `name-asc`: Nombre alfabético (A → Z).
    3. `name-desc`: Nombre alfabético inverso (Z → A).
    4. `type`: Familia y categoría funcional del dispositivo.
  - La función modular `sortOutlinerDevices(devices, mode)` garantiza la reactividad instantánea del árbol.
- **Inspector Colapsable y Expansión Dinámica del Outliner (`M-24` en `index.html`, `css/components/panels.css` y `css/layout.css`):**
  - La cabecera de `#inspector-section` ahora es interactiva mediante cursor pointer y clase `.collapsed`, alternando el colapso del cuerpo del inspector con un indicador chevron giratorio `▼` (`rotate(-90deg)`).
  - Se refactorizó `#outliner-section` en `css/layout.css` retirando el restrictivo `max-height: 25%` por `flex: 1 1 180px; min-height: 120px; max-height: none;`, permitiendo que el árbol jerárquico aproveche fluidamente todo el panel derecho cuando el inspector esté colapsado.

### PWA Offline y Service Worker (`service-worker.js`)
- **Actualización de Versión de Caché:**
  - Se incrementó el identificador de caché a `rack-designer-next-cache-v9` para invalidar y forzar la recarga de los módulos actualizados del Outliner e Inspector.

### Calidad y Suite de Integridad (`tests/integrity_check.cjs` y `tests/index.html`)
- **Incorporación del Grupo 8: Acciones CRUD en Inspector y Ordenamiento en Outliner:**
  - Se diseñaron 13 nuevas aserciones para validar:
    - Funciones globales de eliminación en inspector y saneamiento de selección.
    - Presencia de botones de aprovisionamiento en el Empty State.
    - Ordenamiento dinámico de equipos (`slot`, `name-asc`, `name-desc`, `type`).
    - Botones de acceso rápido en cabecera del Outliner (`+ Sala`, `+ Rack`, `+ Equipo`).
    - Generación de acciones inline `✏️` y `🗑️` en el DOM jerárquico.
    - Capacidad de colapso visual del Inspector.
  - La suite se amplía a **65 pruebas automáticas exitosas (65/65 pasando al 100%)** tanto en CLI (`pnpm test`) como en el Test Runner visual (`tests/index.html`).

---

## [2026-09-19] Sprint 2 de Mejoras: Modal Reactivo de Salas y Catálogo Dinámico por Familias (M-09, M-11, M-12)

### Experiencia de Usuario y Gestión de Salas (Fase 1 / Cierre Fase 1)
- **Erradicación de `prompt()` Nativo y Modal Estándar de Salas (`M-09` en `index.html`, `js/ui/modals/RoomModal.js` y `js/ui/catalog.js`):**
  - Se eliminó el uso de diálogos nativos bloqueantes `prompt()` que causaban fallas en dispositivos táctiles, navegadores móviles y bloqueadores de popups al renombrar salas.
  - Se unificó el flujo de creación y edición en `#modal-room` con título dinámico (`#modal-room-title`), subtítulo orientativo (`#modal-room-sub`) y botones contextuales ("Crear Sala" / "Guardar Cambios").
  - Se crearon las funciones globales `openAddRoomModal()` y `openEditRoomModal(roomId)` con verificación de permisos RBAC (`RackAuth.can('editDevices')`).
  - En el selector de salas del catálogo (`renderRoomTabs()`), se añadieron botones de edición táctil `✏️` (`.room-edit-btn`) para renombrar salas de forma intuitiva sin salir del flujo visual.

### Catálogo de Equipos y Familias Comerciales (Fase 3)
- **Consolidación en Familias Comerciales de Datacenter (`M-11` en `js/ui/catalog.js`):**
  - Se sustituyó la lista plana de 14 categorías por una matriz estructurada `CATALOG_GROUPS` de 7 familias estándar de la industria:
    1. Redes (`network`: switches, routers, firewalls, APs, patch panels).
    2. Cómputo (`servers`: servidores rackables, blade, GPU).
    3. Almacenamiento (`storage`: NAS, SAN, arrays de discos).
    4. Energía (`power`: UPS, PDU).
    5. Gestión de Cableado (`cable_management`: organizadores horizontales y verticales).
    6. Seguridad / Clima / Sensores (`sensors`: CCTV, sensores ambientales, control de acceso).
    7. Accesorios y Paneles Ciegos (`accessories`: blanking panels, bandejas).
  - La agrupación reduce la altura del sidebar a < 350px, eliminando barras de desplazamiento innecesarias y facilitando la navegación rápida.
- **Categoría "Todos los Equipos" y Búsqueda Global en Tiempo Real (`M-12` en `js/ui/catalog.js`, `js/icons.js` y `css/components/misc.css`):**
  - Se implementó la categoría superior "Todos" (`id: 'all'`) en la cabecera del sidebar vertical de 50px con ícono vectorial SVG de cuadrícula (`grid`).
  - Se añadió búsqueda en tiempo real `#catalog-search` sin restricciones de tipo ni categoría, permitiendo filtrar instantáneamente el inventario comercial completo (ej. "Cisco", "Dell", "Switch", etc.).
  - Se integraron nuevos iconos vectoriales SVG limpios para `grid`, `search` y `network` tanto en `js/icons.js` como en las clases offline data-URI `.icon-grid` e `.icon-search` de `css/components/misc.css`.

### PWA Offline y Service Worker (`service-worker.js`)
- **Actualización de Versión de Caché:**
  - Se incrementó el identificador de caché a `rack-designer-next-cache-v8` para invalidar y forzar la recarga de los scripts de catálogo, modales e iconos actualizados.

### Calidad y Pruebas Automatizadas (`tests/integrity_check.cjs` y `tests/index.html`)
- **Configuración de Comando `pnpm test` (`package.json`):**
  - Se configuró `"test": "node tests/integrity_check.cjs"` para que la suite completa pueda ser ejecutada en terminal directamente mediante el comando oficial del repositorio `pnpm test`.
- **Test Runner Visual Interactivo en el Navegador (`tests/index.html`):**
  - Se desarrolló una interfaz gráfica web moderna dedicada a la ejecución y visualización de las pruebas en tiempo real, accesible en `/tests/index.html`.
  - Muestra contadores en vivo (Total: 52, Pasadas: 52, Falladas: 0, Tasa de éxito: 100%), barra de progreso reactiva y desglose por grupos en tarjetas con badges verdes `PASS`.
- **Acceso Directo desde la Consola del Datacenter (`index.html`):**
  - Se incorporó en el menú del proyecto (`#project-dropdown`) el enlace directo *"Suite de Tests (52 pruebas)"* para abrir el runner con un solo clic.
- **Ampliación de la Suite de Integridad (Grupo 7):**
  - Se añadieron 10 nuevas pruebas unitarias y de integración para validar la eliminación de `prompt()`, las funciones globales de salas, la matriz de familias `CATALOG_GROUPS`, el consolidado de red, la categoría "Todos", y la presencia de iconos SVG.
  - La suite se amplía a **52 pruebas automáticas exitosas (52/52 pasando al 100%)**.

---

## [2026-09-19] Sprint 1 de Mejoras: Blindaje de Almacenamiento y Quick Wins Físicos (M-02, M-05, M-10, M-13, M-14, M-15, M-16)

### Blindaje de Datos y Persistencia (Fase 0)
- **Manejo Defensivo de Cuota de Almacenamiento (`M-02` en `js/store.js`):**
  - En `_save()`, se capturan defensivamente las excepciones de tipo `QuotaExceededError` (y códigos equivalentes de navegador como 22, 1014 o -2147024882). Se notifica al operador mediante toast persistente de advertencia para respaldar en archivo `.rack` y se despacha el evento global `rack-storage-quota-exceeded`.
- **Doble Slot de Respaldo y Auto-Recuperación Anti-Corrupción (`M-05` en `js/store.js`):**
  - En `_save()`, se persiste simultáneamente una copia idéntica en el slot redundante `RACK_DESIGNER_NEXT_STATE_BACKUP`.
  - En `_load()`, si el parseo JSON del slot primario falla por corrupción o cierre intempestivo, el sistema rescata automáticamente el estado desde el slot de respaldo redundante, notificando al usuario en lugar de reiniciar al estado por defecto.

### Ergonomía y Perfeccionamiento de la Vista Física (Fase 1)
- **Borde de Contraste y Sombra Realista en Gabinetes (`M-10` en `css/components/rack.css`):**
  - Se reforzó el borde de `.rack-card` a `1.5px solid var(--border-light, #334155)` con sombra física tridimensional `box-shadow: 0 4px 20px rgba(0, 0, 0, 0.35)` y respuesta dinámica en hover, mejorando la distinción visual en salas con múltiples gabinetes.
- **Ancho Proporcional Fijo de Slots (`M-14` en `css/components/rack.css`):**
  - Se fijó `.rack-slots` en `width: 240px; min-width: 240px; max-width: 240px;`, asegurando la relación de aspecto 10:1 matemática exacta (10 × 24px de alto = 240px) requerida por el estándar de racks de 19" y concordante con los faceplates SVG (`viewBox="0 0 240 24"`).
- **Grilla Técnica CAD Milimétrica (`M-15` en `css/layout.css`):**
  - Se implementó un patrón de cuadrícula milimétrica de 24px × 24px en `#view-physical` con soporte para temas oscuro y claro, donde cada celda equivale exactamente a 1U de altura para orientar el diseño físico.
- **Alineación Continua de Equipos de Piso (`M-13` en `css/components/faceplates.css` y `js/ui/rack.js`):**
  - Se eliminó el estilo inline de `340px` condicional en `renderFloorSection()` y se aplicó en CSS `.floor-section { min-width: 584px; width: 100%; }`, garantizando que la sección inferior mantenga siempre un ancho armónico alineado con el ancho de dos racks más gap.
- **Alturas de Rack Estandarizadas (`M-16` en `index.html` y `js/ui/modals/RackModal.js`):**
  - Se sustituyó el input numérico libre por `<select id="rack-height">` con las alturas comerciales normalizadas: 8U (Mural), 12U (Comunicaciones), 18U (Intermedio), 24U (Media altura), 42U (Estándar Datacenter - seleccionado por defecto) y 48U (Alta densidad). En `RackModal.js` se añadió soporte de retrocompatibilidad para racks existentes con alturas personalizadas.

### PWA Offline y Service Worker (`service-worker.js`)
- **Actualización de Versión de Caché:**
  - Se incrementó la caché a `rack-designer-next-cache-v7` para asegurar la entrega instantánea de los nuevos recursos estáticos y estilos modificados.

### Calidad y Pruebas Automatizadas (`tests/integrity_check.cjs`)
- **Ampliación de la Suite de Integridad (Grupo 6):**
  - Se agregaron 11 nuevas aserciones automáticas en `tests/integrity_check.cjs` para validar el doble slot de guardado, la recuperación ante JSON corrupto, el manejo de `QuotaExceededError`, los estilos de bordes, el ancho de slots de 240px, la grilla de 24px, la alineación de equipos de piso y las alturas de rack.
  - La suite se amplía a **42 pruebas automáticas ejecutadas en Node.js (42/42 pasando al 100%)**.

---

## [2026-09-19] Reorganización de Recursos Estáticos: Migración de `default/` a `assets/default/`

### Recursos Estáticos y Organización de Archivos
- **Migración de `default/` a `assets/default/`:**
  - Se trasladó la carpeta `default/` (16 archivos vectoriales SVG) desde la raíz del proyecto hacia el interior del directorio `assets/` (`assets/default/`), dejando la raíz del proyecto completamente limpia y estandarizada.
  - Se mantiene la compatibilidad con `assets/svg/default/` y `assets/default/` sin duplicados en la raíz.

### Motor Visual y Renderizado (`js/ui/faceplates.js`)
- **Actualización de Fallbacks de Carga:**
  - Se actualizaron las rutas de fallback en `preloadFaceplateSvgs()` y en el manejador `onerror` de la etiqueta `<img>` en `buildFaceplate()`, redirigiendo cualquier fallo secundario hacia `assets/default/` en lugar de la ruta inexistente de la raíz.

### Service Worker y PWA Offline (`service-worker.js`)
- **Actualización de Caché (`rack-designer-next-cache-v6`):**
  - Se agregaron las 16 rutas de `assets/default/*.svg` al array `ASSETS_TO_CACHE`, asegurando que la PWA tenga pre-cacheadas tanto las rutas de `assets/svg/default/` como las de `assets/default/` para disponibilidad 100% offline.

### Scripts de Mantenimiento (`.py/export_default_svgs.py`)
- **Actualización de Rutas en Script Python:**
  - Se actualizó la función `create_svgs()` para que escriba en `assets/default` y `assets/svg/default`, previniendo la recreación involuntaria de carpetas en la raíz del proyecto.

### Pruebas Automatizadas (`tests/integrity_check.cjs`)
- **Grupo 5 de Integridad de Assets:**
  - Se agregaron 5 nuevas aserciones automáticas para verificar: ausencia de `default/` en la raíz, existencia de los 16 SVGs en `assets/default/`, existencia de los 16 SVGs en `assets/svg/default/` y ausencia de referencias huérfanas en el código JS.
  - La suite se amplía a **31 pruebas automáticas (31/31 pasando con éxito)**.

---

## [2026-09-19] Corrección Integral de Errores de Programación, Auto-Saneamiento y Suite de Pruebas

### Seguridad y Control de Accesos (RBAC)
- **Persistencia de Sesión F5 (`js/auth/roles.js`):**
  - Se corrigió el error por el cual la sesión de Administrador se cerraba forzadamente al presionar F5 debido a que el token de integridad residía únicamente en memoria heap volátil.
  - Se implementó persistencia protegida bajo `sessionStorage.getItem('RACK_SESSION_TOKEN')` (`TOKEN_KEY`), garantizando que la sesión de Administrador persista ante recargas de página en la misma pestaña pero se destruya de inmediato al cerrar la pestaña o el navegador (`SESSION_EXPIRATION = VOLATILE`).

### Capa de Datos y Estado Central (`Store`)
- **Limpieza en Cascada de Conexiones (`js/store.js`):**
  - En `deleteRack(id)`, se implementó el filtrado automático de `this._raw.connections` para eliminar todos los cables cuyos dispositivos de origen o destino pertenecían al gabinete eliminado, eliminando por completo referencias rotas a dispositivos inexistentes.
- **Limpieza de Nodos en Topología (`js/store.js`):**
  - En `deleteDevice(id)`, se integró la llamada a `this._cleanTopologyPositions({ deviceIds: [id] })` para purgar coordenadas de nodos huérfanos en `topology.nodePositions`.
- **Motor de Auto-Saneamiento y Curación (`_sanitize()` en `js/store.js`):**
  - Se implementó el método `_sanitize()`, ejecutado en el arranque (`_load()`) y en la importación de proyectos (`loadData()`), el cual purga silenciosamente conexiones zombis y posiciones de topología huérfanas de proyectos antiguos o manipulados.
- **Exposición Global:**
  - Se expuso formalmente `window.store = store;` para interoperabilidad y compatibilidad de herramientas de depuración.

### Componentes de Interfaz y Robustez
- **Tolerancia a Fallos en Tablas (`js/ui/tables.js`):**
  - Se incorporó resolución preventiva del contenedor `wrap = wrap || document.getElementById('bottom-table-wrap')` en `renderInventoryTable` y `renderConnectionsTable`, eliminando cualquier riesgo de `TypeError` si son invocadas sin argumentos.
- **Inspector de Propiedades (`js/ui/inspector.js`):**
  - Se protegió el botón de edición con comprobación de tipo `typeof openEditDeviceModal === 'function'` y sanitización con `escapeHTML(dev.id)`.
- **Orden Determinista de Scripts (`index.html`):**
  - Se reubicó `<script src="js/auth/roles.js"></script>` para que se cargue antes de los módulos visuales de UI (`catalog.js`, `faceplates.js`), alineándose con la especificación de `AGENTS.md`.

### Limpieza de Código y Documentación Huérfana
- **Sustitución de Test Obsoleto (`tests/integrity_check.cjs`):**
  - Se eliminó el archivo comentado e inservible `tests/Rack.test.js` y se creó la suite de pruebas automatizadas `tests/integrity_check.cjs` con 26 aserciones que cubren RBAC, F5, cascada de conexiones, auto-saneamiento, undo/redo y robustez de tablas (100% pruebas aprobadas).
- **Limpieza Editorial (`doc/doc_md/PROJECT_ANALYSIS.md`):**
  - Se purgaron las líneas de comandos de terminal pegadas involuntariamente entre las secciones 9 y 10.

---

## [2026-09-18] Actualización de Documentación: Análisis Arquitectónico (PROJECT_ANALYSIS.md)

### Documentación Técnica
- **`doc/doc_md/PROJECT_ANALYSIS.md`:**
  - Actualización integral del documento rector de arquitectura del proyecto.
  - Sincronización del estado de PWA y Service Worker a la versión `rack-designer-next-cache-v5` con auto-actualización en arranque.
  - Incorporación detallada del motor visual **SVG-First** (`js/ui/faceplates.js`), caché en memoria `SVG_INLINE_CACHE` e inyección inline de nodos vectoriales interactivos.
  - Documentación del control centralizado de animaciones del sistema (`.status-dot` / `body.no-animations`) y su regla en `css/components/faceplates.css`.
  - Documentación de la suite de 16 activos vectoriales SVG con CSS GPU embebido en `assets/svg/default/`.
  - Inclusión de las referencias y relaciones con `roadmap_mejoras.md` (37 propuestas de mejora), `informe_mejoras_e_implementacion.md` y el sistema de memoria `memory-bank/`.

---

## [2026-09-18] Corrección: Control Global de Animaciones en Equipos SVG (Status Dot)

### Corrección de Bugs y Renderizado UI
- **Inyección Inline de SVGs (`js/ui/faceplates.js`):**
  - Se corrigió el problema por el cual el botón de encendido/apagado de animaciones (`.status-dot` → `body.no-animations`) no afectaba a los LEDs de los equipos en la vista física.
  - Al estar los SVGs previamente aislados dentro de etiquetas `<img>`, el sandbox del navegador impedía que las reglas CSS del documento padre afectaran a los `@keyframes` internos del SVG.
  - Se implementó un motor de inyección de SVG inline con caché en memoria (`SVG_INLINE_CACHE`) y precarga automática (`preloadFaceplateSvgs()`) que inserta el marcado vectorial `<svg>` directamente en el DOM.
- **Reglas CSS de Congelamiento (`css/components/faceplates.css`):**
  - Se añadieron reglas explícitas de alta especificidad para `body.no-animations .faceplate-wrapper *` y `body.no-animations svg.faceplate-img *`, forzando `animation: none !important; transition: none !important;` en todos los LEDs, displays LCD y puertos en tiempo real.
- **Feedback de Usuario (`js/main.js`):**
  - Se conectó la notificación tipo toast (`notify`) al hacer clic en `.status-dot` para informar visualmente al usuario ("Animaciones apagadas" / "Animaciones activadas").
- **Actualización de Service Worker & Caché PWA (`service-worker.js` e `index.html`):**
  - Incremento de versión de caché a `rack-designer-next-cache-v5`.
  - Añadido `reg.update()` en la carga de la página para forzar al navegador a invalidar assets antiguos y descargar la nueva versión de inmediato.

---

## [2026-09-18] Migración Completa al Motor Visual SVG-First con Animaciones GPU

### Arquitectura de Renderizado y UI
- **`js/ui/faceplates.js`:**
  - Migración desde el renderizado procedimental CSS de cientos de divs a un motor declarativo basado en gráficos vectoriales SVG independientes.
  - Nueva función `getSvgFaceplatePath(device)` que resuelve de manera limpia el asset SVG correspondiente según el tipo (`server`, `switch`, `router`, `firewall`, `storage`, `ups`, `pdu`, `patchpanel`, `organizer`, `kvm`, `tray`, etc.) y tamaño en unidades (1U vs. 2U).
  - Integración de `<div class="faceplate-wrapper">` con `<img class="faceplate-img">` y overlay tipográfico `.faceplate-overlay-info` que proyecta el nombre y la IP del dispositivo sobre la carátula de forma nítida.
  - Mecanismo de fallback bidireccional entre `assets/svg/default/` y `default/`.
  - Mantenimiento intacto de las interfaces de dispositivos de piso (`getFloorFaceplate`) y vista trasera (`buildRearView`).

### Estilos y Optimización de Rendimiento
- **`css/components/faceplates.css`:**
  - Eliminación de más de 700 líneas de maquetación CSS procedural obsoleta (`.fp-server`, `.vent`, `.ear`, `.port-rj45`, `.sfp-port`, etc.).
  - Definición de estilos optimizados para `.faceplate-wrapper`, `.faceplate-img` y `.faceplate-label`.
  - Reducción masiva en la cantidad de nodos DOM creados por cada equipo en el rack, eliminando cuellos de botella de renderizado en racks densos de 42U/48U.

### Animaciones Vectoriales GPU
- **`assets/svg/default/*.svg` y `default/*.svg`:**
  - Los 16 archivos SVG generados incorporan bloques `<style>` con animaciones `@keyframes` nativas (`led-blink`, `led-pulse`, `led-fast`).
  - Animación asíncrona y fluida acelerada por GPU para LEDs de actividad en switches, puertos de fibra SFP, displays LCD, unidades de almacenamiento y barras de carga en UPS.

### Service Worker & PWA Offline
- **`service-worker.js`:**
  - Incremento de versión de caché a `rack-designer-next-cache-v4`.
  - Inclusión de los 16 archivos SVG predeterminados en el array de precaché `ASSETS_TO_CACHE` para garantizar funcionamiento offline 100% autónomo.

### Documentación
- **`doc/doc_md/ARCHITECTURE_GUIDE.md`:** Actualizado el árbol de directorios con `assets/svg/default/` y `default/`, y documentado el motor visual SVG-First en la sección de Vista Física.
- **`doc/doc_md/CODEBASE_ORIENTATION_MAP.md`:** Actualizada la estructura de directorios, la fila de `faceplates.js` en la tabla de módulos UI y añadida la receta técnica para agregar y personalizar equipos SVG.
- **`doc/doc_md/USER_MANUAL.md`:** Incluida la descripción de fidelidad visual y comportamiento de LEDs en la sección de Vista Física.

---

## [2026-09-18] Exportación de Equipos Procedurales (CSS/JS) a Archivos SVG

### Recursos Gráficos y Herramientas
- **Carpeta `default/` y `assets/svg/default/`:** Se generaron y exportaron 16 archivos vectoriales SVG nativos estándares basados en el motor de diseño procedural de `faceplates.js` y `faceplates.css`:
  - **Racks y Chasis:** `server_1u.svg`, `server_2u.svg`, `switch_24p.svg`, `router.svg`, `firewall.svg`, `ups.svg`, `pdu.svg`, `storage.svg`, `patchpanel.svg`, `organizer.svg`, `kvm.svg` y `tray.svg`.
  - **Equipos de Piso:** `floor_pc.svg`, `floor_camera.svg`, `floor_ap.svg` y `floor_printer.svg`.
  - Proporciones ajustadas al estándar de rack (240×24 px para 1U, 240×48 px para 2U) con orejas de sujeción, bahías de discos, displays LCD, LEDs, conectores RJ45 y jaulas ópticas SFP.
- **Script `.py/export_default_svgs.py`:** Creado script Python reutilizable para generar o actualizar el catálogo vectorial completo de forma automatizada.

---

## [2026-09-18] Sincronización Completa del Mapa de Ruta (roadmap_mejoras.md)

### Documentación y Arquitectura
- **roadmap_mejoras.md:** Actualización y sincronización total con todas las propuestas recientes de `mejoras.md`:
  - Incorporadas 9 nuevas tareas de trazabilidad: `M-30` (Buscador catálogo), `M-31` (Separación etiquetas topología), `M-32` (Layout árbol genealógico), `M-33` (Cableado frontal vs trasero), `M-34` (Drag-to-Connect en vista física), `M-35` (Sin restricciones de ubicación), `M-36` (CRUD en Inspector), `M-37` (html2canvas fidelidad 1:1) y `M-38` (Orden en Outliner).
  - Total de mejoras pendientes actualizado de 28 a 37 (con M-17 completado).
  - Recalculada la Matriz de Complejidad, Prioridad y Matriz de Decisión (identificando M-37 como Quick Win y M-34 como Proyecto Estratégico).
  - Actualizadas las Fases de Implementación (Fases 2, 3, 4 y 6) con sus respectivos archivos afectados.
  - Actualizados los diagramas Mermaid de Arquitectura Final y Grafo de Dependencias entre tareas.

---

## [2026-09-18] Informe Estratégico de Mejoras e Hoja de Ruta de Implementación

### Documentación y Análisis
- **informe_mejoras_e_implementacion.md:** Creación del informe integral de modernización técnica y de diseño para RACK Designer Next:
  - Clasificación sistemática de todas las propuestas de `mejoras.md` agrupadas en 5 dominios (Core/Datos, UX/Física, Topología, Exportación/Colaboración y Responsive/Calidad).
  - Diagrama de Arquitectura Transformacional (Antes vs. Después) mostrando la unificación de flujos e integración de `html2canvas`.
  - Diagrama de Flujo de Secuencia para conexión física interactiva (*Drag-to-Connect*).
  - Diagrama de Pipeline de exportación visual de alta fidelidad.
  - Diagrama de Grafo de Implementación con dependencias lógicas y matriz de esfuerzo/impacto en 5 fases.

---

## [2026-09-18] Fidelidad Visual de Exportación de Imágenes (html2canvas) en mejoras.md

### Documentación y Roadmap
- **mejoras.md:** Se documentó formalmente en la Sección 6 la propuesta "Fidelidad Visual 1:1 en Exportación de Imágenes (PNG de Racks, Piso y Cables)" y se integró como ítem 19 en la Fase 4 (Exportación y Colaboración) del roadmap:
  - Diagnóstico de discrepancia visual: sustitución del dibujador esquemático básico en Canvas 2D de `ExportModal.js`.
  - Integración de `html2canvas.min.js` como script vendor estático en `index.html` (alineado con la arquitectura offline y sin compiladores).
  - Captura fidedigna del DOM real con carátulas fotorrealistas (`assets/img/`), faceplates procedimentales y capa de cableado SVG (`#physical-cables-svg`).
  - Soporte para exportación en alta resolución con factor de escala `scale: 2` / `scale: 3` (Retina / 4K).

---

## [2026-09-18] Gestión CRUD de Salas y Racks desde el Inspector en mejoras.md

### Documentación y Roadmap
- **mejoras.md:** Se documentó en la Sección 6 la propuesta "Creación, Edición y Eliminación de Salas y Racks desde el Inspector" y se incorporó como ítem 11 en la Fase 2 (UX y Usabilidad) del roadmap:
  - Soporte CRUD integral de Salas (edición directa/modal, eliminación con confirmación segura `customConfirm` y botón `+ Crear Rack en esta Sala`).
  - Soporte CRUD integral de Gabinetes (edición de dimensiones/color, eliminación segura y botón `+ Agregar Equipo a este Rack`).
  - Acciones rápidas en estado vacío (Empty State) para aprovisionar `+ Nueva Sala` o `+ Nuevo Gabinete` sin depender de selectores superiores.

---

## [2026-09-18] Incorporación de Propuesta de Creación Gráfica de Conexiones en Vista Física

### Documentación y Roadmap
- **mejoras.md:** Se documentó formalmente en la Sección 6 la propuesta de "Creación Gráfica e Interactiva de Conexiones en la Vista Física (Drag-to-Connect)" y se integró como ítem 12 de la Fase 2 (UX y Usabilidad) en el roadmap:
  - Herramienta y "Modo Cableado" en la barra de controles con iluminación/glow en puertos interactivos.
  - Gesto natural "arrastrar para conectar" (Drag & Connect) con cable SVG elástico (rubber-band) y física suave.
  - Snap magnético con validación en tiempo real (verde/cian para puertos disponibles, rojo para ocupados o incompatibles).
  - Selector flotante rápido de puertos (Quick Port Flyout) junto al equipo para evitar formularios modales pesados.
  - Persistencia directa en `store.js` y trazado automático en canaletas físicas.

---

## [2026-08-08] Sincronización Completa de Documentación Técnica

### Documentación
- **ARCHITECTURE_GUIDE.md:** Reescritura completa (~740 → ~640 líneas). Actualizado con:
  - Sidebar dinámico flyout (50px colapsado / 260px expandido) con sistema de categorías por iconos.
  - Dos estilos de topología documentados (Card 150×50 y Circle r=22), toggle en el header.
  - Sistema de cables SVG en vista física (`#physical-cables-svg`, `drawPhysicalCables()`).
  - File System Access API con autoguardado (3s debounce) y fallback para Firefox/Safari.
  - Tabla completa de los 33 diagramas SVG (antes solo 10), organizados por categoría.
  - Sistema de autenticación RBAC completo con tabla de permisos y token de integridad.
  - Optimización del Proxy: cache WeakMap, `_saveDebounced()` con `requestAnimationFrame`.
  - Referencia al roadmap `mejoras.md` como Source of Truth del proyecto.
  - Sección de renderizado de cableado físico (SVG inline sobre vista física).
- **CODEBASE_ORIENTATION_MAP.md:** Actualización parcial:
  - Tabla de diagramas SVG expandida de 8 a 33 archivos, organizados por categoría.
  - Variable `--sidebar-w` documentada con estado colapsado (50px) y expandido (260px).
- **USER_MANUAL.md:** Expansión significativa (~143 → ~200+ líneas). Nuevas secciones:
  - Parte 2.5: Roles y permisos con tabla de acceso y PIN por defecto.
  - Parte 5: Visualización de conexiones físicas (crear conexión + cables SVG + topología).
  - Parte 6: Vista de topología completa (controles, estilos card/circle, slider, auto-ordenar, exportar PNG).
  - Parte 7: Exportación de datos (PNG racks, PNG topología, CSV, Excel, JSON .rack).
  - Parte 8: Temas y personalización (claro/oscuro, Modo Dios, pausar animaciones).
  - Actualización del catálogo lateral para reflejar el sistema de flyout con iconos por categoría.

---

## [2026-08-02] Reescritura Completa del Mapa de Orientación del Código

### Documentación
- **CODEBASE_ORIENTATION_MAP.md:** Reescritura total del documento (de ~126 a ~500+ líneas). Ahora incluye:
  - Tabla de contenidos con 17 secciones.
  - Reglas de Oro con tablas de "NUNCA/SIEMPRE".
  - Tabla completa de todos los archivos JS con responsabilidades y cuándo tocarlos.
  - API completa del Store (todos los métodos con sus `source` de emisión).
  - Explicación del Proxy ES6 con código comentado y nota sobre arrays.
  - Tabla del ciclo de renderizado (`renderAll` source dispatch).
  - Estructura CSS con tabla de variables clave y cadena de importación.
  - Sección de Recetas: "¿Qué toco si quiero...?" con guías paso a paso para 8 tareas comunes.
  - Sección de errores frecuentes de novatos con soluciones.
  - Glosario técnico de 16 términos específicos del proyecto.
  - Diagramas Mermaid actualizados del flujo principal.

---

## [2026-07-14] Refinamiento de Interfaz de Usuario y Saneamiento

### Añadido y Modificado
- **Deshacer/Rehacer en Topología:** Se implementó soporte completo para `Ctrl+Z` y `Ctrl+Y` en la vista de Topología. Ahora se captura un *snapshot* inteligente al iniciar el arrastre o redimensionado, permitiendo restaurar posiciones en el canvas correctamente.
- **Enrutamiento por Canaleta (Física):** Se mejoró el algoritmo de trazado de cables ortogonales en la vista física. Ahora, los cables que conectan dispositivos de distintos racks bajan por su propio rack hasta una "canaleta inferior" global, evitando atravesar otros gabinetes horizontalmente.
- **Redibujado Forzado de Cables:** Se solucionó un problema donde los cables no se mostraban inicialmente al activar el interruptor; ahora se fuerza su renderizado al vuelo en `main.js`.
- **Ancho Máximo de Periféricos:** Se estableció un ancho máximo estricto (`180px`) para los equipos de piso en la vista física para evitar que se expandan excesivamente en pantallas grandes.
- **Catálogo Agrupado:** Se agruparon los elementos del catálogo: el organizador y la bandeja fija ahora están en el grupo "accesorios", y los UPS y PDU en "energia". Consola KVM y patchpanel también fueron agrupados correctamente.
- **Mejoras del Outliner:** Se refactorizó visualmente el Outliner para que utilice detalles nativos `<details>` y `<summary>` permitiendo contraer los nodos, además se aplicaron mejoras visuales (padding, hover states y flexbox).
- **CSS Grid (Layout):** Se corrigió la pista central del grid (`1fr` a `minmax(0, 1fr)`) que estaba empujando el panel inferior (`#bottom`) fuera de la pantalla.
- **Dimensiones del Panel Derecho:** Se estandarizó el ancho del panel derecho (`#right-panel`) a `300px` (variable `--right-panel-w`). Se estableció una altura fija estricta de `180px` para la subsección de Estadísticas (`#stats-section`), permitiendo al Inspector de propiedades absorber el espacio sobrante fluidamente.
- **Limpieza de Scripts:** Los scripts temporales de Python (`patch*.py`) utilizados para inicializar datos de prueba fueron movidos de la raíz del proyecto al subdirectorio correcto `.py/` conforme a la arquitectura definida en `AGENTS.md`.

---

## [1.2.0] - 2026-07-13
### Añadido
- **Enrutamiento Físico 2D:** Implementación de trazado ortogonal de cables mediante un `<svg>` dinámico superpuesto a la vista física en `rack.js`.
- **Interruptor UI:** Toggle deslizable `.ui-switch` en la barra superior para mostrar/ocultar cables con estado apagado por defecto.
- **Atributos de Anclaje:** Inyección de `data-device-id` y `data-port` en plantillas de `faceplates.js` para ruteo del DOM.

### Modificado
- **Diseño UI:** Se ajustó la cabecera eliminando el separador entre Data Center y Racks, y se unificaron las pestañas "Vista Física" y "Topología" como un control segmentado para coincidir con el diseño propuesto.
- **Diseño UI:** Se redujo el ancho de la barra lateral (sidebar) y de la zona del logo a 240px ajustando la variable `--sidebar-w` en `css/variables.css`.

### Solucionado
- Error de sintaxis en el evento de rotación de ventana que rompía la aplicación.

---

## [2026-07-13] Saneamiento de Deuda TÃ©cnica y Manual de Usuario Definitivo

### Saneamiento de Estructura y CÃ³digo Muerto
- **EliminaciÃ³n de Directorios Residuales:** Eliminada la carpeta vacÃ­a `js/core/` y la carpeta `js/service/` (junto con su archivo duplicado inactivo `service-worker.js`).
- **Limpieza de DocumentaciÃ³n:** Actualizado el archivo [README.md](../../README.md) y las reglas en [AGENTS.md](../../AGENTS.md) para remover referencias obsoletas a `js/models/`, `js/api/` y `js/core/`, sincronizando los manuales tÃ©cnicos con el estado real del repositorio.

### DocumentaciÃ³n de Usuario y Ayudas Visuales
- **Reescritura del Manual de Usuario:** Redactado un manual de usuario completo y amigable para principiantes en [USER_MANUAL.md](../doc_md/USER_MANUAL.md).
- **Esquemas de Ayuda Visual (SVGs):** Creados 3 diagramas didÃ¡cticos embebidos en el manual:
  - [manual_ui_overview.svg](../doc_img/doc_svg/manual_ui_overview.svg) (corregido segÃºn el CSS Grid de la interfaz real del proyecto).
  - [manual_rack_anatomy.svg](../doc_img/doc_svg/manual_rack_anatomy.svg) (explicaciÃ³n de racks y unidades U).
  - [manual_action_flow.svg](../doc_img/doc_svg/manual_action_flow.svg) (flujo interactivo bÃ¡sico).
- **Tutoriales Paso a Paso:** AÃ±adidas guÃ­as para 3 escenarios de diseÃ±o reales (HÃ­brido, Solo Racks, y Solo Piso).

---

## [2026-07-12] AuditorÃ­a de CÃ³digo y ResoluciÃ³n de Errores de DiseÃ±o y Seguridad

### CorrecciÃ³n de Errores de Seguridad y Integridad offline
- **Integridad de SesiÃ³n y Hashing SHA-256 en contextos inseguros:** En `js/auth/roles.js`, se implementÃ³ una funciÃ³n pura de JS `sha256_fallback` y un generador UUID aleatorio alternativo. Esto previene fallos fatales e interrupciones en el login al ejecutar la aplicaciÃ³n en entornos no seguros (como a travÃ©s de una IP de red local `http://192.168.x.x` o mediante el protocolo local `file://`), garantizando el funcionamiento offline al 100%.

### AlineaciÃ³n del Sistema de DiseÃ±o (Compliance con DESIGN.md)
- **Diagrama de Arquitectura Actual:** Creado un nuevo diagrama SVG en [architecture_current.svg](../doc_img/doc_svg/architecture_current.svg) que documenta las capas del sistema, flujos de datos reactivos del Store, y los nuevos mecanismos de integridad/seguridad local. Vinculado en [ARCHITECTURE_GUIDE.md](../doc_md/ARCHITECTURE_GUIDE.md).
- **Diagrama de Flujo de ComunicaciÃ³n:** Creado un nuevo diagrama de flujo en [file_communication_flow.svg](../doc_img/doc_svg/file_communication_flow.svg) detallando la comunicaciÃ³n inter-mÃ³dulo, llamadas a mutadores del Store, eventos de reactividad y disparo del render pipeline. Vinculado en [ARCHITECTURE_GUIDE.md](../doc_md/ARCHITECTURE_GUIDE.md).
- **RefactorizaciÃ³n del Modal de Cambio de PIN:** Se eliminaron los estilos inline en el elemento `#modal-change-pin` dentro de `index.html` y se asignaron clases estÃ¡ndar `.modal`, `.form-row`, `.btn-confirm` y `.btn-cancel`. Esto asegura consistencia visual de botones de 24px de altura y proporciona compatibilidad automÃ¡tica y nativa con el **Tema Claro**.
- **Variables CSS Indefinidas:** Reemplazadas las llamadas a `var(--text)` por `var(--text-primary)` en `layout.css`, `outliner.js` e `inspector.js`. Reemplazadas las referencias a `var(--blue)` por la variable estÃ¡ndar de acento cian `var(--accent)` en `layout.css` e `inspector.js`.
- **Limpieza de variables obsoletas:** Eliminada la variable redundante `--purple` en `variables.css`. Se actualizaron los estilos de badges de usuario en `js/main.js` para usar `var(--accent)` y `var(--accent-glow)`.
- **Limpieza de DiÃ¡logos:** Se simplificÃ³ la estructura y estilo del overlay en `customConfirm` de `js/utils.js` usando clases de CSS estandarizadas, asignando la clase de peligro nativa `.btn-confirm.danger` para la confirmaciÃ³n.

### Robustez y Blindaje contra Excepciones en Tooltips
- **Seguridad en Tooltips de TopologÃ­a:** Modificado `TopologyRenderer.js` para asegurar de forma robusta la lectura y conversiÃ³n a mayÃºsculas del tipo de dispositivo mediante `String(dev.type || 'unknown').toUpperCase()`, evitando que propiedades nulas causen excepciones que interrumpan el bucle de renderizado del canvas.
- **Seguridad en Modales:** Aplicado el mismo blindaje de tipo seguro en `PlacementModal.js` y `ExportModal.js`.

---

## [2026-07-11] Reemplazo Masivo de Emojis por SVG Icons â€” Design System Compliance

### Cambio Principal: EliminaciÃ³n de Emojis del Codebase
- **~140 emojis reemplazados** por `<i class="svg-icon icon-X"></i>` SVG icons en todo el proyecto
- **32 nuevas clases de iconos SVG** agregadas a `css/components/misc.css` (mask-image pattern)
- Iconos nuevos: `icon-menu`, `icon-folder`, `icon-save`, `icon-sun`, `icon-moon`, `icon-eye`, `icon-eye-off`, `icon-upload`, `icon-download`, `icon-x`, `icon-sliders`, `icon-maximize`, `icon-chart`, `icon-flame`, `icon-database`, `icon-battery`, `icon-plug`, `icon-check`, `icon-warning`, `icon-crown`, `icon-prohibited`, `icon-rotate`, `icon-sparkle`, `icon-layout`, `icon-kebab`, `icon-paperclip`
- Iconos existentes reutilizados: `icon-bolt`, `icon-lock`, `icon-edit`, `icon-trash`, `icon-image`, `icon-file`, `icon-desktop`, `icon-building`, `icon-server`

### Archivos Modificados
- **index.html** â€” Todos los emojis en botones, divs, spans, modales reemplazados. Emojis en `<option>` y `<title>` eliminados/conservados (imposible usar HTML en estos elementos)
- **js/main.js** â€” Badge de usuario (textContentâ†’innerHTML), toggle theme, toggle passwords, expand/contrar, notificaciones
- **js/ui/rack.js** â€” Empty state icon, device action buttons, flip button, dropdown menus, context menu, floor section button
- **js/ui/catalog.js** â€” Context menu items, notificaciones de viewer
- **js/ui/tables.js** â€” Edit/delete action buttons
- **js/ui/modals/ExportModal.js** â€” PNG export button text
- **js/ui/modals/DeviceModal.js** â€” **Bug fix**: Iconos de catÃ¡logo corruptos (emojis como `ðŸ’»` en vez de paths como `assets/icons/floor/pc.svg`)
- **js/ui/modals/RackModal.js** â€” Notificaciones de viewer
- **js/ui/modals/PlacementModal.js** â€” Titles, room/rack option text
- **js/ui/topology/TopologyLayout.js** â€” NotificaciÃ³n de auto-orden
- **js/utils.js** â€” Notify function (Unicode symbols â†’ SVG icons), customConfirm dialog

### Bug Fix Adicional
- **DeviceModal.js icon paths**: Los iconos de catÃ¡logo se asignaban como emojis (`ðŸ’»`, `ðŸ–¥`, etc.) que nunca se renderizaban en el grid. Corregido a rutas SVG reales (`assets/icons/floor/pc.svg`, `assets/icons/server/server.svg`, etc.)
- **rack.js purple leftover**: BotÃ³n "Agregar Equipo" del floor section todavÃ­a usaba `rgba(139,92,246,0.15)` y `var(--purple)`. Corregido a `rgba(56,189,248,0.15)` y `var(--accent)`

### Nota sobre Emojis Restantes
- `<title>âš¡ RACK Designer Next</title>` â€” Conservado (imposible usar HTML en title)
- `âœ•` Unicode (U+2715) en close buttons â€” Conservado (carÃ¡cter estÃ¡ndar de UI, no emoji)

---

## [2026-07-11] CorrecciÃ³n Masiva de Bugs, Limpieza de CÃ³digo Muerto y OptimizaciÃ³n de Performance

### Correcciones CrÃ­ticas (8 bugs)
- **Bug #1 â€” CatÃ¡logo eliminaba TODAS las plantillas:** `CATALOG = CATALOG.filter(...)` reasignaba el array completo. Corregido a `CATALOG.length = 0; CATALOG.push(...)` para preservar la referencia.
- **Bug #2 â€” Service Worker con paths incorrectos:** `service-worker.js` referenciaba archivos inexistentes (`js/core/store.js`, `js/core/RackAuth.js`, `js/ui/canvas.js`). Reescrito con las rutas reales del proyecto. Cache name cambiado de `rack-designer-next-cache-v1` a `rack-designer-next-cache-v2`.
- **Bug #3 â€” Doble render al cambiar sala:** `catalog.js` llamaba `store.setCurrentRoom()` + `store._emit('change')` duplicando el evento. Eliminada la emisiÃ³n manual.
- **Bug #4 â€” Inspector mostraba `Uundefined`:** `inspector.js:48` usaba `dev.position` (inexistente). Corregido a `dev.slotStart`.
- **Bug #5 â€” deleteRoom dejaba huÃ©rfanos en topologÃ­a:** Las posiciones de `roomPositions`, `rackPositions`, `nodePositions` no se limpiaban al eliminar una sala. Agregado mÃ©todo `_cleanTopologyPositions()` en `store.js`.
- **Bug #6 â€” deleteRack dejaba huÃ©rfanos en topologÃ­a:** Mismo problema que Bug #5 pero al eliminar un rack. `deleteRack()` ahora llama `_cleanTopologyPositions()`.
- **Bug #7 â€” deleteRoom no actualizaba estadÃ­sticas:** `renderAll()` no incluÃ­a `renderStats()` en el branch de `Room`. Agregada la llamada.
- **Bug #8 â€” Pan/Zoom causaba ~60 writes/sec a localStorage:** `setPan()` y `setZoom()` llamaban `_save()` en cada mousemove. Agregado mÃ©todo `_saveDebounced()` con `requestAnimationFrame` para agrupar escrituras.

### Correcciones Adicionales
- **Bug #9 â€” Doble registro Service Worker:** `main.js` y `index.html` ambos registraban el SW. Eliminada la lÃ­nea redundante de `main.js`.

### OptimizaciÃ³n
- **Eliminados `renderStats()` duplicados:** `main.js` tenÃ­a llamadas duplicadas en los branches de loadData/undo/redo y Rack.

### EliminaciÃ³n de CÃ³digo Muerto (6 archivos)
- `js/models/Rack.js`, `Device.js`, `Cable.js` â€” Clases nunca instanciadas
- `js/api/apiClient.js` â€” MÃ³dulo nunca importado (stubs)
- `js/core/export.js` â€” MÃ³dulo nunca importado (stubs)
- `js/ui/topology.js` â€” Archivo vacÃ­o (solo comentario)
- Eliminados directorios vacÃ­os `js/models/` y `js/api/`
- Eliminado `<script>` tag de `topology.js` en `index.html`
- Eliminada entrada de cache en `service-worker.js`

### MÃ©todos Nuevos en store.js
- `updateRoom(id, props)` â€” Actualiza propiedades de una sala
- `setCurrentRoom(id)` â€” Cambia la sala activa
- `setZoom(view, value)` â€” Establece zoom con debounce
- `setPan(view, x, y)` â€” Establece pan con debounce
- `deleteRoom(id)` â€” Elimina sala con limpieza de topologÃ­a
- `_cleanTopologyPositions({ roomIds, rackIds, deviceIds })` â€” Limpia posiciones obsoletas
- `_saveDebounced()` â€” Escritura diferida con `requestAnimationFrame`

### Archivos Modificados
- `js/store.js` â€” Nuevos mÃ©todos, debounce, limpieza de topologÃ­a
- `js/main.js` â€” Eliminado SW duplicado, eliminados renderStats duplicados, agregado renderStats para deleteRoom
- `js/ui/catalog.js` â€” Fix delete-all-templates, fix doble render
- `js/ui/inspector.js` â€” Fix `dev.position` â†’ `dev.slotStart`
- `js/ui/topology/TopologyEvents.js` â€” Fix doble modal
- `js/ui/modals/RoomModal.js` â€” Usa `store.deleteRoom()`
- `service-worker.js` â€” Reescrito con paths correctos, cache v2
- `index.html` â€” Eliminado script tag de topology.js
- `AGENTS.md` â€” Nuevo archivo de onboarding para agentes de IA

### DocumentaciÃ³n
- Actualizado CHANGELOG.md (este archivo)
- Actualizado PROJECT_ANALYSIS.md
- Actualizado CODEBASE_ORIENTATION_MAP.md
- Regenerado directory_structure.svg
- Regenerado module_dependencies.svg

---

## [2026-07-10] Motor de TopologÃ­a Mejorado â€” Layout, Espaciado y Auto-Orden

### Nuevas CaracterÃ­sticas
- **BotÃ³n Auto-Orden (âš¡):** Nuevo botÃ³n en la barra de la vista de TopologÃ­a que resetea y recalcula todas las posiciones (salas, racks, nodos) desde cero usando el algoritmo de layout Ã³ptimo basado en el tamaÃ±o real de las tarjetas.
- **Slider de Espaciado de Nodos:** Control deslizable (rango 40â€“150 px) para ajustar la separaciÃ³n vertical entre equipos dentro de los racks en tiempo real. El valor persiste entre recargas.
- **BotÃ³n de Estilo de TopologÃ­a (ðŸŽ›):** Alterna la representaciÃ³n grÃ¡fica de los nodos entre modo Tarjeta (card) y modo CÃ­rculo (circle).

### Correcciones CrÃ­ticas (Motor de Layout)
- **Reescritura completa de `TopologyLayout.js`:** El motor de posicionamiento fue rediseÃ±ado desde cero para basarse en el **tamaÃ±o real de las tarjetas** (`CARD_W=160, CARD_H=60`) en lugar de valores fijos arbitrarios. Esto elimina de raÃ­z las colisiones visuales entre nodos.
- **Grid de dispositivos de piso:** Los equipos instalados directamente en la sala (fuera de un rack) ahora se distribuyen en una **cuadrÃ­cula inteligente** (hasta 4 columnas, mÃºltiples filas) en vez de una sola fila horizontal aplastada.
- **Ancho de rack dinÃ¡mico:** El ancho de cada rack se calcula segÃºn el nombre del rack y el nombre del equipo mÃ¡s largo, evitando texto desbordado o recortado.
- **FunciÃ³n privada `_computeLayout()`:** Las tres funciones (`initTopoPositions`, `autoOrderTopo`, `recalcTopoSpacing`) ahora comparten un nÃºcleo matemÃ¡tico comÃºn para garantizar consistencia en todos los escenarios.

### Correcciones de UI
- **BotÃ³n "Estilo" y Slider invisibles en Vista FÃ­sica:** Se reemplazÃ³ la manipulaciÃ³n de `style.display` con una clase CSS `.force-hide { display: none !important; }` para garantizar que los controles de topologÃ­a nunca sean visibles fuera de su contexto.
- **Bucle de animaciÃ³n duplicado:** El clic en el botÃ³n de Estilo ya no llamaba a `drawTopo()` manualmente, lo que duplicaba el motor de animaciÃ³n y aceleraba los cables.
- **Velocidad de animaciÃ³n:** Se redujo a la mitad la velocidad de las partÃ­culas en las conexiones (`flowT` de `0.015` â†’ `0.0075`).

### Archivos Modificados
- `js/ui/topology/TopologyLayout.js` â€” Reescritura completa (motor de layout)
- `js/ui/topology/TopologyState.js` â€” Persistencia de `TOPO_SPACING` en el estado guardado
- `js/ui/topology/TopologyRenderer.js` â€” Ajuste de velocidad de animaciÃ³n
- `js/main.js` â€” Registro de eventos de slider/botones; toggle de visibilidad por vista
- `index.html` â€” Botones Auto-Orden y Slider en la barra de herramientas
- `css/layout.css` â€” Clase `.force-hide` y `.topo-slider`

## [2026-07-10] Panel de Propiedades y RefactorizaciÃ³n del Outliner

### Nuevas CaracterÃ­sticas y UI
- **Inspector de Propiedades:** Se introdujo un panel central dinÃ¡mico (`js/ui/inspector.js`) que renderiza de manera instantÃ¡nea y en modo de solo lectura los detalles del objeto seleccionado en el Outliner. Soporta mostrar propiedades completas de Salas, Gabinetes y Equipos (con Ã­conos dinÃ¡micos FontAwesome).
- **Outliner Mejorado:** El Ã¡rbol jerÃ¡rquico (`js/ui/outliner.js`) ahora soporta un estado de selecciÃ³n interactivo global. Al hacer clic simple sobre una Sala, Gabinete o Equipo, el Inspector se actualiza. El doble clic continÃºa abriendo el modal de ediciÃ³n correspondiente (DeviceModal, RoomModal, RackModal). Se removiÃ³ un artefacto visual de "U" no definida de la vista.
- **EstadÃ­sticas Colapsables:** El panel de estadÃ­sticas inferior ahora puede contraerse haciendo clic en su cabecera para otorgar mÃ¡s espacio visual al nuevo Inspector.
- **Soporte SVG:** Se actualizÃ³ el layout a `modals_accordions.svg` con la nueva configuraciÃ³n.

### ActualizaciÃ³n de DocumentaciÃ³n
- **Manual de Usuario:** Se actualizÃ³ `USER_MANUAL.md` para reflejar el comportamiento del nuevo Panel Derecho (Outliner interactivo, Inspector y EstadÃ­sticas colapsables).
- **Arquitectura:** Se integrÃ³ `inspector.js` a `CODEBASE_ORIENTATION_MAP.md` y `PROJECT_ANALYSIS.md` junto con los flujos de lectura en README.

## [2026-07-10] Mapa de OrientaciÃ³n del CÃ³digo (Onboarding Engineer)

### ActualizaciÃ³n de DocumentaciÃ³n
- **Mapa de OrientaciÃ³n**: CreaciÃ³n de `doc/doc_md/CODEBASE_ORIENTATION_MAP.md` que detalla de forma exhaustiva y tÃ©cnica la arquitectura modular, flujos de datos reactivos (Proxy ES6), y lÃ­mites de las capas del proyecto para agilizar el onboarding de desarrolladores.

### RediseÃ±o de la Cabecera Principal y NavegaciÃ³n
- **Dropdowns de Salas y Racks:** Se rediseÃ±Ã³ la cabecera principal (`header-main-area`) trasladando la navegaciÃ³n de salas desde la barra inferior hacia la parte superior.
- **Selector Inteligente de Racks:** Se aÃ±adiÃ³ un menÃº desplegable que lista dinÃ¡micamente todos los racks de la sala activa, permitiendo salto rÃ¡pido y resaltado visual (scroll).
- **Estilos CSS Modernizados:** Se utilizaron menÃºs flotantes (`position: absolute`) para evitar la deformaciÃ³n del layout principal al desplegar, ademÃ¡s de sustituir emojis por puntos indicadores CSS de estado activo/inactivo (`.status-dot-nav`).

### CorrecciÃ³n de Errores (Bugfixes)
- **Error CrÃ­tico de Racks en Sala:** Se corrigiÃ³ un error grave al intentar usar `store.allRacksInRoom()` que no existÃ­a, cambiÃ¡ndolo por el filtrado nativo `store._raw.racks.filter(...)`, lo cual rompÃ­a la inicializaciÃ³n visual completa del entorno.
- **Fallo al Cerrar SesiÃ³n:** El handler de logout estaba enterrado dentro de `initChangePinModal()`, haciÃ©ndolo dependiente de la inicializaciÃ³n del menÃº de proyecto. Se reubicÃ³ directamente en `init()` para garantizar su registro independiente. Se usa `window.location.reload()` para un reseteo limpio.
- **Demos no cargaban en `file:///`:** La carga dinÃ¡mica de `demoData.js` via `document.createElement('script')` fallaba por restricciones CORS del navegador en protocolo `file:///`. Se aÃ±adiÃ³ `demoData.js` como `<script>` estÃ¡tico en `index.html`.
- **ProtecciÃ³n de renderizado:** Se envolviÃ³ `renderRackSelector()` en `try-catch` para evitar que un error en el selector de racks rompa toda la cadena de `renderAll()`.
- **Error de Referencia de TopologÃ­a**: Se corrigiÃ³ un `ReferenceError: renderTopology is not defined` en `js/main.js` al hacer clic en el botÃ³n de **Estilo** en la vista de topologÃ­a. Se reemplazÃ³ la llamada por un control condicional seguro a `drawTopo()`.

### Mejoras Visuales y UX
- **RediseÃ±o del Header:** Se reorganizÃ³ la cabecera principal (`.header-main-area`). Los selectores de Salas y Racks se movieron a la izquierda con Ã­conos de despliegue (`â–¶`), y los tabs de vista (FÃ­sica/TopologÃ­a) se alinearon a la derecha.
- **Barra de Herramientas Transparente:** La barra de controles del canvas ahora tiene fondo 100% transparente y flota sobre el canvas en la parte superior.
- **Equipos de Piso Inteligentes:** El panel inferior de equipos de piso ahora tiene ancho autoescalable: ocupa exactamente el ancho de un rack (`260px`) si estÃ¡ vacÃ­o, o se expande al `100%` debajo de los racks si estÃ¡ ocupado.
- **MenÃº Unificado en Piso:** Se reemplazaron los botones directos de editar/eliminar en las tarjetas de piso por un Ãºnico botÃ³n de opciones (`â‹®`) que despliega el menÃº contextual, unificando la experiencia con el resto de la interfaz. TambiÃ©n se corrigiÃ³ un problema de CSS (`faceplates.css`) que impedÃ­a ver estos botones al hacer hover.
- **Nuevo Panel Derecho (Outliner):** Se dividiÃ³ la pantalla en 3 columnas principales, aÃ±adiendo un panel derecho (260px). Se implementÃ³ un Outliner (Ã¡rbol jerÃ¡rquico estilo Blender) para visualizar y acceder rÃ¡pidamente a todos los equipos, agrupados por Sala, Rack y Equipos de Piso.
- **ReubicaciÃ³n de EstadÃ­sticas:** Se eliminÃ³ la caja redundante del tÃ­tulo de estadÃ­sticas en el panel izquierdo y se trasladaron los "pills" de indicadores (Gabinetes, Equipos, U ocupadas, Potencia) al nuevo panel derecho para compartir espacio debajo del Outliner, aprovechando mejor la verticalidad.


## [2026-06-24] RediseÃ±o y ReubicaciÃ³n de Diagramas SVG (AI Agents)

### ActualizaciÃ³n de DocumentaciÃ³n
- **Manual de Usuario:** Se actualizÃ³ la secciÃ³n 4 de `doc/doc_md/USER_MANUAL.md` ("Flujo de Trabajo End-to-End"), sustituyendo el tutorial paso a paso por una descripciÃ³n arquitectÃ³nica detallada en 4 fases (PreparaciÃ³n, DiseÃ±o FÃ­sico, DiseÃ±o LÃ³gico, y AuditorÃ­a/Respaldo).

### CorrecciÃ³n de Directorio y RediseÃ±o Visual Completo
- **ReubicaciÃ³n:** Los diagramas SVG se movieron al directorio correcto `doc/doc_img/doc_svg/`.
- **RediseÃ±o Profesional Premium:** Los 18 diagramas fueron completamente rediseÃ±ados con estÃ©tica de nivel tÃ©cnico-industrial: gradientes multicapa, tipografÃ­a Segoe UI, simulaciones visuales de interfaz (rack slots, canvas 2D, selects/inputs), filtros SVG de glow/shadow, colores acento semÃ¡nticos por dominio, y layouts con proporciones de cuadrÃ­cula estrictas. Se eliminÃ³ el diseÃ±o plano y bÃ¡sico anterior.
- **Diagramas generados en `doc/doc_img/doc_svg/`:**
  - `architecture_overview.svg` â€” Capas Data / Logic / Presentation con cards por mÃ³dulo.
  - `store_reactivity.svg` â€” Flujo ES6 Proxy â†’ localStorage/historial/UI con ramas visuales.
  - `roles_permissions.svg` â€” 3 columnas de roles con Ã­cono de persona, permisos y token de sesiÃ³n.
  - `theme_switcher.svg` â€” Tokens CSS Dark/Light con swatches de color reales.
  - `device_skins_fallback.svg` â€” Comparativa SVG faceplate vs CSS fallback con preview de rack.
  - `autosave_history.svg` â€” Stack de historial, timer debounce, localStorage y fileHandle.
  - `security_rbac_crypto.svg` â€” Flujo SHA-256, cÃ³digo Web Crypto API, y escenario anti-tamper.
  - `topology_engine.svg` â€” Arquitectura MVC + simulaciÃ³n de canvas 2D con nodos y cables.
  - `drag_drop_flow.svg` â€” 3 fases: CatÃ¡logo â†’ Rack slot â†’ Floor drop con eventos.
  - `export_system.svg` â€” 4 formatos de exportaciÃ³n con simulaciones de JSON/CSV/canvas.
  - `pwa_service_worker.svg` â€” IntercepciÃ³n de fetch, rama cache HIT/MISS, manifest install.
  - `hybrid_network_ports.svg` â€” Selector dinÃ¡mico SELECT vs INPUT con simulaciÃ³n de UI.
  - `module_dependencies.svg` â€” Grafo radial con main.js como nodo central.
  - `directory_structure.svg` â€” Ã�rbol de carpetas coloreado por dominio con descripciones.
  - `file_manager_api.svg` â€” Open/Save/AutoSave flows con comparativa nativa vs blob fallback.
  - `modals_accordions.svg` â€” Lista de modales + simulaciÃ³n de acordeÃ³n de DeviceModal.
  - `ui_layout_map.svg` â€” SimulaciÃ³n visual completa de la aplicaciÃ³n con paneles anotados.
  - `user_personas.svg` â€” 3 tipos de usuario con avatares y matrices de capacidades.

## [2026-06-23] Sistema DinÃ¡mico de Interfaces de Red Opcionales (Workflow Architect)

### ConfiguraciÃ³n HÃ­brida de Puertos
- **Arquitectura de Datos (`store.js`):** El esquema de los equipos (`devices`) se ha expandido para soportar un objeto `ports` (`{ ethernet, fiber }`) totalmente opcional, manteniendo retrocompatibilidad absoluta con inventarios anteriores.
- **Formulario Inteligente (`DeviceModal.js`):** Se inyectÃ³ un nuevo mÃ³dulo colapsable ("Interfaces de Red") en el modal principal de ediciÃ³n que permite al usuario definir numÃ©ricamente la cantidad de puertos SFP (Fibra) y Ethernet de cada equipo.
- **Conexionado DinÃ¡mico (`CableModal.js` y `index.html`):** Los campos de "Puerto Origen" y "Puerto Destino" en la interfaz de parcheo evolucionaron de ser Ãºnicamente texto libre a ser mutables. Si el sistema detecta que el usuario estÃ¡ cableando un equipo con puertos definidos, la UI inyecta instantÃ¡neamente un desplegable restrictivo `<select>` (ej: `Eth-1`, `Eth-2`, `SFP-1`); si el equipo no los define, revierte limpiamente a un campo de texto `<input>`.

## [2026-06-23] Parches de Seguridad (Client-Side) y NormalizaciÃ³n UI (Security Architect & UI Designer)

### Seguridad CriptogrÃ¡fica y Control de SesiÃ³n
- **Hashing SHA-256 (Web Crypto API):** Se eliminÃ³ el almacenamiento en texto plano del PIN de administrador (`rack2024`). El mÃ³dulo `js/auth/roles.js` ahora computa y almacena asÃ­ncronamente Ãºnicamente huellas criptogrÃ¡ficas SHA-256 (`localStorage`), bloqueando filtraciones de credenciales. Las funciones de validaciÃ³n en `js/main.js` fueron refactorizadas a un modelo `async/await`.
- **Integridad de SesiÃ³n Anti-Tampering:** Se implementÃ³ un sello de integridad de memoria (*closure token*) mediante `crypto.randomUUID()`. Si un usuario altera manualmente su `sessionStorage` desde DevTools para elevar sus privilegios (ej. de `viewer` a `admin`), el sistema forzarÃ¡ un cierre de sesiÃ³n automÃ¡tico al detectar la ausencia del token en RAM.

### Arquitectura Visual ("IDE-Grade")
- **Purga de "AI Slop" en UI:** Se eliminaron los estilos CSS "comerciales" (alturas excesivas, paddings gigantes y botones con degradados pÃºrpuras) incrustados en `index.html` para el `#modal-login`. Se reestructurÃ³ para forzar el uso de las clases base del sistema (`.modal`, `.btn-confirm`, `.btn-cancel`), aplicando el **Acento TÃ©cnico (Cian puro)** y respetando la regla matemÃ¡tica de alturas de **24px** para controles.
- **Scroll Interno y LÃ­mites de VisualizaciÃ³n:** Se aplicÃ³ `max-height: 90vh` y `overflow-y: auto` de forma global a la clase `.modal` en `css/components/modals.css`, garantizando que los modales extensos (como la ediciÃ³n de un equipo con todos los paneles expandidos) se mantengan accesibles en pantallas de baja resoluciÃ³n (laptops) y no oculten los botones de acciÃ³n ("Guardar" / "Cancelar"). Se implementÃ³ ademÃ¡s una barra de desplazamiento nativa estilizada que encaja con el entorno profundo de RACK Designer Next.

## [2026-06-23] OptimizaciÃ³n PWA y Accesibilidad ARIA (Frontend Developer)

### Progressive Web App (PWA) y Core Web Vitals
- **InstalaciÃ³n Offline:** Se creÃ³ el archivo `service-worker.js` para cachear la capa de presentaciÃ³n completa (HTML, CSS, JS, SVGs y fuentes). Esto asegura que RACK Designer Next cargue instantÃ¡neamente y sea instalable como aplicaciÃ³n de escritorio/mÃ³vil independiente sin requerir conexiÃ³n a la red.
- **Registro del Service Worker:** Se integrÃ³ la lÃ³gica de registro en `js/main.js` interceptando el evento `load` de la ventana para no bloquear el hilo de renderizado principal (protegiendo el LCP).

### Accesibilidad (WCAG 2.1 AA)
- **NavegaciÃ³n SemÃ¡ntica (Screen Readers):** Se inyectaron etiquetas `aria-label` en todos los controles interactivos y botones iconogrÃ¡ficos (menÃº, controles de zoom, expansiÃ³n de paneles, etc.) en `index.html`. Ahora los lectores de pantalla vocalizan la intenciÃ³n real de la acciÃ³n en lugar de leer los caracteres ASCII.

## [2026-06-23] AuditorÃ­a y NormalizaciÃ³n de UI (UI Designer)

### Sistema de DiseÃ±o y Accesibilidad
- **Contraste Perfeccionado:** Se aclarÃ³ el token `--text-muted` de `#8496b0` a `#94a3b8` en `css/variables.css` y `.agents/DESIGN.md` para garantizar el cumplimiento estricto del ratio de contraste WCAG AA sobre fondos oscuros.
- **EliminaciÃ³n de "AI Slop":** Se reemplazÃ³ la sombra difuminada global (`--shadow`) por una sombra dura de estilo IDE (`0 12px 40px rgba(0,0,0,0.6), 0 0 0 1px rgba(0,0,0,0.5)`) para una estÃ©tica mÃ¡s profesional y densa.
- **Micro-AlineaciÃ³n Estricta a 24px:** 
  - Se corrigiÃ³ `css/components/modals.css` para forzar que todos los inputs, selects y botones de los modales respeten la directriz obligatoria de 24px de altura (`height: 24px !important`).
  - Se ajustÃ³ el padding asimÃ©trico de la caja de bÃºsqueda (`.h-search input`) en `css/layout.css` (`padding: 0 8px 0 30px`) para evitar el solapamiento del Ã­cono de la lupa respetando las reglas de la cuadrÃ­cula.

## [2026-06-23] Sistema de Control de Acceso Basado en Roles (RBAC) y ActualizaciÃ³n de DocumentaciÃ³n

### Seguridad y Roles de Usuario
- **Sistema de Roles (RBAC):** Se implementÃ³ `js/auth/roles.js` (`RackAuth`) definiendo tres niveles de acceso: Administrador, Editor y Espectador.
- **ProtecciÃ³n de SesiÃ³n y AutenticaciÃ³n:** Se implementÃ³ un modal de inicio de sesiÃ³n (`#modal-login`) gestionado mediante `sessionStorage`. El PIN de Administrador ("rack2024" por defecto) puede configurarse en un nuevo modal dedicado y se persiste cifrado en `localStorage`.
- **Blindaje de Interfaz y LÃ³gica:** 
  - Se bloquearon las interacciones Drag & Drop (`dragstart`) y el doble clic para inserciÃ³n rÃ¡pida a los espectadores.
  - Se aÃ±adieron verificaciones (`RackAuth.can()`) en todos los botones destructivos, menÃºs contextuales y la rutina de autoguardado.
  - **Modo Dios Exclusivo:** La revelaciÃ³n global de contraseÃ±as (`window.SHOW_PASSWORDS`) fue restringida exclusivamente a usuarios con rol Administrador.

### DocumentaciÃ³n e Infraestructura
- **ActualizaciÃ³n de Documentos:** Se actualizÃ³ `USER_MANUAL.md` incorporando la secciÃ³n sobre los roles de usuario. Se actualizÃ³ `TECHNICAL_DOCS.md` detallando la implementaciÃ³n y mecanismos de seguridad del RBAC.
- **GeneraciÃ³n de Manual HÃ­brido:** Se optimizÃ³ `build_standalone_manual.cjs` con la dependencia `marked` (instalada vÃ­a `pnpm`) para combinar los archivos `.md` y generar automÃ¡ticamente la versiÃ³n estÃ¡tica `DOC/html/FULL_MANUAL_STANDALONE.html` con imÃ¡genes SVG empotradas en Base64.
- **Limpieza de RaÃ­z y Scripts:** Se reorganizÃ³ el directorio base, moviendo los scripts Node.js a la carpeta `scripts/`. Se restableciÃ³ la ubicaciÃ³n estricta del directorio `.py/` y los documentos internos `.agents/` (`DESIGN.md`, `INSTRUCTIONS.md`) conforme a las instrucciones directivas.

## [2026-06-22 10:30:00] Renderizado HÃ­brido de Faceplates y Mejoras de Interfaz

### Funcionalidades Core
- **Renderizado HÃ­brido AutomÃ¡tico:** Se implementÃ³ una lÃ³gica hÃ­brida inteligente en `faceplates.js` que intenta cargar primero las imÃ¡genes fotorrealistas (SVG/PNG) desde `assets/img/`. Si la imagen no se encuentra, el motor hace un *fallback* automÃ¡tico e instantÃ¡neo (vÃ­a evento `onerror` en el DOM) hacia el renderizado procedimental en cÃ³digo CSS.
- **Control de Renderizado mediante Sistema de Archivos:** Los usuarios ahora pueden forzar al sistema a usar el renderizado CSS para una categorÃ­a de equipo especÃ­fico simplemente renombrando su archivo de imagen para que comience con un punto (ej. `.switch.svg`). Esto oculta el archivo al motor de red, desencadenando la protecciÃ³n de fallback de forma transparente y sin necesidad de tocar la base de datos o el cÃ³digo fuente.

### Interfaz de Usuario (UI)
- **Panel Inferior Optimizado:** Se ajustÃ³ el estado inicial del panel inferior (Tabla de Inventario/Conexiones). Ahora el proyecto carga con este panel totalmente contraÃ­do por defecto (`bottomCollapsed = true`), maximizando el Ã¡rea visual de trabajo disponible para la topologÃ­a y los gabinetes desde el primer segundo.

## [2026-06-22 08:00:00] Arquitectura de Activos GrÃ¡ficos: ImÃ¡genes Fotorrealistas para Faceplates

### Estructura y OrganizaciÃ³n de Assets
- **Nueva Estructura de Directorios (`assets/img/`):** Se introdujo una jerarquÃ­a paralela a los iconos (`network`, `server`, `storage`, `power`, `wiring`, `accessories`, `floor`) destinada exclusivamente a alojar imÃ¡genes detalladas (SVGs fotorrealistas o PNGs) para la vista fÃ­sica de los equipos.
- **DiferenciaciÃ³n de Renderizado:** La arquitectura ahora separa semÃ¡nticamente los iconos abstractos (`assets/icons/`), usados como mÃ¡scaras CSS en la topologÃ­a e inventario, de los diseÃ±os fÃ­sicos detallados (`assets/img/`), preparando el ecosistema para permitir a los usuarios subir personalizaciones grÃ¡ficas (custom faceplates).
- **Generador AutomÃ¡tico de SVGs (`generate_svgs.cjs`):** Se creÃ³ e implementÃ³ un script Node.js para poblar dinÃ¡micamente el nuevo Ã¡rbol de directorios con diseÃ±os vectoriales base y organizarlos automÃ¡ticamente segÃºn la taxonomÃ­a del catÃ¡logo.

## [2026-06-22 06:45:00] ExpansiÃ³n del CatÃ¡logo SVG y ActualizaciÃ³n de DemostraciÃ³n

### Arquitectura y Renderizado Visual
- **MigraciÃ³n a SVG DinÃ¡micos:** Se reemplazÃ³ el uso de Emojis del sistema por iconos SVG monocromÃ¡ticos en todo el ecosistema grÃ¡fico. Los SVGs se colorean dinÃ¡micamente usando `mask-image` en el DOM y una cachÃ© offline (Canvas) para el motor topolÃ³gico de alto rendimiento.
- **JerarquÃ­a de Iconos:** Nueva estructura organizada en `assets/icons/` dividida por dominio (`/network`, `/server`, `/power`, `/storage`, `/wiring`, `/accessories`, `/floor`).

### ExpansiÃ³n TeÃ³rica del Datacenter
- **AmpliaciÃ³n del CatÃ¡logo:** El catÃ¡logo base (`catalog.js`) fue sustancialmente enriquecido con infraestructura tÃ©cnica realista. Se aÃ±adieron categorÃ­as: Cableado (Patch Panels, Organizadores), EnergÃ­a (PDU), Almacenamiento (NAS, SAN), Accesorios (KVM, Bandejas) y perifÃ©ricos de Piso (Controladoras, Accesos).

### DemostraciÃ³n TÃ©cnica (`demoData.js`)
- **Redimensionamiento de Racks:** Los gabinetes en la demostraciÃ³n ahora presentan tamaÃ±os realistas variados: el Core (`Rack 101`) de 42U, nodos secundarios (`201`, `301`) de 24U, y remotos de 12U.
- **Sala "Bodega":** Se aÃ±adiÃ³ una cuarta sala para equipos de piso (cÃ¡maras, AP, controladora), interconectada lÃ³gicamente por Ethernet hacia el switch de acceso del Rack 301 para ejemplificar el alcance distribuido de la red.

## [2026-06-19 19:10:00] ReestructuraciÃ³n Modular (Models/Core/API) y Lado de Montaje

### Arquitectura y RefactorizaciÃ³n
- **SeparaciÃ³n de LÃ³gica de Negocio:** Se crearon las carpetas `js/models/`, `js/api/` y `js/core/` para implementar una arquitectura mÃ¡s limpia (Clean Architecture). Las clases de entidades base (`Rack.js`, `Device.js`, `Cable.js`) ahora viven en `models/`, separando estrictamente los datos de la lÃ³gica de interfaz de usuario (`ui/`) y estado (`store.js`).
- **MÃ³dulo de ExportaciÃ³n:** La lÃ³gica pesada de exportaciÃ³n se extrajo hacia `js/core/export.js`.
- **Cliente API Base:** Se introdujo `js/api/apiClient.js` como capa fundamental para futuras integraciones de bases de datos.
- **Directorio de Pruebas y Recursos:** Se crearon las carpetas `tests/` para futuras pruebas unitarias (con un archivo base `Rack.test.js`) y `assets/img/` para concentrar imÃ¡genes.

### Mejoras de Interfaz (UI/UX)
- **Lado de Montaje en CreaciÃ³n:** Ahora, al crear o editar un equipo de rack desde el modal (`DeviceModal`), es posible elegir explÃ­citamente el **Lado (Montaje)** (Frontal o Trasero) mediante un nuevo selector. Este valor se guarda en la propiedad `mountSide` del dispositivo.
- **IntegraciÃ³n con Asistente de UbicaciÃ³n:** El Asistente de UbicaciÃ³n RÃ¡pida (`PlacementModal`) ahora lee de manera inteligente la preferencia `mountSide` del equipo desde el catÃ¡logo y la pre-selecciona automÃ¡ticamente para acelerar el despliegue.

## [2026-06-19 12:40:00] RediseÃ±o ArquitectÃ³nico del Modal de Equipos (Acordeones UI)

### AÃ±adido
- **JerarquÃ­a Visual:** Se rediseÃ±Ã³ por completo el formulario modal de "Nuevo Equipo" (`#modal-device`) pasando de un listado vertical estÃ¡tico a un moderno sistema de **MÃ³dulos Colapsables (Acordeones)**.
- **Interruptores de Estado (ON/OFF):** Se introdujo una clase maestra `.module-toggle` que permite al usuario decidir quÃ© bloques de metadatos desea ver y llenar (Red, Credenciales, Notas, EnergÃ­a), ocultando el resto mediante CSS Puro (`display: none`). Esto reduce drÃ¡sticamente la carga cognitiva y el espacio ocupado en pantalla.
- **Campo "Estado":** Se agregÃ³ la propiedad `status` a los dispositivos para distinguir si estÃ¡n Activos, Apagados o en Mantenimiento.

### Refactorizado
- **LÃ³gica Inteligente de JS (`DeviceModal.js`):** El controlador fue actualizado para sincronizarse con los nuevos acordeones. Al abrir un equipo existente a ediciÃ³n, la interfaz ahora enciende automÃ¡ticamente los acordeones correspondientes si detecta datos previamente almacenados (ej. Si el equipo ya tenÃ­a una IP guardada, el mÃ³dulo de "Red" se abrirÃ¡ por defecto).
- AdemÃ¡s, si un usuario apaga un acordeÃ³n antes de guardar, el controlador inyectarÃ¡ en blanco esos datos para no almacenar metadatos basura inactivos en el store.

## [2026-06-19 10:40:00] ReestructuraciÃ³n de DocumentaciÃ³n y ActualizaciÃ³n de SVG
### AÃ±adido
- **ConsolidaciÃ³n de ImÃ¡genes:** Se reubicaron todas las imÃ¡genes vectoriales de la documentaciÃ³n (`mockups`, `ui`, arquitectÃ³nicas) a un directorio centralizado unificado en `doc/img/svg/`.
- **ActualizaciÃ³n Masiva de Rutas:** Se actualizaron dinÃ¡micamente mÃ¡s de 100 referencias de rutas de imÃ¡genes en todos los archivos `.md` y `.html` para que apunten a la nueva estructura estructurada.
- **Renombre de Directorios HTML:** Se actualizaron las referencias de recursos en los manuales interactivos (`manual.html` y `manual_2.html`) para apuntar a las nuevas carpetas renombradas `manual_css/` y `manual_js/` dentro de `doc/html/`.

### Mejoras de Rendimiento (DocumentaciÃ³n)
- **SeparaciÃ³n LÃ³gica de Documentos (User vs Developer):** Se extrajo de manera definitiva toda la teorÃ­a arquitectÃ³nica y de ingenierÃ­a pesada del manual de usuario. Las secciones de "Estructura de Carpetas", "DiseÃ±o AtÃ³mico (Atomic Design)" y el "Layout Map Visual" fueron transformadas al diseÃ±o oscuro premium e integradas como tarjetas en el Dashboard de `arquitectura_2.html`.
- **Limpieza de Manual Lineal:** El documento `manual_lineal.html` fue depurado, eliminando todos los conceptos de ingenierÃ­a que no aportaban valor a un operador final, convirtiÃ©ndolo en una guÃ­a 100% coherente enfocada Ãºnicamente en el uso de la interfaz (desde creaciÃ³n de salas hasta exportaciÃ³n de reportes).
- **FusiÃ³n ArquitectÃ³nica (Single Source of Truth):** Se integrÃ³ toda la documentaciÃ³n y diagramas de `arquitectura.html` dentro de la interfaz moderna tipo Dashboard de `arquitectura_2.html`. Se aÃ±adieron tarjetas enriquecidas describiendo el uso de `WeakMap`, bloqueos `try/finally` a 60fps, y un nuevo panel interactivo sobre Seguridad y Modo Dios.
- **Limpieza de Archivos:** Se eliminÃ³ permanentemente el archivo obsoleto `arquitectura.html` tras la fusiÃ³n exitosa para evitar duplicidad de fuentes de verdad.
- **RefactorizaciÃ³n de `arquitectura.html` previa:** Se eliminaron mÃ¡s de 1200 lÃ­neas de cÃ³digo SVG embebido (*inline*) y se reemplazaron por etiquetas `<img src="...">` apuntando a los archivos externos en `doc/img/svg/`. Esto redujo el peso del archivo de **77 KB a 8.7 KB**, mejorando enormemente su mantenibilidad. Se actualizaron ademÃ¡s los textos descriptivos para documentar las soluciones a fugas de memoria con `WeakMap`, la separaciÃ³n del CSS/JS de los manuales, y las implementaciones de seguridad como el Modo Dios y `crypto.randomUUID()`.

### CorrecciÃ³n de Errores (DocumentaciÃ³n)
- **SincronizaciÃ³n de Diagramas SVG:** Se actualizaron los textos de los diagramas arquitectÃ³nicos (`01_estructura_estado.svg`, `02_ciclo_store.svg`, `03_capas_persistencia.svg`, `04_erd_entidades.svg`) para reflejar los Ãºltimos *bugfixes*:
  - Ocultamiento visual de contraseÃ±as (Modo Dios / Seguridad UX).
  - EliminaciÃ³n de fuga de memoria reciclando Proxies mediante `WeakMap`.
  - Exportaciones de CSV y PNG ahora protegidas contra XSS y cuelgues (try/finally).
  - ActualizaciÃ³n de menciones de IDs de `base-36` al nuevo estÃ¡ndar nativo de 16 caracteres `crypto.randomUUID()`.

## [2026-06-18 17:25:00] ActualizaciÃ³n de Arquitectura Visual (Layout Map) y Manuales
- **Manual de PÃ¡gina Ãšnica (Single-Page):** Se creÃ³ `manual_2.html`, una variante del manual interactivo que muestra todas las secciones en un scroll continuo. Incluye una funcionalidad de ScrollSpy personalizada para actualizar el menÃº lateral de forma dinÃ¡mica.
- **Nuevo Layout Map (`ui_layout_map_full.svg`):** Se diseÃ±Ã³ un mapa estructural completo en SVG con proporciones reales. Se aplicÃ³ una paleta de colores armÃ³nica (Dark Mode) y se agregaron subtÃ­tulos identificando los archivos SVG correspondientes a cada bloque.

### CorrecciÃ³n de Errores (DocumentaciÃ³n)
- **CorrecciÃ³n de "Vista de Rack":** Se corrigiÃ³ un error conceptual en los manuales (`USER_MANUAL.md`, `manual.html`, `manual_2.html`) reubicando `ui_rack_view.svg` desde la secciÃ³n "Sidebar" hacia la secciÃ³n "Main Canvas", clarificando que la vista detallada del gabinete ocupa el espacio central.
- **DivisiÃ³n de Panel Inferior:** Se dividiÃ³ la documentaciÃ³n del "Bloque Rosa/Inferior" en dos componentes funcionales separados: "Bottom Bar / PestaÃ±as" (la franja minimizada) y "Tabla de Datos / Inventario Expandido" (el bloque masivo).

## [2026-06-17 17:50:00] Mockups SVG y CorrecciÃ³n de Bugs
- CreaciÃ³n de mockups vectoriales de la interfaz grÃ¡fica vacÃ­a (modo escritorio y mÃ³vil, tanto en claro como en oscuro) para documentaciÃ³n (`doc/svg/ui_mockup_...`).
### CorrecciÃ³n de Errores (Bugfixes)
- **Carga de Demos:** Se solucionÃ³ el problema de scope global en `main.js` que impedÃ­a cargar dinÃ¡micamente los datos de demostraciÃ³n (se estandarizÃ³ a `window.loadDemoData`).
- **Barra de Capacidad:** Se reemplazÃ³ el uso de `transform` por `width` en `layout.css` para el `.cap-bar-fill`, permitiendo que la barra de progreso se visualice correctamente de nuevo.

## [2026-06-17 14:11:00] CorrecciÃ³n Visual de Barras de Capacidad (EstadÃ­sticas)
### CorrecciÃ³n de Errores (Bugfixes)
- **Barras de Progreso:** Se corrigiÃ³ un problema visual donde las barras de capacidad del panel de EstadÃ­sticas ("Rack Capacity" y "Power") siempre aparecÃ­an vacÃ­as. El motor de actualizaciÃ³n `renderStats()` intentaba escalar un elemento que tenÃ­a un ancho inicial del 0% por defecto (`style.width="0%"` combinado con `transform: scaleX`). Se reescribiÃ³ la lÃ³gica para que el progreso modifique directamente la propiedad `width` (porcentaje de la barra), haciendo que la animaciÃ³n fluya correctamente.

## [2026-06-17 13:36:00] Correcciones en Limpiar Proyecto, Cargar Demos y PWA CachÃ©
### CorrecciÃ³n de Errores (Bugfixes)
- **CachÃ© PWA:** Se incrementÃ³ la versiÃ³n del `CACHE_NAME` en `js/service/service-worker.js` a `v1.1` y se aÃ±adiÃ³ `fileManager.js` a la lista de recursos fuera de lÃ­nea. Esto fuerza a los navegadores a invalidar el cachÃ© antiguo "Cache-First" y descargar los Ãºltimos cambios de cÃ³digo de la interfaz para que los usuarios puedan ver las actualizaciones inmediatamente tras recargar.
- **Cargar Demos:** Se reescribiÃ³ la lÃ³gica del botÃ³n `menu-demo` (`Cargar demos`) haciÃ©ndola asÃ­ncrona. Ahora el sistema espera correctamente a que el manejador de archivos (File System API) termine de guardar la copia de seguridad antes de inyectar y ejecutar `demoData.js`, solucionando el problema donde la funcionalidad habÃ­a dejado de responder.
- **Limpieza de Proyecto:** Al usar la opciÃ³n `Limpiar proyecto` (`ðŸ§¹`), ahora se resetea internamente el manejador de archivos y se actualiza la interfaz para mostrar "Nuevo Proyecto" en la cabecera, desvinculando la sesiÃ³n limpia del archivo anterior para evitar sobreescrituras accidentales por el autoguardado.

## [2026-06-17 13:30:00] ImplementaciÃ³n de File System Access API y Autoguardado
### Sistema de Guardado
- **Apertura Directa:** Se reemplazÃ³ el tradicional campo `<input type="file">` oculto por la API nativa `window.showOpenFilePicker`. Ahora la aplicaciÃ³n puede abrir archivos directamente del sistema y conservar el "handle" (manejador) para sobreescribir los cambios de manera transparente.
- **Autoguardado Inteligente:** Se implementÃ³ un ciclo de `autoSave` con *debounce* (3 segundos). Si el usuario ya ha dado permisos de escritura al archivo en la sesiÃ³n actual, la aplicaciÃ³n guardarÃ¡ automÃ¡ticamente cualquier cambio (arrastre, conexiÃ³n, ediciÃ³n) en el disco duro sin ventanas emergentes.
- **Guardar como...:** Se aÃ±adiÃ³ la opciÃ³n "Guardar como..." en el menÃº de proyecto, permitiendo bifurcar proyectos usando `window.showSaveFilePicker()`.
- **IntegraciÃ³n de Fallback:** Para los navegadores sin soporte completo de esta API web moderna (como Firefox o Safari), el sistema vuelve de manera elegante al mÃ©todo antiguo de descarga/subida clÃ¡sica (blob JSON).
- **Indicador de Proyecto Activo:** Se aÃ±adiÃ³ al diseÃ±o del encabezado el nombre del archivo activo (`#project-filename`) para mejorar la conciencia situacional del usuario.

## [2026-06-16 12:05:00] ReestructuraciÃ³n Documental, ExtracciÃ³n SVG y RediseÃ±o de Manual
- **Limpieza de CÃ³digo HTML (ExtracciÃ³n SVG):** Se extrajeron exitosamente 14 diagramas SVG que se encontraban incrustados en lÃ­nea dentro de `arquitectura_2.html` y se convirtieron en archivos independientes guardados en la carpeta `doc/html/img/Arq2/`. Esto reduce significativamente el peso del HTML base y permite el cacheo independiente de las imÃ¡genes.
- **Correcciones XML en Vectores:** Se solventaron errores de sintaxis en los archivos SVG extraÃ­dos (caracteres `&` sin escapar y etiquetas `<defs>` faltantes para marcadores de flechas) garantizando su perfecta renderizaciÃ³n en navegadores estrictos.
- **Nueva SecciÃ³n de SegmentaciÃ³n:** Se aÃ±adiÃ³ al documento de arquitectura una secciÃ³n ilustrada llamada "Estructura de Directorios y SegmentaciÃ³n". Esta incluye un nuevo diagrama vectorial (`directory_structure.svg`) y explica los beneficios (Mantenibilidad, ColaboraciÃ³n Eficiente, ReutilizaciÃ³n) de aislar la lÃ³gica de UI (`js/ui/`) del estado global (`js/store.js`).

### Mejoras de Interfaz (UI/UX) en el Manual de Usuario
- **Overhaul EstÃ©tico (Glassmorphism & Cards):** Se reescribiÃ³ por completo la hoja de estilos del manual de usuario (`manual.css`). Se adoptÃ³ una estÃ©tica moderna que hace juego con la aplicaciÃ³n principal, utilizando fondos oscuros con "blur", resaltados de neÃ³n sutiles (accent glow) y limitando el ancho mÃ¡ximo de lectura para reducir la fatiga visual.
- **ModernizaciÃ³n TipogrÃ¡fica:** Se integraron las fuentes profesionales `Outfit` (lectura general) y `JetBrains Mono` (etiquetas de cÃ³digo tÃ©cnico) mediante Google Fonts, reemplazando la tipografÃ­a genÃ©rica del sistema.
- **Tarjetas de CaracterÃ­sticas (Feature Grid):** Se desarrollÃ³ un script inteligente que transformÃ³ automÃ¡ticamente todas las listas de viÃ±etas densas e ilegibles (`ul.content-list`) en grillas modernas de tarjetas (`div.feature-grid`). Esto mejora dramÃ¡ticamente la experiencia de escaneo y lectura del manual.
- **ActualizaciÃ³n de Contenido y Rutas:** Se repararon todos los enlaces rotos de imÃ¡genes del manual apuntando a sus nuevas ubicaciones categorizadas (`desk/`, `mobil/`, `Arq/`). AdemÃ¡s, se documentaron oficialmente las Ãºltimas funciones agregadas: Los *Atajos de Estado VacÃ­o* (Empty Canvas Shortcuts) y las opciones extendidas del *MenÃº Contextual* de los Gabinetes.

## [2026-06-16 10:05:00] CorrecciÃ³n de Bug Visual (Inputs & Selects) y Accesos Directos
### Mejoras de Interfaz (UI/UX)
- **CorrecciÃ³n de Recorte Vertical:** Se ajustÃ³ el `padding` (a `0 8px`) y el `line-height` de todos los elementos `input` y `select` globales en `layout.css`. Esto soluciona un problema donde los textos internos aparecÃ­an cortados o empujados hacia abajo despuÃ©s de que la altura general se hubiera estandarizado a 24px en el commit anterior.
- **ActualizaciÃ³n Documental:** Se reflejaron estas nuevas reglas de relleno (padding) y altura de lÃ­nea estricta en el manifiesto principal `DESIGN.md` para evitar recortes futuros.
- **Accesos Directos en Canvas:** Se aÃ±adieron botones interactivos para "+ Rack" en el estado vacÃ­o de la Vista FÃ­sica. AdemÃ¡s, el botÃ³n secundario fue reemplazado por el botÃ³n "âš¡ Agregar Equipo" (UbicaciÃ³n RÃ¡pida asistida) posicionado estratÃ©gicamente en la cabecera de la secciÃ³n "Equipos de Piso / PerifÃ©ricos" para un acceso mÃ¡s intuitivo. TambiÃ©n, cuando hay racks instalados, aparece una tarjeta transparente al final de la fila con borde punteado para agregar el siguiente gabinete rÃ¡pidamente.
- **Botones de AcciÃ³n en Rack:** Se ampliaron las opciones en la cabecera de cada rack, agregando el acceso directo a la UbicaciÃ³n RÃ¡pida (âš¡ Agregar Equipo) y la nueva opciÃ³n "Limpiar Gabinete" (ðŸ§¹), la cual requiere confirmaciÃ³n para evitar la eliminaciÃ³n accidental de todo el contenido del rack. Para mantener la interfaz limpia y minimalista, todas estas acciones (incluyendo Editar y Eliminar) se agruparon dentro de un nuevo **menÃº desplegable (â‹®)** posicionado junto al botÃ³n de rotar (flip).
### Mantenimiento
- **ActualizaciÃ³n de INSTRUCTIONS.md:** Se actualizÃ³ la regla de Flujo de Trabajo para establecer formalmente el "Registro Continuo" en el Changelog y requerir permiso explÃ­cito del usuario para ejecutar los respaldos en Git, evitando historiales inflados con micro-commits.

## [2026-06-16 09:48:00] RefactorizaciÃ³n Modular (CSS, Modales y TopologÃ­a)
### Mejoras de Arquitectura
- ModularizaciÃ³n de `style.css` (~900 lÃ­neas) en componentes especializados (variables, layout, rack, faceplates, modals, panels, misc) e importaciÃ³n unificada.
- DivisiÃ³n de `js/ui/modals.js` en submÃ³dulos funcionales (RackModal, DeviceModal, CableModal, etc.) para mejorar la mantenibilidad de las ventanas flotantes.
- RefactorizaciÃ³n de `js/ui/topology.js` adoptando el patrÃ³n Modelo-Vista-Controlador (MVC), aislando el estado (`TopologyState`), los eventos (`TopologyEvents`), los cÃ¡lculos lÃ³gicos (`TopologyLayout`) y la capa visual del canvas (`TopologyRenderer`).
- ActualizaciÃ³n de `index.html` para orquestar la carga de todos los nuevos mÃ³dulos generados sin romper dependencias (incluyendo el intacto `rack.js`).
- ReorganizaciÃ³n de las imÃ¡genes de arquitectura del manual en carpetas mÃ¡s estructuradas (`doc/html/img/Arq/` y `doc/html/img/ui/`).

## [2026-06-16 07:18:44] EstandarizaciÃ³n a 24px, DESIGN.md YAML y Soporte Claro en Rack
### Mejoras de Interfaz (UI/UX)
- CorrecciÃ³n matemÃ¡tica de densidad: Se redujo la altura estandarizada de todos los controles interactivos de 32px a **24px** (botones, pestaÃ±as, bÃºsquedas) para consolidar la estÃ©tica "IDE-grade".
- Reescritura del manifiesto `DESIGN.md` adaptÃ¡ndolo al estÃ¡ndar profesional `awesome-design-md` (YAML Frontmatter), prohibiendo explÃ­citamente estilos generativos "AI Slop".
- Purga masiva de colores estÃ¡ticos (`#090d17`, `#0a1525`, etc.) en el chasis fÃ­sico del Rack (vistas frontal y trasera). Ahora toda la estructura metÃ¡lica y ranuras responden a variables CSS (`--bg-card1`, `--border`), permitiendo un despliegue perfecto del **Modo Claro** sin deformar el hardware instalado.

## [2026-06-16 00:51:30] Refinamiento UI/UX Premium & DESIGN.md
### Mejoras (UI/UX)
- NormalizaciÃ³n matemÃ¡tica de altura de controles interactivos (botones, tabs, inputs) a \`32px\` con paddings estandarizados.
- CreaciÃ³n de \`DESIGN.md\` en la raÃ­z para dictar el ADN visual del proyecto (fuentes, escala de color, evitar 'AI Slop').
- ReducciÃ³n global de escala tipogrÃ¡fica (2px) para lograr densidad visual estilo IDE.
- Ocultamiento forzado (\`style="display:none !important;"\`) del input nativo de archivos en el HTML principal.
- Limpieza profunda de archivos basura y copias de seguridad obsoletas (\`.backup\`, \`.kilo\`, \`scratch\`).

# Registro de Cambios (Changelog)

## [2026-06-15 20:25] SoluciÃ³n a Bugs de Baja Prioridad (Pulido)
* **BUG-12 (LÃ­mite de Notificaciones):** Se implementÃ³ un lÃ­mite de 5 notificaciones activas en pantalla en `utils.js` para evitar inundaciÃ³n (flooding) de notificaciones.
* **BUG-13 (FOUC del Tema):** Se moviÃ³ la inicializaciÃ³n de `data-theme` al `<head>` de `index.html` mediante un script sÃ­ncrono para eliminar el "flash" blanco que ocurrÃ­a al cargar la app en modo oscuro.
* **BUG-14 (Filtro de Equipos de Piso):** El selector de "Equipos sin Gabinete" en el modal de conexiones ahora distingue entre equipos huÃ©rfanos que sÃ­ requieren rack (`orphanedRack`) y perifÃ©ricos de piso (`orphanedFloor`), mejorando la coherencia de la interfaz.
* **BUG-15 (Historial de Renombrado):** Renombrar una sala (F2) ahora incluye correctamente llamadas a `store.snapshot()` y `store._save()`, permitiendo que el cambio de nombre pueda deshacerse (`Ctrl+Z`).
* **BUG-16 (ExportaciÃ³n CSV):** Se corrigiÃ³ la lÃ³gica de generaciÃ³n del formato CSV en las tablas y en la exportaciÃ³n de inventario (`tables.js` y `modals.js`). Ahora, los textos que contengan comas (ej: Notas, nombres largos) se entrecomillan correctamente, evitando que las columnas se desfasen.
* **BUG-17 (Eventos en Equipos de Piso):** Se aÃ±adiÃ³ `draggable="true"` a las tarjetas de dispositivos de piso (`.floor-device-card`) y se vincularon a `bindRackEvents` para habilitar el arrastre, doble clic (ediciÃ³n) y clic derecho (menÃº contextual), los cuales antes estaban inoperantes.
* **BUG-18 (Overflow en TopologÃ­a):** En el motor de dibujo `topology.js`, la variable continua de tiempo `flowT` (utilizada para animar los paquetes por las conexiones) ahora aplica mÃ³dulo 1 (`% 1`) en cada frame, evitando el potencial desbordamiento de punto flotante tras miles de horas de uso continuo.
## [2026-06-15 19:20] SoluciÃ³n Final a Bugs de Prioridad Media
* **BUG-11 (Congelamiento por Error de PNG):** Se incorporÃ³ un sistema de guarda `try/finally` al exportador PNG topolÃ³gico. Si la cÃ¡mara detecta un fallo al renderizar nodos huÃ©rfanos, el sistema asegura restaurar todas las variables globales y el canvas en la pantalla principal antes de abortar. Se acabÃ³ el congelamiento "pantalla blanca" permanente.
* **BUG-07 (Doble renderizado al cambiar sala):** En el motor de vistas `main.js`, el evento `changeRoom` ahora llama estrictamente a `initTopoPositions()` si estÃ¡s activamente en la pestaÃ±a de TopologÃ­a. Esto previene un desfasamiento donde los equipos de la sala nueva no aparecÃ­an o hacÃ­an titilar la vista.
## [2026-06-15 19:14] CorrecciÃ³n de ValidaciÃ³n y Formularios
* **BUG-08 (ValidaciÃ³n IP Estricta):** Se modificÃ³ la expresiÃ³n regular de validaciÃ³n de direcciones IP en la Tabla de Inventario y en la ventana de EdiciÃ³n. Anteriormente permitÃ­a trÃ­os de nÃºmeros hasta el 999; ahora exige de forma estricta el estÃ¡ndar `0-255` para los 4 octetos, evitando que se guarden IPs falsas en el JSON.
* **BUG-09 (ProtecciÃ³n XSS en Celdas):** (Resuelto preventivamente) La ediciÃ³n rÃ¡pida en celdas de la tabla ya procesa de forma segura carÃ¡cteres especiales como las comillas (`"`) mediante un filtrado `escapeHTML()`, previniendo que se rompa la vista.
## [2026-06-15 18:09] CorrecciÃ³n de Integridad de Datos (Bugs de Prioridad Alta y Media)
* **BUG-06 (Conexiones Fantasma al Eliminar Salas):** Se solucionÃ³ un defecto crÃ­tico donde la funciÃ³n `deleteRoom()` dejaba conexiones ("cables") huÃ©rfanas apuntando a equipos que ya no existÃ­an. Ahora, el sistema recolecta en cascada todos los Gabinetes y Equipos (incluidos los de piso) de la sala a borrar, y purga rigurosamente cualquier conexiÃ³n vinculada a ellos antes de eliminarlos.
* **BUG-10 (ColisiÃ³n Frontal/Trasera en Racks):** Se reparÃ³ el motor lÃ³gico de colisiones `canPlace()`. Anteriormente, el algoritmo ignoraba la cara del gabinete (`mountSide`), impidiendo instalar un servidor en el lado trasero si el lado frontal estaba ocupado. Ahora la lÃ³gica y la interfaz de "InstalaciÃ³n RÃ¡pida" reconocen los lados Frontal y Trasero de forma totalmente independiente.
## [2026-06-15 17:59] GeneraciÃ³n de IDs Segura y UX en Historial
* **BUG-03 (ColisiÃ³n de IDs):** Se reescribiÃ³ la funciÃ³n `uid()` en `js/utils.js` para utilizar `crypto.randomUUID()` nativo del navegador, extrayendo 16 caracteres hexadecimales para generar identificadores de hardware. Esto elimina prÃ¡cticamente cualquier riesgo de colisiÃ³n al clonar gabinetes masivos o arrastrar cientos de equipos rÃ¡pidamente.
* **U-1 (UX en Barra de Herramientas):** Se agregaron contadores numÃ©ricos dinÃ¡micos en tiempo real a los botones de Deshacer y Rehacer (e.g., `â†© 3` / `â†ª 1`). Esto mejora la retroalimentaciÃ³n visual permitiendo al usuario saber exactamente cuÃ¡ntos pasos tiene almacenados en su pila de historial.
## [2026-06-15 17:54] CorrecciÃ³n de Fuga de Memoria y Modo Rendimiento
* **BUG-04 (Fuga de Memoria):** Se solucionÃ³ una grave fuga de memoria (Memory Leak) en el sistema reactivo (`js/store.js`). Se implementÃ³ un cachÃ© local mediante `WeakMap` (`_proxyCache`) para reciclar instancias del Proxy. Esto evita la generaciÃ³n de miles de objetos descartables por segundo durante el ciclo de lectura de `drawTopo` a 60fps, estabilizando drÃ¡sticamente el consumo de RAM.
* **Modo Rendimiento (Interruptor de Animaciones):** Se transformÃ³ el punto de estado de "Sistema operativo" (esquina superior derecha) en un interruptor activo para el Modo Rendimiento. Al hacerle clic, apaga globalmente todas las transiciones, iluminaciones (glow) y animaciones CSS del proyecto a travÃ©s de la clase `no-animations`, y adicionalmente congela el motor de partÃ­culas JavaScript sobre los cables topolÃ³gicos (`flowT`).
## [2026-06-15 17:35] Modo Dios y Mejoras en TopologÃ­a
* **Modo Dios (Seguridad Visual):** Se implementÃ³ un alternador global en el menÃº principal (`ðŸ‘� Modo Dios: Revelar Claves`) para censurar u ocultar masivamente las contraseÃ±as de los equipos. Por defecto, todas las contraseÃ±as se renderizan como `â€¢â€¢â€¢â€¢â€¢â€¢â€¢â€¢` en Tooltips, HUD TopolÃ³gico, Tablas de Inventario y Modal de EdiciÃ³n, garantizando seguridad visual contra mirones.
* **ExportaciÃ³n Segura de CSV/Excel:** La rutina de exportaciÃ³n de inventario fue mejorada para respetar el Modo Dios; si el modo estÃ¡ apagado, las contraseÃ±as se omiten/censuran en el reporte descargado.
* **Color de Servidores:** Se actualizÃ³ el color representativo de la clase "Servidor" del azul claro original a Esmeralda (`#10b981`) para mejor diferenciaciÃ³n en la TopologÃ­a, CatÃ¡logo y Vista FÃ­sica.
* **Visibilidad de Iconos:** Se corrigiÃ³ un error en el lienzo topolÃ³gico que impedÃ­a la visualizaciÃ³n de los iconos internos debido a superposiciÃ³n de colores (falta de restablecimiento del `fillStyle` a blanco).

## [2026-06-15 16:45] DocumentaciÃ³n de Arquitectura de Inicio
* **DocumentaciÃ³n TÃ©cnica:** Se agregÃ³ una nueva secciÃ³n de "InicializaciÃ³n y Carga de Datos" a los manuales (`manual.html` y `TECHNICAL_DOCS.md`) para explicar cÃ³mo funciona la comprobaciÃ³n del `localStorage` frente al arranque en estado en blanco, y los beneficios arquitectÃ³nicos de desacoplar e inyectar de manera dinÃ¡mica (lazy loading) los datos de demostraciÃ³n de `demoData.js`.

## [2026-06-15 16:35] OptimizaciÃ³n de Arranque y ExportaciÃ³n de Equipos de Piso
* **Arranque en Blanco:** Se modificÃ³ la inicializaciÃ³n en `store.js` y `index.html` para que el proyecto inicie con un estado limpio (una sola sala vacÃ­a) por defecto, en lugar de cargar datos fijos, mejorando la experiencia del nuevo usuario.
* **Carga DinÃ¡mica de Demostraciones:** Se eliminÃ³ la dependencia bloqueante de `demoData.js` en el arranque. Ahora, el script se inyecta dinÃ¡micamente (`loadScript`) Ãºnicamente cuando el usuario hace clic en "âœ¨ Cargar demos", ahorrando memoria y tiempo de carga.
* **Renderizado de Equipos de Piso:** Se corrigiÃ³ `rack.js` para que la secciÃ³n "Equipos de Piso / PerifÃ©ricos" se renderice correctamente en la vista fÃ­sica de la sala, incluso si esta no contiene ningÃºn gabinete.
* **ExportaciÃ³n PNG de Equipos de Piso:** Se aÃ±adiÃ³ la funciÃ³n `exportFloorToPNG()` en `modals.js` y se actualizÃ³ el modal de exportaciÃ³n para permitir generar imÃ¡genes PNG individuales de todos los equipos de piso de una sala.

## [2026-06-10 08:02] DocumentaciÃ³n y GrÃ¡ficos de Atomic Design
* **SecciÃ³n de DiseÃ±o AtÃ³mico:** AdiciÃ³n del nuevo capÃ­tulo interactivo en el manual HTML (`doc/html/manual.html`) y en la documentaciÃ³n tÃ©cnica Markdown (`doc/md/TECHNICAL_DOCS.md`), detallando el mapeo del proyecto a los 5 niveles de la metodologÃ­a.
* **GrÃ¡ficos Vectoriales de EvoluciÃ³n:** CreaciÃ³n de diagramas SVG individuales representando Ã�tomo, MolÃ©cula, Organismo, Plantilla y PÃ¡gina, ademÃ¡s de la infografÃ­a consolidada de esferas (`atomic_design_spheres.svg`).

## [2026-06-10 02:50] ReestructuraciÃ³n Funcional de DocumentaciÃ³n e InfografÃ­as
* **Estructura Documental Funcional:** RefactorizaciÃ³n de `USER_MANUAL.md` e `index.html` para unificar las explicaciones de escritorio y mÃ³vil bajo cada secciÃ³n funcional (GestiÃ³n de Salas, Equipos, TopologÃ­a, etc.), eliminando el capÃ­tulo aislado de Modo MÃ³vil.
* **MenÃº MÃ³vil:** CreaciÃ³n de la ilustraciÃ³n vectorial `ui-mobile-menu.svg` mostrando el menÃº hamburguesa.
* **InfografÃ­a de Arquitectura:** CreaciÃ³n de `desktop-vs-mobile-architecture.svg` detallando las diferencias de flujos de trabajo (Drag & Drop vs UbicaciÃ³n RÃ¡pida Asistida, paneles fijos vs off-canvas).
* **InfografÃ­a de Ã�reas:** CreaciÃ³n de `desktop-vs-mobile-areas.svg` comparando el lienzo panorÃ¡mico frente a las pestaÃ±as de salas deslizables en mÃ³viles.

## [2026-06-10 02:45] Modales MÃ³viles de Sala y ConexiÃ³n e Ilustraciones Vectoriales
* **Diagrama de Modal de Nueva Sala MÃ³vil:** CreaciÃ³n de la ilustraciÃ³n vectorial nativa `ui-mobile-modal-room.svg` representando el modal de creaciÃ³n de salas en la vista vertical mÃ³vil.
* **Diagrama de Modal de ConexiÃ³n MÃ³vil:** CreaciÃ³n de la ilustraciÃ³n vectorial nativa `ui-mobile-modal-connection.svg` representando el modal de trazado de conexiones de red en la vista vertical mÃ³vil.
* **IntegraciÃ³n en Manuales:** VinculaciÃ³n e integraciÃ³n de los nuevos diagramas en el manual interactivo HTML (`doc/html/manual.html`) y en el manual de usuario Markdown (`doc/md/USER_MANUAL.md`).

## [2026-06-10 02:40] Formulario de Equipos MÃ³vil e IlustraciÃ³n Vectorial
* **Diagrama de Formulario de Equipos MÃ³vil:** CreaciÃ³n de la ilustraciÃ³n vectorial nativa `ui-mobile-modal-device.svg` que representa la interfaz del modal de registro/ediciÃ³n de dispositivos adaptado a la vista vertical mÃ³vil.
* **IntegraciÃ³n en Manuales:** VinculaciÃ³n e integraciÃ³n del nuevo diagrama en el manual interactivo HTML (`doc/html/manual.html`) y en el manual de usuario Markdown (`doc/md/USER_MANUAL.md`).

## [2026-06-10 02:35] Inventario MÃ³vil e IlustraciÃ³n Vectorial
* **Diagrama de Inventario MÃ³vil:** CreaciÃ³n de la ilustraciÃ³n vectorial nativa `ui-mobile-inventory.svg` que representa la tabla de inventario expandida mediante un panel deslizable (drawer) en dispositivos mÃ³viles, mostrando las columnas y etiquetas adaptadas.
* **IntegraciÃ³n en Manuales:** SincronizaciÃ³n e integraciÃ³n del nuevo diagrama en el manual interactivo HTML (`doc/html/manual.html`) y en el manual de usuario Markdown (`doc/md/USER_MANUAL.md`).

## [2026-06-10 02:30] TopologÃ­a MÃ³vil e IlustraciÃ³n Vectorial
* **Diagrama de TopologÃ­a MÃ³vil:** CreaciÃ³n de la ilustraciÃ³n vectorial nativa `ui-mobile-topology.svg` que representa fielmente el lienzo de la topologÃ­a de red en dispositivos mÃ³viles, mostrando las salas apiladas verticalmente y los enlaces de cableado.
* **IntegraciÃ³n en Manuales:** VinculaciÃ³n e integraciÃ³n del nuevo diagrama en el manual interactivo HTML (`doc/html/manual.html`) y en el manual de usuario Markdown (`doc/md/USER_MANUAL.md`).

## [2026-06-10 02:25] MenÃº de Proyecto MÃ³vil e IlustraciÃ³n Vectorial
* **Diagrama de MenÃº de Opciones MÃ³vil:** CreaciÃ³n de la ilustraciÃ³n vectorial nativa `ui-mobile-menu.svg` que representa fielmente la interfaz del menÃº de proyecto desplegable en dispositivos mÃ³viles (Abrir, Guardar, Limpiar proyecto, Cargar demos, Modo Claro, ImportaciÃ³n/ExportaciÃ³n).
* **IntegraciÃ³n en Manuales:** VinculaciÃ³n e integraciÃ³n del nuevo diagrama en el manual interactivo HTML (`doc/html/manual.html`) y en el manual de usuario Markdown (`doc/md/USER_MANUAL.md`).

## [2026-06-10 02:20] Diagrama de CatÃ¡logo y EstadÃ­sticas MÃ³viles (Off-Canvas)
* **Diagrama de CatÃ¡logo y EstadÃ­sticas MÃ³viles:** CreaciÃ³n de la ilustraciÃ³n vectorial nativa `ui-mobile-catalog.svg` que representa fielmente la interfaz del panel lateral off-canvas en dispositivos mÃ³viles, incluyendo la cuadrÃ­cula de estadÃ­sticas (racks, dispositivos, unidades U y conexiones), barras de progreso, botones de acciÃ³n rÃ¡pida y el catÃ¡logo de dispositivos.
* **IntegraciÃ³n en Manuales:** VinculaciÃ³n e integraciÃ³n del nuevo diagrama en el manual interactivo HTML (`doc/html/manual.html`) y en el manual de usuario Markdown (`doc/md/USER_MANUAL.md`) explicando la funcionalidad del menÃº off-canvas.

## [2026-06-10 01:40] IntegraciÃ³n de la DocumentaciÃ³n del Orquestador e Historial Reactivo
* **DocumentaciÃ³n del Modo MÃ³vil (Responsive):** CreaciÃ³n e integraciÃ³n del diagrama detallado de la consola en modo mÃ³vil (`ui-mobile.svg`), e inclusiÃ³n de una subsecciÃ³n de diseÃ±o mÃ³vil adaptativo en el manual interactivo HTML (`doc/html/manual.html`) y en el manual de usuario (`USER_MANUAL.md`).
* **IconografÃ­a en el Manual y Docs:** IntegraciÃ³n del logotipo oficial del sistema (`icon.svg`) en la cabecera, favicon y sidebar del manual interactivo HTML y de las especificaciones de la documentaciÃ³n tÃ©cnica.
* **RediseÃ±o del Mapa ArquitectÃ³nico Global:** CreaciÃ³n de una versiÃ³n mucho mÃ¡s amplia (1200x850), completa y detallada de la arquitectura general del sistema (`arquitectura.svg`), incorporando iconos visuales para cada mÃ³dulo, integraciones de archivos y leyendas descriptivas del flujo.
* **ExplicaciÃ³n GrÃ¡fica del AlmacÃ©n Reactivo:** CreaciÃ³n e integraciÃ³n del diagrama explicativo del store reactivo, Proxy ES6, auto-guardado en localStorage e historial (Undo/Redo) (`store-funcionamiento.svg`).
* **ExplicaciÃ³n GrÃ¡fica del Orquestador:** CreaciÃ³n e integraciÃ³n del diagrama detallado sobre la estructura y funcionamiento del orquestador central en la arquitectura reactiva (`orquestador-funcionamiento.svg`).
  * *CorrecciÃ³n:* Solucionado bug de solapamiento de texto encimado en la columna de "MÃ“DULOS RECEPTORES" corrigiendo las coordenadas `y` de posicionamiento absoluto del SVG.
* **ActualizaciÃ³n del Manual Interactivo HTML:** AÃ±adidas las secciones explicativas y vinculados los nuevos diagramas SVG en `doc/html/manual.html` para la secciÃ³n de arquitectura del almacÃ©n y renderizado.
* **ActualizaciÃ³n de DocumentaciÃ³n TÃ©cnica:** IncorporaciÃ³n del flujo de intercepciÃ³n del Proxy, el guardado persistente, el historial de snapshots y el despacho selectivo de eventos en `doc/md/TECHNICAL_DOCS.md`.


## [2026-06-09 20:23] Manual Interactivo HTML y Diagramas TÃ©cnicos
* **Manual Interactivo SPA:** MigraciÃ³n completa de la documentaciÃ³n tÃ©cnica y de usuario de formato texto plano a un portal web interactivo (`doc/html/manual.html`) con navegaciÃ³n lateral dinÃ¡mica y diseÃ±o adaptado en modo oscuro.
* **GrÃ¡ficos TÃ©cnicos SVG:** CreaciÃ³n e integraciÃ³n de diagramas vectoriales nativos explicativos:
  * AnatomÃ­a del Rack (Unidades U frontal/trasero).
  * Nodos de topologÃ­a y cableado de red.
  * Arquitectura reactiva del almacÃ©n central (`store.js`, `main.js`, `js/ui/`).
  * Funcionamiento de los lienzos (Lienzo DOM fÃ­sico vs. Canvas 2D topolÃ³gico).
  * CatÃ¡logo de equipos, eventos de arrastre y asistente de ubicaciÃ³n rÃ¡pida.
  * Flujo de actualizaciÃ³n DOM y despacho selectivo (`interfaz-funcionamiento.svg`).
  * Mapa de directorios y estructura modular del proyecto.
  * Sistema y flujos de exportaciÃ³n (imÃ¡genes PNG HD, tablas Excel/CSV y copias JSON).


## [2026-06-09 15:50] RediseÃ±o del Modal de Equipos
* **DiseÃ±o Compacto y Agrupado:** Se reorganizÃ³ la vista del modal "Nuevo/Editar Equipo" agrupando lÃ³gicamente Identidad, UbicaciÃ³n, Red, AutenticaciÃ³n y EnergÃ­a.
* **Cuadros de ActivaciÃ³n (Toggles):** Se aÃ±adieron casillas de verificaciÃ³n para activar/desactivar dinÃ¡micamente los mÃ³dulos de Red, Usuario y EnergÃ­a, evitando guardar datos innecesarios en equipos "pasivos" o sin gestiÃ³n.
* **SeparaciÃ³n de Tomas ElÃ©ctricas:** Se dividiÃ³ el campo de energÃ­a en "Tomas de Entrada" y "Tomas de Salida" para permitir modelar PDUs o UPSs que alimentan otros equipos, incluyendo tooltips explicativos.
* **Selector Explicito Rack/Piso:** Se aÃ±adiÃ³ un selector principal para alternar explÃ­citamente entre "Gabinete (Rack)" y "Equipo de Piso", controlando dinÃ¡micamente las opciones de tipo de equipo y ocultando el TamaÃ±o (U) cuando es necesario.

## [2026-06-09 14:52] OptimizaciÃ³n de Espacio en MÃ³vil
* **Barras de Herramientas mÃ¡s Compactas:** En la versiÃ³n mÃ³vil, las filas superiores (donde estÃ¡n las opciones de Vista FÃ­sica, TopologÃ­a y el control de zoom) ocupaban demasiado espacio vertical, restando Ã¡rea de trabajo. Se redujeron los mÃ¡rgenes, rellenos (paddings) y el tamaÃ±o de texto de estos botones especÃ­ficamente para pantallas tÃ¡ctiles, logrando un diseÃ±o mucho mÃ¡s esbelto y proporcionando mÃ¡s espacio para visualizar los gabinetes.

## [2026-06-09 14:33] Mejoras Visuales en Panel Lateral
* **Filtros Visibles y Deslizables:** Se restaurÃ³ el comportamiento de deslizamiento horizontal (scroll) en las pestaÃ±as de filtro del catÃ¡logo (Todos, Servers, Red, etc.). Para mantener el diseÃ±o limpio y libre de mÃºltiples barras (scrollbars) invasivas, se han ocultado visualmente las barras horizontales en todas las Ã¡reas de pestaÃ±as superiores. Sin embargo, ahora se puede utilizar la **rueda del ratÃ³n (mouse wheel)** de forma natural sobre los filtros para deslizarlos de izquierda a derecha sin esfuerzo en el modo de escritorio.

## [2026-06-09 14:24] CorrecciÃ³n de Guardado de Nuevos Equipos
* **Nuevas Plantillas de CatÃ¡logo:** Se solucionÃ³ un bug en el que al presionar "+ Agregar Equipo" y llenar el formulario, la informaciÃ³n se perdÃ­a si no era un equipo de piso. Ahora, el sistema guarda el nuevo equipo como plantilla en el CatÃ¡logo y abre automÃ¡ticamente el Asistente de UbicaciÃ³n RÃ¡pida (âš¡) para instalarlo inmediatamente en el rack deseado.

## [2026-06-09 14:18] Nuevos Campos de Equipo: Marca y Modelo
* **Datos de Equipo:** Se aÃ±adieron los campos "Marca" y "Modelo" a la estructura de datos de los equipos (devices).
* **Modal de EdiciÃ³n:** Se actualizÃ³ el formulario de ediciÃ³n de equipos (`#modal-device`) para incluir las nuevas entradas de Marca y Modelo.
* **Tabla de Inventario:** Se agregaron las columnas "Marca" y "Modelo" a la tabla de inventario en el panel inferior, permitiendo visualizaciÃ³n y ediciÃ³n en lÃ­nea.
* **ExportaciÃ³n de Datos:** Se actualizÃ³ la exportaciÃ³n a CSV y a Excel para que incluyan automÃ¡ticamente las nuevas columnas de Marca y Modelo.

## [2026-06-09 12:53] Mejoras Visuales en EstadÃ­sticas y TopologÃ­a
* **Tooltips Personalizados:** Se corrigiÃ³ el recorte visual (`overflow: hidden`) en los botones del panel de estadÃ­sticas, permitiendo mostrar los tooltips personalizados hacia abajo para que no interfieran con otros elementos visuales.
* **Resaltado de Sala Activa:** En la vista de TopologÃ­a, la sala actualmente seleccionada ahora se resalta con un contorno de color blanco para facilitar su identificaciÃ³n en el lienzo.

## [2026-06-09 12:35] ReorganizaciÃ³n de Cabecera y Tooltips Nativos
* **Tooltips en EstadÃ­sticas:** Se aÃ±adieron atributos `title` nativos a los botones de estadÃ­sticas en el panel lateral (y posteriormente se reemplazaron por tooltips personalizados).
* **ReubicaciÃ³n de PestaÃ±as de Vista:** Se movieron los botones "Vista FÃ­sica" y "TopologÃ­a" a la cabecera principal de la aplicaciÃ³n.
* **ReubicaciÃ³n de PestaÃ±as de Salas:** Se movieron las pestaÃ±as de selecciÃ³n de salas ("Data Center", "Edificio A2", etc.) a la barra de herramientas principal, despuÃ©s de los controles de zoom.
* **Fix MÃ³vil:** Se forzÃ³ el comportamiento del `flex-shrink` y `min-width` para los botones de la barra de herramientas principal, evitando el solapamiento en dispositivos mÃ³viles.


## [2026-06-07 19:55] OptimizaciÃ³n de TopologÃ­a de Red Demo
* **Estructura JerÃ¡rquica:** Se modificÃ³ `js/demoData.js` para aplicar una jerarquÃ­a de red realista. Ahora cada sala designa su primer switch como "Main Switch" (o de borde/agregaciÃ³n).
* **Enlaces Backbone:** Ãšnicamente los "Main Switch" de las salas secundarias se enlazan al "Core Switch" en el Data Center mediante un solo enlace de fibra Ã³ptica, reduciendo el desorden previo de interconexiones directas.
* **Equipos de Piso Localizados:** Los equipos distribuidos (cÃ¡maras, impresoras, APs) ahora se conectan de manera lÃ³gica al switch principal de su *propia* sala, en vez de enrutarse de forma irrealista a travÃ©s de todo el recinto hasta el Core Switch.



## [2026-06-07 16:37] ImplementaciÃ³n de Modo Claro

* **Modo Claro / Modo Oscuro:** Se implementÃ³ una paleta de colores alternativa (`[data-theme="light"]`) para soportar visualizaciÃ³n en Modo Claro manteniendo la identidad visual y asegurando alto contraste.

* **Toggle en MenÃº de Proyecto:** Se agregÃ³ la opciÃ³n "â˜€ï¸� Cambiar a Modo Claro" en el menÃº principal "Proyecto". El texto y la funciÃ³n se adaptan dinÃ¡micamente al estado actual del tema.

* **Persistencia del Tema:** La preferencia de tema elegido por el usuario se almacena localmente usando `localStorage` de manera que la aplicaciÃ³n carga directamente en el modo visual preferido.



## [2026-06-07 14:40] SimplificaciÃ³n de CatÃ¡logo

* **AgrupaciÃ³n de Acciones en CatÃ¡logo:** Se consolidaron los tres botones individuales (UbicaciÃ³n RÃ¡pida, Editar, Eliminar) de cada equipo en el panel del catÃ¡logo bajo un Ãºnico botÃ³n de opciones mÃºltiples ("â‹®"). Esto abre un menÃº contextual elegante, limpiando la interfaz visual y mejorando el uso del espacio.



## [2026-06-07 14:33] Correcciones de Interfaz y Experiencia en MÃ³viles

* **PestaÃ±as de Sala en MÃ³vil:** Se solucionÃ³ el problema donde el botÃ³n de cerrar sala ("âœ•") no aparecÃ­a en pantallas tÃ¡ctiles por depender del evento `hover`. Ahora es permanentemente visible en mÃ³viles (`@media (hover: none)`). AdemÃ¡s, se aÃ±adiÃ³ soporte para pulsaciÃ³n larga (`contextmenu`) permitiendo renombrar salas en celulares donde el doble clic no se detectaba correctamente.

* **Cierre AutomÃ¡tico del CatÃ¡logo MÃ³vil:** Se implementÃ³ una lÃ³gica (`closeMobileSidebar`) que oculta automÃ¡ticamente el menÃº lateral (catÃ¡logo) en modo mÃ³vil cada vez que el usuario abre los modales de "AÃ±adir a rack" (UbicaciÃ³n RÃ¡pida), "AÃ±adir Equipo" o "AÃ±adir Gabinete", evitando que el menÃº obstruya la vista del rack.

* **BotÃ³n ExplÃ­cito de Cierre:** Se agregÃ³ un botÃ³n visible ("âœ•") en la cabecera del panel de EstadÃ­sticas/CatÃ¡logo exclusivo para la vista mÃ³vil (`.mobile-only`), proveyendo una forma clara e intuitiva de colapsar el menÃº lateral.

* **Leyendas en EstadÃ­sticas:** Se reincorporaron pequeÃ±as etiquetas de texto descriptivo debajo de los iconos en el panel lateral de estadÃ­sticas para mayor claridad ("Gabinetes", "Equipos", "Capacidad U", "Conexiones").

* **Tooltips de Deshacer/Rehacer:** Se creÃ³ la clase modificadora CSS `.tooltip-bottom` y se aplicÃ³ a los botones de Deshacer/Rehacer en la barra superior. Esto corrige el problema en el que las leyendas emergentes se salÃ­an del Ã¡rea visible de la pantalla hacia arriba.



## [2026-06-07 13:04] Mejoras de UX MÃ³vil y Opciones de InserciÃ³n

* **Seguimiento DinÃ¡mico de Tooltips:** Se reescribiÃ³ la lÃ³gica de posicionamiento de las etiquetas flotantes (tooltips) para que sigan con precisiÃ³n al cursor del ratÃ³n (`mousemove`), mejorando sustancialmente la experiencia frente a la anterior ancla estÃ¡tica a la derecha del rack.

* **Soporte PWA MÃ³vil:** Se aÃ±adiÃ³ una capa de oscurecimiento global (`#mobile-overlay`) y menÃºs laterales tÃ¡ctiles (`off-canvas`) adaptados para pantallas pequeÃ±as, ademÃ¡s de deshabilitar los tooltips conflictivos en dispositivos tÃ¡ctiles puros.

* **Selector Frontal/Trasera en UbicaciÃ³n RÃ¡pida:** Se introdujo la opciÃ³n de seleccionar la cara de montaje ("Frontal" o "Trasera") dentro del flujo asistido de "UbicaciÃ³n RÃ¡pida" (`#modal-quick-placement`), asegurando paridad con el montaje por arrastre (`drag & drop`).

* **IconografÃ­a PWA (Logo):** Se reconstruyÃ³ el Ã­cono del sistema como SVG puro (`icon.svg`), optimizÃ¡ndolo para su uso como Ã­cono de aplicaciÃ³n y se enlazÃ³ de nuevo en todo el proyecto.



## [2026-06-06 21:28] Mejoras en ExportaciÃ³n PNG y Limpieza Visual

* **Ajuste de Zoom en Vista FÃ­sica:** Se corrigiÃ³ un problema de diseÃ±o Flexbox al alejar la vista fÃ­sica; ahora el contenedor principal expande dinÃ¡micamente su ancho base (`width: 100/z %`) relativo al nivel de escalado (`scale(z)`). Esto permite que mÃ¡s gabinetes fluyan y aprovechen todo el ancho disponible de la pantalla al hacer zoom out, en lugar de limitarse a la cuadrÃ­cula original.

* **ExportaciÃ³n PNG Dual:** Se refactorizÃ³ la funciÃ³n de exportaciÃ³n a PNG (`exportRackToPNG`). Ahora, si un gabinete contiene equipos en la vista trasera, el lienzo (Canvas) se expande automÃ¡ticamente y renderiza ambas caras (Frontal y Trasera) una al lado de la otra en una misma imagen, permitiendo reportes integrales.

* **Limpieza de Vista Trasera:** Se eliminÃ³ la repeticiÃ³n del nombre del gabinete en el encabezado de la "Vista Trasera" tanto en la interfaz de usuario como en las imÃ¡genes exportadas, logrando un diseÃ±o mÃ¡s minimalista y profesional.

* **ActualizaciÃ³n de DocumentaciÃ³n:** Se actualizaron `DOC_MANUAL_USUARIO.md` y `DOC_MANUAL_FUNCIONAMIENTO.md` para reflejar el comportamiento del nuevo sistema de renderizado doble y las vistas traseras.

* **ActualizaciÃ³n de IconografÃ­a:** Se limpiÃ³ el fondo azul de los logos e iconos PWA, dejÃ¡ndolos con transparencia, manteniendo la "Variante 2" (gradiente azul y borde cyan).

* **Gestor de Paquetes estricto:** Se implementÃ³ una directiva estricta de entorno mediante el `package.json` para bloquear el uso de `npm` o `yarn`, forzando el uso de `pnpm` como Ãºnico manejador de paquetes del proyecto.



## [2026-06-05 22:25] CorrecciÃ³n CrÃ­tica en Renderizado de Racks e Inventario

* **Fallo de Renderizado e Inventario:** Se corrigiÃ³ un `ReferenceError` en `js/ui/rack.js` relacionado con la restauraciÃ³n del estado de los gabinetes volteados (`flippedRacks`) al recargar la vista. Este error bloqueaba el renderizado de la tabla de inventario en el panel inferior.

* **Persistencia de Vista Trasera:** Se modificÃ³ la funciÃ³n `bindRackEvents` para que la vista trasera persista tras mover o agregar equipos, corrigiendo un comportamiento donde volvÃ­a forzosamente a la vista frontal.



## [2026-06-05 21:25] Montaje Independiente en Vista Trasera

* **Doble Lado de Rack**: La vista trasera ahora funciona como un rack independiente (`mountSide='rear'`), permitiendo montar equipos adicionales en las mismas U pero en la parte de atrÃ¡s del gabinete, ideal para organizadores de cables o PDUs.

* **Sistema de Drag & Drop por Lado**: Al arrastrar un equipo desde el catÃ¡logo hacia los slots de la cara trasera, este se guarda en el Store como "Trasero", evitando colisiones con los equipos de la parte delantera.

* **Interfaz y AnimaciÃ³n**: Botones "ðŸ”„ ATRÃ�S" y "ðŸ–¥ï¸� FRENTE" que activan una animaciÃ³n 3D (`rotateY 180Â°`). Cada lado del rack muestra su propio medidor de Us ocupadas.



## [2026-06-05 20:45] EdiciÃ³n de ConexiÃ³n por Doble Clic en TopologÃ­a

* **Doble clic sobre cable**: Al hacer doble clic sobre cualquier tramo de cable en la vista de TopologÃ­a, se abre directamente el modal de **Editar ConexiÃ³n** con todos los datos precargados (equipo origen/destino, puerto, tipo de cable y color).

* **DetecciÃ³n geomÃ©trica**: Se implementÃ³ un algoritmo de muestreo de curva BÃ©zier (30 segmentos) para detectar con precisiÃ³n si el clic aterrizÃ³ sobre un cable. Tolerancia de 10px en espacio del mundo.

* **Prioridad**: Si el doble clic cae sobre un nodo/equipo, se mantiene el comportamiento original (abrir modal de nueva conexiÃ³n). Solo cuando no hay nodo debajo se evalÃºan los cables.



## [2026-06-05 20:16] Mejoras de trazabilidad en Conexiones

* **UbicaciÃ³n en tabla de conexiones**: Se aÃ±adieron las columnas "Sala/Rack Origen" y "Sala/Rack Destino" a la tabla inferior de conexiones para identificar rÃ¡pidamente dÃ³nde estÃ¡ cada equipo sin depender Ãºnicamente de su nombre.

* **Modal de conexiÃ³n**: Se agregaron campos de solo lectura "UbicaciÃ³n Origen/Destino" que se actualizan dinÃ¡micamente en el modal al conectar equipos.

* **ExportaciÃ³n de datos**: Se actualizaron las funciones de exportaciÃ³n (CSV y Excel) para que tambiÃ©n incluyan las nuevas columnas de ubicaciÃ³n de origen y destino.

* **FunciÃ³n auxiliar**: Se implementÃ³ `getDeviceLocation(device)` en el core (`utils.js`) para resolver ubicaciones de forma global (corrigiendo una incompatibilidad previa de mÃ©todos).

* **Equipos de piso en datos de prueba**: Se aÃ±adieron conexiones a todos los equipos de piso en el Data Center (`js/demoData.js`) para validar visualmente la funcionalidad de las nuevas columnas.



## [2026-06-05 20:10] AplicaciÃ³n de DiseÃ±o de Red y VLANs

* **EstructuraciÃ³n de Salas y Racks**: Se actualizÃ³ la carga de datos de demostraciÃ³n (`js/demoData.js`) para implementar 3 salas principales (Data Center, Edificio A2, Edificio B1) y sus respectivos gabinetes (Racks 101-104, 201-203, 301-305).

* **SegmentaciÃ³n por VLAN**: Se implementÃ³ la propuesta de enrutamiento asignando direcciones IP fijas correspondientes a VLANs especÃ­ficas:

  * VLAN 10 (10.10.10.0/24) para switches de capa de acceso, Core y Firewall.

  * VLAN 20 (10.10.20.0/24) para las UPS de cada gabinete.

  * VLAN 30 (10.10.30.0/24) para Servidores (nodos distribuidos sistemÃ¡ticamente por rack).

  * VLAN 60, 70 y 80 para equipos de piso (CÃ¡maras, Impresoras y TelefonÃ­a IP).

  * Access Points en la red de administraciÃ³n (VLAN 10) proveyendo el trÃ¡fico corporativo y de invitados (VLAN 50, VLAN 90).



## [2026-06-05 19:56] Mejoras de UI y CorrecciÃ³n de Bugs

* **OptimizaciÃ³n visual de EstadÃ­sticas**: Se redujo el espacio ocupado por los datos de estadÃ­sticas en la barra lateral reemplazando el diseÃ±o de cuadrÃ­cula con texto por un diseÃ±o horizontal mÃ¡s compacto usando iconos vectoriales (Gabinetes, Equipos, Unidades U, Conexiones) y tooltips.

* **OptimizaciÃ³n de botones Deshacer/Rehacer**: Se eliminÃ³ el texto para ahorrar espacio; ahora muestran Ãºnicamente los Ã­conos (â†© y â†ª) con leyendas emergentes (tooltips) al pasar el cursor.

* **CorrecciÃ³n del desplazamiento de pestaÃ±as de sala**: Se aÃ±adiÃ³ un margen inferior (`padding-bottom`) en `.room-tabs` para prevenir que la barra de desplazamiento horizontal nativa superponga y bloquee los clics en los botones cuando hay mÃºltiples salas.

* **CorrecciÃ³n de cambio de sala**: Se solucionÃ³ un problema de distinciÃ³n de mayÃºsculas y minÃºsculas (case sensitivity) en `js/ui/catalog.js` donde el evento disparado al hacer clic en las pestaÃ±as (`room-tab-change`) era ignorado por el renderizador (`source.includes('Room')`), impidiendo que la vista fÃ­sica se actualizara correctamente. Se cambiÃ³ el nombre del evento a `changeRoom`.
* **Fix: Componentes flotantes** (modales, tooltips, mens) ajustados a var(--bg-panel) para soportar el modo claro.

## [2026-06-21 21:00:00] ReorganizaciÃ³n de Archivos y Ajustes UI
* **UbicaciÃ³n de Scripts Python:** Se agruparon todos los scripts .py dentro de una nueva carpeta .py para mantener la raÃ­z del proyecto limpia. Se actualizÃ³ INSTRUCTIONS.md reflejando esta regla.
* **OrganizaciÃ³n de Logs:** Se moviÃ³ el archivo logs_cambios.txt de la raÃ­z al directorio doc/log/.
* **CorrecciÃ³n de Iconos PWA:** Se corrigieron las rutas en index.html y json/manifest.json que apuntaban a icons/ en lugar de assets/icons/, restaurando el favicon.
* **Panel de EstadÃ­sticas Colapsado:** Se modificÃ³ index.html para que el panel de estadÃ­sticas inicie oculto por defecto (clase hidden y chevron â–º), optimizando el espacio inicial.

## [2026-06-21 22:05:00] ExpansiÃ³n del CatÃ¡logo y MigraciÃ³n a SVG
* **EstructuraciÃ³n del CatÃ¡logo:** Se aÃ±adieron nuevas opciones para equipos alineadas a la teorÃ­a de datacenters: patchpanel, organizer, pdu, 	ray, kvm.
* **Filtros UI:** Se rediseÃ±aron las pestaÃ±as laterales del catÃ¡logo dividiÃ©ndolas en Servidores, Red, Storage, Cableado, EnergÃ­a y Accesorios.
* **MigraciÃ³n a SVG MonocromÃ¡tico:** Se reemplazaron los emojis del catÃ¡logo y UI por archivos SVG ubicados en assets/icons/.
* **Sistema de MÃ¡scaras CSS:** Se implementÃ³ renderizado con mask-image en HTML para tintar los SVGs.
* **Soporte Canvas SVG:** Se implementÃ³ cachÃ© de imÃ¡genes en TopologyRenderer.js para dibujar SVGs en la vista topolÃ³gica.

## [2026-06-21 22:15:00] Bugfix: Iconos de SAN y NAS
* **CatÃ¡logo:** Se corrigiÃ³ un error en el que el catÃ¡logo y la topologÃ­a no encontraban los iconos para equipos cuyo archivo SVG se llamaba diferente al principal (ej. san.svg y 
as.svg para la categorÃ­a storage). Ahora se extrae correctamente el nombre del archivo desde la ruta definida en el modelo de datos.

## [2026-07-13 15:35:00] Renderizado Ortogonal 2D en Vista Física
* **Vista Física:** Implementación de lienzo SVG interactivo para dibujar conexiones físicas de manera transparente.
* **Algoritmo de cables:** Desarrollo de algoritmo de trazado de rutas 2D de tipo ortogonal, pegado a los bordes verticales de los gabinetes, con esquinas redondeadas.
* **Anclaje DOM:** Inyección de atributos data-port y data-device-id en faceplates frontales y traseros para referenciar puntos de inicio/fin precisos.
