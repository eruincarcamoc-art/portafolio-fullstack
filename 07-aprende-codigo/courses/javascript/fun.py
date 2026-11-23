# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Despertando al navegador", "Primer console.log", "Le das tus primeras órdenes a la máquina que mueve toda la web."),
    2: ("Decisiones y vueltas", "Domador de Bucles", "Tu programa aprende a elegir caminos y a repetir lo aburrido por ti."),
    3: ("Cajas y recetas", "Chef de Funciones", "Guarda muchos datos en fila y escribe recetas que puedes cocinar mil veces."),
    4: ("Palabras y transformaciones", "Mago de map y filter", "Manipula texto y transforma listas enteras en una sola línea."),
    5: ("Objetos por todas partes", "Señor de las Llaves", "Objetos y JSON: el idioma en que se hablan el frontend y el backend."),
    6: ("Fábrica de objetos", "Arquitecto de Clases", "Diseña moldes, protege tus datos y crea familias de objetos."),
    7: ("Errores y promesas", "Domador del Tiempo", "Escudos contra errores y código que sabe esperar sin congelarse."),
    8: ("Modo fullstack", "Maestro JavaScript", "Herramientas modernas, tu primer backend y un proyecto de portafolio."),
}

FUN = {
    "1.1": dict(
        hook="Casi cada botón, menú y animación de la web que usas funciona con JavaScript. Hoy escribes tu primera línea y la consola te responde.",
        dato="Brendan Eich creó la primera versión de JavaScript en unos 10 días, en 1995, para el navegador Netscape. Al principio se llamó Mocha y luego LiveScript.",
        bug="Dejar una comilla sin cerrar o un paréntesis colgado: el motor protesta con un `SyntaxError` antes de ejecutar una sola línea."),
    "1.2": dict(
        hook="Una variable es un nombre que le pones a un dato para volver a encontrarlo. JavaScript no te exige declarar su tipo… hasta que el resultado te sorprende.",
        dato="Desde 2020 existe `BigInt`: `2n ** 64n` calcula enteros enormes sin perder precisión, algo que `number` no logra más allá de 2 elevado a 53.",
        bug="Ver `0.1 + 0.2` y obtener `0.30000000000000004`. No es JavaScript: así guardan los decimales casi todos los lenguajes."),
    "1.3": dict(
        hook="Hoy tu programa deja de dar monólogos: con `prompt` pregunta algo y espera. Eso sí, lo que contesta el usuario siempre llega como texto.",
        dato="`\"5\" - 3` da `2`, pero `\"5\" + 3` da `\"53\"`. El `+` prefiere unir textos y el `-` obliga a convertir a número.",
        bug="Sumar lo que devuelve `prompt` sin convertirlo: `\"20\" + 10` da `\"2010\"` y tu calculadora de edad dice que tienes dos mil años."),
    "2.1": dict(
        hook="Un semáforo no piensa: mira el color y actúa. Con `if`, tu programa también mira un dato y escoge qué hacer.",
        dato="`NaN === NaN` da `false`: *Not a Number* no es igual ni a sí mismo. Por eso existe `Number.isNaN`.",
        bug="Comparar con `==` y confiar en la conversión automática: `0 == \"\"` es `true`. Usa `===` para comparar sin sorpresas."),
    "2.2": dict(
        hook="Pídele a una persona que escriba «hola» mil veces y se rebela. Un bucle lo hace en un parpadeo y sin quejarse.",
        dato="`for...of` recorre valores y `for...in` recorre claves: `for (const i in [\"a\", \"b\"])` te da `\"0\"` y `\"1\"`, ¡y como textos!",
        bug="Escribir `<` cuando querías `<=`: pides contar hasta 15 y el bucle se detiene en 14. Es el clásico error por uno."),
    "3.1": dict(
        hook="Guardar cincuenta notas en cincuenta variables sería un castigo. Un arreglo las junta en una sola lista, y cada nota se pide por su posición, empezando en 0.",
        dato="Puedes vaciar un arreglo con `arr.length = 0`. Sí, `length` también se puede escribir, no solo leer.",
        bug="Escribir `lista = lista.push(5)` y esperar el arreglo de vuelta: `push` devuelve la nueva longitud, y te quedas con un número."),
    "3.2": dict(
        hook="Si repites el mismo cálculo en tres sitios, algo anda mal. Dale un nombre con `function` y úsalo con datos distintos.",
        dato="Las funciones declaradas con `function` se pueden llamar antes de la línea donde las escribes. A eso se le llama *hoisting*.",
        bug="Olvidar el `return`: la función hace todo el trabajo y devuelve `undefined`, como un mesero que cocina y se come el plato."),
    "4.1": dict(
        hook="Nombres, correos, búsquedas, mensajes: casi todo lo que viaja por la web es texto. Hoy aprendes a cortarlo, limpiarlo y reacomodarlo.",
        dato="`\"abc\".at(-1)` da `\"c\"`. Los índices negativos con `at` cuentan desde el final.",
        bug="Esperar que `\"a\" < \"B\"` siga el abecedario: JavaScript compara por código Unicode y las mayúsculas van antes que las minúsculas."),
    "4.2": dict(
        hook="`map`, `filter` y `reduce` transforman listas completas sin escribir un `for`. Una vez que los pruebas, cuesta volver atrás.",
        dato="`[10, 1, 3].sort()` da `[1, 10, 3]`: sin ayuda, `sort` compara como texto. Por eso se usa `sort((a, b) => a - b)`.",
        bug="Olvidar el valor inicial de `reduce`. Con un arreglo vacío y sin el `0`, JavaScript lanza un error."),
    "5.1": dict(
        hook="En JavaScript casi todo es un objeto: un usuario, un producto, un carrito. Son cajas con compartimentos con nombre.",
        dato="Las claves de un objeto siempre se guardan como texto: `obj[1]` y `obj[\"1\"]` son la misma propiedad.",
        bug="Creer que `const copia = original` copia el objeto. Cambias la copia y, sorpresa, también cambió el original."),
    "5.2": dict(
        hook="Cada vez que una app carga tus mensajes o tu carrito, por debajo viajan textos JSON. Hoy aprendes ese idioma.",
        dato="Douglas Crockford popularizó JSON a principios de los 2000. Hoy es el formato estándar de casi todas las APIs web.",
        bug="Escribir JSON con comillas simples o con una coma al final. `JSON.parse` no perdona: lanza `SyntaxError`."),
    "6.1": dict(
        hook="Si los objetos son cajas, una clase es la fábrica que las produce en serie, todas con la misma forma.",
        dato="Las clases llegaron a JavaScript en 2015, pero por dentro siguen funcionando con *prototipos*. Los campos privados con `#` llegaron en 2022.",
        bug="Llamar `Cuenta(100)` sin `new`: lanza un `TypeError`, porque una clase no se puede invocar como si fuera una función normal."),
    "6.2": dict(
        hook="Los perros y los gatos son animales, pero cada uno habla a su manera. Eso, en código, se llama polimorfismo.",
        dato="`instanceof` mira toda la cadena de herencia: un `Gato` que hereda de `Animal` es `instanceof Animal`, y también `instanceof Object`.",
        bug="Usar `this` en el constructor de la clase hija antes de llamar a `super()`. JavaScript lanza un `ReferenceError`."),
    "7.1": dict(
        hook="Los errores van a pasar: datos raros, archivos que no existen, usuarios creativos. Hoy aprendes a caer de pie.",
        dato="Con `throw` puedes lanzar cualquier cosa, incluso un texto, pero lanzar un `Error` te da el mensaje y la pila de llamadas para depurar.",
        bug="Un `catch` vacío que se traga el error. El programa no explota… y nunca sabrás qué falló."),
    "7.2": dict(
        hook="Pedir datos a un servidor tarda. JavaScript no se queda mirando la pared: sigue trabajando y vuelve cuando llega la respuesta.",
        dato="JavaScript usa un *event loop*: un solo hilo que atiende una cola de tareas. Por eso `setTimeout(f, 0)` nunca se ejecuta de inmediato.",
        bug="Olvidar el `await`: en vez del usuario recibes una `Promise { <pending> }` y te preguntas dónde quedaron tus datos."),
    "8.1": dict(
        hook="Map y Set son las navajas suizas modernas, y `?.` y `??` te salvan de los temidos *undefined*.",
        dato="`new Set([1, 1, 2]).size` da 2, y para un `Set` el valor `NaN` sí es igual a `NaN`, algo que `===` jamás admite.",
        bug="Usar `||` para valores por defecto y perder el 0: `stock || 10` da 10 aunque el stock sea 0. Para eso existe `??`."),
    "8.2": dict(
        hook="Hasta ahora estabas del lado del navegador. Hoy cruzas al otro lado: el servidor que recibe peticiones y responde.",
        dato="Ryan Dahl presentó Node.js en 2009 y con él JavaScript salió del navegador. Desde entonces un mismo lenguaje sirve para frontend y backend.",
        bug="Confiar en lo que manda el cliente. Si no validas, alguien creará un producto con precio -1000."),
    "8.3": dict(
        hook="Llegó el momento: juntas clases, arreglos, bucles y entrada en una app que de verdad sirve. ¡A tu portafolio!",
        dato="Muchos proyectos famosos empezaron como un gestor de tareas o un clon de algo sencillo. Construir es la mejor forma de aprender.",
        bug="Un menú que no sabe salir: si la entrada se acaba y no compruebas `null`, el bucle gira para siempre."),
}
