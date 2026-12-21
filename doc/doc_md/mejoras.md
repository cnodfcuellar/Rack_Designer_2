# 📋 Mejoras — RACK Designer Next

> Backlog activo de mejoras técnicas, modernización web y mantenimiento documental.
> **Base actual:** `service-worker.js` **v54** · Suite `tests/integrity_check.cjs` **399/399 pasando (26 grupos)**.
> *(El ciclo anterior M-01 a M-41 está archivado en [`historico/mejoras_archivadas.md`](historico/mejoras_archivadas.md).)*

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
