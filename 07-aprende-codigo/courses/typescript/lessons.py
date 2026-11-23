# -*- coding: utf-8 -*-
# Fuente única del curso de TypeScript. Cada lección: teoría, código de ejemplo, ejercicio, solución y quiz.
# `stdin` alimenta a prompt() (solo para generar la salida de ejemplo). Las salidas se generan con
#   python tools/generar_salidas.py typescript

WEEKS = [
    (1, "Primeros pasos con tipos", "Tu primer programa, tipos básicos, inferencia y entrada con prompt()."),
    (2, "Control de flujo", "Decisiones y bucles, ahora con el compilador vigilando cada paso."),
    (3, "Arreglos, tuplas y funciones", "Listas tipadas, tuplas y funciones con parámetros y retorno tipados."),
    (4, "Objetos, interfaces y alias", "Describir la forma de tus datos con interface y type."),
    (5, "Uniones y estrechamiento", "Valores que pueden ser de varios tipos, y cómo saber cuál tienes. null y undefined bajo control."),
    (6, "Enums y clases", "Uniones de literales, enums, Record y clases con modificadores de acceso."),
    (7, "Genéricos y utility types", "Código reutilizable para cualquier tipo y tipos derivados como Partial, Pick y Record."),
    (8, "TypeScript en el mundo real", "Tipos para datos JSON de una API, async/await tipado, un backend simulado y un proyecto final."),
]

LESSONS = []


def L(**kw):
    LESSONS.append(kw)


# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Hola, TypeScript",
  ideas=[
    "TypeScript es JavaScript con **tipos**: un compilador (`tsc`) revisa tu código antes de correrlo y te avisa de errores que en JavaScript solo verías con el programa ya andando.",
    "Después de revisarlo, `tsc` borra los tipos y entrega JavaScript normal. Por eso todo lo que sabes (o sabrás) de JavaScript funciona igual aquí.",
    "`console.log(...)` imprime en la consola. Con varios valores separados por comas, los muestra separados por un espacio.",
    "Los tipos se escriben después de dos puntos: `const nombre: string = \"Ana\";`. Si te equivocas (por ejemplo, guardar un número ahí), el compilador se queja y el programa ni siquiera arranca.",
    "En este programa, cuando el código tiene un error de tipos, verás el mensaje del compilador con el número de línea y una pista en español.",
  ],
  code=r'''const saludo: string = "¡Hola, TypeScript!";
console.log(saludo);
console.log("Estoy aprendiendo", "tipos.");
console.log(2 + 3);
console.log("2 + 3 =", 2 + 3);
// Prueba a cambiar la primera línea por: const saludo: string = 42;
// El compilador se negará a ejecutar el programa.
''',
  exercise="Declara tres constantes con tipo explícito (`string`, `number` y `string`): tu nombre, tu edad y una meta que quieras lograr con TypeScript. Imprímelas en tres líneas distintas con `console.log`.",
  solution=r'''const nombre: string = "Ana";
const edad: number = 25;
const meta: string = "escribir un backend sin errores de tipos";

console.log("Nombre:", nombre);
console.log("Edad:", edad);
console.log("Meta:", meta);
''',
  quiz=[
    ("¿Qué obtienes después de que `tsc` termina de revisar tu código?",
     ["Un programa en C", "JavaScript sin los tipos", "Un archivo de texto con los errores solamente", "Código que ya no se puede ejecutar"], 1,
     "`tsc` verifica los tipos y luego los elimina: lo que corre al final es JavaScript normal."),
    ("¿Qué pasa con `const x: string = 42;`?",
     ["Funciona y x vale 42", "x se convierte en el texto \"42\"", "El compilador marca un error de tipos", "Se imprime undefined"], 2,
     "Un número no es un `string`: es el tipo de error que TypeScript atrapa antes de ejecutar."),
  ])

L(week=1, id="1.2", title="Tipos básicos e inferencia",
  ideas=[
    "Los tipos primitivos son `number` (enteros y decimales), `string`, `boolean`, y los valores especiales `null` y `undefined`.",
    "**Inferencia**: si inicializas al declarar, no hace falta escribir el tipo. `const precio = 12.5;` ya es `number`. Anota solo cuando haga falta (parámetros de funciones, variables sin valor inicial).",
    "`const` para lo que no cambia, `let` para lo que sí. Con `let edad = 25;` TypeScript recuerda que `edad` es `number` y no te dejará guardar un texto después.",
    "Existe `any`, que apaga la revisión de tipos. Úsalo lo menos posible: con `any` pierdes justo lo que TypeScript te regala. Si de verdad no sabes el tipo, usa `unknown`.",
    "Las plantillas con comillas invertidas y `${expresión}` insertan valores en el texto. Ojo: `7 / 2` da `3.5`.",
  ],
  code=r'''const nombre = "Ana";          // inferido: string
let edad = 25;                 // inferido: number
const altura: number = 1.75;   // anotado a mano
let estudiante: boolean = true;

console.log(`${nombre} tiene ${edad} años y mide ${altura} m`);
edad = edad + 1;               // bien: sigue siendo number
console.log("El próximo año tendrá", edad);
console.log(typeof nombre, typeof edad, typeof estudiante);
console.log("7 / 2 =", 7 / 2);
console.log("7 % 2 =", 7 % 2);
// edad = "veintiséis";        // ← error de tipos: descomenta y mira
''',
  exercise="Calcula una factura: un producto cuesta `12.5`, compras `4` unidades y el IVA es del 15 % (`0.15`). Guarda cada dato en una constante y muestra en tres líneas el subtotal, el IVA y el total.",
  solution=r'''const precio = 12.5;
const cantidad = 4;
const IVA = 0.15;

const subtotal = precio * cantidad;
const impuesto = subtotal * IVA;
const total = subtotal + impuesto;

console.log("Subtotal:", subtotal);
console.log("IVA:", impuesto);
console.log("Total:", total);
''',
  quiz=[
    ("¿De qué tipo es `x` en `const x = 3.14;`?",
     ["any", "string", "number", "No tiene tipo hasta que lo anotes"], 2,
     "La inferencia deduce `number` del valor inicial. Entero o decimal, es el mismo tipo."),
    ("¿Qué ventaja tiene `unknown` sobre `any`?",
     ["Es más rápido", "Obliga a comprobar el tipo antes de usar el valor", "Permite cualquier operación", "Solo acepta números"], 1,
     "Con `unknown` el compilador te exige estrechar el tipo antes de usarlo; `any` simplemente deja de vigilar."),
  ])

