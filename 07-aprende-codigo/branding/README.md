# Marca de Bilsop Solutions (para los documentos)

Todo lo de esta carpeta sale del sitio oficial **https://bilsopsolutions.com** (Guayaquil, Ecuador; «desarrollo de software a medida, inteligencia artificial y consultoría cloud»; contacto support@bilsopsolutions.com), consultado el 2026-10-10. No se dibujó ni se recreó nada.

| Archivo | Origen | Tamaño |
|---|---|---|
| `bilsopsolutions.com_assets-img-logo.jpeg` | `https://bilsopsolutions.com/assets/img/logo.jpeg` (el logo que usa la página) | 670 × 541 px, JPEG, fondo gris muy claro |
| `bilsopsolutions.com_logo2.png` | `https://bilsopsolutions.com/logo2.png` (icono del sitio) | 250 × 202 px (el mismo que ya traía la aplicación; no se usa en impresos) |

El sitio **no publica un SVG**. El JPEG de 670 px es la mejor versión disponible: a 55–60 mm de ancho en una hoja A4 equivale a unos 280–310 ppp, suficiente para imprimir; **no se debe ampliar más**.

## Colores (`paleta.json`)
Variables CSS reales del sitio: violeta `#7B61FF` (primario), rosa `#FF6FB1` (secundario), celeste `#0EA5E9` (acento), oscuro `#0F172A`, claro `#F0F9FF` y el degradado `135deg, #7B61FF → #FF6FB1 → #0EA5E9` (el mismo que ya usa la aplicación Chrono). El logo en sí usa azul `≈ #0868D8`, magenta `≈ #B808C8` y gris `≈ #989898`.

## Tipografía
El sitio usa **Inter** (Google Fonts, licencia SIL Open Font License 1.1, libre). Los archivos `fuentes/Inter-*.ttf` son esa fuente; © The Inter Project Authors, https://openfontlicense.org.

## Cómo se usa
`preparar_logo.py` deriva `logo-fondo-transparente.png` (solo vuelve transparente el fondo casi blanco del JPEG; no cambia ningún color ni amplía nada). `documentacion/generar_pdfs.py` usa ese logo, la paleta y la tipografía Inter en la portada, el pie y los títulos de los PDF. El logo es para fondos claros.
