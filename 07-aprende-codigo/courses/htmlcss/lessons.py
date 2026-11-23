# -*- coding: utf-8 -*-
# Fuente única del curso de HTML y CSS. Cada lección: teoría, código de ejemplo, ejercicio, solución y quiz.
# Las salidas de ejemplo se generan con:  python tools/generar_salidas.py htmlcss

WEEKS = [
    (1, "Estructura y texto", "El esqueleto de una página, títulos, párrafos, enlaces e imágenes."),
    (2, "Listas, tablas y formularios", "Organizar datos y recibir información del usuario."),
    (3, "Semántica y selectores", "Etiquetas con significado, accesibilidad y la cascada de CSS."),
    (4, "Color, texto y cajas", "Colores, tipografía y el modelo de caja."),
    (5, "Layout", "Display, posicionamiento y Flexbox."),
    (6, "Grid y responsive", "Cuadrículas y páginas que se adaptan a cualquier pantalla."),
    (7, "CSS moderno", "Variables CSS, transiciones y animaciones."),
    (8, "Buenas prácticas y proyecto", "Código limpio, un componente real y tu landing page final."),
]

LESSONS = []


def L(**kw):
    LESSONS.append(kw)


def doc(body, css="", title="Mi página", viewport=False):
    """Documento HTML5 completo (solo para escribir las lecciones con menos repetición)."""
    head = '  <meta charset="UTF-8">\n'
    if viewport:
        head += '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
    head += "  <title>%s</title>\n" % title
    if css.strip():
        head += "  <style>\n" + "\n".join(("    " + l if l.strip() else l) for l in css.strip("\n").splitlines()) + "\n  </style>\n"
    b = "\n".join(("  " + l if l.strip() else l) for l in body.strip("\n").splitlines())
    return '<!DOCTYPE html>\n<html lang="es">\n<head>\n' + head + "</head>\n<body>\n" + b + "\n</body>\n</html>\n"


# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Estructura de un documento HTML",
  ideas=[
    "**HTML** describe el contenido de una página con **etiquetas** como `<p>` o `<h1>`. Casi siempre una etiqueta se abre `<p>` y se cierra `</p>`.",
    "Todo documento empieza con `<!DOCTYPE html>` y se envuelve en `<html lang=\"es\">`. El atributo `lang` ayuda a los lectores de pantalla y a los traductores.",
    "`<head>` guarda lo que no se ve en la página: `<meta charset=\"UTF-8\">` (para las tildes) y `<title>` (el nombre de la pestaña).",
    "`<body>` guarda lo que sí se ve. Las etiquetas se anidan y se cierran en orden inverso: la última en abrir es la primera en cerrar.",
    "Los **comentarios** `<!-- así -->` no se muestran. Y un consejo: sangra (indenta) tu código para ver la estructura de un vistazo.",
  ],
  code=doc("<h1>¡Hola, web!</h1>\n<p>Esta es mi primera página con HTML.</p>", title="Hola, web"),
  exercise="Completa el documento: pon el `<title>` **Mi primera página**, un `<h1>` con tu nombre y al menos un párrafo `<p>` que cuente algo sobre ti. Mantén `lang` y `meta charset`.",
  solution=doc("<h1>Ana Pérez</h1>\n<p>Me encanta construir páginas web y aprender cosas nuevas.</p>\n<p>Mi meta: crear mi propia tienda en línea.</p>",
               title="Mi primera página"),
  quiz=[
    ("¿Para qué sirve `<!DOCTYPE html>`?",
     ["Para poner el título", "Para indicar al navegador que el documento es HTML5", "Para cargar imágenes", "Para comentar el código"], 1,
     "Es la primera línea: le dice al navegador que use el modo estándar (HTML5) y no el modo antiguo."),
    ("¿Dónde se escribe lo que el usuario ve en la página?",
     ["En `<head>`", "En `<title>`", "En `<body>`", "En `<meta>`"], 2,
     "`<body>` contiene el contenido visible; `<head>` guarda información sobre la página."),
  ])

L(week=1, id="1.2", title="Texto y semántica básica",
  ideas=[
    "Los encabezados van de `<h1>` (el más importante) a `<h6>`. Úsalos por **jerarquía**, no por tamaño: tendrás un solo `<h1>` por página.",
    "`<p>` es un párrafo. `<br>` hace un salto de línea y `<hr>` dibuja una línea separadora; ninguna de las dos lleva cierre.",
    "`<strong>` marca importancia (se ve en negrita) y `<em>` marca énfasis (cursiva). Significan algo, a diferencia de `<b>` e `<i>`, que solo cambian el aspecto.",
    "`<blockquote>` es una cita larga y `<code>` fragmentos de código. Elegir la etiqueta por su significado ayuda a buscadores y lectores de pantalla.",
  ],
  code=doc("""<h1>Mi blog de cocina</h1>
<h2>Receta del día</h2>
<p>Hoy preparamos <strong>arepas</strong> muy <em>crujientes</em>.</p>
<hr>
<blockquote>La cocina es amor hecho comida.</blockquote>""", title="Blog de cocina"),
  exercise="Escribe un mini artículo: un `<h1>`, **dos** `<h2>`, **tres** párrafos, al menos un `<strong>`, un `<em>` y un `<blockquote>`.",
  solution=doc("""<h1>Cómo estudiar mejor</h1>
<h2>Organiza tu tiempo</h2>
<p>Estudiar <strong>un poco cada día</strong> funciona mejor que una maratón.</p>
<p>Define horarios y respétalos.</p>
<h2>Descansa</h2>
<p>Tu cerebro aprende <em>mientras descansa</em>, así que duerme bien.</p>
<blockquote>Lo que se hace con constancia, se logra.</blockquote>""", title="Cómo estudiar mejor"),
  quiz=[
    ("¿Cuántos `<h1>` debería tener una página normalmente?",
     ["Ninguno", "Uno", "Uno por párrafo", "Los que quieras"], 1,
     "El `<h1>` es el título principal: uno solo mantiene clara la jerarquía."),
    ("¿Qué diferencia a `<strong>` de `<b>`?",
     ["Ninguna", "`<strong>` indica importancia con significado", "`<b>` es más nuevo", "`<strong>` no se ve en negrita"], 1,
     "`<strong>` dice que el texto es importante; `<b>` solo lo pone en negrita sin significado."),
  ])

