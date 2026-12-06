# Portafolio Fullstack

[![01](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/01-ci.yml/badge.svg)](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/01-ci.yml)
[![02](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/02-ci.yml/badge.svg)](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/02-ci.yml)
[![03](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/03-ci.yml/badge.svg)](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/03-ci.yml)
[![04](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/04-ci.yml/badge.svg)](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/04-ci.yml)
[![05](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/05-ci.yml/badge.svg)](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/05-ci.yml)
[![06](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/06-ci.yml/badge.svg)](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/06-ci.yml)
[![CodeQL](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/codeql.yml/badge.svg)](https://github.com/eruincarcamoc-art/portafolio-fullstack/actions/workflows/codeql.yml)

Proyectos de nivel intermedio/senior, construidos uno a uno con foco en decisiones de arquitectura, pruebas y operación real.

| # | Proyecto | Demuestra | Estado |
|---|---|---|---|
| 1 | [**Tenantly** — SaaS multi-tenant](./01-saas-multitenant) | RLS en PostgreSQL, RBAC, facturación Stripe, webhooks idempotentes, auditoría, límites de plan | ✅ Completo (29 tests) |
| 2 | [**Collab Board** — kanban en tiempo real](./02-realtime-collab) | CRDT propio (HLC + LWW + índices fraccionarios), WebSockets, offline-first, presencia, compactación de log | ✅ Completo (42 tests) |
| 3 | [**Orderflow** — pipeline orientado a eventos](./03-event-driven) | Outbox, broker propio sobre Postgres, reintentos + DLQ, consumidores idempotentes, saga con compensación, CQRS | ✅ Completo (41 tests) |
| 4 | [**Docs Assistant** — RAG con evaluación continua](./04-rag-assistant) | pgvector + búsqueda híbrida (RRF), streaming SSE, defensa de inyección, costes y presupuesto, caché semántica, puerta de calidad en CI | ✅ Completo (66 tests) |
| 5 | [**Pulse** — plataforma de observabilidad](./05-observability) | Ingesta ~100k pts/s, series temporales con rollups y retención, percentiles mergeables (DDSketch), alertas con máquina de estados, uptime, anti-SSRF | ✅ Completo (84 tests) |
| 6 | [**cronwise** — librería + CLI de cron](./06-cronwise) | Diseño de API, errores con posición exacta, DST correcto (oráculo de fuerza bruta + mutación), explicaciones EN/ES, lint, ESM/CJS/tipos, CHANGELOG, CI/release | ✅ Completo (147 tests) |
| 7 | [**Aprende código** — juego para aprender a programar](./07-aprende-codigo) | Calificador que ejecuta código real en 10 lenguajes (local, en el navegador con WebAssembly o en un runner aislado en la nube), gamificación (XP, rangos, jefes), simulador de incidentes, refactor con reglas medibles, criterio técnico; código solo para ver con huella sellada (OpenTimestamps) | ✅ Completo (180 misiones calificadas) |

## Cómo leer este repositorio

Cada proyecto es independiente (su propio `package.json`, CI y README) y se arranca sin Docker ni servicios externos con `npm install && npm test`.
Las decisiones de diseño y sus trade-offs están en el README de cada uno; en Tenantly además se recogen como ADR en [`01-saas-multitenant/docs/adr`](./01-saas-multitenant/docs/adr).
Las políticas de seguridad están en [SECURITY.md](./SECURITY.md).
