# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): "maqueta esta pieza con estas reglas exactas". Más difíciles que cualquier
# misión de su semana, cronometrados y sin pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]…
# (la mayoría ocultas 🔒) y comprueban estructura, atributos, accesibilidad, reglas CSS y media queries.


def _doc(titulo, cuerpo, css="", cabeza=""):
    estilos = ("  <style>\n" + css.strip("\n") + "\n  </style>\n") if css.strip() else ""
    return ('<!DOCTYPE html>\n<html lang="es">\n<head>\n  <meta charset="UTF-8">\n' + cabeza +
            "  <title>%s</title>\n" % titulo + estilos + "</head>\n<body>\n" + cuerpo.strip("\n") + "\n</body>\n</html>\n")


_VIEWPORT = '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
_INICIO = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Tu desafío</title>
</head>
<body>
  <!-- Maqueta aquí -->
</body>
</html>
"""

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8,
         title="Jefe final: el carnet del explorador",
         statement="""La Sociedad de Exploradores necesita su carnet en HTML puro. Maquétalo con **estas reglas exactas**:

- Documento: `<html lang="es">`, `<meta charset="UTF-8">`, `<meta name="description">` con al menos 20 caracteres y `<title>` exactamente `Carnet del explorador`.
- Todo el contenido va en un `<main>` que contiene un único `<article id="carnet">`.
- Dentro del artículo: el **único** `<h1>` de la página con el texto `Carnet del explorador`; una `<figure>` con `<img src="explorador.jpg">` (`alt` de al menos 15 caracteres, `width="200"`, `height="200"`, `loading="lazy"`) y su `<figcaption>`.
- Una lista de definiciones `<dl>` con **exactamente 3 pares** `<dt>`/`<dd>`: `Nombre`, `Rango` y `Zona` (los `<dt>` llevan justo esos textos).
- Una lista ordenada `<ol class="misiones">` con 3 `<li>`, el primero con un `<strong>`.
- Un párrafo con una abreviatura `<abbr title="...">` (el `title` la explica).
- Un enlace `mailto:base@explora.org` y un enlace interno `#carnet` con texto descriptivo (nada de `aquí` ni `clic`).""",
         starter=_INICIO,
         solution=_doc("Carnet del explorador", """
  <main>
    <article id="carnet">
      <h1>Carnet del explorador</h1>
      <figure>
        <img src="explorador.jpg" alt="Retrato de la exploradora con su mochila" width="200" height="200" loading="lazy">
        <figcaption>Exploradora oficial de la Sociedad</figcaption>
      </figure>
      <dl>
        <dt>Nombre</dt>
        <dd>Lucía Montes</dd>
        <dt>Rango</dt>
        <dd>Guía de montaña</dd>
        <dt>Zona</dt>
        <dd>Cordillera norte</dd>
      </dl>
      <ol class="misiones">
        <li><strong>Mapear</strong> el valle</li>
        <li>Cruzar el río</li>
        <li>Plantar la bandera</li>
      </ol>
      <p>Miembro de la <abbr title="Sociedad de Exploradores Unidos">SEU</abbr> desde 2020.</p>
      <p><a href="mailto:base@explora.org">Escribir a la base</a> o <a href="#carnet">volver al inicio del carnet</a>.</p>
    </article>
  </main>
""", cabeza='  <meta name="description" content="Carnet oficial de un miembro de la Sociedad de Exploradores">\n')),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el horario y la reserva del restaurante",
         statement="""El restaurante *La Cuchara* quiere su horario y su formulario de reservas, con **estas reglas exactas**:

**Tabla** `<table class="horario">`: `<caption>` con `Horario de la semana`; `<thead>` con 4 `<th scope="col">` (`Hora`, `Lunes`, `Martes`, `Miércoles`); `<tbody>` con 3 filas, cada una con un `<th scope="row">` y 3 `<td>`; y un `<tfoot>` cuya única celda `<td>` ocupa 4 columnas (`colspan="4"`).

