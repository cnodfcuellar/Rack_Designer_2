# 🏗️ RACK Designer Next — Manual Técnico de Reconstrucción desde Cero

> **Propósito:** Especificación técnica y funcional completa para **recrear RACK Designer Next desde cero** sin depender de las 24,204 líneas de [`CODIGO_COMPLETO_PROYECTO.md`](CODIGO_COMPLETO_PROYECTO.md).
> **Stack:** PWA 100% Vanilla JavaScript (ES6+), HTML5, CSS3. **Sin paso de compilación.**

---

## 1. Arquitectura General y Restricciones

1. **Sin build step / Sin ES Modules en navegador:** Aunque `package.json` declara `"type": "module"` (para herramientas Node), en el navegador todos los archivos JS se cargan como `<script>` clásicos en ámbito global (`window`).
2. **Gestor de paquetes:** `pnpm` únicamente (solo `marked` como dependencia de desarrollo/scripts).
3. **Patrón de estado:** **Reactive Proxy Pattern** (`js/store.js`). Ninguna vista muta el DOM directamente para cambiar datos; toda acción de usuario llama a un método de `store`, que hace `snapshot()`, muta `this._raw`, dispara la trampa `set` del `Proxy`, guarda en `localStorage` y emite `'change'` hacia `main.js: renderAll({ source })`.
4. **Renderizado híbrido:**
   - **Vista Física:** DOM + CSS Grid/Flex + SVG inline cacheado (`faceplates.js`).
   - **Vista Topología:** Canvas 2D puro modularizado en 6 archivos (`js/ui/topology/`).
   - **Tablas / Outliner / Inspector:** DOM reactivo puro.

---

## 2. Orden Exacto de Carga (`index.html` y `css/style.css`)

### 2.1 Orden de `<script>` en `index.html` (33 scripts)
```html
<!-- 1. Vendor -->
<script src="js/mobile-drag-drop.min.js"></script>
<script src="js/mobile-drag-drop-scroll.min.js"></script>
<script src="js/xlsx.full.min.js"></script>
<script src="js/html2canvas.min.js"></script>

<!-- 2. Core -->
<script src="js/utils.js"></script>
<script src="js/icons.js"></script>

<!-- 3. Seguridad (RBAC + Criptografía) -->
<script src="js/auth/crypto.js"></script>
<script src="js/auth/roles.js"></script>

<!-- 4. Estado Reactivo -->
<script src="js/store.js"></script>

<!-- 5. Catálogo y Carátulas SVG -->
<script src="js/ui/catalog.js"></script>
<script src="js/ui/faceplates.js"></script>

<!-- 6. Modales (submódulos primero, luego orquestador) -->
<script src="js/ui/modals/Globals.js"></script>
<script src="js/ui/modals/RoomModal.js"></script>
<script src="js/ui/modals/RackModal.js"></script>
<script src="js/ui/modals/PlacementModal.js"></script>
<script src="js/ui/modals/DeviceModal.js"></script>
<script src="js/ui/modals/CableModal.js"></script>
<script src="js/ui/modals/ExportModal.js"></script>
<script src="js/ui/modals/ImportModal.js"></script>
<script src="js/ui/modals.js"></script>

<!-- 7. Vista Física -->
<script src="js/ui/rack.js"></script>

<!-- 8. Motor de Topología Canvas 2D (orden estricto) -->
<script src="js/ui/topology/TopologySkins.js"></script>
<script src="js/ui/topology/TopologyState.js"></script>
<script src="js/ui/topology/TopologyEvents.js"></script>
<script src="js/ui/topology/TopologyLayout.js"></script>
<script src="js/ui/topology/TopologyRenderer.js"></script>
<script src="js/ui/topology/TopologyOrchestrator.js"></script>

<!-- 9. Vistas de Datos -->
<script src="js/ui/tables.js"></script>
<script src="js/ui/outliner.js"></script>
<script src="js/ui/inspector.js"></script>

<!-- 10. Archivos, Demo e Inicialización -->
<script src="js/ui/fileManager.js"></script>
<script src="js/demoData.js"></script>
<script src="js/main.js"></script>
```

### 2.2 Cascada CSS en `css/style.css`
```css
@import url('variables.css');
@import url('layout.css');
@import url('components/panels.css');
@import url('components/rack.css');
@import url('components/faceplates.css');
@import url('components/modals.css');
@import url('components/misc.css');
```

