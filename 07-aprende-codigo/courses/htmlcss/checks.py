# -*- coding: utf-8 -*-
# Revisión automática básica por lección: (etiqueta, expresión regular, mínimo de coincidencias).
# Se aplica al código del estudiante sin comentarios (el calificador quita // y /* */, ojo con las URLs fuera de comillas).

CHECKS = {
    "1.1": [
        ("Abre y cierra `<h1>`", r"<h1[^>]*>[\s\S]*</h1>", 1),
        ("Tiene al menos un párrafo", r"<p[\s>]", 1),
    ],
    "1.2": [
        ("Usa `<strong>`", r"<strong>", 1),
        ("Usa `<em>`", r"<em>", 1),
        ("Usa `<blockquote>`", r"<blockquote[\s>]", 1),
        ("Usa `<abbr>` y `<code>`", r"<(abbr|code)[\s>]", 2),
    ],
    "1.3": [
        ("Tiene un enlace `<a href>`", r"<a\s[^>]*href=", 2),
        ("Tiene una imagen con `alt`", r"<img\s[^>]*alt=", 1),
        ("Usa `rel=\"noopener\"`", r"rel=[\"']noopener", 1),
        ("Usa `<figure>` y `<figcaption>`", r"<(figure|figcaption)[\s>]", 2),
        ("Usa `loading=\"lazy\"`", r"loading=[\"']lazy", 1),
    ],
    "2.1": [
        ("Usa `<ul>` y `<ol>`", r"<(ul|ol)[\s>]", 2),
        ("Usa `<thead>` y `<tbody>`", r"<(thead|tbody)[\s>]", 2),
        ("Usa `<caption>`", r"<caption>", 1),
        ("Usa `<dl>`, `<tfoot>` y `colspan`", r"<(dl|tfoot)[\s>]|colspan=", 3),
    ],
    "2.2": [
        ("Usa `<form>`", r"<form[\s>]", 1),
        ("Tiene `<label for>`", r"<label\s[^>]*for=", 3),
        ("Usa `required`", r"\brequired\b", 1),
        ("Usa `<fieldset>` y `<legend>`", r"<(fieldset|legend)[\s>]", 2),
        ("Usa `<input type=\"radio\">`", r"type=[\"']radio", 2),
    ],
    "3.1": [
        ("Usa `<header>`, `<nav>`, `<main>` y `<footer>`", r"<(header|nav|main|footer)[\s>]", 4),
        ("Usa `aria-label`", r"aria-label=", 1),
    ],
    "3.2": [
        ("Escribe CSS dentro de `<style>`", r"<style>[\s\S]*\{", 1),
        ("Usa un selector de clase", r"\.destacado\s*\{", 1),
        ("Usa un selector de id", r"#titulo\s*\{", 1),
        ("Usa el combinador hijo `>`", r"ul\s*>\s*li", 1),
        ("`#titulo` está escrito antes que `h1`", r"#titulo\s*\{[^}]*\}[\s\S]*\bh1\s*\{", 1),
        ("Define también la regla de `h1` en `black`", r"\bh1\s*\{[^}]*black", 1),
        ("Sin `!important`", r"^(?![\s\S]*!important)", 1),
    ],
    "4.1": [
        ("Usa `font-family`", r"font-family\s*:", 1),
        ("Usa `line-height`", r"line-height\s*:", 1),
        ("Usa `rem`", r"\d\s*rem\b", 1),
        ("Usa colores en hexadecimal", r"#[0-9a-fA-F]{3,6}\b", 4),
        ("Define `a:hover`", r"a:hover\s*\{", 1),
    ],
    "4.2": [
        ("Usa `padding`, `border` y `margin`", r"\b(padding|border|margin)\s*:", 3),
        ("Usa `box-sizing`", r"box-sizing\s*:", 1),
        ("Define `.tarjeta h2` y `.tarjeta p`", r"\.tarjeta\s+(h2|p)\s*\{", 2),
        ("Sin atributos `style`", r"^(?![\s\S]*\sstyle=)", 1),
    ],
    "5.1": [
        ("Usa `position`", r"position\s*:", 3),
        ("Usa `display`", r"display\s*:", 2),
        ("Usa `z-index`", r"z-index\s*:", 2),
        ("Usa `fixed` y `sticky`", r"position\s*:\s*(fixed|sticky)", 2),
    ],
    "5.2": [
        ("Usa `display: flex`", r"display\s*:\s*flex", 1),
        ("Usa `justify-content` y `align-items`", r"(justify-content|align-items)\s*:", 2),
        ("Usa `flex-wrap` y `gap`", r"(flex-wrap|gap)\s*:", 2),
    ],
    "6.1": [
        ("Usa `display: grid`", r"display\s*:\s*grid", 1),
        ("Usa `repeat` o `fr`", r"repeat\s*\(|\dfr\b", 1),
        ("Usa `grid-column` y `grid-row`", r"grid-(column|row)\s*:", 3),
    ],
    "6.2": [
        ("Incluye la meta `viewport`", r"name=[\"']viewport", 1),
        ("Usa `@media`", r"@media", 1),
        ("Dos puntos de quiebre `min-width`", r"@media\s*\(\s*min-width", 2),
    ],
    "7.1": [
        ("Define variables con `--`", r"--[\w-]+\s*:", 2),
        ("Usa `var()`", r"var\s*\(", 3),
        ("Usa un valor de respaldo en `var()`", r"var\s*\(--[\w-]+\s*,", 1),
        ("Usa `prefers-color-scheme`", r"prefers-color-scheme", 1),
    ],
    "7.2": [
        ("Usa `transition`", r"transition\s*:", 1),
        ("Usa `:hover`", r":hover", 1),
        ("Usa `@keyframes`", r"@keyframes", 1),
        ("Define dos `@keyframes`", r"@keyframes\s+\w+", 2),
        ("Respeta `prefers-reduced-motion`", r"prefers-reduced-motion", 1),
    ],
    "8.1": [
        ("Usa nombres BEM con `__`", r"tarjeta__\w+", 2),
        ("Usa `:focus-visible`", r":focus-visible", 1),
        ("Usa `prefers-reduced-motion`", r"prefers-reduced-motion", 1),
    ],
    "8.2": [
        ("Usa `<nav aria-label>`", r"<nav[^>]*aria-label=", 1),
        ("Usa `@media`", r"@media", 1),
        ("Usa `transition`", r"transition\s*:", 1),
        ("Usa `aria-current`", r"aria-current=", 1),
        ("Usa `aria-expanded` y `aria-controls`", r"aria-(expanded|controls)=", 2),
    ],
    "8.3": [
        ("Usa `<header>`, `<main>` y `<footer>`", r"<(header|main|footer)[\s>]", 3),
        ("Usa variables con `var()`", r"var\s*\(--", 1),
        ("Usa Grid y `@media`", r"display\s*:\s*grid[\s\S]*@media|@media[\s\S]*display\s*:\s*grid", 1),
        ("Respeta `prefers-reduced-motion`", r"prefers-reduced-motion", 1),
        ("Usa `aria-labelledby`", r"aria-labelledby=", 1),
    ],
}
