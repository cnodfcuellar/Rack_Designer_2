# 📋 Mejoras — RACK Designer Next

> Backlog activo de mejoras técnicas, modernización web y mantenimiento documental.
> **Base actual:** `service-worker.js` **v54** · Suite `tests/integrity_check.cjs` **399/399 pasando (26 grupos)**.
> *(El ciclo anterior M-01 a M-41 está archivado en [`historico/mejoras_archivadas.md`](historico/mejoras_archivadas.md).)*

---

## 🔴 Prioridad Alta (Máxima) — Cableado y Puertos

### M-48 · Bloqueo y marcado visual de puertos ya ocupados
- **Problema:** Los puertos que ya tienen una conexión activa (en la misma cara `front` o `back`) siguen apareciendo seleccionables en la interfaz de cableado en lugar de estar bloqueados y señalizados con un color distintivo.
- **Archivos involucrados:** `js/ui/modals/CableModal.js`, `js/ui/rack.js`, `js/ui/faceplates.js`, `css/components/faceplates.css` y `css/components/modals.css`.
- **Cambio:**
  - En `CableModal.js`, usar `store.isPortOccupied(devId, portName, side)` para marcar las `<option>` ocupadas con `disabled`, texto indicador (`[OCUPADO]`) y color distintivo (ej. rojo/ámbar), excepto si es el puerto de la conexión que se está editando actualmente.
  - En Vista Física (`rack.js` / `faceplates.js`), aplicar una clase visual (ej. `.port-occupied`) a los jacks/puertos ya conectados para que muestren su estado con color y bloqueen iniciar una nueva conexión sobre ellos en el modo Drag-to-Connect (`#btn-cable-mode`).
- **Verificación:**
  - Crear una conexión en un puerto frontal y comprobar que ese puerto queda deshabilitado y coloreado en `CableModal` y en la vista física (sin bloquear el puerto homónimo de la cara trasera).
  - Agregar aserción en `tests/integrity_check.cjs` (Grupo 23/24) y ejecutar `pnpm test`.

### M-49 · Cableado eléctrico (UPS, PDU y fuentes de poder)
- **Problema:** Actualmente `store.js` solo suma `power` en vatios (W) como métrica estática y asigna a `ups`/`pdu` un único puerto de red (`ethCount = 1`). No existe modelado de tomas eléctricas, alimentación A/B ni trazado separado de cables de energía frente a cables de datos.
- **Archivos involucrados:** `js/store.js`, `js/ui/modals/CableModal.js`, `js/ui/rack.js`, `js/ui/faceplates.js`, `js/ui/tables.js`, `css/components/faceplates.css` y `css/components/modals.css`.
- **Cambio:**
  - **Reutilizar la misma interfaz de puertos de red** (selectores de `CableModal`, *Drag-to-Connect*, jacks en faceplates, badges de cara y tablas) para los puertos/tomas eléctricas, evitando duplicar componentes de UI.
  - Distinguir categoría de enlace (`data` vs. `power`) y soportar puertos/tomas eléctricas (ej. `C13`, `C14`, `C19`, `C20`, `NEMA`, entradas de PSU A/B) en `getDevicePorts()` para `ups`, `pdu` y equipos con fuente de poder.
  - Permitir seleccionar cables de energía en `CableModal.js` con bloqueo de tomas ocupadas (reutilizando `isPortOccupied` de M-48) y filtrado por tipo de enlace (`Datos` / `Eléctrico`).
  - Diferenciar visualmente el cableado eléctrico en Vista Física (trazo/color/estilo propio) y mostrar su carga acumulada por PDU/UPS en tablas/estadísticas.
- **Verificación:**
  - Conectar un servidor/switch a un PDU y el PDU a una UPS sin mezclar con puertos de red ni permitir doble conexión en la misma toma.
  - Añadir pruebas unitarias en `tests/integrity_check.cjs` (y su par en `tests/index.html`) y ejecutar `pnpm test`.

---

## 🟢 Prioridad Alta — Sincronización y Consistencia

### M-42 · Alinear documentación y Memory Bank con el estado actual
- Actualizar `memory-bank/progress.md` y `memory-bank/activeContext.md` para reflejar:
  - `.floor-section` dinámico (`width: fit-content; min-width: 280px` con `syncFloorSectionWidth()`).
  - Conteo real de pruebas: **399/399** en **26 grupos** (incluyendo paridad CLI ↔ Web).
  - Versión de caché del Service Worker: **v54**.
- Actualizar `doc/doc_md/CODEBASE_ORIENTATION_MAP.md` y `doc/doc_md/ARCHITECTURE_GUIDE.md` si referencian `584px` o `v52`.

---

## 🟡 Prioridad Media — Modernización Web (`modern-web-guidance`)

### M-43 · Scrollbars estándar en CSS
- **Archivo:** `css/components/modals.css` (líneas 8–11).
- **Cambio:** Agregar `scrollbar-width: thin;` y `scrollbar-color: var(--border) transparent;` en `.modal`, y envolver `::-webkit-scrollbar*` dentro de `@supports not (scrollbar-color: auto)`.
- **Verificación:** Prueba en `tests/integrity_check.cjs` + revisión visual en Chrome/Firefox.

### M-44 · Sincronización de `<meta name="color-scheme">` con el tema activo
- **Archivos:** `index.html` y manejador de tema en `js/main.js`.
- **Cambio:** Incluir `<meta name="color-scheme" content="dark light">` y actualizar su atributo `content` (`"dark"` / `"light"`) junto con `color-scheme` en CSS al cambiar de tema.
- **Verificación:** Controles nativos del navegador (scrollbars, inputs, selects) respetan el tema activo.