---

## 3. Sistema de Diseño, Layout DOM y Geometría CSS

### 3.1 CSS Grid Principal (`css/layout.css`)
```css
#app {
  display: grid;
  grid-template-columns: var(--sidebar-w) 1fr var(--right-panel-w);
  grid-template-rows: var(--header-h) 1fr var(--bottom-h);
  grid-template-areas:
    "header  header        header"
    "sidebar main          right-panel"
    "bottom  bottom        bottom";
  height: 100vh;
  overflow: hidden;
}
#app.right-panel-collapsed {
  grid-template-columns: var(--sidebar-w) 1fr 0px;
}
```

### 3.2 Variables CSS Críticas (`css/variables.css`)
| Variable | Valor por defecto | Uso |
| :--- | :--- | :--- |
| `--header-h` | `56px` | Altura fija de `#header` |
| `--sidebar-w` | `280px` | Ancho de `#sidebar` (catálogo) |
| `--right-panel-w` | `260px` | Ancho de `#right-panel` (outliner / inspector / stats) |
| `--bottom-h` | `220px` (laptop `200px`) | Altura inicial de `#bottom` (redimensionable con `#bottom-resizer`) |
| `--rack-unit-h` | `24px` | Altura exacta de 1U en vista física |

### 3.3 Geometría Rígida de Racks y Área de Piso
- **`.rack-card` / `.rack-wrapper`:** `width: 280px` estrictos. `.rack-title` usa `text-overflow: ellipsis`.
- **`.rack-slots`:** `width: 240px` fijos (escala `10:1` respecto a 24px/1U).
- **`#view-physical`:** grilla técnica milimétrica con paso de `24px` (1U).
- **`.floor-section`:** `width: fit-content; min-width: 280px;` en CSS. Post-render, `syncFloorSectionWidth()` en `js/ui/rack.js` mide cuántos racks hay en la primera fila usando `offsetTop` y aplica:
  `ancho = firstRowCount * 280 + (firstRowCount - 1) * 48` (mínimo `280px`).

### 3.4 Responsive y Móvil
- **Breakpoints:**
  - `<= 1200px`: oculta `.btn-text` de botones secundarios en `#bottom` y `.main-toolbar` (modo solo icono).
  - `<= 980px`: oculta texto de pestañas y botones primarios; activa drawers laterales y bottom sheet en móvil.
- **Controles persistentes:**
  - `#btn-toggle-right-panel`: colapsa/expande `#right-panel` (estado en `sessionStorage`).
  - `#bottom-resizer`: arrastre con `PointerEvents` para redimensionar `#bottom` (altura en `localStorage`).

---

## 4. Modelo de Datos y Store Reactivo (`js/store.js`)

### 4.1 Esquema Completo de `store._raw`
```javascript
{
  activeRoomId: "room-1",
  selectedRackId: "rack-1",
  selectedDeviceId: null,
  selectedConnectionId: null,
  rooms: [
    { id: "room-1", name: "Sala Principal", description: "" }
  ],
  racks: [
    { id: "rack-1", roomId: "room-1", name: "Rack A1", heightU: 42, notes: "" }
  ],
  devices: [
    {
      id: "dev-1",
      roomId: "room-1",
      rackId: "rack-1",       // null si es equipo de piso (floor device)
      uStart: 1,              // 1..heightU (ignorado si rackId === null)
      uHeight: 1,             // 1..N unidades U
      name: "Core Switch",
      type: "switch",         // switch, router, firewall, server, ups, patch_panel, etc.
      templateId: "sw-24p",
      ip: "10.0.0.1",
      vlan: 10,
      username: "admin",
      password: "enc:v1:...", // cifrado con RackCrypto si aplica
      notes: "",
      ports: [
        { name: "Eth-1", type: "rj45", side: "front" },
        { name: "Pwr-1", type: "power", side: "back" }
      ]
    }
  ],
  connections: [
    {
      id: "conn-1",
      sourceDeviceId: "dev-1",
      sourcePort: "Eth-1",
      sourceSide: "front",    // "front" | "back"
      targetDeviceId: "dev-2",
      targetPort: "Eth-1",
      targetSide: "front",
      cableType: "cat6",      // cat6, fiber_lc, power, dac, etc.
      vlanId: 10,
      color: "#3b82f6",
      label: ""
    }
  ],
  vlans: [
    { id: 1, name: "Default", color: "#94a3b8" }
  ],
  topology: {
    nodePositions: {}, // { [deviceId]: { x, y } }
    rackPositions: {}, // { [rackId]: { x, y } }
    rackSizes: {},     // { [rackId]: { w, h } }
    roomPositions: {}, // { [roomId]: { x, y } }
    roomSizes: {}      // { [roomId]: { w, h } }
  }
}
```