L(week=1, id="1.3", title="Entrada con prompt y string | null",
  ideas=[
    "`prompt(\"pregunta\")` lee una línea de la entrada del programa. En este curso el cuadro de entrada hace de teclado.",
    "Ojo: en TypeScript `prompt` devuelve `string | null`: puede no haber respuesta. Escribir `texto.length` directamente da error, porque `texto` podría ser `null`.",
    "El operador `??` da un valor de reserva cuando el de la izquierda es `null` o `undefined`: `prompt(\"Edad: \") ?? \"0\"` siempre produce un `string`.",
    "Lo que entra siempre es texto. Conviértelo con `Number(texto)`. Si el texto no es un número, el resultado es `NaN` (not a number), que también es de tipo `number`.",
    "La fórmula de Celsius a Fahrenheit es C × 9 / 5 + 32.",
  ],
  stdin="100",
  code=r'''const respuesta = prompt("Grados Celsius: ");   // string | null
const texto = respuesta ?? "0";                  // ahora string
const celsius = Number(texto);                   // number

const fahrenheit = celsius * 9 / 5 + 32;
console.log(`${celsius} °C = ${fahrenheit} °F`);
''',
  exercise="Lee unos grados Celsius con `prompt`, conviértelos a número y muestra los grados Fahrenheit (C × 9 / 5 + 32) con el formato `100 °C = 212 °F`. Si no hay respuesta (`null`), usa `\"0\"`.",
  solution_stdin="100",
  solution=r'''const respuesta = prompt("Grados Celsius: ");
const celsius = Number(respuesta ?? "0");
const fahrenheit = celsius * 9 / 5 + 32;
console.log(`${celsius} °C = ${fahrenheit} °F`);
''',
  quiz=[
    ("¿Qué tipo devuelve `prompt()` en TypeScript?",
     ["string", "number", "string | null", "any"], 2,
     "Puede ser `null` si el usuario cancela o no hay entrada; por eso TypeScript te obliga a manejarlo."),
    ("¿Qué hace `texto ?? \"0\"`?",
     ["Compara texto con \"0\"", "Usa \"0\" solo si texto es null o undefined", "Usa \"0\" si texto es cualquier valor falso", "Convierte texto en número"], 1,
     "`??` solo reacciona a `null` y `undefined`; un texto vacío \"\" se respeta."),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="Decisiones: if y switch",
  ideas=[
    "`if (condición) { ... } else if (...) { ... } else { ... }` elige un camino. La condición debe dar un `boolean` (o algo que se evalúe como verdadero o falso).",
    "Compara con `===` y `!==` (igualdad estricta): no convierten tipos en secreto. TypeScript incluso te avisa si comparas tipos que nunca podrían ser iguales.",
    "`&&` (y), `||` (o) y `!` (no) combinan condiciones. `&&` se detiene en cuanto una es falsa.",
    "Una función con tipo de retorno `: boolean` te garantiza que devuelve un booleano en todos los caminos; si olvidas uno, el compilador lo marca.",
    "Un año es bisiesto si es divisible entre 4, salvo los divisibles entre 100 que no lo sean también entre 400.",
  ],
  code=r'''function categoria(edad: number): string {
  if (edad < 13) {
    return "niñez";
  } else if (edad < 18) {
    return "adolescencia";
  } else if (edad < 65) {
    return "adultez";
  }
  return "adultez mayor";
}

for (const e of [8, 15, 30, 70]) {
  console.log(e, "→", categoria(e));
}

const dia: number = 3;
switch (dia) {
  case 1: console.log("lunes"); break;
  case 3: console.log("miércoles"); break;
  default: console.log("otro día");
}
''',
  exercise="Escribe `function esBisiesto(anio: number): boolean` y, después, imprime el resultado para al menos tres años (por ejemplo 1900, 2000 y 2024). Recuerda: múltiplos de 4, salvo los de 100 que no sean de 400.",
  solution=r'''function esBisiesto(anio: number): boolean {
  return (anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 0;
}

for (const a of [1900, 2000, 2024, 2023]) {
  console.log(a, esBisiesto(a) ? "es bisiesto" : "no es bisiesto");
}
''',
  quiz=[
    ("¿Qué operador de comparación se recomienda en TypeScript?",
     ["==", "===", "=", "=>"], 1,
     "`===` compara valor y tipo sin conversiones sorpresa."),
    ("Si una función declara `: boolean` pero un camino no devuelve nada, ¿qué ocurre?",
     ["Devuelve false", "El compilador marca un error", "Devuelve undefined sin avisar", "El programa se cierra"], 1,
     "El compilador exige un `return` válido en todos los caminos."),
  ])

L(week=2, id="2.2", title="Bucles",
  ideas=[
    "`for (let i = 0; i < n; i++) { ... }` repite un número conocido de veces: inicio, condición y paso.",
    "`while (condición)` repite mientras la condición sea verdadera; asegúrate de que algo la haga falsa o tendrás un bucle infinito.",
    "`for (const x of lista)` recorre los elementos de un arreglo. TypeScript sabe de qué tipo es `x` automáticamente.",
    "`break` sale del bucle; `continue` salta a la siguiente vuelta.",
    "Clásico de entrevistas, **FizzBuzz**: del 1 al 15, imprime `Fizz` si el número es múltiplo de 3, `Buzz` si lo es de 5, `FizzBuzz` si de ambos, y el número en otro caso.",
  ],
  code=r'''let suma = 0;
for (let i = 1; i <= 5; i++) {
  suma += i;
}
console.log("1+2+3+4+5 =", suma);

let n = 1;
while (n < 100) {
  n *= 2;
}
console.log("Primera potencia de 2 que llega a 100:", n);

for (const fruta of ["pera", "uva", "kiwi"]) {
  console.log("Fruta:", fruta);
}
''',
  exercise="Imprime FizzBuzz del 1 al 15, un resultado por línea: `Fizz` (múltiplos de 3), `Buzz` (de 5), `FizzBuzz` (de ambos) o el propio número.",
  solution=r'''for (let i = 1; i <= 15; i++) {
  if (i % 15 === 0) {
    console.log("FizzBuzz");
  } else if (i % 3 === 0) {
    console.log("Fizz");
  } else if (i % 5 === 0) {
    console.log("Buzz");
  } else {
    console.log(i);
  }
}
''',
  quiz=[
    ("¿Cuántas veces corre `for (let i = 0; i < 3; i++)`?",
     ["2", "3", "4", "Infinitas"], 1,
     "i toma los valores 0, 1 y 2: tres vueltas."),
    ("¿Qué hace `continue` dentro de un bucle?",
     ["Termina el bucle", "Salta a la siguiente vuelta", "Reinicia el programa", "Repite la vuelta actual"], 1,
     "`continue` se salta lo que queda de esa vuelta y sigue con la siguiente."),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="Arreglos y tuplas",
  ideas=[
    "Un arreglo tipado se escribe `number[]` o `Array<number>`: todos sus elementos son de ese tipo. Intentar meter un `string` es un error.",
    "Métodos básicos: `push` (agrega al final), `length` (cuántos hay), `indexOf`, `includes` y `slice`. Acceso por posición: `notas[0]`.",
    "Una **tupla** es un arreglo de largo fijo con un tipo por posición: `let par: [string, number] = [\"Ana\", 25];`. Útil para devolver dos cosas a la vez.",
    "`readonly number[]` impide modificar el arreglo: perfecto para datos que no deben cambiar.",
    "Recorre con `for...of`. Para sumar, acumula en una variable fuera del bucle.",
  ],
  code=r'''const nombres: string[] = ["Ana", "Luis", "Marta"];
nombres.push("Pablo");
console.log(nombres.length, "nombres; el primero es", nombres[0]);

const par: [string, number] = ["Ana", 25];
const [quien, edad] = par;
console.log(quien, "tiene", edad);

let total = 0;
for (const n of [3, 4, 5]) {
  total += n;
}
console.log("Suma:", total);
// nombres.push(42);   // ← error: number no es string
''',
  exercise="Con `const notas: number[] = [2, 12, 5, 7, 9, 4];` calcula e imprime el **mínimo**, el **máximo**, el **promedio** y cuántas notas están **por encima del promedio**, cada dato en su línea.",
  solution=r'''const notas: number[] = [2, 12, 5, 7, 9, 4];

let minimo = notas[0];
let maximo = notas[0];
let suma = 0;
for (const n of notas) {
  if (n < minimo) minimo = n;
  if (n > maximo) maximo = n;
  suma += n;
}
const promedio = suma / notas.length;

let encima = 0;
for (const n of notas) {
  if (n > promedio) encima++;
}

console.log("Mínimo:", minimo);
console.log("Máximo:", maximo);
console.log("Promedio:", promedio);
console.log("Por encima del promedio:", encima);
''',
  quiz=[
    ("¿Cómo se escribe el tipo \"arreglo de textos\"?",
     ["string", "string[]", "[string]", "Array.string"], 1,
     "`string[]` (o `Array<string>`). `[string]` sería una tupla de un solo elemento."),
    ("¿En qué se diferencia una tupla de un arreglo normal?",
     ["Una tupla no se puede recorrer", "Tiene largo fijo y un tipo por posición", "Solo guarda números", "No existe en JavaScript"], 1,
     "En `[string, number]` la posición 0 es texto y la 1 es número. En JavaScript es un arreglo normal."),
  ])

L(week=3, id="3.2", title="Funciones tipadas",
  ideas=[
    "Una función tipada declara el tipo de cada parámetro y el de su retorno: `function sumar(a: number, b: number): number { ... }`.",
    "Un parámetro **opcional** lleva `?` (`b?: number`) y llega como `number | undefined`. Uno **por defecto** (`b: number = 0`) ya trae su valor.",
    "Una función sin retorno útil declara `: void`. Las flechas funcionan igual: `const doble = (x: number): number => x * 2;`.",
    "Las funciones también tienen tipo: `(a: number, b: number) => number`. Así puedes recibir una función como parámetro y que el compilador revise cómo la usas.",
    "Un número primo es mayor que 1 y solo es divisible entre 1 y él mismo. Basta probar divisores hasta la raíz cuadrada.",
  ],
  code=r'''function saludar(nombre: string, titulo: string = "estudiante"): string {
  return `Hola, ${titulo} ${nombre}`;
}

const doble = (x: number): number => x * 2;

function aplicar(valor: number, f: (n: number) => number): number {
  return f(valor);
}

function avisar(mensaje: string): void {
  console.log("Aviso:", mensaje);
}

console.log(saludar("Ana"));
console.log(saludar("Luis", "profe"));
console.log(aplicar(21, doble));
avisar("las funciones son valores");
// saludar(42);   // ← error: number no es string
''',
  exercise="Escribe `function esPrimo(n: number): boolean` y muestra, con `console.log`, el resultado para al menos tres números (por ejemplo 2, 15 y 17). Ojo con 0, 1 y los negativos: no son primos.",
  solution=r'''function esPrimo(n: number): boolean {
  if (n < 2) return false;
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) return false;
  }
  return true;
}

for (const n of [2, 15, 17, 1]) {
  console.log(n, esPrimo(n) ? "es primo" : "no es primo");
}
''',
  quiz=[
    ("¿Qué significa `function f(a: number, b?: number)`?",
     ["b es obligatorio", "b es opcional y puede ser undefined", "b vale 0 por defecto", "b puede ser de cualquier tipo"], 1,
     "El `?` hace el parámetro opcional; dentro de la función su tipo es `number | undefined`."),
    ("¿Qué tipo de retorno pones si la función no devuelve nada?",
     ["null", "undefined obligatoriamente", "void", "never"], 2,
     "`void` indica que no hay valor de retorno útil."),
  ])

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="Objetos e interfaces",
  ideas=[
    "Un objeto agrupa datos con nombre: `{ nombre: \"Ana\", edad: 25 }`. TypeScript infiere su forma, pero lo más claro es describirla con una **interface**.",
    "`interface Persona { nombre: string; edad: number }` es un contrato: todo objeto de tipo `Persona` debe tener esas propiedades con esos tipos. Faltar una o sobrar una (en un literal) es error.",
    "Propiedades opcionales con `?` (`correo?: string`) y de solo lectura con `readonly`.",
    "Las interfaces se pueden anidar y combinar con arreglos: `Producto[]`. El compilador te autocompleta las propiedades.",
    "Los tipos solo existen al compilar: en ejecución, un objeto es un objeto de JavaScript sin etiquetas.",
  ],
  code=r'''interface Persona {
  nombre: string;
  edad: number;
  correo?: string;       // opcional
}

const ana: Persona = { nombre: "Ana", edad: 25 };
const luis: Persona = { nombre: "Luis", edad: 31, correo: "luis@mail.com" };

function presentar(p: Persona): string {
  return `${p.nombre} (${p.edad})`;
}

console.log(presentar(ana));
console.log(presentar(luis), luis.correo);
// const raro: Persona = { nombre: "X" };   // ← error: falta edad
''',
  exercise="Define `interface Producto { nombre: string; precio: number; cantidad: number }` y `function totalCarrito(items: Producto[]): number` que devuelva la suma de precio × cantidad (0 si está vacío). Prueba con un carrito de ejemplo y muestra el total.",
  solution=r'''interface Producto {
  nombre: string;
  precio: number;
  cantidad: number;
}

function totalCarrito(items: Producto[]): number {
  let total = 0;
  for (const it of items) {
    total += it.precio * it.cantidad;
  }
  return total;
}

const carrito: Producto[] = [
  { nombre: "Cuaderno", precio: 10, cantidad: 2 },
  { nombre: "Lápiz", precio: 5.5, cantidad: 4 },
];
console.log("Total del carrito:", totalCarrito(carrito));
''',
  quiz=[
    ("¿Para qué sirve una interface?",
     ["Para ejecutar código más rápido", "Para describir la forma que debe tener un objeto", "Para crear objetos en memoria", "Para importar librerías"], 1,
     "Una interface es un contrato de tipos; desaparece al compilar."),
    ("¿Qué indica `correo?: string` dentro de una interface?",
     ["La propiedad es obligatoria", "La propiedad es opcional", "La propiedad es privada", "La propiedad es de solo lectura"], 1,
     "El `?` la hace opcional: su tipo es `string | undefined`."),
  ])

L(week=4, id="4.2", title="Type alias y uniones de literales",
  ideas=[
    "`type` crea un alias: `type Id = number;`. Sirve para nombrar tipos, sobre todo los más complejos.",
    "Una **unión** `A | B` dice que el valor puede ser de uno u otro tipo: `type Id = number | string;`.",
    "Un **literal** es un valor concreto como tipo: `type Estado = \"pendiente\" | \"enProceso\" | \"hecho\";`. La variable solo acepta esos tres textos. ¡Un error de ortografía se detecta al instante!",
    "Los alias de uniones de literales reemplazan a muchos `if` con textos sueltos y errores silenciosos. Con ellos, el editor te sugiere los valores posibles.",
    "Diferencia práctica: `interface` describe objetos y se puede extender; `type` además permite uniones, tuplas y literales.",
  ],
  code=r'''type Estado = "pendiente" | "enProceso" | "hecho";
type Id = number | string;

function describir(e: Estado): string {
  if (e === "pendiente") return "Aún no empieza";
  if (e === "enProceso") return "Trabajando en ello";
  return "Terminada";
}

let actual: Estado = "pendiente";
console.log(describir(actual));
actual = "hecho";
console.log(describir(actual));

const ids: Id[] = [7, "A-12"];
console.log(ids.length, "identificadores");
// actual = "hecha";   // ← error: no es uno de los tres literales
''',
  exercise="Define `type Estado = \"pendiente\" | \"enProceso\" | \"hecho\"`, la función `siguiente(e: Estado): Estado` (pendiente → enProceso → hecho; hecho se queda en hecho) y `esFinal(e: Estado): boolean`. Prueba con un par de `console.log`.",
  solution=r'''type Estado = "pendiente" | "enProceso" | "hecho";

function siguiente(e: Estado): Estado {
  if (e === "pendiente") return "enProceso";
  return "hecho";
}

function esFinal(e: Estado): boolean {
  return e === "hecho";
}

let e: Estado = "pendiente";
console.log(e, esFinal(e));
e = siguiente(e);
console.log(e, esFinal(e));
e = siguiente(e);
console.log(e, esFinal(e));
''',
  quiz=[
    ("¿Qué acepta `type Luz = \"roja\" | \"verde\"`?",
     ["Cualquier texto", "Solo los textos \"roja\" y \"verde\"", "Solo números", "Cualquier color"], 1,
     "Es una unión de literales: la variable solo puede valer uno de esos textos exactos."),
    ("¿Cuál es una diferencia real entre `type` e `interface`?",
     ["Solo `type` puede hacer uniones", "Solo `interface` existe en ejecución", "Ninguna, son idénticos", "`type` es más lento"], 0,
     "Con `type` puedes escribir uniones, tuplas y literales; `interface` está pensada para formas de objetos."),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="Estrechamiento de tipos",
  ideas=[
    "Cuando un valor puede ser de varios tipos (`number | string`), solo puedes usar lo que sirve para **todos**. Para usar algo específico hay que **estrechar** el tipo.",
    "`typeof x === \"string\"` estrecha: dentro de ese `if`, TypeScript sabe que `x` es `string`. También funcionan `instanceof` y `\"propiedad\" in objeto`.",
    "Las **uniones discriminadas** llevan una propiedad común con un literal (`tipo: \"circulo\"`). Haces `switch` sobre ella y en cada caso TypeScript sabe exactamente qué forma tiene el objeto.",
    "Si cubres todos los casos, el compilador queda tranquilo; si añades uno nuevo y olvidas manejarlo, puede avisarte (con una función que recibe `never`).",
    "El estrechamiento no cambia el programa: solo le explica al compilador lo que tú ya compruebas con un `if`.",
  ],
  code=r'''function mostrar(x: number | string): string {
  if (typeof x === "string") {
    return x.toUpperCase();     // aquí x es string
  }
  return x.toFixed(2);          // aquí x es number
}
console.log(mostrar("hola"), mostrar(3.14159));

type Figura =
  | { tipo: "cuadrado"; lado: number }
  | { tipo: "triangulo"; base: number; altura: number };

function area(f: Figura): number {
  switch (f.tipo) {
    case "cuadrado": return f.lado * f.lado;
    case "triangulo": return f.base * f.altura / 2;
  }
}
console.log(area({ tipo: "cuadrado", lado: 3 }));
console.log(area({ tipo: "triangulo", base: 4, altura: 5 }));
''',
  exercise="Define `type Forma` como unión discriminada: `{ tipo: \"circulo\"; radio: number }` o `{ tipo: \"rectangulo\"; ancho: number; alto: number }`, y escribe `area(f: Forma): number` (círculo: `Math.PI` × radio × radio). Escribe también `formatearId(id: number | string): string`: si es número, `\"ID-\"` más el número con 3 dígitos rellenos con ceros (`ID-007`); si es texto, el texto sin espacios en los extremos y en mayúsculas.",
  solution=r'''type Forma =
  | { tipo: "circulo"; radio: number }
  | { tipo: "rectangulo"; ancho: number; alto: number };

function area(f: Forma): number {
  switch (f.tipo) {
    case "circulo": return Math.PI * f.radio * f.radio;
    case "rectangulo": return f.ancho * f.alto;
  }
}

function formatearId(id: number | string): string {
  if (typeof id === "number") {
    return "ID-" + String(id).padStart(3, "0");
  }
  return id.trim().toUpperCase();
}

console.log(area({ tipo: "rectangulo", ancho: 3, alto: 4 }));
console.log(formatearId(7), formatearId("  ab-9 "));
''',
  quiz=[
    ("¿Qué hace `typeof x === \"string\"` dentro de un `if`?",
     ["Convierte x en string", "Le dice al compilador que x es string en ese bloque", "Lanza un error si no lo es", "Nada: solo funciona en JavaScript"], 1,
     "Es una guarda de tipo: dentro del bloque, `x` se estrecha a `string`."),
    ("En una unión discriminada, ¿qué es la propiedad discriminante?",
     ["Una propiedad opcional", "Una propiedad común con un valor literal distinto en cada variante", "Un método privado", "El nombre de la interface"], 1,
     "Por ejemplo `tipo: \"circulo\"` vs `tipo: \"rectangulo\"`: permite saber qué variante tienes."),
  ])

L(week=5, id="5.2", title="null y undefined bajo control",
  ideas=[
    "Con `strict` activado, `null` y `undefined` no se cuelan en cualquier tipo: un `string` es un `string`, nunca `null`. Si algo puede faltar, debe decirlo: `string | null`.",
    "Eso mata uno de los errores más famosos de la programación: usar algo que no existe. Su inventor, Tony Hoare, lo llamó su \"error del billón de dólares\".",
    "`arreglo.find(...)` devuelve `T | undefined`: puede no encontrar nada. Antes de usar el resultado debes comprobarlo.",
    "Herramientas: `if (x)`, el encadenamiento opcional `x?.nombre` (si x es null o undefined, da `undefined` sin explotar) y `??` para un valor de reserva.",
    "El operador `!` (\"confía en mí, no es null\") existe, pero desactiva la protección. Úsalo casi nunca.",
  ],
  code=r'''interface Usuario {
  id: number;
  nombre: string;
  correo?: string;
}

const usuarios: Usuario[] = [
  { id: 1, nombre: "Ana", correo: "ana@mail.com" },
  { id: 2, nombre: "Luis" },
];

const u = usuarios.find((x) => x.id === 2);   // Usuario | undefined
// console.log(u.nombre);                     // ← error: u es posiblemente undefined
if (u) {
  console.log("Encontrado:", u.nombre);
}
console.log(u?.correo ?? "sin correo");
console.log(usuarios.find((x) => x.id === 9)?.nombre ?? "no existe");
''',
  exercise="Con `interface Usuario { id: number; nombre: string; correo?: string }`, escribe `buscarNombre(usuarios: Usuario[], id: number): string` (el nombre, o `\"desconocido\"` si no existe) y `correoDe(u: Usuario): string` (su correo, o `\"sin correo\"`). Usa `find`, `?.` y `??`, sin `any` ni `!`.",
  solution=r'''interface Usuario {
  id: number;
  nombre: string;
  correo?: string;
}

function buscarNombre(usuarios: Usuario[], id: number): string {
  return usuarios.find((u) => u.id === id)?.nombre ?? "desconocido";
}

function correoDe(u: Usuario): string {
  return u.correo ?? "sin correo";
}

const lista: Usuario[] = [{ id: 1, nombre: "Ana", correo: "ana@mail.com" }, { id: 2, nombre: "Luis" }];
console.log(buscarNombre(lista, 2), correoDe(lista[1]));
console.log(buscarNombre(lista, 9));
''',
  quiz=[
    ("¿Qué devuelve `[1, 2].find((x) => x > 5)`?",
     ["0", "null", "undefined", "Lanza un error"], 2,
     "`find` devuelve `undefined` cuando nada coincide; por eso su tipo es `T | undefined`."),
    ("¿Qué hace `usuario?.nombre` si `usuario` es `undefined`?",
     ["Lanza un TypeError", "Devuelve undefined", "Devuelve una cadena vacía", "Devuelve null"], 1,
     "El encadenamiento opcional corta y da `undefined` en lugar de fallar."),
  ])

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="Enums, literales y Record",
  ideas=[
    "Un `enum` da nombre a un conjunto de constantes: `enum Prioridad { Baja = 1, Media, Alta }`. Sin valor explícito empiezan en 0 y suben de uno en uno.",
    "Con un enum puedes usar el nombre (`Prioridad.Alta`) en lugar de un número mágico. Sin embargo, muchos equipos prefieren **uniones de literales** (`\"S\" | \"M\" | \"L\"`): no generan código extra y se leen igual de bien.",
    "`Record<Clave, Valor>` describe un objeto cuyas claves son `Clave` y cuyos valores son `Valor`. Con una clave que sea una unión de literales, TypeScript exige **todas** las entradas.",
    "`switch` sobre un enum o sobre una unión de literales es una excelente forma de cubrir todos los casos.",
    "`as const` congela un valor literal a su tipo más estrecho (por ejemplo, un arreglo de textos fijos).",
  ],
  code=r'''enum Prioridad {
  Baja = 1,
  Media,
  Alta,
}

function etiqueta(p: Prioridad): string {
  switch (p) {
    case Prioridad.Baja: return "Cuando haya tiempo";
    case Prioridad.Media: return "Esta semana";
    case Prioridad.Alta: return "¡Ya!";
  }
}
console.log(Prioridad.Media, etiqueta(Prioridad.Media));

type Dia = "lun" | "mar" | "mie";
const horas: Record<Dia, number> = { lun: 2, mar: 3, mie: 1 };
let total = 0;
for (const d of Object.keys(horas) as Dia[]) {
  total += horas[d];
}
console.log("Horas de estudio:", total);
// const incompleto: Record<Dia, number> = { lun: 1 };   // ← error: faltan mar y mie
''',
  exercise="Define `type Talla = \"S\" | \"M\" | \"L\"`, un `Record<Talla, number>` llamado `precios` (S: 10, M: 12, L: 15) y `precioDe(t: Talla, cantidad: number): number`. Define también `enum Prioridad { Baja = 1, Media, Alta }` y `etiqueta(p: Prioridad): string` que devuelva `\"Baja\"`, `\"Media\"` o `\"Alta\"`.",
  solution=r'''type Talla = "S" | "M" | "L";

const precios: Record<Talla, number> = { S: 10, M: 12, L: 15 };

function precioDe(t: Talla, cantidad: number): number {
  return precios[t] * cantidad;
}

enum Prioridad {
  Baja = 1,
  Media,
  Alta,
}

function etiqueta(p: Prioridad): string {
  switch (p) {
    case Prioridad.Baja: return "Baja";
    case Prioridad.Media: return "Media";
    case Prioridad.Alta: return "Alta";
  }
}

console.log(precioDe("M", 3), etiqueta(Prioridad.Alta));
''',
  quiz=[
    ("En `enum Color { Rojo, Verde }`, ¿cuánto vale `Color.Verde`?",
     ["0", "1", "\"Verde\"", "undefined"], 1,
     "Sin valores explícitos, el primero es 0 y cada siguiente suma 1."),
    ("¿Qué exige `Record<\"a\" | \"b\", number>`?",
     ["Un objeto con cualquier clave", "Un objeto con exactamente las claves a y b, numéricas", "Un arreglo de dos números", "Solo la clave a"], 1,
     "Cuando las claves son una unión de literales, el objeto debe tener todas."),
  ])

L(week=6, id="6.2", title="Clases y modificadores de acceso",
  ideas=[
    "Una clase es un molde de objetos: `class Perro { ... }`. Se crea una instancia con `new Perro(...)`. El `constructor` la inicializa.",
    "Modificadores: `public` (por defecto), `private` (solo dentro de la clase) y `protected` (la clase y sus hijas). `readonly` impide reasignar después de construir. Atención: `private` lo revisa solo el compilador; `#campo` es privacidad real en ejecución.",
    "**Atajo de constructor**: `constructor(public readonly titular: string)` declara la propiedad y la asigna en un solo paso.",
    "Con `private` proteges el estado y obligas a pasar por métodos que validan (por ejemplo, no se puede depositar un monto negativo).",
    "`extends` crea una clase hija; `super(...)` llama al constructor del padre. Un método se puede sobrescribir en la hija.",
  ],
  code=r'''class Contador {
  private valor = 0;

  constructor(public readonly nombre: string) {}

  incrementar(): void {
    this.valor++;
  }

  actual(): number {
    return this.valor;
  }
}

const c = new Contador("clics");
c.incrementar();
c.incrementar();
console.log(c.nombre, c.actual());
// c.valor = 99;      // ← error: valor es private
// c.nombre = "otro"; // ← error: nombre es readonly
''',
  exercise="Crea `class CuentaBancaria` con `titular` público de solo lectura (en el constructor, junto al saldo inicial), un saldo `private`, `depositar(monto: number): void` (si el monto no es positivo, lanza `new Error(\"Monto inválido\")`), `retirar(monto: number): boolean` (devuelve `false` y no hace nada si no alcanza) y `saldoActual(): number`.",
  solution=r'''class CuentaBancaria {
  private saldo: number;

  constructor(public readonly titular: string, saldoInicial: number) {
    this.saldo = saldoInicial;
  }

  depositar(monto: number): void {
    if (monto <= 0) {
      throw new Error("Monto inválido");
    }
    this.saldo += monto;
  }

  retirar(monto: number): boolean {
    if (monto <= 0 || monto > this.saldo) {
      return false;
    }
    this.saldo -= monto;
    return true;
  }

  saldoActual(): number {
    return this.saldo;
  }
}

const cuenta = new CuentaBancaria("Ana", 100);
cuenta.depositar(50);
console.log(cuenta.titular, cuenta.saldoActual());
console.log(cuenta.retirar(500), cuenta.retirar(30), cuenta.saldoActual());
''',
  quiz=[
    ("¿Qué significa `private` en un miembro de una clase?",
     ["Que se puede usar desde cualquier lugar", "Que solo se usa dentro de esa clase", "Que se usa en la clase y sus hijas", "Que no se puede modificar nunca"], 1,
     "`private` limita el acceso a la propia clase; `protected` lo extiende a las hijas."),
    ("¿Qué hace `constructor(public readonly id: number)`?",
     ["Nada especial", "Declara la propiedad id, pública y de solo lectura, y la asigna", "Crea un método llamado id", "Solo funciona en interfaces"], 1,
     "Es un atajo: declara y asigna la propiedad en el mismo paso."),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="Genéricos",
  ideas=[
    "Un **genérico** es un tipo \"parámetro\": `function primero<T>(xs: T[]): T | undefined`. `T` se decide al llamar: con `[1, 2]` es `number`, con `[\"a\"]` es `string`.",
    "La gran idea: escribir una sola vez código que funciona con cualquier tipo **sin perder la revisión**. `any` también aceptaría todo, pero perderías el tipo del resultado.",
    "`Array<T>`, `Promise<T>` y `Map<K, V>` son genéricos que ya usas. También puedes hacer tus clases genéricas: `class Caja<T>`.",
    "Puedes limitar un genérico con `extends`: `<T extends { id: number }>` acepta solo tipos que tengan `id`.",
    "Normalmente TypeScript **infiere** `T` por ti; solo lo escribes a mano cuando no hay de dónde deducirlo (por ejemplo `new Pila<number>()`).",
  ],
  code=r'''function ultimo<T>(xs: T[]): T | undefined {
  return xs[xs.length - 1];
}

console.log(ultimo([1, 2, 3]));          // T = number
console.log(ultimo(["a", "b"]));         // T = string
console.log(ultimo([]));                 // undefined

class Caja<T> {
  constructor(private contenido: T) {}
  abrir(): T {
    return this.contenido;
  }
}

const caja = new Caja<string>("sorpresa");
console.log(caja.abrir().toUpperCase());

function conId<T extends { id: number }>(x: T): string {
  return "#" + x.id;
}
console.log(conId({ id: 7, nombre: "Ana" }));
''',
  exercise="Escribe `function primero<T>(xs: T[]): T | undefined` y una clase genérica `Pila<T>` con `apilar(x: T): void`, `desapilar(): T | undefined` (saca el último que entró) y `tamano(): number`.",
  solution=r'''function primero<T>(xs: T[]): T | undefined {
  return xs[0];
}

class Pila<T> {
  private items: T[] = [];

  apilar(x: T): void {
    this.items.push(x);
  }

  desapilar(): T | undefined {
    return this.items.pop();
  }

  tamano(): number {
    return this.items.length;
  }
}

const p = new Pila<number>();
p.apilar(1);
p.apilar(2);
console.log(primero([5, 6]), p.desapilar(), p.tamano());
''',
  quiz=[
    ("¿Qué es `T` en `function f<T>(x: T): T`?",
     ["Una variable de ejecución", "Un parámetro de tipo que se decide al llamar", "El tipo any", "Un tipo especial llamado T"], 1,
     "`T` es un nombre cualquiera para un tipo que TypeScript deduce según el argumento."),
    ("¿Qué ventaja tiene un genérico frente a `any`?",
     ["Es más corto", "Conserva el tipo del resultado y la revisión", "Es más rápido en ejecución", "Permite mezclar tipos"], 1,
     "Con `T` el compilador sabe que lo que sale es del mismo tipo que lo que entró."),
  ])

L(week=7, id="7.2", title="Utility types: Partial, Pick, Record y más",
  ideas=[
    "TypeScript trae **tipos utilitarios** para derivar tipos nuevos a partir de otros sin copiar y pegar. Son genéricos: `Partial<Usuario>`.",
    "`Partial<T>` vuelve todas las propiedades opcionales (ideal para \"cambios\" parciales). `Required<T>` hace lo contrario. `Readonly<T>` las vuelve de solo lectura.",
    "`Pick<T, \"a\" | \"b\">` se queda solo con esas propiedades; `Omit<T, \"a\">` las quita. `Record<K, V>` crea un diccionario.",
    "Se combinan: `Partial<Pick<Usuario, \"nombre\" | \"correo\">>`. Así tu código sigue el tipo original: si lo cambias, todo se actualiza.",
    "Con `{ ...obj, ...cambios }` copias un objeto aplicando cambios; el resultado conserva el tipo si lo declaras.",
  ],
  code=r'''interface Usuario {
  id: number;
  nombre: string;
  correo: string;
}

function actualizar(u: Usuario, cambios: Partial<Usuario>): Usuario {
  return { ...u, ...cambios };
}

type Vista = Pick<Usuario, "id" | "nombre">;
const v: Vista = { id: 1, nombre: "Ana" };

const ana: Usuario = { id: 1, nombre: "Ana", correo: "a@mail.com" };
console.log(actualizar(ana, { nombre: "Ana María" }));
console.log(v);

const edades: Record<string, number> = { Ana: 25 };
edades["Luis"] = 31;
console.log(edades);

const fija: Readonly<Usuario> = ana;
// fija.nombre = "X";   // ← error: solo lectura
console.log(fija.id);
''',
  exercise="Con `interface Usuario { id: number; nombre: string; correo: string }`, escribe `actualizar(u: Usuario, cambios: Partial<Usuario>): Usuario`, `resumen(u: Usuario): Pick<Usuario, \"id\" | \"nombre\">` y `contarPalabras(texto: string): Record<string, number>` (palabras en minúsculas separadas por espacios; `\"a b a\"` → `{ a: 2, b: 1 }`).",
  solution=r'''interface Usuario {
  id: number;
  nombre: string;
  correo: string;
}

function actualizar(u: Usuario, cambios: Partial<Usuario>): Usuario {
  return { ...u, ...cambios };
}

function resumen(u: Usuario): Pick<Usuario, "id" | "nombre"> {
  return { id: u.id, nombre: u.nombre };
}

function contarPalabras(texto: string): Record<string, number> {
  const cuenta: Record<string, number> = {};
  for (const p of texto.toLowerCase().split(/\s+/)) {
    if (p === "") continue;
    cuenta[p] = (cuenta[p] ?? 0) + 1;
  }
  return cuenta;
}

const u: Usuario = { id: 1, nombre: "Ana", correo: "a@mail.com" };
console.log(actualizar(u, { correo: "nuevo@mail.com" }), resumen(u));
console.log(contarPalabras("a b a"));
''',
  quiz=[
    ("¿Qué hace `Partial<T>`?",
     ["Quita propiedades de T", "Hace todas las propiedades de T opcionales", "Hace T de solo lectura", "Convierte T en arreglo"], 1,
     "Cada propiedad pasa a ser opcional (`?`): útil para cambios parciales."),
    ("¿Qué produce `Pick<Usuario, \"id\">`?",
     ["Un tipo con solo la propiedad id", "Un tipo sin id", "Un arreglo de ids", "Un tipo con todo menos id"], 0,
     "`Pick` elige propiedades; `Omit` hace lo opuesto."),
  ])

# ---------------------------------------------------------------- SEMANA 8
L(week=8, id="8.1", title="Tipos para datos de una API y async/await",
  ideas=[
    "Los datos que llegan de una API son JSON: un texto. `JSON.parse` devuelve `any`, o sea, **sin protección**. Tu trabajo es describir la forma esperada con una interface y asignársela: `JSON.parse(texto) as UsuarioApi[]`.",
    "Ese `as` es una promesa tuya, no una verificación: si el servidor manda otra cosa, el error aparece en ejecución. Por eso en proyectos reales se valida (con librerías o a mano) y los tipos de datos viven en un módulo aparte: `export interface UsuarioApi { ... }` y `import type { UsuarioApi } from \"./tipos\"`.",
    "Las operaciones lentas (red, disco) devuelven una **promesa**: `Promise<T>` es \"un `T` que llegará\". Una función `async` siempre devuelve una promesa.",
    "`await` pausa la función hasta que la promesa se resuelve y entrega el valor ya tipado. Solo se usa dentro de `async`.",
    "Para simular una espera: `new Promise<void>((resolver) => setTimeout(resolver, 10))`. Los errores en `await` se capturan con `try/catch`.",
  ],
  code=r'''interface UsuarioApi {
  id: number;
  name: string;
  active: boolean;
}

const RESPUESTA = '[{"id":1,"name":"Ana","active":true},{"id":2,"name":"Luis","active":false}]';

function esperar(ms: number): Promise<void> {
  return new Promise<void>((resolver) => setTimeout(resolver, ms));
}

async function obtenerUsuarios(): Promise<UsuarioApi[]> {
  await esperar(10);                       // simula la red
  return JSON.parse(RESPUESTA) as UsuarioApi[];
}

async function main(): Promise<void> {
  const usuarios = await obtenerUsuarios();
  for (const u of usuarios) {
    console.log(u.id, u.name, u.active ? "activo" : "inactivo");
  }
  try {
    JSON.parse("esto no es json");
  } catch (e) {
    console.log("JSON inválido:", e instanceof Error ? "SyntaxError" : "?");
  }
}

main();
''',
  exercise="Define `interface UsuarioApi { id: number; name: string; email: string; active: boolean }` y `async function nombresActivos(json: string): Promise<string[]>`: espera 10 ms (simula la red), convierte el JSON a `UsuarioApi[]` y devuelve solo los nombres de los usuarios activos, en el mismo orden. Llámala con un JSON de ejemplo e imprime el resultado.",
  solution=r'''interface UsuarioApi {
  id: number;
  name: string;
  email: string;
  active: boolean;
}

function esperar(ms: number): Promise<void> {
  return new Promise<void>((resolver) => setTimeout(resolver, ms));
}

async function nombresActivos(json: string): Promise<string[]> {
  await esperar(10);
  const usuarios = JSON.parse(json) as UsuarioApi[];
  return usuarios.filter((u) => u.active).map((u) => u.name);
}

const ejemplo = '[{"id":1,"name":"Ana","email":"a@x.com","active":true},{"id":2,"name":"Luis","email":"l@x.com","active":false}]';
nombresActivos(ejemplo).then((nombres) => console.log("Activos:", nombres));
''',
  quiz=[
    ("¿Qué tipo devuelve una función `async` que hace `return 5;`?",
     ["number", "Promise<number>", "void", "Promise<void>"], 1,
     "Una función `async` siempre devuelve una promesa, aunque el `return` sea un valor simple."),
    ("¿Por qué `JSON.parse(texto) as Usuario[]` no es 100 % seguro?",
     ["Porque JSON.parse es lento", "Porque `as` no comprueba nada en ejecución", "Porque Usuario[] no existe", "Porque solo funciona con async"], 1,
     "`as` solo le dice al compilador qué creer; si los datos reales difieren, fallará después, en ejecución."),
  ])

L(week=8, id="8.2", title="Un backend simulado y tipado",
  ideas=[
    "Un backend recibe **peticiones** y devuelve **respuestas**. Lo simularemos con funciones y tipos: sin red, pero con la misma estructura que un servidor real.",
    "`interface Peticion { metodo: \"GET\" | \"POST\"; ruta: string; cuerpo?: unknown }`. El cuerpo es `unknown`: viene de fuera, así que hay que comprobarlo antes de usarlo.",
    "Los códigos de estado dicen qué pasó: 200 (ok), 201 (creado), 400 (petición mala), 404 (no existe).",
    "Para validar un `unknown`: `typeof cuerpo === \"object\" && cuerpo !== null && \"titulo\" in cuerpo` y luego revisar el tipo de `titulo`. Así el compilador te deja leerlo sin `any`.",
    "El \"estado\" del servidor (la lista de tareas) vive en una variable del módulo. Las rutas se deciden con `if` o `switch` sobre `metodo` y `ruta`.",
  ],
  code=r'''interface Peticion {
  metodo: "GET" | "POST";
  ruta: string;
  cuerpo?: unknown;
}

interface Respuesta {
  estado: number;
  cuerpo: unknown;
}

const saludos: string[] = [];

function manejar(p: Peticion): Respuesta {
  if (p.metodo === "GET" && p.ruta === "/saludos") {
    return { estado: 200, cuerpo: saludos };
  }
  if (p.metodo === "POST" && p.ruta === "/saludos") {
    if (typeof p.cuerpo !== "string") {
      return { estado: 400, cuerpo: "Falta el texto" };
    }
    saludos.push(p.cuerpo);
    return { estado: 201, cuerpo: p.cuerpo };
  }
  return { estado: 404, cuerpo: "No encontrado" };
}

console.log(manejar({ metodo: "POST", ruta: "/saludos", cuerpo: "hola" }));
console.log(manejar({ metodo: "POST", ruta: "/saludos" }));
console.log(manejar({ metodo: "GET", ruta: "/saludos" }));
console.log(manejar({ metodo: "GET", ruta: "/otra" }));
''',
  exercise="Escribe un servidor de tareas con `interface Peticion` y `interface Respuesta` (como en el ejemplo) y `function manejar(p: Peticion): Respuesta`. Rutas: `GET /tareas` → `{ estado: 200, cuerpo: lista }`; `POST /tareas` con cuerpo `{ titulo: string }` → `{ estado: 201, cuerpo: { id, titulo, hecha: false } }` (ids 1, 2, 3...); si el cuerpo no es válido → `{ estado: 400, cuerpo: \"Cuerpo inválido\" }`; cualquier otra ruta → `{ estado: 404, cuerpo: \"No encontrado\" }`. Valida el cuerpo sin usar `any`.",
  solution=r'''interface Peticion {
  metodo: "GET" | "POST";
  ruta: string;
  cuerpo?: unknown;
}

interface Respuesta {
  estado: number;
  cuerpo: unknown;
}

interface Tarea {
  id: number;
  titulo: string;
  hecha: boolean;
}

const tareas: Tarea[] = [];
let siguienteId = 1;

function tituloDe(cuerpo: unknown): string | null {
  if (typeof cuerpo === "object" && cuerpo !== null && "titulo" in cuerpo) {
    const t = cuerpo.titulo;
    if (typeof t === "string" && t.trim() !== "") {
      return t;
    }
  }
  return null;
}

function manejar(p: Peticion): Respuesta {
  if (p.ruta === "/tareas" && p.metodo === "GET") {
    return { estado: 200, cuerpo: tareas };
  }
  if (p.ruta === "/tareas" && p.metodo === "POST") {
    const titulo = tituloDe(p.cuerpo);
    if (titulo === null) {
      return { estado: 400, cuerpo: "Cuerpo inválido" };
    }
    const nueva: Tarea = { id: siguienteId++, titulo, hecha: false };
    tareas.push(nueva);
    return { estado: 201, cuerpo: nueva };
  }
  return { estado: 404, cuerpo: "No encontrado" };
}

console.log(manejar({ metodo: "GET", ruta: "/tareas" }));
console.log(manejar({ metodo: "GET", ruta: "/otra" }));
''',
  quiz=[
    ("¿Por qué el cuerpo de la petición se tipa como `unknown`?",
     ["Porque es más corto", "Porque viene de fuera y hay que comprobarlo antes de usarlo", "Porque any está prohibido en JavaScript", "Porque siempre es null"], 1,
     "`unknown` te obliga a validar, que es lo correcto con datos externos."),
    ("¿Qué código de estado indica que se creó un recurso?",
     ["200", "201", "400", "404"], 1,
     "201 Created. 200 es ok genérico, 400 petición inválida y 404 no encontrado."),
  ])

L(week=8, id="8.3", title="Proyecto final: inventario tipado",
  ideas=[
    "Cierras el curso con un proyecto que junta todo: alias de uniones de literales, interfaces, clases con `private`, `Record`, `find` con `undefined` y retornos tipados.",
    "Diseña primero los **tipos** (`Categoria`, `Item`) y luego las funciones: los tipos son el plano de tu aplicación.",
    "Si un método puede no encontrar algo, devuelve `Item | undefined` y obliga a quien lo llama a comprobarlo.",
    "Para agrupar totales por categoría usa `Record<string, number>` y el patrón `(acumulado[clave] ?? 0) + valor`.",
    "Cuando termines, prueba a romper tu propio código a propósito (una categoría mal escrita, un precio como texto) y comprueba que el compilador lo detiene.",
  ],
  code=r'''type Categoria = "comida" | "ropa" | "tecnologia";

interface Item {
  nombre: string;
  precio: number;
  cantidad: number;
  categoria: Categoria;
}

class Almacen {
  private items: Item[] = [];

  agregar(item: Item): void {
    this.items.push(item);
  }

  total(): number {
    let t = 0;
    for (const it of this.items) t += it.precio * it.cantidad;
    return t;
  }
}

const a = new Almacen();
a.agregar({ nombre: "Manzana", precio: 2, cantidad: 10, categoria: "comida" });
a.agregar({ nombre: "Camisa", precio: 20, cantidad: 2, categoria: "ropa" });
console.log("Valor total:", a.total());
''',
  exercise="Proyecto: define `type Categoria = \"comida\" | \"ropa\" | \"tecnologia\"`, `interface Item { nombre: string; precio: number; cantidad: number; categoria: Categoria }` y `class Inventario` (lista `private`) con: `agregar(item: Item): void` (si ya existe un ítem con ese nombre, suma la cantidad en vez de duplicarlo), `buscar(nombre: string): Item | undefined`, `valorTotal(): number` (suma de precio × cantidad), `valorPorCategoria(): Record<string, number>` y `resumen(): string` con el formato `\"3 productos, valor 150\"` (cantidad de ítems distintos y valor total). Crea un inventario de ejemplo y muestra el resumen.",
  solution=r'''type Categoria = "comida" | "ropa" | "tecnologia";

interface Item {
  nombre: string;
  precio: number;
  cantidad: number;
  categoria: Categoria;
}

class Inventario {
  private items: Item[] = [];

  agregar(item: Item): void {
    const existente = this.buscar(item.nombre);
    if (existente) {
      existente.cantidad += item.cantidad;
    } else {
      this.items.push({ ...item });
    }
  }

  buscar(nombre: string): Item | undefined {
    return this.items.find((it) => it.nombre === nombre);
  }

  valorTotal(): number {
    let total = 0;
    for (const it of this.items) {
      total += it.precio * it.cantidad;
    }
    return total;
  }

  valorPorCategoria(): Record<string, number> {
    const acumulado: Record<string, number> = {};
    for (const it of this.items) {
      acumulado[it.categoria] = (acumulado[it.categoria] ?? 0) + it.precio * it.cantidad;
    }
    return acumulado;
  }

  resumen(): string {
    return `${this.items.length} productos, valor ${this.valorTotal()}`;
  }
}

const inv = new Inventario();
inv.agregar({ nombre: "Manzana", precio: 2, cantidad: 10, categoria: "comida" });
inv.agregar({ nombre: "Camisa", precio: 20, cantidad: 2, categoria: "ropa" });
inv.agregar({ nombre: "Audífonos", precio: 30, cantidad: 3, categoria: "tecnologia" });
inv.agregar({ nombre: "Manzana", precio: 2, cantidad: 5, categoria: "comida" });
console.log(inv.resumen());
console.log(inv.valorPorCategoria());
''',
  quiz=[
    ("¿Qué devuelve un método `buscar(...): Item | undefined` si no halla nada?",
     ["null", "Lanza un error", "undefined", "Un Item vacío"], 2,
     "Declara explícitamente que puede faltar; quien lo llama debe comprobarlo."),
    ("¿Cuál es la mejor forma de empezar un proyecto tipado?",
     ["Escribir primero las funciones y tipar después", "Definir primero los tipos de los datos", "Usar any en todo y arreglarlo al final", "Evitar las interfaces"], 1,
     "Los tipos son el plano: cuando están claros, el compilador te guía el resto."),
  ])


# ===================================================================== ENDURECIMIENTO (GUIA_EXIGENCIA)
# Misiones más exigentes (entrada por stdin, funciones con varios casos, tipos estrictos), 3 preguntas por lección.
# Cada entrada reemplaza exercise/solution (y solution_stdin) de la lección y añade su 3.ª pregunta.
_HARD = {
    "1.1": dict(
        exercise="Credencial de agente secreto. Pide con `prompt` el nombre del agente y su meta (el nombre primero). `prompt` devuelve `string | null`: usa `?? \"\"` para quedarte con un `string`, y anota las dos constantes con `: string`. Imprime exactamente cuatro líneas: `Hola, <nombre>`, `Meta: <meta>`, `<nombre> -> <meta>` (tres valores separados por comas en el mismo `console.log`) y `Letras en tu nombre: <cantidad>` (con `nombre.length`). Con `Ana` y `construir un juego` la primera línea es `Hola, Ana`. Ojo: tu programa se prueba con otros agentes, no solo con Ana.",
        solution_stdin="Ana\nconstruir un juego\n",
        solution='''const nombre: string = prompt("Nombre del agente: ") ?? "";
const meta: string = prompt("Meta secreta: ") ?? "";
console.log("Hola, " + nombre);
console.log(`Meta: ${meta}`);
console.log(nombre, "->", meta);
console.log("Letras en tu nombre:", nombre.length);
''',
        q=("¿Qué pasa con `const edad: number = prompt(\"Edad: \");`?",
           ["Funciona: prompt devuelve un number", "Error de tipos: prompt devuelve `string | null`, no `number`",
            "edad vale 0 si no hay respuesta", "Se convierte sola a número al ejecutar"], 1,
           "`prompt` entrega `string | null`. Para tener un `number` hay que convertir (`Number(...)`) y manejar el `null`."),
    ),
    "1.2": dict(
        exercise="Tienda de gadgets. Pide con `prompt` el precio de un producto y las unidades que compras (primero el precio; conviértelos con `Number` y anota cada constante con `: number`). El IVA es del 15 %: guárdalo en una constante `IVA`. Imprime exactamente cuatro líneas: `Subtotal: <precio × unidades>`, `IVA: <subtotal × IVA>`, `Total: <subtotal + IVA>` y `Cada unidad cuesta: <total ÷ unidades>` (con IVA incluido). Con `12.5` y `4` el total es `57.5`. Se prueba con otras compras.",
        solution_stdin="12.5\n4\n",
        solution='''const IVA: number = 0.15;
const precio: number = Number(prompt("Precio: ") ?? "0");
const unidades: number = Number(prompt("Unidades: ") ?? "1");

const subtotal: number = precio * unidades;
const impuesto: number = subtotal * IVA;
const total: number = subtotal + impuesto;

console.log(`Subtotal: ${subtotal}`);
console.log(`IVA: ${impuesto}`);
console.log(`Total: ${total}`);
console.log(`Cada unidad cuesta: ${total / unidades}`);
''',
        q=("¿Qué marca el compilador en `let precio = 10; precio = \"gratis\";`?",
           ["Nada: `let` admite cualquier valor", "Falta el punto y coma", "`precio` debería ser `const`",
            "Error: la inferencia fijó `number` y no se puede asignar un `string`"], 3,
           "Al escribir `let precio = 10` TypeScript infiere `number` y lo respeta en todo el programa."),
    ),
    "1.3": dict(
        exercise="Estación meteorológica. Pide con `prompt` una temperatura en grados Celsius (puede ser negativa o con decimales) y muéstrala en una sola línea como `<C> °C = <F> °F = <K> K`. Fórmulas: `F = C × 9 / 5 + 32` y `K = C + 273.15`. Con `100` imprime `100 °C = 212 °F = 373.15 K`. Si no hay respuesta (`prompt` devuelve `null`), trabaja con `\"0\"`. Anota las tres temperaturas con `: number`.",
        solution_stdin="100\n",
        solution='''const respuesta: string | null = prompt("Grados Celsius: ");
const celsius: number = Number(respuesta ?? "0");
const fahrenheit: number = celsius * 9 / 5 + 32;
const kelvin: number = celsius + 273.15;
console.log(`${celsius} °C = ${fahrenheit} °F = ${kelvin} K`);
''',
        q=("¿Qué tipo tiene `Number(prompt(\"x\") ?? \"0\")`?",
           ["number | null", "string", "string | null", "number"], 3,
           "`??` deja un `string`, y `Number(...)` siempre devuelve `number` (a veces `NaN`, que también es `number`)."),
    ),
    "2.1": dict(
        exercise="Calendario del reino. Escribe `function diasDelMes(mes: number, anio: number): number`: devuelve cuántos días tiene ese mes (1 = enero … 12 = diciembre) del año dado. Febrero tiene 29 días en años bisiestos (divisibles entre 4 y no entre 100, **o** divisibles entre 400) y 28 en los demás; abril, junio, septiembre y noviembre tienen 30; los demás, 31. Si `mes` no es un entero entre 1 y 12, devuelve `0`. Después imprime, una por línea, los días de febrero de 1900, 2000 y 2024.",
        solution='''function diasDelMes(mes: number, anio: number): number {
  switch (mes) {
    case 2: {
      const bisiesto: boolean = (anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 0;
      return bisiesto ? 29 : 28;
    }
    case 4:
    case 6:
    case 9:
    case 11:
      return 30;
    case 1:
    case 3:
    case 5:
    case 7:
    case 8:
    case 10:
    case 12:
      return 31;
    default:
      return 0;
  }
}

console.log("Febrero 1900:", diasDelMes(2, 1900));
console.log("Febrero 2000:", diasDelMes(2, 2000));
console.log("Febrero 2024:", diasDelMes(2, 2024));
''',
        q=("¿Qué imprime `switch (2) { case 1: console.log(\"a\"); case 2: console.log(\"b\"); case 3: console.log(\"c\"); break; default: console.log(\"d\"); }`?",
           ["Solo b", "b y c", "b, c y d", "Error de compilación"], 1,
           "Sin `break`, la ejecución cae al caso siguiente: entra en `case 2` e imprime b, sigue a `case 3` e imprime c, y ahí el `break` la detiene."),
    ),
    "2.2": dict(
        exercise="FizzBuzz con marcador. Lee con `prompt()` (sin texto) un número `n` (si llega `null`, usa 0) e imprime del 1 al `n`, cada uno en su línea: múltiplo de 3 → `Fizz`, de 5 → `Buzz`, de ambos → `FizzBuzz`, y si no, el número. Al final imprime una línea con el marcador: `Fizz: <a>, Buzz: <b>, FizzBuzz: <c>`, contando cuántas veces imprimiste cada palabra. Si `n` es 0, solo se imprime el marcador (`Fizz: 0, Buzz: 0, FizzBuzz: 0`). Anota los contadores con `: number`.",
        solution_stdin="15\n",
        solution='''const n: number = Number(prompt() ?? "0");
let fizz: number = 0;
let buzz: number = 0;
let fizzbuzz: number = 0;

for (let i = 1; i <= n; i++) {
  if (i % 15 === 0) {
    console.log("FizzBuzz");
    fizzbuzz++;
  } else if (i % 3 === 0) {
    console.log("Fizz");
    fizz++;
  } else if (i % 5 === 0) {
    console.log("Buzz");
    buzz++;
  } else {
    console.log(i);
  }
}
console.log(`Fizz: ${fizz}, Buzz: ${buzz}, FizzBuzz: ${fizzbuzz}`);
''',
        q=("¿Qué imprime `for (let i = 0; i < 3; i++) { setTimeout(() => console.log(i), 0); }`?",
           ["3, 3, 3", "0, 1, 2", "undefined tres veces", "0, 0, 0"], 1,
           "Con `let` cada vuelta tiene su propia `i`, así que cada callback recuerda su valor: 0, 1 y 2. Con `var` saldría 3, 3, 3."),
    ),
    "3.1": dict(
        exercise="Boletín de notas. Lee con `prompt` cuántas notas hay (`n`, al menos 1) y luego `n` notas, una por línea; guárdalas en un `number[]`. Con un bucle (sin `Math.min` ni `Math.max`) imprime exactamente: `Mínimo: <m>`, `Máximo: <M>`, `Promedio: <p>` y `Por encima del promedio: <k>` (cuántas notas son estrictamente mayores que el promedio). Las notas pueden ser negativas o repetirse.",
        solution_stdin="6\n4\n12\n2\n9\n7\n5\n",
        solution='''const n: number = Number(prompt("¿Cuántas notas? ") ?? "0");
const notas: number[] = [];
for (let i = 0; i < n; i++) {
  notas.push(Number(prompt(`Nota ${i + 1}: `) ?? "0"));
}

let min: number = notas[0];
let max: number = notas[0];
let suma: number = 0;
for (let i = 0; i < notas.length; i++) {
  if (notas[i] < min) min = notas[i];
  if (notas[i] > max) max = notas[i];
  suma += notas[i];
}
const promedio: number = suma / notas.length;

let encima: number = 0;
for (const nota of notas) {
  if (nota > promedio) encima++;
}

console.log("Mínimo:", min);
console.log("Máximo:", max);
console.log("Promedio:", promedio);
console.log("Por encima del promedio:", encima);
''',
        q=("¿Qué ocurre al compilar `const t: [string, number] = [\"Ana\", 3, 5];`?",
           ["Compila: los valores de más se ignoran", "Error: la tupla admite exactamente dos elementos", "Compila y descarta el 5",
            "Solo falla al ejecutar"], 1,
           "Una tupla fija el largo y el tipo de cada posición: un tercer elemento no cabe en `[string, number]`."),
    ),
    "3.2": dict(
        exercise="Laboratorio de números. Escribe `function esPrimo(n: number): boolean` (`true` si `n` es primo; 0, 1 y los negativos no lo son) y `function factorizar(n: number): number[]`, que devuelve los factores primos de `n` de menor a mayor, repitiendo los repetidos (`12` → `[2, 2, 3]`); para `n` menor que 2 devuelve `[]`. Luego imprime los primos del 1 al 30 y la factorización de 360.",
        solution='''function esPrimo(n: number): boolean {
  if (n < 2) return false;
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) return false;
  }
  return true;
}

function factorizar(n: number): number[] {
  const factores: number[] = [];
  let resto: number = n;
  for (let d = 2; d * d <= resto; d++) {
    while (resto % d === 0) {
      factores.push(d);
      resto = resto / d;
    }
  }
  if (resto > 1) factores.push(resto);
  return factores;
}

const primos: number[] = [];
for (let i = 1; i <= 30; i++) {
  if (esPrimo(i)) primos.push(i);
}
console.log("Primos hasta 30:", primos.join(", "));
console.log("360 =", factorizar(360).join(" x "));
''',
        q=("¿Qué hace el compilador con `function f(a: number, b: number): number { return a + b; } f(1);`?",
           ["Llama a f con b = undefined sin avisar", "Pasa b como 0", "Solo avisa al ejecutar",
            "Error: se esperaban 2 argumentos y se recibió 1"], 3,
           "En TypeScript la cantidad de argumentos se comprueba al compilar. Para que `b` sea opcional hay que escribir `b?: number`."),
    ),
    "4.1": dict(
        exercise="Tienda con descuentos. Define `interface Producto { nombre: string; precio: number; cantidad: number; descuento?: number }` (`descuento` es un porcentaje de 0 a 100 y es opcional; si falta, es 0). Escribe tres funciones tipadas: `subtotal(p: Producto): number` (precio × cantidad menos su descuento), `totalCarrito(items: Producto[]): number` (suma de los subtotales; 0 si está vacío) y `masCaro(items: Producto[]): Producto | undefined` (el de mayor **precio unitario**; el primero si empatan; `undefined` si no hay). Prueba con un carrito de ejemplo e imprime su total. Sin `any`.",
        solution='''interface Producto {
  nombre: string;
  precio: number;
  cantidad: number;
  descuento?: number;
}

function subtotal(p: Producto): number {
  const porcentaje: number = p.descuento ?? 0;
  return (p.precio * p.cantidad * (100 - porcentaje)) / 100;
}

function totalCarrito(items: Producto[]): number {
  let total: number = 0;
  for (const it of items) {
    total += subtotal(it);
  }
  return total;
}

function masCaro(items: Producto[]): Producto | undefined {
  let mejor: Producto | undefined = undefined;
  for (const it of items) {
    if (mejor === undefined || it.precio > mejor.precio) {
      mejor = it;
    }
  }
  return mejor;
}

const carrito: Producto[] = [
  { nombre: "Cuaderno", precio: 10, cantidad: 2 },
  { nombre: "Lápiz", precio: 5.5, cantidad: 4, descuento: 50 },
  { nombre: "Mochila", precio: 40, cantidad: 1, descuento: 25 },
];
console.log("Total del carrito:", totalCarrito(carrito));
console.log("Más caro:", masCaro(carrito)?.nombre);
''',
        q=("`interface Producto` no declara `color`. ¿Qué pasa con `const p: Producto = { nombre: \"x\", precio: 1, cantidad: 1, color: \"rojo\" };`?",
           ["Se acepta y color se guarda", "Error: `color` no existe en `Producto` (propiedad de más en un literal)", "Se ignora color sin avisar",
            "Solo falla al ejecutar"], 1,
           "En un objeto literal asignado a un tipo, las propiedades que el tipo no declara se rechazan: suele ser un error de ortografía."),
    ),
    "4.2": dict(
        exercise="Tablero de tareas. Define `type Estado = \"pendiente\" | \"enProceso\" | \"hecho\" | \"cancelado\"`. Escribe `siguiente(e: Estado): Estado` (pendiente → enProceso → hecho; `hecho` y `cancelado` no cambian), `esFinal(e: Estado): boolean` (`hecho` o `cancelado`), `avanzar(e: Estado, pasos: number): Estado` (aplica `siguiente` esa cantidad de veces; con pasos ≤ 0 devuelve `e`) y `contarPorEstado(lista: Estado[]): Record<Estado, number>`, que trae **los cuatro estados**, con 0 los que no aparezcan. Prueba con un par de `console.log`.",
        solution='''type Estado = "pendiente" | "enProceso" | "hecho" | "cancelado";

function siguiente(e: Estado): Estado {
  if (e === "pendiente") return "enProceso";
  if (e === "enProceso") return "hecho";
  return e;
}

function esFinal(e: Estado): boolean {
  return e === "hecho" || e === "cancelado";
}

function avanzar(e: Estado, pasos: number): Estado {
  let actual: Estado = e;
  for (let i = 0; i < pasos; i++) {
    actual = siguiente(actual);
  }
  return actual;
}

function contarPorEstado(lista: Estado[]): Record<Estado, number> {
  const cuenta: Record<Estado, number> = { pendiente: 0, enProceso: 0, hecho: 0, cancelado: 0 };
  for (const e of lista) {
    cuenta[e]++;
  }
  return cuenta;
}

console.log(avanzar("pendiente", 1), esFinal(avanzar("pendiente", 5)));
console.log(contarPorEstado(["hecho", "pendiente", "hecho"]));
''',
        q=("Con `type Dir = \"N\" | \"S\"`, ¿qué pasa con `const d: Dir = \"norte\";`?",
           ["Compila: es un string", "Se convierte en \"N\"", "d vale undefined", "Error: \"norte\" no es ni \"N\" ni \"S\""], 3,
           "Una unión de literales solo admite exactamente esos valores; el compilador atrapa el typo."),
    ),
    "5.1": dict(
        exercise="Geometría y códigos. Define `type Forma` como unión discriminada por `tipo`: `{ tipo: \"circulo\"; radio: number }`, `{ tipo: \"rectangulo\"; ancho: number; alto: number }` y `{ tipo: \"triangulo\"; base: number; altura: number }`. Escribe `area(f: Forma): number` (círculo: `Math.PI` × radio²; triángulo: base × altura ÷ 2) y `describir(f: Forma): string` con el formato `círculo de radio 2`, `rectángulo de 3x4` o `triángulo de base 5 y altura 2`. Escribe también `formatearId(id: number | string): string`: un número entero ≥ 0 da `ID-` más el número con 3 dígitos rellenos con ceros (`ID-007`); cualquier otro número (negativo o decimal) da `ID-INVALIDO`; un texto se devuelve sin espacios en los extremos y en mayúsculas, y si queda vacío da `ID-VACIO`. Usa `switch` sobre `f.tipo` y `typeof` para estrechar.",
        solution='''type Forma =
  | { tipo: "circulo"; radio: number }
  | { tipo: "rectangulo"; ancho: number; alto: number }
  | { tipo: "triangulo"; base: number; altura: number };

function area(f: Forma): number {
  switch (f.tipo) {
    case "circulo": return Math.PI * f.radio * f.radio;
    case "rectangulo": return f.ancho * f.alto;
    case "triangulo": return (f.base * f.altura) / 2;
  }
}

function describir(f: Forma): string {
  switch (f.tipo) {
    case "circulo": return `círculo de radio ${f.radio}`;
    case "rectangulo": return `rectángulo de ${f.ancho}x${f.alto}`;
    case "triangulo": return `triángulo de base ${f.base} y altura ${f.altura}`;
  }
}

function formatearId(id: number | string): string {
  if (typeof id === "number") {
    if (!Number.isInteger(id) || id < 0) return "ID-INVALIDO";
    return "ID-" + String(id).padStart(3, "0");
  }
  const limpio: string = id.trim().toUpperCase();
  return limpio === "" ? "ID-VACIO" : limpio;
}

console.log(area({ tipo: "rectangulo", ancho: 3, alto: 4 }));
console.log(describir({ tipo: "circulo", radio: 2 }));
console.log(formatearId(7), formatearId("  ab-9 "));
''',
        q=("Añades `{ tipo: \"hexagono\"; lado: number }` a `Forma`. ¿Qué pasa con un `area` que usa `switch (f.tipo)` sin ese caso y devuelve `number`?",
           ["Nada: sigue compilando", "El switch trata el nuevo caso automáticamente", "El compilador marca error: no todos los caminos devuelven un número",
            "Devuelve 0 para el hexágono"], 2,
           "Con una unión discriminada, olvidar un caso deja un camino sin `return` y `tsc` lo señala: es la red de seguridad al ampliar tipos."),
    ),
    "5.2": dict(
        exercise="Agenda de contactos. Con `interface Usuario { id: number; nombre: string; correo?: string }`, escribe `buscarNombre(usuarios: Usuario[], id: number): string` (el nombre, o `\"desconocido\"` si no existe), `correoDe(u: Usuario): string` (su correo, o `\"sin correo\"`), `dominioDe(u: Usuario): string | null` (lo que hay después de `@` en minúsculas; `null` si no tiene correo o no contiene `@`) y `nombresSinCorreo(usuarios: Usuario[]): string[]` (en el mismo orden). Usa `find`, `?.` y `??`; prohibido `any`, `as` y `!`: el compilador debe quedar contento sin trucos.",
        solution='''interface Usuario {
  id: number;
  nombre: string;
  correo?: string;
}

function buscarNombre(usuarios: Usuario[], id: number): string {
  return usuarios.find((u) => u.id === id)?.nombre ?? "desconocido";
}

function correoDe(u: Usuario): string {
  return u.correo ?? "sin correo";
}

function dominioDe(u: Usuario): string | null {
  const partes: string[] = (u.correo ?? "").split("@");
  if (partes.length < 2) return null;
  return partes[partes.length - 1].toLowerCase();
}

function nombresSinCorreo(usuarios: Usuario[]): string[] {
  return usuarios.filter((u) => u.correo === undefined).map((u) => u.nombre);
}

const lista: Usuario[] = [{ id: 1, nombre: "Ana", correo: "ana@Mail.com" }, { id: 2, nombre: "Luis" }];
console.log(buscarNombre(lista, 2), correoDe(lista[1]));
console.log(dominioDe(lista[0]), dominioDe(lista[1]), nombresSinCorreo(lista));
''',
        q=("¿Qué da `usuarios.find((u) => u.id === 9)?.nombre ?? \"-\"` si ningún usuario tiene id 9?",
           ["undefined", "Un error en ejecución", "\"-\"", "null"], 2,
           "`find` devuelve `undefined`, `?.` corta la cadena y `??` pone el valor de respaldo."),
    ),
    "6.1": dict(
        exercise="Tienda de camisetas. Define `type Talla = \"S\" | \"M\" | \"L\"`, un `Record<Talla, number>` llamado `precios` (S: 10, M: 12, L: 15) y `precioDe(t: Talla, cantidad: number): number`: precio × cantidad, con **10 % de descuento** si se compran 10 o más (calcúlalo como `precio * cantidad * 9 / 10`). Define también `enum Prioridad { Baja = 1, Media, Alta }` y tres funciones: `etiqueta(p: Prioridad): string` (`\"Baja\"`, `\"Media\"` o `\"Alta\"`), `desdeNumero(n: number): Prioridad | undefined` (1, 2 o 3 dan su prioridad; cualquier otro número, `undefined`) y `mayorPrioridad(ps: Prioridad[]): Prioridad | undefined` (la más alta; `undefined` si la lista está vacía).",
        solution='''type Talla = "S" | "M" | "L";

const precios: Record<Talla, number> = { S: 10, M: 12, L: 15 };

function precioDe(t: Talla, cantidad: number): number {
  const base: number = precios[t] * cantidad;
  return cantidad >= 10 ? (base * 9) / 10 : base;
}

enum Prioridad {
  Baja = 1,
  Media,
  Alta,
}

function etiqueta(p: Prioridad): string {
  switch (p) {
    case Prioridad.Baja: return "Baja";
    case Prioridad.Media: return "Media";
    case Prioridad.Alta: return "Alta";
  }
}

function desdeNumero(n: number): Prioridad | undefined {
  if (n === 1) return Prioridad.Baja;
  if (n === 2) return Prioridad.Media;
  if (n === 3) return Prioridad.Alta;
  return undefined;
}

function mayorPrioridad(ps: Prioridad[]): Prioridad | undefined {
  let mayor: Prioridad | undefined = undefined;
  for (const p of ps) {
    if (mayor === undefined || p > mayor) mayor = p;
  }
  return mayor;
}

console.log(precioDe("M", 3), precioDe("L", 10), etiqueta(Prioridad.Alta));
console.log(desdeNumero(2), desdeNumero(7), mayorPrioridad([Prioridad.Baja, Prioridad.Alta]));
''',
        q=("Con `enum Prioridad { Baja = 1, Media, Alta }`, ¿qué valor tiene `Prioridad.Alta`?",
           ["2", "3", "\"Alta\"", "undefined"], 1,
           "Los miembros siguientes siguen contando desde el último valor explícito: Media = 2 y Alta = 3."),
    ),
    "6.2": dict(
        exercise="Banco con historial. Crea `class CuentaBancaria` con `titular` público de solo lectura (en el constructor, junto al saldo inicial), un saldo `private` y un historial `private`. Si el saldo inicial es negativo, el constructor lanza `new Error(\"Saldo inicial inválido\")`. Métodos: `depositar(monto: number): void` (si el monto no es positivo, lanza `new Error(\"Monto inválido\")`), `retirar(monto: number): boolean` (devuelve `false` y no hace nada si el monto no es positivo o no alcanza), `transferir(destino: CuentaBancaria, monto: number): boolean` (retira de esta cuenta y deposita en `destino`; `false` si no se pudo), `saldoActual(): number` y `movimientos(): string[]`, una **copia** del historial con textos `deposito 50` y `retiro 30` (las transferencias cuentan como `retiro` en el origen y `deposito` en el destino).",
        solution='''class CuentaBancaria {
  private saldo: number;
  private historial: string[] = [];

  constructor(public readonly titular: string, saldoInicial: number) {
    if (saldoInicial < 0) {
      throw new Error("Saldo inicial inválido");
    }
    this.saldo = saldoInicial;
  }

  depositar(monto: number): void {
    if (monto <= 0) {
      throw new Error("Monto inválido");
    }
    this.saldo += monto;
    this.historial.push(`deposito ${monto}`);
  }

  retirar(monto: number): boolean {
    if (monto <= 0 || monto > this.saldo) {
      return false;
    }
    this.saldo -= monto;
    this.historial.push(`retiro ${monto}`);
    return true;
  }

  transferir(destino: CuentaBancaria, monto: number): boolean {
    if (!this.retirar(monto)) {
      return false;
    }
    destino.depositar(monto);
    return true;
  }

  saldoActual(): number {
    return this.saldo;
  }

  movimientos(): string[] {
    return [...this.historial];
  }
}

const cuenta = new CuentaBancaria("Ana", 100);
const otra = new CuentaBancaria("Luis", 0);
cuenta.depositar(50);
console.log(cuenta.transferir(otra, 70), cuenta.retirar(500));
console.log(cuenta.titular, cuenta.saldoActual(), otra.saldoActual());
console.log(cuenta.movimientos());
''',
        q=("Si `saldo` es `private` en TypeScript, ¿qué pasa con `cuenta.saldo` escrito fuera de la clase?",
           ["El compilador da error, pero en el JavaScript emitido la propiedad sigue existiendo", "Error en ejecución al leerla", "Devuelve undefined", "Compila sin avisos"], 0,
           "`private` es una regla de tipos: `tsc` la vigila, pero desaparece al compilar. Para privacidad real en ejecución existe `#saldo`."),
    ),
    "7.1": dict(
        exercise="Caja de herramientas genérica. Escribe `primero<T>(xs: T[]): T | undefined`, `ultimo<T>(xs: T[]): T | undefined`, `emparejar<A, B>(a: A[], b: B[]): [A, B][]` (parejas posición a posición, hasta el largo del arreglo más corto) y la clase genérica `Pila<T>` con `apilar(x: T): void`, `desapilar(): T | undefined` (saca el último que entró), `ver(): T | undefined` (mira el tope sin sacarlo), `estaVacia(): boolean` y `tamano(): number`. El arreglo interno de la pila debe ser `private`. Sin `any`.",
        solution='''function primero<T>(xs: T[]): T | undefined {
  return xs[0];
}

function ultimo<T>(xs: T[]): T | undefined {
  return xs[xs.length - 1];
}

function emparejar<A, B>(a: A[], b: B[]): [A, B][] {
  const parejas: [A, B][] = [];
  const largo: number = Math.min(a.length, b.length);
  for (let i = 0; i < largo; i++) {
    parejas.push([a[i], b[i]]);
  }
  return parejas;
}

class Pila<T> {
  private items: T[] = [];

  apilar(x: T): void {
    this.items.push(x);
  }

  desapilar(): T | undefined {
    return this.items.pop();
  }

  ver(): T | undefined {
    return this.items[this.items.length - 1];
  }

  estaVacia(): boolean {
    return this.items.length === 0;
  }

  tamano(): number {
    return this.items.length;
  }
}

const p = new Pila<number>();
p.apilar(1);
p.apilar(2);
console.log(primero([5, 6]), ultimo(["a", "b"]), p.ver(), p.desapilar(), p.tamano());
console.log(emparejar([1, 2, 3], ["a", "b"]));
''',
        q=("Con `function primero<T>(xs: T[]): T | undefined`, ¿qué tipo infiere TypeScript para `primero([1, 2, 3])`?",
           ["T | undefined", "any", "number", "number | undefined"], 3,
           "`T` se deduce del argumento (`number`), así que el resultado es `number | undefined`: puede faltar si el arreglo está vacío."),
    ),
    "7.2": dict(
        exercise="Perfiles de usuario. Con `interface Usuario { id: number; nombre: string; correo: string }`, escribe `actualizar(u: Usuario, cambios: Partial<Usuario>): Usuario` (devuelve un objeto **nuevo**; no modifica el original), `resumen(u: Usuario): Pick<Usuario, \"id\" | \"nombre\">`, `sinCorreo(u: Usuario): Omit<Usuario, \"correo\">`, `congelar(u: Usuario): Readonly<Usuario>` (devuelve una copia congelada con `Object.freeze`) y `contarPalabras(texto: string): Record<string, number>`: palabras en minúsculas, **ignorando signos de puntuación** (`\"Hola, hola!\"` → `{ hola: 2 }`); una palabra son letras o dígitos seguidos.",
        solution='''interface Usuario {
  id: number;
  nombre: string;
  correo: string;
}

function actualizar(u: Usuario, cambios: Partial<Usuario>): Usuario {
  return { ...u, ...cambios };
}

function resumen(u: Usuario): Pick<Usuario, "id" | "nombre"> {
  return { id: u.id, nombre: u.nombre };
}

function sinCorreo(u: Usuario): Omit<Usuario, "correo"> {
  return { id: u.id, nombre: u.nombre };
}

function congelar(u: Usuario): Readonly<Usuario> {
  return Object.freeze({ ...u });
}

function contarPalabras(texto: string): Record<string, number> {
  const cuenta: Record<string, number> = {};
  const palabras: string[] = texto.toLowerCase().match(/[\\p{L}\\p{N}]+/gu) ?? [];
  for (const p of palabras) {
    cuenta[p] = (cuenta[p] ?? 0) + 1;
  }
  return cuenta;
}

const u: Usuario = { id: 1, nombre: "Ana", correo: "a@mail.com" };
console.log(actualizar(u, { correo: "nuevo@mail.com" }), resumen(u), sinCorreo(u));
console.log(Object.isFrozen(congelar(u)), contarPalabras("Hola, hola!"));
''',
        q=("¿Qué tipo describe `Omit<Usuario, \"correo\">`?",
           ["Un Usuario sin la propiedad `correo`", "Solo la propiedad `correo`", "Un Usuario con `correo` opcional", "Un error si `correo` es obligatoria"], 0,
           "`Omit<T, K>` copia el tipo quitando las claves `K`; `Pick<T, K>` hace lo contrario: se queda solo con ellas."),
    ),
    "8.1": dict(
        exercise="Cliente de una API. Define `interface UsuarioApi { id: number; name: string; email: string; active: boolean }` y un **type guard** `function esUsuarioApi(x: unknown): x is UsuarioApi` que compruebe con `typeof` que `x` es un objeto no nulo con esas cuatro propiedades y los tipos correctos. Luego escribe `async function nombresActivos(json: string): Promise<string[]>`: espera 10 ms (simula la red), convierte el JSON, y devuelve los nombres de los usuarios activos en el mismo orden, **ignorando** los elementos que no pasen `esUsuarioApi`. Si el texto no es JSON válido o el JSON no es un arreglo, la promesa se rechaza con `new Error(\"JSON inválido\")`. Prohibido `any` y `as UsuarioApi`: la validación es tuya. Llámala con un JSON de ejemplo e imprime el resultado.",
        solution='''interface UsuarioApi {
  id: number;
  name: string;
  email: string;
  active: boolean;
}

function esUsuarioApi(x: unknown): x is UsuarioApi {
  if (typeof x !== "object" || x === null) return false;
  const o = x as Record<string, unknown>;
  return typeof o.id === "number" && typeof o.name === "string" && typeof o.email === "string" && typeof o.active === "boolean";
}

function esperar(ms: number): Promise<void> {
  return new Promise<void>((resolver) => setTimeout(resolver, ms));
}

async function nombresActivos(json: string): Promise<string[]> {
  await esperar(10);
  let datos: unknown;
  try {
    datos = JSON.parse(json);
  } catch {
    throw new Error("JSON inválido");
  }
  if (!Array.isArray(datos)) {
    throw new Error("JSON inválido");
  }
  const nombres: string[] = [];
  for (const d of datos) {
    if (esUsuarioApi(d) && d.active) {
      nombres.push(d.name);
    }
  }
  return nombres;
}

const ejemplo = '[{"id":1,"name":"Ana","email":"a@x.com","active":true},{"id":2,"name":"Luis","email":"l@x.com","active":false},{"id":"3"}]';
nombresActivos(ejemplo).then((nombres) => console.log("Activos:", nombres));
''',
        q=("¿Qué tipo devuelve `JSON.parse(texto)`?",
           ["unknown", "object", "any", "El tipo que tú escribas a la izquierda"], 2,
           "Devuelve `any`: el compilador no sabe qué hay dentro. Por eso conviene guardarlo como `unknown` y validarlo antes de usarlo."),
    ),
    "8.2": dict(
        exercise="Servidor de tareas tipado. Escribe `interface Peticion { metodo: \"GET\" | \"POST\" | \"DELETE\"; ruta: string; cuerpo?: unknown }`, `interface Respuesta { estado: number; cuerpo: unknown }` y `function manejar(p: Peticion): Respuesta`. Rutas: `GET /tareas` → `{ estado: 200, cuerpo: lista }`; `GET /tareas/<id>` → la tarea con `200`, o `{ estado: 404, cuerpo: \"No existe\" }`; `POST /tareas` con cuerpo `{ titulo: string }` (texto no vacío, sin contar espacios) → `{ estado: 201, cuerpo: { id, titulo, hecha: false } }` con ids 1, 2, 3… (una petición inválida no gasta id); cuerpo inválido → `{ estado: 400, cuerpo: \"Cuerpo inválido\" }`; `DELETE /tareas/<id>` → `{ estado: 200, cuerpo: \"Eliminada\" }` o `404 \"No existe\"` (los ids no se reutilizan). Un `<id>` que no sean solo dígitos, o cualquier otra ruta/método, → `{ estado: 404, cuerpo: \"No encontrado\" }`. Valida el cuerpo sin `any`.",
        solution='''interface Peticion {
  metodo: "GET" | "POST" | "DELETE";
  ruta: string;
  cuerpo?: unknown;
}

interface Respuesta {
  estado: number;
  cuerpo: unknown;
}

interface Tarea {
  id: number;
  titulo: string;
  hecha: boolean;
}

let tareas: Tarea[] = [];
let siguienteId: number = 1;

function tituloDe(cuerpo: unknown): string | null {
  if (typeof cuerpo === "object" && cuerpo !== null && "titulo" in cuerpo) {
    const t: unknown = cuerpo.titulo;
    if (typeof t === "string" && t.trim() !== "") {
      return t;
    }
  }
  return null;
}

function manejar(p: Peticion): Respuesta {
  if (p.ruta === "/tareas" && p.metodo === "GET") {
    return { estado: 200, cuerpo: tareas };
  }
  if (p.ruta === "/tareas" && p.metodo === "POST") {
    const titulo: string | null = tituloDe(p.cuerpo);
    if (titulo === null) {
      return { estado: 400, cuerpo: "Cuerpo inválido" };
    }
    const nueva: Tarea = { id: siguienteId++, titulo, hecha: false };
    tareas.push(nueva);
    return { estado: 201, cuerpo: nueva };
  }
  const m = /^\\/tareas\\/(\\d+)$/.exec(p.ruta);
  if (m !== null && (p.metodo === "GET" || p.metodo === "DELETE")) {
    const id: number = Number(m[1]);
    const tarea: Tarea | undefined = tareas.find((t) => t.id === id);
    if (tarea === undefined) {
      return { estado: 404, cuerpo: "No existe" };
    }
    if (p.metodo === "GET") {
      return { estado: 200, cuerpo: tarea };
    }
    tareas = tareas.filter((t) => t.id !== id);
    return { estado: 200, cuerpo: "Eliminada" };
  }
  return { estado: 404, cuerpo: "No encontrado" };
}

console.log(manejar({ metodo: "GET", ruta: "/tareas" }));
console.log(manejar({ metodo: "GET", ruta: "/otra" }));
''',
        q=("¿Por qué `cuerpo?: unknown` es mejor que `cuerpo?: any` en una petición?",
           ["Porque ocupa menos memoria", "Porque obliga a comprobar la forma del dato antes de usarlo", "Porque unknown solo acepta objetos", "No hay ninguna diferencia"], 1,
           "`any` apaga la vigilancia; `unknown` la mantiene: no puedes leer `cuerpo.titulo` hasta estrecharlo con comprobaciones."),
    ),
    "8.3": dict(
        exercise="Proyecto: bodega tipada. Define `type Categoria = \"comida\" | \"ropa\" | \"tecnologia\"`, `interface Item { nombre: string; precio: number; cantidad: number; categoria: Categoria }` y `class Inventario` (lista `private`) con: `agregar(item: Item): void` (si ya existe un ítem con ese nombre, suma la cantidad en vez de duplicarlo; si el precio es negativo o la cantidad no es mayor que 0, lanza `new Error(\"Item inválido\")`), `buscar(nombre: string): Item | undefined`, `quitar(nombre: string, cantidad: number): boolean` (resta unidades; `false` si no existe, la cantidad no es positiva o sobrepasa lo que hay; si queda en 0 el ítem desaparece), `bajoStock(minimo: number): string[]` (nombres con cantidad **menor** que `minimo`, en orden alfabético), `valorTotal(): number` (suma de precio × cantidad), `valorPorCategoria(): Partial<Record<Categoria, number>>` (solo las categorías presentes) y `resumen(): string` con el formato `3 productos, valor 150` (ítems distintos y valor total; con 1 solo ítem sigue diciendo `1 productos`). Crea un inventario de ejemplo y muestra el resumen.",
        solution='''type Categoria = "comida" | "ropa" | "tecnologia";

interface Item {
  nombre: string;
  precio: number;
  cantidad: number;
  categoria: Categoria;
}

class Inventario {
  private items: Item[] = [];

  agregar(item: Item): void {
    if (item.precio < 0 || !(item.cantidad > 0)) {
      throw new Error("Item inválido");
    }
    const existente: Item | undefined = this.buscar(item.nombre);
    if (existente) {
      existente.cantidad += item.cantidad;
    } else {
      this.items.push({ ...item });
    }
  }

  buscar(nombre: string): Item | undefined {
    return this.items.find((it) => it.nombre === nombre);
  }

  quitar(nombre: string, cantidad: number): boolean {
    const it: Item | undefined = this.buscar(nombre);
    if (it === undefined || !(cantidad > 0) || cantidad > it.cantidad) {
      return false;
    }
    it.cantidad -= cantidad;
    if (it.cantidad === 0) {
      this.items = this.items.filter((x) => x !== it);
    }
    return true;
  }

  bajoStock(minimo: number): string[] {
    return this.items
      .filter((it) => it.cantidad < minimo)
      .map((it) => it.nombre)
      .sort();
  }

  valorTotal(): number {
    let total: number = 0;
    for (const it of this.items) {
      total += it.precio * it.cantidad;
    }
    return total;
  }

  valorPorCategoria(): Partial<Record<Categoria, number>> {
    const acumulado: Partial<Record<Categoria, number>> = {};
    for (const it of this.items) {
      acumulado[it.categoria] = (acumulado[it.categoria] ?? 0) + it.precio * it.cantidad;
    }
    return acumulado;
  }

  resumen(): string {
    return `${this.items.length} productos, valor ${this.valorTotal()}`;
  }
}

const inv = new Inventario();
inv.agregar({ nombre: "Manzana", precio: 2, cantidad: 10, categoria: "comida" });
inv.agregar({ nombre: "Camisa", precio: 20, cantidad: 2, categoria: "ropa" });
inv.agregar({ nombre: "Audífonos", precio: 30, cantidad: 3, categoria: "tecnologia" });
inv.agregar({ nombre: "Manzana", precio: 2, cantidad: 5, categoria: "comida" });
console.log(inv.resumen());
console.log(inv.valorPorCategoria(), inv.bajoStock(4));
''',
        q=("Con `type Categoria = \"comida\" | \"ropa\"`, ¿qué exige `const t: Record<Categoria, number> = { comida: 1 };`?",
           ["Nada: basta una clave", "Error: falta la clave `ropa`", "Se rellena `ropa` con 0", "Error: Record solo funciona con enum"], 1,
           "`Record<Categoria, number>` pide **todas** las claves de la unión; para claves opcionales se usa `Partial<Record<...>>`."),
    ),
}


def _aplicar_endurecimiento():
    for l in LESSONS:
        h = _HARD.get(l["id"])
        if not h:
            continue
        l["exercise"] = h["exercise"]
        l["solution"] = h["solution"]
        l["solution_stdin"] = h.get("solution_stdin", "")
        if len(l["quiz"]) < 3:
            l["quiz"] = list(l["quiz"]) + [h["q"]]


_aplicar_endurecimiento()