**Formulario** `<form class="reserva" action="#" method="post">` con un `<fieldset>` y su `<legend>` (`Tu reserva`) que contiene: `nombre` (`type="text"`, `required`, `minlength="3"`); `correo` (`type="email"`, `required`); `fecha` (`type="date"`, `required`); `personas` (`type="number"`, `min="1"`, `max="8"`); `<select name="hora">` con 3 `<option>`; dos radios `name="mesa"` con valores `interior` y `terraza`; `<textarea name="pedido">`; casilla `terminos` (`type="checkbox"`, `required`) y `<button type="submit">`. **Cada** campo con `id`, `name` y su `<label for>`.""",
         starter=_INICIO,
         solution=_doc("Restaurante La Cuchara", """
  <h1>La Cuchara</h1>
  <table class="horario">
    <caption>Horario de la semana</caption>
    <thead>
      <tr><th scope="col">Hora</th><th scope="col">Lunes</th><th scope="col">Martes</th><th scope="col">Miércoles</th></tr>
    </thead>
    <tbody>
      <tr><th scope="row">12:00</th><td>Sopa</td><td>Arroz</td><td>Pasta</td></tr>
      <tr><th scope="row">14:00</th><td>Pollo</td><td>Pescado</td><td>Carne</td></tr>
      <tr><th scope="row">20:00</th><td>Ensalada</td><td>Tacos</td><td>Pizza</td></tr>
    </tbody>
    <tfoot>
      <tr><td colspan="4">Domingos cerrado</td></tr>
    </tfoot>
  </table>
  <form class="reserva" action="#" method="post">
    <fieldset>
      <legend>Tu reserva</legend>
      <p><label for="nombre">Nombre</label> <input type="text" id="nombre" name="nombre" required minlength="3"></p>
      <p><label for="correo">Correo</label> <input type="email" id="correo" name="correo" required></p>
      <p><label for="fecha">Fecha</label> <input type="date" id="fecha" name="fecha" required></p>
      <p><label for="personas">Personas</label> <input type="number" id="personas" name="personas" min="1" max="8"></p>
      <p>
        <label for="hora">Hora</label>
        <select id="hora" name="hora">
          <option>12:00</option>
          <option>14:00</option>
          <option>20:00</option>
        </select>
      </p>
      <p>
        <input type="radio" id="mesa-interior" name="mesa" value="interior"> <label for="mesa-interior">Interior</label>
        <input type="radio" id="mesa-terraza" name="mesa" value="terraza"> <label for="mesa-terraza">Terraza</label>
      </p>
      <p><label for="pedido">Pedido especial</label> <textarea id="pedido" name="pedido"></textarea></p>
      <p><input type="checkbox" id="terminos" name="terminos" required> <label for="terminos">Acepto las condiciones</label></p>
      <button type="submit">Reservar</button>
    </fieldset>
  </form>
""")),
    dict(id="D3", week=3, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: la guerra de especificidad del club",
         statement="""Construye la página del club y **gana todas las batallas de especificidad sin `!important`**.

**HTML** (semántico): un enlace de salto `<a class="salto" href="#contenido">` como primer hijo del `<body>`; `<header>` con el único `<h1>` y un `<nav aria-label="Menú principal">` con 3 enlaces, **el segundo con `class="activo"`**; `<main id="contenido">` con dos `<section>` etiquetadas con `aria-labelledby` (`noticias-t` y `agenda-t`, que son los `id` de sus `<h2>`); en la primera sección, un `<p class="aviso">`, un `<p id="destacado" class="aviso">` y un `<p>` normal; `<footer>` con un `<p>`.

**CSS exacto** (cada regla con su valor): `a` con `color: #0b5fff`; `nav a` con `color: #ffffff`; `nav a.activo` con `color: gold` y `font-weight: 700`; `main p` con `color: #333`; `p.aviso` con `color: crimson`; `main #destacado` con `color: navy` (¡gana el id!); `a:hover` con `text-decoration: underline`; `a:focus-visible` con `outline: 3px solid #0b5fff`; `.salto` con `position: absolute` y `top: -40px`. Nada de `!important`.""",
         starter=_INICIO,
         solution=_doc("Club de lectura", """
  <a class="salto" href="#contenido">Saltar al contenido</a>
  <header>
    <h1>Club de lectura</h1>
    <nav aria-label="Menú principal">
      <a href="#noticias-t">Noticias</a>
      <a class="activo" href="#agenda-t">Agenda</a>
      <a href="#contacto">Contacto</a>
    </nav>
  </header>
  <main id="contenido">
    <section aria-labelledby="noticias-t">
      <h2 id="noticias-t">Noticias</h2>
      <p class="aviso">Nueva sede abierta.</p>
      <p id="destacado" class="aviso">Cambio de horario el jueves.</p>
      <p>Seguimos leyendo cada jueves.</p>
    </section>
    <section aria-labelledby="agenda-t">
      <h2 id="agenda-t">Agenda</h2>
      <p>Jueves 18:00, sala principal.</p>
    </section>
  </main>
  <footer>
    <p id="contacto">Club de lectura, 2026.</p>
  </footer>