### 4.2 Contrato de Métodos del `Store`
- **Reactividad:** `_makeProxy(obj, path)` intercepta `set`, llama `_save()` y `_emit('change', { source, path, key, value, ...meta })`.
- **Persistencia Dual (`_save` / `_load`):**
  - Guarda JSON en `localStorage.getItem/setItem('RACK_DESIGNER_NEXT_STATE')` y simultáneamente en `'RACK_DESIGNER_NEXT_STATE_BACKUP'`.
  - `_save()` envuelve en `try/catch` para capturar `QuotaExceededError` sin romper la app.
  - `_load()` intenta parsear el slot principal; si falla, recupera automáticamente desde el slot de respaldo.
- **Historial (`snapshot`, `undo`, `redo`):**
  - `snapshot()` clona `this._raw` en pila de undo (y limpia pila redo).
  - `undo()` / `redo()` restauran estado y emiten `source: 'undo'` / `'redo'`.
- **CRUD de Salas y Racks:**
  - `addRoom(data)`, `updateRoom(id, patch)`, `deleteRoom(id)` (purga racks, dispositivos, conexiones y topología de la sala).
  - `addRack(data)`, `updateRack(id, patch)`, `deleteRack(id)` (purga dispositivos del rack, sus conexiones y coordenadas).
- **CRUD de Dispositivos:**
  - `addDeviceToRack(rackId, uStart, templateOrData)` — valida colisiones U.
  - `addFloorDevice(roomId, templateOrData)` — crea equipo con `rackId: null`.
  - `moveDevice(deviceId, targetRackId, targetUStart)` — mueve entre racks o entre ranuras U.
  - `updateDevice(deviceId, patch)`
  - `deleteDevice(deviceId)` — purga conexiones asociadas y `topology.nodePositions[deviceId]`.
- **CRUD de Conexiones y Validación Frontal/Trasera:**
  - `validateConnection(srcDevId, srcPort, srcSide, dstDevId, dstPort, dstSide, excludeConnId)` — bloquea colisiones en la misma cara (`[Frontal]` / `[Trasera]`), permitiendo usar el mismo nombre de puerto en caras opuestas.
  - `isPortOccupied(devId, portName, side)`
  - `getDevicePorts(devId)` — expone `{ name, type, side }`.
  - `addConnection(conn)`, `updateConnection(id, patch)`, `deleteConnection(id)`
  - `swapConnectionDirection(connId)` — transpone origen/destino incluyendo `sourceSide` ↔ `targetSide`.
- **Auto-saneamiento (`_sanitize()`):**
  - Se ejecuta al cargar datos o importar: elimina conexiones cuyos `sourceDeviceId` o `targetDeviceId` no existan, y limpia entradas huérfanas en `topology.*`.

---

## 5. Seguridad: RBAC y Criptografía (`js/auth/`)

### 5.1 `js/auth/roles.js` (`window.RackAuth`)
- **Roles:**
  - `admin`: acceso total (incluye `changeAdminPin`, gestión de usuarios/PIN, edición, borrado).
  - `editor`: puede crear/editar/borrar salas, racks, dispositivos y conexiones; **no** tiene `changeAdminPin`.
  - `viewer`: solo lectura.
- **PIN por defecto:** `"rack2024"` (verificado mediante hash SHA-256).
- **Sesión:** token almacenado en `sessionStorage` (`TOKEN_KEY`). `getCurrentUser()` restaura sesión tras F5; si el token es manipulado o inválido, purga `sessionStorage` y fuerza logout inmediato.
- **API:** `RackAuth.login(pin)`, `RackAuth.logout()`, `RackAuth.getCurrentUser()`, `RackAuth.can(action)`.

