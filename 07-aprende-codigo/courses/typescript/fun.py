# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Bienvenido al detector de errores", "Primer tipo", "Tu código gana un guardaespaldas que revisa todo antes de ejecutarlo."),
    2: ("Decisiones con vigilancia", "Domador de Bucles", "Caminos y vueltas, ahora con el compilador mirando por encima del hombro."),
    3: ("Listas y recetas con etiqueta", "Chef de Funciones", "Arreglos que saben qué guardan y funciones que prometen lo que devuelven."),
    4: ("Planos de tus datos", "Arquitecto de Interfaces", "Describe la forma de tus objetos y deja que el compilador la haga cumplir."),
    5: ("Uno u otro, pero sé cuál", "Cazador de null", "Uniones, estrechamiento y el fin de los errores de valores que no existen."),
    6: ("Moldes y nombres", "Señor de las Clases", "Enums, literales y clases con puertas que solo abres tú."),
    7: ("Código para cualquier tipo", "Mago Genérico", "Escribe una vez y úsalo con todo, sin perder la seguridad."),
    8: ("Modo fullstack", "Maestro TypeScript", "Datos de una API, promesas tipadas, un backend simulado y un proyecto de portafolio."),
}

FUN = {
    "1.1": dict(
        hook="Imagina un corrector que te avisa del error antes de que el programa se rompa en manos de un usuario. Eso es TypeScript.",
        dato="Visual Studio Code, uno de los editores más usados del mundo, está escrito casi por completo en TypeScript.",
        bug="Esperar que los tipos existan al ejecutar: se borran al compilar. Si recibes datos de fuera, TypeScript no puede garantizarlos."),
    "1.2": dict(
        hook="No tienes que anotar todo: TypeScript es lo bastante listo para deducir el tipo de lo que ya le diste.",
        dato="TypeScript infiere `const x = 5` como el tipo literal `5`, pero `let x = 5` como `number`: con `const` el valor nunca cambia, así que el tipo puede ser más preciso.",
        bug="Poner `any` para que desaparezca el error rojo. Apaga el aviso, pero el error sigue ahí, esperando en ejecución."),
    "1.3": dict(
        hook="`prompt()` puede devolver `null`, y TypeScript lo sabe: te obliga a pensar en el caso en que nadie contesta.",
        dato="`Number(null)` da 0 y `Number(\"\")` también, pero `Number(\"abc\")` da `NaN`. Por eso conviene decidir qué hacer con la entrada vacía.",
        bug="Escribir `prompt(\"x\").length` sin revisar null: el compilador te detiene con *possibly null*."),
    "2.1": dict(
        hook="Los años bisiestos existen porque la Tierra tarda un poco más de 365 días en dar la vuelta al Sol.",
        dato="La regla actual del calendario gregoriano (múltiplos de 4, salvo los de 100 que no lo sean de 400) se adoptó en 1582, por eso el año 1900 no fue bisiesto y el 2000 sí.",
        bug="Usar `=` en lugar de `===` dentro de un `if`: asignas en vez de comparar."),
    "2.2": dict(
        hook="FizzBuzz es la prueba clásica de las entrevistas de programación: parece trivial, pero filtra a mucha gente.",
        dato="FizzBuzz viene de un juego infantil de contar en grupo, donde se dice \"fizz\" o \"buzz\" en lugar de ciertos números.",
        bug="Preguntar primero si es múltiplo de 3: para 15 imprimirías Fizz y nunca FizzBuzz. El caso más específico va primero."),
    "3.1": dict(
        hook="Un arreglo tipado es una caja de zapatos con una etiqueta: solo entran zapatos, no tornillos.",
        dato="En JavaScript, un arreglo común puede mezclar tipos, y su índice empieza en 0, no en 1.",
        bug="Leer `notas[notas.length]`: el último índice es `length - 1`. Con `noUncheckedIndexedAccess` el compilador incluso lo vigila."),
    "3.2": dict(
        hook="Una función tipada es un contrato: \"dame un número, te devuelvo un booleano\". Si alguien lo rompe, el compilador lo sabe.",
        dato="El 2 es el único número primo par: todos los demás pares son divisibles entre 2.",
        bug="Olvidar el `return` en un camino de la función: el tipo de retorno prometido no se cumple y el compilador lo marca."),
    "4.1": dict(
        hook="Una interface es un contrato de forma: dice qué propiedades debe tener un objeto, sin importar quién lo construya.",
        dato="Las interfaces no existen en el JavaScript final: se borran al compilar, por eso no cuestan nada en ejecución.",
        bug="Escribir mal el nombre de una propiedad (`nombrre`): el compilador lo señala, un JavaScript normal habría dado `undefined` en silencio."),
    "4.2": dict(
        hook="Con una unión de literales, un error de ortografía en un texto deja de ser un fallo escondido y se vuelve un subrayado rojo.",
        dato="Los tipos literales como `\"pendiente\"` o `42` son tipos reales en TypeScript, no solo valores.",
        bug="Declarar `let estado = \"pendiente\"` y esperar que sea literal: sin anotación se infiere `string`. Anótalo con tu alias."),
    "5.1": dict(
        hook="Cuando un valor puede ser de varios tipos, tú compruebas y el compilador toma nota: así dejas de adivinar.",
        dato="TypeScript hace \"análisis de flujo de control\": sigue tus `if` y `return` para saber qué tipo tiene cada variable en cada línea.",
        bug="Usar `.toUpperCase()` sobre `number | string` sin estrechar: el método solo existe en `string`."),
    "5.2": dict(
        hook="Con `strictNullChecks`, un valor que puede faltar lo dice en su tipo, y el compilador no te deja usarlo hasta que decidas qué hacer si no está.",
        dato="Tony Hoare dio esa charla (\"Null References: The Billion Dollar Mistake\") en 2009, sobre el null que él mismo introdujo en el lenguaje ALGOL W.",
        bug="Cortar el aviso con `!` (`usuario!.nombre`): le mientes al compilador y el error vuelve a aparecer en ejecución."),
    "6.1": dict(
        hook="En lugar de recordar que 3 significa \"alta\", nómbralo: el código se explica solo.",
        dato="Un enum numérico de TypeScript genera un objeto con doble sentido: puedes pasar del nombre al número y del número al nombre.",
        bug="Olvidar un caso en un `switch` sobre un enum: con un retorno tipado, el compilador avisa que no todos los caminos devuelven valor."),
    "6.2": dict(
        hook="`private` y `readonly` ponen cerraduras a tu clase: nadie cambia el saldo por la ventana, solo por la puerta del método que valida.",
        dato="`private` de TypeScript solo se revisa al compilar. Para privacidad real en ejecución, JavaScript tiene los campos con `#`.",
        bug="Declarar una propiedad sin inicializarla: con `strict`, el compilador exige darle valor o asignarla en el constructor."),
    "7.1": dict(
        hook="Un genérico es una plantilla: escribes la lógica una vez y sirve para números, textos o lo que traigas.",
        dato="`Array<number>` y `number[]` significan exactamente lo mismo: los arreglos ya eran genéricos desde el principio.",
        bug="Poner `any` en vez de `T`: se pierde la relación entre lo que entra y lo que sale."),
    "7.2": dict(
        hook="¿Un tipo nuevo igual al anterior, pero con cambios? No copies: derívalo con `Partial`, `Pick` u `Omit`.",
        dato="`Partial`, `Readonly`, `Pick` y `Record` llegaron juntos con TypeScript 2.1, a finales de 2016.",
        bug="Usar `Partial` cuando en realidad la propiedad es obligatoria: aceptas objetos incompletos sin darte cuenta."),
    "8.1": dict(
        hook="Los datos de una API son un acto de fe: tus tipos dicen cómo deberían ser, pero el servidor decide cómo son.",
        dato="JSON fue popularizado por Douglas Crockford a comienzos de los 2000; se parece a los literales de objeto de JavaScript, pero exige comillas dobles en las claves.",
        bug="Olvidar el `await`: obtienes una `Promise` en lugar del valor, y el compilador se queja al usar sus propiedades."),
    "8.2": dict(
        hook="Todo servidor es una función que convierte peticiones en respuestas. Hoy construyes una en pequeño.",
        dato="El código 404 de \"no encontrado\" es el más famoso de HTTP; 201 significa \"creado\" y suele devolverse al crear un recurso con POST.",
        bug="Confiar en el cuerpo de la petición sin validarlo: llega de fuera y puede ser cualquier cosa."),
    "8.3": dict(
        hook="Has recorrido el camino completo: de un `console.log` a una aplicación tipada de principio a fin.",
        dato="Muchos frameworks y librerías de JavaScript actuales (Angular, por ejemplo) están escritos en TypeScript.",
        bug="Rendirse ante un error de tipos y poner `as any`: lee el mensaje; casi siempre te dice exactamente qué falta."),
}
