# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Despertando al servidor", "Primer echo", "Le das tus primeras órdenes al lenguaje que mueve gran parte de la web."),
    2: ("Decisiones y vueltas", "Domador de Bucles", "Tu programa aprende a elegir caminos y a repetir lo aburrido por ti."),
    3: ("Cajas y recetas", "Chef de Funciones", "Guarda muchos datos en fila o con etiquetas y escribe recetas tipadas reutilizables."),
    4: ("Palabras y transformaciones", "Mago de array_map", "Manipula texto y transforma listas enteras en una sola línea."),
    5: ("JSON y moldes", "Señor del JSON", "Habla el idioma de las APIs y fabrica tus primeros objetos."),
    6: ("Fábrica de objetos", "Arquitecto de Clases", "Protege tus datos, hereda comportamiento y firma contratos con interfaces."),
    7: ("Errores y opciones", "Cazador de Excepciones", "Escudos contra errores y enums para que no existan opciones inventadas."),
    8: ("Modo backend", "Maestro PHP", "Fechas, un router que responde JSON y un proyecto de portafolio."),
}

FUN = {
    "1.1": dict(
        hook="Casi la mitad de la web corre sobre PHP, y todo empieza con un `echo`. Tu primera línea ya habla con el navegador.",
        dato="PHP significa \"PHP: Hypertext Preprocessor\", un acrónimo recursivo. Nació en 1994 con Rasmus Lerdorf como un conjunto de herramientas para su página personal (\"Personal Home Page\").",
        bug="Dejar sin `;` el final de un `echo`: PHP se queja con un `Parse error` y señala la línea de abajo, que es inocente."),
    "1.2": dict(
        hook="Las variables de PHP llevan `$` delante, como si cada caja guardara un tesoro con etiqueta de precio.",
        dato="`gettype(1.5)` devuelve `\"double\"`, no `\"float\"`: es un nombre histórico que PHP conserva por compatibilidad.",
        bug="Escribir `$Nombre` y luego `$nombre`: PHP distingue mayúsculas en variables y te avisa con `Undefined variable`."),
    "1.3": dict(
        hook="Por ahora tus programas dan monólogos. Con `fgets(STDIN)` aprenden lo más difícil de una charla: callar y escuchar.",
        dato="En PHP `\"10\" + 5` da `15`, porque `+` solo suma números. Para unir textos PHP usa otro operador: el punto.",
        bug="Fiarte de lo que lees: el usuario escribe `si`, pero `fgets` entrega también el Enter, y `trim()` es lo único que los hace coincidir."),
    "2.1": dict(
        hook="Un `if` es un guardia de tránsito con un solo gesto: pasa o no pasa. `match` es el guardia con lista de invitados.",
        dato="Desde PHP 8, `0 == \"a\"` es `false`. Antes era `true`, y ese cambio arregló un montón de comparaciones raras. Por eso conviene usar `===`.",
        bug="Un `match` sin rama `default` cuyo valor no coincide con nada: lanza `UnhandledMatchError`."),
    "2.2": dict(
        hook="Los bucles repiten lo aburrido por ti, sin quejarse y sin cansarse.",
        dato="FizzBuzz es un ejercicio clásico de entrevistas técnicas: sirve para comprobar que sabes combinar bucles, condiciones y el residuo.",
        bug="Comprobar `% 3` antes que `% 15`: el 15 imprime `Fizz` y nunca llega a `FizzBuzz`."),
    "3.1": dict(
        hook="Un solo array puede ser lista, diccionario o ambas cosas a la vez.",
        dato="En PHP las listas y los diccionarios son el mismo tipo: `array` es un mapa ordenado que guarda el orden de inserción.",
        bug="Pedir `$a['clave']` sin saber si existe: PHP lanza `Undefined array key` como quien toca un timbre en una casa vacía. Mira antes con `isset` o `??`."),
    "3.2": dict(
        hook="Una función es un empleado que contratas una vez: le das los datos, él te devuelve el resultado, y no se queja del horario.",
        dato="Los nombres de las funciones en PHP no distinguen mayúsculas (`STRLEN` funciona igual que `strlen`), pero los de las variables sí.",
        bug="Pasar un texto no numérico a una función que pide `int`: PHP lanza `TypeError` en vez de seguir con un valor raro."),
    "4.1": dict(
        hook="Casi todo lo que muestra una web es texto, y PHP tiene funciones para todo.",
        dato="`strlen(\"niño\")` devuelve 5 pero `mb_strlen(\"niño\")` devuelve 4: `strlen` cuenta bytes y la ñ ocupa dos en UTF-8.",
        bug="Usar `strrev` o `strtoupper` con tildes y obtener caracteres rotos: para textos con acentos usa las funciones `mb_`."),
    "4.2": dict(
        hook="Tres funciones, cero bucles a la vista: `array_map`, `array_filter` y `array_reduce` hacen el trabajo de recorrer por ti.",
        dato="Desde PHP 8.0 la ordenación (`sort`, `usort`...) es estable: los elementos iguales conservan su orden original.",
        bug="Olvidar que `array_filter` conserva las claves: tu lista queda con huecos y `json_encode` la convierte en objeto. Arréglalo con `array_values`."),
    "5.1": dict(
        hook="JSON es el idioma con el que hablan las APIs. Dominarlo es la mitad del backend.",
        dato="`json_encode([])` da `[]`: un array vacío se codifica como lista. Para obtener `{}` hay que usar `new stdClass` o la opción `JSON_FORCE_OBJECT`.",
        bug="Olvidar el segundo argumento `true` de `json_decode` y luego acceder con `$d['clave']` a un objeto: `Cannot use object of type stdClass as array`."),
    "5.2": dict(
        hook="Una clase es un molde; con `new` fabricas todas las piezas que quieras.",
        dato="La promoción de propiedades en el constructor llegó con PHP 8.0 y eliminó un montón de código repetitivo.",
        bug="Escribir `nombre` en lugar de `$this->nombre` dentro de un método: PHP lo toma por una variable suelta y grita `Undefined variable`."),
    "6.1": dict(
        hook="`private` es la caja fuerte del banco: el saldo está dentro y solo se abre con las llaves que tú repartes (tus métodos).",
        dato="Las propiedades `readonly` llegaron en PHP 8.1, y en PHP 8.2 se añadieron las clases `readonly` enteras.",
        bug="Modificar una propiedad `readonly` fuera del constructor: `Cannot modify readonly property`."),
    "6.2": dict(
        hook="Herencia para compartir, interfaces para prometer y traits para reciclar código.",
        dato="En PHP cada clase tiene un solo padre, pero con `trait` (desde PHP 5.4) puedes pegarle piezas de código sin pelear por la herencia.",
        bug="Hacer `new` de una clase abstracta o de una interfaz: `Cannot instantiate abstract class`."),
    "7.1": dict(
        hook="Los errores no se esconden: se lanzan, se atrapan y se manejan con elegancia.",
        dato="En PHP 7 muchos errores fatales pasaron a ser excepciones de tipo `Error`; `Exception` y `Error` comparten la interfaz `Throwable`.",
        bug="Escribir `catch (Exception $e)` y que se escape un `TypeError`: no es una `Exception`. Usa `Throwable` si quieres atrapar todo."),
    "7.2": dict(
        hook="Con un enum nadie puede inventar un estado que no existe.",
        dato="Los enums nativos llegaron en PHP 8.1. Antes se imitaban con constantes de clase.",
        bug="Usar `Estado::from(\"x\")` con un valor inexistente: lanza `ValueError`. Con `tryFrom` obtienes `null`."),
    "8.1": dict(
        hook="Las fechas son una fuente eterna de bugs. Con `DateTimeImmutable` al menos no se modifican a escondidas.",
        dato="`DateTimeImmutable` existe desde PHP 5.5. Sus métodos devuelven siempre una fecha nueva.",
        bug="Usar `DateTime` y modificarla creyendo que es una copia: cambias la fecha original sin querer."),
    "8.2": dict(
        hook="Un backend es un mostrador de ventanilla: llega una petición, alguien la lee y devuelve un sello con respuesta. Tú serás la ventanilla.",
        dato="PHP incluye un servidor de desarrollo: `php -S localhost:8000` (desde PHP 5.4) sirve tus scripts sin instalar nada más.",
        bug="Responder 200 para todo: si algo no existe, el cliente debe recibir un 404."),
    "8.3": dict(
        hook="Nivel final: clases, arrays, validación y entrada se juntan en un programa que sí puedes enseñar en una entrevista.",
        dato="PHP 8.4 añadió los *property hooks* (get y set dentro de la propiedad) y permite `new Clase()->metodo()` sin paréntesis extra.",
        bug="Un `while (true)` con `fgets` que nunca revisa `false`: cuando se acaba la entrada, el programa se queda dando vueltas."),
}
