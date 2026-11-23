# -*- coding: utf-8 -*-
# Fuente única del curso de JavaScript. Cada lección: teoría, código de ejemplo, ejercicio, solución y quiz.
# `stdin` alimenta a prompt() (solo para generar la salida de ejemplo). Las salidas se generan con
#   python tools/generar_salidas.py javascript

WEEKS = [
    (1, "Primeros pasos", "Tu primer programa, variables, tipos y entrada con prompt()."),
    (2, "Control de flujo", "Tomar decisiones y repetir tareas con if, switch y bucles."),
    (3, "Arreglos y funciones", "Guardar varios datos y dividir el código en funciones reutilizables."),
    (4, "Texto y métodos de arreglos", "Dominar strings y las herramientas estrella: map, filter y reduce."),
    (5, "Objetos y JSON", "Objetos literales y JSON, el idioma en que hablan frontend y backend."),
    (6, "Clases", "Clases, encapsulamiento, herencia y polimorfismo."),
    (7, "Errores y asincronía", "Manejar errores y trabajar con promesas y async/await."),
    (8, "JavaScript moderno y proyecto", "Map, Set, operadores modernos, tu primer backend simulado y un proyecto final."),
]

LESSONS = []


def L(**kw):
    LESSONS.append(kw)


# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Hola, mundo",
  ideas=[
    "JavaScript nació para dar vida a las páginas web y hoy también corre en servidores gracias a **Node.js**. Es el único lenguaje que entienden todos los navegadores.",
    "`console.log(...)` imprime en la consola. Si le pasas varios valores separados por comas, los muestra separados por un espacio.",
    "Los textos (strings) van entre comillas dobles `\"...\"` o simples `'...'`. Los números se escriben tal cual.",
    "El `;` al final de cada instrucción es opcional, pero es buena costumbre ponerlo.",
    "JavaScript es **interpretado**: no hay paso de compilación; el motor lee y ejecuta tu código directamente.",
    "Para que tu programa **pregunte** algo usa `const nombre = prompt(\"¿Cómo te llamas? \");`: guarda lo que escriba la persona. Un texto sabe cuántos caracteres tiene con `nombre.length`. Lo verás a fondo en la lección 1.3.",
  ],
  code=r'''console.log("¡Hola, mundo!");
console.log("Estoy aprendiendo", "JavaScript.");
console.log(2 + 3);
console.log("2 + 3 =", 2 + 3);

const visitante = prompt("¿Cómo te llamas? ");
console.log("Mucho gusto,", visitante, "-", visitante.length, "letras");
''',
  stdin="Ana\n",
  exercise="Credencial de agente secreto. Pide con `prompt` el nombre del agente y su meta (el nombre primero). Imprime exactamente cuatro líneas: `Hola, <nombre>`, `Meta: <meta>`, `<nombre> -> <meta>` (pasa tres valores separados por comas al mismo `console.log`) y `Letras en tu nombre: <cantidad>` (usa `nombre.length`). Con `Ana` y `construir un juego` la primera línea es `Hola, Ana`. Ojo: tu programa se prueba con otros agentes, no solo con Ana.",
  solution=r'''const nombre = prompt("Nombre del agente: ");
const meta = prompt("Meta secreta: ");
console.log("Hola, " + nombre);
console.log(`Meta: ${meta}`);
console.log(nombre, "->", meta);
console.log("Letras en tu nombre:", nombre.length);
''',
  solution_stdin="Ana\nconstruir un juego\n",
  quiz=[
    ("¿Qué hace `console.log(\"Hola\")`?",
     ["Muestra una ventana emergente", "Imprime Hola en la consola", "Guarda Hola en un archivo", "Crea una variable llamada Hola"], 1,
     "`console.log` escribe en la consola: la del navegador (F12) o la terminal cuando usas Node.js."),
    ("¿Qué imprime `console.log(\"Hola\", \"mundo\")`?",
     ["Holamundo", "Hola,mundo", "Hola mundo", "Un error"], 2,
     "Con varios valores separados por comas, `console.log` los une con un espacio."),
    ("¿Qué pasa al ejecutar `console.log(\"Hola)`?",
     ["Imprime Hola)", "SyntaxError: la comilla nunca se cierra", "Imprime una línea vacía", "Imprime undefined"], 1,
     "Una comilla sin pareja deja el texto abierto: el motor se queja con un `SyntaxError` antes de ejecutar nada."),
  ])

L(week=1, id="1.2", title="Variables y tipos de datos",
  ideas=[
    "Declara con `const` lo que no vas a reasignar y con `let` lo que sí cambiará. Evita `var`: es la forma antigua y tiene reglas confusas.",
    "Tipos básicos: `number` (enteros y decimales son el mismo tipo), `string`, `boolean` (`true`/`false`), `undefined` (sin valor) y `null` (vacío a propósito).",
    "`typeof valor` te dice el tipo como texto: `typeof 42` da `\"number\"`.",
    "Las **plantillas** usan comillas invertidas (la tecla del acento grave) y `${expresión}` para meter valores dentro del texto.",
    "Además de suma, resta, multiplicación y división tienes el residuo `%` y la potencia (dos asteriscos, mira el ejemplo). Ojo: `7 / 2` da `3.5`, no `3` como en Java.",
    "Para leer números: `const precio = Number(prompt(\"Precio: \"));`. Lo que devuelve `prompt` siempre es texto, y `Number(...)` lo convierte (lo verás a fondo en 1.3).",
  ],
  code=r'''const nombre = "Ana";
let edad = 25;
const altura = 1.75;
let estudiante = true;
let mascota;            // sin valor: undefined

console.log(`${nombre} tiene ${edad} años y mide ${altura} m`);
edad = edad + 1;
console.log("El próximo año tendrá", edad);
console.log(typeof nombre, typeof edad, typeof estudiante, typeof mascota);
console.log("7 / 2 =", 7 / 2);
console.log("7 % 2 =", 7 % 2);
console.log("2 ** 10 =", 2 ** 10);
console.log("0.1 + 0.2 =", 0.1 + 0.2);
''',
  exercise="Tienda de gadgets. Pide con `prompt` el precio de un producto y las unidades que compras (primero el precio; conviértelos con `Number`). El IVA es del 15 %: guárdalo en una constante `IVA`. Imprime exactamente cuatro líneas: `Subtotal: <precio × unidades>`, `IVA: <subtotal × IVA>`, `Total: <subtotal + IVA>` y `Cada unidad cuesta: <total ÷ unidades>` (con IVA incluido). Con `12.5` y `4` el total es `57.5`. Se prueba con otras compras.",
  solution=r'''const IVA = 0.15;
const precio = Number(prompt("Precio: "));
const unidades = Number(prompt("Unidades: "));

const subtotal = precio * unidades;
const impuesto = subtotal * IVA;
const total = subtotal + impuesto;

console.log(`Subtotal: ${subtotal}`);
console.log(`IVA: ${impuesto}`);
console.log(`Total: ${total}`);
console.log(`Cada unidad cuesta: ${total / unidades}`);
''',
  solution_stdin="12.5\n4\n",
  quiz=[
    ("¿Qué pasa al ejecutar `const x = 5; x = 6;`?",
     ["x pasa a valer 6", "x sigue valiendo 5 en silencio", "Error: no se puede reasignar una constante", "x vale 11"], 2,
     "Una `const` no se puede reasignar: JavaScript lanza `TypeError: Assignment to constant variable`. Si debe cambiar, usa `let`."),
    ("¿Qué devuelve `typeof 3.14`?",
     ["\"float\"", "\"double\"", "\"decimal\"", "\"number\""], 3,
     "En JavaScript enteros y decimales comparten el mismo tipo: `number`."),
    ("¿Qué imprime `console.log(0.1 + 0.2 === 0.3)`?",
     ["true", "false", "Error", "NaN"], 1,
     "Los decimales se guardan en binario y `0.1 + 0.2` da `0.30000000000000004`, así que la comparación es `false`."),
  ])