### 5.2 `js/auth/crypto.js` (`window.RackCrypto`)
- Cifrado simétrico **AES-GCM** usando Web Crypto API (`crypto.subtle`) con prefijo `enc:v1:`.
- Cifra contraseñas de dispositivos en reposo antes de persistir en `localStorage` o exportar, y las descifra bajo demanda en el Inspector o al exportar si está autorizado.

---

## 6. Orquestación Central (`js/main.js`)

### 6.1 Tabla de Despacho `renderAll({ source })`
| Si `source` contiene | Vistas redibujadas |
| :--- | :--- |
| `(vacío)`, `loadData`, `undo`, `redo` | **Todas** las vistas (full redraw) |
| `Room`, `room-rename`, `changeRoom` | Tabs de sala, selector de rack, stats, vista física |
| `Rack` | Vista física, stats, outliner, selector de rack |
| `Device`, `addFloorDevice`, `moveDevice`, `deleteDevice`, `updateDevice`, `addDeviceToRack` | Vista física, stats, outliner, panel inferior |
| `Connection` | Vista física (indicadores de puerto), stats, outliner, panel inferior |
| `Zoom`, `Pan` | Ninguna (solo actualización visual de controles) |
| Mutación en vista topología | Marca `_renderState.dirtyPhysical = true` sin regenerar DOM físico hasta volver a ella |

---

## 7. Capas de Interfaz de Usuario (`js/ui/`)

### 7.1 Catálogo y Faceplates (`catalog.js` + `faceplates.js`)
- **Catálogo (`catalog.js`):** 30 plantillas de hardware agrupadas en 8 familias comerciales, con buscador reactivo y drag-and-drop hacia racks o área de piso.
- **Faceplates (`faceplates.js`):**
  - `normalizeAssetUrl(url)` normaliza rutas hacia `assets/svg/default/` (18+ SVGs).
  - Caché en memoria de SVGs inline para renderizado instantáneo sin parpadeos.
  - Botones `data-connect-dev` en cada equipo para iniciar cableado rápido.

### 7.2 Vista Física y Cableado Interactivo (`rack.js`)
- Renderiza tarjetas de rack (`42U` por defecto, configurable) con numeración U, flip 3D frontal/trasero, y sección de equipos de piso (`.floor-section`).
- **Modo Drag-to-Connect (`#btn-cable-mode`):**
  - `toggleInteractiveCableMode()`, `enterInteractiveCableMode()`, `exitInteractiveCableMode()`.
  - `startInteractiveCableFromDevice(devId, port, side)` fija origen, cambia cursor a `crosshair` y dibuja cable elástico (*rubber-band*).
  - `handleInteractiveCableTarget(devId, port, side)` transfiere origen y destino automáticamente a `CableModal`.

### 7.3 Modales (`js/ui/modals/*.js`)
1. `RoomModal.js`: `openAddRoomModal()`, `openEditRoomModal()` (sin `prompt()` nativo; títulos dinámicos `#modal-room-title`, `#modal-room-sub`).
2. `RackModal.js`: creación/edición de racks (alturas estándar, `42U` por defecto).
3. `PlacementModal.js`: asignación de unidad U o ubicación en piso.
4. `DeviceModal.js`: formulario completo de equipo, puertos frontales/traseros y credenciales.
5. `CableModal.js`: conexión punto a punto con `#cable-src-side` y `#cable-dst-side` (`front`/`back`).
6. `ExportModal.js` + `fileManager.js`: exportación a **JSON**, **Excel (`.xlsx` vía SheetJS)** y **PNG (vía html2canvas)**.
7. `ImportModal.js` + `fileManager.js`: importación desde JSON/Excel con saneamiento automático.
8. `Globals.js`: gestión de VLANs y parámetros globales.

### 7.4 Tablas, Outliner e Inspector
- **`tables.js`:**
  - Pestañas **Inventario** (`renderInventoryTable`) y **Conexiones** (`renderConnectionsTable`).
  - Edición inline (`startCellEdit`, `finishCellEdit`).
  - Buscador reactivo (`#table-search` + `#table-search-clear`).
  - Configuración de columnas visibles (`getTableColumnsConfig`, `setColumnVisible`, `resetTableColumns`, `showAllTableColumns`).
