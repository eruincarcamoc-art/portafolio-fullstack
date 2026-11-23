# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Despertando a la serpiente", "Primer print", "Le das tus primeras órdenes al lenguaje que mueve backends, datos y robots."),
    2: ("Decisiones y vueltas", "Domador de Bucles", "Tu programa aprende a elegir caminos y a repetir lo aburrido por ti."),
    3: ("Recetas y colecciones", "Chef de Funciones", "Escribe recetas reutilizables y guarda muchos datos en fila."),
    4: ("Palabras y transformaciones", "Mago de las Comprensiones", "Manipula texto y transforma listas enteras en una sola línea."),
    5: ("Llaves, valores y JSON", "Señor de los Diccionarios", "El idioma en que se hablan el frontend y el backend."),
    6: ("Fábrica de objetos", "Arquitecto de Clases", "Diseña moldes, protege tus datos y crea familias de objetos."),
    7: ("Errores y archivos", "Ninja de Excepciones", "Escudos contra errores y programas que recuerdan cosas en disco."),
    8: ("Modo backend", "Maestro Python", "Biblioteca estándar, decoradores, tu primer backend y un proyecto de portafolio."),
}

FUN = {
    "1.1": dict(
        hook="Una línea, un resultado: en Python, programar empieza con una palabra y un par de paréntesis.",
        dato="Python se llama así por el grupo de comedia británico Monty Python, no por la serpiente. Guido van Rossum empezó a escribirlo en diciembre de 1989.",
        bug="Escribir `print \"hola\"` sin paréntesis, como en Python 2: en Python 3 da SyntaxError, porque `print` ahora es una función."),
    "1.2": dict(
        hook="Python no te pregunta de qué tipo es tu variable: se lo huele al ver el valor. Hoy `x` puede ser un número y mañana un texto.",
        dato="En Python `0.1 + 0.2` da `0.30000000000000004`. No es un fallo del lenguaje: los decimales se guardan en binario y 0.1 no cabe exacto.",
        bug="Usar un nombre de variable que ya existe en el lenguaje, como `list` o `print`: después ya no puedes usar la función original."),
    "1.3": dict(
        hook="El programa deja de ser monólogo: con `input()` se detiene a esperar y tú tienes la palabra.",
        dato="En Python 2 existían `input` y `raw_input`. En Python 3 solo queda `input`, que siempre devuelve texto.",
        bug="Usar el resultado de `input()` en una cuenta sin convertirlo: `\"3\" + 1` da TypeError y `\"3\" + \"1\"` da `\"31\"`, que ni avisa."),
    "2.1": dict(
        hook="Los programas deciden igual que tú: si llueve, paraguas; si no, gafas de sol.",
        dato="Python usa la sangría como sintaxis. Es una decisión de diseño deliberada: obliga a que el código se vea como se ejecuta.",
        bug="Poner `=` en lugar de `==` en una condición. Python avisa con un SyntaxError, pero hay que saber leerlo."),
    "2.2": dict(
        hook="Un `for` es tu forma de decir \"haz esto con cada uno\" sin escribirlo mil veces: la pereza como virtud.",
        dato="`range(1, 6)` no crea una lista con 5 números: es un objeto perezoso que los genera sobre la marcha.",
        bug="Modificar la lista mientras la recorres con `for`: Python no avisa y se salta elementos."),
    "3.1": dict(
        hook="Si te descubres copiando el mismo bloque por tercera vez, es hora de `def`: eso se llama función.",
        dato="Cuando ejecutas un archivo directamente, Python le pone `__name__ = \"__main__\"`. Si lo importas, `__name__` es el nombre del archivo.",
        bug="Olvidar el `return` y usar el resultado: la función devuelve `None` y luego aparece un TypeError raro más abajo."),
    "3.2": dict(
        hook="Las listas cambian y las tuplas no: decide si tu dato es una agenda que se actualiza o una fecha de nacimiento.",
        dato="Los índices negativos existen: `lista[-1]` es el último elemento, sin necesidad de calcular `len(lista) - 1`.",
        bug="Pensar que `b = a` copia una lista. No copia: ambos nombres apuntan a la misma lista."),
    "4.1": dict(
        hook="El texto está en todas partes: nombres, mensajes, URLs. Dominarlo es dominar los datos reales.",
        dato="Las f-strings llegaron en Python 3.6 y hoy son la forma preferida de armar textos.",
        bug="Intentar modificar un texto con `texto[0] = \"X\"`. Los strings son inmutables: hay que crear uno nuevo."),
    "4.2": dict(
        hook="Con una comprensión transformas una lista entera en una línea, y se lee casi como una frase.",
        dato="`sum(n for n in range(1000))` no construye ninguna lista intermedia: usa un generador.",
        bug="Meter tres bucles y dos condiciones en una sola comprensión. Si no se lee, conviene un bucle normal."),
    "5.1": dict(
        hook="Un diccionario es una agenda: buscas por nombre y te da el dato al instante.",
        dato="Los diccionarios usan tablas hash: buscar una clave tarda casi lo mismo con diez entradas que con diez millones.",
        bug="Leer `d[\"x\"]` cuando la clave no existe: KeyError. Con `d.get(\"x\")` te ahorras el susto."),
    "5.2": dict(
        hook="Cuando tu app le pida datos a otra, casi seguro le llegarán en JSON: texto plano con forma de diccionario.",
        dato="JSON viene de JavaScript, pero casi todos los lenguajes lo entienden. Python lo trae en el módulo `json` desde la versión 2.6.",
        bug="Escribir JSON a mano con comillas simples. JSON exige comillas dobles y no admite comas sobrantes."),
    "6.1": dict(
        hook="Una clase describe cómo es y qué sabe hacer algo; cada objeto es un ejemplar propio, con sus datos y sus manías.",
        dato="En Python todo es un objeto: los números, los textos e incluso las funciones.",
        bug="Olvidar `self` como primer parámetro de un método: Python dirá que recibió un argumento de más."),
    "6.2": dict(
        hook="La herencia es tener los ojos de tu madre sin pagar por ellos: reutilizas lo que ya existe.",
        dato="En Python una clase puede heredar de varias a la vez. Se llama herencia múltiple y no existe en todos los lenguajes.",
        bug="Redefinir `__init__` en la hija sin llamar a `super().__init__()`: la hija nace, pero le falta lo heredado y falla con AttributeError."),
    "7.1": dict(
        hook="El usuario escribirá \"abc\" donde pedías un número. No es maldad: es su deporte favorito.",
        dato="En Python es normal usar excepciones para el flujo normal; incluso el `for` termina internamente con una excepción llamada StopIteration.",
        bug="Escribir `except:` sin tipo: atrapa hasta los errores de tipeo y esconde los verdaderos problemas."),
    "7.2": dict(
        hook="Hasta ahora todo se perdía al cerrar el programa. Los archivos le dan memoria a largo plazo.",
        dato="Si abres un archivo con `with`, Python lo cierra solo al salir del bloque, incluso si ocurre un error.",
        bug="Abrir con modo `\"w\"` un archivo que querías conservar: lo vacía al instante. Para añadir usa `\"a\"`."),
    "8.1": dict(
        hook="Python viene con baterías incluidas: fechas, conteos y matemáticas ya vienen escritos.",
        dato="2024 fue año bisiesto: entre el 1 de enero y el 1 de marzo de 2024 pasan 60 días.",
        bug="Comparar fechas como textos de otro formato (`15/03/2024`): el formato ISO `AAAA-MM-DD` es el que ordena bien."),
    "8.2": dict(
        hook="Así funciona por dentro un servidor: una petición entra, una función decide y sale una respuesta con su código.",
        dato="El código 404 existe desde los primeros días de la web, y 418 (\"soy una tetera\") nació como una broma de 1998 que quedó en el estándar.",
        bug="Responder siempre 200 aunque algo haya fallado: el cliente no puede saber que hubo un problema."),
    "8.3": dict(
        hook="Último nivel: juntas clases, listas, diccionarios, bucles y entrada de datos en un programa de verdad.",
        dato="Muchos programas reales empezaron igual: una clase con la lógica, un menú sencillo y ganas de mejorarlo.",
        bug="Mezclar la lógica con los `input` y `print` dentro de la misma clase: luego no se puede probar ni reutilizar."),
}
