# Política de seguridad

Este repositorio es un portafolio de proyectos de referencia, no software en producción.
Si encuentras una vulnerabilidad en alguno de ellos, abre un *private vulnerability report*
(pestaña **Security → Report a vulnerability**) en lugar de un issue público.

Los modelos de amenaza y las limitaciones conocidas de cada proyecto están en su propio README
(por ejemplo, almacenamiento de tokens en `localStorage` en Tenantly o la protección anti-SSRF de Pulse).

Dependencias vigiladas con Dependabot; análisis estático con CodeQL (`.github/workflows/codeql.yml`).