- **`outliner.js`:** árbol jerárquico Sala → Rack → Equipos con ordenamiento (`sortOutlinerDevices`).
- **`inspector.js`:** panel de propiedades del elemento seleccionado y `toggleDevicePasswordInspector(devId)` para revelar contraseñas descifradas.

---

## 8. Motor de Topología Canvas 2D (`js/ui/topology/`) — Especificación 1 a 1

Dividido en 6 módulos cargados en orden estricto (`Skins` → `State` → `Events` → `Layout` → `Renderer` → `Orchestrator`):

### 8.1 Cámara y Coordenadas
- `<canvas id="topo-canvas">` se ajusta al contenedor mediante `resizeCanvas()`.
- Transformación de mundo: `ctx.translate(panX, panY)` y `ctx.scale(zoom, zoom)`.
- Conversión pantalla → mundo: `mx = (rawX - panX) / zoom`, `my = (rawY - panY) / zoom`.

### 8.2 Estado y Preferencias (`TopologyState.js`)
- **En memoria:** `canvas`, `ctx`, `topoAnim`, `flowT`, `panStart`/`panOrig`, `nodePositions`, `rackPositions`, `roomPositions`, `roomSizes`, `rackSizes`, `draggingNode`/`draggingRack`/`draggingRoom`, `resizingRack`/`resizingRoom`, `hoveredNode`, `mousePos`, `cursorMode`.
- **`loadTopoState()`:** restaura desde `store._raw.topology` y sincroniza controles UI:
  - `window.TOPO_SPACING` (`#topo-spacing`, `#topo-spacing-val`, default `60px`)
  - `window.TOPO_SPACING_X` (`#topo-spacing-x`, `#topo-spacing-x-val`, default `28px`)
  - `window.TOPO_BG_PATTERN` (`#topo-pattern-select`)
  - `window.TOPO_INHERIT_COLORS` (`#topo-inherit-colors`)
  - `window.TOPO_ALPHA` (`#topo-alpha-slider`, `#topo-alpha-val`)
  - `window.TOPOLOGY_STYLE`, `window.TOPO_LAYOUT_MODE` (`'racks'` | `'tree'`), `window.TOPO_LABEL_PRESET`, `window.TOPO_NAME_POS`, `window.TOPO_IP_POS`.
- **`saveTopo()`:** persiste posiciones, tamaños y preferencias en `store.saveTopologyState(...)`.

### 8.3 Algoritmos de Layout (`TopologyLayout.js`)
- Constante `RACK_HEADER_H = 52` (cabecera de rack e insignia IP). Dimensiones de nodo vía `_nodeW()`, `_nodeH()`.
- **Modo `'racks'` (`_computeLayout()`):** agrupa por `roomId` y `rackId`. Los equipos de piso (`rackId: null`) se colocan junto a su rack con mayor afinidad de conexiones mediante `_findAffinityRackForFloorDevice(dev, roomRacks, connections, devToRackMap)`.
- **Modo `'tree'` (`_computeTreeLayout()`):** clasifica cada equipo en niveles jerárquicos con `_getDeviceTier(dev)` y los distribuye por filas/columnas.
- `initTopoPositions(skipSave)` respeta posiciones ya guardadas y aplica `_applyLayoutResult(res)` para los elementos nuevos.

### 8.4 Pipeline de Renderizado (`TopologyRenderer.js` + `TopologySkins.js`)
`startTopo()` ejecuta `requestAnimationFrame` (`topoAnim`) incrementando `flowT` y dibujando en `drawTopo()` en **5 capas estrictas**:
1. **Fondo:** patrón según `window.TOPO_BG_PATTERN`.
2. **Salas (`rooms`):** rectángulos según `roomPositions[id]` y `roomSizes[id]`.
3. **Racks (`racks`):** rectángulos según `rackPositions[id]` y `rackSizes[id]` con cabecera de `52px`.
4. **Enlaces (`connections`):** trazado **Bézier** (`bezierPoint(p0, p1, p2, p3, t)`) u **ortogonal** (`orthogonalPoint(x1, y1, x2, y2, t)`), con partícula animada en `t = flowT % 1` y color VLAN/cable (`hexToRgba()`).
5. **Nodos (`devices`):** dibujados por `TopologySkins` (`window.TOPOLOGY_STYLE`), icono SVG cacheado en `topoIconCache` (`getTopoIcon(type)`), nombre (`TOPO_NAME_POS`), IP (`TOPO_IP_POS`), opacidad (`TOPO_ALPHA`) y resaltado de `hoveredNode`.

