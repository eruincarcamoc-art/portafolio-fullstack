# -*- coding: utf-8 -*-
# Variedad por lección: predice la salida, caza el bug (solución saboteada) y 3 pistas progresivas.
# Verificar con: python tools/verificar_extras.py typescript

PROJECT = dict(
    name="Backend tipado de una bodega",
    goal="De cero a un backend con TypeScript: recibe peticiones, valida lo que llega, aplica reglas de negocio y responde con tipos que el compilador vigila.",
    layers=['Entrada/Salida', 'Validación', 'Lógica de negocio', 'Modelo de datos', 'Servicio (clases)', 'Contrato de API'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Entrada/Salida', name='Lectura tipada', why='Recibe lo que escribe el usuario como string seguro, sin dejar pasar un null.'),
        predict=dict(
            code=r'''const a: number = 5;
const b: string = "5";
console.log(a + Number(b));
console.log(a + b);
console.log(typeof a, typeof b);
''',
            options=["10\n55\nnumber string", "55\n55\nnumber string", "10\n10\nnumber number", "10\n55\nstring string"],
            correct=0,
            why="`Number(b)` convierte el texto a número y suma 10. Pero `a + b` mezcla número y string: TypeScript lo permite y JavaScript concatena, dando `\"55\"`. `typeof` se evalúa en ejecución, no en el tipo."),
        sabotage=dict(
            code=r'''const nombre: string = "Ana";
const edad: number = "25";
const meta: string = "escribir un backend sin errores de tipos";

console.log("Nombre:", nombre);
console.log("Edad:", edad);
console.log("Meta:", meta;
''',
            story="Un gremlin cambió la edad por un texto y dejó un paréntesis sin cerrar. El compilador llamó a la policía.",
            bugs=2),
        hints=[
            "Declara tres constantes con su tipo: `string`, `number` y otra `string`.",
            "Usa la forma `const nombre: string = \"Ana\";` y luego tres `console.log` con una etiqueta.",
            "`console.log(\"Nombre:\", nombre);` repetido para edad y meta. Cada valor debe respetar su tipo.",
        ]),
    "1.2": dict(
        piece=dict(layer='Lógica de negocio', name='Cálculo de factura', why='Convierte precio, unidades e IVA en un total con números que el compilador vigila.'),
        predict=dict(
            code=r'''let x = 10;
let y = x / 4;
const z = [1, 2, 3];
console.log(y);
console.log(z.length * 2.5, 7 % 4, 2 ** 3);
console.log(0.1 + 0.2 === 0.3);
''',
            options=["2\n7.5 3 8\nfalse", "2.5\n7.5 3 6\nfalse", "2.5\n7.5 3 8\nfalse", "2.5\n7.5 3 8\ntrue"],
            correct=2,
            why="En TypeScript `number` cubre enteros y decimales: `10 / 4` da 2.5, no 2. `**` es potencia (8). Y `0.1 + 0.2` no es exactamente 0.3 por cómo se guardan los decimales."),
        sabotage=dict(
            code=r'''const precio = 12.5;
const cantidad = 4;
const IVA = 15;

const subtotal = precio * cantidad;
const impuesto = subtotal * IVA;
const total = subtotal + IVA;

console.log("Subtotal:", subtotal);
console.log("IVA:", impuesto);
console.log("Total:", total);
''',
            story="El IVA subió de 15 por ciento a quince veces el subtotal. El contador pidió vacaciones.",
            bugs=2),
        hints=[
            "No hace falta anotar los tipos: TypeScript los infiere de los valores iniciales.",
            "Calcula `subtotal = precio * cantidad`, luego `impuesto = subtotal * IVA` y por último el total.",
            "El IVA del 15 % es `0.15`; `total = subtotal + impuesto`. Imprime con `console.log(\"Total:\", total)`.",
        ]),
    "1.3": dict(
        piece=dict(layer='Entrada/Salida', name='Conversor de unidades', why='Transforma lo que llega (grados, medidas) al formato que el resto del sistema espera.'),
        predict=dict(
            code=r'''const r: string | null = null;
const n = Number(r ?? "7");
const m = Number(r);
console.log(n, m);
console.log(r ?? "vacío", r || "falsy");
console.log(String(r) + "!");
''',
            options=["7 NaN\nvacío falsy\nnull!", "7 0\nvacío falsy\nnull!", "7 0\nvacío falsy\n!", "7 null\nvacío falsy\nnull!"],
            correct=1,
            why="`Number(null)` es 0, no `NaN`. Con `??` y `||` aparece el valor alternativo porque `r` es `null`. Y `String(null)` es el texto `\"null\"`."),
        sabotage=dict(
            code=r'''const respuesta = prompt("Grados Celsius: ");
const celsius = Number(respuesta ?? "0");
const fahrenheit = celsius * 5 / 9 - 32;
console.log(`${celsius} °C = ${fahrenheit} °F`);
''',
            story="El termómetro del abuelo marca 100 grados y el abuelo se prepara una sopa tibia.",
            bugs=2),
        hints=[
            "`prompt` devuelve `string | null`: hay que decidir qué hacer con el `null`.",
            "Usa `respuesta ?? \"0\"` y conviértelo con `Number(...)` antes de calcular los grados Fahrenheit.",
            "`celsius * 9 / 5 + 32`; imprime `${celsius} °C = ${fahrenheit} °F` con una plantilla.",
        ]),
    "2.1": dict(
        piece=dict(layer='Validación', name='Reglas de calendario', why='Decide qué fechas son válidas y cuántos días tiene cada mes antes de agendar nada.'),
        predict=dict(
            code=r'''function signo(n: number): string {
  if (n > 0) return "positivo";
  else if (n < 0) return "negativo";
  return "cero";
}
console.log(signo(-0), signo(0.5), signo(NaN));
const edad: number = 17;
console.log(edad >= 18 ? "adulto" : "menor", edad === 17 && "justo");
''',
            options=["negativo positivo cero\nmenor justo", "positivo positivo cero\nmenor justo", "cero positivo cero\nmenor true", "cero positivo cero\nmenor justo"],
            correct=3,
            why="`-0` y `NaN` no son mayores ni menores que cero, así que caen en el `return \"cero\"` final. Y `a && b` devuelve `b` cuando `a` es verdadero: aquí el texto `\"justo\"`, no `true`."),
        sabotage=dict(
            code=r'''function esBisiesto(anio: number): boolean {
  return (anio % 4 === 0 || anio % 100 !== 0) || anio % 400 === 0;
}

for (const a of [1900, 2000, 2024, 2023]) {
  console.log(a, esBisiesto(a) ? "no es bisiesto" : "es bisiesto");
}
''',
            story="El calendario puso bisiestos a los años equivocados y cada cuatro años alguien celebra un cumpleaños fantasma.",
            bugs=2),
        hints=[
            "Un año es bisiesto con una regla y una excepción: combina condiciones con `&&` y `||`.",
            "Múltiplo de 4 y no de 100, o bien múltiplo de 400. El resultado es un `boolean`.",
            "`return (anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 0;` y un operador ternario para el texto.",
        ]),
    "2.2": dict(
        piece=dict(layer='Lógica de negocio', name='Reglas por bucle', why='Aplica una regla distinta a cada elemento de una secuencia, como lo haría un lote de pedidos.'),
        predict=dict(
            code=r'''let total: number = 0;
for (let i = 0; i < 10; i += 3) {
  total += i;
}
let k: number = 5;
while (k > 0) {
  k--;
  if (k === 2) break;
}
console.log(total, k);
for (const c of "ab") console.log(c);
''',
            options=["18 2\na\nb", "18 0\na\nb", "9 2\na\nb", "18 2\n0\n1"],
            correct=0,
            why="El `for` suma 0 + 3 + 6 + 9 = 18. El `while` baja k hasta que llega a 2 y el `break` corta el bucle. `for...of` sobre un texto recorre sus letras, no sus índices."),
        sabotage=dict(
            code=r'''for (let i = 1; i <= 15; i++) {
  if (i % 3 === 0) {
    console.log("FizzBuzz");
  } else if (i % 3 === 0) {
    console.log("Fizz");
  } else if (i % 5 === 0) {
    console.log("Bizz");
  } else {
    console.log(i);
  }
}
''',
            story="FizzBuzz perdió a su mejor jugador: el 15 solo grita Fizz, y Buzz aprendió a hablar con otra vocal.",
            bugs=2),
        hints=[
            "Un `for` del 1 al 15 con condiciones sobre el residuo `%`.",
            "El caso más específico (múltiplo de 3 y de 5) debe evaluarse primero; luego 3, luego 5.",
            "`if (i % 15 === 0) ... else if (i % 3 === 0) ... else if (i % 5 === 0) ... else console.log(i)`.",
        ]),
    "3.1": dict(
        piece=dict(layer='Lógica de negocio', name='Estadísticas de ventas', why='Resume una lista de números en mínimo, máximo y promedio para los reportes.'),
        predict=dict(
            code=r'''const t: [string, number] = ["x", 1];
const nums: number[] = [10, 9, 1];
const [a, b] = nums;
nums.sort();
console.log(t[0], t.length, a + b);
console.log(nums.indexOf(10), nums.includes(9));
''',
            options=["x 2 19\n2 true", "x 2 19\n1 true", "x 2 11\n1 true", "x 2 19\n1 false"],
            correct=1,
            why="Desestructurar copia los valores antes del `sort`: 10 + 9 = 19. Luego `sort()` sin comparador ordena como texto y deja `[1, 10, 9]`, así que el 10 queda en el índice 1."),
        sabotage=dict(
            code=r'''const notas: number[] = [2, 12, 5, 7, 9, 4];

let minimo = notas[0];
let maximo = notas[0];
let suma = 0;
for (const n of notas) {
  if (n > minimo) minimo = n;
  if (n > maximo) maximo = n;
  suma += n;
}
const promedio = suma / (notas.length - 1);

let encima = 0;
for (const n of notas) {
  if (n > promedio) encima++;
}

console.log("Mínimo:", minimo);
console.log("Máximo:", maximo);
console.log("Promedio:", promedio);
console.log("Por encima del promedio:", encima);
''',
            story="Una calculadora cansada dividió entre uno menos y el promedio del curso subió solo.",
            bugs=2),
        hints=[
            "Un arreglo de números con tipo `number[]`; recórrelo con `for...of`.",
            "Lleva `minimo`, `maximo` y `suma`; empieza con `notas[0]`. El promedio es la suma entre la cantidad.",
            "Un segundo recorrido cuenta los elementos mayores que el promedio. Imprime las cuatro cifras.",
        ]),
    "3.2": dict(
        piece=dict(layer='Validación', name='Verificador numérico', why='Rechaza entradas numéricas que no cumplen la regla antes de que contaminen los cálculos.'),
        decide=dict(
            kind="edge",
            q='Tu `esPrimo` recibe datos de un formulario. ¿Qué devuelve este código con `esPrimo(1)` y con `esPrimo(-7)`, y qué haces al respecto?',
            code=r'''function esPrimo(n: number): boolean {
  for (let d = 2; d * d <= n; d++) {
    if (n %% d === 0) return false;
  }
  return true;
}
''',
            options=[
                'Devuelve false en ambos casos; el código ya está bien.',
                'Lanza un error porque el bucle nunca arranca; basta con envolverlo en un try.',
                'Devuelve true en ambos casos (el bucle no corre); añade `if (n < 2) return false;` al inicio.',
                'Devuelve true solo para -7; basta con usar `Math.abs(n)`.',
            ],
            correct=2,
            why='Con 1 o con un negativo la condición del bucle ya es falsa, así que cae directo al `return true`. Un guardia `n < 2` en la primera línea cubre 0, 1 y negativos. Si además aceptaras decimales, tendrías que exigir `Number.isInteger(n)`.'),
        predict=dict(
            code=r'''function saludar(nombre: string, titulo?: string): string {
  return (titulo ?? "Sr.") + " " + nombre;
}
function sumar(...xs: number[]): number {
  return xs.reduce((a, b) => a + b, 0);
}
console.log(saludar("Ana"), "|", saludar("Ana", "Dra."));
console.log(sumar(), sumar(1, 2, 3));
''',
            options=["Sr. Ana | Dra. Ana\n0 6", "undefined Ana | Dra. Ana\n0 6", "Sr. Ana | Dra. Ana\nNaN 6", "Sr. Ana | Dra.\n0 6"],
            correct=0,
            why="Un parámetro opcional vale `undefined` si no se pasa, y `??` pone el valor por defecto. Con `...xs` sin argumentos, `xs` es un arreglo vacío y `reduce` con valor inicial 0 devuelve 0."),
        sabotage=dict(
            code=r'''function esPrimo(n: number): boolean {
  if (n < 1) return false;
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 1) return false;
  }
  return true;
}

for (const n of [2, 15, 17, 1]) {
  console.log(n, esPrimo(n) ? "es primo" : "no es primo");
}
''',
            story="El 1 se coló al club de los primos y el 17, por no tener cara de primo, quedó afuera.",
            bugs=2),
        hints=[
            "Una función tipada: `esPrimo(n: number): boolean`.",
            "Menores que 2 no son primos; prueba divisores desde 2 mientras `d * d <= n`.",
            "Si `n % d === 0` devuelve `false`; al terminar el bucle, `true`. Úsala en un `for...of` con `[2, 15, 17, 1]`.",
        ]),
    "4.1": dict(
        piece=dict(layer='Modelo de datos', name='Producto con descuento', why='Describe un producto con una interface y calcula su subtotal con descuento opcional.'),
        predict=dict(
            code=r'''interface P { x: number; y?: number }
const p: P = { x: 1 };
const q = { ...p, y: 2 };
const r: Readonly<P> = q;
console.log(p.y, q.y, r.x);
console.log(Object.keys(p).length, JSON.stringify(q));
''',
            options=["0 2 1\n1 {\"x\":1,\"y\":2}", "undefined 2 1\n2 {\"x\":1,\"y\":2}", "undefined 2 1\n1 {\"x\":1}", "undefined 2 1\n1 {\"x\":1,\"y\":2}"],
            correct=3,
            why="La propiedad opcional `y` no existe en `p`, así que vale `undefined` y `Object.keys(p)` solo cuenta `x`. El spread crea `q` con las dos propiedades; `Readonly` solo afecta al compilador."),
        sabotage=dict(
            code=r'''interface Producto {
  nombre: string;
  precio: number;
  cantidad: number;
}

function totalCarrito(items: Producto[]): number {
  let total = 1;
  for (const it of items) {
    total += it.precio + it.cantidad;
  }
  return total;
}

const carrito: Producto[] = [
  { nombre: "Cuaderno", precio: 10, cantidad: 2 },
  { nombre: "Lápiz", precio: 5.5, cantidad: 4 },
];
console.log("Total del carrito:", totalCarrito(carrito));
''',
            story="El carrito sumó precios con cantidades y además empezó en 1: el cliente pagó por un cuaderno fantasma.",
            bugs=2),
        hints=[
            "Define una `interface Producto` con nombre, precio y cantidad, y úsala como tipo del arreglo.",
            "Recorre el carrito con `for...of` y acumula el subtotal de cada ítem en una variable.",
            "`total += it.precio * it.cantidad;` con `let total = 0;` y devuelve `total`.",
        ]),
    "4.2": dict(
        piece=dict(layer='Modelo de datos', name='Estados del pedido', why='Limita el ciclo de vida de un pedido a estados válidos para que ninguno quede en el limbo.'),
        refactor=dict(
            story='El tablero de tareas funciona, pero sus funciones parecen una escalera de else anidados.',
            code=r'''type Estado = "pendiente" | "enProceso" | "hecho" | "cancelado";

function siguiente(e: Estado): Estado {
  if (e === "pendiente") {
    return "enProceso";
  } else {
    if (e === "enProceso") {
      return "hecho";
    } else {
      return e;
    }
  }
}

function esFinal(e: Estado): boolean {
  if (e === "hecho" || e === "cancelado") {
    return true;
  } else {
    return false;
  }
}

function avanzar(e: Estado, pasos: number): Estado {
  let r: Estado = e;
  let i = 0;
  while (i < pasos) {
    r = siguiente(r);
    i = i + 1;
  }
  return r;
}

function contarPorEstado(lista: Estado[]): Record<Estado, number> {
  const c: Record<Estado, number> = { pendiente: 0, enProceso: 0, hecho: 0, cancelado: 0 };
  for (let i = 0; i < lista.length; i++) {
    if (lista[i] === "pendiente") c.pendiente++;
    else if (lista[i] === "enProceso") c.enProceso++;
    else if (lista[i] === "hecho") c.hecho++;
    else c.cancelado++;
  }
  return c;
}

console.log(avanzar("pendiente", 2), esFinal("hecho"));
console.log(contarPorEstado(["hecho", "pendiente", "hecho"]));
''',
            smells=[
                'Cada transición de estado se escribe con if/else anidados en vez de describirse una sola vez.',
                'Un booleano se devuelve con un if/else que repite lo que ya dice la condición.',
                'Contar estados repite una rama por cada estado, y los nombres de una letra no dicen nada.',
            ],
            rules=[
                ('Sin else', r"else", 0, 0),
                ('Sin nombres de una letra', r"[a-z]", 0, 0),
                ('Sin recorrer por índice (lista[i])', r"lista\[", 0, 0),
                ('Sin while', r"while", 0, 0),
            ],
            solution=r'''type Estado = "pendiente" | "enProceso" | "hecho" | "cancelado";

const SIGUIENTE: Record<Estado, Estado> = {
  pendiente: "enProceso",
  enProceso: "hecho",
  hecho: "hecho",
  cancelado: "cancelado",
};

function siguiente(estado: Estado): Estado {
  return SIGUIENTE[estado];
}

function esFinal(estado: Estado): boolean {
  return estado === "hecho" || estado === "cancelado";
}

function avanzar(estado: Estado, pasos: number): Estado {
  let actual: Estado = estado;
  for (let paso = 0; paso < pasos; paso++) {
    actual = siguiente(actual);
  }
  return actual;
}

function contarPorEstado(lista: Estado[]): Record<Estado, number> {
  const conteo: Record<Estado, number> = { pendiente: 0, enProceso: 0, hecho: 0, cancelado: 0 };
  for (const estado of lista) {
    conteo[estado]++;
  }
  return conteo;
}

console.log(avanzar("pendiente", 2), esFinal("hecho"));
console.log(contarPorEstado(["hecho", "pendiente", "hecho"]));
'''),
        predict=dict(
            code=r'''type Est = "a" | "b" | "c";
const orden: Est[] = ["c", "a", "b"];
const sig = (e: Est): Est => (e === "a" ? "b" : "c");
console.log(orden.map(sig).join(""));
console.log(orden.indexOf("b"), orden.length);
console.log(typeof orden[0]);
''',
            options=["cbc\n2 3\nstring", "bcb\n2 3\nstring", "cbc\n1 3\nstring", "cbc\n2 3\nEst"],
            correct=0,
            why="Los tipos se borran al compilar: `typeof` en ejecución dice `string`, nunca `Est`. `map(sig)` convierte c→c, a→b, b→c y por eso el resultado es `cbc`."),
        sabotage=dict(
            code=r'''type Estado = "pendiente" | "enProceso" | "hecho";

function siguiente(e: Estado): Estado {
  if (e === "pendiente") return "hecho";
  return "hecho";
}

function esFinal(e: Estado): boolean {
  return e === "enProceso";
}

let e: Estado = "pendiente";
console.log(e, esFinal(e));
e = siguiente(e);
console.log(e, esFinal(e));
e = siguiente(e);
console.log(e, esFinal(e));
''',
            story="La tarea se saltó el paso intermedio y nadie la vio nunca en proceso, aunque juraba que estaba trabajando.",
            bugs=2),
        hints=[
            "Un `type` con tres textos literales limita los valores válidos.",
            "`siguiente` decide por el estado actual: pendiente pasa a enProceso; cualquier otro, a hecho.",
            "`esFinal(e)` devuelve `e === \"hecho\"`. Prueba los tres estados en orden.",
        ]),
    "5.1": dict(
        piece=dict(layer='Modelo de datos', name='Tipos de evento', why='Modela variantes distintas con una unión discriminada y obliga a manejarlas todas.'),
        predict=dict(
            code=r'''function f(v: number | string | null): string {
  if (typeof v === "number") return "n" + v.toFixed(1);
  if (v) return "s" + v.length;
  return "vacío";
}
console.log(f(2), f("hola"), f(""), f(null), f(0));
''',
            options=["n2 s4 vacío vacío n0.0", "n2.0 s4 vacío vacío vacío", "n2.0 s4 s0 vacío n0.0", "n2.0 s4 vacío vacío n0.0"],
            correct=3,
            why="Se comprueba el tipo number primero, así que el 0 entra ahí aunque sea falsy: da `n0.0`. El texto vacío y `null` sí son falsy y caen en `vacío`."),
        sabotage=dict(
            code=r'''type Forma =
  | { tipo: "circulo"; radio: number }
  | { tipo: "rectangulo"; ancho: number; alto: number };

function area(f: Forma): number {
  switch (f.tipo) {
    case "circulo": return Math.PI * f.radio;
    case "rectangulo": return f.ancho * f.alto;
  }
}

function formatearId(id: number | string): string {
  if (typeof id === "number") {
    return "ID-" + String(id).padStart(2, "0");
  }
  return id.trim().toUpperCase();
}

console.log(area({ tipo: "rectangulo", ancho: 3, alto: 4 }));
console.log(formatearId(7), formatearId("  ab-9 "));
''',
            story="El círculo olvidó elevar su radio al cuadrado y el ID de siete decidió que dos ceros era mucho lujo.",
            bugs=2),
        hints=[
            "Una unión discriminada: el campo `tipo` te dice qué otras propiedades existen.",
            "Un `switch` sobre `f.tipo` estrecha el tipo en cada `case`. Para `number | string` usa `typeof`.",
            "Círculo: `Math.PI * f.radio * f.radio`. Rectángulo: `f.ancho * f.alto`. Número: `padStart(3, \"0\")`.",
        ]),
    "5.2": dict(
        piece=dict(layer='Validación', name='Opcionales seguros', why='Maneja campos que pueden faltar sin que el sistema se caiga con undefined.'),
        incident=dict(
            story='Soporte: el listado de contactos se detiene al mostrar el dominio de Luis, que nunca dio su correo.',
            log="main.ts(4,10): error TS18048: 'u.correo' is possibly 'undefined'.",
            code=r'''interface Usuario { id: number; nombre: string; correo?: string }

function dominioDe(u: Usuario): string {
  return u.correo.split("@")[1].toLowerCase();
}

const usuarios: Usuario[] = [
  { id: 1, nombre: "Ana", correo: "ana@Mail.com" },
  { id: 2, nombre: "Luis" },
];
for (const u of usuarios) {
  console.log(u.nombre, dominioDe(u));
}
''',
            options=[
                'El tipo de retorno `string` es demasiado estricto; debería ser `any` para que compile.',
                '`split` devuelve un arreglo y el índice `[1]` no está permitido por el compilador.',
                '`correo` es opcional (`string | undefined`) y se usa sin comprobar que exista; hay que acotarlo con un `if` o `?.`.',
                'La interface `Usuario` está mal: todos los usuarios deben tener correo obligatorio.',
            ],
            correct=2,
            why='El compilador no confía en un campo opcional: puede ser `undefined`, y llamar a un método sobre `undefined` rompería en ejecución. Comprueba antes (`if (!u.correo) return null`) o encadena `u.correo?.split("@")[1]` y cubre el hueco con `?? "sin dominio"`.'),
        predict=dict(
            code=r'''interface U { nombre: string; tel?: string }
const u: U = { nombre: "Ana" };
console.log(u.tel?.length, u.tel ?? "n/a");
const lista: (U | undefined)[] = [u, undefined];
console.log(lista.map((x) => x?.nombre ?? "?").join(","));
const v: string = "";
console.log((v ?? "x") === "", v || "x");
''',
            options=["undefined n/a\nAna,?\nfalse x", "undefined n/a\nAna,undefined\ntrue x", "undefined n/a\nAna,?\ntrue x", "0 n/a\nAna,?\ntrue x"],
            correct=2,
            why="`?.` corta la cadena y da `undefined` si falta el valor. `??` solo reacciona a `null` o `undefined`, por eso el texto vacío se queda como está; `||` sí lo reemplaza porque `\"\"` es falsy."),
        sabotage=dict(
            code=r'''interface Usuario {
  id: number;
  nombre: string;
  correo?: string;
}

function buscarNombre(usuarios: Usuario[], id: number): string {
  return usuarios.find((u) => u.id !== id).nombre ?? "desconocido";
}

function correoDe(u: Usuario): string {
  return u.correo ?? "sin correo";
}

const lista: Usuario[] = [{ id: 1, nombre: "Ana", correo: "ana@mail.com" }, { id: 2, nombre: "Luis" }];
console.log(buscarNombre(lista, 2), correoDe(lista[1]));
console.log(buscarNombre(lista, 9));
''',
            story="El buscador encontró a todos menos a quien buscabas, y al que no existía le preguntó el nombre igual.",
            bugs=2),
        hints=[
            "`find` devuelve el elemento o `undefined`: el resultado puede faltar.",
            "Usa `?.nombre` para leer sin romperte y `?? \"desconocido\"` para el valor de reserva.",
            "`usuarios.find((u) => u.id === id)?.nombre ?? \"desconocido\"`. Para el correo: `u.correo ?? \"sin correo\"`.",
        ]),
    "6.1": dict(
        piece=dict(layer='Modelo de datos', name='Catálogo de tallas', why='Fija los valores permitidos y su precio con un Record y un enum en vez de textos sueltos.'),
        predict=dict(
            code=r'''enum Color { Rojo, Verde = 5, Azul }
console.log(Color.Rojo, Color.Verde, Color.Azul, Color[6]);
const precios: Record<string, number> = { a: 1 };
console.log(precios["a"], precios["b"]);
''',
            options=["0 1 2 Azul\n1 undefined", "0 5 6 undefined\n1 undefined", "0 5 6 Azul\n1 0", "0 5 6 Azul\n1 undefined"],
            correct=3,
            why="Un enum numérico continúa contando desde el último valor explícito: Azul vale 6, y `Color[6]` hace el camino inverso y devuelve `Azul`. Una clave que no existe en un `Record` da `undefined`."),
        sabotage=dict(
            code=r'''type Talla = "S" | "M" | "L";

const precios: Record<Talla, number> = { S: 10, M: 12, L: 15 };

function precioDe(t: Talla, cantidad: number): number {
  return precios[t] + cantidad;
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
    case Prioridad.Alta: return "Media";
  }
}

console.log(precioDe("M", 3), etiqueta(Prioridad.Alta));
''',
            story="El pedido de tres camisetas costó 15 dólares y la prioridad alta se sintió tan media que renunció.",
            bugs=2),
        hints=[
            "Un `Record<Talla, number>` asocia cada talla con un precio; un `enum` nombra los números.",
            "`precioDe` multiplica el precio de la talla por la cantidad. `etiqueta` usa un `switch` sobre el enum.",
            "`precios[t] * cantidad` y un `case` por cada miembro: Baja, Media y Alta.",
        ]),
    "6.2": dict(
        piece=dict(layer='Servicio (clases)', name='Cuenta con historial', why='Encapsula el saldo y su historial en una clase que solo se modifica por métodos con reglas.'),
        predict=dict(
            code=r'''class A {
  constructor(public readonly n: number, private x = 1) {}
  mas(): number { return this.n + this.x; }
}
const a = new A(5);
const b = new A(5, 10);
console.log(a.mas(), b.mas());
console.log(a.n === b.n, a === b, Object.keys(a).join());
''',
            options=["6 15\ntrue false n,x", "5 15\ntrue false n,x", "6 15\ntrue true n,x", "6 15\ntrue false n"],
            correct=0,
            why="Los modificadores en el constructor crean y asignan las propiedades. `private` no impide verlas en ejecución: `Object.keys` lista `n` y `x`. Dos instancias distintas nunca son `===`, aunque tengan los mismos datos."),
        sabotage=dict(
            code=r'''class CuentaBancaria {
  private saldo: number;

  constructor(public readonly titular: string, saldoInicial: number) {
    this.saldo = saldoInicial;
  }

  depositar(monto: number): void {
    if (monto <= 0) {
      throw new Error("Monto inválido");
    }
    this.saldo = monto;
  }

  retirar(monto: number): boolean {
    if (monto <= 0 || monto > this.saldo) {
      return false;
    }
    this.saldo += monto;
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
            story="Cada depósito borró el saldo anterior y cada retiro lo aumentó: la cuenta de Ana es ahora un misterio contable.",
            bugs=2),
        hints=[
            "Una clase con `private saldo` y métodos que validan antes de cambiarlo.",
            "`depositar` lanza un error si el monto no es positivo; `retirar` devuelve `false` si no alcanza.",
            "`this.saldo += monto` al depositar, `this.saldo -= monto` al retirar y un método `saldoActual()`.",
        ]),
    "7.1": dict(
        piece=dict(layer='Servicio (clases)', name='Colecciones genéricas', why='Reutiliza la misma estructura (pila, listas) para cualquier tipo de dato sin perder los tipos.'),
        predict=dict(
            code=r'''function ultimo<T>(xs: T[]): T | undefined {
  return xs[xs.length - 1];
}
const a = ultimo([1, 2, 3]);
const b = ultimo<string>([]);
console.log(a, b);
console.log(ultimo(["x", "y"]), [1].length);
''',
            options=["1 undefined\ny 1", "3 undefined\ny 1", "3 null\ny 1", "3 undefined\nx 1"],
            correct=1,
            why="`T` se infiere de lo que pasas: `number` en el primer caso. En un arreglo vacío no hay último elemento y `xs[-1]` da `undefined`, por eso el tipo de retorno incluye `undefined`."),
        sabotage=dict(
            code=r'''function primero<T>(xs: T[]): T | undefined {
  return xs[1];
}

class Pila<T> {
  private items: T[] = [];

  apilar(x: T): void {
    this.items.push(x);
  }

  desapilar(): T | undefined {
    return this.items.shift();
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
            story="La pila empezó a sacar desde el fondo y el que llegó primero salió primero. Una pila con complejo de cola.",
            bugs=2),
        hints=[
            "Un genérico `<T>` conecta el tipo de entrada con el de salida.",
            "`primero` devuelve `xs[0]` y puede ser `undefined`. En la `Pila<T>` guarda un arreglo de `T`.",
            "`apilar` usa `push` y `desapilar` usa `pop`; `tamano` devuelve `this.items.length`.",
        ]),
    "7.2": dict(
        piece=dict(layer='Servicio (clases)', name='Actualizaciones inmutables', why='Cambia un registro devolviendo uno nuevo y tipado, sin alterar el original.'),
        predict=dict(
            code=r'''interface U { id: number; n: string; c: string }
const u: U = { id: 1, n: "Ana", c: "a@x" };
const p: Partial<U> = { n: "Luis" };
const m = { ...u, ...p };
const k: Pick<U, "id"> = { id: m.id };
console.log(m.n, m.c, JSON.stringify(k));
console.log(Object.keys({ ...u, c: undefined }).length);
''',
            options=["Ana a@x {\"id\":1}\n3", "Luis a@x {\"id\":1}\n2", "Luis a@x {\"id\":1}\n3", "Luis undefined {\"id\":1}\n3"],
            correct=2,
            why="En un spread gana el último: `p` sobreescribe solo `n`, y `c` se conserva. Si una propiedad se pone explícitamente en `undefined`, la clave sigue existiendo: siguen siendo 3."),
        sabotage=dict(
            code=r'''interface Usuario {
  id: number;
  nombre: string;
  correo: string;
}

function actualizar(u: Usuario, cambios: Partial<Usuario>): Usuario {
  return { ...cambios, ...u };
}

function resumen(u: Usuario): Pick<Usuario, "id" | "nombre"> {
  return { id: u.id, nombre: u.nombre };
}

function contarPalabras(texto: string): Record<string, number> {
  const cuenta: Record<string, number> = {};
  for (const p of texto.toLowerCase().split(/\s+/)) {
    if (p === "") continue;
    cuenta[p] = 1;
  }
  return cuenta;
}

const u: Usuario = { id: 1, nombre: "Ana", correo: "a@mail.com" };
console.log(actualizar(u, { correo: "nuevo@mail.com" }), resumen(u));
console.log(contarPalabras("a b a"));
''',
            story="El usuario pidió cambiar su correo y el sistema, muy servicial, se quedó con el correo de antes.",
            bugs=2),
        hints=[
            "`Partial<T>` hace opcionales todas las propiedades; `Pick` elige solo algunas.",
            "Para actualizar mezcla el original con los cambios usando spread. El orden decide quién gana.",
            "`{ ...u, ...cambios }` y, para contar, `cuenta[p] = (cuenta[p] ?? 0) + 1`.",
        ]),
    "8.1": dict(
        piece=dict(layer='Validación', name='Guardia de la API', why='Comprueba en ejecución que el JSON externo tiene la forma prometida antes de confiar en él.'),
        predict=dict(
            code=r'''interface A { n: string }
const j = '{"n":"x","extra":1}';
const o = JSON.parse(j) as A;
console.log(o.n, (o as unknown as { extra: number }).extra);
const num = JSON.parse("5") as string;
console.log(typeof num, num + 1);
''',
            options=["x undefined\nnumber 6", "x 1\nstring 51", "x 1\nnumber 51", "x 1\nnumber 6"],
            correct=3,
            why="`as` solo le miente al compilador: no convierte nada. `JSON.parse(\"5\")` sigue siendo el número 5 aunque TypeScript crea que es `string`, y en ejecución `5 + 1` da 6."),
        sabotage=dict(
            code=r'''interface UsuarioApi {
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
  return usuarios.filter((u) => !u.active).map((u) => u.email);
}

const ejemplo = '[{"id":1,"name":"Ana","email":"a@x.com","active":true},{"id":2,"name":"Luis","email":"l@x.com","active":false}]';
nombresActivos(ejemplo).then((nombres) => console.log("Activos:", nombres));
''',
            story="La lista de usuarios activos solo trae a los inactivos, y encima los muestra por su correo.",
            bugs=2),
        hints=[
            "La API entrega JSON: conviértelo con `JSON.parse` y descríbelo con una `interface`.",
            "Una función `async` puede esperar con `await`; luego filtra los usuarios activos y quédate con el nombre.",
            "`usuarios.filter((u) => u.active).map((u) => u.name)` devuelve un `Promise<string[]>`.",
        ]),
    "8.2": dict(
        piece=dict(layer='Contrato de API', name='Manejador de rutas', why='Recibe peticiones tipadas, elige la ruta y responde con un estado HTTP y un cuerpo.'),
        predict=dict(
            code=r'''function esObj(x: unknown): boolean {
  return typeof x === "object" && x !== null;
}
console.log(esObj(null), esObj([]), esObj({}), esObj("a"));
console.log(typeof null, typeof [], Array.isArray([]));
''',
            options=["false true true false\nobject object true", "true true true false\nobject object true", "false false true false\nobject object true", "false true true false\nnull object true"],
            correct=0,
            why="`typeof null` es `\"object\"` (error histórico), por eso hay que descartar `null` aparte. Los arreglos también son `\"object\"`; para distinguirlos existe `Array.isArray`."),
        sabotage=dict(
            code=r'''interface Peticion {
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
    if (titulo !== null) {
      return { estado: 400, cuerpo: "Cuerpo inválido" };
    }
    const nueva: Tarea = { id: siguienteId++, titulo, hecha: false };
    tareas.push(nueva);
    return { estado: 200, cuerpo: nueva };
  }
  return { estado: 404, cuerpo: "No encontrado" };
}

console.log(manejar({ metodo: "GET", ruta: "/tareas" }));
console.log(manejar({ metodo: "GET", ruta: "/otra" }));
''',
            story="El servidor rechazó todos los títulos válidos y a los inválidos les dio un abrazo con estado 200.",
            bugs=2),
        hints=[
            "Con `unknown` no puedes leer nada sin comprobar antes: estrecha con `typeof` y `in`.",
            "`tituloDe` devuelve el título o `null`; el POST responde 400 si es `null` y 201 si se crea la tarea.",
            "GET `/tareas`: 200 con la lista; POST válido: 201 y `push`; cualquier otra ruta: 404.",
        ]),
    "8.3": dict(
        piece=dict(layer='Servicio (clases)', name='Inventario de la bodega', why='Junta modelo, reglas y errores en una clase que el backend usa como su fuente de verdad.'),
        predict=dict(
            code=r'''type Cat = "a" | "b";
const items: { c: Cat; v: number }[] = [
  { c: "a", v: 2 }, { c: "b", v: 3 }, { c: "a", v: 4 },
];
const acc: Record<string, number> = {};
for (const it of items) acc[it.c] = (acc[it.c] ?? 0) + it.v;
console.log(acc);
console.log(items.filter((i) => i.c === "a").length);
''',
            options=["{ a: 4, b: 3 }\n2", "{ a: 3, b: 6 }\n2", "{ a: 6, b: 3 }\n3", "{ a: 6, b: 3 }\n2"],
            correct=3,
            why="El acumulador agrupa por categoría: `a` suma 2 + 4 = 6 y `b` vale 3. El `filter` cuenta cuántos ítems son de la categoría `a`: 2 elementos, no 3."),
        sabotage=dict(
            code=r'''type Categoria = "comida" | "ropa" | "tecnologia";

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
      existente.cantidad = item.cantidad;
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
      total += it.precio;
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
            story="Las manzanas nuevas pisaron a las viejas y el inventario valuó cada producto como si hubiera una sola unidad.",
            bugs=2),
        hints=[
            "Un `type` para las categorías, una `interface` para el ítem y una clase `Inventario`.",
            "Si el producto ya existe, suma la cantidad; si no, agrégalo. El valor total es precio por cantidad.",
            "`valorPorCategoria` usa `Record<string, number>` con `(acumulado[c] ?? 0) + precio * cantidad`.",
        ]),
}


# ===================================================================== ENDURECIMIENTO (GUIA_EXIGENCIA)
# Pistas que orientan sin regalar (concepto → estrategia → una idea clave) y sabotajes hechos sobre las soluciones
# actuales: cada (viejo, nuevo) se aplica a la solución de la lección, así el bug siempre sigue a la misión.
_HINTS_NUEVAS = {
    "1.1": [
        "`prompt` puede devolver `null`, así que su tipo es `string | null`, no `string`. Tienes que convertirlo antes de anotarlo como `string`.",
        "Lee dos veces con `prompt`, deja cada resultado en una constante anotada, y arma las cuatro líneas: dos con plantilla o `+`, una con tres valores y una con `.length`.",
        "El operador `??` entrega un valor de respaldo cuando lo de la izquierda es `null`: `prompt(\"...\") ?? \"\"`.",
    ],
    "1.2": [
        "`prompt` entrega texto: para hacer cuentas necesitas números, y las constantes de dinero y cantidades deben declararse con tipo `number`.",
        "Lee precio y unidades, conviértelos, calcula en orden: subtotal, impuesto, total, y al final el precio por unidad (que parte del total, no del subtotal).",
        "`Number(texto ?? \"0\")` convierte y evita el `null` en un solo paso.",
    ],
    "1.3": [
        "Una sola línea de salida contiene tres números: la misma lectura se transforma con dos fórmulas distintas.",
        "Convierte el texto a número primero; después calcula F y K en constantes separadas y arma la línea con una plantilla de texto.",
        "Si `prompt` devuelve `null`, `?? \"0\"` te deja trabajar con cero sin romper el tipo.",
    ],
    "2.1": [
        "Febrero depende de una regla de divisibilidad; los demás meses solo dependen de listas fijas. Un `switch` agrupa bien los meses con el mismo resultado.",
        "Primero decide si el año es bisiesto con `%` y `&&`/`||`; luego, en el `switch`, reúne los meses de 30 días, los de 31 y deja un `default` para lo inválido.",
        "Los casos apilados sin `break` (`case 4: case 6: ...`) comparten el mismo `return`; el `default` cubre los meses fuera de 1 a 12 y los no enteros.",
    ],
    "2.2": [
        "Necesitas dos cosas a la vez: decidir qué imprimir en cada vuelta y llevar la cuenta de cuántas veces ocurrió cada palabra.",
        "Un contador por palabra, inicializado en 0 y anotado como `number`; el orden de las comprobaciones importa, porque 15 también es múltiplo de 3 y de 5.",
        "Pregunta primero por el múltiplo de ambos (15) antes que por 3 o por 5, e incrementa el contador correspondiente en la misma rama.",
    ],
    "3.1": [
        "Sin `Math.min`/`Math.max`, el mínimo y el máximo se encuentran comparando cada nota con el mejor candidato hasta ese momento.",
        "Lee las notas a un `number[]`, recorre una vez para mínimo, máximo y suma, calcula el promedio y recorre otra vez contando las que lo superan estrictamente.",
        "Parte de `notas[0]` como candidato inicial (no de 0: las notas pueden ser negativas).",
    ],
    "3.2": [
        "Un número primo solo se divide entre 1 y entre sí mismo. Factorizar es dividir una y otra vez por el menor divisor posible.",
        "Para `esPrimo` basta probar divisores hasta la raíz cuadrada; para `factorizar` recorre divisores crecientes y, mientras uno divida al resto, anótalo y divide.",
        "Si al terminar el resto es mayor que 1, ese resto también es un factor primo.",
    ],
    "4.1": [
        "Una propiedad opcional (`descuento?`) puede ser `undefined`: el compilador te obliga a decidir qué valor usar cuando falta.",
        "Haz `subtotal` primero y reutilízalo en `totalCarrito`; en `masCaro` guarda el mejor candidato visto y compara solo el precio unitario.",
        "`p.descuento ?? 0` resuelve la propiedad opcional; el porcentaje restante es `100 - descuento`.",
    ],
    "4.2": [
        "Una unión de literales es un conjunto cerrado de valores; `Record<Estado, number>` obliga a que el objeto tenga **todas** esas claves.",
        "`avanzar` es repetir `siguiente` en un bucle; `contarPorEstado` empieza con un objeto con las cuatro claves en 0 y suma una vuelta por elemento.",
        "Con pasos ≤ 0 el bucle simplemente no se ejecuta y devuelves el estado de partida.",
    ],
    "5.1": [
        "En una unión discriminada, la propiedad `tipo` le dice al compilador qué otras propiedades existen en cada rama; con `number | string` usa `typeof`.",
        "Un `switch (f.tipo)` por función, con un `case` por forma y un `return` en cada uno; para el id, primero `typeof`, y dentro de cada rama sus validaciones.",
        "Para rellenar con ceros a la izquierda existe `String(n).padStart(3, \"0\")`; para recortar espacios, `trim()`.",
    ],
    "5.2": [
        "`find` devuelve `T | undefined` y una propiedad opcional también puede faltar: la cadena `?.` y el `??` son tus herramientas sin trucos.",
        "`buscarNombre` y `correoDe` caben en una línea cada una; para `dominioDe` separa el correo por `@` y decide qué haces si no hay al menos dos partes.",
        "`(u.correo ?? \"\").split(\"@\")` te da un arreglo seguro; el dominio es lo que queda después de la última `@`, en minúsculas.",
    ],
    "6.1": [
        "`Record<Talla, number>` asocia cada talla con su precio; un `enum` numérico cuenta desde el último valor explícito.",
        "`precioDe` calcula el total y aplica el descuento solo cuando corresponde; `desdeNumero` y `mayorPrioridad` devuelven `undefined` en los casos sin respuesta.",
        "Como los miembros del enum son números, comparar prioridades es comparar con `>`; arranca `mayorPrioridad` con `undefined` y pregunta por él antes de comparar.",
    ],
    "6.2": [
        "`private` y `readonly` son reglas de tipos: el compilador las vigila. El historial es una lista interna que nunca debe escaparse directamente.",
        "Registra un texto en el historial cada vez que el saldo cambia de verdad; `transferir` puede apoyarse en `retirar` y `depositar`.",
        "Devuelve `[...this.historial]` en `movimientos()` para entregar una copia, y valida en el constructor antes de guardar el saldo.",
    ],
    "7.1": [
        "Un genérico `<T>` es un hueco para un tipo que se decide al llamar a la función: así una sola `primero` sirve para números, textos y objetos.",
        "Empieza por `primero`/`ultimo` (acceso por índice), sigue con `emparejar<A, B>` (un bucle hasta el largo menor) y termina con la clase, que guarda un `T[]` privado.",
        "El tope de la pila es el último elemento del arreglo interno: `desapilar` saca justo ese y `ver` lo mira sin sacarlo.",
    ],
    "7.2": [
        "Los utility types derivan tipos nuevos de uno existente: `Partial` hace todo opcional, `Pick` elige claves, `Omit` las quita y `Readonly` las congela.",
        "`actualizar` combina dos objetos en uno nuevo; `congelar` copia y congela; `contarPalabras` extrae palabras con una expresión regular y acumula en un `Record`.",
        "Para extraer solo letras y dígitos (con tildes) sirve `match(/[\\p{L}\\p{N}]+/gu) ?? []`.",
    ],
    "8.1": [
        "Los datos que vienen de fuera (JSON, red) no tienen tipo garantizado. `JSON.parse` devuelve `any`, así que hay que tratarlo como `unknown` y comprobarlo.",
        "Escribe primero el type guard `esUsuarioApi`; luego, en la función async, espera, intenta convertir con `try/catch`, verifica que sea arreglo y filtra con el guard.",
        "Un type guard devuelve `x is UsuarioApi`; dentro de un `for` con `if (esUsuarioApi(d) && d.active)` el compilador ya sabe el tipo de `d`.",
    ],
    "8.2": [
        "Piensa en el servidor como una cadena de preguntas: ¿qué método? ¿qué ruta? ¿el cuerpo es válido? Cada respuesta lleva su código de estado.",
        "Maneja primero las rutas fijas (`/tareas`), luego las que llevan un id; valida el cuerpo con comprobaciones de `unknown` y solo gasta un id cuando la tarea es válida.",
        "Una expresión regular como `/^\\/tareas\\/(\\d+)$/` extrae el id de la ruta y descarta las rutas mal formadas de una vez.",
    ],
    "8.3": [
        "Define primero los tipos (`Categoria`, `Item`) y deja que guíen los métodos: casi todo el trabajo es recorrer la lista privada.",
        "`agregar` valida y luego suma o inserta; `quitar` valida, resta y limpia el ítem si queda en 0; `bajoStock` filtra, mapea y ordena.",
        "`Partial<Record<Categoria, number>>` describe un objeto con solo algunas categorías: `acumulado[c] = (acumulado[c] ?? 0) + valor`.",
    ],
}

_SABOTAJES = {
    "1.1": ([('const meta: string = prompt("Meta secreta: ") ?? "";', 'const meta: string = prompt("Meta secreta: ");'),
             ("nombre.length)", "nombre.length + 1)")],
            "Un gremlin dejó que `prompt` entregara un `null` sin avisar y cambió el conteo de letras. El compilador llamó a la policía."),
    "1.2": ([("const subtotal: number = precio * unidades;", "const subtotal: number = precio + unidades;"),
             ("Cada unidad cuesta: ${total / unidades}", "Cada unidad cuesta: ${subtotal / unidades}")],
            "El contador sumó en lugar de multiplicar y olvidó el IVA al repartir. Los gadgets salen regalados."),
    "1.3": ([("celsius * 9 / 5 + 32", "celsius * 5 / 9 + 32"), ("celsius + 273.15", "celsius + 273")],
            "Alguien invirtió la fórmula y redondeó el cero absoluto. Los termómetros están desconcertados."),
    "2.1": ([("|| anio % 400 === 0", "|| anio % 200 === 0"), ("    case 9:\n    case 11:\n      return 30;", "    case 9:\n      return 30;")],
            "El calendario perdió noviembre y confunde los siglos. Los reyes llegan tarde a todo."),
    "2.2": ([("i <= n", "i < n"), ('console.log("FizzBuzz");\n    fizzbuzz++;', 'console.log("FizzBuzz");\n    fizz++;')],
            "El marcador cuenta mal los FizzBuzz y el último número se queda sin turno."),
    "3.1": ([("let min: number = notas[0];", "let min: number = 0;"), ("if (nota > promedio)", "if (nota >= promedio)")],
            "El mínimo nunca baja de cero y el promedio cuenta de más. Los alumnos celebran sin motivo."),
    "3.2": ([("if (n < 2) return false;", "if (n < 1) return false;"), ("d * d <= resto", "d * d < resto")],
            "El 1 ahora se cree primo y los cuadrados perfectos se escapan de la factorización."),
    "4.1": ([("(100 - porcentaje)", "porcentaje"), ("it.precio > mejor.precio", "it.cantidad > mejor.cantidad")],
            "El descuento se aplica al revés y el producto más caro se elige por cantidad. La caja quebró."),
    "4.2": ([('  if (e === "enProceso") return "hecho";\n', ""), ('return e === "hecho" || e === "cancelado";', 'return e === "hecho";')],
            "Las tareas en proceso nunca terminan y las canceladas se quedan esperando. El tablero está atascado."),
    "5.1": ([("(f.base * f.altura) / 2", "f.base * f.altura"), ('padStart(3, "0")', 'padStart(2, "0")')],
            "Los triángulos crecieron al doble y los ids perdieron un cero."),
    "5.2": ([("return partes[partes.length - 1].toLowerCase();", "return partes[partes.length - 1];"),
             ("u.correo === undefined", "u.correo !== undefined")],
            "La agenda lista a los que sí tienen correo y los dominios conservan sus mayúsculas."),
    "6.1": ([("cantidad >= 10", "cantidad > 10"), ("if (n === 3) return Prioridad.Alta;", "if (n === 3) return Prioridad.Media;")],
            "El descuento llega una unidad tarde y el 3 ya no es urgente."),
    "6.2": ([("monto > this.saldo", "monto >= this.saldo"), ("    this.historial.push(`retiro ${monto}`);\n", "")],
            "El banco no deja vaciar la cuenta y los retiros se olvidaron de apuntarse en el historial."),
    "7.1": ([("Math.min(a.length, b.length)", "Math.max(a.length, b.length)"), ("return this.items.pop();", "return this.items.shift();")],
            "Las parejas se inventan compañeros que no existen y la pila saca por el lado equivocado."),
    "7.2": ([("return { ...u, ...cambios };", "Object.assign(u, cambios);\n  return u;"), ("return Object.freeze({ ...u });", "return u;")],
            "`actualizar` pisa al original y `congelar` dejó la puerta abierta."),
    "8.1": ([('typeof o.active === "boolean"', 'typeof o.active === "string"'),
             ('throw new Error("JSON inválido");\n  }\n  const nombres', 'return [];\n  }\n  const nombres')],
            "El validador exige textos donde van booleanos y los JSON que no son arreglos se tragan el error."),
    "8.2": ([("id: siguienteId++", "id: tareas.length + 1"), ('t.trim() !== ""', 't !== ""')],
            "Los ids se reciclan al eliminar y los títulos de puros espacios entran como válidos."),
    "8.3": ([("cantidad > it.cantidad", "cantidad >= it.cantidad"), ("it.cantidad < minimo", "it.cantidad <= minimo")],
            "La bodega no deja sacar el último lote y alarma por stock que no está bajo."),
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


# ---- Pilares completos (incident, decide, refactor) para las 18 lecciones: se añaden solo los que faltan.
_PILARES_NUEVOS = {
    "1.1": dict(
        incident=dict(
            story='Soporte: al abrir la credencial secreta, la consola se niega a arrancar y nadie entiende por qué.',
            log=r'''main.ts(1,7): error TS2322: Type 'string | null' is not assignable to type 'string'.
  Type 'null' is not assignable to type 'string'.''',
            code=r'''const nombre: string = prompt("Nombre del agente: ");
console.log("Hola, " + nombre);
console.log("Letras en tu nombre:", nombre.length);
''',
            options=['La anotación `: string` es demasiado estricta: lo correcto sería quitarla y dejar que TypeScript infiera.',
                '`prompt` devuelve `string | null` (null si el usuario cancela) y se guardó en un `string` sin tratar el `null`; falta `?? ""`.',
                'El texto del `prompt` termina en dos puntos y espacio, y eso confunde al compilador.',
                '`length` solo existe en los arreglos, no en los `string`.'],
            correct=1,
            why='El compilador no te deja guardar un posible `null` en un `string`, porque `nombre.length` explotaría en ejecución. Arréglalo con `prompt(...) ?? ""` y, si el nombre vacío no es válido, comprueba `nombre === ""` antes de seguir.'),
        decide=dict(
            kind='edge',
            q='El usuario pulsa Cancelar en tu `prompt("Nombre del agente: ")` y recibes `null`. Quieres seguir con un `string`. ¿Qué haces?',
            options=['Escribir `nombre!` para que el compilador se calle; si es null, ya veremos.',
                'Convertirlo con `as string`: así TypeScript acepta el valor tal cual.',
                'Usar `?? ""` y luego tratar el texto vacío como "sin respuesta" antes de continuar.',
                'Imprimir `String(nombre)`: así nunca falla.'],
            correct=2,
            why='`!` y `as` solo callan al compilador: el `null` sigue ahí y luego rompe. `String(null)` no falla, pero te saluda con "Hola, null". Con `?? ""` obtienes un `string` real y decides qué hacer con el vacío. Cambiaría si quisieras distinguir "cancelé" de "dejé el campo vacío": ahí conviene conservar el `null` y ramificar.'),
        refactor=dict(
            story='La credencial funciona, pero el programa parece escrito con prisa y con letras sueltas.',
            code=r'''const a: string = prompt("Nombre del agente: ") ?? "";
const b: string = prompt("Meta secreta: ") ?? "";
console.log("Hola, " + a);
console.log("Meta: " + b);
console.log(a, "->", b);
console.log("Letras en tu nombre: " + a.length);
''',
            smells=['Los nombres de una letra no dicen qué guardan.',
                'Los mensajes se arman pegando pedazos de texto con el operador de suma.'],
            rules=[('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0),
                   ('Sin concatenar texto con +', r'''\+\s*[\"']|[\"']\s*\+''', 0, 0),
                   ('Mensajes con plantilla ${...}', r'''\$\{''', 3, 99)],
            solution=r'''const nombre: string = prompt("Nombre del agente: ") ?? "";
const meta: string = prompt("Meta secreta: ") ?? "";
console.log(`Hola, ${nombre}`);
console.log(`Meta: ${meta}`);
console.log(nombre, "->", meta);
console.log(`Letras en tu nombre: ${nombre.length}`);
'''),
    ),
    "1.2": dict(
        incident=dict(
            story='Soporte: la caja registradora dice "descuadrada" aunque 3 unidades de 0.1 valen justo 0.3.',
            log=r'''Precio: 0.1
Unidades: 3
Total: 0.30000000000000004
Caja descuadrada''',
            code=r'''const precio: number = Number(prompt("Precio: ") ?? "0");
const unidades: number = Number(prompt("Unidades: ") ?? "1");
const total: number = precio * unidades;
console.log(`Total: ${total}`);
console.log(total === 0.3 ? "Caja cuadrada" : "Caja descuadrada");
''',
            options=['`Number` lee mal los decimales con punto; hay que usar `parseInt`.',
                'El operador `===` solo sirve con enteros; con decimales hay que usar `==`.',
                'La constante `total` se declaró con `const` y por eso queda con basura.',
                'Los decimales se guardan en binario y 0.1 por 3 no da exactamente 0.3, así que `===` falla; hay que redondear, comparar con tolerancia o trabajar en centavos.'],
            correct=3,
            why='Es el clásico del punto flotante: 0.1 no tiene representación exacta en binario y el producto arrastra un residuo diminuto. Para dinero, guarda centavos enteros (`Math.round(precio / 0.01)`) o compara con `Math.abs(a - b) < 0.005`.'),
        decide=dict(
            kind='tradeoff',
            q='Tu tienda suma precios con decimales todo el día y compara totales con lo que dice la caja. ¿Cómo guardas el dinero?',
            options=['En centavos enteros, y conviertes a pesos solo al mostrar.',
                'En `number` decimales normales: el error es tan pequeño que nunca importa.',
                'En `string`, para no perder ni un decimal.',
                'En `number` decimales, pero comparando siempre con `===` para ser estrictos.'],
            correct=0,
            why='Los enteros son exactos y las sumas no acumulan residuos, así que `===` es fiable. El costo: convertir al entrar y al salir. Los decimales con redondeo al final (`toFixed(2)`) bastan para un cálculo suelto que solo se muestra; para saldos, comparaciones y contabilidad, centavos.'),
        refactor=dict(
            story='La tienda de gadgets cobra bien, pero la misma multiplicación aparece en cada línea y nadie sabe qué es `p`.',
            code=r'''const IVA: number = 0.15;
const p: number = Number(prompt("Precio: ") ?? "0");
const u: number = Number(prompt("Unidades: ") ?? "1");
console.log("Subtotal: " + p * u);
console.log("IVA: " + p * u * IVA);
console.log("Total: " + (p * u + p * u * IVA));
console.log("Cada unidad cuesta: " + (p * u + p * u * IVA) / u);
''',
            smells=['La multiplicación precio por unidades se repite en cada línea.',
                'Los nombres de una letra esconden qué es cada dato.',
                'Los resultados intermedios no tienen nombre.'],
            rules=[('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0),
                   ('Cada cuenta se hace una sola vez (a lo sumo 2 multiplicaciones)', r'''\*''', 0, 2),
                   ('Resultados con nombre: subtotal, impuesto y total', r'''\bconst\s+(?:subtotal|impuesto|total)\b''', 3, 3)],
            solution=r'''const IVA: number = 0.15;
const precio: number = Number(prompt("Precio: ") ?? "0");
const unidades: number = Number(prompt("Unidades: ") ?? "1");

const subtotal: number = precio * unidades;
const impuesto: number = subtotal * IVA;
const total: number = subtotal + impuesto;

console.log(`Subtotal: ${subtotal}`);
console.log(`IVA: ${impuesto}`);
console.log(`Total: ${total}`);
console.log(`Cada unidad cuesta: ${total / unidades}`);
'''),
    ),
    "1.3": dict(
        incident=dict(
            story='Soporte: un usuario escribió "hace frio" y la estación meteorológica mostró NaN por todos lados.',
            log=r'''Grados Celsius: hace frio
NaN °C = NaN °F''',
            code=r'''const respuesta: string | null = prompt("Grados Celsius: ");
const celsius: number = Number(respuesta ?? "0");
const fahrenheit: number = celsius * 9 / 5 + 32;
console.log(`${celsius} °C = ${fahrenheit} °F`);
''',
            options=['`Number("hace frio")` devuelve NaN y nadie lo comprueba: falta validar con `Number.isNaN` antes de calcular.',
                'Se usó `Number` en vez de `parseFloat`, que es el único que entiende los grados.',
                'La fórmula de Fahrenheit está mal escrita y por eso todo sale NaN.',
                'El operador `??` convierte cualquier texto en cero y deja el resultado indefinido.'],
            correct=0,
            why='`Number` no lanza error con texto raro: devuelve NaN, que contamina todo cálculo posterior sin avisar. Revisa `Number.isNaN(celsius)` justo después de convertir y pide el dato de nuevo. Ojo: `Number("")` da 0, no NaN, así que el vacío también hay que tratarlo aparte.'),
        decide=dict(
            kind='edge',
            q='Validas la temperatura con `Number(texto)`. ¿Qué entradas se te escapan si solo compruebas `Number.isNaN(celsius)`?',
            code=r'''const celsius: number = Number(texto);
if (Number.isNaN(celsius)) { /* pedir de nuevo */ }
''',
            options=['Ninguna: NaN cubre todos los casos inválidos.',
                'El texto con decimales, que `Number` nunca acepta.',
                'Los números negativos, que `Number` convierte en NaN.',
                'El texto vacío o solo espacios: `Number("")` da 0, así que pasa como si el usuario hubiera escrito 0.'],
            correct=3,
            why='`Number("")` y `Number("   ")` valen 0, no NaN. Añade `texto.trim() === ""` a la validación. Cambiaría si en tu dominio 0 grados fuera un valor imposible o si quisieras un valor por defecto para el vacío.'),
        refactor=dict(
            story='La estación calcula bien, pero las letras sueltas y los mensajes pegados la hacen ilegible.',
            code=r'''const r: string | null = prompt("Grados Celsius: ");
const c: number = Number(r ?? "0");
const f: number = c * 9 / 5 + 32;
const k: number = c + 273.15;
console.log(c + " °C = " + f + " °F = " + k + " K");
''',
            smells=['Los nombres de una letra no dicen qué magnitud guardan.',
                'La salida se arma pegando textos y números con el operador de suma.'],
            rules=[('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0),
                   ('Sin concatenar texto con +', r'''\+\s*[\"']|[\"']\s*\+''', 0, 0),
                   ('Salida con plantilla ${...}', r'''\$\{''', 3, 99)],
            solution=r'''const respuesta: string | null = prompt("Grados Celsius: ");
const celsius: number = Number(respuesta ?? "0");
const fahrenheit: number = celsius * 9 / 5 + 32;
const kelvin: number = celsius + 273.15;
console.log(`${celsius} °C = ${fahrenheit} °F = ${kelvin} K`);
'''),
    ),
    "2.1": dict(
        incident=dict(
            story='Soporte: el planificador de turnos agenda guardias el 30 de febrero y el 31 de abril.',
            log='30 30 31',
            code=r'''function diasDelMes(mes: number, anio: number): number {
  let dias = 31;
  switch (mes) {
    case 2:
      dias = anio % 4 === 0 ? 29 : 28;
    case 4:
    case 6:
    case 9:
    case 11:
      dias = 30;
  }
  return dias;
}
console.log(diasDelMes(2, 2024), diasDelMes(4, 2024), diasDelMes(1, 2024));
''',
            options=['Falta el `default` del `switch`, por eso se queda con el valor inicial.',
                'Los `case` seguidos no se pueden agrupar en TypeScript.',
                'El `case 2` no termina con `break` ni `return`: cae (fall through) en el bloque de los meses de 30 días y pisa su resultado.',
                'El año bisiesto se calcula mal: 2024 no es divisible entre 4.'],
            correct=2,
            why='Un `switch` sigue ejecutando los `case` de abajo hasta toparse con `break` o `return`. Febrero termina asignando 30. Pon `return` en cada rama (o un `break` tras cada bloque) y el problema desaparece.'),
        decide=dict(
            kind='tradeoff',
            q='Necesitas los días de cada mes. ¿Cómo lo escribes?',
            options=['Un `switch` con 12 `case`, cada uno con su `return`.',
                'Un arreglo con los 12 valores y un `if` aparte solo para febrero bisiesto.',
                'Una cadena de `if/else if` con una condición por mes.',
                'Una función recursiva que resta días hasta llegar al mes.'],
            correct=1,
            why='Los datos que son una tabla se guardan como tabla: el arreglo es corto, no se puede olvidar un `break` y la única regla (febrero) queda aislada. El `switch` gana cuando cada rama hace algo distinto, no cuando solo devuelve un número.'),
        refactor=dict(
            story='El calendario funciona, pero es una escalera de condiciones donde el bisiesto está enterrado.',
            code=r'''function diasDelMes(mes: number, anio: number): number {
  if (mes !== Math.floor(mes) || mes < 1 || mes > 12) {
    return 0;
  } else {
    if (mes === 2) {
      if (anio % 4 === 0 && anio % 100 !== 0) {
        return 29;
      } else {
        if (anio % 400 === 0) {
          return 29;
        } else {
          return 28;
        }
      }
    } else {
      if (mes === 4 || mes === 6 || mes === 9 || mes === 11) {
        return 30;
      } else {
        return 31;
      }
    }
  }
}

console.log("Febrero 1900:", diasDelMes(2, 1900));
console.log("Febrero 2000:", diasDelMes(2, 2000));
console.log("Febrero 2024:", diasDelMes(2, 2024));
''',
            smells=['Los else anidados esconden cuál es el camino normal.',
                'La regla del bisiesto vive dentro de la función y se repite en dos ramas.',
                'Cada mes de 30 o 31 días se decide con condiciones sueltas.'],
            rules=[('Sin else', r'''\belse\b''', 0, 0),
                   ('La regla del bisiesto en su propia función', r'''function\s+esBisiesto''', 1, 9),
                   ('Sin repetir return 30 ni return 31', r'''return\s+3[01]\b''', 0, 0)],
            solution=r'''const DIAS_POR_MES: number[] = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];

function esBisiesto(anio: number): boolean {
  return (anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 0;
}

function diasDelMes(mes: number, anio: number): number {
  if (!Number.isInteger(mes) || mes < 1 || mes > 12) return 0;
  if (mes === 2 && esBisiesto(anio)) return 29;
  return DIAS_POR_MES[mes - 1];
}

console.log("Febrero 1900:", diasDelMes(2, 1900));
console.log("Febrero 2000:", diasDelMes(2, 2000));
console.log("Febrero 2024:", diasDelMes(2, 2024));
'''),
    ),
    "2.2": dict(
        incident=dict(
            story='Soporte: al llegar al 15 el tablero solo grita Fizz, y el contador de FizzBuzz se quedó dormido en cero.',
            log=r'''1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
Fizz
FizzBuzz: 0''',
            code=r'''const n: number = Number(prompt() ?? "0");
let fizzbuzz: number = 0;
for (let i = 1; i <= n; i++) {
  if (i % 3 === 0) {
    console.log("Fizz");
  } else if (i % 5 === 0) {
    console.log("Buzz");
  } else if (i % 15 === 0) {
    console.log("FizzBuzz");
    fizzbuzz++;
  } else {
    console.log(i);
  }
}
console.log(`FizzBuzz: ${fizzbuzz}`);
''',
            options=['El bucle `for` empieza en 1 y debería empezar en 0.',
                'La rama de `i % 3` se evalúa antes que la de 15; todo múltiplo de 15 lo es también de 3 y entra ahí primero, así que la rama de `FizzBuzz` nunca se alcanza.',
                '`console.log(i)` convierte los números a texto y por eso salen mal.',
                'El operador `%` devuelve el cociente en vez del resto.'],
            correct=1,
            why='En una cadena de `if/else if` gana la primera condición verdadera. El caso más específico (múltiplo de 15) debe ir primero, o comprobar 3 y 5 a la vez. Reordena las ramas y el contador empezará a moverse.'),
        decide=dict(
            kind='edge',
            q='Tu FizzBuzz lee `n` con `Number(prompt() ?? "0")` y recorre `for (let i = 1; i <= n; i++)`. ¿Qué pasa si escriben "abc"?',
            options=['Lanza una excepción por texto inválido y el programa se detiene.',
                'Imprime del 1 al infinito, porque NaN es mayor que todo.',
                'No imprime ningún número y deja el marcador en ceros sin avisar; conviene validar `Number.isInteger(n) && n >= 0`.',
                'Trata "abc" como 0 y muestra un mensaje de error automáticamente.'],
            correct=2,
            why='`Number("abc")` es NaN y `1 <= NaN` es falso, así que el bucle no corre: fallo silencioso. Valida con `Number.isInteger(n) && n >= 0` y avisa. Si aceptaras decimales como 2.5, tendrías que decidir si redondeas o rechazas.'),
        refactor=dict(
            story='El FizzBuzz cuenta bien, pero está escrito como una pirámide de else y contadores a mano.',
            code=r'''const n: number = Number(prompt() ?? "0");
let fizz: number = 0;
let buzz: number = 0;
let fizzbuzz: number = 0;
let i = 1;
while (i <= n) {
  if (i % 3 === 0 && i % 5 === 0) {
    console.log("FizzBuzz");
    fizzbuzz = fizzbuzz + 1;
  } else {
    if (i % 3 === 0) {
      console.log("Fizz");
      fizz = fizz + 1;
    } else {
      if (i % 5 === 0) {
        console.log("Buzz");
        buzz = buzz + 1;
      } else {
        console.log(i);
      }
    }
  }
  i = i + 1;
}
console.log("Fizz: " + fizz + ", Buzz: " + buzz + ", FizzBuzz: " + fizzbuzz);
''',
            smells=['Los else anidados forman una pirámide difícil de seguir.',
                'Los contadores se incrementan con una suma larga.',
                'Un while recorre algo que ya se sabe cuántas vueltas tiene.',
                'El marcador final se arma pegando textos.'],
            rules=[('Sin else dentro de else', r'''\belse\s*\{\s*if\b''', 0, 0),
                   ('Sin contador a mano (x = x + 1)', r'''=\s*\w+\s*\+\s*1\b''', 0, 0),
                   ('Sin while', r'''\bwhile\b''', 0, 0),
                   ('Marcador con plantilla', r'''\+\s*[\"']|[\"']\s*\+''', 0, 0)],
            solution=r'''const n: number = Number(prompt() ?? "0");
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
'''),
    ),
    "3.1": dict(
        incident=dict(
            story='Soporte: si el profe no ha puesto ninguna nota, el boletín muestra "undefined" y "NaN" como si nada.',
            log=r'''¿Cuántas notas? 0
Mínimo: undefined
Promedio: NaN''',
            code=r'''const n: number = Number(prompt("¿Cuántas notas? ") ?? "0");
const notas: number[] = [];
for (let i = 0; i < n; i++) {
  notas.push(Number(prompt("Nota: ") ?? "0"));
}
let min: number = notas[0];
let suma: number = 0;
for (const nota of notas) {
  if (nota < min) min = nota;
  suma += nota;
}
console.log("Mínimo:", min);
console.log("Promedio:", suma / notas.length);
''',
            options=['`for...of` lanza un error con arreglos vacíos y por eso se pierde el resultado.',
                '`Number("0")` devuelve `undefined` en vez de cero.',
                'El tipo `number[]` no admite arreglos vacíos y por eso se rompe el cálculo.',
                'Con cero notas el arreglo queda vacío: `notas[0]` es `undefined` (aunque TypeScript lo crea `number`) y 0 entre 0 es NaN; hay que comprobar que haya al menos una nota antes de calcular.'],
            correct=3,
            why='Indexar un arreglo vacío no da error, da `undefined`, y TypeScript no lo detecta. Antes de calcular, protege el caso vacío (`if (notas.length === 0) { ... return }`). Con `noUncheckedIndexedAccess` activado el compilador te obligaría a tratarlo.'),
        decide=dict(
            kind='edge',
            q='Tu función `promedio(notas: number[])` divide la suma entre `notas.length`. Con un arreglo vacío devuelve NaN. ¿Qué haces?',
            options=['Devolver `undefined` (tipo `number | undefined`) para que quien llame decida qué mostrar.',
                'Devolver 0: es un promedio razonable y evita errores.',
                'Dejar NaN: es un valor numérico válido y todos lo entienden.',
                'Lanzar una excepción siempre, aunque el vacío sea un caso normal.'],
            correct=0,
            why='Un promedio de nada no existe; 0 miente (parece una nota) y NaN se propaga callado. Un tipo `number | undefined` obliga al llamador a manejarlo. Lanzar excepción tendría sentido si el vacío fuera un bug de quien llama y no un dato normal.'),
        refactor=dict(
            story='El boletín calcula todo bien, pero está lleno de letras sueltas e índices por todas partes.',
            code=r'''const n: number = Number(prompt("¿Cuántas notas? ") ?? "0");
const notas: number[] = [];
for (let i = 0; i < n; i++) {
  notas.push(Number(prompt("Nota " + (i + 1) + ": ") ?? "0"));
}
let a: number = notas[0];
let b: number = notas[0];
let c: number = 0;
for (let i = 0; i < notas.length; i++) {
  if (notas[i] < a) { a = notas[i]; }
  if (notas[i] > b) { b = notas[i]; }
  c = c + notas[i];
}
const d: number = c / notas.length;
let e: number = 0;
for (let i = 0; i < notas.length; i++) {
  if (notas[i] > d) { e = e + 1; }
}
console.log("Mínimo:", a);
console.log("Máximo:", b);
console.log("Promedio:", d);
console.log("Por encima del promedio:", e);
''',
            smells=['Los nombres de una letra obligan a adivinar qué es cada acumulador.',
                'Se recorre por índice (notas[i]) aunque nunca se necesita la posición.'],
            rules=[('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0),
                   ('Sin recorrer por índice (notas[i])', r'''notas\[i\]''', 0, 0),
                   ('Sin contador a mano (x = x + 1)', r'''=\s*\w+\s*\+\s*1\b''', 0, 0)],
            solution=r'''const cantidad: number = Number(prompt("¿Cuántas notas? ") ?? "0");
const notas: number[] = [];
for (let leidas = 0; leidas < cantidad; leidas++) {
  notas.push(Number(prompt(`Nota ${leidas + 1}: `) ?? "0"));
}

let minimo: number = notas[0];
let maximo: number = notas[0];
let suma: number = 0;
for (const nota of notas) {
  if (nota < minimo) minimo = nota;
  if (nota > maximo) maximo = nota;
  suma += nota;
}
const promedio: number = suma / notas.length;

let encima: number = 0;
for (const nota of notas) {
  if (nota > promedio) encima++;
}

console.log("Mínimo:", minimo);
console.log("Máximo:", maximo);
console.log("Promedio:", promedio);
console.log("Por encima del promedio:", encima);
'''),
    ),
    "3.2": dict(
        incident=dict(
            story='Soporte: el laboratorio de números se cuelga con un error de pila al calcular el factorial.',
            log=r'''main.ts:2
  return n * factorial(n - 1);
  ^

RangeError: Maximum call stack size exceeded
    at factorial (main.ts:2:3)
    at factorial (main.ts:2:14)
    at factorial (main.ts:2:14)
    at factorial (main.ts:2:14)''',
            code=r'''function factorial(n: number): number {
  return n * factorial(n - 1);
}
console.log(factorial(5));
''',
            options=['La función se llama a sí misma sin caso base (por ejemplo `if (n <= 1) return 1`), así que la recursión nunca termina y se agota la pila.',
                'La pila de llamadas de Node es demasiado pequeña; hay que subir su límite con una opción.',
                'TypeScript no permite recursión en funciones con retorno `number`.',
                'Multiplicar `n` por el resultado de la llamada provoca un desbordamiento de enteros.'],
            correct=0,
            why='Cada llamada pide otra llamada y nada la detiene: la pila se llena y salta `RangeError`. Toda recursión necesita un caso base que no se vuelva a llamar y pasos que se acerquen a él: `if (n <= 1) return 1;`.'),
        refactor=dict(
            story='Las funciones de números cumplen, pero hay variables de una letra, else y comparaciones con true.',
            code=r'''function esPrimo(n: number): boolean {
  if (n < 2) {
    return false;
  } else {
    let r: boolean = true;
    for (let d = 2; d * d <= n; d++) {
      if (n % d === 0) {
        r = false;
      }
    }
    return r;
  }
}

function factorizar(n: number): number[] {
  const f: number[] = [];
  let x: number = n;
  for (let d = 2; d * d <= x; d++) {
    while (x % d === 0) {
      f.push(d);
      x = x / d;
    }
  }
  if (x > 1) {
    f.push(x);
  }
  return f;
}

const p: number[] = [];
for (let i = 1; i <= 30; i++) {
  if (esPrimo(i) === true) {
    p.push(i);
  }
}
console.log("Primos hasta 30:", p.join(", "));
console.log("360 =", factorizar(360).join(" x "));
''',
            smells=['Los nombres de una letra ocultan qué guarda cada variable.',
                'Un else innecesario envuelve toda la función y una bandera recuerda el resultado.',
                'Se compara un booleano con true.'],
            rules=[('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0),
                   ('Sin else', r'''\belse\b''', 0, 0),
                   ('Sin comparar con true o false', r'''===\s*(?:true|false)''', 0, 0)],
            solution=r'''function esPrimo(n: number): boolean {
  if (n < 2) return false;
  for (let divisor = 2; divisor * divisor <= n; divisor++) {
    if (n % divisor === 0) return false;
  }
  return true;
}

function factorizar(n: number): number[] {
  const factores: number[] = [];
  let resto: number = n;
  for (let divisor = 2; divisor * divisor <= resto; divisor++) {
    while (resto % divisor === 0) {
      factores.push(divisor);
      resto = resto / divisor;
    }
  }
  if (resto > 1) factores.push(resto);
  return factores;
}

const primos: number[] = [];
for (let candidato = 1; candidato <= 30; candidato++) {
  if (esPrimo(candidato)) primos.push(candidato);
}
console.log("Primos hasta 30:", primos.join(", "));
console.log("360 =", factorizar(360).join(" x "));
'''),
    ),
    "4.1": dict(
        incident=dict(
            story='Soporte: el carrito cobra negativo: un lápiz con 50 % de descuento sale a menos 28 pesos.',
            log='Subtotal: -28',
            code=r'''interface Producto { nombre: string; precio: number; cantidad: number; descuento?: number }

function subtotal(p: Producto): number {
  return p.precio * p.cantidad - (p.descuento ?? 0);
}

const lapiz: Producto = { nombre: "Lápiz", precio: 5.5, cantidad: 4, descuento: 50 };
console.log("Subtotal:", subtotal(lapiz));
''',
            options=['El `?? 0` devuelve `undefined` cuando falta el descuento, y por eso el total es negativo.',
                'La interface declara `descuento` como opcional y debería ser obligatorio.',
                '`descuento` es un porcentaje (50 significa 50 %), pero se resta como si fueran pesos; hay que aplicar `(100 - descuento) / 100` al total.',
                '`cantidad` se aplica dos veces y por eso el resultado se desborda.'],
            correct=2,
            why='El tipo `number` no sabe si 50 son pesos o por ciento; el compilador nada puede hacer. Resta el porcentaje del total: precio por cantidad por `(100 - descuento) / 100`. Para que no se vuelva a confundir, nombra el campo `descuentoPorcentaje`.'),
        decide=dict(
            kind='tradeoff',
            q='En `Producto`, el descuento puede faltar. ¿Cómo lo modelas?',
            options=['`descuento: number | null`, y cada creador del objeto debe escribir `null` explícito.',
                'Dos interfaces: `Producto` y `ProductoConDescuento`, y funciones sobrecargadas para cada una.',
                '`descuento: number` obligatorio, con 0 por defecto en todos los productos.',
                '`descuento?: number` opcional, leído en un solo lugar con `?? 0`.'],
            correct=3,
            why='Opcional cuesta poco al crear datos y el `?? 0` en una sola función (`subtotal`) mantiene la regla en un único sitio. El campo obligatorio elimina el caso ausente pero ensucia cada creación de objeto; las dos interfaces solo valen si ambos tipos tuvieran comportamientos muy distintos.'),
        refactor=dict(
            story='El carrito funciona, pero se recorre con índices, se nombra con letras sueltas y está lleno de else.',
            code=r'''interface Producto { nombre: string; precio: number; cantidad: number; descuento?: number }

function subtotal(p: Producto): number {
  if (p.descuento === undefined) {
    return (p.precio * p.cantidad * (100 - 0)) / 100;
  } else {
    return (p.precio * p.cantidad * (100 - p.descuento)) / 100;
  }
}

function totalCarrito(items: Producto[]): number {
  let t: number = 0;
  for (let i = 0; i < items.length; i++) {
    t = t + subtotal(items[i]);
  }
  return t;
}

function masCaro(items: Producto[]): Producto | undefined {
  if (items.length === 0) {
    return undefined;
  } else {
    let m: Producto = items[0];
    for (let i = 1; i < items.length; i++) {
      if (items[i].precio > m.precio) {
        m = items[i];
      }
    }
    return m;
  }
}

const carrito: Producto[] = [
  { nombre: "Cuaderno", precio: 10, cantidad: 2 },
  { nombre: "Lápiz", precio: 5.5, cantidad: 4, descuento: 50 },
  { nombre: "Mochila", precio: 40, cantidad: 1, descuento: 25 },
];
console.log("Total del carrito:", totalCarrito(carrito));
console.log("Más caro:", masCaro(carrito)?.nombre);
''',
            smells=['La fórmula del subtotal está copiada en dos ramas, una con un 0 inventado.',
                'Los nombres de una letra y los índices en los recorridos.',
                'Un else sobra después de un return.'],
            rules=[('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0),
                   ('Sin else', r'''\belse\b''', 0, 0),
                   ('Sin recorrer por índice (items[i])', r'''items\[''', 0, 0)],
            solution=r'''interface Producto { nombre: string; precio: number; cantidad: number; descuento?: number }

function subtotal(p: Producto): number {
  const porcentaje: number = p.descuento ?? 0;
  return (p.precio * p.cantidad * (100 - porcentaje)) / 100;
}

function totalCarrito(items: Producto[]): number {
  let total: number = 0;
  for (const item of items) {
    total += subtotal(item);
  }
  return total;
}

function masCaro(items: Producto[]): Producto | undefined {
  let mejor: Producto | undefined = undefined;
  for (const item of items) {
    if (mejor === undefined || item.precio > mejor.precio) {
      mejor = item;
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
'''),
    ),
    "4.2": dict(
        incident=dict(
            story='Soporte: el tablero se niega a compilar justo cuando el usuario marca una tarea como "hecho".',
            log="main.ts(8,21): error TS2345: Argument of type 'string' is not assignable to parameter of type 'Estado'.",
            code=r'''type Estado = "pendiente" | "enProceso" | "hecho" | "cancelado";

function esFinal(e: Estado): boolean {
  return e === "hecho" || e === "cancelado";
}

const entrada: string = "hecho";
console.log(esFinal(entrada));
''',
            options=['Falta añadir `"hecho"` a la unión `Estado`.',
                'Las uniones de literales no se pueden pasar a funciones, solo a variables.',
                '`esFinal` debería recibir `string` para aceptar cualquier texto.',
                '`entrada` está declarada como `string` (cualquier texto) y la función exige la unión `Estado`; hay que declararla `const entrada: Estado = "hecho"` o validar el texto con un type guard antes de pasarla.'],
            correct=3,
            why='Un `string` ancho no cabe donde se pide una unión de literales: podría ser "terminado" o "xyz". Si el texto viene de fuera (formulario, JSON), valídalo con una función `esEstado(x): x is Estado` y solo entonces úsalo.'),
        decide=dict(
            kind='tradeoff',
            q='Para los estados del pedido dudas entre `type Estado = "pendiente" | "hecho"` y `enum Estado { Pendiente, Hecho }`. Tus datos vienen de un JSON que trae textos. ¿Cuál eliges?',
            options=['El enum numérico: los números pesan menos que los textos.',
                'La unión de literales: no genera código en ejecución y casa directo con los textos del JSON; el enum vale si necesitas números con orden o recorrer sus miembros.',
                'Ninguno: un `string` normal es más flexible y el compilador no pide nada más.',
                'El enum, porque las uniones de literales no se pueden usar en `switch`.'],
            correct=1,
            why='La unión de literales se borra al compilar, no ocupa nada y el JSON ya trae esos mismos textos. El enum agrega un objeto en ejecución y exige traducir. Cambiarías al enum si necesitaras comparar por orden o convertir entre número y nombre.'),
    ),
    "5.1": dict(
        incident=dict(
            story='Soporte: el módulo de geometría no compila desde que añadieron los triángulos al catálogo.',
            log="main.ts(6,26): error TS2366: Function lacks ending return statement and return type does not include 'undefined'.",
            code=r'''type Forma =
  | { tipo: "circulo"; radio: number }
  | { tipo: "rectangulo"; ancho: number; alto: number }
  | { tipo: "triangulo"; base: number; altura: number };

function area(f: Forma): number {
  switch (f.tipo) {
    case "circulo": return Math.PI * f.radio * f.radio;
    case "rectangulo": return f.ancho * f.alto;
  }
}
console.log(area({ tipo: "triangulo", base: 5, altura: 2 }));
''',
            options=['El `switch` no cubre todos los miembros de la unión (falta `"triangulo"`), así que hay una ruta sin `return` y la función podría devolver `undefined`.',
                'Los literales `"circulo"` y `"rectangulo"` deben escribirse con mayúscula inicial.',
                '`Math.PI` no es de tipo `number` y por eso no se puede devolver.',
                'Una función con `switch` siempre necesita un `break` en cada `case`.'],
            correct=0,
            why='Con `strict`, el compilador ve que al llegar un triángulo la función termina sin devolver nada. Añade `case "triangulo": return (f.base * f.altura) / 2;`. Así, cada vez que agregues una forma nueva a la unión, el compilador te avisará de todos los `switch` que faltan.'),
        decide=dict(
            kind='edge',
            q='Tu `formatearId(id: number)` hace `"ID-" + String(id).padStart(3, "0")` si `typeof id === "number"`. ¿Qué devuelve con `NaN`?',
            code=r'''function formatearId(id: number): string {
  if (typeof id === "number") return "ID-" + String(id).padStart(3, "0");
  return "ID-INVALIDO";
}
''',
            options=['"ID-INVALIDO", porque NaN no es un número.',
                'Lanza un TypeError, porque `padStart` no existe en números.',
                '"ID-NaN", porque `typeof NaN` es "number"; antes de formatear hay que comprobar `Number.isInteger(id) && id >= 0`.',
                '"ID-000", porque NaN se convierte en cero.'],
            correct=2,
            why='`typeof` solo distingue el tipo, no el valor: NaN, Infinity y -3 son "number". `Number.isInteger` descarta NaN, Infinity y decimales; `id >= 0` descarta negativos. Cambiaría si aceptaras ids negativos o decimales de verdad.'),
        refactor=dict(
            story='Las formas y los ids funcionan, pero es una escalera de else y los mensajes se arman pegando texto.',
            code=r'''type Forma =
  | { tipo: "circulo"; radio: number }
  | { tipo: "rectangulo"; ancho: number; alto: number }
  | { tipo: "triangulo"; base: number; altura: number };

function area(f: Forma): number {
  if (f.tipo === "circulo") {
    return Math.PI * f.radio * f.radio;
  } else if (f.tipo === "rectangulo") {
    return f.ancho * f.alto;
  } else {
    return (f.base * f.altura) / 2;
  }
}

function describir(f: Forma): string {
  if (f.tipo === "circulo") {
    return "círculo de radio " + f.radio;
  } else if (f.tipo === "rectangulo") {
    return "rectángulo de " + f.ancho + "x" + f.alto;
  } else {
    return "triángulo de base " + f.base + " y altura " + f.altura;
  }
}

function formatearId(id: number | string): string {
  if (typeof id === "number") {
    if (Number.isInteger(id) && id >= 0) {
      return "ID-" + String(id).padStart(3, "0");
    } else {
      return "ID-INVALIDO";
    }
  } else {
    let t: string = id.trim().toUpperCase();
    if (t === "") {
      return "ID-VACIO";
    } else {
      return t;
    }
  }
}

console.log(area({ tipo: "rectangulo", ancho: 3, alto: 4 }));
console.log(describir({ tipo: "circulo", radio: 2 }));
console.log(formatearId(7), formatearId("  ab-9 "));
''',
            smells=['Una cadena de if/else decide por el tipo en vez de un switch que el compilador pueda vigilar.',
                'Los textos se arman pegando pedazos con el operador de suma.',
                'Cada rama usa else aunque ya hizo return.'],
            rules=[('Sin else', r'''\belse\b''', 0, 0),
                   ('Sin concatenar texto con +', r'''\+\s*[\"']|[\"']\s*\+''', 0, 0),
                   ('switch en area y describir', r'''\bswitch\b''', 2, 99),
                   ('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0)],
            solution=r'''type Forma =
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
    return `ID-${String(id).padStart(3, "0")}`;
  }
  const limpio: string = id.trim().toUpperCase();
  return limpio === "" ? "ID-VACIO" : limpio;
}

console.log(area({ tipo: "rectangulo", ancho: 3, alto: 4 }));
console.log(describir({ tipo: "circulo", radio: 2 }));
console.log(formatearId(7), formatearId("  ab-9 "));
'''),
    ),
    "5.2": dict(
        decide=dict(
            kind='edge',
            q='Luis llegó con `correo: ""` porque el formulario mandó el campo vacío. Tu `correoDe` hace `u.correo ?? "sin correo"`. ¿Qué devuelve y qué decides?',
            code=r'''function correoDe(u: Usuario): string {
  return u.correo ?? "sin correo";
}
''',
            options=['Devuelve el texto vacío, porque `??` solo reacciona a `null` y `undefined`; si para tu negocio vacío significa "sin correo", usa `||` o normaliza el dato al validar la entrada.',
                'Devuelve "sin correo", porque el texto vacío cuenta como ausente.',
                'Lanza un error de tipos, porque `""` no es un `string` válido.',
                'Devuelve `undefined`, porque `??` convierte el vacío en nada.'],
            correct=0,
            why='`??` y `||` no son lo mismo: `??` respeta el vacío, `||` lo trata como falso. Lo más sano es limpiar en la frontera (`correo.trim() === "" ? undefined : correo`) y dejar `??` para el resto del código. Cambiaría si el texto vacío fuera un valor legítimo.'),
        refactor=dict(
            story='La agenda funciona, pero cada función recorre por índice o anida else donde bastaba una línea.',
            code=r'''interface Usuario { id: number; nombre: string; correo?: string }

function buscarNombre(usuarios: Usuario[], id: number): string {
  for (let i = 0; i < usuarios.length; i++) {
    if (usuarios[i].id === id) {
      return usuarios[i].nombre;
    }
  }
  return "desconocido";
}

function correoDe(u: Usuario): string {
  if (u.correo !== undefined) {
    return u.correo;
  } else {
    return "sin correo";
  }
}

function dominioDe(u: Usuario): string | null {
  if (u.correo === undefined) {
    return null;
  } else {
    const p: string[] = u.correo.split("@");
    if (p.length < 2) {
      return null;
    } else {
      return p[p.length - 1].toLowerCase();
    }
  }
}

function nombresSinCorreo(usuarios: Usuario[]): string[] {
  const r: string[] = [];
  for (let i = 0; i < usuarios.length; i++) {
    if (usuarios[i].correo === undefined) {
      r.push(usuarios[i].nombre);
    }
  }
  return r;
}

const lista: Usuario[] = [{ id: 1, nombre: "Ana", correo: "ana@Mail.com" }, { id: 2, nombre: "Luis" }];
console.log(buscarNombre(lista, 2), correoDe(lista[1]));
console.log(dominioDe(lista[0]), dominioDe(lista[1]), nombresSinCorreo(lista));
''',
            smells=['Se recorre por índice para buscar o filtrar, algo que el lenguaje ya sabe hacer.',
                'Los else anidados esconden el camino feliz.',
                'Hay nombres de una letra.'],
            rules=[('Sin else', r'''\belse\b''', 0, 0),
                   ('Sin recorrer por índice (usuarios[i])', r'''usuarios\[''', 0, 0),
                   ('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0)],
            solution=r'''interface Usuario { id: number; nombre: string; correo?: string }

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
'''),
    ),
    "6.1": dict(
        incident=dict(
            story='Soporte: una tarea con prioridad 7 (que no existe) llegó al tablero y se muestra con la etiqueta "undefined".',
            log='Media undefined',
            code=r'''enum Prioridad { Baja = 1, Media, Alta }

function desdeNumero(n: number): Prioridad {
  return n as Prioridad;
}

function etiqueta(p: Prioridad): string {
  return Prioridad[p];
}

console.log(etiqueta(desdeNumero(2)), etiqueta(desdeNumero(7)));
''',
            options=['El enum `Prioridad` debería declararse con `const`, y por eso `Prioridad[p]` devuelve `undefined`.',
                '`etiqueta` usa `Prioridad[p]`, que solo funciona con enums de texto.',
                '`n as Prioridad` solo calla al compilador: un enum numérico acepta cualquier número, así que el 7 se cuela y `Prioridad[7]` no existe; hay que validar el valor y devolver `undefined` si no pertenece al enum.',
                'TypeScript borra los enums al compilar y por eso el 7 desaparece.'],
            correct=2,
            why='Con `as` le dices al compilador "confía en mí" y no se comprueba nada. Valida de verdad: `if (n === 1 || n === 2 || n === 3) return n;` y cambia el retorno a `Prioridad | undefined`, para que quien llame deba tratar el caso inválido.'),
        decide=dict(
            kind='tradeoff',
            q='Necesitas una prioridad que se pueda comparar (Alta es mayor que Media). ¿Cómo la modelas?',
            options=['Una unión de textos `"baja" | "media" | "alta"` comparada con `>`.',
                'Un `Record<string, string>` con las etiquetas.',
                'Tres constantes sueltas sin tipo común.',
                'Un enum numérico (`Baja = 1, Media, Alta`): el orden sale del número y se compara con `>`; la unión de textos sirve cuando solo importa la etiqueta.'],
            correct=3,
            why='Comparar textos con `>` usa el orden alfabético: "media" resultaría mayor que "baja" y "alta" menor que todas. El enum numérico da orden real. Cambiaría a la unión de textos si nunca compararas prioridades y el valor viajara en JSON.'),
        refactor=dict(
            story='La tienda funciona, pero las prioridades y los precios están llenos de else y números sueltos.',
            code=r'''type Talla = "S" | "M" | "L";

const precios: Record<Talla, number> = { S: 10, M: 12, L: 15 };

function precioDe(t: Talla, cantidad: number): number {
  if (cantidad >= 10) {
    return (precios[t] * cantidad * 9) / 10;
  } else {
    return precios[t] * cantidad;
  }
}

enum Prioridad {
  Baja = 1,
  Media,
  Alta,
}

function etiqueta(p: Prioridad): string {
  if (p === Prioridad.Baja) {
    return "Baja";
  } else if (p === Prioridad.Media) {
    return "Media";
  } else {
    return "Alta";
  }
}

function desdeNumero(n: number): Prioridad | undefined {
  if (n === 1) {
    return Prioridad.Baja;
  } else if (n === 2) {
    return Prioridad.Media;
  } else if (n === 3) {
    return Prioridad.Alta;
  } else {
    return undefined;
  }
}

function mayorPrioridad(ps: Prioridad[]): Prioridad | undefined {
  if (ps.length === 0) {
    return undefined;
  } else {
    let m: Prioridad = ps[0];
    for (let i = 1; i < ps.length; i++) {
      if (ps[i] > m) {
        m = ps[i];
      }
    }
    return m;
  }
}

console.log(precioDe("M", 3), precioDe("L", 10), etiqueta(Prioridad.Alta));
console.log(desdeNumero(2), desdeNumero(7), mayorPrioridad([Prioridad.Baja, Prioridad.Alta]));
''',
            smells=['Cada función es una escalera de else que repite return.',
                'El 10 del umbral de mayoreo aparece suelto, sin nombre.',
                'Las variables de una letra no dicen qué guardan.'],
            rules=[('Sin else', r'''\belse\b''', 0, 0),
                   ('Umbral de mayoreo con nombre (const UMBRAL...)', r'''\bconst\s+UMBRAL\w*''', 1, 9),
                   ('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0)],
            solution=r'''type Talla = "S" | "M" | "L";

const precios: Record<Talla, number> = { S: 10, M: 12, L: 15 };
const UMBRAL_MAYOREO: number = 10;

function precioDe(t: Talla, cantidad: number): number {
  const base: number = precios[t] * cantidad;
  return cantidad >= UMBRAL_MAYOREO ? (base * 9) / 10 : base;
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
  for (const prioridad of ps) {
    if (mayor === undefined || prioridad > mayor) mayor = prioridad;
  }
  return mayor;
}

console.log(precioDe("M", 3), precioDe("L", 10), etiqueta(Prioridad.Alta));
console.log(desdeNumero(2), desdeNumero(7), mayorPrioridad([Prioridad.Baja, Prioridad.Alta]));
'''),
    ),
    "6.2": dict(
        incident=dict(
            story='Soporte: alguien vació el historial de movimientos de una cuenta aunque el campo es private.',
            log='[]',
            code=r'''class CuentaBancaria {
  private historial: string[] = [];

  depositar(monto: number): void {
    this.historial.push(`deposito ${monto}`);
  }

  movimientos(): string[] {
    return this.historial;
  }
}

const cuenta = new CuentaBancaria();
cuenta.depositar(50);
cuenta.movimientos().length = 0;
console.log(cuenta.movimientos());
''',
            options=['El modificador `private` hace que `movimientos` devuelva siempre una lista vacía.',
                '`movimientos()` devuelve la referencia al arreglo interno: `private` solo impide acceder por el nombre del campo, no que otro modifique el mismo arreglo; hay que devolver una copia (`[...this.historial]`).',
                'Asignar `length = 0` no debería compilar, y el compilador tiene un fallo.',
                'Falta `readonly` en el método `movimientos`, que es lo que protege la lista.'],
            correct=1,
            why='Un arreglo es un objeto: quien recibe la referencia puede cambiarlo. Devolver una copia (`[...this.historial]`) deja el historial interno a salvo. Si además quisieras impedir la modificación en el tipo de retorno, usa `readonly string[]`.'),
        decide=dict(
            kind='tradeoff',
            q='Tu `CuentaBancaria` guarda el saldo como `private saldo`. Un compañero advierte que en JavaScript puro cualquiera puede leerlo con `cuenta["saldo"]`. ¿Qué haces?',
            options=['Nada: `private` ya es seguridad real en ejecución.',
                'Mantener `private` si solo lo usa tu equipo con TypeScript; usar `#saldo` (privado real de JavaScript) si publicas una librería a quienes no pasan por el compilador.',
                'Pasarlo a `public readonly saldo`: si todos pueden leerlo, que lo lean sin trucos.',
                'Guardar el saldo en una variable global para que nadie sepa cómo se llama.'],
            correct=1,
            why='`private` se comprueba solo al compilar y desaparece en el JavaScript resultante. `#saldo` se mantiene privado en ejecución, a cambio de otra sintaxis y algo menos de flexibilidad en pruebas. Para código interno basta `private`; para una API pública conviene `#`.'),
        refactor=dict(
            story='La cuenta bancaria funciona, pero está cubierta de else y los movimientos se copian a mano.',
            code=r'''class CuentaBancaria {
  private saldo: number;
  private historial: string[] = [];

  constructor(public readonly titular: string, saldoInicial: number) {
    if (saldoInicial < 0) {
      throw new Error("Saldo inicial inválido");
    } else {
      this.saldo = saldoInicial;
    }
  }

  depositar(monto: number): void {
    if (monto > 0) {
      this.saldo += monto;
      this.historial.push("deposito " + monto);
    } else {
      throw new Error("Monto inválido");
    }
  }

  retirar(monto: number): boolean {
    if (monto > 0) {
      if (monto <= this.saldo) {
        this.saldo -= monto;
        this.historial.push("retiro " + monto);
        return true;
      } else {
        return false;
      }
    } else {
      return false;
    }
  }

  transferir(destino: CuentaBancaria, monto: number): boolean {
    if (this.retirar(monto)) {
      destino.depositar(monto);
      return true;
    } else {
      return false;
    }
  }

  saldoActual(): number {
    return this.saldo;
  }

  movimientos(): string[] {
    const r: string[] = [];
    for (let i = 0; i < this.historial.length; i++) {
      r.push(this.historial[i]);
    }
    return r;
  }
}

const cuenta = new CuentaBancaria("Ana", 100);
const otra = new CuentaBancaria("Luis", 0);
cuenta.depositar(50);
console.log(cuenta.transferir(otra, 70), cuenta.retirar(500));
console.log(cuenta.titular, cuenta.saldoActual(), otra.saldoActual());
console.log(cuenta.movimientos());
''',
            smells=['Los else anidados esconden las validaciones que deberían ir primero.',
                'Los textos del historial se arman pegando con el operador de suma.',
                'La copia del historial se hace a mano con un bucle.'],
            rules=[('Sin else', r'''\belse\b''', 0, 0),
                   ('Sin concatenar texto con +', r'''\+\s*[\"']|[\"']\s*\+''', 0, 0),
                   ('Copia del historial con spread', r'''\[\s*\.\.\.''', 1, 9),
                   ('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0)],
            solution=r'''class CuentaBancaria {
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
'''),
    ),
    "7.1": dict(
        incident=dict(
            story='Soporte: la pila de deshacer revienta con un TypeError al pulsar Deshacer dos veces seguidas.',
            log=r'''main.ts:11
console.log(x.toFixed(2));
              ^

TypeError: Cannot read properties of undefined (reading 'toFixed')
    at Object.<anonymous> (main.ts:11:15)''',
            code=r'''class Pila<T> {
  private items: T[] = [];
  apilar(x: T): void { this.items.push(x); }
  desapilar(): T | undefined { return this.items.pop(); }
}

const pila = new Pila<number>();
pila.apilar(1);
pila.desapilar();
const x = pila.desapilar()!;
console.log(x.toFixed(2));
''',
            options=['El método `desapilar` debería lanzar un error en vez de devolver `undefined`; es un fallo de la clase.',
                '`toFixed` no existe en los `number` y TypeScript no lo detectó.',
                'La pila se vació al apilar el 1; hay que usar `shift` en vez de `pop`.',
                'El operador `!` le prometió al compilador que `desapilar()` nunca devuelve `undefined`, pero la pila ya estaba vacía: el compilador calla y el error aparece en ejecución; hay que comprobar el resultado antes de usarlo.'],
            correct=3,
            why='`!` no comprueba nada, solo apaga la advertencia. El tipo `T | undefined` existía justo para avisarte. Escribe `const x = pila.desapilar(); if (x === undefined) return;` y el caso vacío queda tratado.'),
        decide=dict(
            kind='edge',
            q='Tu `Pila<T>` recibe un `desapilar()` con la pila vacía. ¿Qué devuelve?',
            options=['`null as T`: así el tipo de retorno siempre es `T`.',
                'Un valor por defecto inventado, como 0 o "".',
                '`undefined` con tipo `T | undefined`: quien llama está obligado por el compilador a comprobarlo.',
                'Se queda esperando hasta que alguien apile algo.'],
            correct=2,
            why='Un valor inventado es peor que no tener valor: se confunde con datos reales. Con `T | undefined` el compilador exige tratar el vacío. Cambiaría a lanzar un error si el vacío fuera siempre un bug de quien llama (por ejemplo, una pila que nunca debería vaciarse).'),
        refactor=dict(
            story='Las funciones genéricas y la pila cumplen, pero están llenas de else, booleanos escritos a mano y letras sueltas.',
            code=r'''function primero<T>(xs: T[]): T | undefined {
  if (xs.length > 0) {
    return xs[0];
  } else {
    return undefined;
  }
}

function ultimo<T>(xs: T[]): T | undefined {
  if (xs.length > 0) {
    return xs[xs.length - 1];
  } else {
    return undefined;
  }
}

function emparejar<A, B>(a: A[], b: B[]): [A, B][] {
  const r: [A, B][] = [];
  let n: number = a.length;
  if (b.length < n) {
    n = b.length;
  }
  for (let i = 0; i < n; i++) {
    r.push([a[i], b[i]]);
  }
  return r;
}

class Pila<T> {
  private items: T[] = [];

  apilar(x: T): void {
    this.items.push(x);
  }

  desapilar(): T | undefined {
    if (this.items.length === 0) {
      return undefined;
    } else {
      return this.items.pop();
    }
  }

  ver(): T | undefined {
    if (this.items.length === 0) {
      return undefined;
    } else {
      return this.items[this.items.length - 1];
    }
  }

  estaVacia(): boolean {
    if (this.items.length === 0) {
      return true;
    } else {
      return false;
    }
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
            smells=['Cada función protege el caso vacío con un if/else que ya lo cubre el propio lenguaje.',
                'Un booleano se devuelve con if/else y return true/false.',
                'Los nombres de una letra ocultan el sentido de cada variable.'],
            rules=[('Sin else', r'''\belse\b''', 0, 0),
                   ('Sin return true ni return false a mano', r'''return\s+(?:true|false)\b''', 0, 0),
                   ('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0)],
            solution=r'''function primero<T>(xs: T[]): T | undefined {
  return xs[0];
}

function ultimo<T>(xs: T[]): T | undefined {
  return xs[xs.length - 1];
}

function emparejar<A, B>(a: A[], b: B[]): [A, B][] {
  const parejas: [A, B][] = [];
  const largo: number = Math.min(a.length, b.length);
  for (let posicion = 0; posicion < largo; posicion++) {
    parejas.push([a[posicion], b[posicion]]);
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

const pila = new Pila<number>();
pila.apilar(1);
pila.apilar(2);
console.log(primero([5, 6]), ultimo(["a", "b"]), pila.ver(), pila.desapilar(), pila.tamano());
console.log(emparejar([1, 2, 3], ["a", "b"]));
'''),
    ),
    "7.2": dict(
        incident=dict(
            story='Soporte: al editar el perfil de Ana, el historial de cambios muestra el nombre nuevo en la versión "anterior".',
            log='Ani true',
            code=r'''interface Usuario { id: number; nombre: string; correo: string }

function actualizar(u: Usuario, cambios: Partial<Usuario>): Usuario {
  return Object.assign(u, cambios);
}

const original: Usuario = { id: 1, nombre: "Ana", correo: "a@mail.com" };
const nuevo: Usuario = actualizar(original, { nombre: "Ani" });
console.log(original.nombre, nuevo === original);
''',
            options=['`Object.assign(u, cambios)` copia las propiedades dentro del primer argumento: modifica el objeto original y lo devuelve; hay que copiar a un objeto nuevo con `{ ...u, ...cambios }`.',
                '`Partial<Usuario>` hace que los cambios se apliquen también al original.',
                'La constante `original` perdió su `const` al pasarla a la función.',
                'TypeScript clona los objetos al pasarlos como argumento y por eso se mezclan.'],
            correct=0,
            why='`Object.assign` muta su primer parámetro. Con `{ ...u, ...cambios }` o `Object.assign({}, u, cambios)` creas un objeto nuevo y el original queda intacto. Si quisieras que el compilador lo impida, recibe `u: Readonly<Usuario>`.'),
        decide=dict(
            kind='tradeoff',
            q='Tu `congelar` devuelve `Object.freeze({ ...u })` y `Usuario` solo tiene `id`, `nombre` y `correo`. Mañana le añaden `direccion: { calle: string }`. ¿Qué haces?',
            options=['Hoy basta con la copia superficial, porque solo hay campos primitivos; con objetos anidados el freeze es superficial y habría que clonar en profundidad (`structuredClone`) y congelar cada nivel.',
                'Nada cambia: `Object.freeze` congela todo el árbol de forma recursiva.',
                'Falla al compilar: `Readonly` no admite objetos anidados.',
                'Dejar de congelar y modificar el original directamente.'],
            correct=0,
            why='`Object.freeze` es superficial: congela las propiedades directas, no los objetos que cuelgan de ellas. Mientras el tipo sea plano, el código simple es suficiente; si crece, paga el costo de la copia profunda. Cambiaría ya mismo si los datos fueran anidados desde el principio.'),
        refactor=dict(
            story='Los perfiles funcionan, pero actualizar copia campo por campo y contar palabras es un laberinto de else.',
            code=r'''interface Usuario {
  id: number;
  nombre: string;
  correo: string;
}

function actualizar(u: Usuario, cambios: Partial<Usuario>): Usuario {
  const r: Usuario = { id: u.id, nombre: u.nombre, correo: u.correo };
  if (cambios.id !== undefined) {
    r.id = cambios.id;
  }
  if (cambios.nombre !== undefined) {
    r.nombre = cambios.nombre;
  }
  if (cambios.correo !== undefined) {
    r.correo = cambios.correo;
  }
  return r;
}

function resumen(u: Usuario): Pick<Usuario, "id" | "nombre"> {
  return { id: u.id, nombre: u.nombre };
}

function sinCorreo(u: Usuario): Omit<Usuario, "correo"> {
  return { id: u.id, nombre: u.nombre };
}

function congelar(u: Usuario): Readonly<Usuario> {
  return Object.freeze({ id: u.id, nombre: u.nombre, correo: u.correo });
}

function contarPalabras(texto: string): Record<string, number> {
  const c: Record<string, number> = {};
  const t: string = texto.toLowerCase();
  let p: string = "";
  for (let i = 0; i <= t.length; i++) {
    const ch: string = i < t.length ? t[i] : " ";
    if (/[\p{L}\p{N}]/u.test(ch)) {
      p = p + ch;
    } else {
      if (p !== "") {
        if (c[p] === undefined) {
          c[p] = 1;
        } else {
          c[p] = c[p] + 1;
        }
        p = "";
      }
    }
  }
  return c;
}

const u: Usuario = { id: 1, nombre: "Ana", correo: "a@mail.com" };
console.log(actualizar(u, { correo: "nuevo@mail.com" }), resumen(u), sinCorreo(u));
console.log(Object.isFrozen(congelar(u)), contarPalabras("Hola, hola!"));
''',
            smells=['Actualizar copia campo por campo lo que el lenguaje copia en una línea.',
                'Contar palabras recorre letra por letra con else anidados.',
                'Hay nombres de una letra.'],
            rules=[('Sin else', r'''\belse\b''', 0, 0),
                   ('Palabras con una expresión regular y match', r'''\.match\s*\(''', 1, 9),
                   ('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0)],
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

function sinCorreo(u: Usuario): Omit<Usuario, "correo"> {
  return { id: u.id, nombre: u.nombre };
}

function congelar(u: Usuario): Readonly<Usuario> {
  return Object.freeze({ ...u });
}

function contarPalabras(texto: string): Record<string, number> {
  const cuenta: Record<string, number> = {};
  const palabras: string[] = texto.toLowerCase().match(/[\p{L}\p{N}]+/gu) ?? [];
  for (const palabra of palabras) {
    cuenta[palabra] = (cuenta[palabra] ?? 0) + 1;
  }
  return cuenta;
}

const usuario: Usuario = { id: 1, nombre: "Ana", correo: "a@mail.com" };
console.log(actualizar(usuario, { correo: "nuevo@mail.com" }), resumen(usuario), sinCorreo(usuario));
console.log(Object.isFrozen(congelar(usuario)), contarPalabras("Hola, hola!"));
'''),
    ),
    "8.1": dict(
        incident=dict(
            story='Soporte: el cliente de la API se cae entero cuando el servidor responde con un texto que no es JSON.',
            log=r'''<anonymous_script>:1
{usuarios: []}
 ^

SyntaxError: Expected property name or '}' in JSON at position 1 (line 1 column 2)
    at JSON.parse (<anonymous>)
    at nombres (main.ts:2:31)
    at Object.<anonymous> (main.ts:6:1)''',
            code=r'''async function nombres(json: string): Promise<string[]> {
  const datos: unknown = JSON.parse(json);
  return Array.isArray(datos) ? datos.map((d) => String(d.name)) : [];
}

nombres("{usuarios: []}").then((lista) => console.log("Nombres:", lista));
''',
            options=['Falta un `await` dentro de `map`, y por eso la promesa se resuelve antes de tiempo.',
                '`Promise<string[]>` no permite que una función `async` lance errores.',
                '`JSON.parse` lanza `SyntaxError` con un texto que no es JSON válido (las claves van entre comillas) y nadie lo captura: ni `try/catch` dentro ni `.catch` fuera, así que la promesa rechazada tumba el proceso.',
                '`.then` solo funciona con funciones síncronas.'],
            correct=2,
            why='Un `await` o una promesa rechazada sin manejar se convierten en un fallo del programa. Envuelve el `JSON.parse` en `try/catch` y lanza `new Error("JSON inválido")`, y en quien llama añade `.catch(...)` o usa `try/await`.'),
        decide=dict(
            kind='edge',
            q='La API empieza a mandar `active: "yes"` (texto) en algunos usuarios. Tu código convierte el JSON con `as UsuarioApi`. ¿Qué ocurre y qué haces?',
            options=['Nada: `as UsuarioApi` convierte "yes" en `true` al compilar.',
                'El compilador avisa del cambio y te obliga a corregir la interfaz.',
                'Se lanza una excepción en la línea del `as`, antes de usar el dato.',
                'El `as` solo calla al compilador: el dato sigue siendo texto y `if (u.active)` lo trata como verdadero; con un type guard que revisa `typeof o.active === "boolean"` descartas o reportas ese elemento.'],
            correct=3,
            why='Los tipos de TypeScript no existen en ejecución: el JSON entra como `unknown` y solo comprobaciones reales (`typeof`, `Array.isArray`) dicen qué hay dentro. Un guard hace honesta la promesa del tipo. Cambiaría si el dato viniera de tu propio backend con esquema garantizado.'),
        refactor=dict(
            story='El cliente de la API funciona, pero el type guard es una pirámide de if y el bucle recorre por índice.',
            code=r'''interface UsuarioApi {
  id: number;
  name: string;
  email: string;
  active: boolean;
}

function esUsuarioApi(x: unknown): x is UsuarioApi {
  if (typeof x === "object") {
    if (x !== null) {
      const o = x as Record<string, unknown>;
      if (typeof o.id === "number") {
        if (typeof o.name === "string") {
          if (typeof o.email === "string") {
            if (typeof o.active === "boolean") {
              return true;
            }
          }
        }
      }
    }
  }
  return false;
}

async function nombresActivos(json: string): Promise<string[]> {
  await new Promise<void>((resolver) => setTimeout(resolver, 10));
  let datos: unknown = null;
  try {
    datos = JSON.parse(json);
  } catch {
    throw new Error("JSON inválido");
  }
  if (Array.isArray(datos)) {
    const r: string[] = [];
    for (let i = 0; i < datos.length; i++) {
      if (esUsuarioApi(datos[i])) {
        if (datos[i].active === true) {
          r.push(datos[i].name);
        }
      }
    }
    return r;
  } else {
    throw new Error("JSON inválido");
  }
}

const ejemplo = '[{"id":1,"name":"Ana","email":"a@x.com","active":true},{"id":2,"name":"Luis","email":"l@x.com","active":false},{"id":"3"}]';
nombresActivos(ejemplo).then((nombres) => console.log("Activos:", nombres));
''',
            smells=['El type guard anida un if dentro de otro hasta perder el hilo.',
                'El else después de un throw o return sobra.',
                'La espera se escribe en línea y el bucle usa índices en vez de recorrer los elementos.'],
            rules=[('Sin if anidados en cadena (a lo sumo 2 llaves seguidas de if)', r'''\{\s*if\b''', 0, 2),
                   ('Validación con condiciones combinadas (&&)', r'''&&''', 3, 99),
                   ('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0),
                   ('Sin else', r'''\belse\b''', 0, 0)],
            solution=r'''interface UsuarioApi {
  id: number;
  name: string;
  email: string;
  active: boolean;
}

function esUsuarioApi(x: unknown): x is UsuarioApi {
  if (typeof x !== "object" || x === null) return false;
  const campos = x as Record<string, unknown>;
  return typeof campos.id === "number" && typeof campos.name === "string" && typeof campos.email === "string" && typeof campos.active === "boolean";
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
  for (const dato of datos) {
    if (esUsuarioApi(dato) && dato.active) {
      nombres.push(dato.name);
    }
  }
  return nombres;
}

const ejemplo = '[{"id":1,"name":"Ana","email":"a@x.com","active":true},{"id":2,"name":"Luis","email":"l@x.com","active":false},{"id":"3"}]';
nombresActivos(ejemplo).then((nombres) => console.log("Activos:", nombres));
'''),
    ),
    "8.2": dict(
        incident=dict(
            story='Soporte: tras borrar una tarea y crear otra, dos tareas distintas comparten el mismo id y borrar una se lleva las dos.',
            log='3 [ 2, 3, 3 ]',
            code=r'''interface Tarea { id: number; titulo: string }
let tareas: Tarea[] = [];

function crear(titulo: string): Tarea {
  const tarea: Tarea = { id: tareas.length + 1, titulo };
  tareas.push(tarea);
  return tarea;
}

crear("a"); crear("b"); crear("c");
tareas = tareas.filter((t) => t.id !== 1);
console.log(crear("d").id, tareas.map((t) => t.id));
''',
            options=['El método `filter` modifica el arreglo original y deja huecos en los índices.',
                'El id se calcula con `tareas.length + 1`: tras borrar una tarea el arreglo se acorta y el siguiente id se repite; hay que usar un contador que solo suba.',
                'La función `crear` devuelve siempre el mismo objeto, por eso los ids se repiten.',
                'Los ids deben ser texto, porque los números se pisan al compararlos.'],
            correct=1,
            why='La longitud de la lista no es un identificador: baja cuando borras. Guarda un contador aparte (`let siguienteId = 1; ... id: siguienteId++`) que nunca retroceda. Si algún día persistes en una base de datos, que ella genere el id.'),
        decide=dict(
            kind='tradeoff',
            q='Tu servidor guarda las tareas en un arreglo y las busca con `find` por id. ¿Qué haces cuando lleguen decenas de miles?',
            options=['Nada: `find` siempre es instantáneo.',
                'Mantener el arreglo mientras sean pocas (claro y simple) y pasar a un `Map<number, Tarea>` cuando las búsquedas por id pesen, porque ahí el acceso es de costo casi constante.',
                'Guardar cada tarea en una variable global distinta.',
                'Ordenar el arreglo en cada petición para encontrar más rápido.'],
            correct=1,
            why='`find` recorre elemento por elemento: con 20 tareas es invisible, con 100 000 no. Un `Map` indexa por id, a cambio de un poco más de código y memoria. Mide antes de complicar: el arreglo gana en claridad mientras el volumen sea pequeño.'),
        refactor=dict(
            story='El servidor de tareas funciona, pero manejar es una pirámide de else con códigos de estado sueltos.',
            code=r'''interface Peticion {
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
  if (p.ruta === "/tareas") {
    if (p.metodo === "GET") {
      return { estado: 200, cuerpo: tareas };
    } else if (p.metodo === "POST") {
      const titulo: string | null = tituloDe(p.cuerpo);
      if (titulo === null) {
        return { estado: 400, cuerpo: "Cuerpo inválido" };
      } else {
        const nueva: Tarea = { id: siguienteId++, titulo, hecha: false };
        tareas.push(nueva);
        return { estado: 201, cuerpo: nueva };
      }
    } else {
      return { estado: 404, cuerpo: "No encontrado" };
    }
  } else {
    const m = /^\/tareas\/(\d+)$/.exec(p.ruta);
    if (m !== null && (p.metodo === "GET" || p.metodo === "DELETE")) {
      const id: number = Number(m[1]);
      const tarea: Tarea | undefined = tareas.find((x) => x.id === id);
      if (tarea === undefined) {
        return { estado: 404, cuerpo: "No existe" };
      } else if (p.metodo === "GET") {
        return { estado: 200, cuerpo: tarea };
      } else {
        tareas = tareas.filter((x) => x.id !== id);
        return { estado: 200, cuerpo: "Eliminada" };
      }
    } else {
      return { estado: 404, cuerpo: "No encontrado" };
    }
  }
}

console.log(manejar({ metodo: "GET", ruta: "/tareas" }));
console.log(manejar({ metodo: "GET", ruta: "/otra" }));
''',
            smells=['Los else anidados forman una pirámide: cuesta ver qué ruta responde qué.',
                'Los códigos 200, 201, 400 y 404 se escriben sueltos en cada respuesta.',
                'Hay nombres de una letra.'],
            rules=[('Sin else', r'''\belse\b''', 0, 0),
                   ('Códigos de estado en constantes con nombre', r'''\bconst\s+[A-Z_]+\s*:\s*number''', 4, 9),
                   ('Sin números de estado sueltos en las respuestas', r'''estado:\s*\d+''', 0, 0),
                   ('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0)],
            solution=r'''interface Peticion {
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

const OK: number = 200;
const CREADO: number = 201;
const INVALIDO: number = 400;
const NO_ENCONTRADO: number = 404;

let tareas: Tarea[] = [];
let siguienteId: number = 1;

function tituloDe(cuerpo: unknown): string | null {
  if (typeof cuerpo === "object" && cuerpo !== null && "titulo" in cuerpo) {
    const titulo: unknown = cuerpo.titulo;
    if (typeof titulo === "string" && titulo.trim() !== "") {
      return titulo;
    }
  }
  return null;
}

function manejar(p: Peticion): Respuesta {
  if (p.ruta === "/tareas" && p.metodo === "GET") {
    return { estado: OK, cuerpo: tareas };
  }
  if (p.ruta === "/tareas" && p.metodo === "POST") {
    const titulo: string | null = tituloDe(p.cuerpo);
    if (titulo === null) {
      return { estado: INVALIDO, cuerpo: "Cuerpo inválido" };
    }
    const nueva: Tarea = { id: siguienteId++, titulo, hecha: false };
    tareas.push(nueva);
    return { estado: CREADO, cuerpo: nueva };
  }
  const coincidencia = /^\/tareas\/(\d+)$/.exec(p.ruta);
  if (coincidencia !== null && (p.metodo === "GET" || p.metodo === "DELETE")) {
    const id: number = Number(coincidencia[1]);
    const tarea: Tarea | undefined = tareas.find((t) => t.id === id);
    if (tarea === undefined) {
      return { estado: NO_ENCONTRADO, cuerpo: "No existe" };
    }
    if (p.metodo === "GET") {
      return { estado: OK, cuerpo: tarea };
    }
    tareas = tareas.filter((t) => t.id !== id);
    return { estado: OK, cuerpo: "Eliminada" };
  }
  return { estado: NO_ENCONTRADO, cuerpo: "No encontrado" };
}

console.log(manejar({ metodo: "GET", ruta: "/tareas" }));
console.log(manejar({ metodo: "GET", ruta: "/otra" }));
'''),
    ),
    "8.3": dict(
        incident=dict(
            story='Soporte: un cliente "devolvió" menos cinco manzanas y el stock subió de 10 a 15 sin que nadie las comprara.',
            log='true 15',
            code=r'''interface Item { nombre: string; cantidad: number }

class Inventario {
  private items: Item[] = [{ nombre: "Manzana", cantidad: 10 }];

  quitar(nombre: string, cantidad: number): boolean {
    const it: Item | undefined = this.items.find((x) => x.nombre === nombre);
    if (it === undefined || cantidad > it.cantidad) return false;
    it.cantidad -= cantidad;
    return true;
  }

  stock(nombre: string): number | undefined {
    return this.items.find((x) => x.nombre === nombre)?.cantidad;
  }
}

const inv = new Inventario();
console.log(inv.quitar("Manzana", -5), inv.stock("Manzana"));
''',
            options=['`find` devuelve una copia del ítem, por eso el stock cambia al revés.',
                'La resta `-=` con números negativos no funciona en TypeScript y suma por error.',
                'La condición `it === undefined` debería ir al final de la comprobación.',
                'Solo se vigila el límite superior (`cantidad > it.cantidad`): un negativo pasa la validación y `it.cantidad -= -5` suma stock; hay que rechazar también las cantidades que no sean mayores que 0.'],
            correct=3,
            why='Restar un negativo es sumar: matemáticas, no un fallo de TypeScript. Valida ambos extremos (`!(cantidad > 0) || cantidad > it.cantidad`); la forma `!(x > 0)` además atrapa NaN. Un tipo `number` no sabe de rangos, así que el control es tuyo.'),
        decide=dict(
            kind='edge',
            q='Tu `agregar` suma la cantidad cuando el nombre ya existe. Llega "Manzana" con precio 3, pero el inventario la tiene a precio 2. ¿Qué haces?',
            options=['Sumar la cantidad y quedarte con el precio nuevo, sin avisar.',
                'Crear un segundo ítem "Manzana" con el precio nuevo, para no perder información.',
                'Sumar la cantidad pero decidir una política explícita para el precio (conservar el existente, promediar o rechazar) y documentarla, en vez de dejarlo al azar.',
                'Lanzar `Item inválido` siempre que el nombre ya exista.'],
            correct=2,
            why='La regla "suma la cantidad" no dice nada del precio, y lo que no está decidido se decide solo (y mal). Un duplicado por nombre rompe `buscar`; rechazar siempre impide reponer stock. Elige una política, escríbela en un comentario y pruébala. Cambiaría si cada lote tuviera su propio precio: entonces modela lotes.'),
        refactor=dict(
            story='El inventario funciona, pero todo se recorre con índices, hay una rama por categoría y else por todos lados.',
            code=r'''type Categoria = "comida" | "ropa" | "tecnologia";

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
    const e: Item | undefined = this.buscar(item.nombre);
    if (e !== undefined) {
      e.cantidad = e.cantidad + item.cantidad;
    } else {
      this.items.push({ nombre: item.nombre, precio: item.precio, cantidad: item.cantidad, categoria: item.categoria });
    }
  }

  buscar(nombre: string): Item | undefined {
    for (let i = 0; i < this.items.length; i++) {
      if (this.items[i].nombre === nombre) {
        return this.items[i];
      }
    }
    return undefined;
  }

  quitar(nombre: string, cantidad: number): boolean {
    const it: Item | undefined = this.buscar(nombre);
    if (it === undefined) {
      return false;
    } else {
      if (!(cantidad > 0) || cantidad > it.cantidad) {
        return false;
      } else {
        it.cantidad = it.cantidad - cantidad;
        if (it.cantidad === 0) {
          const nuevos: Item[] = [];
          for (let i = 0; i < this.items.length; i++) {
            if (this.items[i] !== it) {
              nuevos.push(this.items[i]);
            }
          }
          this.items = nuevos;
        }
        return true;
      }
    }
  }

  bajoStock(minimo: number): string[] {
    const r: string[] = [];
    for (let i = 0; i < this.items.length; i++) {
      if (this.items[i].cantidad < minimo) {
        r.push(this.items[i].nombre);
      }
    }
    return r.sort();
  }

  valorTotal(): number {
    let t: number = 0;
    for (let i = 0; i < this.items.length; i++) {
      t = t + this.items[i].precio * this.items[i].cantidad;
    }
    return t;
  }

  valorPorCategoria(): Partial<Record<Categoria, number>> {
    const r: Partial<Record<Categoria, number>> = {};
    for (let i = 0; i < this.items.length; i++) {
      const v: number = this.items[i].precio * this.items[i].cantidad;
      if (this.items[i].categoria === "comida") {
        r.comida = (r.comida ?? 0) + v;
      } else if (this.items[i].categoria === "ropa") {
        r.ropa = (r.ropa ?? 0) + v;
      } else {
        r.tecnologia = (r.tecnologia ?? 0) + v;
      }
    }
    return r;
  }

  resumen(): string {
    return this.items.length + " productos, valor " + this.valorTotal();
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
            smells=['Todo se recorre por índice (this.items[i]) aunque casi nunca hace falta la posición.',
                'El valor por categoría tiene una rama por cada categoría, y agregar otra obliga a editar la función.',
                'Hay nombres de una letra y un else anidado en quitar.'],
            rules=[('Sin recorrer por índice (this.items[i])', r'''this\.items\[''', 0, 0),
                   ('Sin una rama por categoría', r'''categoria\s*===\s*[\"']''', 0, 0),
                   ('Sin nombres de una letra', r'''\b(?:const|let)\s+[a-z]\b''', 0, 0),
                   ('Sin else anidado', r'''\belse\s*\{\s*if\b''', 0, 0)],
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
'''),
    ),
}


def _aplicar_pilares():
    for lid, extra in _PILARES_NUEVOS.items():
        for clave, valor in extra.items():
            EXTRAS[lid].setdefault(clave, valor)


_aplicar_pilares()
