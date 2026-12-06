# ADR 0003 — Límites de plan sin condiciones de carrera

- **Estado:** aceptada
- **Contexto:** contar filas y luego insertar permite superar el límite con peticiones concurrentes.
- **Decisión:** serializar con `SELECT … FROM tenants FOR UPDATE` antes de comprobar el límite.
- **Consecuencias:** las creaciones del mismo tenant se serializan (coste aceptable: es una operación poco frecuente).
- **Verificación:** un test lanza 8 creaciones simultáneas y exige que se creen exactamente 3.
