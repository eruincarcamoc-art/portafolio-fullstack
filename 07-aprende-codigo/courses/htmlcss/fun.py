# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Construyendo tu primera página", "Primera Etiqueta", "Levantas el esqueleto de una página web: títulos, texto, enlaces e imágenes."),
    2: ("Datos y formularios", "Domador de Formularios", "Organizas información en listas y tablas, y le das al usuario dónde escribir."),
    3: ("Significado y estilo", "Domador de Selectores", "Tu HTML aprende a decir qué es cada cosa y tu CSS aprende quién gana cuando dos reglas pelean."),
    4: ("Colores, letras y cajas", "Mago de Cajas", "Todo en la web es una caja: aprendes a pintarla, medirla y centrarla."),
    5: ("Poniendo todo en su lugar", "Arquitecto de Layouts", "Posiciones, capas y Flexbox para alinear sin sufrir."),
    6: ("Cuadrículas y pantallas", "Ninja Responsive", "Grid para la estructura y media queries para que tu página se vea bien en cualquier pantalla."),
    7: ("CSS con superpoderes", "Maestro del Movimiento", "Variables para cambiar el diseño en un solo lugar y animaciones que dan vida."),
    8: ("Del curso al portafolio", "Maestro HTML y CSS", "Buenas prácticas, un componente real y tu landing page final."),
}