""", css="""
    a { color: #0b5fff; }
    nav a { color: #ffffff; }
    nav a.activo { color: gold; font-weight: 700; }
    main p { color: #333; }
    p.aviso { color: crimson; }
    main #destacado { color: navy; }
    a:hover { text-decoration: underline; }
    a:focus-visible { outline: 3px solid #0b5fff; }
    .salto { position: absolute; top: -40px; }
""")),
    dict(id="D4", week=4, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la tarjeta de producto perfecta",
         statement="""El diseñador te manda las medidas de una tarjeta de producto. Respétalas **al píxel**.

**HTML:** `<article class="producto">` con: `<img src="zapato.jpg" alt="...">` (con `alt`), `<h2 class="producto__titulo">`, `<p class="producto__precio">`, `<p class="producto__texto">` y `<a class="producto__boton" href="#comprar">` con el texto `Comprar ahora`. Sin atributos `style`.

**CSS exacto:**
- `body`: `font-family` que termine en `sans-serif`, `margin: 0`, `background-color: #f1faee`.
- `.producto`: `width: 320px`, `padding: 20px`, `border: 1px solid #ddd`, `border-radius: 16px`, `box-sizing: border-box`, `margin: 24px auto`, `background-color: #ffffff`.
- `.producto img`: `display: block`, `width: 100%`, `height: auto`.
- `.producto__titulo`: `font-size: 1.25rem`, `margin: 12px 0 4px`, `color: #1d3557`.
- `.producto__precio`: `font-size: 1.5rem`, `font-weight: 700`, `color: #e63946`, `margin: 0 0 8px`.
- `.producto__texto`: `line-height: 1.5`, `color: #555`.
- `.producto__boton`: `display: inline-block`, `padding: 10px 18px`, `background-color: #1d3557`, `color: #ffffff`, `border-radius: 8px`, `text-decoration: none`.
- `.producto__boton:hover`: `background-color: #457b9d`.""",
         starter=_INICIO,
         solution=_doc("Tarjeta de producto", """
  <article class="producto">
    <img src="zapato.jpg" alt="Zapato deportivo azul con suela blanca">
    <h2 class="producto__titulo">Zapato Trote</h2>
    <p class="producto__precio">$49.90</p>
    <p class="producto__texto">Ligero, cómodo y resistente al agua para tus caminatas diarias.</p>
    <a class="producto__boton" href="#comprar">Comprar ahora</a>
  </article>
""", css="""
    body { font-family: "Segoe UI", Arial, sans-serif; margin: 0; background-color: #f1faee; }
    .producto {
      width: 320px;
      padding: 20px;
      border: 1px solid #ddd;
      border-radius: 16px;
      box-sizing: border-box;
      margin: 24px auto;
      background-color: #ffffff;
    }
    .producto img { display: block; width: 100%; height: auto; }
    .producto__titulo { font-size: 1.25rem; margin: 12px 0 4px; color: #1d3557; }
    .producto__precio { font-size: 1.5rem; font-weight: 700; color: #e63946; margin: 0 0 8px; }
    .producto__texto { line-height: 1.5; color: #555; }
    .producto__boton {
      display: inline-block;
      padding: 10px 18px;
      background-color: #1d3557;
      color: #ffffff;
      border-radius: 8px;
      text-decoration: none;
    }
    .producto__boton:hover { background-color: #457b9d; }
""")),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el tablero con ventana flotante",
         statement="""Maqueta un tablero de tareas con ventana emergente, con **estas reglas exactas**.

**HTML:** `<header class="cabecera">`; `<main class="tablero">` con tres `<section class="columna">` (cada una con un `<h2>` y dos `<div class="tarea">`; la primera tarea de la primera columna lleva también un `<span class="etiqueta">`); un `<div class="fondo">` y un `<div class="modal" role="dialog" aria-label="Nueva tarea">` con un `<button class="cerrar">`.

**CSS exacto:**
- `.cabecera`: `position: sticky`, `top: 0`, `z-index: 100`.
- `.tablero`: `display: flex`, `gap: 16px`, `align-items: flex-start`, `flex-wrap: wrap`.
- `.columna`: `flex: 1 1 220px`, `position: relative`.
- `.tarea`: `display: block`, `margin: 8px 0`.
- `.etiqueta`: `position: absolute`, `top: -8px`, `right: -8px`.
- `.fondo`: `position: fixed`, `top: 0`, `left: 0`, `width: 100%`, `height: 100%`, `z-index: 900`.
- `.modal`: `position: fixed`, `top: 50%`, `left: 50%`, `transform: translate(-50%, -50%)`, `z-index: 1000`.
- `.cerrar`: `position: absolute`, `top: 8px`, `right: 8px`.
- `.modal` además `display: none` (empieza cerrado) y `.fondo` también `display: none`.""",
         starter=_INICIO,
         solution=_doc("Tablero", """
  <header class="cabecera">Tablero de tareas</header>
  <main class="tablero">
    <section class="columna">
      <h2>Por hacer</h2>
      <div class="tarea"><span class="etiqueta">Nuevo</span>Comprar pan</div>
      <div class="tarea">Llamar al banco</div>
    </section>
    <section class="columna">
      <h2>En curso</h2>
      <div class="tarea">Escribir informe</div>
      <div class="tarea">Revisar correo</div>
    </section>
    <section class="columna">
      <h2>Hecho</h2>
      <div class="tarea">Regar plantas</div>
      <div class="tarea">Pagar luz</div>
    </section>
  </main>
  <div class="fondo"></div>
  <div class="modal" role="dialog" aria-label="Nueva tarea">
    <button class="cerrar">Cerrar</button>
    <p>Crear una tarea nueva</p>
  </div>
""", css="""
    .cabecera { position: sticky; top: 0; z-index: 100; background: #264653; color: #fff; padding: 12px; }
    .tablero { display: flex; gap: 16px; align-items: flex-start; flex-wrap: wrap; padding: 16px; }
    .columna { flex: 1 1 220px; position: relative; background: #f1f1f1; padding: 12px; }
    .tarea { display: block; margin: 8px 0; background: #fff; padding: 8px; }
    .etiqueta { position: absolute; top: -8px; right: -8px; background: gold; padding: 2px 8px; }
    .fondo { position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: 900; background: rgba(0, 0, 0, 0.5); display: none; }
    .modal { position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%); z-index: 1000; background: #fff; padding: 24px; display: none; }
    .cerrar { position: absolute; top: 8px; right: 8px; }
""")),
    dict(id="D6", week=6, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la galería que se adapta a todo",
         statement="""Una galería **mobile first** con tres puntos de diseño. Reglas exactas:

**HTML:** meta `viewport` (`width=device-width, initial-scale=1`); `<main class="galeria">` con 8 `<figure class="foto">` (la primera también con la clase `destacada`), cada una con una `<img>` con `alt` y un `<figcaption>`; y un `<footer class="pie">` con un `<nav aria-label="Redes">` de 2 enlaces.

**CSS exacto:**
- Base (móvil, sin media query): `.galeria` con `display: grid`, `grid-template-columns: 1fr` y `gap: 12px`; `img` con `max-width: 100%` y `height: auto`; `.pie nav` con `display: flex`, `flex-direction: column` y `gap: 8px`.
- `@media (min-width: 700px)`: `.galeria` con `grid-template-columns: repeat(2, 1fr)`; `.foto.destacada` con `grid-column: span 2`; `.pie nav` con `flex-direction: row`.
- `@media (min-width: 1000px)`: `.galeria` con `grid-template-columns: repeat(4, 1fr)` y `max-width: 1100px` y `margin: 0 auto`.""",
         starter=_INICIO,
         solution=_doc("Galería adaptable", """
  <main class="galeria">
    <figure class="foto destacada"><img src="f1.jpg" alt="Montaña con nieve" width="400" height="300"><figcaption>Montaña</figcaption></figure>
    <figure class="foto"><img src="f2.jpg" alt="Lago al amanecer" width="400" height="300"><figcaption>Lago</figcaption></figure>
    <figure class="foto"><img src="f3.jpg" alt="Bosque de pinos" width="400" height="300"><figcaption>Bosque</figcaption></figure>
    <figure class="foto"><img src="f4.jpg" alt="Playa tranquila" width="400" height="300"><figcaption>Playa</figcaption></figure>
    <figure class="foto"><img src="f5.jpg" alt="Desierto con dunas" width="400" height="300"><figcaption>Desierto</figcaption></figure>
    <figure class="foto"><img src="f6.jpg" alt="Cascada entre rocas" width="400" height="300"><figcaption>Cascada</figcaption></figure>
    <figure class="foto"><img src="f7.jpg" alt="Campo de flores" width="400" height="300"><figcaption>Campo</figcaption></figure>
    <figure class="foto"><img src="f8.jpg" alt="Ciudad de noche" width="400" height="300"><figcaption>Ciudad</figcaption></figure>
  </main>
  <footer class="pie">
    <nav aria-label="Redes">
      <a href="#instagram">Instagram</a>
      <a href="#youtube">YouTube</a>
    </nav>
  </footer>
""", css="""
    .galeria { display: grid; grid-template-columns: 1fr; gap: 12px; }
    .foto { margin: 0; }
    img { max-width: 100%; height: auto; }
    .pie nav { display: flex; flex-direction: column; gap: 8px; }
    @media (min-width: 700px) {
      .galeria { grid-template-columns: repeat(2, 1fr); }
      .foto.destacada { grid-column: span 2; }
      .pie nav { flex-direction: row; }
    }
    @media (min-width: 1000px) {
      .galeria { grid-template-columns: repeat(4, 1fr); max-width: 1100px; margin: 0 auto; }
    }
""", cabeza=_VIEWPORT)),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el tema claro-oscuro con carga animada",
         statement="""Un panel con **tema claro/oscuro** y un indicador de carga. Reglas exactas:

**HTML:** `<main class="panel">` con un `<h1 class="panel__titulo">`, un `<p class="panel__texto">`, un `<a class="boton" href="#">` y un `<div class="cargando" role="status" aria-label="Cargando">`.

**CSS exacto:**
- `:root` define `--bg: #ffffff`, `--texto: #1b1b1b`, `--acento: #e63946`, `--radio: 12px` y `--espacio: 16px`.
- `@media (prefers-color-scheme: dark)` redefine dentro de `:root`: `--bg: #121212` y `--texto: #f1f1f1`.
- `body`: `background-color: var(--bg)` y `color: var(--texto)`.
- `.panel`: `padding: var(--espacio)` y `border-radius: var(--radio)`.
- `.boton`: `background-color: var(--acento)`, `color: var(--btn-texto, #fff)` (con respaldo), `padding: var(--espacio)`, `transition: transform 0.2s ease`.
- `.boton:hover`: `transform: translateY(-3px)`; `.boton:focus-visible`: `outline: 3px solid var(--acento)`.
- `@keyframes girar` (de `rotate(0deg)` a `rotate(360deg)`) usada por `.cargando` con `animation: girar 1.2s linear infinite`.
- `@media (prefers-reduced-motion: reduce)`: `.cargando` con `animation: none` y `.boton` con `transition: none`.""",
         starter=_INICIO,
         solution=_doc("Panel con tema", """
  <main class="panel">
    <h1 class="panel__titulo">Panel de control</h1>
    <p class="panel__texto">Tus datos se están sincronizando.</p>
    <a class="boton" href="#">Reintentar</a>
    <div class="cargando" role="status" aria-label="Cargando"></div>
  </main>
""", css="""
    :root {
      --bg: #ffffff;
      --texto: #1b1b1b;
      --acento: #e63946;
      --radio: 12px;
      --espacio: 16px;
    }
    @media (prefers-color-scheme: dark) {
      :root { --bg: #121212; --texto: #f1f1f1; }
    }
    body { background-color: var(--bg); color: var(--texto); }
    .panel { padding: var(--espacio); border-radius: var(--radio); }
    .boton {
      display: inline-block;
      background-color: var(--acento);
      color: var(--btn-texto, #fff);
      padding: var(--espacio);
      transition: transform 0.2s ease;
    }
    .boton:hover { transform: translateY(-3px); }
    .boton:focus-visible { outline: 3px solid var(--acento); }
    @keyframes girar {
      from { transform: rotate(0deg); }
      to { transform: rotate(360deg); }
    }
    .cargando { width: 32px; height: 32px; border: 4px solid var(--acento); animation: girar 1.2s linear infinite; }
    @media (prefers-reduced-motion: reduce) {
      .cargando { animation: none; }
      .boton { transition: none; }
    }
""")),
    dict(id="D8", week=8, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la landing accesible de Cocina fácil",
         statement="""Tu landing final: bonita, responsive **y accesible**. Reglas exactas:

**HTML:** meta `viewport`; un enlace de salto `<a class="salto" href="#contenido">`; `<header class="cabecera">` con un `<nav aria-label="Menú principal">` de 3 enlaces (el primero con `aria-current="page"`); `<main id="contenido">` con: `<section class="hero">` (único `<h1>`, un `<p>` y un `<a class="boton">`), `<section class="beneficios" aria-labelledby="beneficios-t">` con un `<h2 id="beneficios-t">` y 3 `<article class="beneficio">` (cada uno con `<h3>` y `<p>`), una `<section class="faq">` con **3** `<details>` cada uno con su `<summary>`, y una `<section id="registro">` con un `<form action="#" method="post">` con un campo `email` (`type="email"`, `required`, `id`, `name="email"` y su `<label for>`) y un botón `submit`; `<footer>` con un párrafo. Sin atributos `style`.

**CSS exacto:** `:root` con `--color-principal` y `--espacio`; `* { box-sizing: border-box }`; `.hero` con `background: var(--color-principal)`; `.beneficios` con `display: grid`, `grid-template-columns: 1fr` y `gap: var(--espacio)`; `@media (min-width: 600px)`: `.beneficios` en `repeat(2, 1fr)`; `@media (min-width: 900px)`: `.beneficios` en `repeat(3, 1fr)`; `.boton` con `transition: transform 0.3s ease` y `.boton:hover` con `transform: translateY(-2px)`; `:focus-visible` con `outline: 3px solid #0b5fff`; `.salto` con `position: absolute` y `top: -40px`; `@media (prefers-reduced-motion: reduce)`: `.boton` con `transition: none`.""",
         starter=_INICIO,
         solution=_doc("Cocina fácil", """
  <a class="salto" href="#contenido">Saltar al contenido</a>
  <header class="cabecera">
    <nav aria-label="Menú principal">
      <a href="#contenido" aria-current="page">Inicio</a>
      <a href="#beneficios-t">Beneficios</a>
      <a href="#registro">Registro</a>
    </nav>
  </header>
  <main id="contenido">
    <section class="hero">
      <h1>Cocina fácil en casa</h1>
      <p>Recetas rápidas para cada día.</p>
      <a class="boton" href="#registro">Quiero recibirlas</a>
    </section>
    <section class="beneficios" aria-labelledby="beneficios-t">
      <h2 id="beneficios-t">Por qué te gustará</h2>
      <article class="beneficio"><h3>Rápidas</h3><p>Listas en 20 minutos.</p></article>
      <article class="beneficio"><h3>Baratas</h3><p>Ingredientes de siempre.</p></article>
      <article class="beneficio"><h3>Ricas</h3><p>Sabor casero.</p></article>
    </section>
    <section class="faq">
      <details><summary>¿Necesito experiencia?</summary><p>No, empiezas desde cero.</p></details>
      <details><summary>¿Cuánto cuesta?</summary><p>Es gratis.</p></details>
      <details><summary>¿Cada cuánto llegan?</summary><p>Una receta por semana.</p></details>
    </section>
    <section id="registro">
      <h2>Recibe una receta por semana</h2>
      <form action="#" method="post">
        <label for="email">Tu correo</label>
        <input type="email" id="email" name="email" required>
        <button type="submit" class="boton">Suscribirme</button>
      </form>
    </section>
  </main>
  <footer><p>2026 Cocina fácil</p></footer>
""", css="""
    :root { --color-principal: #e76f51; --espacio: 16px; }
    * { box-sizing: border-box; }
    .salto { position: absolute; top: -40px; }
    .hero { background: var(--color-principal); color: #fff; padding: 48px var(--espacio); text-align: center; }
    .beneficios { display: grid; grid-template-columns: 1fr; gap: var(--espacio); }
    .boton { display: inline-block; background: #264653; color: #fff; padding: 10px 20px; border: 0; transition: transform 0.3s ease; }
    .boton:hover { transform: translateY(-2px); }
    :focus-visible { outline: 3px solid #0b5fff; }
    @media (min-width: 600px) {
      .beneficios { grid-template-columns: repeat(2, 1fr); }
    }
    @media (min-width: 900px) {
      .beneficios { grid-template-columns: repeat(3, 1fr); }
    }
    @media (prefers-reduced-motion: reduce) {
      .boton { transition: none; }
    }
""", cabeza=_VIEWPORT)),
]
