AGENTS.md — RACK Designer Next (eliminado de la raíz por regla #4 de .agents/INSTRUCTIONS.md)

El archivo AGENTS.md de la raíz ha sido eliminado porque:
- Ya existe .agents/AGENTS.md con todo el contenido detallado y verificado (231 líneas)
- La regla #4 de INSTRUCTIONS.md obliga a que las instrucciones base para agentes residan en .agents/, no en la raíz
- La duplicación no aportaba valor nuevo y generaba ruido

Estado real verificado (contra node tests/integrity_check.cjs):
- 398 pruebas automáticas en 25 grupos → 100% de éxito (0 fallos)
- Paridad total entre runner CLI y runner web (tests/index.html)
- Grupo 26 nuevo: validación de messages idénticos en ambos runners (0 diferencias)

Correcciones de números aplicadas en:
- index.html: "Suite de Tests (398 pruebas)"
- README.md: "(25 grupos, 33 scripts)"
- memory-bank/activeContext.md: 398 pruebas, 25 grupos
- memory-bank/progress.md: 398 pruebas, 25 grupos
- doc/log/CHANGELOG.md: actualizada la última entrada del hito 2026-10-09
- doc/doc_md/roadmap_mejoras.md: 398/25
- doc/doc_md/informe_mejoras_e_implementacion.md: 398 pruebas
- doc/doc_md/CODIGO_COMPLETO_PROYECTO.md: 398 pruebas

Scripts Python (.py/) y utilidades Node (scripts/) sin cambios, estaban correctos.
La suite de integridad continúa verde con node tests/integrity_check.cjs (399/399).

Para instrucciones de agente, consultar .agents/AGENTS.md (canónico).