FUN = {
    "1.1": dict(
        hook="Cada página que visitas empieza igual: un documento de texto con etiquetas. Hoy escribes el primero.",
        dato="Tim Berners-Lee describió HTML en 1991 en el CERN, el laboratorio de física de Suiza, para compartir documentos entre científicos.",
        bug="Olvidar cerrar una etiqueta: abres `<p>` y nunca escribes `</p>`. El navegador adivina, y casi nunca adivina lo que querías."),
    "1.2": dict(
        hook="Los títulos no son letra grande: son el índice de tu página. Los buscadores y los lectores de pantalla los usan para orientarse.",
        dato="HTML tiene seis niveles de encabezado, de `h1` a `h6`. Mucha gente con lector de pantalla navega saltando de encabezado en encabezado.",
        bug="Usar `<h3>` solo porque su letra se ve del tamaño que querías. El tamaño se cambia con CSS; el nivel indica la jerarquía."),
    "1.3": dict(
        hook="La web se llama así por los enlaces: páginas conectadas entre sí como una telaraña. Y sin imágenes sería muy aburrida.",
        dato="La etiqueta `<img>` se propuso en 1993 para el navegador Mosaic, uno de los primeros en mostrar imágenes dentro del texto.",
        bug="Dejar una imagen sin `alt`. Quien usa lector de pantalla solo escuchará el nombre del archivo, como \"IMG_4032.jpg\"."),
    "2.1": dict(
        hook="Listas para ordenar ideas, tablas para ordenar datos. Con ellas tu página deja de ser un muro de texto.",
        dato="En los años 90 se usaban tablas para maquetar páginas enteras. Hoy se reservan para datos y el diseño lo hace CSS.",
        bug="Poner un `<li>` suelto sin `<ul>` ni `<ol>`. Los elementos de lista necesitan su contenedor."),
    "2.2": dict(
        hook="Un formulario es la puerta por la que el usuario te habla: registros, búsquedas, compras... casi todo pasa por uno.",
        dato="Al hacer clic en el texto de un `<label>` bien conectado, el navegador activa su campo: sirve para escribir y para marcar casillas más fácil.",
        bug="Poner `<label>` sin `for` ni `id` en el campo. Se ve igual, pero el lector de pantalla no sabe qué campo describe."),
    "3.1": dict(
        hook="Un `<div>` no dice nada; un `<nav>` dice que ahí está el menú. Hacer una web accesible empieza por llamar a las cosas por su nombre.",
        dato="Etiquetas como `<header>`, `<nav>`, `<main>` y `<footer>` llegaron con HTML5, que se hizo recomendación oficial del W3C en 2014.",
        bug="Llenar la página de `<div>` y olvidar `<main>`. Funciona a la vista, pero un lector de pantalla no puede saltar al contenido."),
    "3.2": dict(
        hook="Cuando dos reglas de CSS pelean por el mismo elemento, alguien gana. Hoy aprendes las reglas de la pelea.",
        dato="CSS se propuso en 1994 por Håkon Wium Lie, quien trabajaba con Tim Berners-Lee en el CERN.",
        bug="Poner `!important` para que \"funcione\" y luego necesitar otro `!important` para vencerlo. La solución es entender la especificidad."),
    "4.1": dict(
        hook="El color y la letra deciden si tu página da confianza o da pereza. Un buen diseño empieza por leer cómodo.",
        dato="Un color hexadecimal como `#RRGGBB` puede tomar 16 777 216 valores (256 × 256 × 256). Y `rebeccapurple` es un color con nombre añadido en 2014.",
        bug="Texto gris claro sobre fondo blanco: se ve elegante pero casi nadie puede leerlo. Revisa siempre el contraste."),
    "4.2": dict(
        hook="Todo en CSS es una caja rectangular: incluso un círculo es una caja con las esquinas muy redondeadas.",
        dato="Un `border-radius` del 50 % sobre un cuadrado perfecto lo convierte en un círculo.",
        bug="Poner `width: 100%` más `padding` sin `box-sizing: border-box`: la caja se sale de la pantalla y aparece una barra horizontal."),
    "5.1": dict(
        hook="Hasta ahora todo fluía de arriba abajo. Con `position` puedes poner cosas encima de otras: cabeceras pegajosas, insignias, menús.",
        dato="`z-index` solo funciona en elementos posicionados (y en hijos de flex o grid). Es la causa de miles de \"mi capa no sube\".",
        bug="Poner `position: absolute` sin un contenedor `relative`: el elemento se va a la esquina de toda la página."),
    "5.2": dict(
        hook="Centrar algo vertical y horizontalmente fue durante años un chiste de la programación web. Flexbox lo resolvió.",
        dato="Con `display: flex; justify-content: center; align-items: center;` centras un elemento dentro de otro en tres líneas.",
        bug="Aplicar `display: flex` al elemento equivocado: flex afecta a los hijos directos del contenedor, no al contenedor mismo."),
    "6.1": dict(
        hook="Flexbox ordena en una línea; Grid ordena en filas y columnas al mismo tiempo. Es como pasar de un estante a una cuadrícula.",
        dato="CSS Grid llegó casi a la vez a los grandes navegadores en marzo de 2017 (Chrome 57, Firefox 52 y Safari 10.1).",
        bug="Poner `display: grid` y esperar que los elementos cambien de forma: sin `grid-template-columns` todo sigue apilado en una columna."),
    "6.2": dict(
        hook="Tu página se verá en pantallas de 5 pulgadas y de 32. Responsive es hacer que se vea bien en todas, sin duplicar el trabajo.",
        dato="El término \"diseño web responsive\" lo popularizó Ethan Marcotte en un artículo de 2010.",
        bug="Olvidar la meta `viewport`: en el móvil tus media queries no hacen efecto porque el navegador finge una pantalla enorme."),
    "7.1": dict(
        hook="Imagina cambiar el color de tu marca en un solo lugar y que toda la web se actualice. Eso hacen las variables.",
        dato="A diferencia de las variables de Sass, las variables CSS viven en el navegador y pueden cambiar en vivo, por ejemplo al cambiar de tema.",
        bug="Escribir `var(--color)` pero haber definido `--colour`. Un guion o una letra distinta y la variable no existe."),
    "7.2": dict(
        hook="Un botón que cambia de golpe se siente brusco; con una transición se siente vivo. Pequeños detalles, gran diferencia.",
        dato="Animar `transform` y `opacity` suele ser lo más fluido, porque el navegador puede usar la tarjeta gráfica para ello.",
        bug="Escribir `transition` solo en el estado `:hover`: al soltar, el elemento vuelve de golpe. Ponla en la regla base."),
    "8.1": dict(
        hook="Escribir CSS que funciona es fácil; escribir CSS que otra persona pueda entender dentro de un año es un arte.",
        dato="BEM (Block, Element, Modifier) es una convención de nombres creada por el equipo de Yandex.",
        bug="Quitar el contorno de foco con `outline: none` sin poner nada en su lugar: quien navega con teclado queda a ciegas."),
    "8.2": dict(
        hook="Ahora juntas HTML semántico, Flexbox, media queries y transiciones en la pieza que tiene casi toda web: el menú.",
        dato="El icono de menú hamburguesa lo diseñó Norm Cox en 1981 para la interfaz de la computadora Xerox Star.",
        bug="Escribir primero el estilo de escritorio y luego pelear para que quepa en el móvil. Empieza por lo pequeño."),
    "8.3": dict(
        hook="Último nivel: una página completa, bonita y responsive que puedes poner en tu portafolio.",
        dato="El primer sitio web de la historia, creado en el CERN, todavía se puede visitar en la dirección info.cern.ch.",
        bug="Probar solo en tu pantalla. Redimensiona la ventana y revisa cómo se ve en ancho de móvil antes de dar la página por terminada."),
}
