# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Despertando la gema", "Primer puts", "Le das tus primeras órdenes a un lenguaje hecho para que programar sea agradable."),
    2: ("Decisiones y vueltas", "Domador de Bucles", "Tu programa aprende a elegir caminos y a repetir lo aburrido por ti."),
    3: ("Listas y diccionarios", "Señor de los Hashes", "Guarda muchos datos en fila o con etiqueta y búscalos al instante."),
    4: ("Recetas y palabras", "Chef de Métodos", "Escribe recetas reutilizables y trabaja el texto como un orfebre."),
    5: ("Bloques mágicos", "Mago de map y select", "Pasa código como si fuera un dato y transforma listas enteras en una línea."),
    6: ("Fábrica de objetos", "Arquitecto de Clases", "Diseña moldes, hereda comportamientos y mezcla módulos."),
    7: ("Cuando algo falla", "Ninja de rescue", "Escudos contra errores y datos compactos con símbolos y Struct."),
    8: ("Modo backend", "Maestro Ruby", "JSON, un backend simulado y un proyecto de portafolio."),
}

FUN = {
    "1.1": dict(
        hook="Ruby se hizo pensando en la felicidad de quien programa, dijo su creador. Hoy empiezas con una línea y a ver si lo cumple.",
        dato="Ruby lo creó Yukihiro \"Matz\" Matsumoto y se publicó en 1995. Su meta declarada era hacer felices a los programadores.",
        bug="Esperar que `puts` te devuelva el texto: imprime y devuelve nil, así que guardarlo en una variable guarda nil."),
    "1.2": dict(
        hook="En Ruby asignas y listo: sin tipo, sin permiso. Y hasta el número 5 es un objeto que sabe responder preguntas.",
        dato="En Ruby todo es un objeto: hasta `5.class` responde `Integer` y `nil.class` responde `NilClass`.",
        bug="Esperar `3.5` de `7 / 2` y obtener `3`: entre enteros la división es entera. Usa `7 / 2.0`."),
    "1.3": dict(
        hook="El usuario habla y `gets` anota todo, hasta el Enter final. Por eso casi siempre lo verás acompañado de `chomp`.",
        dato="`\"abc\".to_i` da `0` sin quejarse, pero `Integer(\"abc\")` lanza `ArgumentError`. Elige según cuánta paciencia tenga tu programa.",
        bug="Comparar sin limpiar: `gets` devuelve \"5\\n\" y `\"5\\n\" == \"5\"` es false, aunque a la vista parezcan iguales."),
    "2.1": dict(
        hook="Un programa sin decisiones es una calculadora. Con `if` y `case` empieza a parecer inteligente.",
        dato="En Ruby solo `nil` y `false` son falsos. El número `0` y el texto vacío cuentan como verdaderos, a diferencia de JavaScript o Python.",
        bug="Escribir `if nota = 60` (asignación) en vez de `if nota == 60`. Ruby te avisará, pero la condición siempre sería verdadera."),
    "2.2": dict(
        hook="En Ruby casi nadie escribe un `for`: los números y rangos saben repetirse solos con `times`, `each` y `upto`.",
        dato="`loop do ... end` se detiene solo cuando dentro salta un `StopIteration`: `loop` lo atrapa en silencio y termina.",
        bug="Olvidar que `until` es un `while` al revés: si su condición ya es verdadera desde el inicio, el cuerpo nunca corre."),
    "3.1": dict(
        hook="Un array es una estantería: cada estante con su número, empezando por el cero, y `-1` es el último.",
        dato="Un array de Ruby puede mezclar tipos: `[1, \"dos\", :tres, nil]` es válido. Y con índice negativo, `lista[-1]` es el último.",
        bug="Pedir `lista[lista.length]` esperando el último: la posición válida más alta es `length - 1`, y esa devuelve `nil`."),
    "3.2": dict(
        hook="Los hashes de Ruby responden a `h[:nombre]` yendo directo al dato, sin revisar uno por uno: son la ficha natural de cualquier cosa.",
        dato="Los símbolos como `:nombre` existen una sola vez en memoria, por eso son la clave favorita de los hashes en Ruby.",
        bug="Mezclar claves de texto y de símbolo: `h[\"nombre\"]` y `h[:nombre]` son claves distintas."),
    "4.1": dict(
        hook="Con `def` bautizas un bloque de código; después basta llamarlo por su nombre y puedes pasarle datos distintos cada vez.",
        dato="En Ruby el último valor evaluado es el resultado del método; por eso rara vez verás un `return` al final.",
        bug="Llamar a un método con otro número de argumentos: Ruby responde `ArgumentError (wrong number of arguments)`."),
    "4.2": dict(
        hook="El texto es el material con el que se construyen mensajes, correos y páginas.",
        dato="Los strings de Ruby son modificables por defecto; con el comentario mágico `# frozen_string_literal: true` se vuelven inmutables.",
        bug="Mezclar texto y número con `+`: Ruby no adivina y lanza `TypeError`. Interpola con `#{...}` o usa `to_s`."),
    "5.1": dict(
        hook="En Ruby puedes pasarle código a un método como quien pasa un ingrediente.",
        dato="`&:upcase` funciona porque Ruby convierte el símbolo en un proc con `Symbol#to_proc`.",
        bug="Llamar a `yield` sin que el método reciba bloque: lanza `LocalJumpError`. Protégelo con `block_given?`."),
    "5.2": dict(
        hook="`map`, `select` y `reduce` reemplazan a la mayoría de los bucles que escribirías a mano.",
        dato="`Enumerable` es un módulo que se mezcla en Array, Hash y Range; basta que una clase defina `each` para obtener todos sus métodos.",
        bug="Usar `map` para recorrer sin usar el resultado: `each` expresa mejor esa intención."),
    "6.1": dict(
        hook="Con una clase inventas tu propio tipo de dato: un `Perro`, una `Cuenta`, lo que necesites, y lo usas como si viniera de fábrica.",
        dato="Una variable de instancia que nunca se asignó vale `nil`, no da error. Por eso un error de tipeo en `@nombre` pasa desapercibido.",
        bug="Olvidar el `@`: `nombre = nombre` dentro de `initialize` solo crea una variable local y el objeto queda sin dato."),
    "6.2": dict(
        hook="La herencia comparte lo común; los módulos reparten habilidades entre clases que no son parientes.",
        dato="Ruby solo permite un padre por clase, pero una clase puede incluir tantos módulos como quiera.",
        bug="Escribir `super` sin paréntesis cuando el padre pide otros argumentos: pasa los de la hija y salta ArgumentError. Usa `super()` o pásalos tú."),
    "7.1": dict(
        hook="Los errores no son fracasos, son mensajes: aprender a atraparlos hace tus programas a prueba de balas.",
        dato="Un `rescue` sin tipo solo atrapa `StandardError`; las excepciones como `Interrupt` (Ctrl+C) quedan fuera a propósito.",
        bug="Atrapar `Exception` entero: también atrapas errores que deberían detener el programa. Atrapa tipos concretos."),
    "7.2": dict(
        hook="Cuando una clase solo guarda datos, `Struct` te la escribe en una línea.",
        dato="`Data.define`, para datos inmutables, llegó en Ruby 3.2.",
        bug="Cambiar un objeto `Data` o uno congelado con `freeze`: lanza `FrozenError`/`NoMethodError`."),
    "8.1": dict(
        hook="Tu backend y un navegador no comparten lenguaje ni sistema, pero sí un formato de texto: JSON es el intérprete.",
        dato="La librería `json` forma parte de la biblioteca estándar de Ruby: no hay que instalar nada, solo `require \"json\"`.",
        bug="Olvidar `symbolize_names: true` y luego pedir `dato[:nombre]`: las claves llegaron como texto y obtienes `nil`."),
    "8.2": dict(
        hook="Un backend es una función enorme: recibe una petición y devuelve una respuesta.",
        dato="Sinatra, un microframework de Ruby, nació en 2007 y su estilo `get \"/ruta\" do ... end` inspiró a muchos otros.",
        bug="Responder 200 a todo: los códigos de estado son parte del contrato con quien llama a tu API."),
    "8.3": dict(
        hook="Esta es tu prueba de fuego: un programa completo con clase, menú y lógica separada.",
        dato="Ruby on Rails, el framework que popularizó Ruby, lo creó David Heinemeier Hansson y se publicó en 2004.",
        bug="Mezclar la lógica con el `gets`: así no se puede probar. Separa la clase del menú."),
}