L(week=1, id="1.3", title="Entrada con prompt y conversión",
  ideas=[
    "`prompt(\"pregunta\")` pide un dato y lo devuelve **siempre como texto** (string). Si no hay respuesta devuelve `null`.",
    "En el navegador `prompt` abre una ventanita. Aquí lee cada línea del cuadro *Entrada del programa*.",
    "Para hacer cuentas convierte el texto: `Number(\"42\")` da `42`; también existen `parseInt` (enteros) y `parseFloat` (decimales).",
    "Cuidado con `+`: con textos **concatena**. `\"5\" + 3` da `\"53\"`, en cambio `Number(\"5\") + 3` da `8`.",
    "Si el texto no es un número, `Number` devuelve `NaN` (*Not a Number*). Compruébalo con `Number.isNaN(valor)`.",
  ],
  code=r'''const nombre = prompt("¿Cómo te llamas? ");
const edadTexto = prompt("¿Cuántos años tienes? ");
const edad = Number(edadTexto);

console.log(`Hola, ${nombre}.`);
console.log("Texto + 5:", edadTexto + 5);
console.log("Número + 5:", edad + 5);
console.log(`En 10 años tendrás ${edad + 10}.`);
console.log("Number('hola') da", Number("hola"));
''',
  stdin="Ana\n20\n",
  exercise="Estación meteorológica. Pide con `prompt` una temperatura en grados Celsius (puede ser negativa o con decimales) y muéstrala en una sola línea como `<C> °C = <F> °F = <K> K`. Fórmulas: `F = C × 9 / 5 + 32` y `K = C + 273.15`. Con `100` imprime `100 °C = 212 °F = 373.15 K`.",
  solution=r'''const celsius = Number(prompt("Grados Celsius: "));
const fahrenheit = celsius * 9 / 5 + 32;
const kelvin = celsius + 273.15;
console.log(`${celsius} °C = ${fahrenheit} °F = ${kelvin} K`);
''',
  solution_stdin="100\n",
  quiz=[
    ("¿Qué tipo de dato devuelve `prompt` cuando escribes 25?",
     ["number", "string", "boolean", "Depende de lo que escribas"], 1,
     "`prompt` siempre devuelve texto (o `null`). Para hacer cuentas, conviértelo con `Number`."),
    ("¿Cuánto vale `\"5\" + 3`?",
     ["8", "\"53\"", "NaN", "Error"], 1,
     "Si uno de los dos es texto, `+` concatena: el resultado es el texto `\"53\"`."),
    ("¿Qué imprime `console.log(Number(\"12abc\"), Number(\"\"))`?",
     ["12 0", "NaN NaN", "NaN 0", "12 NaN"], 2,
     "Un texto con letras no es un número válido: da `NaN`. El texto vacío, curiosamente, se convierte en `0`."),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="Condicionales: if, else y switch",
  ideas=[
    "`if (condición) { ... } else if (otra) { ... } else { ... }` ejecuta solo el primer bloque cuya condición sea verdadera.",
    "Compara siempre con `===` y `!==` (igualdad estricta). `==` convierte tipos y da sorpresas: `5 == \"5\"` es `true`.",
    "Combina condiciones con `&&` (y), `||` (o) y `!` (no).",
    "El **ternario** `condición ? siVerdad : siFalso` elige un valor en una sola línea.",
    "Valores *falsy*: `false`, `0`, `\"\"`, `null`, `undefined` y `NaN`. Todo lo demás cuenta como verdadero en un `if`.",
  ],
  code=r'''const nota = 8.5;

if (nota >= 9) {
  console.log("Sobresaliente");
} else if (nota >= 7) {
  console.log("Aprobado");
} else {
  console.log("Reprobado");
}

const edad = 17;
const mensaje = edad >= 18 ? "Puede votar" : "Aún no puede votar";
console.log(mensaje);

console.log("5 == '5' :", 5 == "5");
console.log("5 === '5':", 5 === "5");

const dia = 3;
switch (dia) {
  case 1: console.log("Lunes"); break;
  case 2: console.log("Martes"); break;
  case 3: console.log("Miércoles"); break;
  default: console.log("Otro día");
}

const usuario = "";
if (!usuario) console.log('El usuario está vacío ("" es falsy)');
''',
  exercise="Calendario del reino. Escribe `function diasDelMes(mes, anio)`: devuelve cuántos días tiene ese mes (1 = enero … 12 = diciembre) del año dado. Febrero tiene 29 días en años bisiestos (divisibles entre 4 y no entre 100, **o** divisibles entre 400) y 28 en los demás; abril, junio, septiembre y noviembre tienen 30; los demás, 31. Si `mes` no es un entero entre 1 y 12, devuelve `0`. Después imprime, una por línea, los días de febrero de 1900, 2000 y 2024.",
  solution=r'''function diasDelMes(mes, anio) {
  switch (mes) {
    case 2: {
      const bisiesto = (anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 0;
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
  quiz=[
    ("¿Qué devuelve `5 === \"5\"`?",
     ["true", "false", "Error", "undefined"], 1,
     "`===` compara valor **y** tipo: un número nunca es igual a un texto."),
    ("¿Cuál de estos valores es *falsy*?",
     ["\"0\"", "[]", "0", "\"false\""], 2,
     "El número `0` es falsy. Los textos no vacíos (incluso `\"0\"` y `\"false\"`) y los arreglos (incluso vacíos) son verdaderos."),
    ("¿Qué falla en `if (x = 5) { console.log(\"cinco\"); }`?",
     ["Nada: compara x con 5", "Asigna 5 a x en vez de comparar, y la condición siempre es verdadera", "Es un error de sintaxis", "Compara tipos y valores a la vez"], 1,
     "Un solo `=` asigna. El resultado (5) es *truthy*, así que el `if` siempre entra. Para comparar usa `===`."),
  ])

L(week=2, id="2.2", title="Bucles: for, while y do-while",
  ideas=[
    "`for (let i = 1; i <= 5; i++) { ... }` repite un número conocido de veces: inicio, condición y paso.",
    "`while (condición) { ... }` repite mientras la condición sea verdadera. Asegúrate de que algo la haga falsa, o será infinito.",
    "`do { ... } while (condición);` se ejecuta al menos una vez.",
    "`break` sale del bucle; `continue` salta a la siguiente vuelta.",
    "Atajos: `i++` suma 1, `i--` resta 1, `suma += n` es `suma = suma + n`.",
  ],
  code=r'''for (let i = 1; i <= 5; i++) {
  console.log("Vuelta", i);
}

let cuenta = 3;
while (cuenta > 0) {
  console.log("Despegue en", cuenta);
  cuenta--;
}
console.log("¡Despegue!");

let suma = 0;
for (let n = 1; n <= 100; n++) {
  if (n % 2 !== 0) continue;   // salta los impares
  suma += n;
}
console.log("Suma de pares del 1 al 100:", suma);

let intento = 0;
do {
  intento++;
} while (intento * intento < 50);
console.log("Primer número cuyo cuadrado pasa de 50:", intento);
''',
  exercise="FizzBuzz con marcador. Lee con `prompt()` (sin texto) un número `n` e imprime del 1 al `n`, cada uno en su línea: múltiplo de 3 → `Fizz`, de 5 → `Buzz`, de ambos → `FizzBuzz`, y si no, el número. Al final imprime una línea con el marcador: `Fizz: <a>, Buzz: <b>, FizzBuzz: <c>`, contando cuántas veces imprimiste cada palabra. Si `n` es 0, solo se imprime el marcador (`Fizz: 0, Buzz: 0, FizzBuzz: 0`).",
  solution=r'''const n = Number(prompt());
let fizz = 0;
let buzz = 0;
let fizzbuzz = 0;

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
  solution_stdin="15\n",
  quiz=[
    ("¿Cuántas veces se ejecuta `for (let i = 0; i < 3; i++)`?",
     ["2", "3", "4", "Infinitas"], 1,
     "Con `i` = 0, 1 y 2 la condición se cumple; con 3 ya no. Tres vueltas."),
    ("¿Qué hace `continue` dentro de un bucle?",
     ["Termina el bucle", "Salta a la siguiente vuelta", "Reinicia el bucle desde cero", "Pausa el programa"], 1,
     "`continue` ignora el resto de esa vuelta y sigue con la siguiente. `break` es el que termina el bucle."),
    ("¿Cuántas veces imprime `for (let i = 10; i > 0; i -= 3) console.log(i);`?",
     ["3", "4", "10", "Infinitas"], 1,
     "`i` vale 10, 7, 4 y 1; después baja a -2 y la condición falla. Son 4 vueltas."),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="Arreglos",
  ideas=[
    "Un arreglo guarda una lista ordenada: `const frutas = [\"manzana\", \"pera\"]`. El primer elemento es `frutas[0]`.",
    "`length` da el tamaño; el último elemento es `arr[arr.length - 1]` (o `arr.at(-1)`).",
    "`push` añade al final y `pop` quita del final; `unshift` y `shift` hacen lo mismo al inicio.",
    "Recorre con `for (const x of arr)` cuando solo necesitas los valores, o con el `for` clásico si necesitas el índice.",
    "`includes` dice si un valor está y `indexOf` en qué posición (o `-1`). Un arreglo `const` sí se puede modificar; lo que no se puede es reasignarlo.",
  ],
  code=r'''const frutas = ["manzana", "pera", "uva"];
console.log(frutas[0], "y", frutas[frutas.length - 1]);

frutas.push("mango");
console.log(frutas, "→", frutas.length, "frutas");

const ultima = frutas.pop();
console.log("Saqué:", ultima);

for (const f of frutas) {
  console.log("-", f);
}

console.log("¿Hay pera?", frutas.includes("pera"));
console.log("Posición de uva:", frutas.indexOf("uva"));
console.log("Fuera de rango:", frutas[10]);
''',
  exercise="Boletín de notas. Lee con `prompt` cuántas notas hay (`n`, al menos 1) y luego `n` notas, una por línea; guárdalas en un arreglo. Con un bucle (sin `Math.min` ni `Math.max`) imprime exactamente: `Mínimo: <m>`, `Máximo: <M>`, `Promedio: <p>` y `Por encima del promedio: <k>` (cuántas notas son estrictamente mayores que el promedio). Las notas pueden ser negativas o repetirse.",
  solution=r'''const n = Number(prompt("¿Cuántas notas? "));
const notas = [];
for (let i = 0; i < n; i++) {
  notas.push(Number(prompt(`Nota ${i + 1}: `)));
}

let min = notas[0];
let max = notas[0];
let suma = 0;
for (let i = 0; i < notas.length; i++) {
  if (notas[i] < min) min = notas[i];
  if (notas[i] > max) max = notas[i];
  suma += notas[i];
}
const promedio = suma / notas.length;

let encima = 0;
for (const nota of notas) {
  if (nota > promedio) encima++;
}

console.log("Mínimo:", min);
console.log("Máximo:", max);
console.log("Promedio:", promedio);
console.log("Por encima del promedio:", encima);
''',
  solution_stdin="6\n4\n12\n2\n9\n7\n5\n",
  quiz=[
    ("¿Cuál es el índice del primer elemento de un arreglo?",
     ["1", "0", "-1", "Depende del arreglo"], 1,
     "Los índices empiezan en 0. El último es `length - 1`."),
    ("¿Qué pasa con `const a = [1]; a.push(2);`?",
     ["Error: a es constante", "Funciona: a queda [1, 2]", "a queda [2]", "push no existe"], 1,
     "`const` impide reasignar la variable (`a = ...`), pero el arreglo por dentro sí se puede modificar."),
    ("¿Qué imprime `console.log([1, 2, 3].length, [1, 2, 3][3])`?",
     ["3 3", "3 undefined", "2 3", "3 Error"], 1,
     "El arreglo tiene 3 elementos, con índices 0, 1 y 2. El índice 3 no existe y da `undefined`, sin error."),
  ])

L(week=3, id="3.2", title="Funciones",
  ideas=[
    "Una función agrupa código reutilizable: `function sumar(a, b) { return a + b; }`. Se llama con `sumar(2, 3)`.",
    "`return` devuelve un valor y termina la función. Sin `return`, la función devuelve `undefined`.",
    "Los parámetros pueden tener valor por defecto: `function saludar(nombre, saludo = \"Hola\")`.",
    "Funciones flecha: `const doble = (n) => n * 2;`. Si el cuerpo tiene llaves, necesitas `return`.",
    "Las funciones son valores: puedes guardarlas en variables y pasarlas a otras funciones.",
  ],
  code=r'''function saludar(nombre, saludo = "Hola") {
  return `${saludo}, ${nombre}!`;
}

const cuadrado = (n) => n * n;

const areaCirculo = (r) => {
  const area = Math.PI * r ** 2;
  return area.toFixed(2);
};

console.log(saludar("Ana"));
console.log(saludar("Luis", "Buenos días"));
console.log("5² =", cuadrado(5));
console.log("Área con radio 3:", areaCirculo(3));

function aplicar(fn, valor) {
  return fn(valor);
}
console.log("Una función recibe otra:", aplicar(cuadrado, 7));
''',
  exercise="Laboratorio de números. Escribe `function esPrimo(n)` (`true` si `n` es primo; 0, 1 y los negativos no lo son) y `function factorizar(n)`, que devuelve el arreglo de factores primos de `n` de menor a mayor, repitiendo los repetidos (`12` → `[2, 2, 3]`); para `n` menor que 2 devuelve `[]`. Luego imprime los primos del 1 al 30 y la factorización de 360.",
  solution=r'''function esPrimo(n) {
  if (n < 2) return false;
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) return false;
  }
  return true;
}

function factorizar(n) {
  const factores = [];
  let resto = n;
  for (let d = 2; d * d <= resto; d++) {
    while (resto % d === 0) {
      factores.push(d);
      resto = resto / d;
    }
  }
  if (resto > 1) factores.push(resto);
  return factores;
}

const primos = [];
for (let i = 1; i <= 30; i++) {
  if (esPrimo(i)) primos.push(i);
}
console.log("Primos hasta 30:", primos.join(", "));
console.log("360 =", factorizar(360).join(" x "));
''',
  quiz=[
    ("¿Qué devuelve una función que no tiene `return`?",
     ["0", "null", "undefined", "Un error"], 2,
     "Sin `return`, el resultado de llamarla es `undefined`."),
    ("Si `const sumar = (a, b) => a + b;`, ¿cuánto da `sumar(2, 3)`?",
     ["\"23\"", "5", "undefined", "Error"], 1,
     "Una flecha sin llaves devuelve automáticamente su expresión: `2 + 3`."),
    ("¿Qué imprime `function f(a, b = 2) { return a * b; } console.log(f(5), f(5, 3));`?",
     ["10 15", "5 15", "NaN 15", "10 10"], 0,
     "Si no pasas `b`, usa su valor por defecto (2): `f(5)` es 10. Con `f(5, 3)` el 3 gana: 15."),
  ])

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="Strings",
  ideas=[
    "Los strings son **inmutables**: sus métodos devuelven un texto nuevo y el original no cambia.",
    "Básicos: `length`, `toUpperCase()`, `toLowerCase()`, `trim()` (quita espacios de los extremos).",
    "Buscar: `includes`, `startsWith`, `endsWith`, `indexOf`. Recortar: `slice(inicio, fin)`; `at(-1)` da el último carácter.",
    "`split(\" \")` convierte un texto en arreglo y `join(\"-\")` hace lo contrario.",
    "`replaceAll(\"a\", \"4\")` reemplaza todas las apariciones; `padStart(3, \"0\")` rellena por la izquierda.",
    "Con una **expresión regular** puedes limpiar de golpe: `texto.replace(/[^a-z0-9]/g, \"\")` borra todo lo que no sea letra minúscula o dígito, y `texto.normalize(\"NFD\")` separa cada letra de su tilde para poder borrarla. `split(/\\s+/)` corta por cualquier cantidad de espacios.",
  ],
  code=r'''const frase = "  JavaScript está en todas partes  ";
const limpia = frase.trim();

console.log(`[${limpia}]`, "→", limpia.length, "caracteres");
console.log(limpia.toUpperCase());
console.log(limpia.slice(0, 10));
console.log(limpia.includes("todas"));
console.log(limpia.split(" "));
console.log(limpia.replaceAll("a", "4"));
console.log("Última letra:", limpia.at(-1));

const partes = ["front", "back", "end"];
console.log(partes.join("-"));
console.log("7".padStart(3, "0"));
console.log("ana".split("").reverse().join(""));
''',
  exercise="Laboratorio de textos. (1) `function esPalindromo(texto)`: `true` si el texto se lee igual al derecho y al revés contando solo letras y dígitos, sin distinguir mayúsculas ni tildes (`\"¡Acaso hubo búhos acá!\"` sí lo es; `\"JavaScript\"` no; un texto sin letras ni dígitos también cuenta como palíndromo). (2) `function capitalizar(frase)`: pone en mayúscula la primera letra de cada palabra y en minúscula el resto, deja un solo espacio entre palabras y ninguno en los extremos (`\"  hOLA   mundo \"` → `\"Hola Mundo\"`; una frase vacía da `\"\"`).",
  solution=r'''function esPalindromo(texto) {
  const limpio = texto.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");
  const alReves = limpio.split("").reverse().join("");
  return limpio === alReves;
}

function capitalizar(frase) {
  return frase
    .trim()
    .split(/\s+/)
    .map((palabra) => palabra.charAt(0).toUpperCase() + palabra.slice(1).toLowerCase())
    .join(" ");
}

console.log(esPalindromo("Anita lava la tina"));
console.log(esPalindromo("JavaScript"));
console.log(capitalizar("  hOLA   mundo "));
''',
  quiz=[
    ("¿Qué devuelve `\"hola\".toUpperCase()`?",
     ["\"Hola\"", "\"HOLA\"", "\"hola\"", "undefined"], 1,
     "`toUpperCase` devuelve todo el texto en mayúsculas."),
    ("Después de `let s = \"gato\"; s.toUpperCase();`, ¿cuánto vale `s`?",
     ["\"GATO\"", "\"gato\"", "\"Gato\"", "undefined"], 1,
     "Los strings son inmutables: el método devuelve un texto nuevo que aquí nadie guardó. Haría falta `s = s.toUpperCase()`."),
    ("¿Qué da `\"Hola\".slice(1, 3)`?",
     ["\"Hol\"", "\"ol\"", "\"ola\"", "\"Ho\""], 1,
     "`slice(inicio, fin)` incluye el índice de inicio y excluye el de fin: toma las posiciones 1 y 2, o sea `\"ol\"`."),
  ])

L(week=4, id="4.2", title="map, filter y reduce",
  ideas=[
    "`map` transforma cada elemento y devuelve un arreglo nuevo del mismo tamaño.",
    "`filter` se queda solo con los elementos que cumplen una condición.",
    "`reduce` acumula todo en un solo valor: `nums.reduce((suma, n) => suma + n, 0)`. El `0` es el valor inicial.",
    "`find` devuelve el primer elemento que cumple; `some` y `every` responden sí o no.",
    "Ninguno de los tres modifica el original, y se pueden **encadenar**. Ojo: `sort()` sí modifica el arreglo y, sin ayuda, ordena como texto.",
  ],
  code=r'''const precios = [12, 45, 7, 30, 18];

const conIva = precios.map((p) => p * 1.15);
const caros = precios.filter((p) => p > 15);
const total = precios.reduce((suma, p) => suma + p, 0);
const primeroCaro = precios.find((p) => p > 40);

console.log("Con IVA:", conIva.map((p) => p.toFixed(2)));
console.log("Mayores a 15:", caros);
console.log("Total:", total);
console.log("Primero sobre 40:", primeroCaro);
console.log("¿Alguno gratis?", precios.some((p) => p === 0));

console.log("sort() sin ayuda:", [10, 1, 3].sort());
console.log("sort numérico:", [...precios].sort((a, b) => a - b));

const resultado = precios
  .filter((p) => p >= 10)
  .map((p) => p * 2)
  .reduce((a, b) => a + b, 0);
console.log("Encadenado:", resultado);
''',
  exercise="Caja de la tienda. Un producto es `{ nombre, precio, cantidad }`. Escribe: (1) `nombresCaros(productos, minimo)`: los nombres, en el mismo orden, de los productos con precio mayor o igual a `minimo` (usa `filter` y `map`); (2) `totalCarrito(productos)`: la suma de precio × cantidad, 0 si no hay productos (usa `reduce`); (3) `promedioPares(numeros)`: el promedio de los números pares de la lista, 0 si no hay ninguno. Ninguna debe modificar el arreglo recibido. Pruébalas con `console.log`.",
  solution=r'''function nombresCaros(productos, minimo) {
  return productos.filter((p) => p.precio >= minimo).map((p) => p.nombre);
}

function totalCarrito(productos) {
  return productos.reduce((suma, p) => suma + p.precio * p.cantidad, 0);
}

function promedioPares(numeros) {
  const pares = numeros.filter((n) => n % 2 === 0);
  if (pares.length === 0) return 0;
  return pares.reduce((suma, n) => suma + n, 0) / pares.length;
}

const tienda = [
  { nombre: "Teclado", precio: 25, cantidad: 1 },
  { nombre: "Mouse", precio: 12, cantidad: 2 },
  { nombre: "Monitor", precio: 150, cantidad: 1 },
];
console.log("Caros:", nombresCaros(tienda, 20));
console.log("Total:", totalCarrito(tienda));
console.log("Promedio de pares:", promedioPares([1, 2, 3, 4, 5, 6, 7]));
''',
  quiz=[
    ("¿Qué devuelve `[1, 2, 3].map(x => x * 2)`?",
     ["[1, 2, 3]", "[2, 4, 6]", "12", "6"], 1,
     "`map` aplica la función a cada elemento y devuelve un arreglo nuevo."),
    ("¿Cuál de estos métodos reduce un arreglo a un solo valor?",
     ["map", "filter", "reduce", "forEach"], 2,
     "`reduce` recorre el arreglo acumulando un resultado: una suma, un máximo, un objeto…"),
    ("¿Qué da `[1, 2, 3, 4].filter(n => n > 2).map(n => n * 10)`?",
     ["[10, 20, 30, 40]", "[30, 40]", "[3, 4]", "[300, 400]"], 1,
     "`filter` deja `[3, 4]` y después `map` multiplica cada uno por 10: `[30, 40]`. Se encadenan de izquierda a derecha."),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="Objetos",
  ideas=[
    "Un objeto agrupa datos con nombre: `{ nombre: \"Ana\", edad: 25 }`. Cada par es una **propiedad** (clave: valor).",
    "Lee con punto `persona.nombre` o con corchetes `persona[\"nombre\"]` (útil cuando la clave está en una variable).",
    "Un **método** es una función dentro del objeto; con `this` accede a las demás propiedades del mismo objeto.",
    "**Desestructurar** saca propiedades a variables: `const { nombre, edad } = persona;`.",
    "El **spread** `{ ...persona, edad: 26 }` crea una copia con cambios. Asignar `const b = a` NO copia: ambas variables apuntan al mismo objeto.",
  ],
  code=r'''const persona = {
  nombre: "Ana",
  edad: 25,
  habilidades: ["HTML", "CSS"],
  saludar() {
    return `Hola, soy ${this.nombre}`;
  },
};

console.log(persona.nombre, persona["edad"]);
console.log(persona.saludar());

persona.ciudad = "Quito";
persona.habilidades.push("JavaScript");
console.log(persona.habilidades.length, "habilidades, vive en", persona.ciudad);

const { nombre, edad } = persona;
console.log(`Desestructurado: ${nombre}, ${edad}`);

const copia = { ...persona, edad: 26 };
console.log("Original:", persona.edad, "| Copia:", copia.edad);

for (const clave in persona) {
  if (typeof persona[clave] !== "function") console.log(clave, "→", persona[clave]);
}
''',
  exercise="Fichas de jugadores. (1) `crearPersona(nombre, edad)` devuelve un objeto con `nombre`, `edad` y un método `saludar()` que devuelve `\"Hola, soy \"` seguido del nombre. (2) `actualizar(objeto, cambios)` devuelve un objeto **nuevo** con las propiedades de `objeto` más las de `cambios` (las de `cambios` ganan) sin modificar el original; debe servir para cualquier objeto. (3) `describir(objeto)` devuelve un texto `clave=valor` por propiedad, separadas por `\", \"` y en el orden del objeto (`{ nombre: \"Ana\", edad: 25 }` → `\"nombre=Ana, edad=25\"`; objeto vacío → `\"\"`).",
  solution=r'''function crearPersona(nombre, edad) {
  return {
    nombre,
    edad,
    saludar() {
      return `Hola, soy ${this.nombre}`;
    },
  };
}

function actualizar(objeto, cambios) {
  return { ...objeto, ...cambios };
}

function describir(objeto) {
  return Object.entries(objeto)
    .map(([clave, valor]) => `${clave}=${valor}`)
    .join(", ");
}

const ana = crearPersona("Ana", 25);
const anaMayor = actualizar(ana, { edad: 26, ciudad: "Quito" });
console.log(ana.saludar());
console.log("Antes:", ana.edad, "| Después:", anaMayor.edad);
console.log(describir({ nombre: "Ana", edad: 25 }));
''',
  quiz=[
    ("Si `const p = { edad: 30 }`, ¿qué es igual a `p.edad`?",
     ["p(edad)", "p[\"edad\"]", "p->edad", "p::edad"], 1,
     "Punto y corchetes leen la misma propiedad; los corchetes aceptan la clave como texto o variable."),
    ("Después de `const a = { x: 0 }; const b = a; b.x = 1;`, ¿cuánto vale `a.x`?",
     ["0", "1", "undefined", "Error"], 1,
     "`b = a` no copia el objeto: ambas variables apuntan al mismo. Para copiar usa `{ ...a }`."),
    ("¿Qué imprime `const o = { a: 1 }; const c = { ...o }; c.a = 9; console.log(o.a);`?",
     ["9", "1", "undefined", "Error"], 1,
     "El spread crea una copia: cambiar `c` no toca a `o`. Con `const c = o` sí habría cambiado el original."),
  ])

L(week=5, id="5.2", title="JSON y datos anidados",
  ideas=[
    "**JSON** es texto con forma de objeto. Es el formato con el que el navegador y el servidor se mandan datos.",
    "`JSON.stringify(objeto)` convierte un objeto en texto; `JSON.parse(texto)` convierte el texto de vuelta en objeto.",
    "En JSON las claves y los textos van **siempre entre comillas dobles**, y no caben funciones ni `undefined`.",
    "Los datos reales vienen anidados: objetos dentro de arreglos dentro de objetos. Encadena accesos: `pedido.items[1].producto`.",
    "`Object.keys`, `Object.values` y `Object.entries` convierten un objeto en arreglos para poder recorrerlo.",
  ],
  code=r'''const pedido = {
  id: 101,
  cliente: "Ana",
  items: [
    { producto: "Teclado", precio: 25, cantidad: 1 },
    { producto: "Mouse", precio: 12, cantidad: 2 },
  ],
};

const texto = JSON.stringify(pedido);
console.log("Viaja así por internet:");
console.log(texto);

const recibido = JSON.parse(texto);
console.log("Cliente:", recibido.cliente);
console.log("Segundo producto:", recibido.items[1].producto);

for (const [clave, valor] of Object.entries({ a: 1, b: 2 })) {
  console.log(clave, "=", valor);
}

console.log(JSON.stringify({ nombre: "Luis", activo: true }, null, 2));
''',
  exercise="Pedidos con descuento. `resumenPedido(json)` recibe un **texto JSON** como el del ejemplo (`cliente` e `items` con `producto`, `precio`, `cantidad` y, opcional, `descuento`: un porcentaje de 0 a 100 sobre esa línea). Devuelve un objeto con exactamente cuatro propiedades: `cliente`, `unidades` (suma de cantidades), `total` (suma de precio × cantidad × (1 − descuento/100)) y `masCaro` (nombre del producto cuya línea, ya con descuento, vale más; si empatan, el primero; `null` si no hay items).",
  solution=r'''function resumenPedido(json) {
  const pedido = JSON.parse(json);
  let unidades = 0;
  let total = 0;
  let masCaro = null;
  let mayor = -1;

  for (const item of pedido.items) {
    const linea = item.precio * item.cantidad * (1 - (item.descuento ?? 0) / 100);
    unidades += item.cantidad;
    total += linea;
    if (linea > mayor) {
      mayor = linea;
      masCaro = item.producto;
    }
  }
  return { cliente: pedido.cliente, unidades, total, masCaro };
}

const json = '{"cliente":"Ana","items":[{"producto":"Teclado","precio":25,"cantidad":1},{"producto":"Mouse","precio":12,"cantidad":2,"descuento":50}]}';
console.log(resumenPedido(json));
''',
  quiz=[
    ("¿Qué devuelve `JSON.stringify({ a: 1 })`?",
     ["Un objeto", "El texto '{\"a\":1}'", "Un arreglo", "undefined"], 1,
     "`stringify` convierte a texto. Para volver a objeto se usa `JSON.parse`."),
    ("¿Cuál es JSON válido?",
     ["{nombre: 'Ana'}", "{\"nombre\": \"Ana\"}", "{'nombre': \"Ana\"}", "{nombre: \"Ana\",}"], 1,
     "En JSON las claves y los textos van entre comillas dobles y no se permiten comas al final."),
    ("¿Qué da `JSON.parse(JSON.stringify({ a: undefined, b: 2 }))`?",
     ["{ a: undefined, b: 2 }", "{ b: 2 }", "{ a: null, b: 2 }", "Error"], 1,
     "JSON no tiene `undefined`: `stringify` omite esas propiedades, así que `a` desaparece."),
  ])

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="Clases y encapsulamiento",
  ideas=[
    "Una **clase** es un molde para crear objetos con la misma forma: `class Rectangulo { ... }`. Se instancia con `new Rectangulo(4, 3)`.",
    "El `constructor` recibe los datos iniciales y los guarda en `this`.",
    "Los métodos se escriben sin la palabra `function`. Un **getter** (`get area() { ... }`) se lee como propiedad, sin paréntesis.",
    "Los campos que empiezan con `#` son **privados**: solo se pueden usar dentro de la clase. Así proteges los datos (encapsulamiento).",
    "`static` pertenece a la clase y no a cada objeto: `Contador.creados`.",
  ],
  code=r'''class Rectangulo {
  constructor(ancho, alto) {
    this.ancho = ancho;
    this.alto = alto;
  }

  area() {
    return this.ancho * this.alto;
  }

  get esCuadrado() {
    return this.ancho === this.alto;
  }
}

class Contador {
  #valor = 0;           // privado: solo se usa dentro de la clase
  static creados = 0;

  constructor() {
    Contador.creados++;
  }

  incrementar() {
    this.#valor++;
    return this.#valor;
  }
}

const r = new Rectangulo(4, 3);
console.log("Área:", r.area(), "| ¿Cuadrado?", r.esCuadrado);
console.log("¿5×5 es cuadrado?", new Rectangulo(5, 5).esCuadrado);

const c = new Contador();
c.incrementar();
console.log("Contador:", c.incrementar());
new Contador();
console.log("Contadores creados:", Contador.creados);
console.log(r);
''',
  exercise="Banco con historial. Crea `class CuentaBancaria` con `constructor(titular, saldoInicial)` (campo privado `#saldo`, y `this.titular`). `depositar(monto)` y `retirar(monto)`: `true` y actualizan el saldo si el monto es positivo (el retiro, además, no puede pasar del saldo; retirar todo el saldo sí vale); si no, `false`. `transferir(destino, monto)`: retira de esta cuenta y deposita en `destino`; devuelve `true` o `false` (si falla, ninguna cuenta cambia). Getter `saldo`. Getter `movimientos`: una **copia** del historial con textos `\"depósito 50\"` y `\"retiro 30\"`, solo operaciones exitosas y en orden (una transferencia es un retiro en una cuenta y un depósito en la otra; el saldo inicial no cuenta).",
  solution=r'''class CuentaBancaria {
  #saldo;
  #movimientos = [];

  constructor(titular, saldoInicial) {
    this.titular = titular;
    this.#saldo = saldoInicial;
  }

  depositar(monto) {
    if (!(monto > 0)) return false;
    this.#saldo += monto;
    this.#movimientos.push(`depósito ${monto}`);
    return true;
  }

  retirar(monto) {
    if (!(monto > 0) || monto > this.#saldo) return false;
    this.#saldo -= monto;
    this.#movimientos.push(`retiro ${monto}`);
    return true;
  }

  transferir(destino, monto) {
    if (!this.retirar(monto)) return false;
    destino.depositar(monto);
    return true;
  }

  get saldo() {
    return this.#saldo;
  }

  get movimientos() {
    return [...this.#movimientos];
  }
}

const ana = new CuentaBancaria("Ana", 100);
const luis = new CuentaBancaria("Luis", 0);
ana.depositar(50);
console.log("Retiro de 500:", ana.retirar(500));
console.log("Transferir 40 a Luis:", ana.transferir(luis, 40));
console.log(`${ana.titular} tiene ${ana.saldo}; Luis tiene ${luis.saldo}`);
console.log(ana.movimientos);
''',
  quiz=[
    ("¿Qué palabra crea un objeto a partir de una clase?",
     ["create", "new", "make", "this"], 1,
     "`new Clase(...)` crea el objeto y llama al `constructor`."),
    ("¿Qué significa el `#` en `#saldo`?",
     ["Es un comentario", "Es un campo privado de la clase", "Es un número", "Es una constante global"], 1,
     "Los campos con `#` solo existen dentro de la clase: desde fuera ni se ven ni se pueden cambiar."),
    ("¿Qué pasa si escribes `cuenta.#saldo` fuera de la clase?",
     ["Devuelve el saldo", "Devuelve undefined", "Es un error de sintaxis", "Devuelve null"], 2,
     "Los campos con `#` solo existen dentro de la clase: usarlos desde afuera ni siquiera se puede escribir (`SyntaxError`)."),
  ])

L(week=6, id="6.2", title="Herencia y polimorfismo",
  ideas=[
    "`class Perro extends Animal` hereda todo lo de `Animal` y puede añadir o cambiar cosas.",
    "En el constructor de la clase hija llama primero a `super(...)`, que ejecuta el constructor del padre. Antes no puedes usar `this`.",
    "Si la hija define un método con el mismo nombre, lo **sobrescribe**. Con `super.metodo()` puedes reutilizar la versión del padre.",
    "**Polimorfismo**: tratas distintos objetos de la misma forma (`a.hablar()`) y cada uno responde a su manera.",
    "`objeto instanceof Clase` dice si un objeto fue creado con esa clase o con una de sus hijas.",
  ],
  code=r'''class Animal {
  constructor(nombre) {
    this.nombre = nombre;
  }

  hablar() {
    return `${this.nombre} hace un sonido`;
  }
}

class Perro extends Animal {
  constructor(nombre, raza) {
    super(nombre);
    this.raza = raza;
  }

  hablar() {
    return `${this.nombre} ladra: ¡guau!`;
  }
}

class Gato extends Animal {
  hablar() {
    return super.hablar() + " (y te ignora)";
  }
}

const animales = [new Perro("Toby", "labrador"), new Gato("Misha"), new Animal("Pato")];
for (const a of animales) {
  console.log(a.hablar());
}
console.log("¿Toby es un Animal?", animales[0] instanceof Animal);
console.log("¿Misha es un Perro?", animales[1] instanceof Perro);
''',
  exercise="Fábrica de figuras. `class Figura` con `constructor(nombre)`, un método `area()` que devuelve 0 y un método `describir()` que devuelve `\"<nombre>: área <area con 2 decimales>\"` usando `this.area()` (`\"Círculo: área 3.14\"`). Sus hijas, cada una con su `area()` y llamando a `super(nombre)`: `Circulo(radio)` con nombre `\"Círculo\"`, `Cuadrado(lado)` con `\"Cuadrado\"` y `Triangulo(base, altura)` con `\"Triángulo\"`. **No** repitas `describir()` en las hijas. Además: `areaTotal(figuras)` suma las áreas (0 si no hay) y `mayor(figuras)` devuelve la figura de mayor área (la primera si empatan; `null` si no hay).",
  solution=r'''class Figura {
  constructor(nombre) {
    this.nombre = nombre;
  }

  area() {
    return 0;
  }

  describir() {
    return `${this.nombre}: área ${this.area().toFixed(2)}`;
  }
}

class Circulo extends Figura {
  constructor(radio) {
    super("Círculo");
    this.radio = radio;
  }

  area() {
    return Math.PI * this.radio ** 2;
  }
}

class Cuadrado extends Figura {
  constructor(lado) {
    super("Cuadrado");
    this.lado = lado;
  }

  area() {
    return this.lado * this.lado;
  }
}

class Triangulo extends Figura {
  constructor(base, altura) {
    super("Triángulo");
    this.base = base;
    this.altura = altura;
  }

  area() {
    return (this.base * this.altura) / 2;
  }
}

function areaTotal(figuras) {
  return figuras.reduce((suma, f) => suma + f.area(), 0);
}

function mayor(figuras) {
  let elegida = null;
  for (const f of figuras) {
    if (elegida === null || f.area() > elegida.area()) elegida = f;
  }
  return elegida;
}

const figuras = [new Circulo(1), new Cuadrado(2), new Triangulo(4, 3)];
for (const f of figuras) console.log(f.describir());
console.log("Área total:", areaTotal(figuras).toFixed(2));
console.log("La mayor es:", mayor(figuras).nombre);
''',
  quiz=[
    ("¿Qué hace `super(nombre)` dentro del constructor de una clase hija?",
     ["Crea una variable global", "Llama al constructor de la clase padre", "Borra el objeto padre", "Nada, es opcional siempre"], 1,
     "`super(...)` ejecuta el constructor del padre; en una clase hija con constructor es obligatorio antes de usar `this`."),
    ("¿Qué es el polimorfismo?",
     ["Tener muchas variables", "Que objetos de clases distintas respondan cada uno a su manera al mismo método",
      "Copiar una clase", "Usar varios archivos"], 1,
     "Llamas a `area()` sobre cualquier figura y cada clase calcula la suya."),
    ("¿Qué imprime `class A { hola() { return \"A\"; } } class B extends A { hola() { return super.hola() + \"B\"; } } console.log(new B().hola());`?",
     ["B", "AB", "A", "BA"], 1,
     "`super.hola()` ejecuta la versión del padre (`\"A\"`) y la hija le añade `\"B\"`: `\"AB\"`."),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="Manejo de errores",
  ideas=[
    "`try { ... } catch (error) { ... }` ejecuta un bloque y, si algo falla, salta al `catch` en vez de detener el programa.",
    "`finally { ... }` se ejecuta siempre, haya error o no: ideal para cerrar o limpiar.",
    "Lanza tus propios errores con `throw new Error(\"mensaje\")`. La función se detiene ahí.",
    "El error trae `error.name` (tipo) y `error.message` (texto).",
    "Puedes crear errores a medida con `class MiError extends Error`. Atrapa solo lo que sepas resolver.",
  ],
  code=r'''function dividir(a, b) {
  if (b === 0) {
    throw new Error("No se puede dividir entre cero");
  }
  return a / b;
}

try {
  console.log("10 / 2 =", dividir(10, 2));
  console.log("1 / 0 =", dividir(1, 0));
  console.log("Esta línea nunca se ejecuta");
} catch (error) {
  console.log("Atrapado:", error.message);
} finally {
  console.log("finally siempre se ejecuta");
}

try {
  JSON.parse("{mal json}");
} catch (e) {
  console.log("Tipo de error:", e.name);
}

class SaldoInsuficiente extends Error {
  constructor(falta) {
    super(`Te faltan ${falta} dólares`);
    this.name = "SaldoInsuficiente";
  }
}

try {
  throw new SaldoInsuficiente(20);
} catch (e) {
  console.log(`${e.name}: ${e.message}`);
}
''',
  exercise="Registro civil. (1) `leerEdad(texto)`: quita los espacios de los extremos, convierte a número; si el texto queda vacío o no es un entero lanza `new Error(\"Edad inválida\")`; si es menor que 0 o mayor que 130 lanza `new Error(\"Edad fuera de rango\")`; si no, devuelve el número. (2) `edadSegura(texto, porDefecto = null)`: la edad, o `porDefecto` si hubo error (usa `try/catch`). (3) `promedioEdades(textos)`: el promedio de las edades válidas de la lista, ignorando las que fallan; `null` si ninguna es válida.",
  solution=r'''function leerEdad(texto) {
  if (texto.trim() === "") {
    throw new Error("Edad inválida");
  }
  const edad = Number(texto);
  if (!Number.isInteger(edad)) {
    throw new Error("Edad inválida");
  }
  if (edad < 0 || edad > 130) {
    throw new Error("Edad fuera de rango");
  }
  return edad;
}

function edadSegura(texto, porDefecto = null) {
  try {
    return leerEdad(texto);
  } catch (error) {
    return porDefecto;
  }
}

function promedioEdades(textos) {
  const edades = [];
  for (const texto of textos) {
    try {
      edades.push(leerEdad(texto));
    } catch (error) {
      // se ignora la edad inválida
    }
  }
  if (edades.length === 0) return null;
  return edades.reduce((suma, e) => suma + e, 0) / edades.length;
}

console.log(edadSegura("25"));
console.log(edadSegura("abc", -1));
console.log(promedioEdades(["20", "abc", "40", ""]));
try {
  leerEdad("200");
} catch (e) {
  console.log("Error:", e.message);
}
''',
  quiz=[
    ("¿Cuándo se ejecuta el bloque `finally`?",
     ["Solo si hubo error", "Solo si no hubo error", "Siempre", "Nunca, es decorativo"], 2,
     "`finally` corre siempre al terminar el `try` o el `catch`."),
    ("¿Qué pasa al ejecutar `throw new Error(\"x\")` dentro de una función?",
     ["Imprime x y sigue", "La función se detiene y el error sube hasta un catch", "Devuelve x", "Reinicia el programa"], 1,
     "`throw` corta la ejecución; si nadie lo atrapa con `catch`, el programa termina con ese error."),
    ("¿Qué imprime `try { console.log(1); throw new Error(\"x\"); console.log(2); } catch (e) { console.log(3); } finally { console.log(4); }`?",
     ["1 2 3 4", "1 3 4", "1 3", "1 4"], 1,
     "Imprime 1, el `throw` salta al `catch` (3) y `finally` se ejecuta siempre (4). El 2 nunca se alcanza."),
  ])

L(week=7, id="7.2", title="Asincronía: promesas y async/await",
  ideas=[
    "JavaScript ejecuta una cosa a la vez, pero no se queda esperando: lo lento (red, archivos, temporizadores) se deja corriendo y se atiende cuando termina.",
    "`setTimeout(funcion, ms)` programa algo para más tarde. Incluso con 0 ms, se ejecuta después del código actual.",
    "Una **promesa** representa un resultado futuro: `new Promise((resolve, reject) => ...)`. Se consume con `.then(...)` y `.catch(...)`.",
    "Con `async function` y `await` escribes código asíncrono como si fuera normal: `const datos = await obtener();`. Los errores se atrapan con `try/catch`.",
    "`Promise.all([...])` espera varias promesas a la vez y devuelve los resultados en el mismo orden.",
  ],
  code=r'''function esperar(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function buscarProducto(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (id === 1) resolve({ id: 1, nombre: "Teclado" });
      else reject(new Error(`Producto ${id} no existe`));
    }, 100);
  });
}

console.log("1. Pido el producto");

buscarProducto(1).then((p) => console.log("3. Llegó con .then:", p.nombre));

async function principal() {
  await esperar(200);
  try {
    const p = await buscarProducto(1);
    console.log("4. Con await:", p.nombre);
    await buscarProducto(7);
  } catch (e) {
    console.log("5. Error atrapado:", e.message);
  }
  const [a, b] = await Promise.all([esperar(50).then(() => "A"), esperar(10).then(() => "B")]);
  console.log("6. Promise.all respeta el orden:", a, b);
}

principal();
console.log("2. Esto se imprime antes: JavaScript no se queda esperando");
''',
  exercise="Directorio de usuarios. Con `const usuarios = [{ id: 1, nombre: \"Ana\" }, { id: 2, nombre: \"Luis\" }];` escribe: `esperar(ms)` (promesa que se cumple tras `ms` milisegundos); `async function obtenerUsuario(id)` (espera 100 ms con `await esperar(100)` y devuelve el usuario, o lanza `new Error(\"Usuario no encontrado\")`); `async function nombreDe(id)` (el nombre o `\"desconocido\"` si hubo error, con `try/catch`); y `async function nombresDeVarios(ids)`, que devuelve el arreglo de nombres en el mismo orden pero **consultando todos a la vez**: con 5 ids no debe tardar 500 ms sino alrededor de 100.",
  solution=r'''const usuarios = [{ id: 1, nombre: "Ana" }, { id: 2, nombre: "Luis" }];

function esperar(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function obtenerUsuario(id) {
  await esperar(100);
  const usuario = usuarios.find((u) => u.id === id);
  if (!usuario) throw new Error("Usuario no encontrado");
  return usuario;
}

async function nombreDe(id) {
  try {
    const usuario = await obtenerUsuario(id);
    return usuario.nombre;
  } catch (error) {
    return "desconocido";
  }
}

async function nombresDeVarios(ids) {
  return Promise.all(ids.map((id) => nombreDe(id)));
}

async function principal() {
  console.log("Usuario 2:", await nombreDe(2));
  console.log("Usuario 9:", await nombreDe(9));
  console.log("Varios:", await nombresDeVarios([1, 2, 9]));
}

principal();
''',
  quiz=[
    ("¿Qué imprime `console.log(\"A\"); setTimeout(() => console.log(\"B\"), 0); console.log(\"C\");`?",
     ["A B C", "A C B", "B A C", "C B A"], 1,
     "`setTimeout` deja la función en espera hasta que termine el código actual, aunque sean 0 ms."),
    ("¿Dónde se puede usar `await` en un archivo como los de este curso?",
     ["En cualquier línea", "Solo dentro de una función async", "Solo dentro de un for", "Solo con setTimeout"], 1,
     "En un archivo normal, `await` solo funciona dentro de una función marcada con `async`."),
    ("¿Qué devuelve una función `async` cuando la llamas sin `await`?",
     ["El valor del return directamente", "Una promesa", "undefined", "Un error"], 1,
     "Una función `async` siempre devuelve una promesa; con `await` (o `.then`) obtienes el valor."),
  ])

# ---------------------------------------------------------------- SEMANA 8
L(week=8, id="8.1", title="Map, Set y operadores modernos",
  ideas=[
    "`Map` es un diccionario: `set(clave, valor)`, `get`, `has`, `delete` y `size`. Acepta claves de cualquier tipo y recuerda el orden.",
    "`Set` guarda valores sin repetir. Truco clásico para quitar duplicados: `[...new Set(arreglo)]`.",
    "Encadenamiento opcional `?.`: `usuario.direccion?.ciudad` da `undefined` en vez de error si `direccion` no existe.",
    "`??` da un valor por defecto solo si lo de la izquierda es `null` o `undefined`. A diferencia de `||`, respeta el `0` y el texto vacío.",
    "Parámetros *rest* `(...numeros)` reciben cualquier cantidad de argumentos en un arreglo.",
  ],
  code=r'''const stock = new Map();
stock.set("teclado", 5);
stock.set("mouse", 0);
stock.set("monitor", 2);

console.log("Mouse:", stock.get("mouse"), "| ¿Hay cables?", stock.has("cable"));
for (const [producto, cantidad] of stock) {
  console.log(`${producto}: ${cantidad}`);
}

const visitas = ["ana", "luis", "ana", "eva", "luis"];
const unicos = new Set(visitas);
console.log("Visitantes únicos:", unicos.size, [...unicos]);

const usuario = { nombre: "Ana", direccion: null };
console.log("Ciudad:", usuario.direccion?.ciudad ?? "sin ciudad");

const cantidad = 0;
console.log("Con ||:", cantidad || 10, "| Con ??:", cantidad ?? 10);

function sumarTodo(...numeros) {
  return numeros.reduce((a, b) => a + b, 0);
}
console.log("Rest:", sumarTodo(1, 2, 3, 4));
''',
  exercise="Analizador de chats. (1) `contarPalabras(texto)`: un `Map` con cuántas veces aparece cada palabra (minúsculas, separadas por espacios, ignorando los vacíos). (2) `masRepetida(texto)`: la palabra más frecuente con esa misma normalización; en empate, la que apareció primero; `null` si no hay palabras. (3) `interseccion(a, b)`: arreglo con los elementos de `a` que también están en `b`, sin repetidos y en el orden de `a` (usa `Set`). (4) `ciudadDe(usuario)`: `usuario.direccion.ciudad`, o `\"Sin ciudad\"` si falta cualquier parte o es `null`/`undefined` (usa `?.` y `??`; una ciudad `\"\"` sí cuenta como ciudad).",
  solution=r'''function contarPalabras(texto) {
  const conteo = new Map();
  for (const palabra of texto.toLowerCase().split(" ")) {
    if (palabra === "") continue;
    conteo.set(palabra, (conteo.get(palabra) ?? 0) + 1);
  }
  return conteo;
}

function masRepetida(texto) {
  let mejor = null;
  let max = 0;
  for (const [palabra, veces] of contarPalabras(texto)) {
    if (veces > max) {
      mejor = palabra;
      max = veces;
    }
  }
  return mejor;
}

function interseccion(a, b) {
  const enB = new Set(b);
  return [...new Set(a)].filter((x) => enB.has(x));
}

function ciudadDe(usuario) {
  return usuario?.direccion?.ciudad ?? "Sin ciudad";
}

console.log(contarPalabras("hola mundo hola"));
console.log(masRepetida("a b b c"));
console.log(interseccion([1, 2, 2, 3, 4], [2, 3, 3, 5]));
console.log(ciudadDe({ direccion: { ciudad: "Quito" } }), "|", ciudadDe({}));
''',
  quiz=[
    ("¿Qué da `[...new Set([1, 1, 2, 2, 3])]`?",
     ["[1, 1, 2, 2, 3]", "[1, 2, 3]", "3", "Error"], 1,
     "Un `Set` descarta los repetidos y el spread lo vuelve a convertir en arreglo."),
    ("¿Cuánto vale `0 ?? 5`?",
     ["0", "5", "null", "undefined"], 0,
     "`??` solo usa el valor por defecto si la izquierda es `null` o `undefined`. Con `||` sí daría 5."),
    ("¿Qué da `new Map([[\"a\", 1]]).get(\"b\")`?",
     ["0", "null", "undefined", "Error"], 2,
     "Una clave que no existe devuelve `undefined`, sin error. Por eso se combina con `??` para dar un valor por defecto."),
  ])

L(week=8, id="8.2", title="Tu primer backend (simulado)",
  ideas=[
    "Un **backend** recibe peticiones (método como GET o POST, una ruta y a veces un cuerpo JSON) y devuelve una respuesta (un código de estado y un cuerpo).",
    "Códigos que verás siempre: `200` OK, `201` creado, `400` datos inválidos, `404` no encontrado.",
    "Esta lección simula esa lógica con una función. En Node.js real, con una librería como Express, escribirías casi lo mismo dentro de cada ruta.",
    "**Valida siempre** lo que llega: nunca confíes en los datos que manda el cliente.",
    "Una función que devuelve otra función **recuerda** las variables donde nació (*closure*): así cada servidor guarda sus propios datos.",
  ],
  code=r'''const tareas = [{ id: 1, titulo: "Aprender JS", hecha: false }];
let siguienteId = 2;

function responder(status, body) {
  return { status, body };
}

function manejar(peticion) {
  const { metodo, ruta, cuerpo } = peticion;

  if (metodo === "GET" && ruta === "/tareas") {
    return responder(200, tareas);
  }
  if (metodo === "POST" && ruta === "/tareas") {
    if (!cuerpo?.titulo) return responder(400, { error: "Falta el título" });
    const nueva = { id: siguienteId++, titulo: cuerpo.titulo, hecha: false };
    tareas.push(nueva);
    return responder(201, nueva);
  }
  return responder(404, { error: "Ruta no encontrada" });
}

const pruebas = [
  { metodo: "GET", ruta: "/tareas" },
  { metodo: "POST", ruta: "/tareas", cuerpo: { titulo: "Hacer el proyecto" } },
  { metodo: "POST", ruta: "/tareas", cuerpo: {} },
  { metodo: "GET", ruta: "/usuarios" },
];

for (const p of pruebas) {
  const r = manejar(p);
  console.log(`${p.metodo} ${p.ruta} → ${r.status}`, JSON.stringify(r.body));
}

// Closure: cada contador recuerda su propio n
function crearContador() {
  let n = 0;
  return () => ++n;
}
const visitas = crearContador();
visitas();
console.log("Visitas:", visitas());
''',
  exercise="Backend con borrado. `crearServidor()` devuelve `manejar(peticion)` (`{ metodo, ruta, cuerpo }`); cada servidor tiene sus propios productos `[{ id: 1, nombre: \"Teclado\", precio: 25 }, { id: 2, nombre: \"Mouse\", precio: 12 }]`. Respuestas `{ status, body }`. Rutas exactas: `GET /productos` → 200 con la lista; `GET /productos/<id>` → 200 con el producto o 404 `{ error: \"No encontrado\" }`; `DELETE /productos/<id>` → 200 con el producto eliminado o 404 igual; `POST /productos` con `{ nombre, precio }` → 201 con el producto nuevo, o 400 `{ error: \"Datos inválidos\" }` si falta el cuerpo, el nombre no es un texto con algo más que espacios, o el precio no es un número mayor que 0. Los ids nuevos siguen contando hacia adelante (nunca se reutiliza el de un producto borrado). Cualquier otra ruta o método → 404.",
  solution=r'''function crearServidor() {
  const productos = [
    { id: 1, nombre: "Teclado", precio: 25 },
    { id: 2, nombre: "Mouse", precio: 12 },
  ];
  let siguienteId = 3;
  const noEncontrado = () => ({ status: 404, body: { error: "No encontrado" } });

  return function manejar({ metodo, ruta, cuerpo }) {
    if (metodo === "GET" && ruta === "/productos") {
      return { status: 200, body: productos };
    }

    const coincide = ruta.match(/^\/productos\/(\d+)$/);
    if (coincide && (metodo === "GET" || metodo === "DELETE")) {
      const id = Number(coincide[1]);
      const posicion = productos.findIndex((p) => p.id === id);
      if (posicion === -1) return noEncontrado();
      if (metodo === "GET") return { status: 200, body: productos[posicion] };
      const [eliminado] = productos.splice(posicion, 1);
      return { status: 200, body: eliminado };
    }

    if (metodo === "POST" && ruta === "/productos") {
      const nombreMalo = typeof cuerpo?.nombre !== "string" || cuerpo.nombre.trim() === "";
      const precioMalo = typeof cuerpo?.precio !== "number" || !(cuerpo.precio > 0);
      if (nombreMalo || precioMalo) {
        return { status: 400, body: { error: "Datos inválidos" } };
      }
      const nuevo = { id: siguienteId++, nombre: cuerpo.nombre, precio: cuerpo.precio };
      productos.push(nuevo);
      return { status: 201, body: nuevo };
    }
    return noEncontrado();
  };
}

const api = crearServidor();
console.log(api({ metodo: "GET", ruta: "/productos/2" }));
console.log(api({ metodo: "POST", ruta: "/productos", cuerpo: { nombre: "Monitor", precio: 150 } }));
console.log(api({ metodo: "DELETE", ruta: "/productos/1" }).status);
console.log(api({ metodo: "POST", ruta: "/productos", cuerpo: { precio: 5 } }).status);
console.log(api({ metodo: "GET", ruta: "/productos" }).body.length, "productos");
''',
  quiz=[
    ("¿Qué significa el código de estado `201`?",
     ["Error del servidor", "Creado con éxito", "No encontrado", "Sin permiso"], 1,
     "`201 Created` indica que la petición creó un recurso nuevo, típico de un POST."),
    ("Tu API recibe un POST sin el campo obligatorio `nombre`. ¿Qué código devuelves?",
     ["200", "201", "400", "500"], 2,
     "`400 Bad Request`: el problema está en los datos que mandó el cliente."),
    ("¿Por qué `crearServidor()` guarda la lista de productos dentro de la función y no fuera?",
     ["Porque JavaScript no permite variables globales", "Para que cada servidor creado tenga sus propios datos", "Para que los productos sean constantes", "Porque así corre más rápido"], 1,
     "Lo que está dentro de `crearServidor` se crea de nuevo en cada llamada y la función `manejar` lo recuerda (*closure*): dos servidores no comparten datos."),
  ])

L(week=8, id="8.3", title="Proyecto final: gestor de tareas",
  ideas=[
    "Un proyecto junta todo: una **clase** guarda los datos y las reglas, y un **menú** conversa con el usuario.",
    "Separa la lógica (la clase) de la entrada y salida (el menú). Así puedes probar la lógica sin escribir nada a mano.",
    "El menú es un bucle `while` que lee una opción con `prompt` y decide con `switch` o `if`.",
    "Si `prompt` devuelve `null` ya no hay más entrada: el programa debe terminar en vez de quedarse en un bucle infinito.",
    "Siguiente paso real: guardar las tareas en JSON y servirlas desde un backend como el de la lección 8.2.",
  ],
  code=r'''const compras = [];
let seguir = true;

while (seguir) {
  const opcion = prompt("1) Agregar 2) Ver 0) Salir: ");
  if (opcion === null || opcion === "0") {
    seguir = false;
  } else if (opcion === "1") {
    const item = prompt("¿Qué compras? ");
    compras.push(item);
    console.log(`Agregado: ${item}`);
  } else if (opcion === "2") {
    compras.forEach((c, i) => console.log(`${i + 1}. ${c}`));
  } else {
    console.log("Opción no válida");
  }
}
console.log("Lista final:", compras.join(", "));
''',
  stdin="1\nLeche\n1\nPan\n2\n0\n",
  exercise="Proyecto final: gestor de tareas con papelera. Crea `class GestorTareas` con: `agregar(titulo)` (añade una tarea pendiente y devuelve cuántas hay), `completar(numero)` (marca la tarea número 1, 2, 3…; `true`, o `false` si el número no existe), `eliminar(numero)` (la quita de la lista y devuelve `true`, o `false` si el número no es un entero entre 1 y la cantidad de tareas), `pendientes()` y `listar()` (textos `\"[x] Comprar pan\"` o `\"[ ] Estudiar\"`). Menú con `prompt`: `1` agregar (pide el título), `2` listar (cada línea de `listar()` como `<n>. <línea>` y después `Pendientes: <n>`), `3` completar (pide el número), `4` eliminar (pide el número), `0` salir. Si completar/eliminar falla imprime `No existe esa tarea`; opción desconocida → `Opción no válida`. Si `prompt` devuelve `null` también termina. Al salir imprime `¡Hasta pronto!`.",
  solution=r'''class GestorTareas {
  #tareas = [];

  agregar(titulo) {
    this.#tareas.push({ titulo, hecha: false });
    return this.#tareas.length;
  }

  completar(numero) {
    const tarea = this.#tareas[numero - 1];
    if (!tarea) return false;
    tarea.hecha = true;
    return true;
  }

  eliminar(numero) {
    if (!Number.isInteger(numero) || numero < 1 || numero > this.#tareas.length) return false;
    this.#tareas.splice(numero - 1, 1);
    return true;
  }

  pendientes() {
    return this.#tareas.filter((t) => !t.hecha).length;
  }

  listar() {
    return this.#tareas.map((t) => `${t.hecha ? "[x]" : "[ ]"} ${t.titulo}`);
  }
}

const gestor = new GestorTareas();
let activo = true;

while (activo) {
  const opcion = prompt("1) Agregar 2) Listar 3) Completar 4) Eliminar 0) Salir: ");
  switch (opcion) {
    case "1":
      gestor.agregar(prompt("Título: "));
      break;
    case "2":
      gestor.listar().forEach((linea, i) => console.log(`${i + 1}. ${linea}`));
      console.log(`Pendientes: ${gestor.pendientes()}`);
      break;
    case "3":
      if (!gestor.completar(Number(prompt("Número: ")))) console.log("No existe esa tarea");
      break;
    case "4":
      if (!gestor.eliminar(Number(prompt("Número: ")))) console.log("No existe esa tarea");
      break;
    case "0":
    case null:
      activo = false;
      break;
    default:
      console.log("Opción no válida");
  }
}
console.log("¡Hasta pronto!");
''',
  solution_stdin="1\nComprar pan\n1\nEstudiar JavaScript\n3\n1\n1\nTirar la basura\n4\n3\n2\n0\n",
  quiz=[
    ("¿Por qué el menú debe terminar cuando `prompt` devuelve `null`?",
     ["Porque null es un error de sintaxis", "Porque ya no hay más entrada y el bucle sería infinito",
      "Porque null significa la opción 0", "No hace falta"], 1,
     "Sin más líneas de entrada, `prompt` siempre devolvería `null` y el `while` nunca acabaría."),
    ("¿Qué estructura es más adecuada para guardar las tareas?",
     ["Un solo string largo", "Un arreglo de objetos con título y estado", "Una variable por tarea", "Un número"], 1,
     "Un arreglo de objetos crece sin límite y cada tarea guarda sus propios datos."),
    ("En una lista de 2 tareas, `this.#tareas.splice(99, 1)` ¿qué hace?",
     ["Lanza un RangeError", "No elimina nada y devuelve []", "Elimina la última tarea", "Devuelve undefined"], 1,
     "`splice` con un índice fuera de rango no falla: simplemente no quita nada. Por eso `eliminar` debe validar el número y devolver `false`."),
  ])