### 8.5 Eventos, Hit-Testing y Exportación (`TopologyEvents.js` + `TopologyOrchestrator.js`)
- **Rueda (`wheel`):** zoom centrado en el puntero + `updateZoomLabel()` (que también dispara `syncFloorSectionWidth()`).
- **Prioridad de `_hitNode(pos, mx, my)`:**
  1. Handle de resize (`resizingRack` / `resizingRoom`).
  2. Nodo (`draggingNode`).
  3. Rack (`draggingRack` — mueve también sus nodos hijos).
  4. Sala (`draggingRoom` — mueve también sus racks y nodos).
  5. Fondo vacío → **Pan** (`panStart`).
- **Undo/Persistencia:** toma `store.snapshot()` una sola vez por gesto (`dragSnapshotTaken = true`) y llama `saveTopo()` al soltar.
- **Exportación:** `exportTopologyToPNG()` descarga `#topo-canvas` como `.png`.

---

## 9. PWA y Suite de Pruebas

- **Service Worker (`service-worker.js`):** precaché offline (`rack-designer-next-cache-v52`) y `json/manifest.json`.
- **Suite de Integridad (`tests/integrity_check.cjs` + `tests/index.html`):**
  - **398 pruebas automatizadas en 25 grupos** que validan:
    - Grupo 1: Autenticación, PIN, SHA-256, F5 y alteración de token.
    - Grupo 2–3: Cascada de borrado, Undo/Redo y `_sanitize()`.
    - Grupo 4–5: Tolerancia a fallos en `tables.js` y rutas SVG en `assets/svg/default/`.
    - Grupo 6: Persistencia dual, `QuotaExceededError`, geometría física (`240px`/`280px`/`24px`).
    - Grupos 7–22: Catálogo, modales, topología Canvas 2D, exportación, `renderAll` selectivo.
    - Grupo 23: Cableado frontal vs. trasero (`sourceSide`/`targetSide`).
    - Grupo 24: Drag-to-Connect interactivo en vista física.
    - Grupo 25: Responsive laptop, drawer derecho y `#bottom-resizer`.

---

## 10. Esqueleto DOM de `index.html` e IDs Obligatorios

### 10.1 Contenedores Principales
```html
<div id="app">
  <header id="header">
    <!-- Tabs de salas, selector de rack, botones Undo/Redo, Export/Import, Login/Rol, Tema -->
  </header>

  <aside id="sidebar">
    <!-- Buscador de catálogo, familias colapsables, tarjetas draggables (30 plantillas) -->
  </aside>

  <main id="main">
    <div class="main-toolbar">
      <!-- Cambio de vista (Física / Topología), #btn-cable-mode, Zoom, #btn-toggle-right-panel -->
    </div>
    <div id="view-physical">
      <!-- Racks (.rack-wrapper > .rack-card > .rack-slots) + .floor-section -->
    </div>
    <div id="view-topology">
      <!-- <canvas id="topo-canvas"> + controles: #topo-spacing, #topo-spacing-x, #topo-pattern-select,
           #topo-inherit-colors, #topo-alpha-slider, selector de estilo y layout ('racks'|'tree') -->
    </div>
  </main>

  <aside id="right-panel">
    <!-- Tabs: Outliner | Inspector | Estadísticas -->
  </aside>

  <section id="bottom">
    <div id="bottom-resizer"></div>
    <!-- Tabs: Inventario | Conexiones, #table-search, #table-search-clear, selector de columnas, tabla -->
  </section>
</div>
```

### 10.2 IDs de Modales Críticos
| Modal | IDs internos clave |
| :--- | :--- |
| **Sala (`RoomModal.js`)** | `#modal-room-title`, `#modal-room-sub`, inputs de nombre y descripción |
| **Rack (`RackModal.js`)** | Selector de altura (`42U` por defecto, `12U`–`48U`), nombre, sala |
| **Dispositivo (`DeviceModal.js`)** | Nombre, tipo, `uHeight`, IP, VLAN, usuario, contraseña, lista dinámica de puertos (`name`, `type`, `side: 'front'|'back'`) |
| **Cable (`CableModal.js`)** | Origen/destino, `#cable-src-side`, `#cable-dst-side` (`front`/`back`), tipo de cable, VLAN, color, botón invertir dirección |
| **Exportar (`ExportModal.js`)** | Botones de exportación JSON, Excel (`.xlsx`) y PNG (vista física o topología) |
| **Importar (`ImportModal.js`)** | Selector de archivo `.json` / `.xlsx`, previsualización y confirmación |

