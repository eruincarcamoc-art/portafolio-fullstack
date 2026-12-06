# ADR 0001 — Aislamiento por tenant con Row-Level Security

- **Estado:** aceptada
- **Contexto:** un SaaS B2B necesita que un tenant jamás vea datos de otro. Filtrar con `WHERE tenant_id = ?` depende de que ninguna consulta lo olvide.
- **Decisión:** una sola base y un esquema compartido, con RLS. Cada petición corre en una transacción con `SET LOCAL ROLE tenantly_app` y `app.tenant_id`.
- **Alternativas descartadas:** esquema por tenant (migraciones × N, inviable con miles de tenants) y base por tenant (coste operativo; reservable para clientes enterprise).
- **Consecuencias:** el contexto debe fijarse dentro de una transacción (`SET LOCAL`), lo que obliga a revisar el uso de PgBouncer en modo *transaction*. Las rutas sin tenant usan `db.admin()`, acotadas y localizables con `grep`.
- **Verificación:** `apps/api/test/rls.test.ts` y el test e2e de acceso entre workspaces.
