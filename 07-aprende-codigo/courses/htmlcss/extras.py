# -*- coding: utf-8 -*-
# Variedad por lección: predice qué se vería (no se ejecuta), caza el bug (solución saboteada) y 3 pistas progresivas.
# Verificar con: python tools/verificar_extras.py htmlcss

PROJECT = dict(
    name="Frontend de una tienda",
    goal="De cero al frontend real de una tienda en línea: páginas con estructura, contenido, estilo, maquetación adaptable, formularios y accesibilidad.",
    layers=['Estructura', 'Contenido', 'Estilo', 'Maquetación', 'Formularios', 'Accesibilidad'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Estructura', name='Documento base', why='El esqueleto HTML5 con idioma, codificación y título: sin él, ni el navegador ni Google entienden tu tienda.'),
        incident=dict(
            story='Soporte: en la ficha del agente, la ñ y las tildes salen convertidas en símbolos raros.',
            log='Pantalla: "Año de ingreso: 2024, niño prodigio." se ve como "AÃ±o de ingreso: 2024, niÃ±o prodigio."\nValidador: Warning: The character encoding was not declared. Proceeding using windows-1252.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <title>Ficha secreta</title>
</head>
<body>
  <h1>Agente 007</h1>
  <p>Especialidad: descifrar mensajes y resolver acertijos.</p>
  <p>Año de ingreso: 2024, niño prodigio.</p>
</body>
</html>''',
            options=[
                'Falta el atributo lang en la etiqueta html, y por eso no reconoce los acentos.',
                'El head no declara meta charset UTF-8, así que el navegador adivina windows-1252 y lee mal los bytes de la ñ y las tildes.',
                'Las letras con tilde deben escribirse siempre como entidades (&ntilde;, &aacute;) para que se vean bien.',
                'El título del head debería incluir los acentos para que el navegador sepa que el texto los usa.',
            ],
            correct=1,
            why='Sin la declaración, el navegador interpreta los bytes con una codificación antigua. Añade meta charset="UTF-8" como primer hijo del head y guarda el archivo en UTF-8; las entidades solo son un parche.'),
        decide=dict(
            kind='edge',
            q='Tu página está en español, pero incluyes una cita en inglés de un párrafo. Un lector de pantalla la está leyendo con pronunciación española. ¿Qué haces?',
            options=[
                'Cambias lang a "en" en el html para que lea bien la cita; el resto lo entiende igual.',
                'No haces nada: el lector detecta solo el idioma de cada frase.',
                'Dejas lang="es" en html y pones lang="en" solo en el elemento que contiene la cita.',
                'Quitas el atributo lang de todo el documento para que no se equivoque.',
            ],
            correct=2,
            why='El idioma se hereda y se puede cambiar por elemento. Declara el idioma principal en html y marca las excepciones con lang. Cambiaría si la página fuera bilingüe a partes iguales: entonces separarías en dos páginas con su propio lang.'),
        refactor=dict(
            story='La ficha funciona, pero el aspecto está pegado en las etiquetas y hay trucos de formato de los años noventa.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="description" content="Ficha de agente secreto con sus datos y su meta">
  <title>Ficha secreta</title>
</head>
<body>
  <h1 style="color:#b5371b;font-size:32px">Agente 007</h1>
  <p>Nombre en clave: <b>Cero Cero Siete</b>.</p>
  <br><br>
  <p><i>Especialidad:</i> descifrar mensajes y resolver acertijos.</p>
  <p id="meta">Meta: construir mi primera página web.</p>
</body>
</html>
''',
            smells=[
                'El aspecto está escrito dentro de las etiquetas en vez de vivir en el CSS.',
                'Se usan etiquetas de formato visual que no dicen qué significa el texto.',
                'Se separan líneas con saltos en vez de usar elementos propios.',
            ],
            rules=[
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Sin etiquetas de formato visual', '<(b|i|font|center)\\b', 0, 0),
                ('Sin saltos br', '<br\\b', 0, 0),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="description" content="Ficha de agente secreto con sus datos y su meta">
  <title>Ficha secreta</title>
</head>
<body>
  <h1>Agente 007</h1>
  <p>Nombre en clave: Cero Cero Siete.</p>
  <p>Especialidad: descifrar mensajes y resolver acertijos.</p>
  <p id="meta">Meta: construir mi primera página web.</p>
</body>
</html>
'''),
        predict=dict(
            code=r'''<body>
  <h1>Hola</h1>
  <p>Primera línea
  <p>Segunda línea</p>
  <!-- <p>Tercera línea</p> -->
</body>''',
            options=["Un título y tres párrafos, porque el comentario también se muestra", "Solo el título: el primer párrafo no se cerró y rompe todo lo que sigue", "Un título y dos párrafos; el comentario no se ve en la página", "Un título y dos párrafos, y el comentario aparece en gris como nota"],
            correct=2,
            why="Los comentarios `<!-- -->` nunca se muestran. Además, el navegador cierra solo un `<p>` cuando empieza otro, aunque conviene cerrarlos tú."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi primera página</title>
</head>
<body>
  <h1>Ana Pérez</h2>
  <p>Me encanta construir páginas web y aprender cosas nuevas.
  <p>Mi meta: crear mi propia tienda en línea.</p>
</body>
</html>
''',
            story="Un pasante cerró el título con la etiqueta equivocada y se fue a almorzar. El navegador quedó adivinando.",
            bugs=2),
        hints=[
            "Todo documento HTML lleva un título y párrafos dentro de `body`; piensa en `h1` y `p`.",
            "Escribe `<h1>` con tu nombre y dos `<p>` debajo; cada etiqueta que abres, la cierras.",
            "Esqueleto: `<body><h1>Nombre</h1><p>texto</p><p>meta</p></body>` dentro de `html`, con `head` y `title`.",
        ]),
    "1.2": dict(
        piece=dict(layer='Contenido', name='Textos y títulos', why='Presenta la tienda con títulos jerárquicos y texto con énfasis, para que se lea y se indexe bien.'),
        incident=dict(
            story='Soporte: una usuaria con lector de pantalla dice que el artículo no tiene secciones y no puede saltar entre ellas.',
            log='Lector de pantalla, lista de encabezados: 1 encabezado (nivel 1: "Cómo estudiar mejor").\n"Organiza tu tiempo" y "Descansa" se leen como texto normal.\nVista: ambos títulos se ven grandes y en negrita.',
            code=r'''<body>
  <h1>Cómo estudiar mejor</h1>
  <p><font size="5"><b>Organiza tu tiempo</b></font></p>
  <p>Estudiar un poco cada día funciona mejor que una maratón.</p>
  <p><font size="5"><b>Descansa</b></font></p>
  <p>Tu cerebro aprende mientras descansa.</p>
</body>''',
            options=[
                'Falta una etiqueta nav alrededor de las secciones para que el lector las liste.',
                'Los títulos deberían ser h1, porque un h2 no se anuncia como encabezado.',
                'La etiqueta font es demasiado pequeña y el lector la ignora; basta con aumentar el size.',
                'Los títulos de sección son párrafos con tamaño y negrita puestos a mano: lucen como títulos, pero no son h2 y no aparecen en el esquema.',
            ],
            correct=3,
            why='El significado lo da la etiqueta, no el aspecto. Cambia cada párrafo falso por un h2 con el texto de la sección y deja el tamaño para el CSS.'),
        decide=dict(
            kind='tradeoff',
            q='Quieres resaltar la palabra "peligro" en un aviso. ¿Usas strong o em?',
            options=[
                'em, porque es la única que se ve en cursiva y cursiva llama más la atención.',
                'strong, porque marca importancia o urgencia; em se reserva para cambiar el énfasis al leer la frase.',
                'Cualquiera de las dos, son idénticas y solo cambian el aspecto.',
                'b, porque es más corta y la usan los profesionales para negrita.',
            ],
            correct=1,
            why='strong dice importancia y em dice énfasis; por defecto se ven negrita y cursiva, pero el aspecto se puede cambiar con CSS. Si solo quieres negrita sin significado (p. ej. un nombre de producto), b es válida.'),
        refactor=dict(
            story='El artículo se lee bien, pero está lleno de párrafos vacíos y saltos de línea para separar el contenido.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Cómo estudiar mejor</title>
</head>
<body>
  <h1>Cómo estudiar mejor</h1>
  <h2 style="font-size:24px">Organiza tu tiempo</h2>
  <p>&nbsp;</p>
  <p>Estudiar <strong>un poco cada día</strong> funciona mejor que una maratón.</p>
  <p>Con el <abbr title="Hypertext Markup Language">HTML</abbr> aprendes a estructurar texto con <code>&lt;p&gt;</code>.</p>
  <br><br>
  <h2>Descansa</h2>
  <p style="margin-left:0">Tu cerebro aprende <em>mientras descansa</em>, así que duerme bien.</p>
  <blockquote cite="https://example.com/fuente">
    <p>Lo que se hace con constancia, se logra.</p>
  </blockquote>
</body>
</html>
''',
            smells=[
                'Se usan espacios duros y saltos de línea para crear separación visual.',
                'Hay aspecto pegado dentro de las etiquetas.',
                'Los espacios en blanco están hechos con párrafos que no tienen texto.',
            ],
            rules=[
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Sin espacios duros', '&nbsp;', 0, 0),
                ('Sin saltos br', '<br\\b', 0, 0),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Cómo estudiar mejor</title>
</head>
<body>
  <h1>Cómo estudiar mejor</h1>
  <h2>Organiza tu tiempo</h2>
  <p>Estudiar <strong>un poco cada día</strong> funciona mejor que una maratón.</p>
  <p>Con el <abbr title="Hypertext Markup Language">HTML</abbr> aprendes a estructurar texto con <code>&lt;p&gt;</code>.</p>
  <h2>Descansa</h2>
  <p>Tu cerebro aprende <em>mientras descansa</em>, así que duerme bien.</p>
  <blockquote cite="https://example.com/fuente">
    <p>Lo que se hace con constancia, se logra.</p>
  </blockquote>
</body>
</html>
'''),
        predict=dict(
            code=r'''<h1>Mi blog</h1>
<h4>Hoy</h4>
<p>Hoy aprendí <strong>HTML</strong> y <em>me encantó</em>.</p>''',
            options=["HTML en cursiva y me encantó en negrita: strong es cursiva y em es negrita", "Un título grande, un subtítulo más pequeño, y en el párrafo HTML en negrita y me encantó en cursiva", "Todo el párrafo en negrita, porque contiene un strong", "El h4 no se ve: saltarse del h1 al h4 hace que el navegador lo ignore"],
            correct=1,
            why="`strong` marca importancia (negrita por defecto) y `em` énfasis (cursiva). Saltar de h1 a h4 es mala práctica para la jerarquía, pero se muestra igual."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Cómo estudiar mejor</title>
</head>
<body>
  <h1>Cómo estudiar mejor</h1>
  <h2>Organiza tu tiempo</h2>
  <p>Estudiar <b>un poco cada día</b> funciona mejor que una maratón.</p>
  <p>Define horarios y respétalos.</p>
  <h2>Descansa</h2>
  <p>Tu cerebro aprende <i>mientras descansa</i>, así que duerme bien.</p>
  <blockquote>Lo que se hace con constancia, se logra.</blockquote>
</body>
</html>
''',
            story="Un diseñador usó etiquetas solo por cómo se veían y el lector de pantalla se quedó sin saber qué era importante.",
            bugs=2),
        hints=[
            "Necesitas encabezados, párrafos y etiquetas que den énfasis con significado.",
            "Usa `h1`, dos `h2` con sus párrafos, `strong` para lo importante, `em` para el énfasis y un `blockquote`.",
            "Ejemplo de línea: `<p>Estudiar <strong>un poco cada día</strong> rinde más.</p>`; no uses `b` ni `i`.",
        ]),
    "1.3": dict(
        piece=dict(layer='Contenido', name='Enlaces e imágenes', why='Conecta las páginas y muestra las fotos de producto con texto alternativo.'),
        incident=dict(
            story='Soporte: en el álbum de viaje la foto sale como un cuadrito roto con un icono triste.',
            log='Consola: GET http://localhost:8000/imagenes/foto.jpg 404 (Not Found)\nPantalla: icono de imagen rota; no aparece ni la foto ni texto alternativo.\nEstructura del proyecto: index.html y foto.jpg están en la misma carpeta.',
            code=r'''<body>
  <h1>Álbum de viaje</h1>
  <figure>
    <img src="imagenes/foto.jpg" alt="Playa al atardecer"
         width="300" height="200">
    <figcaption>Atardecer en la costa</figcaption>
  </figure>
</body>''',
            options=[
                'La ruta relativa imagenes/foto.jpg apunta a una subcarpeta que no existe; la foto está junto al HTML y la ruta correcta es foto.jpg.',
                'Falta loading="lazy", sin él el navegador no pide la imagen.',
                'Las imágenes dentro de figure necesitan un enlace a su archivo para cargarse.',
                'El servidor no sirve archivos jpg; hay que convertir la foto a png.',
            ],
            correct=0,
            why='Una ruta relativa se cuenta desde la carpeta del HTML. Corrige el src a foto.jpg, o mueve la foto a una carpeta imagenes si prefieres ordenarlas así.'),
        decide=dict(
            kind='edge',
            q='Una foto es solo decorativa (una línea ornamental entre secciones). ¿Qué pones en su atributo alt?',
            options=[
                'alt vacío (alt=""), para que los lectores de pantalla la ignoren en vez de leer ruido.',
                'Quitas el atributo alt: si no hay descripción, no hace falta.',
                'El nombre del archivo, por ejemplo "linea-decorativa.png".',
                'Una descripción larga de cómo es la línea, para que nadie se pierda nada.',
            ],
            correct=0,
            why='alt ausente es un error (el lector lee el nombre del archivo); alt vacío dice "esto es adorno". Cambiaría si la imagen aportara información: entonces describe lo que comunica, no cómo se ve.'),
        refactor=dict(
            story='El álbum funciona, pero tiene etiquetas obsoletas, estilos pegados y saltos de línea de más.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Álbum de viaje</title>
</head>
<body>
  <h1>Álbum de viaje</h1>
  <figure>
    <img style="border:0" src="foto.jpg" alt="Playa al atardecer con palmeras" width="300" height="200" loading="lazy">
    <figcaption>Atardecer en la costa</figcaption>
  </figure>
  <br>
  <p>Más ideas en <a href="https://example.com" target="_blank" rel="noopener noreferrer">el sitio de viajes</a>.</p>
  <center><p><a href="#contacto">Ir al contacto</a></p></center>
  <h2 id="contacto">Contacto</h2>
  <p>Escríbeme: <a href="mailto:hola@ejemplo.com">hola@ejemplo.com</a></p>
</body>
</html>
''',
            smells=[
                'Se usan etiquetas obsoletas de centrado.',
                'El aspecto de la imagen está pegado dentro de la etiqueta.',
                'Se separan bloques con saltos de línea en vez de usar los elementos adecuados.',
            ],
            rules=[
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Sin etiquetas obsoletas', '<(center|font)\\b', 0, 0),
                ('Sin saltos br', '<br\\b', 0, 0),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Álbum de viaje</title>
</head>
<body>
  <h1>Álbum de viaje</h1>
  <figure>
    <img src="foto.jpg" alt="Playa al atardecer con palmeras" width="300" height="200" loading="lazy">
    <figcaption>Atardecer en la costa</figcaption>
  </figure>
  <p>Más ideas en <a href="https://example.com" target="_blank" rel="noopener noreferrer">el sitio de viajes</a>.</p>
  <p><a href="#contacto">Ir al contacto</a></p>
  <h2 id="contacto">Contacto</h2>
  <p>Escríbeme: <a href="mailto:hola@ejemplo.com">hola@ejemplo.com</a></p>
</body>
</html>
'''),
        predict=dict(
            code=r'''<a href="#fin">Ir al final</a>
<img src="no-existe.png" alt="Gato dormido">
<p>Mucho texto...</p>
<h2 id="fin">Fin</h2>''',
            options=["No se muestra nada en lugar de la imagen: el alt solo lo leen los buscadores", "El enlace abre una página nueva llamada fin", "Da error y toda la página queda en blanco", "La imagen rota muestra el texto Gato dormido; al pulsar el enlace la página baja hasta Fin sin recargar"],
            correct=3,
            why="Si la imagen no carga, el navegador muestra su `alt`. Un enlace `#fin` salta al elemento con `id=\"fin\"` de la misma página."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Viajes</title>
</head>
<body>
  <h1>Viajes</h1>
  <img src="foto.jpg" width="300">
  <p>Más ideas en <a href="https://example.com" target="_blank">este sitio</a>.</p>
  <p><a href="#contacto">Saltar al contacto</a></p>
  <h2 id="contacto">Contacto</h2>
  <p>Escríbeme a hola@ejemplo.com</p>
</body>
</html>
''',
            story="Alguien dejó la foto sin descripción y abrió el enlace sin protección. La playa quedó muda y el sitio, expuesto.",
            bugs=2),
        hints=[
            "Piensa en `a` para los enlaces y `img` para la foto, más un `id` como destino.",
            "Un enlace externo con `target` y `rel`, una imagen con `alt` y `width`, un ancla `#contacto` y un `id=\"contacto\"`.",
            "Línea clave: `<a href=\"https://example.com\" target=\"_blank\" rel=\"noopener\">sitio</a>`; la imagen: `<img src=\"foto.jpg\" alt=\"...\" width=\"300\">`.",
        ]),
    "2.1": dict(
        piece=dict(layer='Contenido', name='Catálogo en listas y tablas', why='Ordena productos, pasos y tarifas en listas y tablas con encabezados claros.'),
        incident=dict(
            story='Soporte: en el horario, la última fila queda más corta que el resto y deja un hueco con el borde cortado.',
            log='Pantalla: la fila "Domingo libre" termina antes de la última columna; queda una celda vacía con el borde sin cerrar.\nValidador: Warning: table row 4 has 2 columns but previous rows have 3.',
            code=r'''<table>
  <caption>Horario de la semana</caption>
  <thead>
    <tr><th scope="col">Día</th><th scope="col">Hora</th><th scope="col">Actividad</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Lunes</th><td>18:00</td><td>HTML</td></tr>
  </tbody>
  <tfoot>
    <tr><td colspan="2">Domingo libre</td></tr>
  </tfoot>
</table>''',
            options=[
                'Las celdas del encabezado deberían ser td; las th descuadran las columnas.',
                'Falta un caption más ancho para compensar la fila corta.',
                'El colspan del pie vale 2 pero la tabla tiene 3 columnas: hay que usar colspan="3" para que la celda ocupe todo el ancho.',
                'El tfoot debe ir antes del tbody en el código para que quede completo.',
            ],
            correct=2,
            why='Una celda con colspan cuenta como varias columnas; si la suma no coincide, la fila queda coja. Cuenta las columnas del thead y ajusta el colspan a ese número.'),
        decide=dict(
            kind='tradeoff',
            q='Quieres que tres tarjetas de productos queden una al lado de otra. ¿Las pones en una tabla de una fila y tres celdas?',
            options=[
                'No: una tabla es para datos con filas y columnas relacionadas; para colocar tarjetas usas flex o grid con CSS.',
                'Una tabla de una fila con tres celdas, porque así las columnas quedan perfectas sin CSS.',
                'Sí, pero con atributo border="0" para que no se note que es una tabla.',
                'No, usas br entre tarjetas hasta que queden alineadas.',
            ],
            correct=1,
            why='Las tablas anuncian relación entre datos y un lector de pantalla las leerá como una cuadrícula de datos. La colocación visual va con CSS. Cambiaría si las tarjetas fueran de verdad datos comparables (precio por plan), entonces sí sería una tabla.'),
        refactor=dict(
            story='La tabla funciona, pero usa atributos de presentación antiguos y estilos pegados en las celdas.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi semana</title>
</head>
<body>
  <h1>Mi semana</h1>
  <ul>
    <li>Estudiar HTML<br></li>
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
  <table border="1" cellpadding="8">
    <caption>Horario de la semana</caption>
    <thead>
      <tr><th scope="col">Día</th><th scope="col">Hora</th><th scope="col">Actividad</th></tr>
    </thead>
    <tbody>
      <tr><th scope="row">Lunes</th><td style="text-align:center">18:00</td><td>HTML</td></tr>
      <tr><th scope="row">Martes</th><td>18:00</td><td>CSS</td></tr>
      <tr><th scope="row">Miércoles</th><td>19:00</td><td>Práctica</td></tr>
    </tbody>
    <tfoot>
      <tr><td colspan="3">Domingo libre</td></tr>
    </tfoot>
  </table>
</body>
</html>
''',
            smells=[
                'Los bordes y espaciados se definen con atributos antiguos de la tabla.',
                'El alineado se pone celda por celda dentro de las etiquetas.',
                'Hay saltos de línea sueltos dentro de elementos de lista.',
            ],
            rules=[
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Sin atributos de presentación', '\\s(border|cellpadding|cellspacing|bgcolor|align)\\s*=', 0, 0),
                ('Sin saltos br', '<br\\b', 0, 0),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi semana</title>
</head>
<body>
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
</body>
</html>
'''),
        predict=dict(
            code=r'''<ol>
  <li>Batir</li>
  <li>Hornear
    <ul><li>Calor arriba</li><li>Sin abrir</li></ul>
  </li>
  <li>Servir</li>
</ol>''',
            options=["Una lista numerada de 3 pasos; dentro de Hornear hay 2 viñetas", "Una lista numerada de 1 a 5, porque las viñetas también cuentan", "Tres viñetas sin números y dos subviñetas", "Hornear sin sublista: una `ul` no puede ir dentro de un `li`"],
            correct=0,
            why="Una lista puede anidarse dentro de un `li`. La numeración es de la lista `ol`; las viñetas de la `ul` interna llevan su propio conteo."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi semana</title>
</head>
<body>
  <h1>Mi semana</h1>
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
      <tr><th scope="col">Día</th><th scope="col">Hora</th><th scope="col">Actividad</th></tr>
    <tbody>
      <tr><td>Lunes</td><td>18:00</td><td>HTML</td></tr>
      <tr><td>Martes</td><td>18:00</td><td>CSS</td></tr>
      <tr><td>Miércoles</td><td>19:00</td><td>Práctica</td></tr>
    </tbody>
  </table>
</body>
</html>
''',
            story="El becario armó el horario a mano y se comió el título de la tabla y el encabezado. Nadie sabe ya qué columna es cuál.",
            bugs=2),
        hints=[
            "Piensa en listas (`ul`, `ol`) y en una tabla con encabezado y cuerpo.",
            "Dos listas con `li`, y una `table` con `caption`, `thead` para los `th` y `tbody` para las filas.",
            "Esqueleto: `<table><caption>..</caption><thead><tr><th scope=\"col\">..</th></tr></thead><tbody><tr><td>..</td></tr></tbody></table>`.",
        ]),
    "2.2": dict(
        piece=dict(layer='Formularios', name='Formulario de pedido', why='Recoge nombre, correo y plan del cliente con campos etiquetados y validación nativa.'),
        incident=dict(
            story='Soporte: al hacer clic en la etiqueta "Correo" no pasa nada y el lector de pantalla dice solo "campo de edición".',
            log='Pantalla: clic en "Correo" no mueve el foco al campo.\nLector de pantalla: "campo de edición, sin nombre".\nValidador: Error: The for attribute of the label element must refer to a non-hidden form control.',
            code=r'''<form action="#" method="post">
  <p>
    <label for="email">Correo</label>
    <input type="email" id="correo" name="correo" required>
  </p>
  <button type="submit">Inscribirme</button>
</form>''',
            options=[
                'El input necesita un atributo placeholder para que el lector le ponga nombre.',
                'El for del label ("email") no coincide con el id del input ("correo"), así que la etiqueta no está asociada al campo.',
                'Un label no puede ir dentro de un p; debe ser hermano del form.',
                'Falta aria-hidden en el label para que no se lea dos veces.',
            ],
            correct=1,
            why='La asociación es por igualdad exacta entre for e id. Haz que ambos digan "correo": así el clic enfoca el campo y el lector anuncia "Correo, campo de edición".'),
        decide=dict(
            kind='edge',
            q='Un campo de teléfono debe aceptar "+34 600 123 456" con espacios y signo más. ¿Qué tipo de input usas?',
            options=[
                'type="number": el teclado numérico es ideal para teléfonos.',
                'type="text" con pattern que solo admita dígitos.',
                'type="tel": muestra teclado numérico en móvil sin rechazar espacios ni el signo más.',
                'type="email", porque ya valida un formato específico.',
            ],
            correct=2,
            why='Los teléfonos no son números: pueden tener ceros a la izquierda, espacios y signos, y number los rechaza o los modifica. tel no valida formato, así que añade pattern solo si tu país tiene formato fijo.'),
        refactor=dict(
            story='El formulario funciona, pero tiene estilos pegados, saltos de línea entre campos y marcas de obligatorio con etiquetas obsoletas.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Inscripción</title>
</head>
<body>
  <h1>Inscripción al torneo</h1>
  <form action="#" method="post">
    <p>
      <label for="nombre">Nombre</label>
      <input style="width:200px" type="text" id="nombre" name="nombre" required minlength="2" autocomplete="name">
    </p>
    <p>
      <label for="correo">Correo <font color="red">*</font></label><br>
      <input type="email" id="correo" name="correo" required>
    </p>
    <p>
      <label for="edad">Edad</label>
      <input style="width:80px" type="number" id="edad" name="edad" min="6" max="99">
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
</body>
</html>
''',
            smells=[
                'El ancho de los campos está escrito dentro de las etiquetas.',
                'Se usan saltos de línea para separar los campos.',
                'Las marcas de obligatorio usan etiquetas obsoletas de color.',
            ],
            rules=[
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Sin etiquetas obsoletas', '<(center|font)\\b', 0, 0),
                ('Sin saltos br', '<br\\b', 0, 0),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Inscripción</title>
</head>
<body>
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
</body>
</html>
'''),
        predict=dict(
            code=r'''<form>
  <label for="a">Edad</label>
  <input id="a" type="number" required>
  <input type="checkbox" id="b"><label for="b">Acepto</label>
  <button>Enviar</button>
</form>''',
            options=["El formulario se envía vacío: required es solo decoración", "Pulsar el texto Acepto no hace nada, solo el cuadrito marca la casilla", "Con Edad vacía, el navegador frena el envío y avisa que falta el campo; pulsar el texto Acepto marca la casilla", "Aparece un error de JavaScript, porque no hay script que valide"],
            correct=2,
            why="`required` hace que el navegador valide solo. Y un `label` con `for` igual al `id` del campo lo activa al hacer clic en el texto."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Contacto</title>
</head>
<body>
  <h1>Contáctanos</h1>
  <form action="#" method="post">
    <p>
      <label for="nombre">Nombre</label>
      <input type="text" id="nombre" name="nombre">
    </p>
    <p>
      <label for="email">Correo</label>
      <input type="email" id="correo" name="correo">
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
  </form>
</body>
</html>
''',
            story="El correo quedó huérfano: su etiqueta apunta a otro campo y el formulario acepta cualquier cosa, hasta vacío.",
            bugs=2),
        hints=[
            "Un formulario necesita `form`, campos con `id` y etiquetas conectadas a ellos.",
            "Cada `label for=\"x\"` apunta a un campo con `id=\"x\"`; el correo lleva `required`; el envío va en un `button`.",
            "Un campo completo: `<label for=\"correo\">Correo</label><input type=\"email\" id=\"correo\" name=\"correo\" required>`.",
        ]),
    "3.1": dict(
        piece=dict(layer='Estructura', name='Esqueleto semántico', why='Divide la página en cabecera, menú, contenido principal y pie, con puntos de referencia para lectores de pantalla.'),
        incident=dict(
            story='Soporte: una clienta con lector de pantalla dice que no puede saltar al contenido ni encontrar el menú del club.',
            log='Lector de pantalla (navegación por regiones): 0 regiones encontradas.\nAtajo "ir a contenido principal": no hay destino.\nEnlace "Saltar al contenido" (href="#contenido"): el destino #contenido no existe en la página.\nÁrbol de accesibilidad: generic > generic > generic > link, link, link',
            code=r'''<body>
  <a class="salto" href="#contenido">Saltar al contenido</a>
  <div class="cabecera">
    <h1>Club de lectura</h1>
    <div class="menu">
      <a href="#libros">Libros</a>
      <a href="#eventos">Eventos</a>
    </div>
  </div>
  <div class="contenido">
    <h2>Libros del mes</h2>
  </div>
</body>''',
            options=[
                'Falta el atributo lang en el html, y por eso el lector no reconoce las regiones.',
                'Los enlaces del menú necesitan tabindex para que el lector pueda llegar a ellos.',
                'Todo está hecho con div genéricos: sin header, nav y main no hay regiones, y ningún elemento tiene el id contenido para el salto.',
                'Los h2 deberían ser h1 para que el lector detecte el contenido principal.',
            ],
            correct=2,
            why='Un div no dice qué es. Cambia el contenedor del título por header, el del menú por nav con aria-label y el del contenido por main con id="contenido": así aparecen las regiones y el salto tiene destino.'),
        decide=dict(
            kind="tradeoff",
            q='Necesitas un contenedor solo para centrar y dar fondo a tres párrafos que no tienen título propio. ¿Qué etiqueta usas?',
            options=[
                'div: solo agrupa para dar estilo y no tiene significado propio, que es justo lo que necesitas.',
                'section con un h2 oculto con CSS, para que cuente como región.',
                'main, porque agrupa contenido importante.',
                'article, porque es la etiqueta más genérica.',
            ],
            correct=0,
            why='section, article y main anuncian un significado; úsalos solo cuando ese significado sea cierto (un tema con título, un contenido independiente, el contenido principal único). Si el bloque solo existe por estilo, div es la respuesta honesta. Cambiaría si luego el bloque gana un título propio.'),
        refactor=dict(
            story='La página funciona, pero los div y los estilos en línea hacen más ruido que las palabras.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Club de lectura</title>
</head>
<body>
  <a class="salto" href="#contenido">Saltar al contenido</a>
  <header>
    <div class="cabecera"><h1 style="font-size:32px">Club de lectura</h1></div>
    <div class="menu">
      <nav aria-label="Menú principal">
        <ul>
          <li><a href="#libros">Libros</a></li>
          <li><a href="#eventos">Eventos</a></li>
          <li><a href="#contacto">Contacto</a></li>
        </ul>
      </nav>
    </div>
  </header>
  <main id="contenido">
    <section id="libros" aria-labelledby="libros-titulo">
      <h2 id="libros-titulo">Libros del mes</h2>
      <p>Este mes leemos novelas de aventuras.</p>
    </section>
    <section id="eventos" aria-labelledby="eventos-titulo">
      <h2 id="eventos-titulo">Eventos</h2>
      <p>Nos vemos cada jueves.</p>
    </section>
  </main>
  <aside>
    <h2>Dato curioso</h2>
    <p style="color:gray">Leer 20 minutos al día son unos 12 libros al año.</p>
  </aside>
  <footer>
    <p>Club de lectura<br>Todos los derechos reservados.</p>
  </footer>
</body>
</html>
''',
            smells=[
                'Hay contenedores que no aportan significado y solo envuelven a elementos que ya son semánticos.',
                'El aspecto está pegado dentro de las etiquetas en vez de vivir en el CSS.',
                'Se usan saltos de línea para separar ideas que deberían ser elementos distintos.',
            ],
            rules=[
                ('Sin div envolventes', r"<div\b", 0, 0),
                ('Sin estilos en línea', r"\sstyle\s*=", 0, 0),
                ('Sin saltos br', r"<br\b", 0, 0),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Club de lectura</title>
</head>
<body>
  <a class="salto" href="#contenido">Saltar al contenido</a>
  <header>
    <h1>Club de lectura</h1>
    <nav aria-label="Menú principal">
      <ul>
        <li><a href="#libros">Libros</a></li>
        <li><a href="#eventos">Eventos</a></li>
        <li><a href="#contacto">Contacto</a></li>
      </ul>
    </nav>
  </header>
  <main id="contenido">
    <section id="libros" aria-labelledby="libros-titulo">
      <h2 id="libros-titulo">Libros del mes</h2>
      <p>Este mes leemos novelas de aventuras.</p>
    </section>
    <section id="eventos" aria-labelledby="eventos-titulo">
      <h2 id="eventos-titulo">Eventos</h2>
      <p>Nos vemos cada jueves.</p>
    </section>
  </main>
  <aside>
    <h2>Dato curioso</h2>
    <p>Leer 20 minutos al día son unos 12 libros al año.</p>
  </aside>
  <footer>
    <p>Club de lectura.</p>
    <p>Todos los derechos reservados.</p>
  </footer>
</body>
</html>
'''),
        predict=dict(
            code=r'''<div>Menú</div>
<nav>Menú</nav>
<main>
  <section><h2>Hola</h2></section>
</main>''',
            options=["El nav se ve con fondo y borde automáticos que lo distinguen del div", "A la vista casi no hay diferencia, pero un lector de pantalla anuncia el nav como navegación y el main como contenido principal", "El div y el nav son iguales también para un lector de pantalla", "El main se centra y ocupa la mitad del ancho de la página"],
            correct=1,
            why="Las etiquetas semánticas casi no cambian el aspecto; cambian el significado que entienden lectores de pantalla y buscadores."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Club de lectura</title>
</head>
<body>
  <header>
    <h1>Club de lectura</h1>
    <nav>
      <a href="#libros">Libros</a>
      <a href="#eventos">Eventos</a>
      <a href="#contacto">Contacto</a>
    </nav>
  </header>
  <div>
    <section id="libros">
      <h2>Libros del mes</h2>
      <p>Este mes leemos novelas de aventuras.</p>
    </section>
  </div>
  <footer>
    <p>Club de lectura, todos los derechos reservados.</p>
  </footer>
</body>
</html>
''',
            story="Alguien cambió el main por un div y borró la etiqueta del menú. El lector de pantalla ahora da vueltas sin rumbo.",
            bugs=2),
        hints=[
            "Usa etiquetas que describan su función: cabecera, navegación, contenido principal y pie.",
            "Estructura: `header` con `h1` y `nav`, un `main` con una `section`, y un `footer`.",
            "El `nav` lleva `aria-label=\"Menú principal\"` y dentro un `a` por cada sección.",
        ]),
    "3.2": dict(
        piece=dict(layer='Estilo', name='Selectores y cascada', why='Decide qué regla gana cuando varias tocan el mismo elemento, sin recurrir a !important.'),
        incident=dict(
            story='Soporte: el aviso de cuidado debía verse en rojo crimson pero se ve gris, y alguien ya lo intentó arreglar a golpes.',
            log='Esperado: texto crimson en "¡Cuidado!".\nReal: el párrafo se ve gris (#333).\nInspector: ".alerta { color: crimson }" aparece tachada; "#panel p { color: #333 }" aparece activa.',
            code=r'''<style>
  #panel p { color: #333; }
  .alerta { color: crimson; }
</style>
<div id="panel">
  <p class="alerta">¡Cuidado!</p>
</div>''',
            options=[
                'La regla .alerta está después y por eso pierde; hay que ponerla antes de #panel p.',
                'Falta !important en .alerta; es la forma correcta de ganar una disputa.',
                'crimson no existe como color, así que el navegador usa el gris heredado.',
                'El selector #panel p (un id y una etiqueta) tiene más especificidad que .alerta (una clase), y la especificidad pesa más que el orden.',
            ],
            correct=3,
            why='Gana la regla más específica, no la última. Sube la especificidad de la clase de forma limpia con #panel p.alerta, o baja la del panel; !important se deja como último recurso.'),
        decide=dict(
            kind='tradeoff',
            q='Estás estilando botones en un proyecto grande. ¿Qué selector prefieres para la regla del botón principal?',
            options=[
                '#boton-principal: los id son más rápidos y siempre ganan.',
                '.boton-principal: una clase simple, baja especificidad, fácil de sobrescribir y reutilizable.',
                'div.contenedor ul li a.boton-principal: así queda muy claro dónde se usa.',
                '.boton-principal con !important para asegurarte de que nunca falle.',
            ],
            correct=1,
            why='Las clases con especificidad baja son fáciles de ajustar después; los id y las cadenas largas crean batallas que luego se ganan con !important. Cambiaría solo para un elemento realmente único que debas anclar (un id para saltos con #).'),
        refactor=dict(
            story='La hoja de estilos funciona, pero repite reglas, usa !important y tiene estilos en línea.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Selectores</title>
  <style>
    #titulo { color: navy; }
    h1 { color: black; }
    p { color: #333; }
    p { margin: 8px 0; }
    p { margin: 8px 0; }
    .destacado { color: crimson; }
    p.destacado { font-weight: 700; }
    nav a { text-decoration: none; }
    nav a:hover { text-decoration: underline; }
    ul > li { list-style: square; margin: 4px !important; }
  </style>
</head>
<body>
  <h1 id="titulo">Mi página con estilo</h1>
  <p style="margin:0">Este es un párrafo normal.</p>
  <p class="destacado">Este es un párrafo destacado.</p>
  <nav><a href="#">Inicio</a> <a href="#">Blog</a></nav>
  <ul>
    <li>Primero</li>
    <li>Segundo</li>
    <li>Tercero</li>
  </ul>
</body>
</html>
''',
            smells=[
                'Un mismo selector aparece repetido en varias reglas.',
                'Se fuerza el resultado con una palabra clave en vez de resolver la cascada.',
                'Hay aspecto escrito dentro de las etiquetas.',
            ],
            rules=[
                ('Sin !important', '!important', 0, 0),
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Una regla por p', '(?m)^\\s*p\\s*\\{', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Selectores</title>
  <style>
    #titulo { color: navy; }
    h1 { color: black; }
    p { color: #333; }
    .destacado { color: crimson; }
    p.destacado { font-weight: 700; }
    nav a { text-decoration: none; }
    nav a:hover { text-decoration: underline; }
    ul > li { list-style: square; }
  </style>
</head>
<body>
  <h1 id="titulo">Mi página con estilo</h1>
  <p>Este es un párrafo normal.</p>
  <p class="destacado">Este es un párrafo destacado.</p>
  <nav><a href="#">Inicio</a> <a href="#">Blog</a></nav>
  <ul>
    <li>Primero</li>
    <li>Segundo</li>
    <li>Tercero</li>
  </ul>
</body>
</html>
'''),
        predict=dict(
            code=r'''<style>
  #x { color: red; }
  .aviso { color: green; }
  p { color: blue; }
</style>
<p class="aviso" id="x">Hola</p>
<p class="aviso">Chao</p>''',
            options=["Los dos en azul, porque la regla de p es la última y gana", "Los dos en verde, porque la clase pisa al id", "Los dos en rojo, porque el id se aplica a toda la página", "Hola en rojo y Chao en verde"],
            correct=3,
            why="La especificidad manda: id vence a clase y clase vence a etiqueta, sin importar el orden. El orden solo desempata entre reglas igual de específicas."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Selectores</title>
  <style>
    p { color: #333; }
    .destacado { color: crimson; }
    .titulo { color: navy; }
    nav a { text-decoration: none; }
    ul li { list-style: square; }
  </style>
</head>
<body>
  <h1 id="titulo">Mi página con estilo</h1>
  <p>Este es un párrafo normal.</p>
  <p class="destacado">Este es un párrafo destacado.</p>
  <nav><a href="#">Inicio</a> <a href="#">Blog</a></nav>
  <ul>
    <li>Primero</li>
    <li>Segundo</li>
  </ul>
</body>
</html>
''',
            story="Una regla perdió su almohadilla y otra su flechita. Los selectores quedaron apuntando al vacío.",
            bugs=2),
        hints=[
            "Recuerda los tres tipos de selector: etiqueta, clase (punto) e id (almohadilla).",
            "Escribe una regla por cada selector pedido, y apunta con `ul > li` solo a los hijos directos.",
            "Líneas clave: `.destacado { color: crimson; }`, `#titulo { color: navy; }`, `ul > li { list-style: square; }`.",
        ]),
    "4.1": dict(
        piece=dict(layer='Estilo', name='Tipografía y paleta', why='Fija la voz visual de la tienda: fuentes, colores y espaciado de línea legibles.'),
        incident=dict(
            story='Soporte: pediste párrafos más grandes y la página se ve exactamente igual.',
            log='Pantalla: los párrafos siguen en 16px.\nDevTools: "font-size: 1.1 rem" aparece tachada con el aviso "Invalid property value".',
            code=r'''<style>
  body { font-family: Verdana, sans-serif; line-height: 1.6; }
  h2 { font-size: 1.5rem; }
  p { font-size: 1.1 rem; }
</style>
<h2>Primeros pasos</h2>
<p>Aprender CSS es como decorar tu casa.</p>''',
            options=[
                'Hay un espacio entre el número y la unidad ("1.1 rem"); el valor es inválido y el navegador descarta la declaración.',
                'La unidad rem no es válida en font-size; hay que usar px.',
                'La regla p necesita !important para ganarle al body.',
                'Verdana no admite tamaños mayores a 1rem.',
            ],
            correct=0,
            why='En CSS el número y la unidad van pegados: 1.1rem. Una declaración inválida se ignora en silencio, así que la línea tachada en DevTools es la pista.'),
        decide=dict(
            kind='tradeoff',
            q='Defines el tamaño del texto de toda la página. Algunas personas cambian el tamaño de letra en la configuración de su navegador. ¿Usas px o rem?',
            options=[
                'px: es exacto y así el diseño se ve idéntico en todos lados.',
                'px, porque los navegadores ignoran la preferencia de tamaño de todos modos.',
                'Un porcentaje en cada párrafo, para controlar cada caso por separado.',
                'rem: se escala desde el tamaño base del navegador y respeta la preferencia de cada persona.',
            ],
            correct=3,
            why='Las unidades relativas respetan la configuración del usuario, que es accesibilidad real. px sirve para detalles que no deben escalar (un borde de 1px). Cambiaría si el elemento debe medir lo mismo siempre, como un icono.'),
        refactor=dict(
            story='Los estilos de tipografía funcionan, pero un mismo selector se reparte en varias reglas y hay !important y estilos en línea.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Bienvenida</title>
  <style>
    body {
      font-family: Verdana, sans-serif;
      background-color: #fdf6e3;
      color: #222;
      line-height: 1.6;
    }
    h1 { color: #b5371b; }
    h1 { text-align: center; }
    h1 { font-weight: 700; }
    h2 { font-size: 1.5rem; color: #b5371b; }
    p { font-size: 1.1rem; margin: 0 0 16px 0 !important; }
    a { color: #1d3557; text-decoration: none; }
    a:hover { text-decoration: underline; }
  </style>
</head>
<body>
  <h1>Bienvenida</h1>
  <h2>Primeros pasos</h2>
  <p>Aprender CSS es como decorar tu casa: primero colores y letras.</p>
  <p style="margin-bottom:0">Cada regla cambia un detalle.</p>
  <a href="#">Seguir leyendo</a>
</body>
</html>
''',
            smells=[
                'Un mismo selector aparece repartido en varias reglas pequeñas.',
                'Se usa una palabra clave para forzar un valor.',
                'Hay aspecto escrito dentro de las etiquetas.',
            ],
            rules=[
                ('Sin !important', '!important', 0, 0),
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Una regla para h1', '(?m)^\\s*h1\\s*\\{', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Bienvenida</title>
  <style>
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
  </style>
</head>
<body>
  <h1>Bienvenida</h1>
  <h2>Primeros pasos</h2>
  <p>Aprender CSS es como decorar tu casa: primero colores y letras.</p>
  <p>Cada regla cambia un detalle.</p>
  <a href="#">Seguir leyendo</a>
</body>
</html>
'''),
        predict=dict(
            code=r'''body { font-size: 20px; }
p { font-size: 1.5rem; }
span { font-size: 0.5em; }
<p>Hola <span>chico</span></p>''',
            options=["Hola a 24px y chico a 12px", "Hola a 30px y chico a 15px, porque rem se calcula con el body", "Hola a 24px y chico a 8px, porque em usa 16px siempre", "Los dos a 24px, porque el span hereda y ignora el em"],
            correct=0,
            why="`rem` se mide contra el `html` (16px por defecto), no contra el body. `em` se mide contra el tamaño del padre: 0.5 por 24px da 12px."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Bienvenida</title>
  <style>
    body {
      font-family: Verdana, sans-serif;
      background-color: #fdf6e3;
      color: #222;
    }
    h1 {
      color: #b5371b;
      text-align: center;
      font-weight: 700;
    }
    p { font-size: 110%; }
  </style>
</head>
<body>
  <h1>Bienvenida</h1>
  <p>Aprender CSS es como decorar tu casa: primero colores y letras.</p>
  <a href="#">Seguir leyendo</a>
</body>
</html>
''',
            story="El texto quedó apretado como sardinas en lata y alguien cambió las unidades a mitad del camino.",
            bugs=2),
        hints=[
            "Hablas de tipografía: familia, interlineado y un tamaño relativo.",
            "Usa `font-family` en el `body`, `line-height`, y un `font-size` en `rem` para los párrafos.",
            "Líneas clave: `line-height: 1.6;` y `p { font-size: 1.1rem; }`.",
        ]),
    "4.2": dict(
        piece=dict(layer='Estilo', name='Tarjeta de producto', why='Empaqueta cada producto en una caja con medidas predecibles gracias al modelo de caja.'),
        incident=dict(
            story='QA: en un móvil pequeño la página tiene barra de desplazamiento horizontal y las tarjetas se salen por la derecha.',
            log='Viewport: 320px de ancho.\nDevTools > Cajas: .tarjeta  width: 300px  padding: 16px  border: 2px\nAncho renderizado de .tarjeta: 336px (content 300 + padding 32 + border 4)\nDocumento: scrollWidth 376px > clientWidth 320px (desbordamiento horizontal)',
            code=r'''.tarjeta {
  width: 300px;
  padding: 16px;
  border: 2px solid #2a6f97;
  margin: 20px auto;
  border-radius: 12px;
}
.tarjeta p {
  margin: 0;
}''',
            options=[
                'margin: 20px auto está mal escrito: auto no se puede usar con un ancho fijo.',
                'El border-radius suma 12px por cada lado al ancho final de la tarjeta.',
                'El párrafo con margin: 0 empuja a la tarjeta hacia afuera.',
                'Falta box-sizing: border-box: width solo mide el contenido, así que padding y borde se suman y la caja mide 336px.',
            ],
            correct=3,
            why='Con el modelo de caja por defecto, el ancho real es width más padding más borde. Añade box-sizing: border-box (mejor en un reseteo para todo el sitio) y además cambia a max-width si quieres que se encoja en pantallas pequeñas.'),
        decide=dict(
            kind="tradeoff",
            q='Tu equipo hará 30 componentes con medidas exactas. ¿Dónde declaras box-sizing: border-box?',
            options=[
                'En cada componente, cuando se acuerde cada quien: así nadie toca estilos ajenos.',
                'Con un !important en .tarjeta para que nadie lo pueda cambiar.',
                'En un reseteo global (*, *::before, *::after) al inicio del CSS: una sola vez y todos miden igual.',
                'En ninguna parte: es mejor sumar a mano el padding y el borde en cada ancho.',
            ],
            correct=2,
            why='Un reseteo global da una regla única y predecible. Los widgets de terceros que esperan content-box serían la excepción: ahí lo sobrescribes solo en ese componente.'),
        refactor=dict(
            story='Las tarjetas se ven bien, pero el CSS repite las mismas medidas en dos sitios y hasta los títulos y párrafos se declaran dos veces.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Tarjetas</title>
  <style>
    .tarjeta {
      width: 300px;
      padding: 16px;
      border: 2px solid #2a6f97;
      margin: 20px auto;
      box-sizing: border-box;
      border-radius: 12px;
      overflow: hidden;
    }
    div.tarjeta {
      width: 300px;
      padding: 16px;
      border: 2px solid #2a6f97;
      margin: 20px auto;
      box-sizing: border-box;
      border-radius: 12px;
      overflow: hidden;
    }
    .tarjeta h2 { margin: 0 0 8px; }
    .tarjeta p { margin: 0; }
    div.tarjeta h2 { margin: 0 0 8px; }
    div.tarjeta p { margin: 0; }
  </style>
</head>
<body>
  <div class="tarjeta">
    <h2>Taza</h2>
    <p>Cerámica azul.</p>
  </div>
  <div class="tarjeta">
    <h2>Libreta</h2>
    <p>Hojas lisas.</p>
  </div>
</body>
</html>
''',
            smells=[
                'Las mismas declaraciones aparecen escritas dos veces con selectores distintos.',
                'Un selector más específico repite lo que ya hacía el simple, sin cambiar nada.',
            ],
            rules=[
                ('El ancho de 300px se declara una sola vez', r"width\s*:\s*300px", 1, 1),
                ('El borde se declara una sola vez', r"border\s*:\s*2px solid #2a6f97", 1, 1),
                ('La regla del h2 de la tarjeta una sola vez', r"\.tarjeta h2\s*\{", 1, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Tarjetas</title>
  <style>
    .tarjeta {
      width: 300px;
      padding: 16px;
      border: 2px solid #2a6f97;
      margin: 20px auto;
      box-sizing: border-box;
      border-radius: 12px;
      overflow: hidden;
    }
    .tarjeta h2 { margin: 0 0 8px; }
    .tarjeta p { margin: 0; }
  </style>
</head>
<body>
  <div class="tarjeta">
    <h2>Taza</h2>
    <p>Cerámica azul.</p>
  </div>
  <div class="tarjeta">
    <h2>Libreta</h2>
    <p>Hojas lisas.</p>
  </div>
</body>
</html>
'''),
        predict=dict(
            code=r'''.caja {
  width: 200px;
  padding: 20px;
  border: 5px solid;
  margin: 10px;
}''',
            options=["200px, porque width fija el tamaño total de la caja", "230px, porque se suman padding y margen pero no el borde", "250px de lado a lado, porque 200 + 40 + 10", "270px, porque el margen también es parte de la caja visible"],
            correct=2,
            why="Sin `box-sizing: border-box`, `width` mide solo el contenido: se suman el padding (20 por lado) y el borde (5 por lado). El margen queda fuera."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi tarjeta</title>
  <style>
    .tarjeta {
      width: 300px;
      padding: 16px;
      border: 2px solid #2a6f97;
      margin: 20px 0;
      border-radius: 12px;
      background: #e8f1f8;
    }
  </style>
</head>
<body>
  <div class="tarjeta">
    <h2>Mi tarjeta</h2>
    <p>Una caja bien centrada con esquinas redondeadas.</p>
  </div>
</body>
</html>
''',
            story="La tarjeta se creció con ganas y se pegó a la izquierda, porque nadie la mandó al centro.",
            bugs=2),
        hints=[
            "Todo es una caja con contenido, padding, borde y margen.",
            "Dale a `.tarjeta` ancho, padding, borde y margen; con `box-sizing: border-box` el ancho incluye todo.",
            "Para centrar: ancho definido y `margin: 20px auto;`.",
        ]),
    "5.1": dict(
        piece=dict(layer='Maquetación', name='Posicionamiento', why='Fija el encabezado, coloca insignias y botones flotantes y controla qué se ve y qué no.'),
        incident=dict(
            story='Soporte: la insignia "Oferta" aparece en la esquina de la página, muy lejos de la tarjeta del producto.',
            log='Pantalla: la insignia está pegada arriba a la derecha de toda la ventana.\nDevTools: .badge { position: absolute; top: 6px; right: 6px } con offset parent: body.',
            code=r'''<style>
  .contenedor { border: 1px solid #999; padding: 30px; }
  .badge { position: absolute; top: 6px; right: 6px; background: gold; }
</style>
<div class="contenedor">
  <span class="badge">Oferta</span>
  <p>Zapatillas deportivas.</p>
</div>''',
            options=[
                'top y right solo funcionan con position: fixed.',
                'El span debe ser display: block para poder moverse con top y right.',
                'El contenedor no tiene position (ni relative), así que el ancestro posicionado más cercano del badge absoluto es el body.',
                'Falta z-index en el badge; sin él se dibuja fuera del contenedor.',
            ],
            correct=2,
            why='Un elemento absolute se posiciona respecto al ancestro posicionado más cercano. Añade position: relative al contenedor y el badge se anclará a su esquina.'),
        decide=dict(
            kind='edge',
            q='Ocultas un texto para quien ve la pantalla, pero un lector de pantalla debe seguir leyéndolo (por ejemplo, la etiqueta de un icono). ¿Qué usas?',
            options=[
                'Una clase "solo-lectores" con la técnica de recorte (position absolute, clip, tamaño de 1px), que no se ve pero sigue en el árbol de accesibilidad.',
                'display: none; así no estorba a nadie y el lector igual lo lee.',
                'visibility: hidden, porque conserva el espacio y por eso el lector lo lee.',
                'font-size: 0, que lo oculta y es más sencillo que cualquier otra técnica.',
            ],
            correct=0,
            why='display none y visibility hidden sacan el texto del árbol de accesibilidad. Para esconder solo a la vista hace falta la técnica de recorte. Cambiaría si el texto estorba a todos: entonces sí display none.'),
        refactor=dict(
            story='Las posiciones funcionan, pero el CSS reparte reglas, usa !important y tiene estilos en línea.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi tienda</title>
  <style>
    header { position: sticky; top: 0; z-index: 100; background: #1d3557; color: #fff; padding: 10px; }
    .contenedor { position: relative; border: 1px solid #999; padding: 30px; margin: 16px 0; }
    .badge { position: absolute; top: 6px; right: 6px; z-index: 10; background: gold; padding: 2px 8px; }
    .caja { display: inline-block; width: 80px; height: 40px; }
    .caja { background: #a8dadc; }
    .caja { margin: 4px; }
    .oculto { display: none; }
    .contenedor { margin: 16px 0 !important; }
    .invisible { visibility: hidden; }
    .subir { position: fixed; bottom: 16px; right: 16px; background: #1d3557; color: #fff; padding: 8px 12px; }
  </style>
</head>
<body>
  <header>Mi tienda</header>
  <div class="contenedor">
    <span class="badge">Oferta</span>
    <p style="margin:0">Zapatillas deportivas.</p>
  </div>
  <span class="caja">A</span><span class="caja">B</span><span class="caja">C</span>
  <p class="oculto">Texto que no ocupa lugar</p>
  <p class="invisible">Texto que sí ocupa lugar, pero no se ve</p>
  <a class="subir" href="#">Subir</a>
</body>
</html>
''',
            smells=[
                'Una misma clase se reparte en varias reglas pequeñas.',
                'Se fuerza un valor con una palabra clave de prioridad.',
                'Hay aspecto escrito dentro de las etiquetas.',
            ],
            rules=[
                ('Sin !important', '!important', 0, 0),
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Una regla para .caja', '(?m)^\\s*\\.caja\\s*\\{', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi tienda</title>
  <style>
    header { position: sticky; top: 0; z-index: 100; background: #1d3557; color: #fff; padding: 10px; }
    .contenedor { position: relative; border: 1px solid #999; padding: 30px; margin: 16px 0; }
    .badge { position: absolute; top: 6px; right: 6px; z-index: 10; background: gold; padding: 2px 8px; }
    .caja { display: inline-block; width: 80px; height: 40px; background: #a8dadc; margin: 4px; }
    .oculto { display: none; }
    .invisible { visibility: hidden; }
    .subir { position: fixed; bottom: 16px; right: 16px; background: #1d3557; color: #fff; padding: 8px 12px; }
  </style>
</head>
<body>
  <header>Mi tienda</header>
  <div class="contenedor">
    <span class="badge">Oferta</span>
    <p>Zapatillas deportivas.</p>
  </div>
  <span class="caja">A</span><span class="caja">B</span><span class="caja">C</span>
  <p class="oculto">Texto que no ocupa lugar</p>
  <p class="invisible">Texto que sí ocupa lugar, pero no se ve</p>
  <a class="subir" href="#">Subir</a>
</body>
</html>
'''),
        predict=dict(
            code=r'''.padre { position: relative; height: 100px; }
.hijo { position: absolute; bottom: 0; right: 0; }
<div class="padre">
  <span class="hijo">Hola</span>
</div>''',
            options=["Hola en la esquina inferior derecha de toda la ventana", "Hola en la esquina inferior derecha de la caja padre", "Hola arriba a la izquierda del padre, porque absolute se ignora dentro de un div", "Hola pegado al borde derecho pero empujando al resto del contenido"],
            correct=1,
            why="Un hijo `absolute` se ubica respecto al ancestro posicionado más cercano. Con `relative` en el padre, la esquina es la suya."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi tienda</title>
  <style>
    header { position: sticky; top: 0; background: #1d3557; color: #fff; padding: 10px; }
    .contenedor { border: 1px solid #999; padding: 30px; margin: 16px 0; }
    .badge { position: absolute; top: 6px; right: 6px; background: gold; padding: 2px 8px; }
    .caja { display: inline-block; width: 80px; height: 40px; background: #a8dadc; margin: 4px; }
    .oculto { display: hidden; }
  </style>
</head>
<body>
  <header>Mi tienda</header>
  <div class="contenedor">
    <span class="badge">Oferta</span>
    <p>Zapatillas deportivas.</p>
  </div>
  <span class="caja">A</span><span class="caja">B</span>
  <p class="oculto">Texto oculto</p>
</body>
</html>
''',
            story="La etiqueta de Oferta se fue volando a la esquina de la página, y el texto escondido ni se enteró de que debía esconderse.",
            bugs=2),
        hints=[
            "Piensa en `position`: sticky, relative, absolute y la propiedad `display`.",
            "El contenedor lleva `position: relative` y la insignia `position: absolute` con `top` y `right`.",
            "Líneas clave: `.contenedor { position: relative; }` y `.badge { position: absolute; top: 6px; right: 6px; }`.",
        ]),
    "5.2": dict(
        piece=dict(layer='Maquetación', name='Barra con flexbox', why='Alinea el menú y centra elementos en una dimensión sin trucos de márgenes.'),
        incident=dict(
            story='Soporte: la caja "Centrada" queda centrada de lado a lado, pero pegada al borde de arriba del recuadro.',
            log='Pantalla: la caja está centrada en horizontal; en vertical queda pegada arriba.\nDevTools: .centro mide 54px de alto (igual que la caja); align-items: center no tiene espacio donde actuar.',
            code=r'''<style>
  .centro { display: flex; justify-content: center; align-items: center; background: #e9f5db; }
  .caja { background: #264653; color: #fff; padding: 16px; }
</style>
<div class="centro">
  <div class="caja">Centrada</div>
</div>''',
            options=[
                'align-items debería ser justify-content para centrar en vertical.',
                'Falta flex-direction: column para que el centrado vertical funcione.',
                'Falta flex-wrap: wrap, sin él la caja no puede moverse hacia abajo.',
                'El contenedor mide solo lo que mide su contenido; sin una altura (como min-height: 200px) no hay espacio vertical sobrante que centrar.',
            ],
            correct=3,
            why='align-items reparte el espacio sobrante del eje transversal; si el contenedor no tiene más alto que su contenido, no hay nada que repartir. Dale una altura con min-height y la caja quedará en el centro.'),
        decide=dict(
            kind='tradeoff',
            q='Necesitas una fila de botones donde cada uno ocupe lo que mide su texto, y una galería donde las celdas se alineen en columnas parejas. ¿Qué eliges para cada una?',
            options=[
                'Grid para ambas, porque es más moderno y reemplaza a flexbox.',
                'Flexbox para ambas; con wrap y anchos fijos basta.',
                'Flexbox para la fila de botones y grid para la galería.',
                'Grid para los botones y flexbox para la galería, porque la galería lleva imágenes.',
            ],
            correct=2,
            why='Flexbox organiza en una dimensión según el contenido; grid define filas y columnas a la vez. Las dos conviven bien. Cambiaría si los botones tuvieran que alinearse en columnas con otras filas: ahí también iría grid.'),
        refactor=dict(
            story='El menú funciona, pero la hoja reparte reglas del mismo selector, usa !important y hay estilos en línea.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Flexbox</title>
  <style>
    .menu {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      flex-wrap: wrap;
      background: #264653;
      padding: 12px;
    }
    .item { flex: 1 1 120px; }
    .item { text-align: center; }
    .item { color: #fff; text-decoration: none; }
    .item.grande { flex-grow: 2; }
    .centro { display: flex; justify-content: center; align-items: center; min-height: 200px; background: #e9f5db; }
    .caja { background: #264653; color: #fff; padding: 16px !important; }
  </style>
</head>
<body>
  <div class="menu">
    <a class="item" style="margin:0" href="#">Inicio</a>
    <a class="item grande" href="#">Tienda</a>
    <a class="item" href="#">Ayuda</a>
  </div>
  <div class="centro">
    <div class="caja">Centrada</div>
  </div>
</body>
</html>
''',
            smells=[
                'Una misma clase se reparte en varias reglas pequeñas.',
                'Se fuerza un valor con una palabra clave de prioridad.',
                'Hay aspecto escrito dentro de las etiquetas.',
            ],
            rules=[
                ('Sin !important', '!important', 0, 0),
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Una regla para .item', '(?m)^\\s*\\.item\\s*\\{', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Flexbox</title>
  <style>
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
  </style>
</head>
<body>
  <div class="menu">
    <a class="item" href="#">Inicio</a>
    <a class="item grande" href="#">Tienda</a>
    <a class="item" href="#">Ayuda</a>
  </div>
  <div class="centro">
    <div class="caja">Centrada</div>
  </div>
</body>
</html>
'''),
        predict=dict(
            code=r'''.col {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 300px;
}
<div class="col"><span>A</span><span>B</span><span>C</span></div>''',
            options=["A, B y C en fila, con A a la izquierda y C a la derecha", "A, B y C pegados arriba, uno debajo de otro", "A, B y C pegados en el centro de la caja", "A arriba, B en medio y C abajo, repartidos en vertical"],
            correct=3,
            why="`justify-content` actúa sobre el eje principal. Con `flex-direction: column` ese eje es vertical, así que `space-between` reparte de arriba abajo."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Menú flex</title>
  <style>
    .menu {
      display: block;
      justify-content: space-between;
      align-item: center;
      gap: 16px;
      flex-wrap: wrap;
      background: #264653;
      padding: 12px;
    }
    .item { flex: 1; text-align: center; color: #fff; text-decoration: none; }
  </style>
</head>
<body>
  <div class="menu">
    <a class="item" href="#">Inicio</a>
    <a class="item" href="#">Tienda</a>
    <a class="item" href="#">Ayuda</a>
  </div>
</body>
</html>
''',
            story="El menú se apiló como panqueques y un guion de menos hizo que el centrado fuera pura ilusión.",
            bugs=2),
        hints=[
            "El padre debe ser un contenedor flex; sus hijos directos son los que se acomodan.",
            "Pon `display: flex` en `.menu`, `justify-content` para el eje principal y `align-items` para el cruzado.",
            "Líneas clave: `display: flex; justify-content: space-between; align-items: center;` y `flex: 1` en `.item`.",
        ]),
    "6.1": dict(
        piece=dict(layer='Maquetación', name='Galería con grid', why='Acomoda los productos en una rejilla de columnas iguales con destacados que ocupan más.'),
        incident=dict(
            story='Soporte: la galería debía mostrar tres columnas y las seis fotos salen en una sola pila vertical.',
            log='Pantalla: las seis fotos están apiladas una debajo de otra, sin espacio de 12px entre ellas.\nDevTools: grid-template-columns y gap aparecen tachadas con el aviso de que el elemento no es un contenedor grid.',
            code=r'''<style>
  .galeria {
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
  }
</style>
<div class="galeria">
  <div class="foto">Uno</div>
  <div class="foto">Dos</div>
  <div class="foto">Tres</div>
</div>''',
            options=[
                'repeat(3, 1fr) no es válido; hay que escribir 1fr 1fr 1fr.',
                'Falta display: grid en .galeria; sin él grid-template-columns y gap no se aplican porque el contenedor sigue siendo un bloque normal.',
                'Las fotos necesitan float: left para ponerse en columnas.',
                'gap solo funciona con flexbox, no con grid.',
            ],
            correct=1,
            why='Las propiedades de grid solo actúan en un contenedor con display: grid. Añádelo a .galeria y las columnas y el espacio aparecen.'),
        decide=dict(
            kind='edge',
            q='Tu grid de productos usa repeat(3, 1fr). En una pantalla de 320px las tarjetas se aplastan. ¿Qué haces?',
            options=[
                'Subes el gap para que las tarjetas respiren.',
                'Dejas las tres columnas y pones overflow: hidden en el contenedor.',
                'Fijas el ancho de la galería en 900px y que el usuario haga scroll lateral.',
                'Cambias a repeat(auto-fit, minmax(150px, 1fr)): el número de columnas se ajusta al ancho disponible sin media queries.',
            ],
            correct=3,
            why='auto-fit con minmax reparte las columnas que caben y deja que las demás bajen de fila. Cambiaría si el diseño exige exactamente 3 columnas siempre, entonces usarías una media query para bajar a 1.'),
        refactor=dict(
            story='La galería funciona, pero reparte reglas de la misma clase, usa !important y tiene estilos en línea.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Galería</title>
  <style>
    .galeria {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      grid-auto-rows: 100px;
    }
    .foto { background: #bde0fe; }
    .foto { padding: 8px !important; }
    .foto { text-align: center; }
    .foto.destacada { grid-column: span 2; grid-row: span 2; background: #ffc8dd; }
    .pie { grid-column: 1 / -1; margin: 0; }
  </style>
</head>
<body>
  <div class="galeria">
    <div class="foto destacada">Uno</div>
    <div class="foto">Dos</div>
    <div class="foto">Tres</div>
    <div class="foto">Cuatro</div>
    <div class="foto">Cinco</div>
    <div class="foto">Seis</div>
    <p class="pie" style="color:#333">Fin de la galería</p>
  </div>
</body>
</html>
''',
            smells=[
                'Una misma clase se reparte en varias reglas pequeñas.',
                'Se fuerza un valor con una palabra clave de prioridad.',
                'Hay aspecto escrito dentro de las etiquetas.',
            ],
            rules=[
                ('Sin !important', '!important', 0, 0),
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Una regla para .foto', '(?m)^\\s*\\.foto\\s*\\{', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Galería</title>
  <style>
    .galeria {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      grid-auto-rows: 100px;
    }
    .foto { background: #bde0fe; padding: 8px; text-align: center; }
    .foto.destacada { grid-column: span 2; grid-row: span 2; background: #ffc8dd; }
    .pie { grid-column: 1 / -1; margin: 0; }
  </style>
</head>
<body>
  <div class="galeria">
    <div class="foto destacada">Uno</div>
    <div class="foto">Dos</div>
    <div class="foto">Tres</div>
    <div class="foto">Cuatro</div>
    <div class="foto">Cinco</div>
    <div class="foto">Seis</div>
    <p class="pie">Fin de la galería</p>
  </div>
</body>
</html>
'''),
        predict=dict(
            code=r'''.rejilla {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 10px;
}
<div class="rejilla"><div>1</div><div>2</div><div>3</div><div>4</div><div>5</div></div>''',
            options=["Dos columnas, la segunda el doble de ancha, y 3 filas: 1 y 2, 3 y 4, y 5 solo", "Cinco columnas, una por cada elemento", "Dos columnas del mismo ancho, porque fr se ignora", "Una sola columna, porque grid necesita filas definidas"],
            correct=0,
            why="Cada valor de `grid-template-columns` crea una columna, y `fr` reparte el espacio en partes: 1fr y 2fr dan un tercio y dos tercios."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Galería</title>
  <style>
    .galeria {
      display: block;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
    }
    .foto { background: #bde0fe; padding: 24px; text-align: center; }
    .foto.destacada { grid-column: span 2; background: #ffc8dd; }
  </style>
</head>
<body>
  <div class="galeria">
    <div class="foto destacada">Uno</div>
    <div class="foto">Dos</div>
    <div class="foto">Tres</div>
    <div class="foto">Cuatro</div>
    <div class="foto">Cinco</div>
    <div class="foto">Seis</div>
  </div>
</body>
</html>
''',
            story="La galería quedó apilada como libros en un estante: alguien olvidó prender la cuadrícula.",
            bugs=1),
        hints=[
            "Grid ordena en filas y columnas a la vez; el contenedor es el que lleva `display: grid`.",
            "Define tres columnas con `grid-template-columns` y deja un `gap` entre las celdas.",
            "Líneas clave: `grid-template-columns: repeat(3, 1fr);` y `.destacada { grid-column: span 2; }`.",
        ]),
    "6.2": dict(
        piece=dict(layer='Maquetación', name='Diseño adaptable', why='Hace que la tienda se vea bien en el móvil primero y crezca en pantallas grandes.'),
        incident=dict(
            story='Soporte: en el celular la página se ve como la de escritorio pero en miniatura, con letra diminuta.',
            log='Dispositivo: 390px de ancho. Pantalla: la página se ve completa y minúscula, hay que hacer zoom para leer.\nDevTools: el ancho de layout es 980px; la media query (min-width: 700px) está activa en un celular.',
            code=r'''<head>
  <meta charset="UTF-8">
  <title>Mi página responsive</title>
  <style>
    .contenedor { display: flex; flex-direction: column; }
    @media (min-width: 700px) {
      .contenedor { flex-direction: row; }
    }
  </style>
</head>''',
            options=[
                'Falta la meta viewport (width=device-width, initial-scale=1); sin ella el celular simula una pantalla de 980px y luego la encoge.',
                'El valor 700px de la media query es demasiado bajo y se activa en todos los celulares.',
                'El contenedor necesita width: 100% para adaptarse a la pantalla del teléfono.',
                'flex-direction: column no funciona en pantallas táctiles.',
            ],
            correct=0,
            why='La meta viewport le dice al navegador móvil que use el ancho real del dispositivo. Añádela en el head y las media queries empezarán a responder al tamaño verdadero.'),
        decide=dict(
            kind='tradeoff',
            q='Diseñas el CSS de una tienda. ¿Escribes primero el estilo de escritorio y reduces con max-width, o primero el móvil y amplías con min-width?',
            options=[
                'Primero escritorio con max-width: así el diseño más completo es el caso principal.',
                'Primero móvil y amplías con min-width: el móvil carga solo lo básico y los casos grandes añaden lo que necesitan.',
                'Da igual: ambas obligan a escribir exactamente las mismas reglas.',
                'Ni una ni otra; es mejor una página distinta para cada tipo de dispositivo.',
            ],
            correct=1,
            why='Mobile first parte de lo más simple y suma complejidad; suele necesitar menos sobrescrituras. Cambiaría si tu público es casi solo de escritorio (una herramienta interna), donde desktop first puede ser más natural.'),
        refactor=dict(
            story='El diseño responde bien, pero el CSS repite reglas, abusa de !important y tiene estilos en línea.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mi página responsive</title>
  <style>
    .contenedor { display: flex; flex-direction: column; gap: 12px; }
    .bloque { background: #ffd6a5; padding: 20px !important; flex: 1; }
    img { max-width: 100%; height: auto; }
    @media (min-width: 700px) {
      .contenedor { flex-direction: row; }
    }
    @media (min-width: 700px) {
      .bloque { padding: 28px; }
    }
    @media (min-width: 1000px) {
      .contenedor { max-width: 960px; margin: 0 auto; }
    }
  </style>
</head>
<body>
  <div class="contenedor">
    <div class="bloque">Texto principal</div>
    <div class="bloque">Texto secundario</div>
  </div>
  <img style="display:block" src="foto.jpg" alt="Ciudad de noche" width="400" height="250">
</body>
</html>
''',
            smells=[
                'Un mismo bloque de media query se repite para la misma condición.',
                'Se fuerza un valor con una palabra clave de prioridad.',
                'Hay aspecto escrito dentro de las etiquetas.',
            ],
            rules=[
                ('Sin !important', '!important', 0, 0),
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Un solo bloque media de 700px', '@media\\s*\\(min-width:\\s*700px\\)', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mi página responsive</title>
  <style>
    .contenedor { display: flex; flex-direction: column; gap: 12px; }
    .bloque { background: #ffd6a5; padding: 20px; flex: 1; }
    img { max-width: 100%; height: auto; }
    @media (min-width: 700px) {
      .contenedor { flex-direction: row; }
    }
    @media (min-width: 1000px) {
      .contenedor { max-width: 960px; margin: 0 auto; }
    }
  </style>
</head>
<body>
  <div class="contenedor">
    <div class="bloque">Texto principal</div>
    <div class="bloque">Texto secundario</div>
  </div>
  <img src="foto.jpg" alt="Ciudad de noche" width="400" height="250">
</body>
</html>
'''),
        predict=dict(
            code=r'''p { color: black; }
@media (min-width: 600px) { p { color: red; } }
@media (max-width: 800px) { p { color: blue; } }
/* Ventana de 700px de ancho */''',
            options=["Rojo, porque min-width tiene más prioridad que max-width", "Negro, porque ninguna regla aplica a 700px", "Azul: se cumplen las dos consultas y gana la última", "Morado, porque el navegador mezcla los dos colores"],
            correct=2,
            why="A 700px se cumplen ambas media queries. Con la misma especificidad, gana la regla escrita al final."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi página responsive</title>
  <style>
    .contenedor { display: flex; flex-direction: column; gap: 12px; }
    .bloque { background: #ffd6a5; padding: 20px; flex: 1; }
    img { max-width: 100%; height: auto; }
    @media (max-width: 700px) {
      .contenedor { flex-direction: row; }
    }
  </style>
</head>
<body>
  <div class="contenedor">
    <div class="bloque">Texto principal</div>
    <div class="bloque">Texto secundario</div>
  </div>
  <img src="foto.jpg" alt="Ciudad de noche" width="400">
</body>
</html>
''',
            story="Sin viewport, el móvil se cree una pantalla de escritorio y la media query mira el reloj equivocado.",
            bugs=2),
        hints=[
            "Responsive: una meta para el móvil y una regla que cambia con el ancho.",
            "Pon la meta `viewport` en el `head` y una regla `@media` con un ancho de corte.",
            "Líneas clave: la meta `viewport` con `width=device-width` y `@media (min-width: 700px) { ... }`.",
        ]),
    "7.1": dict(
        piece=dict(layer='Estilo', name='Tema con variables', why='Centraliza colores y espacios en variables para cambiar el diseño en un solo lugar.'),
        incident=dict(
            story='Soporte: el título debía verse en rojo de marca (#d62828) y se ve negro.',
            log='Pantalla: el h1 se ve negro.\nDevTools: "color: var(--color-primario)" con el aviso "invalid at computed-value time"; la variable --color-primario no está definida.',
            code=r'''<style>
  :root {
    --color-principal: #d62828;
    --espacio: 16px;
  }
  h1 { color: var(--color-primario); }
</style>
<h1>Mi marca</h1>''',
            options=[
                'Las variables solo se pueden usar en propiedades de tamaño, no en color.',
                'Falta declarar las variables dentro de h1, no en :root.',
                'El nombre no coincide: la variable se define como --color-principal y se usa como --color-primario; una variable inexistente invalida la declaración.',
                'color: var() necesita siempre !important para sobrescribir el valor del navegador.',
            ],
            correct=2,
            why='Los nombres de variables CSS deben coincidir letra por letra. Corrige a var(--color-principal); si quieres red de seguridad, añade un respaldo con var(--color-principal, #d62828).'),
        decide=dict(
            kind='tradeoff',
            q='Tienes un color de marca que usas en 30 reglas. ¿Qué haces?',
            options=[
                'Lo guardas una vez en una variable en :root y todas las reglas usan var(--color-marca); un cambio de marca toca una sola línea.',
                'Dejas el valor hexadecimal escrito en cada regla, así cada una es independiente.',
                'Creas una variable por regla para que cada una tenga su propio nombre.',
                'Lo defines con !important en el body y las demás reglas lo heredan.',
            ],
            correct=0,
            why='Una fuente única de verdad evita desajustes. Cambiaría si un color solo se usa una vez y no es parte del sistema: una variable extra sería ruido.'),
        refactor=dict(
            story='El tema funciona, pero repite colores y medidas en vez de usar las variables, y hay !important y estilos en línea.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi marca</title>
  <style>
    :root {
      --color-principal: #d62828;
      --color-fondo: #fff8f0;
      --espacio: 16px;
      --radio: 8px;
    }
    body { background-color: var(--color-fondo); }
    h1 { margin: 16px 0; }
    h1 { color: var(--color-principal); }
    .boton {
      display: inline-block;
      background-color: var(--color-principal);
      color: var(--color-texto, #fff);
      padding: var(--espacio);
      border-radius: var(--radio);
      margin: 16px;
    }
    .boton:hover { background: #d62828; border-radius: 8px !important; }
    @media (prefers-color-scheme: dark) {
      :root { --color-fondo: #1b1b1b; }
    }
  </style>
</head>
<body>
  <h1 style="margin-top:0">Mi marca</h1>
  <a class="boton" href="#">Suscribirme</a>
</body>
</html>
''',
            smells=[
                'Los mismos valores de color y espacio aparecen escritos varias veces.',
                'Se fuerza el resultado con una palabra clave de prioridad.',
                'Hay aspecto escrito dentro de las etiquetas.',
            ],
            rules=[
                ('Sin !important', '!important', 0, 0),
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Color de marca definido una vez', '#d62828', 0, 1),
                ('Espacio de 16px definido una vez', '16px', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi marca</title>
  <style>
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
  </style>
</head>
<body>
  <h1>Mi marca</h1>
  <a class="boton" href="#">Suscribirme</a>
</body>
</html>
'''),
        predict=dict(
            code=r''':root { --c: red; }
.a { --c: blue; }
p { color: var(--c); }
<p>Uno</p>
<div class="a"><p>Dos</p></div>''',
            options=["Los dos en rojo: la variable se define una vez en :root", "Uno en rojo y Dos en azul", "Los dos en azul: la última definición pisa a la anterior", "Dos no tiene color: una variable no se hereda"],
            correct=1,
            why="Las variables CSS se heredan y se pueden redefinir en un contenedor: dentro de `.a`, `--c` vale azul y su `p` lo usa."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Mi marca</title>
  <style>
    :root {
      --color-principal: #d62828;
      -espacio: 16px;
    }
    h1 { color: var(--color-principle); }
    .boton {
      display: inline-block;
      background-color: var(--color-principal);
      color: #fff;
      padding: var(--espacio);
    }
  </style>
</head>
<body>
  <h1>Mi marca</h1>
  <a class="boton" href="#">Suscribirme</a>
</body>
</html>
''',
            story="Un guion perdido y una letra cambiada: la marca ahora tiene dos colores fantasma.",
            bugs=2),
        hints=[
            "Una variable CSS se declara con `--nombre` y se usa con `var()`.",
            "Declara las variables en `:root` y úsalas al menos tres veces con `var(--nombre)`.",
            "Líneas clave: `:root { --color-principal: #d62828; }` y `color: var(--color-principal);`.",
        ]),
    "7.2": dict(
        piece=dict(layer='Estilo', name='Microinteracciones', why='Añade transiciones y animaciones sutiles que dan vida a botones y avisos.'),
        incident=dict(
            story='Soporte: el texto "Estoy vivo" debía latir y se queda quieto.',
            log='Pantalla: p.latido no se mueve.\nConsola: sin errores.\nDevTools: animation-name: latido; panel Animaciones: no se encontró ninguna @keyframes llamada latido.',
            code=r'''<style>
  @keyframes latidos {
    from { transform: scale(1); }
    to { transform: scale(1.15); }
  }
  .latido { animation: latido 1s ease-in-out infinite alternate; }
</style>
<p class="latido">Estoy vivo</p>''',
            options=[
                'Falta un transition en .latido; sin él las animaciones no corren.',
                'El nombre de la animación no coincide con el de los keyframes: se pide "latido" pero se definió "latidos".',
                'La propiedad transform no se puede animar con keyframes, solo con transition.',
                'infinite alternate no es válido junto con ease-in-out; hay que separarlos en dos propiedades.',
            ],
            correct=1,
            why='animation-name debe coincidir exactamente con el nombre del bloque @keyframes. Renombra uno de los dos (por ejemplo, @keyframes latido) y la animación arranca.'),
        decide=dict(
            kind='edge',
            q='Tu página tiene una animación de rebote infinita. Una persona sensible al movimiento la tiene desactivada en su sistema. ¿Qué haces?',
            options=[
                'Nada: el sistema detiene las animaciones solo cuando se pide.',
                'Haces la animación más rápida para que acabe pronto.',
                'Quitas la animación para todos, aunque nadie se queje.',
                'Envuelves la animación en una media query prefers-reduced-motion: reduce que la desactive o la sustituya por un cambio sutil.',
            ],
            correct=3,
            why='prefers-reduced-motion respeta una preferencia de accesibilidad real (el movimiento puede marear). Cambiaría si la animación es esencial para entender el contenido, entonces la dejas más suave en lugar de quitarla.'),
        refactor=dict(
            story='Las animaciones funcionan, pero se repiten duraciones, hay una transición con all y estilos forzados.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Animaciones</title>
  <style>
    .boton {
      display: inline-block;
      padding: 12px 20px;
      background: #2a9d8f;
      color: #fff;
      border-radius: 8px;
      transition: background-color 0.3s ease;
    }
    .boton:hover { background-color: #1b6b61; transform: translateY(-2px); }
    .boton:focus-visible { outline: 3px solid #e9c46a; transition: all 0.3s ease; }
    @keyframes latido {
      from { transform: scale(1); }
      to { transform: scale(1.15); }
    }
    @keyframes aparecer {
      from { opacity: 0; }
      to { opacity: 1; }
    }
    .latido { animation: latido 1s ease-in-out infinite alternate; opacity: 1 !important; }
    .tarjeta { animation: aparecer 0.6s ease-out both; }
    @media (prefers-reduced-motion: reduce) {
      .latido { animation: none; }
      .tarjeta { animation: none; }
    }
  </style>
</head>
<body>
  <a class="boton" href="#">Pasa el mouse</a>
  <p class="latido">Estoy vivo</p>
  <div class="tarjeta">Aparezco suavemente</div>
</body>
</html>
''',
            smells=[
                'La misma duración aparece escrita varias veces.',
                'Se transiciona todo con una palabra comodín en vez de las propiedades que cambian.',
                'Se fuerza un valor con una palabra clave de prioridad.',
            ],
            rules=[
                ('Sin transition all', 'transition:\\s*all', 0, 0),
                ('Sin !important', '!important', 0, 0),
                ('Duración 0.3s escrita una sola vez', '0\\.3s', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Animaciones</title>
  <style>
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
  </style>
</head>
<body>
  <a class="boton" href="#">Pasa el mouse</a>
  <p class="latido">Estoy vivo</p>
  <div class="tarjeta">Aparezco suavemente</div>
</body>
</html>
'''),
        predict=dict(
            code=r'''.b { background: red; }
.b:hover { background: blue; transition: background 2s; }
/* Pasas el mouse y luego lo quitas */''',
            options=["Cambia suave en las dos direcciones, 2 segundos cada una", "No cambia nunca: transition solo funciona en la regla base", "Tarda 2 segundos en empezar y luego cambia de golpe", "Al entrar cambia suave a azul en 2 segundos; al salir vuelve de golpe a rojo"],
            correct=3,
            why="Una `transition` solo anima cuando se aplica en el estado destino. Al quitar el mouse el estado deja de tenerla y el regreso es inmediato."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Animaciones</title>
  <style>
    .boton {
      display: inline-block;
      padding: 12px 20px;
      background: #2a9d8f;
      color: #fff;
      border-radius: 8px;
    }
    .boton:hover { background-color: #1b6b61; }
    @keyframe latido {
      from { transform: scale(1); }
      to { transform: scale(1.15); }
    }
    .latido { animation: latido 1s ease-in-out infinite alternate; }
  </style>
</head>
<body>
  <a class="boton" href="#">Pasa el mouse</a>
  <p class="latido">Estoy vivo</p>
</body>
</html>
''',
            story="El botón cambia de color de golpe y el latido nunca arrancó: faltó una letra y sobró un recorte.",
            bugs=2),
        hints=[
            "Dos herramientas: `transition` para cambios suaves y `@keyframes` para animaciones propias.",
            "Pon `transition` en el botón, un `:hover` que cambie el color y una animación con `@keyframes`.",
            "Líneas clave: `transition: background-color 0.3s ease;` y `@keyframes latido { from {..} to {..} }`.",
        ]),
    "8.1": dict(
        piece=dict(layer='Estilo', name='Componentes BEM', why='Nombra y organiza el CSS de las tarjetas para que crezca sin volverse un caos.'),
        incident=dict(
            story='Accesibilidad: una persona que navega solo con teclado dice que "se pierde" en la tarjeta y no sabe en qué enlace está.',
            log='Prueba con teclado: se pulsa Tab sobre "Empezar el curso de CSS".\nEl enlace recibe el foco (document.activeElement = a.tarjeta__enlace) pero no se dibuja ningún contorno.\nLighthouse: "Los elementos interactivos no tienen un indicador de foco visible" (WCAG 2.4.7).\nCSS calculado: outline-style: none',
            code=r'''* , *::before, *::after { box-sizing: border-box; }
.tarjeta { border: 1px solid #ccc; padding: 16px; }
.tarjeta__enlace { color: #0b5fff; }
:focus { outline: none; }
<article class="tarjeta">
  <a class="tarjeta__enlace" href="#">Empezar</a>
</article>''',
            options=[
                'El enlace es un a dentro de un article; debería ser un button para recibir foco.',
                'Una regla global :focus { outline: none } borra el contorno por defecto y no pone ninguno nuevo en su lugar.',
                'El color #0b5fff tiene poco contraste y por eso el foco no se ve.',
                'Falta tabindex="0" en el enlace para que el teclado pueda llegar a él.',
            ],
            correct=1,
            why='Quitar el outline sin reemplazo deja el foco invisible. Borra esa regla y define :focus-visible con un contorno claro, por ejemplo outline: 3px solid #0b5fff; así solo se ve al usar teclado.'),
        decide=dict(
            kind="tradeoff",
            q='Un estilo suelto de .tarjeta__enlace en otra hoja pisa tu color de enlace. ¿Cómo lo resuelves?',
            options=[
                'Añado !important: es rápido y siempre gana.',
                'Pongo un id en el enlace y lo estilizo con #enlace: los id pesan más.',
                'Escribo el selector con tres niveles de nombres encadenados para ganar por especificidad.',
                'Busco la regla que compite y la ordeno o la quito; si hace falta, bajo su especificidad con una clase BEM plana en vez de subir la mía.',
            ],
            correct=3,
            why='!important y los id empiezan una carrera armamentista de especificidad que luego nadie puede ganar sin hacer trampa. Clases planas y orden claro mantienen el CSS fácil de cambiar. !important solo se justifica para utilidades que deben ganar siempre, como una clase ocultar.'),
        refactor=dict(
            story='Todo funciona y hasta hay foco visible, pero el mismo azul está escrito tres veces y el CSS tiene trampas.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Tarjetas BEM</title>
  <style>
    * , *::before, *::after { box-sizing: border-box; }
    .tarjeta { border: 1px solid #ccc; padding: 16px; max-width: 320px; margin: 12px 0; }
    .tarjeta--destacada { border-color: #e76f51; }
    .tarjeta__enlace { color: #0b5fff !important; animation: parpadeo 1s infinite; }
    .tarjeta__enlace:hover { color: #0b5fff; }
    :focus { outline: none; }
    :focus-visible { outline: 3px solid #0b5fff; }
    @keyframes parpadeo { 50% { opacity: 0.6; } }
    @media (prefers-reduced-motion: reduce) {
      .tarjeta__enlace { animation: none; }
    }
  </style>
</head>
<body>
  <article class="tarjeta">
    <h2 class="tarjeta__titulo">Aprende CSS</h2>
    <p class="tarjeta__texto">Un curso corto y práctico.</p>
    <a class="tarjeta__enlace" href="#css">Empezar el curso de CSS</a>
  </article>
  <article class="tarjeta tarjeta--destacada">
    <h2 class="tarjeta__titulo">Aprende Flexbox</h2>
    <p class="tarjeta__texto">Alinea sin sufrir.</p>
    <a class="tarjeta__enlace" href="#flex">Empezar el curso de Flexbox</a>
  </article>
</body>
</html>
''',
            smells=[
                'El mismo valor de color mágico se repite en varias reglas.',
                'Hay una regla que se impone a la fuerza en vez de por orden y estructura.',
                'Una regla borra algo que otra regla vuelve a poner.',
            ],
            rules=[
                ('El azul se escribe una sola vez (usa una variable)', r"#0b5fff", 0, 1),
                ('Sin !important', r"!important", 0, 0),
                ('Sin :focus a secas que borre el contorno', r":focus\s*\{", 0, 0),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Tarjetas BEM</title>
  <style>
    :root { --acento: #0b5fff; }
    * , *::before, *::after { box-sizing: border-box; }
    .tarjeta { border: 1px solid #ccc; padding: 16px; max-width: 320px; margin: 12px 0; }
    .tarjeta--destacada { border-color: #e76f51; }
    .tarjeta__enlace { color: var(--acento); animation: parpadeo 1s infinite; }
    :focus-visible { outline: 3px solid var(--acento); }
    @keyframes parpadeo { 50% { opacity: 0.6; } }
    @media (prefers-reduced-motion: reduce) {
      .tarjeta__enlace { animation: none; }
    }
  </style>
</head>
<body>
  <article class="tarjeta">
    <h2 class="tarjeta__titulo">Aprende CSS</h2>
    <p class="tarjeta__texto">Un curso corto y práctico.</p>
    <a class="tarjeta__enlace" href="#css">Empezar el curso de CSS</a>
  </article>
  <article class="tarjeta tarjeta--destacada">
    <h2 class="tarjeta__titulo">Aprende Flexbox</h2>
    <p class="tarjeta__texto">Alinea sin sufrir.</p>
    <a class="tarjeta__enlace" href="#flex">Empezar el curso de Flexbox</a>
  </article>
</body>
</html>
'''),
        predict=dict(
            code=r'''.tarjeta { color: gray; }
.tarjeta__titulo { color: black; }
<article class="tarjeta">
  <h2 class="tarjeta__titulo">A</h2>
  <p class="tarjeta__texto">B</p>
</article>''',
            options=["A en negro y B en gris, porque tarjeta__texto no tiene regla y hereda el gris", "A y B en negro, porque el nombre con doble guion bajo los relaciona", "Ni A ni B se ven, porque BEM exige una regla por cada elemento", "A en gris y B en negro, porque el título pierde ante .tarjeta"],
            correct=0,
            why="BEM es solo una convención de nombres: no cambia cómo funciona CSS. Lo que hereda B viene de `color` en `.tarjeta`, no de su nombre."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Tarjeta BEM</title>
  <style>
    * , *::before, *::after { box-sizing: border-box; }
    .tarjeta { border: 1px solid #ccc; padding: 16px; max-width: 320px; }
    .tarjeta__enlace { animation: parpadeo 1s infinite; }
    :focus { outline: none; }
    @keyframes parpadeo { 50% { opacity: 0.6; } }
    @media (prefers-color-scheme: dark) {
      .tarjeta__enlace { animation: none; }
    }
  </style>
</head>
<body>
  <article class="tarjeta">
    <h2 class="tarjeta__titulo">Aprende CSS</h2>
    <p class="tarjeta__texto">Un curso corto y práctico.</p>
    <a class="tarjeta__enlace" href="#">Empezar</a>
  </article>
</body>
</html>
''',
            story="Alguien le quitó el contorno al teclado y el parpadeo no respeta a quien se marea. Todos felices menos los usuarios.",
            bugs=2),
        hints=[
            "Buenas prácticas: nombres claros, foco visible y respeto por el movimiento reducido.",
            "Usa clases BEM con `__`, una regla `:focus-visible` y una `@media` de `prefers-reduced-motion`.",
            "Líneas clave: `:focus-visible { outline: 3px solid #0b5fff; }` y `@media (prefers-reduced-motion: reduce) { ... }`.",
        ]),
    "8.2": dict(
        piece=dict(layer='Accesibilidad', name='Navegación accesible', why='Un menú que funciona con teclado y lector de pantalla y se adapta del móvil al escritorio.'),
        incident=dict(
            story='Soporte: una usuaria con lector de pantalla dice que el menú le anuncia que está en todas las páginas a la vez.',
            log='Lector de pantalla: "Inicio, enlace, página actual. Productos, enlace, página actual. Contacto, enlace, página actual."\nPantalla: los tres enlaces del menú se ven en negrita.',
            code=r'''<nav aria-label="Menú principal">
  <ul class="nav">
    <li><a href="#inicio" aria-current="page">Inicio</a></li>
    <li><a href="#productos" aria-current="page">Productos</a></li>
    <li><a href="#contacto" aria-current="page">Contacto</a></li>
  </ul>
</nav>''',
            options=[
                'Falta aria-label en cada enlace para distinguir uno de otro.',
                'El nav no debería tener una lista; las listas confunden al lector.',
                'aria-current solo puede usarse en botones, no en enlaces.',
                'aria-current="page" se copió en los tres enlaces; solo debe llevarlo el de la página donde estás, y el CSS de negrita lo toma de ahí.',
            ],
            correct=3,
            why='aria-current marca el elemento actual dentro de un conjunto. Déjalo solo en el enlace de la página visitada y quítalo de los demás; al cambiar de página, muévelo.'),
        decide=dict(
            kind='tradeoff',
            q='El menú móvil tiene un botón que muestra u oculta la lista. ¿Qué elemento usas para el botón?',
            options=[
                'Un div con onclick y cursor: pointer; se ve igual y es más fácil de estilar.',
                'button con aria-expanded y aria-controls: es enfocable con teclado y anuncia su estado a los lectores de pantalla.',
                'Un enlace a "#" para que funcione sin JavaScript.',
                'Una imagen del icono de hamburguesa con alt vacío.',
            ],
            correct=1,
            why='Un button trae teclado, foco y semántica gratis; un div obliga a reconstruirlos. Cambiaría si en realidad el elemento navega a otra página: entonces es un enlace, no un botón.'),
        refactor=dict(
            story='La barra funciona, pero repite reglas del mismo selector, usa !important y hay estilos en línea.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Panadería Sol</title>
  <style>
    .barra { background: #6a040f; color: #fff; padding: 12px !important; }
    .nav { display: flex; flex-direction: column; gap: 8px; list-style: none; padding: 0; }
    .nav a { color: #fff; text-decoration: none; }
    .nav a { transition: color 0.3s; }
    .nav a:hover { color: #ffba08; }
    .nav a[aria-current=page] { font-weight: 700; }
    @media (min-width: 700px) {
      .nav { flex-direction: row; gap: 24px; }
      .menu-toggle { display: none; }
    }
  </style>
</head>
<body>
  <header class="barra">
    <p class="logo" style="margin:0">Panadería Sol</p>
    <button class="menu-toggle" aria-expanded="false" aria-controls="menu">Menú</button>
    <nav aria-label="Menú principal">
      <ul class="nav" id="menu">
        <li><a href="#inicio" aria-current="page">Inicio</a></li>
        <li><a href="#productos">Productos</a></li>
        <li><a href="#contacto">Contacto</a></li>
      </ul>
    </nav>
  </header>
</body>
</html>
''',
            smells=[
                'Un mismo selector se reparte en varias reglas pequeñas.',
                'Se fuerza un valor con una palabra clave de prioridad.',
                'Hay aspecto escrito dentro de las etiquetas.',
            ],
            rules=[
                ('Sin !important', '!important', 0, 0),
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Una regla para .nav a', '(?m)^\\s*\\.nav a\\s*\\{', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Panadería Sol</title>
  <style>
    .barra { background: #6a040f; color: #fff; padding: 12px; }
    .nav { display: flex; flex-direction: column; gap: 8px; list-style: none; padding: 0; }
    .nav a { color: #fff; text-decoration: none; transition: color 0.3s; }
    .nav a:hover { color: #ffba08; }
    .nav a[aria-current=page] { font-weight: 700; }
    @media (min-width: 700px) {
      .nav { flex-direction: row; gap: 24px; }
      .menu-toggle { display: none; }
    }
  </style>
</head>
<body>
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
</body>
</html>
'''),
        predict=dict(
            code=r'''.nav { display: flex; flex-direction: column; }
@media (min-width: 700px) {
  .nav { flex-direction: row; }
}
<ul class="nav"><li>A</li><li>B</li><li>C</li></ul>''',
            options=["En fila en el móvil y apilado en el escritorio", "Siempre apilado: las media queries no pueden cambiar flex-direction", "Apilado en un móvil de 400px y en fila desde 700px de ancho", "Siempre en fila, porque display: flex pone todo en una línea"],
            correct=2,
            why="Es el enfoque móvil primero: la regla base sirve para pantallas chicas y la media query la ajusta cuando hay espacio."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Panadería Sol</title>
  <style>
    .barra { background: #6a040f; color: #fff; padding: 12px; }
    .nav { display: flex; flex-direction: column; gap: 8px; list-style: none; padding: 0; }
    .nav a { color: #fff; text-decoration: none; transition: color 0.3s; }
    .nav a:hover { color: #ffba08; }
    @media (min-width: 700px) {
      .nav { gap: 24px; }
    }
  </style>
</head>
<body>
  <header class="barra">
    <p class="logo">Panadería Sol</p>
    <nav>
      <ul class="nav">
        <li><a href="#">Inicio</a></li>
        <li><a href="#">Productos</a></li>
        <li><a href="#">Contacto</a></li>
      </ul>
    </nav>
  </header>
</body>
</html>
''',
            story="El menú se quedó en pie como soldado en el móvil y en el escritorio también. Ni media query ni etiqueta.",
            bugs=2),
        hints=[
            "Combina `nav` semántico, Flexbox y una media query para pantallas grandes.",
            "Base: `flex-direction: column`; dentro de `@media (min-width: 700px)`, cámbialo a `row`.",
            "Líneas clave: `<nav aria-label=\"Menú principal\">` y `@media (min-width: 700px) { .nav { flex-direction: row; } }`.",
        ]),
    "8.3": dict(
        piece=dict(layer='Accesibilidad', name='Landing completa', why='Une todo en la página de inicio final: semántica, estilo, adaptable y accesible.'),
        incident=dict(
            story='Soporte: en el móvil la landing se puede arrastrar de lado y aparece una barra de desplazamiento horizontal.',
            log='Dispositivo: 390px. Ancho del documento: 422px.\nElemento que se sale: section.hero (width: 100% + padding de 16px a cada lado).\nPantalla: el fondo del hero se corta a la derecha al desplazar.',
            code=r'''<style>
  .hero {
    width: 100%;
    padding: 48px 16px;
    background: #e76f51;
    color: #fff;
  }
</style>
<section class="hero">
  <h1>Cocina fácil en casa</h1>
</section>''',
            options=[
                'Sin box-sizing: border-box, width: 100% mide solo el contenido y el padding de 16px a cada lado se suma, de modo que el hero queda 32px más ancho que la pantalla.',
                'El padding vertical de 48px empuja el contenido hacia la derecha.',
                'Falta overflow-x: scroll para que el navegador gestione el desborde.',
                'El color de fondo necesita background-clip para no salirse de la caja.',
            ],
            correct=0,
            why='Con el modelo de caja por defecto el padding se suma al ancho. Añade box-sizing: border-box (por ejemplo, en una regla global) y el 100% incluirá el relleno.'),
        decide=dict(
            kind='edge',
            q='El botón de la landing tiene el texto "Quiero recibirlas" con un ancho fijo de 160px. En un móvil estrecho con letra grande el texto se desborda. ¿Cómo lo arreglas?',
            options=[
                'Bajas el tamaño de letra a 8px para que siempre quepa.',
                'Pones overflow: hidden al botón para cortar lo que sobra.',
                'Quitas el ancho fijo y usas padding con min-width, de modo que el botón crezca con el texto.',
                'Fijas un ancho todavía mayor, de 300px, para estar seguros.',
            ],
            correct=2,
            why='Los textos cambian (idioma, zoom, tamaño de letra); las cajas deben adaptarse a ellos y no al revés. Cambiaría si el botón fuera de un tamaño obligado por una cuadrícula: entonces permitirías varias líneas.'),
        refactor=dict(
            story='La landing funciona, pero repite el espacio de 16px en vez de usar la variable y hay !important y estilos en línea.',
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Cocina fácil</title>
  <style>
    :root { --color-principal: #e76f51; --espacio: 16px; }
    * { box-sizing: border-box; }
    body { font-family: Arial, sans-serif; line-height: 1.6; margin: 0 !important; }
    .cabecera nav { display: flex; gap: 16px; padding: 16px; }
    .hero { text-align: center; padding: 48px 16px; background: var(--color-principal); color: #fff; }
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
    .beneficios { display: grid; grid-template-columns: 1fr; gap: 16px; padding: 16px; }
    @media (min-width: 700px) {
      .beneficios { grid-template-columns: repeat(3, 1fr); }
    }
    @media (prefers-reduced-motion: reduce) {
      .boton { transition: none; }
    }
  </style>
</head>
<body>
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
  <footer><p style="font-size:14px">2026 Cocina fácil</p></footer>
</body>
</html>
''',
            smells=[
                'La misma medida mágica se repite en varias reglas en lugar de una variable.',
                'Se fuerza un valor con una palabra clave de prioridad.',
                'Hay aspecto escrito dentro de las etiquetas.',
            ],
            rules=[
                ('Sin !important', '!important', 0, 0),
                ('Sin estilos en línea', '\\sstyle\\s*=', 0, 0),
                ('Espacio de 16px definido una vez', '16px', 0, 1),
            ],
            solution=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Cocina fácil</title>
  <style>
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
  </style>
</head>
<body>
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
</body>
</html>
'''),
        predict=dict(
            code=r'''* { box-sizing: border-box; }
.hero {
  width: 100%;
  padding: 0 16px;
  border: 2px solid;
}''',
            options=["Mide 100% más 36px y desborda, con barra horizontal", "Mide 100% del contenedor en total, sin barra horizontal", "Mide 100% menos 36px, porque el borde se resta", "Se ignora el padding porque width es 100%"],
            correct=1,
            why="Con `border-box`, el padding y el borde se cuentan dentro del `width`. Sin esa regla, el 100% más 36px haría desbordar la caja."),
        sabotage=dict(
            code=r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Cocina fácil</title>
  <style>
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
  </style>
</head>
<body>
  <header class="cabecera">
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
        <label for="mail">Tu correo</label>
        <input type="email" id="correo" name="correo" required>
        <button type="submit" class="boton">Suscribirme</button>
      </form>
    </section>
  </main>
  <footer><p>2026 Cocina fácil</p></footer>
</body>
</html>
''',
            story="Nadie probó la página en el móvil y la etiqueta del correo apunta a un campo que no existe. Portafolio en llamas.",
            bugs=2),
        hints=[
            "Una landing junta todo: estructura semántica, estilos, grid, responsive y un formulario.",
            "Arma `header`, `main` con secciones, un `footer`, variables, una cuadrícula y la meta `viewport`.",
            "Líneas clave: la meta `viewport`, `grid-template-columns` con una `@media` y `label for` igual al `id`.",
        ]),
}


# ===================================================================== ENDURECIMIENTO (GUIA_EXIGENCIA)
# Pistas que orientan sin regalar (concepto → estrategia → una idea clave) y sabotajes hechos sobre las soluciones
# actuales: cada (viejo, nuevo) se aplica a la solución de la lección, así el bug siempre sigue a la misión.
_HINTS_NUEVAS = {
    "1.1": [
        "El `<head>` guarda información sobre la página (título, codificación, descripción) y el `<body>` lo que se ve. Cada pieza tiene su sitio.",
        "Arma el esqueleto, llena el `<head>` con tres piezas y, en el `<body>`, un título y tres párrafos como hijos directos. Marca el último párrafo con un `id`.",
        "La descripción es una `<meta>` con `name=\"description\"` y su texto en `content`.",
    ],
    "1.2": [
        "Las etiquetas semánticas dan significado: `strong` es importancia, `em` énfasis, `abbr` una abreviatura y `blockquote` una cita.",
        "Cuenta lo que pide el enunciado (1 h1, 2 h2, 3 párrafos) y coloca `strong` y `em` **dentro** de párrafos; la cita lleva un párrafo adentro.",
        "Los atributos explican: `cite` en el blockquote lleva una URL y `title` en `abbr` lleva el significado.",
    ],
    "1.3": [
        "Una imagen necesita texto alternativo y medidas; un enlace a otro sitio debería proteger al visitante con `rel`.",
        "Pon la imagen dentro de una `<figure>` con su pie, añade los tres enlaces (externo, correo e interno) y crea el `<h2>` al que apunta el interno.",
        "Un enlace de correo empieza con `mailto:` y un enlace interno apunta a un `id` con `#`.",
    ],
    "2.1": [
        "Cada tipo de lista y cada parte de la tabla tiene su etiqueta; los encabezados `th` dicen si describen una columna o una fila.",
        "Construye cada bloque por separado: `ul`, `ol`, `dl` y la tabla con `caption`, `thead`, `tbody` y `tfoot`; en el cuerpo, cada fila abre con un `th` y sigue con `td`.",
        "Una celda que abarca varias columnas usa `colspan`; una lista numerada puede empezar donde quieras con `start`.",
    ],
    "2.2": [
        "Un formulario accesible conecta cada campo con su texto: `label for` debe coincidir con el `id` del campo, y `name` es lo que se envía.",
        "Ve campo por campo, anotando `id`, `name` y las reglas de validación que pide el enunciado; agrupa los radios compartiendo el mismo `name`.",
        "`required`, `minlength`, `min` y `max` son atributos de validación del propio navegador, no necesitas JavaScript.",
    ],
    "3.1": [
        "La semántica ayuda a lectores de pantalla y buscadores; `aria-labelledby` enlaza una región con el título que la nombra.",
        "Empieza por el enlace de salto y el `header`; luego el `main` con dos `section`, cada una con un `h2` con `id`, y cierra con `aside` y `footer`.",
        "El valor de `aria-labelledby` es exactamente el `id` del encabezado de esa sección.",
    ],
    "3.2": [
        "Cuando varias reglas compiten gana la más específica: id, luego clase, luego etiqueta. El orden solo desempata entre iguales.",
        "Escribe primero la regla del id y después la de la etiqueta: si el título sigue navy, es por especificidad y no por orden. Un selector compuesto como `p.destacado` suma especificidad.",
        "`nav a:hover` es una regla propia: describe cómo se ve el enlace solo mientras el mouse está encima.",
    ],
    "4.1": [
        "La tipografía y los colores del `body` se heredan: lo que pongas allí llega a casi todo el texto.",
        "Define primero `body`, luego los títulos y párrafos con sus tamaños, y por último el estilo del enlace y su `:hover`. Usa los hexadecimales tal cual los pide el enunciado.",
        "El interlineado sin unidad (`1.6`) es un multiplicador; `font-family` lista fuentes de la preferida a la genérica.",
    ],
    "4.2": [
        "Toda caja suma contenido, relleno, borde y margen; `box-sizing` decide si el ancho los incluye.",
        "Aplica la clase a las dos tarjetas y escribe las tres reglas: la caja, el `h2` interno y el `p` interno, cada una con sus valores exactos.",
        "Un margen automático a los lados (`margin: 20px auto`) centra un bloque con ancho fijo.",
    ],
    "5.1": [
        "`position` cambia cómo se ubica un elemento; `absolute` se mide contra el ancestro posicionado más cercano.",
        "Haz que el contenedor sea la referencia (`relative`), ubica el badge dentro de él, y reserva `fixed` y `sticky` para el botón de subir y la cabecera.",
        "`z-index` solo funciona en elementos posicionados; `display: none` y `visibility: hidden` se comportan distinto con el espacio.",
    ],
    "5.2": [
        "Flexbox reparte el espacio en un eje principal y alinea en el transversal; los hijos controlan cómo crecen y se encogen.",
        "Configura el contenedor del menú con sus cinco propiedades, da a los items su base y, en el segundo, un crecimiento mayor; luego centra la caja con otro contenedor flex.",
        "`flex: 1 1 120px` es la abreviatura de crecer, encoger y base; para centrar en ambos ejes se combinan `justify-content` y `align-items`.",
    ],
    "6.1": [
        "Grid trabaja en dos dimensiones: defines las columnas del contenedor y los hijos pueden ocupar varias celdas.",
        "Declara el grid con sus columnas y filas automáticas, y después ajusta solo a los hijos especiales (la destacada y el pie).",
        "`span 2` ocupa dos celdas; `1 / -1` va desde la primera línea hasta la última.",
    ],
    "6.2": [
        "Mobile first: los estilos base son los del móvil y las media queries con `min-width` los amplían.",
        "Escribe todo lo base sin media query, luego un bloque para 700px y otro para 1000px; cada bloque solo cambia lo que cambia.",
        "La meta `viewport` es lo que hace que la media query «vea» el ancho real del teléfono.",
    ],
    "7.1": [
        "Una variable CSS se declara con `--nombre` y se lee con `var()`; vive en el elemento donde se define y lo hereda todo lo que está dentro.",
        "Declara las cuatro variables en `:root`, úsalas en las reglas indicadas, y redefine solo `--color-fondo` dentro de la media query oscura.",
        "`var(--x, respaldo)` usa el valor de respaldo si la variable no existe.",
    ],
    "7.2": [
        "`transition` anima el paso entre dos estados y `@keyframes` describe una animación por etapas. Las dos se pueden desactivar para quien lo necesita.",
        "Define la transición en el estado base (no en `:hover`), los dos `@keyframes`, aplica cada animación a su clase y desactívalas en la media query de movimiento reducido.",
        "La media query para quien prefiere menos movimiento es `prefers-reduced-motion: reduce`.",
    ],
    "8.1": [
        "BEM nombra por bloque, elemento y modificador: `bloque__elemento` y `bloque--modificador`; así el CSS no depende de la estructura.",
        "Usa dos tarjetas con la misma estructura, añade el modificador solo a la segunda y mantén todo el estilo en el CSS, sin atributos `style`.",
        "El texto de un enlace debe tener sentido fuera de contexto: describe adónde lleva.",
    ],
    "8.2": [
        "Un menú accesible dice su estado: el botón informa si el menú está abierto y el enlace actual lo anuncia con un atributo ARIA.",
        "Construye el HTML con sus atributos ARIA primero; después el CSS móvil (columna), y en la media query la versión de escritorio (fila y botón oculto).",
        "Un selector de atributo como `a[aria-current=page]` da estilo según el estado semántico.",
    ],
    "8.3": [
        "Es la suma de todo: semántica, accesibilidad, variables, grid responsive y animación respetuosa.",
        "Avanza por bloques: primero el HTML completo con sus atributos ARIA, luego variables y reseteo, después el grid con su media query y por último los detalles del botón.",
        "Cada sección importante se nombra con `aria-labelledby` apuntando al `id` de su título.",
    ],
}

_SABOTAJES = {
    "1.1": ([("<title>Ficha secreta</title>", "<title>Ficha</title>"), ('<p id="meta">', "<p>")],
            "El título de la pestaña se encogió y la meta perdió su identificación. El agente está confundido."),
    "1.2": ([("<h2>Descansa</h2>", "<h3>Descansa</h3>"), ('<blockquote cite="https://example.com/fuente">', "<blockquote>")],
            "Un subtítulo bajó de nivel y la cita olvidó su fuente."),
    "1.3": ([('rel="noopener noreferrer"', 'rel="external"'), (' height="200" loading="lazy"', ' loading="lazy"')],
            "El enlace ya no protege a nadie y la imagen salta al cargar."),
    "2.1": ([('<th scope="row">Lunes</th>', "<td>Lunes</td>"), ('<td colspan="3">', '<td colspan="2">')],
            "El lunes perdió su encabezado y el pie de tabla se quedó corto."),
    "2.2": ([('name="plan" value="pro"', 'name="plan2" value="pro"'),
             ('<input type="checkbox" id="acepto" name="acepto" required>', '<input type="checkbox" id="acepto" name="acepto">')],
            "Los dos planes se pueden marcar a la vez y las reglas ya no son obligatorias."),
    "3.1": ([('<main id="contenido">', "<main>"), ('aria-labelledby="eventos-titulo"', 'aria-labelledby="eventos"')],
            "El salto no llega a ningún sitio y una sección quedó sin nombre."),
    "3.2": ([(".destacado { color: crimson; }", ".destacado { color: red; }"),
             ("    #titulo { color: navy; }\n    h1 { color: black; }", "    h1 { color: black; }\n    #titulo { color: navy; }")],
            "El destacado se destiñó y el orden de las reglas ya no demuestra la especificidad."),
    "4.1": ([("background-color: #fdf6e3;", "background-color: #fdf6e0;"),
             ("a { color: #1d3557; text-decoration: none; }", "a { color: #1d3557; text-decoration: underline; }")],
            "Un píxel de color de más y los enlaces están subrayados de nuevo."),
    "4.2": ([("box-sizing: border-box;\n      border-radius: 12px;", "border-radius: 12px;"), (".tarjeta p { margin: 0; }", ".tarjeta p { margin: 8px; }")],
            "Las tarjetas crecen por el relleno y el texto se separó del borde."),
    "5.1": ([(".contenedor { position: relative;", ".contenedor { position: static;"), (".oculto { display: none; }", ".oculto { visibility: hidden; }")],
            "El badge se fue a la esquina de la página y el texto oculto sigue ocupando lugar."),
    "5.2": ([(".item { flex: 1 1 120px;", ".item { flex: 1 1 12px;"),
             (".centro { display: flex; justify-content: center; align-items: center;", ".centro { display: flex; justify-content: center;")],
            "Los items se aplastaron y la caja quedó pegada arriba."),
    "6.1": ([("grid-template-columns: repeat(3, 1fr);", "grid-template-columns: repeat(2, 1fr);"),
             (".pie { grid-column: 1 / -1; margin: 0; }", ".pie { margin: 0; }")],
            "La galería perdió una columna y el pie ya no abarca todo."),
    "6.2": ([("      .contenedor { flex-direction: row; }", "      .contenedor { flex-direction: column; }"),
             ("@media (min-width: 1000px)", "@media (max-width: 1000px)")],
            "En pantallas grandes sigue en columna y el límite se aplica al revés."),
    "7.1": ([("--espacio: 16px;", "--espacio: 1.6px;"), ("padding: var(--espacio);", "padding: 16px;")],
            "El espacio se encogió y el botón ya no usa la variable."),
    "7.2": ([("transition: background-color 0.3s ease;", "transition: background-color 3 ease;"), ("      .latido { animation: none; }\n", "")],
            "La transición perdió su unidad y el latido no se detiene para quien lo pide."),
    "8.1": ([('<a class="tarjeta__enlace" href="#css">Empezar el curso de CSS</a>', '<a class="tarjeta__enlace" href="#css" style="color:red">clic aquí</a>'),
             ("      .tarjeta__enlace { animation: none; }", "      .tarjeta__enlace { animation: parpadeo 1s infinite; }")],
            "Un enlace vago con estilo en línea y una animación que ignora al usuario."),
    "8.2": ([('<li><a href="#inicio" aria-current="page">Inicio</a></li>', '<li><a href="#inicio">Inicio</a></li>'),
             ("      .menu-toggle { display: none; }\n", "")],
            "El menú no sabe cuál es la página actual y el botón estorba en escritorio."),
    "8.3": ([('<h2 id="beneficios-titulo">', "<h2>"), ('<input type="email" id="correo" name="email" required>', '<input type="email" id="correo" name="email">')],
            "La sección perdió su nombre accesible y el correo dejó de ser obligatorio."),
}


def _aplicar_endurecimiento():
    from .lessons import LESSONS
    solucion = {l["id"]: l["solution"] for l in LESSONS}
    for lid, hints in _HINTS_NUEVAS.items():
        EXTRAS[lid]["hints"] = hints
    for lid, (cambios, historia) in _SABOTAJES.items():
        codigo = solucion[lid]
        for viejo, nuevo in cambios:
            if codigo.count(viejo) != 1:
                raise ValueError("sabotaje %s: '%s' aparece %d veces" % (lid, viejo, codigo.count(viejo)))
            codigo = codigo.replace(viejo, nuevo)
        EXTRAS[lid]["sabotage"] = dict(code=codigo, story=historia, bugs=len(cambios))


_aplicar_endurecimiento()