### M-45 · Migrar `JSON.parse(JSON.stringify(...))` a `structuredClone()`
- **Archivos:** `js/utils.js` (línea 37), `js/auth/crypto.js` (línea 199) y `js/store.js` (líneas 40, 58, 1010–1014, 1048–1052).
- **Cambio:** Sustituir clonaciones profundas basadas en JSON por `structuredClone()` nativo (operando sobre datos planos / `this._raw`, nunca sobre Proxies sin desenvolver).
- **Verificación:**
  - `pnpm test` → **399/399 pasando** (en especial Undo/Redo, `_sanitize()` y persistencia).
  - Re-ejecutar `pnpx modern-web-guidance@latest legacy-scan . --json` para confirmar reducción de hallazgos.

---

## 🔵 Prioridad Baja — Planos SVG y Cierre de Ciclo

### M-46 · Revisión de planos SVG y validación de enlaces
- Revisar `doc/doc_img/doc_svg/layout/layout_main_canvas.svg`, `layout_mobile_dimensions.svg`, `flows/project_flow.svg` y `architecture/architecture_overview.svg` tras aplicar los cambios anteriores.
- Ejecutar `node scripts/verify_svg_links.cjs` para confirmar 0 enlaces rotos.

### M-47 · Incremento de caché PWA y cierre en CHANGELOG
- Incrementar `CACHE_NAME` en `service-worker.js` (`v54` → `v55`) al liberar cambios.
- Registrar cada mejora completada en `doc/log/CHANGELOG.md`.

---

## 🟣 Usabilidad Visual — Topología

### M-50 · Imagen de fondo / mapa o plano en Topología
- **Objetivo:** Permitir cargar un plano arquitectónico, mapa de sala/campus o imagen de referencia como fondo del lienzo de Topología (Canvas 2D) para ayudar al usuario a ubicar racks, salas y equipos en contexto real.
- **Archivos involucrados:** `index.html`, `js/ui/topology/TopologyState.js`, `js/ui/topology/TopologyRenderer.js`, `js/ui/topology/TopologyOrchestrator.js` y `js/store.js`.
- **Cambio:**
  - Agregar opción de imagen de fondo personalizada junto a los patrones actuales (`dots`, `grid`, `hexagon`) mediante carga local (`FileReader` → DataURL, reutilizando el patrón existente de `TopologySkins.js`) y botón para quitarla.
  - Dibujar la imagen en `TopologyRenderer.js` **dentro de la transformación de `pan`/`zoom`** (a diferencia de los patrones de pantalla) para que las salas y racks queden anclados a su posición real sobre el mapa al hacer zoom o arrastrar.
  - Incluir controles básicos: **opacidad**, **escala/ajuste** y persistencia opcional en el estado de la topología (`topology.bgImage`).
- **Verificación:**
  - Cargar un plano PNG/JPG/SVG, mover/hacer zoom en Topología y comprobar que los racks mantienen su posición relativa sobre el mapa y que se puede ajustar la opacidad o limpiar la imagen.
  - Validar que no afecte el rendimiento de las animaciones a 60 FPS ni los patrones `dots`/`grid`/`hexagon`.

### M-51 · Vista detallada de equipo en Vista Física (basada en datos)
- **Objetivo:** Permitir abrir una vista ampliada de un solo equipo dentro de la Vista Física (doble clic o botón de detalle) que funcione para **todos** los tipos de equipos sin diseñar una pantalla distinta para cada modelo.
- **Referencia visual:** [`propuesta_vista_equipo_generica.svg`](../doc_img/doc_svg/propuestas/propuesta_vista_equipo_generica.svg).
- **Archivos involucrados:** `js/store.js`, `js/ui/faceplates.js`, `js/ui/rack.js`, `js/ui/modals/CableModal.js`, `css/components/faceplates.css` y `css/components/modals.css`.
- **Cambio:**
  - Separar estrictamente datos y presentación: la vista consume `store.getDevicePorts(deviceId)` (nombre, `side: 'front'|'rear'`, tipo de conector `RJ45`/`SFP`/`C13`/`C14`/`C19`/`PSU`, `kind: 'data'|'power'` e `isOccupied`). Si los puertos de un equipo cambian (ej. 24 → 48, añadir SFP+ o tomas eléctricas, mover de frontal a trasero), la vista se adapta automáticamente sin tocar el diseño.
  - Construir un motor único con 3 bloques SVG reutilizables (RJ45 con auto-filas, Fibra/SFP+, y Eléctrico ámbar de M-49), más una capa decorativa opcional solo para los tipos más comunes (`switch`, `server`, `ups`, `pdu`).
  - Encabezado con `← Volver al rack`, datos clave (U, IP, W) y conmutador **`Front | Rear | Both`**.
  - Colores de estado Libre/Ocupado (M-48), *tooltip* con equipo par y acciones directas por puerto (conectar, editar, desconectar, ir al equipo par).
  - Tabla única inferior con filtros (`Todos | Libres | Ocupados | Datos | Eléctrico`) y barra de carga en Watts cuando el equipo es `UPS`/`PDU`.
- **Verificación:**
  - Probar la vista con un Switch, un Servidor, un UPS/PDU y un equipo personalizado.
  - Confirmar que al agregar/quitar/renombrar un puerto o cambiar su cara (`front`/`rear`) la vista se actualiza sola sin romper el layout.