---

## 11. Flujos de Interacción Detallados

### 11.1 Drag & Drop de Equipos (Catálogo → Rack / Piso)
1. El usuario arrastra una plantilla desde `#sidebar` (o usa `PlacementModal` en móvil).
2. En `ondrop` sobre `.rack-slots` (`js/ui/rack.js`):
   - Calcula `uStart` según la posición Y relativa a `--rack-unit-h` (`24px`).
   - Llama `store.addDeviceToRack(rackId, uStart, template)`.
   - Si hay colisión U, muestra toast de error y aborta sin mutar estado.
3. En `ondrop` sobre `.floor-section`:
   - Llama `store.addFloorDevice(activeRoomId, template)` (`rackId: null`).
4. `Proxy` dispara `_save()` y `renderAll({ source: 'addDeviceToRack' })`.
5. `renderPhysical()` programa `requestAnimationFrame(syncFloorSectionWidth)` para ajustar `.floor-section` al ancho de la primera fila de racks.

### 11.2 Cableado Interactivo (Drag-to-Connect)
1. Usuario activa `#btn-cable-mode` → `enterInteractiveCableMode()` (`_cableModeActive = true`, cursor `crosshair`).
2. Clic en puerto o botón `data-connect-dev` de un equipo → `startInteractiveCableFromDevice(devId, port, side)`.
3. Al mover el puntero, se dibuja una línea SVG/overlay elástica (*rubber-band*) desde el puerto origen hasta el cursor.
4. Clic en el equipo/puerto destino → `handleInteractiveCableTarget(devId, port, side)`:
   - Desactiva modo cableado (`exitInteractiveCableMode()`).
   - Abre `CableModal` precargado con origen (`devId`, `port`, `side`) y destino (`devId`, `port`, `side`).
5. Al confirmar en `CableModal`:
   - `store.validateConnection(...)` verifica que el puerto en esa cara (`front` o `back`) esté libre.
   - `store.addConnection(...)` guarda la conexión y redibuja indicadores de puerto, outliner y tabla de conexiones.

### 11.3 Exportación e Importación (`js/ui/fileManager.js`)
- **JSON:** serializa `store._raw` completo (incluyendo `rooms`, `racks`, `devices`, `connections`, `vlans`, `topology`). Al importar, ejecuta `store._sanitize()` para limpiar referencias rotas.
- **Excel (`.xlsx` vía SheetJS):** genera libro con hojas separadas (Inventario de Equipos, Conexiones, Racks, Salas) y permite reimportar desde la misma estructura.
- **PNG (vía `html2canvas` / Canvas 2D):** captura `#view-physical` o `#topo-canvas` (`exportTopologyToPNG()`) y descarga el archivo `.png`.

### 11.4 Edición Inline en Tablas (`js/ui/tables.js`)
1. Doble clic en celda editable de Inventario o Conexiones → `startCellEdit(td)` reemplaza el texto por `<input>`.
2. Al presionar `Enter` o perder foco (`blur`) → `finishCellEdit(input, td, orig)` valida el cambio y llama `store.updateDevice(...)` o `store.updateConnection(...)`.
3. `Escape` cancela la edición y restaura `orig`.

---

## 12. Sistema Completo de Conexiones y Cableado

### 12.1 Modelo y Reglas de Puerto (Frontal vs. Trasero)
- Cada conexión en `store._raw.connections` une dos puertos específicos identificados por **3 datos** en cada extremo:
  - Origen: `sourceDeviceId`, `sourcePort`, `sourceSide` (`'front'` | `'back'`)
  - Destino: `targetDeviceId`, `targetPort`, `targetSide` (`'front'` | `'back'`)
  - Atributos: `cableType` (`cat6`, `fiber_lc`, `power`, `dac`, etc.), `vlanId`, `color`, `label`.