L(week=1, id="1.3", title="Enlaces e imágenes",
  ideas=[
    "`<a href=\"destino\">texto</a>` crea un enlace. El texto debe decir a dónde lleva: evita \"haz clic aquí\".",
    "`href` puede ser una URL completa, una ruta de tu proyecto o un ancla interna como `#contacto`, que salta al elemento con `id=\"contacto\"`.",
    "`target=\"_blank\"` abre en otra pestaña; añade siempre `rel=\"noopener\"` para que la página nueva no controle a la tuya.",
    "`<img src=\"foto.jpg\" alt=\"descripción\">` muestra una imagen. El atributo `alt` es obligatorio en la práctica: lo lee el lector de pantalla y se muestra si la imagen no carga.",
    "Con `width` y `height` reservas el espacio de la imagen y evitas que la página dé saltos al cargar.",
  ],
  code=doc("""<h1>Mi portafolio</h1>
<img src="foto.jpg" alt="Retrato de Ana sonriendo" width="200">
<p>Mira mi <a href="https://example.com" target="_blank" rel="noopener">sitio de ejemplo</a>.</p>
<p><a href="#contacto">Ir al contacto</a></p>
<h2 id="contacto">Contacto</h2>
<p>Escríbeme cuando quieras.</p>""", title="Portafolio"),
  exercise="Crea una página con: un enlace a `https://example.com` que abra en otra pestaña con `rel=\"noopener\"`, una imagen `foto.jpg` con `alt` descriptivo y `width=\"300\"`, un enlace interno `#contacto` y un elemento con `id=\"contacto\"`.",
  solution=doc("""<h1>Viajes</h1>
<img src="foto.jpg" alt="Playa al atardecer con palmeras" width="300">
<p>Más ideas en <a href="https://example.com" target="_blank" rel="noopener">este sitio</a>.</p>
<p><a href="#contacto">Saltar al contacto</a></p>
<h2 id="contacto">Contacto</h2>
<p>Escríbeme a hola@ejemplo.com</p>""", title="Viajes"),
  quiz=[
    ("¿Para qué sirve el atributo `alt` de una imagen?",
     ["Para cambiar su tamaño", "Para describirla a quien no puede verla", "Para enlazarla", "Para animarla"], 1,
     "El texto alternativo lo leen los lectores de pantalla y se muestra si la imagen no carga."),
    ("¿Cómo apuntas un enlace a un elemento con `id=\"contacto\"` de la misma página?",
     ["`href=\"contacto\"`", "`href=\"#contacto\"`", "`href=\".contacto\"`", "`src=\"#contacto\"`"], 1,
     "El símbolo `#` seguido del id salta a ese elemento."),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="Listas y tablas",
  ideas=[
    "`<ul>` es una lista con viñetas, `<ol>` una lista numerada y cada elemento va en un `<li>`. Los `<li>` van siempre dentro de una lista.",
    "Las tablas son para **datos**, no para maquetar. `<table>` contiene filas `<tr>`, y cada fila celdas `<td>` o encabezados `<th>`.",
    "Divide la tabla en `<thead>` (encabezado) y `<tbody>` (cuerpo). `<caption>` le pone título.",
    "`scope=\"col\"` en los `<th>` le dice al lector de pantalla que ese encabezado describe una columna.",
  ],
  code=doc("""<h1>Mi menú</h1>
<ul>
  <li>Arepas</li>
  <li>Empanadas</li>
</ul>
<ol>
  <li>Pide</li>
  <li>Espera</li>
  <li>Disfruta</li>
</ol>""", title="Menú"),
  exercise="Crea una lista `<ul>` con 3 elementos, una lista `<ol>` con 3 pasos y una tabla con `<caption>`, `<thead>` (3 `<th scope=\"col\">`) y `<tbody>` con 3 filas.",
  solution=doc("""<h1>Mi semana</h1>
<ul>
  <li>Estudiar HTML</li>
  <li>Hacer ejercicio</li>
  <li>Leer un libro</li>
</ul>
<ol>
  <li>Abrir el editor</li>
  <li>Escribir código</li>
  <li>Revisar el resultado</li>
</ol>
<table>
  <caption>Horario</caption>
  <thead>
    <tr><th scope="col">Día</th><th scope="col">Hora</th><th scope="col">Actividad</th></tr>
  </thead>
  <tbody>
    <tr><td>Lunes</td><td>18:00</td><td>HTML</td></tr>
    <tr><td>Martes</td><td>18:00</td><td>CSS</td></tr>
    <tr><td>Miércoles</td><td>19:00</td><td>Práctica</td></tr>
  </tbody>
</table>""", title="Mi semana"),
  quiz=[
    ("¿Qué etiqueta crea una lista numerada?",
     ["`<ul>`", "`<ol>`", "`<li>`", "`<dl>`"], 1,
     "`<ol>` (ordered list) numera; `<ul>` (unordered list) usa viñetas."),
    ("¿Para qué se deben usar las tablas?",
     ["Para maquetar toda la página", "Para mostrar datos en filas y columnas", "Para poner imágenes", "Para colores"], 1,
     "Las tablas son para datos; el diseño de la página se hace con CSS."),
  ])

L(week=2, id="2.2", title="Formularios",
  ideas=[
    "`<form>` agrupa los campos. Su `action` dice a dónde se envían los datos y `method` cómo (`get` o `post`).",
    "`<input>` cambia según su `type`: `text`, `email`, `password`, `number`, `checkbox`... El navegador valida `email` y `number` por ti.",
    "Cada campo necesita un `<label for=\"id\">` que coincida con el `id` del campo. Así se puede hacer clic en el texto y los lectores de pantalla lo leen.",
    "`name` es la clave con la que viajan los datos. `required` hace el campo obligatorio y `placeholder` da una pista.",
    "`<select>` con `<option>` crea una lista desplegable, `<textarea>` un texto largo y `<button type=\"submit\">` envía el formulario.",
  ],
  code=doc("""<h1>Suscríbete</h1>
<form action="#" method="post">
  <label for="correo">Correo</label>
  <input type="email" id="correo" name="correo" required>
  <button type="submit">Enviar</button>
</form>""", title="Suscripción"),
  exercise="Crea un `<form method=\"post\">` con: campo de nombre (`type=\"text\"`), campo de correo (`type=\"email\"` y `required`), un `<select>` con 3 `<option>`, un `<textarea>` y un botón `type=\"submit\"`. Cada campo con su `<label for>` y su `id` y `name`.",
  solution=doc("""<h1>Contáctanos</h1>
<form action="#" method="post">
  <p>
    <label for="nombre">Nombre</label>
    <input type="text" id="nombre" name="nombre">
  </p>
  <p>
    <label for="correo">Correo</label>
    <input type="email" id="correo" name="correo" required>
  </p>
  <p>
    <label for="tema">Tema</label>
    <select id="tema" name="tema">
      <option>Ventas</option>
      <option>Soporte</option>
      <option>Otro</option>
    </select>
  </p>
  <p>
    <label for="mensaje">Mensaje</label>
    <textarea id="mensaje" name="mensaje" rows="4"></textarea>
  </p>
  <button type="submit">Enviar</button>
</form>""", title="Contacto"),
  quiz=[
    ("¿Cómo se conecta un `<label>` con su campo?",
     ["Con `name`", "Con `for` igual al `id` del campo", "Poniéndolo al lado", "Con `class`"], 1,
     "`for` del label debe ser igual al `id` del campo."),
    ("¿Qué hace el atributo `required`?",
     ["Oculta el campo", "Impide enviar el formulario si el campo está vacío", "Cambia el color", "Envía por correo"], 1,
     "El navegador no deja enviar el formulario hasta que el campo tenga un valor."),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="Etiquetas semánticas y accesibilidad",
  ideas=[
    "Las etiquetas **semánticas** dicen qué es cada parte: `<header>` (cabecera), `<nav>` (navegación), `<main>` (contenido principal, uno por página), `<section>`, `<article>`, `<aside>` y `<footer>`.",
    "Un `<div>` no significa nada. Usa `<div>` solo cuando no exista una etiqueta con el significado adecuado.",
    "Si hay varios `<nav>`, distínguelos con `aria-label=\"Menú principal\"`: el lector de pantalla los anuncia por su nombre.",
    "Accesibilidad básica: `lang` en `<html>`, `alt` en las imágenes, jerarquía de encabezados sin saltos, enlaces con texto claro y todo usable con el teclado.",
    "Un enlace de salto \"Saltar al contenido\" (`<a href=\"#contenido\">`) ayuda a quien navega con teclado a evitar el menú.",
  ],
  code=doc("""<a href="#contenido">Saltar al contenido</a>
<header>
  <h1>Mi sitio</h1>
  <nav aria-label="Menú principal">
    <a href="#inicio">Inicio</a>
    <a href="#blog">Blog</a>
  </nav>
</header>
<main id="contenido">
  <article>
    <h2>Primer artículo</h2>
    <p>Contenido del artículo.</p>
  </article>
</main>
<footer><p>Hecho con cariño</p></footer>""", title="Sitio semántico"),
  exercise="Maqueta una página semántica: un `<header>` con el `<h1>` y un `<nav aria-label=\"Menú principal\">` con 3 enlaces, un `<main>` con una `<section>` que tenga un `<h2>` y un párrafo, y un `<footer>`. Solo un `<h1>`.",
  solution=doc("""<header>
  <h1>Club de lectura</h1>
  <nav aria-label="Menú principal">
    <a href="#libros">Libros</a>
    <a href="#eventos">Eventos</a>
    <a href="#contacto">Contacto</a>
  </nav>
</header>
<main>
  <section id="libros">
    <h2>Libros del mes</h2>
    <p>Este mes leemos novelas de aventuras.</p>
  </section>
</main>
<footer>
  <p>Club de lectura, todos los derechos reservados.</p>
</footer>""", title="Club de lectura"),
  quiz=[
    ("¿Cuántos `<main>` debe haber en una página?",
     ["Ninguno", "Uno", "Uno por sección", "Tres"], 1,
     "`<main>` marca el contenido principal y debe aparecer una sola vez."),
    ("¿Por qué usar `<nav>` en lugar de un `<div>`?",
     ["Se ve distinto", "Los lectores de pantalla saben que es navegación", "Es más rápido", "Ocupa menos"], 1,
     "Las etiquetas semánticas dan significado a tecnologías de apoyo y buscadores."),
  ])

L(week=3, id="3.2", title="Selectores y la cascada",
  ideas=[
    "CSS son reglas: `selector { propiedad: valor; }`. Se escriben en una etiqueta `<style>` dentro de `<head>`.",
    "Selectores básicos: de etiqueta (`p`), de clase (`.destacado`), de id (`#titulo`), de atributo (`a[target=\"_blank\"]`), descendiente (`nav a`) e hijo directo (`ul > li`).",
    "Cuando dos reglas chocan gana la más **específica**: un id vence a una clase y una clase vence a una etiqueta. Si empatan, gana la que está más abajo.",
    "Las propiedades como `color` o `font-family` se **heredan** a los hijos; `border` o `margin`, no.",
    "Evita `!important`: rompe la cascada y te obliga a usar más `!important` después. Mejor ajusta la especificidad.",
  ],
  code=doc("""<h1 id="titulo">Selectores</h1>
<p>Un párrafo normal.</p>
<p class="destacado">Un párrafo destacado.</p>
<nav><a href="#">Inicio</a> <a href="#">Blog</a></nav>
<ul><li>Uno</li><li>Dos</li></ul>""",
           css="""p { color: #333; }
.destacado { color: crimson; }
#titulo { color: navy; }
nav a { text-decoration: none; }
ul > li { list-style: square; }""", title="Selectores"),
  exercise="Crea un `<h1 id=\"titulo\">`, un primer `<p>` normal, un segundo `<p class=\"destacado\">`, un `<nav>` con enlaces y una `<ul>` con `<li>`. Escribe estas reglas: `p` color `#333`; `.destacado` color `crimson`; `#titulo` color `navy`; `nav a` sin subrayado (`text-decoration: none`); `ul > li` con `list-style: square`.",
  solution=doc("""<h1 id="titulo">Mi página con estilo</h1>
<p>Este es un párrafo normal.</p>
<p class="destacado">Este es un párrafo destacado.</p>
<nav><a href="#">Inicio</a> <a href="#">Blog</a></nav>
<ul>
  <li>Primero</li>
  <li>Segundo</li>
</ul>""",
               css="""p { color: #333; }
.destacado { color: crimson; }
#titulo { color: navy; }
nav a { text-decoration: none; }
ul > li { list-style: square; }""", title="Selectores"),
  quiz=[
    ("Un `<p class=\"destacado\">` recibe `p { color: red }` y `.destacado { color: blue }`. ¿De qué color se ve?",
     ["Rojo", "Azul", "Negro", "Depende del orden siempre"], 1,
     "La clase es más específica que la etiqueta, así que gana `.destacado`."),
    ("¿Qué selecciona `ul > li`?",
     ["Todos los `li` de la página", "Los `li` que son hijos directos de un `ul`", "Los `ul` dentro de `li`", "El primer `li`"], 1,
     "El signo `>` selecciona solo hijos directos."),
  ])

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="Colores y tipografía",
  ideas=[
    "Colores: nombres (`crimson`), hexadecimal (`#1e90ff`), `rgb(30 144 255)` y `hsl(210 100% 56%)`. HSL es el más fácil de ajustar: matiz, saturación y luminosidad.",
    "`color` es el color del texto y `background-color` el del fondo. Cuida el contraste: el texto debe poder leerse bien.",
    "`font-family` acepta una lista: `Georgia, serif`. Termina siempre con una familia genérica (`serif`, `sans-serif`, `monospace`).",
    "Usa `rem` para tamaños de letra: `1rem` es el tamaño base del navegador (normalmente 16px) y respeta las preferencias de cada persona.",
    "`line-height: 1.6` hace el texto más legible; `text-align`, `font-weight` y `letter-spacing` completan el kit.",
  ],
  code=doc("""<h1>Tipografía</h1>
<p>Un texto cómodo de leer tiene buen contraste y espacio entre líneas.</p>
<a href="#">Un enlace</a>""",
           css="""body { font-family: Arial, sans-serif; background-color: #f5f7fa; color: #222; line-height: 1.6; }
h1 { color: #0b5fff; text-align: center; font-weight: 700; }
p { font-size: 1.1rem; }""", title="Tipografía"),
  exercise="Con un `<h1>`, un `<p>` y un enlace `<a>`, escribe CSS: `body` con `font-family` que termine en `sans-serif`, `background-color` en hex, rgb o hsl y `line-height: 1.6`; `h1` con `text-align: center`, `font-weight: 700` y un `color`; `p` con `font-size: 1.1rem`.",
  solution=doc("""<h1>Bienvenida</h1>
<p>Aprender CSS es como decorar tu casa: primero colores y letras.</p>
<a href="#">Seguir leyendo</a>""",
               css="""body {
  font-family: Verdana, sans-serif;
  background-color: #fdf6e3;
  color: #222;
  line-height: 1.6;
}
h1 {
  color: #b5371b;
  text-align: center;
  font-weight: 700;
}
p { font-size: 1.1rem; }""", title="Bienvenida"),
  quiz=[
    ("¿Por qué conviene terminar `font-family` con `sans-serif`?",
     ["Es obligatorio", "Es la fuente de respaldo si falla la primera", "Hace el texto más grande", "Cambia el color"], 1,
     "Si el equipo no tiene la primera fuente, el navegador usa una genérica del tipo indicado."),
    ("¿Cuántos píxeles suele valer `1rem`?",
     ["10", "12", "16", "24"], 2,
     "Normalmente el tamaño base es 16px, pero el usuario puede cambiarlo."),
  ])

L(week=4, id="4.2", title="El modelo de caja",
  ideas=[
    "Todo elemento es una caja con cuatro capas: **contenido**, `padding` (espacio interno), `border` (borde) y `margin` (espacio externo).",
    "Por defecto `width` solo mide el contenido: el padding y el borde se suman. Con `box-sizing: border-box` el ancho incluye todo, y es mucho más intuitivo.",
    "`margin: 0 auto` en un bloque con ancho fijo lo centra horizontalmente.",
    "`border: 2px solid #444` es la forma corta de grosor, estilo y color. `border-radius` redondea las esquinas.",
    "Los márgenes verticales de dos bloques seguidos se **colapsan**: se ve el mayor, no la suma.",
  ],
  code=doc("""<div class="tarjeta">
  <h2>Caja</h2>
  <p>Contenido, padding, borde y margen.</p>
</div>""",
           css=""".tarjeta {
  width: 300px;
  padding: 16px;
  border: 2px solid #444;
  margin: 20px auto;
  box-sizing: border-box;
  border-radius: 12px;
  background: #eef;
}""", title="Modelo de caja"),
  exercise="Crea un `<div class=\"tarjeta\">` con un `<h2>` y un `<p>`. En `.tarjeta`: `width: 300px`, `padding: 16px`, un `border` de `2px solid` con el color que quieras, `margin: 20px auto`, `box-sizing: border-box` y `border-radius: 12px`.",
  solution=doc("""<div class="tarjeta">
  <h2>Mi tarjeta</h2>
  <p>Una caja bien centrada con esquinas redondeadas.</p>
</div>""",
               css=""".tarjeta {
  width: 300px;
  padding: 16px;
  border: 2px solid #2a6f97;
  margin: 20px auto;
  box-sizing: border-box;
  border-radius: 12px;
  background: #e8f1f8;
}""", title="Mi tarjeta"),
  quiz=[
    ("Con `box-sizing: border-box`, un `width: 300px` y `padding: 20px`, ¿cuánto mide la caja en total?",
     ["340px", "300px", "320px", "260px"], 1,
     "En `border-box` el ancho incluye padding y borde: la caja mide 300px."),
    ("¿Cómo centras horizontalmente un bloque con ancho fijo?",
     ["`padding: auto`", "`margin: 0 auto`", "`text-align: auto`", "`float: center`"], 1,
     "Los márgenes laterales automáticos reparten el espacio sobrante por igual."),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="Display y posicionamiento",
  ideas=[
    "`display` define cómo se comporta un elemento: `block` ocupa toda la línea, `inline` fluye con el texto, `inline-block` fluye pero acepta ancho y alto, `none` lo oculta del todo.",
    "`position: relative` mueve un elemento respecto a su sitio original y, sobre todo, crea un punto de referencia para sus hijos.",
    "`position: absolute` saca al elemento del flujo y lo coloca respecto al ancestro posicionado más cercano (con `top`, `right`, `bottom`, `left`).",
    "`position: sticky` con `top: 0` hace que un elemento se quede pegado arriba al hacer scroll; `fixed` lo clava a la ventana.",
    "`z-index` controla qué elemento queda encima, y solo funciona en elementos posicionados.",
  ],
  code=doc("""<header>Cabecera pegajosa</header>
<div class="contenedor">
  <span class="badge">Nuevo</span>
  <p>Producto con una etiqueta en la esquina.</p>
</div>
<span class="caja">Uno</span><span class="caja">Dos</span>
<p class="oculto">No me ves</p>""",
           css="""header { position: sticky; top: 0; background: #222; color: #fff; padding: 8px; }
.contenedor { position: relative; border: 1px solid #999; padding: 24px; margin: 16px 0; }
.badge { position: absolute; top: 8px; right: 8px; background: gold; padding: 2px 8px; }
.caja { display: inline-block; width: 80px; height: 40px; background: #cde; margin: 4px; }
.oculto { display: none; }""", title="Posicionamiento"),
  exercise="Construye: un `<header>` con `position: sticky` y `top: 0`; un `<div class=\"contenedor\">` con `position: relative` que contenga un `<span class=\"badge\">` con `position: absolute`, `top` y `right`; dos `<span class=\"caja\">` con `display: inline-block`; y un `<p class=\"oculto\">` con `display: none`.",
  solution=doc("""<header>Mi tienda</header>
<div class="contenedor">
  <span class="badge">Oferta</span>
  <p>Zapatillas deportivas.</p>
</div>
<span class="caja">A</span><span class="caja">B</span>
<p class="oculto">Texto oculto</p>""",
               css="""header { position: sticky; top: 0; background: #1d3557; color: #fff; padding: 10px; }
.contenedor { position: relative; border: 1px solid #999; padding: 30px; margin: 16px 0; }
.badge { position: absolute; top: 6px; right: 6px; background: gold; padding: 2px 8px; }
.caja { display: inline-block; width: 80px; height: 40px; background: #a8dadc; margin: 4px; }
.oculto { display: none; }""", title="Mi tienda"),
  quiz=[
    ("Para que `position: absolute` se coloque respecto a su contenedor, el contenedor debe tener...",
     ["`display: none`", "una posición distinta de `static` (por ejemplo `relative`)", "`z-index: 0`", "un `id`"], 1,
     "El elemento absoluto se ancla al ancestro posicionado más cercano."),
    ("¿Qué diferencia hay entre `display: none` y `visibility: hidden`?",
     ["Ninguna", "`none` quita el elemento del layout; `hidden` lo oculta pero conserva su espacio", "`hidden` lo elimina del HTML", "`none` solo funciona en divs"], 1,
     "Con `display: none` no ocupa espacio; con `visibility: hidden` el hueco se mantiene."),
  ])

L(week=5, id="5.2", title="Flexbox",
  ideas=[
    "Con `display: flex` en el contenedor, sus hijos directos se colocan en una fila y puedes alinearlos fácilmente.",
    "`justify-content` reparte los elementos en el eje principal (`flex-start`, `center`, `space-between`); `align-items` los alinea en el eje cruzado.",
    "`gap` pone espacio entre los elementos sin usar márgenes. `flex-wrap: wrap` permite que pasen a otra línea si no caben.",
    "`flex-direction: column` cambia el eje principal a vertical.",
    "`flex: 1` en un hijo le dice que crezca y reparta el espacio sobrante por igual con sus hermanos.",
  ],
  code=doc("""<div class="menu">
  <a class="item" href="#">Inicio</a>
  <a class="item" href="#">Cursos</a>
  <a class="item" href="#">Contacto</a>
</div>""",
           css=""".menu { display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap;
        background: #222; padding: 12px; }
.item { flex: 1; text-align: center; color: #fff; text-decoration: none; }""", title="Flexbox"),
  exercise="Crea un `<div class=\"menu\">` con tres `<a class=\"item\">`. En `.menu`: `display: flex`, `justify-content: space-between`, `align-items: center`, un `gap` en px o rem y `flex-wrap: wrap`. En `.item`: `flex: 1`.",
  solution=doc("""<div class="menu">
  <a class="item" href="#">Inicio</a>
  <a class="item" href="#">Tienda</a>
  <a class="item" href="#">Ayuda</a>
</div>""",
               css=""".menu {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
  background: #264653;
  padding: 12px;
}
.item { flex: 1; text-align: center; color: #fff; text-decoration: none; }""", title="Menú flex"),
  quiz=[
    ("¿Qué propiedad separa los elementos de un contenedor flex sin usar márgenes?",
     ["`gap`", "`float`", "`space`", "`inset`"], 0,
     "`gap` añade espacio entre los hijos de flex o grid."),
    ("En una fila flex, `align-items: center` alinea los elementos...",
     ["Horizontalmente", "Verticalmente (eje cruzado)", "En diagonal", "No hace nada"], 1,
     "`align-items` trabaja en el eje cruzado, que en una fila es el vertical."),
  ])

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="CSS Grid",
  ideas=[
    "Flexbox ordena en una dimensión; **Grid** en dos (filas y columnas). Se activa con `display: grid`.",
    "`grid-template-columns: repeat(3, 1fr)` crea tres columnas iguales. La unidad `fr` reparte el espacio libre en fracciones.",
    "`gap` pone espacio entre filas y columnas.",
    "Un hijo puede ocupar varias celdas: `grid-column: span 2` lo hace el doble de ancho.",
    "Regla práctica: Grid para la estructura general de la página y Flexbox para alinear cosas dentro de cada pieza.",
  ],
  code=doc("""<div class="galeria">
  <div class="foto destacada">1</div>
  <div class="foto">2</div>
  <div class="foto">3</div>
  <div class="foto">4</div>
  <div class="foto">5</div>
  <div class="foto">6</div>
</div>""",
           css=""".galeria { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
.foto { background: #9bc; padding: 24px; text-align: center; }
.foto.destacada { grid-column: span 2; background: #fc9; }""", title="Grid"),
  exercise="Crea un `<div class=\"galeria\">` con 6 hijos `<div class=\"foto\">` (el primero también con la clase `destacada`). `.galeria`: `display: grid`, tres columnas iguales (`repeat(3, 1fr)`) y un `gap`. `.foto.destacada`: `grid-column: span 2`.",
  solution=doc("""<div class="galeria">
  <div class="foto destacada">Uno</div>
  <div class="foto">Dos</div>
  <div class="foto">Tres</div>
  <div class="foto">Cuatro</div>
  <div class="foto">Cinco</div>
  <div class="foto">Seis</div>
</div>""",
               css=""".galeria {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
}
.foto { background: #bde0fe; padding: 24px; text-align: center; }
.foto.destacada { grid-column: span 2; background: #ffc8dd; }""", title="Galería"),
  quiz=[
    ("¿Qué significa `1fr` en `grid-template-columns`?",
     ["1 píxel", "Una fracción del espacio libre", "1 fila", "1 rem"], 1,
     "`fr` reparte el espacio disponible: `1fr 2fr` da un tercio y dos tercios."),
    ("¿Qué hace `grid-column: span 2`?",
     ["Oculta dos columnas", "Hace que el elemento ocupe dos columnas", "Duplica el elemento", "Crea dos filas"], 1,
     "El elemento se extiende sobre dos columnas de la cuadrícula."),
  ])

L(week=6, id="6.2", title="Diseño responsive",
  ideas=[
    "Sin `<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">` los móviles dibujan la página como si fuera de escritorio y la encogen.",
    "**Mobile first**: escribes primero los estilos para pantallas pequeñas y vas añadiendo mejoras con `@media (min-width: ...)` cuando hay más espacio.",
    "Una media query es una regla condicional: `@media (min-width: 700px) { ... }` solo se aplica si la ventana mide al menos 700px.",
    "Las imágenes fluidas se logran con `max-width: 100%; height: auto`.",
    "Elige los puntos de quiebre según donde se rompe tu diseño, no según modelos de teléfono.",
  ],
  code=doc("""<div class="contenedor">
  <div class="bloque">Uno</div>
  <div class="bloque">Dos</div>
</div>
<img src="foto.jpg" alt="Montañas nevadas">""",
           css=""".contenedor { display: flex; flex-direction: column; gap: 12px; }
.bloque { background: #bde0fe; padding: 20px; flex: 1; }
img { max-width: 100%; height: auto; }
@media (min-width: 700px) {
  .contenedor { flex-direction: row; }
}""", title="Responsive", viewport=True),
  exercise="Hazlo **mobile first**: incluye la meta `viewport`. `.contenedor` con `display: flex` y `flex-direction: column`. Dentro, dos `<div class=\"bloque\">`. Añade una `<img>` con `alt` y `max-width: 100%`. Con `@media (min-width: 700px)`, `.contenedor` pasa a `flex-direction: row`.",
  solution=doc("""<div class="contenedor">
  <div class="bloque">Texto principal</div>
  <div class="bloque">Texto secundario</div>
</div>
<img src="foto.jpg" alt="Ciudad de noche" width="400">""",
               css=""".contenedor { display: flex; flex-direction: column; gap: 12px; }
.bloque { background: #ffd6a5; padding: 20px; flex: 1; }
img { max-width: 100%; height: auto; }
@media (min-width: 700px) {
  .contenedor { flex-direction: row; }
}""", title="Mi página responsive", viewport=True),
  quiz=[
    ("¿Qué significa diseñar \"mobile first\"?",
     ["Solo diseñar para móviles", "Empezar por los estilos de pantalla pequeña y ampliar con `min-width`", "Usar solo `max-width`", "Ocultar el escritorio"], 1,
     "Escribes la base para móviles y añades mejoras para pantallas mayores."),
    ("¿Cuándo se aplica `@media (min-width: 700px)`?",
     ["Cuando la ventana mide 700px o más", "Cuando mide menos de 700px", "Siempre", "Solo al imprimir"], 0,
     "`min-width` activa las reglas desde ese ancho en adelante."),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="Variables CSS",
  ideas=[
    "Las **propiedades personalizadas** empiezan con `--` y se definen en un selector, normalmente `:root` (el elemento `<html>`): `--color-principal: #0b5fff;`.",
    "Se usan con `var(--color-principal)`. Cambias el valor en un lugar y toda la página se actualiza.",
    "`var(--x, azul)` admite un valor de respaldo por si la variable no existe.",
    "Son **dinámicas**: heredan, se pueden redefinir dentro de un componente o en una media query (por ejemplo, para un tema oscuro).",
    "Úsalas para colores, espacios y tamaños de letra: así tu diseño tiene un sistema coherente.",
  ],
  code=doc("""<h1>Tema con variables</h1>
<a class="boton" href="#">Comprar</a>""",
           css=""":root {
  --color-principal: #0b5fff;
  --espacio: 16px;
}
h1 { color: var(--color-principal); }
.boton { background-color: var(--color-principal); color: white; padding: var(--espacio); display: inline-block; }""", title="Variables"),
  exercise="Define en `:root` las variables `--color-principal` (un color en hex, rgb o hsl) y `--espacio` (`16px`). Usa `var(--color-principal)` como `color` del `h1` y como `background-color` de `.boton`, y `var(--espacio)` en el `padding` de `.boton`.",
  solution=doc("""<h1>Mi marca</h1>
<a class="boton" href="#">Suscribirme</a>""",
               css=""":root {
  --color-principal: #d62828;
  --espacio: 16px;
}
h1 { color: var(--color-principal); }
.boton {
  display: inline-block;
  background-color: var(--color-principal);
  color: #fff;
  padding: var(--espacio);
}""", title="Mi marca"),
  quiz=[
    ("¿Cómo se lee el valor de una variable CSS?",
     ["`$color`", "`var(--color)`", "`@color`", "`get(--color)`"], 1,
     "Se escribe con la función `var()` y el nombre que empieza con dos guiones."),
    ("¿Por qué se definen casi siempre en `:root`?",
     ["Es obligatorio", "Así están disponibles en toda la página", "Para que sean más rápidas", "Porque no funcionan en otro lado"], 1,
     "`:root` es el elemento raíz: sus variables se heredan a todos los demás."),
  ])

L(week=7, id="7.2", title="Transiciones y animaciones",
  ideas=[
    "`transition: background-color 0.3s ease` suaviza el cambio de una propiedad cuando ocurre algo, como `:hover`. Indica propiedad, duración y curva.",
    "Pseudo-clases útiles: `:hover` (el puntero encima), `:focus` (con foco de teclado) y `:active` (mientras se pulsa).",
    "`transform` mueve, escala o rota sin alterar el layout: `translateY(-2px)`, `scale(1.05)`, `rotate(5deg)`.",
    "`@keyframes nombre { from {...} to {...} }` define una animación y `animation: nombre 1s infinite` la usa.",
    "Anima sobre todo `transform` y `opacity`: son las más fluidas. Y respeta a quien prefiere menos movimiento (lo verás en la lección 8.1).",
  ],
  code=doc("""<a class="boton" href="#">Pasa el mouse</a>
<p class="latido">Estoy vivo</p>""",
           css=""".boton { display: inline-block; padding: 12px 20px; background: #0b5fff; color: #fff; border-radius: 8px;
         transition: background-color 0.3s ease, transform 0.3s ease; }
.boton:hover { background-color: #003a9b; transform: translateY(-2px); }
@keyframes latido { from { transform: scale(1); } to { transform: scale(1.1); } }
.latido { animation: latido 1s ease-in-out infinite alternate; }""", title="Transiciones"),
  exercise="Crea un `<a class=\"boton\">` con una `transition` (con duración en segundos) y una regla `.boton:hover` que cambie `background-color`. Crea una animación con `@keyframes latido` y aplícala en un `<p class=\"latido\">` con la propiedad `animation` (que empiece por `latido`).",
  solution=doc("""<a class="boton" href="#">Pasa el mouse</a>
<p class="latido">Estoy vivo</p>""",
               css=""".boton {
  display: inline-block;
  padding: 12px 20px;
  background: #2a9d8f;
  color: #fff;
  border-radius: 8px;
  transition: background-color 0.3s ease;
}
.boton:hover { background-color: #1b6b61; }
@keyframes latido {
  from { transform: scale(1); }
  to { transform: scale(1.15); }
}
.latido { animation: latido 1s ease-in-out infinite alternate; }""", title="Animaciones"),
  quiz=[
    ("¿Qué hace `transition: background-color 0.3s`?",
     ["Cambia el fondo al cargar", "Hace que el cambio de fondo dure 0,3 segundos", "Retrasa la página 0,3 s", "Crea una animación infinita"], 1,
     "Suaviza el paso de un valor a otro durante la duración indicada."),
    ("¿Qué define `@keyframes`?",
     ["Teclas del teclado", "Los pasos de una animación", "Una media query", "Una variable"], 1,
     "Describe cómo cambian las propiedades a lo largo de la animación."),
  ])

# ---------------------------------------------------------------- SEMANA 8
L(week=8, id="8.1", title="Buenas prácticas",
  ideas=[
    "Un **reseteo** mínimo evita sorpresas: el selector universal (el asterisco) con `box-sizing: border-box`, y sin márgenes sueltos en el `body`.",
    "Nombra clases con una metodología como **BEM**: `.tarjeta`, `.tarjeta__titulo` (parte del bloque) y `.tarjeta--destacada` (variante). Nombres claros, sin depender del aspecto.",
    "Nada de estilos en línea (`style=\"...\"`): todo va en el CSS. Así mantienes un solo lugar para cambiar el diseño.",
    "Accesibilidad: nunca quites el contorno del foco sin dar otro; `:focus-visible` muestra el foco solo al navegar con teclado.",
    "Respeta a quien prefiere menos movimiento: `@media (prefers-reduced-motion: reduce)` para desactivar animaciones.",
  ],
  code=doc("""<article class="tarjeta">
  <h2 class="tarjeta__titulo">Tarjeta BEM</h2>
  <p class="tarjeta__texto">Clases con nombres claros.</p>
  <a class="tarjeta__enlace" href="#">Leer más</a>
</article>""",
           css="""* , *::before, *::after { box-sizing: border-box; }
.tarjeta { border: 1px solid #ccc; padding: 16px; max-width: 320px; }
.tarjeta__enlace { animation: parpadeo 1s infinite; }
:focus-visible { outline: 3px solid #0b5fff; }
@keyframes parpadeo { 50% { opacity: 0.5; } }
@media (prefers-reduced-motion: reduce) {
  .tarjeta__enlace { animation: none; }
}""", title="Buenas prácticas"),
  exercise="Escribe un `<article class=\"tarjeta\">` con un hijo `.tarjeta__titulo`, otro `.tarjeta__texto` y un enlace `.tarjeta__enlace`, **sin** atributos `style`. En el CSS: reseteo del selector universal (`*`) con `box-sizing: border-box`, una regla `:focus-visible` con `outline`, y un `@media (prefers-reduced-motion: reduce)` que ponga `animation: none` a `.tarjeta__enlace`.",
  solution=doc("""<article class="tarjeta">
  <h2 class="tarjeta__titulo">Aprende CSS</h2>
  <p class="tarjeta__texto">Un curso corto y práctico.</p>
  <a class="tarjeta__enlace" href="#">Empezar</a>
</article>""",
               css="""* , *::before, *::after { box-sizing: border-box; }
.tarjeta { border: 1px solid #ccc; padding: 16px; max-width: 320px; }
.tarjeta__enlace { animation: parpadeo 1s infinite; }
:focus-visible { outline: 3px solid #0b5fff; outline-offset: 2px; }
@keyframes parpadeo { 50% { opacity: 0.6; } }
@media (prefers-reduced-motion: reduce) {
  .tarjeta__enlace { animation: none; }
}""", title="Tarjeta BEM"),
  quiz=[
    ("En BEM, ¿qué significa `.tarjeta__titulo`?",
     ["Una variante de la tarjeta", "Un elemento que forma parte del bloque tarjeta", "Un id", "Una pseudo-clase"], 1,
     "El doble guion bajo marca una parte del bloque; el doble guion medio, una variante."),
    ("¿Para qué sirve `prefers-reduced-motion`?",
     ["Para acelerar animaciones", "Para respetar a quien prefiere menos movimiento", "Para imprimir", "Para el modo oscuro"], 1,
     "Detecta la preferencia del sistema para reducir o quitar animaciones."),
  ])

L(week=8, id="8.2", title="Aplicado: barra de navegación responsive",
  ideas=[
    "Juntamos lo aprendido en un componente real: una barra de navegación que en móvil apila los enlaces y en pantallas anchas los pone en fila.",
    "Estructura semántica: `<header>` con el logo y un `<nav aria-label>` que contiene una lista `<ul>` de enlaces.",
    "Mobile first: `.nav` empieza con `display: flex` y `flex-direction: column`; con `@media (min-width: 700px)` cambia a `row`.",
    "Los enlaces tienen un `:hover` con cambio de color y una `transition` para que se sienta pulido.",
    "Quita las viñetas de la lista con `list-style: none` y el relleno con `padding: 0`.",
  ],
  code=doc("""<header class="barra">
  <p class="logo">MiMarca</p>
  <nav aria-label="Menú principal">
    <ul class="nav">
      <li><a href="#">Inicio</a></li>
      <li><a href="#">Servicios</a></li>
      <li><a href="#">Contacto</a></li>
    </ul>
  </nav>
</header>""",
           css=""".barra { background: #1d3557; color: #fff; padding: 12px; }
.nav { display: flex; flex-direction: column; gap: 8px; list-style: none; padding: 0; }
.nav a { color: #fff; text-decoration: none; transition: color 0.3s; }
.nav a:hover { color: #ffd166; }
@media (min-width: 700px) {
  .nav { flex-direction: row; gap: 24px; }
}""", title="Navegación", viewport=True),
  exercise="Crea `<header class=\"barra\">` con un `<nav aria-label=\"Menú principal\">` que contenga `<ul class=\"nav\">` con 3 `<li><a>`. `.nav`: `display: flex` y `flex-direction: column` por defecto; con `@media (min-width: 700px)` pasa a `row`. `.nav a` con `transition` y `.nav a:hover` con otro `color`. Incluye la meta `viewport`.",
  solution=doc("""<header class="barra">
  <p class="logo">Panadería Sol</p>
  <nav aria-label="Menú principal">
    <ul class="nav">
      <li><a href="#">Inicio</a></li>
      <li><a href="#">Productos</a></li>
      <li><a href="#">Contacto</a></li>
    </ul>
  </nav>
</header>""",
               css=""".barra { background: #6a040f; color: #fff; padding: 12px; }
.nav { display: flex; flex-direction: column; gap: 8px; list-style: none; padding: 0; }
.nav a { color: #fff; text-decoration: none; transition: color 0.3s; }
.nav a:hover { color: #ffba08; }
@media (min-width: 700px) {
  .nav { flex-direction: row; gap: 24px; }
}""", title="Panadería Sol", viewport=True),
  quiz=[
    ("¿Por qué la barra empieza en columna y pasa a fila en pantallas anchas?",
     ["Es un error", "Porque aplicamos mobile first", "Porque flex no admite filas", "Por accesibilidad solamente"], 1,
     "Se escribe primero lo del móvil y se mejora con `min-width`."),
    ("¿Qué logra `list-style: none` en el `<ul>` del menú?",
     ["Quita la lista del HTML", "Quita las viñetas", "Oculta los enlaces", "Centra el menú"], 1,
     "Solo elimina las viñetas; la lista sigue existiendo para los lectores de pantalla."),
  ])

L(week=8, id="8.3", title="Proyecto final: landing page responsive",
  ideas=[
    "Es hora de tu portafolio: una **landing page** con cabecera, sección principal (hero), beneficios, formulario y pie.",
    "HTML semántico: `<header>`, `<nav>`, `<main>` con varias `<section>`, y `<footer>`. Un solo `<h1>`.",
    "CSS con variables en `:root`, Grid para las tarjetas de beneficios (una columna en móvil, tres con `min-width`) y Flexbox para la navegación.",
    "Un botón principal `.boton` con `:hover` y `transition`, y un formulario con `label` en cada campo.",
    "Revisa al final: viewport, `alt` en imágenes, contraste, orden de encabezados y que todo se use con teclado.",
  ],
  code=doc("""<header class="cabecera">
  <nav aria-label="Menú principal">
    <a href="#beneficios">Beneficios</a>
    <a href="#registro">Registro</a>
  </nav>
</header>
<main>
  <section class="hero">
    <h1>Aprende a tu ritmo</h1>
    <p>Cursos cortos y prácticos.</p>
    <a class="boton" href="#registro">Empezar</a>
  </section>
  <section id="beneficios" class="beneficios">
    <article class="beneficio"><h2>Práctico</h2><p>Aprendes haciendo.</p></article>
    <article class="beneficio"><h2>Flexible</h2><p>Sin horarios.</p></article>
    <article class="beneficio"><h2>Divertido</h2><p>Con retos.</p></article>
  </section>
  <section id="registro">
    <h2>Únete</h2>
    <form action="#" method="post">
      <label for="correo">Correo</label>
      <input type="email" id="correo" name="correo" required>
      <button type="submit" class="boton">Registrarme</button>
    </form>
  </section>
</main>
<footer><p>2026 Mi academia</p></footer>""",
           css=""":root { --color-principal: #0b5fff; --espacio: 16px; }
* { box-sizing: border-box; }
body { font-family: Arial, sans-serif; line-height: 1.6; margin: 0; }
.cabecera nav { display: flex; gap: var(--espacio); padding: var(--espacio); }
.hero { text-align: center; padding: 48px var(--espacio); background: var(--color-principal); color: #fff; }
.boton { display: inline-block; background: #fff; color: var(--color-principal); padding: 10px 20px; border: 0;
         border-radius: 8px; transition: transform 0.3s; }
.boton:hover { transform: translateY(-2px); }
.beneficios { display: grid; grid-template-columns: 1fr; gap: var(--espacio); padding: var(--espacio); }
@media (min-width: 700px) {
  .beneficios { grid-template-columns: repeat(3, 1fr); }
}""", title="Landing", viewport=True),
  exercise="Construye tu landing: `<header>` con `<nav aria-label>` y 2 enlaces; `<main>` con `<section class=\"hero\">` (`<h1>`, `<p>` y `<a class=\"boton\">`), `<section class=\"beneficios\">` con 3 `<article class=\"beneficio\">` y una sección con un `<form>` (campo `email` con su `label`); `<footer>`. CSS: variable `--color-principal` en `:root` usada en `.hero`; `.beneficios` con `display: grid`, una columna por defecto y `repeat(3, 1fr)` en `@media (min-width: 700px)`; `.boton:hover` con `transition`; y la meta `viewport`.",
  solution=doc("""<header class="cabecera">
  <nav aria-label="Menú principal">
    <a href="#beneficios">Beneficios</a>
    <a href="#registro">Registro</a>
  </nav>
</header>
<main>
  <section class="hero">
    <h1>Cocina fácil en casa</h1>
    <p>Recetas rápidas para cada día.</p>
    <a class="boton" href="#registro">Quiero recibirlas</a>
  </section>
  <section id="beneficios" class="beneficios">
    <article class="beneficio"><h2>Rápidas</h2><p>Listas en 20 minutos.</p></article>
    <article class="beneficio"><h2>Baratas</h2><p>Ingredientes de siempre.</p></article>
    <article class="beneficio"><h2>Ricas</h2><p>Sabor casero.</p></article>
  </section>
  <section id="registro">
    <h2>Recibe una receta por semana</h2>
    <form action="#" method="post">
      <label for="correo">Tu correo</label>
      <input type="email" id="correo" name="correo" required>
      <button type="submit" class="boton">Suscribirme</button>
    </form>
  </section>
</main>
<footer><p>2026 Cocina fácil</p></footer>""",
               css=""":root { --color-principal: #e76f51; --espacio: 16px; }
* { box-sizing: border-box; }
body { font-family: Arial, sans-serif; line-height: 1.6; margin: 0; }
.cabecera nav { display: flex; gap: var(--espacio); padding: var(--espacio); }
.hero { text-align: center; padding: 48px var(--espacio); background: var(--color-principal); color: #fff; }
.boton {
  display: inline-block;
  background: #264653;
  color: #fff;
  padding: 10px 20px;
  border: 0;
  border-radius: 8px;
  transition: transform 0.3s;
}
.boton:hover { transform: translateY(-2px); }
.beneficios { display: grid; grid-template-columns: 1fr; gap: var(--espacio); padding: var(--espacio); }
@media (min-width: 700px) {
  .beneficios { grid-template-columns: repeat(3, 1fr); }
}""", title="Cocina fácil", viewport=True),
  quiz=[
    ("¿Qué etiqueta envuelve el contenido principal único de la página?",
     ["`<section>`", "`<main>`", "`<article>`", "`<div>`"], 1,
     "`<main>` es el contenido central y aparece una sola vez."),
    ("¿Qué conviene revisar antes de publicar una landing?",
     ["Solo los colores", "Viewport, `alt`, contraste, encabezados y uso con teclado", "Nada", "Solo el tamaño del logo"], 1,
     "Lo esencial: que se vea bien en móvil y que sea accesible para todos."),
  ])


# ===================================================================== ENDURECIMIENTO (GUIA_EXIGENCIA)
# Misiones más exigentes: el enunciado fija nombres, atributos y valores exactos, y el calificador comprueba la
# estructura (selectores, atributos, accesibilidad, reglas CSS y media queries), no solo que exista una etiqueta.
# Cada entrada reemplaza exercise/solution de la lección y añade su 3.ª pregunta.


def _doc(titulo, cuerpo, css="", cabeza=""):
    """Documento HTML5 completo para las soluciones de referencia."""
    estilos = ("  <style>\n" + css.strip("\n") + "\n  </style>\n") if css.strip() else ""
    return ('<!DOCTYPE html>\n<html lang="es">\n<head>\n  <meta charset="UTF-8">\n' + cabeza +
            "  <title>%s</title>\n" % titulo + estilos + "</head>\n<body>\n" + cuerpo.strip("\n") + "\n</body>\n</html>\n")


_VIEWPORT = '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'

_HARD = {
    "1.1": dict(
        exercise="Ficha secreta. Construye un documento HTML5 completo: `<!DOCTYPE html>`, `<html lang=\"es\">`, y en el `<head>` un `<meta charset=\"UTF-8\">`, un `<meta name=\"description\" content=\"...\">` con una descripción de al menos 10 caracteres y un `<title>` con exactamente `Ficha secreta`. En el `<body>`: un único `<h1>` con el texto `Agente 007` y tres párrafos `<p>`, el último con `id=\"meta\"`. El `<h1>` y los párrafos son hijos directos del `<body>`; nada de contenido visible dentro del `<head>`.",
        solution=_doc("Ficha secreta", """
  <h1>Agente 007</h1>
  <p>Nombre en clave: Cero Cero Siete.</p>
  <p>Especialidad: descifrar mensajes y resolver acertijos.</p>
  <p id="meta">Meta: construir mi primera página web.</p>
""", cabeza='  <meta name="description" content="Ficha de agente secreto con sus datos y su meta">\n'),
        q=("¿Qué pasa si escribes un `<h1>` dentro del `<head>`?",
           ["Se muestra igual que en el body", "No pertenece al head: el navegador lo mueve al body o lo trata como un error de estructura",
            "Se convierte en el título de la pestaña", "Se oculta pero cuenta para el SEO"], 1,
           "El `<head>` guarda metadatos (título, charset, descripción). El contenido visible va en `<body>`; un `<h1>` en el head rompe la estructura del documento."),
    ),
    "1.2": dict(
        exercise="Artículo con fuentes. Escribe un artículo con exactamente **un** `<h1>` y **dos** `<h2>`, al menos tres `<p>`, un `<strong>` y un `<em>` **dentro de párrafos**, un `<blockquote cite=\"https://example.com/fuente\">` que contenga un `<p>`, una abreviatura `<abbr title=\"...\">` con su explicación en `title` y un fragmento de código con `<code>`. El `<h1>` no puede quedar vacío.",
        solution=_doc("Cómo estudiar mejor", """
  <h1>Cómo estudiar mejor</h1>
  <h2>Organiza tu tiempo</h2>
  <p>Estudiar <strong>un poco cada día</strong> funciona mejor que una maratón.</p>
  <p>Con el <abbr title="Hypertext Markup Language">HTML</abbr> aprendes a estructurar texto con <code>&lt;p&gt;</code>.</p>
  <h2>Descansa</h2>
  <p>Tu cerebro aprende <em>mientras descansa</em>, así que duerme bien.</p>
  <blockquote cite="https://example.com/fuente">
    <p>Lo que se hace con constancia, se logra.</p>
  </blockquote>
"""),
        q=("¿Para qué sirve el atributo `cite` de un `<blockquote>`?",
           ["Para poner el nombre del autor en negrita", "Para indicar la URL de la fuente de la cita", "Para cambiar el color de la cita", "Para citar otro archivo CSS"], 1,
           "`cite` guarda la dirección de la fuente de la cita: no se ve en pantalla, pero da significado al documento."),
    ),
    "1.3": dict(
        exercise="Álbum de viaje. Crea una página con: (1) un enlace a `https://example.com` con `target=\"_blank\"` y un `rel` que incluya `noopener`; (2) una `<figure>` con una `<img src=\"foto.jpg\">` con `alt` de al menos 10 caracteres, `width=\"300\"`, `height=\"200\"` y `loading=\"lazy\"`, más su `<figcaption>`; (3) un enlace `mailto:hola@ejemplo.com`; (4) un enlace interno `#contacto` que apunte a un `<h2 id=\"contacto\">`. El texto de los enlaces debe describir su destino (nada de `aquí`).",
        solution=_doc("Álbum de viaje", """
  <h1>Álbum de viaje</h1>
  <figure>
    <img src="foto.jpg" alt="Playa al atardecer con palmeras" width="300" height="200" loading="lazy">
    <figcaption>Atardecer en la costa</figcaption>
  </figure>
  <p>Más ideas en <a href="https://example.com" target="_blank" rel="noopener noreferrer">el sitio de viajes</a>.</p>
  <p><a href="#contacto">Ir al contacto</a></p>
  <h2 id="contacto">Contacto</h2>
  <p>Escríbeme: <a href="mailto:hola@ejemplo.com">hola@ejemplo.com</a></p>
"""),
        q=("¿Por qué se pone `width` y `height` en una `<img>`?",
           ["Para que el navegador reserve el espacio y la página no salte al cargar", "Es obligatorio para que la imagen se vea", "Para cambiar su formato", "Para que el lector de pantalla la lea"], 0,
           "Con las medidas, el navegador reserva el hueco antes de descargar la imagen y evita que el contenido se desplace."),
    ),
    "2.1": dict(
        exercise="Agenda de entrenamiento. Crea una lista `<ul>` con 3 `<li>`, una `<ol start=\"3\">` con 3 `<li>`, una lista de definiciones `<dl>` con 2 pares `<dt>`/`<dd>` y una tabla con `<caption>`, un `<thead>` con 3 `<th scope=\"col\">`, un `<tbody>` con 3 filas (cada fila empieza con un `<th scope=\"row\">` y sigue con 2 `<td>`) y un `<tfoot>` con una fila cuya única celda ocupa las 3 columnas (`colspan=\"3\"`).",
        solution=_doc("Mi semana", """
  <h1>Mi semana</h1>
  <ul>
    <li>Estudiar HTML</li>
    <li>Hacer ejercicio</li>
    <li>Leer un libro</li>
  </ul>
  <ol start="3">
    <li>Abrir el editor</li>
    <li>Escribir código</li>
    <li>Revisar el resultado</li>
  </ol>
  <dl>
    <dt>HTML</dt>
    <dd>El esqueleto de la página.</dd>
    <dt>CSS</dt>
    <dd>El estilo de la página.</dd>
  </dl>
  <table>
    <caption>Horario de la semana</caption>
    <thead>
      <tr><th scope="col">Día</th><th scope="col">Hora</th><th scope="col">Actividad</th></tr>
    </thead>
    <tbody>
      <tr><th scope="row">Lunes</th><td>18:00</td><td>HTML</td></tr>
      <tr><th scope="row">Martes</th><td>18:00</td><td>CSS</td></tr>
      <tr><th scope="row">Miércoles</th><td>19:00</td><td>Práctica</td></tr>
    </tbody>
    <tfoot>
      <tr><td colspan="3">Domingo libre</td></tr>
    </tfoot>
  </table>
"""),
        q=("¿Qué hace `<th scope=\"row\">` en una tabla?",
           ["Pone la celda en negrita y nada más", "Indica que esa celda es el encabezado de su fila, para los lectores de pantalla", "Combina la celda con la de arriba", "Oculta la fila"], 1,
           "`scope` le dice a las tecnologías de apoyo si el encabezado describe una columna (`col`) o una fila (`row`)."),
    ),
    "2.2": dict(
        exercise="Inscripción al torneo. Crea un `<form action=\"#\" method=\"post\">` con: campo `nombre` (`type=\"text\"`, `required`, `minlength=\"2\"`, `autocomplete=\"name\"`); campo `correo` (`type=\"email\"`, `required`); campo `edad` (`type=\"number\"`, `min=\"6\"`, `max=\"99\"`); un `<fieldset>` con `<legend>` y dos radios `type=\"radio\"` con `name=\"plan\"` (valores `basico` y `pro`); un `<select name=\"nivel\">` con 3 `<option>`; un `<textarea name=\"notas\">`; una casilla `type=\"checkbox\"` `name=\"acepto\"` `required` y un `<button type=\"submit\">`. **Cada** campo con su `id`, `name` y un `<label for>` que apunte a ese `id`.",
        solution=_doc("Inscripción", """
  <h1>Inscripción al torneo</h1>
  <form action="#" method="post">
    <p>
      <label for="nombre">Nombre</label>
      <input type="text" id="nombre" name="nombre" required minlength="2" autocomplete="name">
    </p>
    <p>
      <label for="correo">Correo</label>
      <input type="email" id="correo" name="correo" required>
    </p>
    <p>
      <label for="edad">Edad</label>
      <input type="number" id="edad" name="edad" min="6" max="99">
    </p>
    <fieldset>
      <legend>Plan</legend>
      <input type="radio" id="plan-basico" name="plan" value="basico">
      <label for="plan-basico">Básico</label>
      <input type="radio" id="plan-pro" name="plan" value="pro">
      <label for="plan-pro">Pro</label>
    </fieldset>
    <p>
      <label for="nivel">Nivel</label>
      <select id="nivel" name="nivel">
        <option>Principiante</option>
        <option>Intermedio</option>
        <option>Avanzado</option>
      </select>
    </p>
    <p>
      <label for="notas">Notas</label>
      <textarea id="notas" name="notas" rows="3"></textarea>
    </p>
    <p>
      <input type="checkbox" id="acepto" name="acepto" required>
      <label for="acepto">Acepto las reglas</label>
    </p>
    <button type="submit">Inscribirme</button>
  </form>
"""),
        q=("Dos radios deben ser mutuamente excluyentes. ¿Qué atributo lo logra?",
           ["El mismo `id` en ambos", "El mismo `name` en ambos", "El mismo `value` en ambos", "`required` en uno solo"], 1,
           "Los radios con el mismo `name` forman un grupo: marcar uno desmarca los otros. El `id` debe ser único."),
    ),
    "3.1": dict(
        exercise="Club de lectura accesible. Maqueta: un enlace de salto `<a class=\"salto\" href=\"#contenido\">Saltar al contenido</a>` como primer elemento del `<body>`; un `<header>` con el único `<h1>` y un `<nav aria-label=\"Menú principal\">` con una `<ul>` de 3 `<li><a>`; un `<main id=\"contenido\">` con **dos** `<section>`, cada una con `aria-labelledby` apuntando al `id` de su propio `<h2>` (`libros-titulo` y `eventos-titulo`) y un párrafo; un `<aside>` con un `<h2>` y un párrafo; y un `<footer>` con un párrafo. Solo un `<h1>`.",
        solution=_doc("Club de lectura", """
  <a class="salto" href="#contenido">Saltar al contenido</a>
  <header>
    <h1>Club de lectura</h1>
    <nav aria-label="Menú principal">
      <ul>
        <li><a href="#libros-titulo">Libros</a></li>
        <li><a href="#eventos-titulo">Eventos</a></li>
        <li><a href="#contacto">Contacto</a></li>
      </ul>
    </nav>
  </header>
  <main id="contenido">
    <section aria-labelledby="libros-titulo">
      <h2 id="libros-titulo">Libros del mes</h2>
      <p>Este mes leemos novelas de aventuras.</p>
    </section>
    <section aria-labelledby="eventos-titulo">
      <h2 id="eventos-titulo">Próximos eventos</h2>
      <p>Cada jueves nos reunimos a conversar.</p>
    </section>
  </main>
  <aside>
    <h2>Dato curioso</h2>
    <p>El libro más prestado fue una novela de misterio.</p>
  </aside>
  <footer>
    <p id="contacto">Club de lectura, todos los derechos reservados.</p>
  </footer>
"""),
        q=("¿Para qué sirve un enlace «Saltar al contenido» al inicio de la página?",
           ["Para que los usuarios de teclado y lectores de pantalla eviten repetir el menú en cada página", "Para mejorar el diseño visual del menú", "Para cargar la página más rápido", "Para cambiar el idioma"], 0,
           "Quien navega con teclado tendría que recorrer todo el menú cada vez; el enlace de salto le lleva directo al `<main>`."),
    ),
    "3.2": dict(
        exercise="Guerra de selectores. Crea un `<h1 id=\"titulo\">`, un primer `<p>` normal, un segundo `<p class=\"destacado\">`, un `<nav>` con 2 enlaces y una `<ul>` con 3 `<li>`. Escribe **estas reglas exactas** (sin `!important`): `h1` color `black`; `#titulo` color `navy` (debe ganarle a `h1` por especificidad); `p` color `#333`; `.destacado` color `crimson`; `p.destacado` con `font-weight: 700`; `nav a` con `text-decoration: none`; `nav a:hover` con `text-decoration: underline`; `ul > li` con `list-style: square`. El orden en el CSS no debe ser lo que decide el color del título: pon `#titulo` antes de `h1`.",
        solution=_doc("Selectores", """
  <h1 id="titulo">Mi página con estilo</h1>
  <p>Este es un párrafo normal.</p>
  <p class="destacado">Este es un párrafo destacado.</p>
  <nav><a href="#">Inicio</a> <a href="#">Blog</a></nav>
  <ul>
    <li>Primero</li>
    <li>Segundo</li>
    <li>Tercero</li>
  </ul>
""", css="""
    #titulo { color: navy; }
    h1 { color: black; }
    p { color: #333; }
    .destacado { color: crimson; }
    p.destacado { font-weight: 700; }
    nav a { text-decoration: none; }
    nav a:hover { text-decoration: underline; }
    ul > li { list-style: square; }
"""),
        q=("`#titulo { color: navy }` está escrito **antes** de `h1 { color: black }` y el `<h1>` tiene `id=\"titulo\"`. ¿De qué color se ve?",
           ["Negro, porque la regla que va después gana siempre", "Azul marino, porque el id es más específico que la etiqueta", "Depende del navegador", "No se aplica ninguno por el conflicto"], 1,
           "Primero cuenta la especificidad (id > clase > etiqueta); el orden solo desempata cuando es igual."),
    ),
    "4.1": dict(
        exercise="Paleta exacta. Con un `<h1>`, un `<h2>`, dos `<p>` y un enlace `<a>`, escribe: `body` con `font-family` que termine en `sans-serif`, `background-color: #fdf6e3`, `color: #222` y `line-height: 1.6`; `h1` con `color: #b5371b`, `text-align: center` y `font-weight: 700`; `h2` con `font-size: 1.5rem` y `color: #b5371b`; `p` con `font-size: 1.1rem`; `a` con `color: #1d3557` y `text-decoration: none`; `a:hover` con `text-decoration: underline`. Los colores van exactamente en hexadecimal como se indican.",
        solution=_doc("Bienvenida", """
  <h1>Bienvenida</h1>
  <h2>Primeros pasos</h2>
  <p>Aprender CSS es como decorar tu casa: primero colores y letras.</p>
  <p>Cada regla cambia un detalle.</p>
  <a href="#">Seguir leyendo</a>
""", css="""
    body {
      font-family: Verdana, sans-serif;
      background-color: #fdf6e3;
      color: #222;
      line-height: 1.6;
    }
    h1 { color: #b5371b; text-align: center; font-weight: 700; }
    h2 { font-size: 1.5rem; color: #b5371b; }
    p { font-size: 1.1rem; }
    a { color: #1d3557; text-decoration: none; }
    a:hover { text-decoration: underline; }
"""),
        q=("¿Qué significa `line-height: 1.6` en el `body`?",
           ["1.6 píxeles de alto de línea", "Una altura de línea de 1.6 veces el tamaño de la letra, heredada por los hijos", "El texto ocupa el 160 % del ancho", "Un margen de 1.6 em"], 1,
           "Un número sin unidad es un multiplicador del tamaño de fuente de cada elemento: se adapta si el texto cambia de tamaño."),
    ),
    "4.2": dict(
        exercise="Dos tarjetas de producto. Crea dos `<div class=\"tarjeta\">`, cada una con un `<h2>` y un `<p>`. Reglas exactas: `.tarjeta` con `width: 300px`, `padding: 16px`, `border: 2px solid #2a6f97`, `margin: 20px auto`, `box-sizing: border-box`, `border-radius: 12px` y `overflow: hidden`; `.tarjeta h2` con `margin: 0 0 8px`; `.tarjeta p` con `margin: 0`. Las dos tarjetas comparten la misma clase y no llevan `style` en línea.",
        solution=_doc("Mis tarjetas", """
  <div class="tarjeta">
    <h2>Cuaderno</h2>
    <p>Cien hojas de papel reciclado.</p>
  </div>
  <div class="tarjeta">
    <h2>Lápiz</h2>
    <p>Grafito suave, ideal para dibujar.</p>
  </div>
""", css="""
    .tarjeta {
      width: 300px;
      padding: 16px;
      border: 2px solid #2a6f97;
      margin: 20px auto;
      box-sizing: border-box;
      border-radius: 12px;
      overflow: hidden;
      background: #e8f1f8;
    }
    .tarjeta h2 { margin: 0 0 8px; }
    .tarjeta p { margin: 0; }
"""),
        q=("Con `box-sizing: content-box` (el valor por defecto), `width: 300px`, `padding: 20px` y `border: 2px solid`, ¿cuánto ocupa la caja en horizontal?",
           ["300px", "340px", "344px", "320px"], 2,
           "En `content-box` el ancho es solo el contenido: 300 + 20 + 20 de padding + 2 + 2 de borde = 344px. Con `border-box` serían 300px."),
    ),
    "5.1": dict(
        exercise="Tablero de posiciones. Crea: un `<header>` con `position: sticky`, `top: 0` y `z-index: 100`; un `<div class=\"contenedor\">` con `position: relative` que contenga un `<span class=\"badge\">` con `position: absolute`, `top: 6px`, `right: 6px` y `z-index: 10`; tres `<span class=\"caja\">` con `display: inline-block`; un `<p class=\"oculto\">` con `display: none`; un `<p class=\"invisible\">` con `visibility: hidden`; y un `<a class=\"subir\" href=\"#\">` con `position: fixed`, `bottom: 16px` y `right: 16px`.",
        solution=_doc("Mi tienda", """
  <header>Mi tienda</header>
  <div class="contenedor">
    <span class="badge">Oferta</span>
    <p>Zapatillas deportivas.</p>
  </div>
  <span class="caja">A</span><span class="caja">B</span><span class="caja">C</span>
  <p class="oculto">Texto que no ocupa lugar</p>
  <p class="invisible">Texto que sí ocupa lugar, pero no se ve</p>
  <a class="subir" href="#">Subir</a>
""", css="""
    header { position: sticky; top: 0; z-index: 100; background: #1d3557; color: #fff; padding: 10px; }
    .contenedor { position: relative; border: 1px solid #999; padding: 30px; margin: 16px 0; }
    .badge { position: absolute; top: 6px; right: 6px; z-index: 10; background: gold; padding: 2px 8px; }
    .caja { display: inline-block; width: 80px; height: 40px; background: #a8dadc; margin: 4px; }
    .oculto { display: none; }
    .invisible { visibility: hidden; }
    .subir { position: fixed; bottom: 16px; right: 16px; background: #1d3557; color: #fff; padding: 8px 12px; }
"""),
        q=("¿Qué diferencia hay entre `display: none` y `visibility: hidden`?",
           ["Ninguna: los dos ocultan igual", "`display: none` quita el elemento del flujo; `visibility: hidden` lo oculta pero conserva su espacio", "`visibility: hidden` lo quita del flujo y `display: none` conserva el espacio", "`display: none` solo funciona en imágenes"], 1,
           "Con `display: none` el elemento desaparece y no ocupa lugar; con `visibility: hidden` no se ve, pero su hueco sigue ahí."),
    ),
    "5.2": dict(
        exercise="Barra y centrado con flex. Crea un `<div class=\"menu\">` con tres `<a class=\"item\">` y un `<div class=\"centro\">` con un `<div class=\"caja\">` dentro. Reglas exactas: `.menu` con `display: flex`, `justify-content: space-between`, `align-items: center`, `gap: 16px` y `flex-wrap: wrap`; `.item` con `flex: 1 1 120px`; `.item.grande` (pon la clase `grande` al segundo item) con `flex-grow: 2`; `.centro` con `display: flex`, `justify-content: center`, `align-items: center` y `min-height: 200px`.",
        solution=_doc("Flexbox", """
  <div class="menu">
    <a class="item" href="#">Inicio</a>
    <a class="item grande" href="#">Tienda</a>
    <a class="item" href="#">Ayuda</a>
  </div>
  <div class="centro">
    <div class="caja">Centrada</div>
  </div>
""", css="""
    .menu {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      flex-wrap: wrap;
      background: #264653;
      padding: 12px;
    }
    .item { flex: 1 1 120px; text-align: center; color: #fff; text-decoration: none; }
    .item.grande { flex-grow: 2; }
    .centro { display: flex; justify-content: center; align-items: center; min-height: 200px; background: #e9f5db; }
    .caja { background: #264653; color: #fff; padding: 16px; }
"""),
        q=("En un contenedor `display: flex` con `flex-direction: row`, ¿qué eje controla `justify-content`?",
           ["El eje vertical", "El eje principal (horizontal en una fila)", "El eje transversal", "Ninguno, solo `align-items` alinea"], 1,
           "`justify-content` reparte el espacio en el eje principal; `align-items` trabaja en el transversal."),
    ),
    "6.1": dict(
        exercise="Galería con rejilla. Crea un `<div class=\"galeria\">` con 6 hijos `<div class=\"foto\">` (el primero también con la clase `destacada`) y un `<p class=\"pie\">` como séptimo hijo. Reglas exactas: `.galeria` con `display: grid`, `grid-template-columns: repeat(3, 1fr)`, `gap: 12px` y `grid-auto-rows: 100px`; `.foto.destacada` con `grid-column: span 2` y `grid-row: span 2`; `.pie` con `grid-column: 1 / -1`.",
        solution=_doc("Galería", """
  <div class="galeria">
    <div class="foto destacada">Uno</div>
    <div class="foto">Dos</div>
    <div class="foto">Tres</div>
    <div class="foto">Cuatro</div>
    <div class="foto">Cinco</div>
    <div class="foto">Seis</div>
    <p class="pie">Fin de la galería</p>
  </div>
""", css="""
    .galeria {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      grid-auto-rows: 100px;
    }
    .foto { background: #bde0fe; padding: 8px; text-align: center; }
    .foto.destacada { grid-column: span 2; grid-row: span 2; background: #ffc8dd; }
    .pie { grid-column: 1 / -1; margin: 0; }
"""),
        q=("¿Qué significa `1fr` en `grid-template-columns`?",
           ["Una columna de 1 píxel", "Una fracción del espacio libre del contenedor", "El 1 % del ancho de la pantalla", "Una columna que no crece"], 1,
           "`fr` reparte el espacio sobrante: `repeat(3, 1fr)` crea tres columnas de igual ancho."),
    ),
    "6.2": dict(
        exercise="Mobile first de verdad. Incluye `<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">`. `.contenedor` con `display: flex` y `flex-direction: column` por defecto, con dos `<div class=\"bloque\">` (`flex: 1`) dentro. Una `<img>` con `alt` y `max-width: 100%` y `height: auto`. Con `@media (min-width: 700px)`, `.contenedor` pasa a `flex-direction: row`. Con `@media (min-width: 1000px)`, `.contenedor` además tiene `max-width: 960px` y `margin: 0 auto`. Las reglas base no deben estar dentro de ninguna media query.",
        solution=_doc("Mi página responsive", """
  <div class="contenedor">
    <div class="bloque">Texto principal</div>
    <div class="bloque">Texto secundario</div>
  </div>
  <img src="foto.jpg" alt="Ciudad de noche" width="400" height="250">
""", css="""
    .contenedor { display: flex; flex-direction: column; gap: 12px; }
    .bloque { background: #ffd6a5; padding: 20px; flex: 1; }
    img { max-width: 100%; height: auto; }
    @media (min-width: 700px) {
      .contenedor { flex-direction: row; }
    }
    @media (min-width: 1000px) {
      .contenedor { max-width: 960px; margin: 0 auto; }
    }
""", cabeza=_VIEWPORT),
        q=("¿Qué significa «mobile first» al escribir media queries?",
           ["Diseñar solo para móviles", "Escribir primero los estilos base para pantallas pequeñas y ampliarlos con `min-width`", "Usar `max-width` en todo", "Ocultar el contenido en escritorio"], 1,
           "Se parte del diseño móvil (sin media query) y se añaden mejoras en pantallas más anchas con `@media (min-width: ...)`."),
    ),
    "7.1": dict(
        exercise="Tema con variables. En `:root` define `--color-principal` (un color en hex, rgb o hsl), `--color-fondo` (un color), `--espacio` con `16px` y `--radio` con `8px`. Usa `var()` así: `body` con `background-color: var(--color-fondo)`; `h1` con `color: var(--color-principal)`; `.boton` con `background-color: var(--color-principal)`, `padding: var(--espacio)`, `border-radius: var(--radio)` y `color: var(--color-texto, #fff)` (con valor de respaldo `#fff`). Añade `@media (prefers-color-scheme: dark)` que redefina `--color-fondo` dentro de `:root`.",
        solution=_doc("Mi marca", """
  <h1>Mi marca</h1>
  <a class="boton" href="#">Suscribirme</a>
""", css="""
    :root {
      --color-principal: #d62828;
      --color-fondo: #fff8f0;
      --espacio: 16px;
      --radio: 8px;
    }
    body { background-color: var(--color-fondo); }
    h1 { color: var(--color-principal); }
    .boton {
      display: inline-block;
      background-color: var(--color-principal);
      color: var(--color-texto, #fff);
      padding: var(--espacio);
      border-radius: var(--radio);
    }
    @media (prefers-color-scheme: dark) {
      :root { --color-fondo: #1b1b1b; }
    }
"""),
        q=("`color: var(--color-texto, #fff)` y `--color-texto` no está definida. ¿Qué color usa?",
           ["Ninguno: la declaración se ignora", "Blanco, el valor de respaldo", "Negro", "El color heredado del padre siempre"], 1,
           "El segundo argumento de `var()` es el valor de respaldo que se usa cuando la variable no existe."),
    ),
    "7.2": dict(
        exercise="Interfaz con vida. Crea un `<a class=\"boton\">`, un `<p class=\"latido\">` y un `<div class=\"tarjeta\">`. `.boton` con `transition: background-color 0.3s ease`; `.boton:hover` con `background-color` y `transform: translateY(-2px)`; `.boton:focus-visible` con `outline`. Define `@keyframes latido` y `@keyframes aparecer`. `.latido` con `animation: latido 1s ease-in-out infinite alternate`; `.tarjeta` con `animation: aparecer 0.6s ease-out both`. Respeta a quien prefiere menos movimiento: dentro de `@media (prefers-reduced-motion: reduce)`, `.latido` y `.tarjeta` con `animation: none`.",
        solution=_doc("Animaciones", """
  <a class="boton" href="#">Pasa el mouse</a>
  <p class="latido">Estoy vivo</p>
  <div class="tarjeta">Aparezco suavemente</div>
""", css="""
    .boton {
      display: inline-block;
      padding: 12px 20px;
      background: #2a9d8f;
      color: #fff;
      border-radius: 8px;
      transition: background-color 0.3s ease;
    }
    .boton:hover { background-color: #1b6b61; transform: translateY(-2px); }
    .boton:focus-visible { outline: 3px solid #e9c46a; }
    @keyframes latido {
      from { transform: scale(1); }
      to { transform: scale(1.15); }
    }
    @keyframes aparecer {
      from { opacity: 0; }
      to { opacity: 1; }
    }
    .latido { animation: latido 1s ease-in-out infinite alternate; }
    .tarjeta { animation: aparecer 0.6s ease-out both; }
    @media (prefers-reduced-motion: reduce) {
      .latido { animation: none; }
      .tarjeta { animation: none; }
    }
"""),
        q=("¿Qué propiedades conviene animar para que sea fluido y barato para el navegador?",
           ["`width` y `height`", "`transform` y `opacity`", "`margin` y `padding`", "`font-size` y `top`"], 1,
           "`transform` y `opacity` no obligan a recalcular el diseño de la página, por eso se animan con suavidad."),
    ),
    "8.1": dict(
        exercise="Tarjetas con BEM. Escribe dos `<article>`: `class=\"tarjeta\"` y `class=\"tarjeta tarjeta--destacada\"`, cada uno con hijos `.tarjeta__titulo` (un `<h2>`), `.tarjeta__texto` (un `<p>`) y `.tarjeta__enlace` (un `<a>` con texto descriptivo: nada de `clic aquí`), **sin** atributos `style`. CSS: reseteo `*` con `box-sizing: border-box`; `.tarjeta--destacada` con `border-color: #e76f51`; una regla `:focus-visible` con `outline`; `.tarjeta__enlace` con `animation: parpadeo 1s infinite` y su `@keyframes parpadeo`; y `@media (prefers-reduced-motion: reduce)` que ponga `animation: none` a `.tarjeta__enlace`.",
        solution=_doc("Tarjetas BEM", """
  <article class="tarjeta">
    <h2 class="tarjeta__titulo">Aprende CSS</h2>
    <p class="tarjeta__texto">Un curso corto y práctico.</p>
    <a class="tarjeta__enlace" href="#css">Empezar el curso de CSS</a>
  </article>
  <article class="tarjeta tarjeta--destacada">
    <h2 class="tarjeta__titulo">Aprende HTML</h2>
    <p class="tarjeta__texto">La base de toda página.</p>
    <a class="tarjeta__enlace" href="#html">Empezar el curso de HTML</a>
  </article>
""", css="""
    * , *::before, *::after { box-sizing: border-box; }
    .tarjeta { border: 1px solid #ccc; padding: 16px; max-width: 320px; margin: 12px 0; }
    .tarjeta--destacada { border-color: #e76f51; }
    .tarjeta__enlace { animation: parpadeo 1s infinite; }
    :focus-visible { outline: 3px solid #0b5fff; outline-offset: 2px; }
    @keyframes parpadeo { 50% { opacity: 0.6; } }
    @media (prefers-reduced-motion: reduce) {
      .tarjeta__enlace { animation: none; }
    }
"""),
        q=("En BEM, ¿qué significa `tarjeta--destacada`?",
           ["Un elemento hijo de la tarjeta", "Una variante (modificador) del bloque `tarjeta`", "Un id obligatorio", "Una pseudo-clase"], 1,
           "En BEM, `bloque__elemento` nombra una parte y `bloque--modificador` una variante del mismo bloque."),
    ),
    "8.2": dict(
        exercise="Barra de navegación accesible. Crea `<header class=\"barra\">` con un `<button class=\"menu-toggle\" aria-expanded=\"false\" aria-controls=\"menu\">` y un `<nav aria-label=\"Menú principal\">` con `<ul class=\"nav\" id=\"menu\">` y 3 `<li><a>` (el primer enlace con `aria-current=\"page\"`). `.nav` con `display: flex`, `flex-direction: column` y `list-style: none`; con `@media (min-width: 700px)`: `.nav` pasa a `row` y `.menu-toggle` a `display: none`. `.nav a` con `transition`, `.nav a:hover` con otro `color` y `.nav a[aria-current=page]` con `font-weight: 700`. Incluye la meta `viewport`.",
        solution=_doc("Panadería Sol", """
  <header class="barra">
    <p class="logo">Panadería Sol</p>
    <button class="menu-toggle" aria-expanded="false" aria-controls="menu">Menú</button>
    <nav aria-label="Menú principal">
      <ul class="nav" id="menu">
        <li><a href="#inicio" aria-current="page">Inicio</a></li>
        <li><a href="#productos">Productos</a></li>
        <li><a href="#contacto">Contacto</a></li>
      </ul>
    </nav>
  </header>
""", css="""
    .barra { background: #6a040f; color: #fff; padding: 12px; }
    .nav { display: flex; flex-direction: column; gap: 8px; list-style: none; padding: 0; }
    .nav a { color: #fff; text-decoration: none; transition: color 0.3s; }
    .nav a:hover { color: #ffba08; }
    .nav a[aria-current=page] { font-weight: 700; }
    @media (min-width: 700px) {
      .nav { flex-direction: row; gap: 24px; }
      .menu-toggle { display: none; }
    }
""", cabeza=_VIEWPORT),
        q=("¿Para qué sirve `aria-current=\"page\"` en un enlace del menú?",
           ["Para subrayarlo automáticamente", "Para indicar a las tecnologías de apoyo cuál es la página actual", "Para abrirlo en otra pestaña", "Para desactivarlo"], 1,
           "Es información semántica: el lector de pantalla anuncia «página actual». Además sirve de gancho para dar estilo con `[aria-current=page]`."),
    ),
    "8.3": dict(
        exercise="Landing completa y accesible. `<header>` con `<nav aria-label>` y 2 enlaces; `<main>` con `<section class=\"hero\">` (`<h1>`, `<p>` y `<a class=\"boton\">`), `<section class=\"beneficios\" aria-labelledby=\"beneficios-titulo\">` con un `<h2 id=\"beneficios-titulo\">` y 3 `<article class=\"beneficio\">`, y una sección con un `<form>` (campo `email` con `required`, `id`, `name` y su `<label for>`); `<footer>`. CSS: `--color-principal` y `--espacio` en `:root`, usadas en `.hero`; `.beneficios` con `display: grid`, una columna por defecto y `repeat(3, 1fr)` en `@media (min-width: 700px)`; `.boton` con `transition` y `.boton:hover` con `transform`; `@media (prefers-reduced-motion: reduce)` con `.boton` sin `transition`; y la meta `viewport`.",
        solution=_doc("Cocina fácil", """
  <header class="cabecera">
    <nav aria-label="Menú principal">
      <a href="#beneficios-titulo">Beneficios</a>
      <a href="#registro">Registro</a>
    </nav>
  </header>
  <main>
    <section class="hero">
      <h1>Cocina fácil en casa</h1>
      <p>Recetas rápidas para cada día.</p>
      <a class="boton" href="#registro">Quiero recibirlas</a>
    </section>
    <section class="beneficios" aria-labelledby="beneficios-titulo">
      <h2 id="beneficios-titulo">Por qué te gustará</h2>
      <article class="beneficio"><h3>Rápidas</h3><p>Listas en 20 minutos.</p></article>
      <article class="beneficio"><h3>Baratas</h3><p>Ingredientes de siempre.</p></article>
      <article class="beneficio"><h3>Ricas</h3><p>Sabor casero.</p></article>
    </section>
    <section id="registro">
      <h2>Recibe una receta por semana</h2>
      <form action="#" method="post">
        <label for="correo">Tu correo</label>
        <input type="email" id="correo" name="email" required>
        <button type="submit" class="boton">Suscribirme</button>
      </form>
    </section>
  </main>
  <footer><p>2026 Cocina fácil</p></footer>
""", css="""
    :root { --color-principal: #e76f51; --espacio: 16px; }
    * { box-sizing: border-box; }
    body { font-family: Arial, sans-serif; line-height: 1.6; margin: 0; }
    .cabecera nav { display: flex; gap: var(--espacio); padding: var(--espacio); }
    .hero { text-align: center; padding: 48px var(--espacio); background: var(--color-principal); color: #fff; }
    .boton {
      display: inline-block;
      background: #264653;
      color: #fff;
      padding: 10px 20px;
      border: 0;
      border-radius: 8px;
      transition: transform 0.3s;
    }
    .boton:hover { transform: translateY(-2px); }
    .beneficios { display: grid; grid-template-columns: 1fr; gap: var(--espacio); padding: var(--espacio); }
    @media (min-width: 700px) {
      .beneficios { grid-template-columns: repeat(3, 1fr); }
    }
    @media (prefers-reduced-motion: reduce) {
      .boton { transition: none; }
    }
""", cabeza=_VIEWPORT),
        q=("¿Por qué un `<form>` accesible necesita `<label for>` en cada campo?",
           ["Para que el campo sea más grande", "Para que el lector de pantalla anuncie el campo y se pueda activar pulsando su texto", "Para validar el correo", "Para ocultar el campo"], 1,
           "El label asociado da nombre al campo para las tecnologías de apoyo y agranda el área clicable."),
    ),
}


def _aplicar_endurecimiento():
    for l in LESSONS:
        h = _HARD.get(l["id"])
        if not h:
            continue
        l["exercise"] = h["exercise"]
        l["solution"] = h["solution"]
        l["solution_stdin"] = ""
        if len(l["quiz"]) < 3:
            l["quiz"] = list(l["quiz"]) + [h["q"]]


_aplicar_endurecimiento()
