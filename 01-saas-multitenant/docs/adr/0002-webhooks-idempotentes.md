# ADR 0002 — Webhooks de Stripe verificados e idempotentes

- **Estado:** aceptada
- **Contexto:** Stripe reintenta entregas y puede enviar un evento más de una vez.
- **Decisión:** verificar `Stripe-Signature` (HMAC-SHA256, comparación en tiempo constante, tolerancia de 5 min) sobre el body crudo, y registrar el evento con `INSERT … ON CONFLICT DO NOTHING` en la **misma transacción** que su efecto.
- **Consecuencias:** si el efecto falla, el evento no queda marcado y Stripe reintenta; si llega duplicado, se responde 200 sin reprocesar.
- **Limitación conocida:** los eventos pueden llegar desordenados. Un handler de producción debería comparar `event.created` o releer la suscripción desde la API de Stripe antes de aplicarla.