- **Regla de no-colisión por cara:** Un equipo de doble cara puede tener un puerto llamado `"Eth-1"` en `front` y otro `"Eth-1"` en `back` simultáneamente sin conflicto.
- `store.validateConnection(...)` bloquea conectar un puerto que ya está ocupado **en esa misma cara** (`isPortOccupied(devId, portName, side)`), mostrando `[Frontal]` o `[Trasera]` en el mensaje de error.
- `store.swapConnectionDirection(connId)` invierte origen y destino intercambiando también `sourceSide` ↔ `targetSide`.

### 12.2 Creación y Edición de Conexiones
1. **Desde `CableModal.js`:** permite elegir equipo origen/destino, puerto (`getDevicePorts(devId)`), cara (`#cable-src-side`, `#cable-dst-side`), tipo de cable, VLAN y color.
2. **Desde Vista Física (Drag-to-Connect en `rack.js`):**
   - Al activar `#btn-cable-mode` (`enterInteractiveCableMode()`), el lienzo pasa a cursor `crosshair`.
   - Clic en un puerto o botón `data-connect-dev` → `startInteractiveCableFromDevice(devId, port, side)` dibuja una línea elástica (*rubber-band*) siguiendo el puntero.
   - Clic en el equipo/puerto destino → `handleInteractiveCableTarget(devId, port, side)` cierra el modo cableado y abre `CableModal` precargado.
3. **Desde Tablas (`tables.js`):** en la pestaña **Conexiones** (`renderConnectionsTable`) se pueden editar campos inline (`startCellEdit` / `finishCellEdit`) o eliminar conexiones.

### 12.3 Visualización en Topología Canvas 2D (`TopologyRenderer.js`)
Para cada `conn` en `store._raw.connections`:
1. **Resolución de extremos:** obtiene `srcPos = nodePositions[conn.sourceDeviceId]` y `dstPos = nodePositions[conn.targetDeviceId]` (si falta alguno, omite la conexión).
2. **Resaltado por hover (`hoveredNode`):**
   - Evalúa `isActive = hoveredNode ? activeConns.has(conn.id) : true`.
   - Si `isActive`: `lineWidth = 3`, `globalAlpha = 1`.
   - Si `!isActive` (otra conexión mientras hay hover): `lineWidth = 1.5`, `globalAlpha = 0.2`.
3. **Geometría de trazado (`window.TOPO_LAYOUT_MODE`):**
   - **Modo `'tree'` (`isTree`):** trazado ortogonal en 3 segmentos pasando por `midY = y1 + (y2 - y1) * 0.5`. Si `|x2 - x1| > 16` y `|y2 - y1| > 16`, redondea ambas esquinas con `ctx.arcTo(..., r = 8)` (estilo Draw.io).
   - **Modo `'racks'` (`!isTree`):** curva Bézier cúbica horizontal `ctx.bezierCurveTo(midX, y1, midX, y2, x2, y2)` donde `midX = x1 + (x2 - x1) * 0.5`.
4. **Diferenciación Frontal vs. Trasero:**
   - Si `conn.facing === 'rear' || conn.targetFacing === 'rear' || conn.sourceFacing === 'rear'`: aplica `ctx.setLineDash([5, 4])`.
   - En caso contrario (frontal): `ctx.setLineDash([])` (línea continua).
   - Color del trazo: `conn.color || '#ffffff'`.
5. **Animación de flujo (`flowT`):**
   - En cada frame, `flowT = (flowT + dt * 0.45) % 1` (se pausa si `body.classList.contains('no-animations')`).
   - Cuando `isActive` es `true`, dibuja **4 partículas** (`i = 0..3`) en `t = (flowT + i / 4) % 1`, calculando su posición exacta con `orthogonalPoint(x1, y1, x2, y2, t)` en modo `'tree'` o `bezierPoint(p0, p1, p2, p3, t)` en modo `'racks'`.

### 12.4 Integridad y Cascada
- Al eliminar un rack (`deleteRack`) o un dispositivo (`deleteDevice`), `store` purga automáticamente todas las conexiones donde ese dispositivo era origen o destino (y `undo()` las restaura intactas).
- Al cargar o importar datos, `store._sanitize()` elimina cualquier conexión huérfana cuyos extremos no existan.
