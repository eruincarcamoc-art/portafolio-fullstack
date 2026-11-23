# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): más difíciles que cualquier misión de su semana, cronometrados y sin
# pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]… (la mayoría ocultas 🔒) y corren sobre el JS
# emitido; los tipos los exige `tsc --strict` y las revisiones de estructura de checks.py (anotaciones, sin `any`).

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8,
         title="Jefe final: la cuenta regresiva del cohete",
         statement="""El cohete **Calcetín-1** despega dentro de una cantidad de segundos y el centro de control necesita un reloj legible.

Lee con `prompt()` (sin texto) un entero `s >= 0` de segundos (`prompt` devuelve `string | null`: si llega `null`, usa 0) e imprime **exactamente dos líneas**:

1. `<d> d <h> h <m> m <s> s`: el tiempo descompuesto en días, horas, minutos y segundos, usando el máximo posible de cada unidad (por ejemplo, `3661` es `0 d 1 h 1 m 1 s`).
2. `Minutos totales: <s ÷ 60>`: la misma cantidad en minutos, con decimales si no es exacta (`90` → `1.5`).

Te servirán `%`, `/` y `Math.floor(x)`, que redondea hacia abajo. Anota cada variable con su tipo; el compilador corre con `--strict`. Se prueba con muchas entradas, incluido el 0.""",
         starter="""const total: number = Number(prompt() ?? "0");
// Tu cuenta regresiva aquí
""",
         stdin="3661\n",
         solution=r'''const total: number = Number(prompt() ?? "0");
const dias: number = Math.floor(total / 86400);
const horas: number = Math.floor((total % 86400) / 3600);
const minutos: number = Math.floor((total % 3600) / 60);
const segundos: number = total % 60;
console.log(`${dias} d ${horas} h ${minutos} m ${segundos} s`);
console.log(`Minutos totales: ${total / 60}`);
'''),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el dragón de Collatz",
         statement="""Un dragón guarda un número `n` y se aburre con este juego: si el número es **par** lo divide entre 2; si es **impar** lo multiplica por 3 y le suma 1; y repite hasta llegar a **1**. Se dice que siempre termina... pero nadie lo ha demostrado.

Lee con `prompt()` (sin texto) el número `n` (si llega `null`, trátalo como un número inválido) e imprime **tres líneas**:

- `Pasos: <k>`: cuántas veces aplicó la regla hasta llegar a 1.
- `Máximo: <m>`: el valor más grande que apareció en el camino (contando `n`).
- `Pares: <p>`: cuántas veces el número era par (cuando se dividió).

Si `n` no es un entero mayor o igual que 1, imprime solo `Inválido`. Para `n = 1`: `Pasos: 0`, `Máximo: 1`, `Pares: 0`. Declara los contadores con `: number`.""",
         starter="""const n: number = Number(prompt() ?? "");
// Tu juego del dragón aquí
""",
         stdin="6\n",
         solution=r'''const n: number = Number(prompt() ?? "");

if (!Number.isInteger(n) || n < 1) {
  console.log("Inválido");
} else {
  let x: number = n;
  let pasos: number = 0;
  let maximo: number = n;
  let pares: number = 0;
  while (x !== 1) {
    if (x % 2 === 0) {
      pares++;
      x = x / 2;
    } else {
      x = 3 * x + 1;
    }
    pasos++;
    if (x > maximo) maximo = x;
  }
  console.log(`Pasos: ${pasos}`);
  console.log(`Máximo: ${maximo}`);
  console.log(`Pares: ${pares}`);
}
'''),
    dict(id="D3", week=3, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el mago de los pergaminos",
         statement="""El mago Arreglón tiene dos pergaminos con números **ordenados de menor a mayor** y un hechizo para girar listas. Tú escribes sus dos funciones, **sin usar `sort`** (el mago es purista):

- `function fusionar(a: number[], b: number[]): number[]`: recibe dos arreglos ya ordenados ascendentemente y devuelve un arreglo **nuevo**, también ordenado, con todos los elementos de ambos (los repetidos se conservan). Recórrelos con dos índices a la vez.
- `function rotar<T>(arreglo: T[], k: number): T[]`: **genérica**, funciona con arreglos de cualquier tipo. Devuelve un arreglo **nuevo** con los elementos desplazados `k` posiciones a la derecha (`rotar([1, 2, 3, 4, 5], 2)` da `[4, 5, 1, 2, 3]`). Con `k` negativo gira a la izquierda; `k` puede ser mayor que el largo del arreglo y el arreglo puede estar vacío.

Ninguna función debe modificar los arreglos que recibe. Sin `any`.""",
         starter="""function fusionar(a: number[], b: number[]): number[] {
  // ...
}

function rotar<T>(arreglo: T[], k: number): T[] {
  // ...
}
""",
         solution=r'''function fusionar(a: number[], b: number[]): number[] {
  const resultado: number[] = [];
  let i: number = 0;
  let j: number = 0;
  while (i < a.length && j < b.length) {
    if (a[i] <= b[j]) {
      resultado.push(a[i]);
      i++;
    } else {
      resultado.push(b[j]);
      j++;
    }
  }
  while (i < a.length) resultado.push(a[i++]);
  while (j < b.length) resultado.push(b[j++]);
  return resultado;
}

function rotar<T>(arreglo: T[], k: number): T[] {
  const n: number = arreglo.length;
  if (n === 0) return [];
  const desplazamiento: number = ((k % n) + n) % n;
  const resultado: T[] = new Array<T>(n);
  for (let i = 0; i < n; i++) {
    resultado[(i + desplazamiento) % n] = arreglo[i];
  }
  return resultado;
}

console.log(fusionar([1, 3, 5], [2, 4, 6]));
console.log(rotar([1, 2, 3, 4, 5], 2));
'''),
    dict(id="D4", week=4, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el detective y el agente secreto",
         statement="""La agencia necesita dos herramientas para sus mensajes interceptados:

- `function analizar(texto: string): Analisis`: define `interface Analisis { palabras: number; masLarga: string; unicas: number }` y devuelve un objeto con exactamente esas tres propiedades: `palabras` (cuántas palabras hay), `masLarga` (la palabra más larga, en minúsculas; si empatan, la primera; `""` si no hay) y `unicas` (cuántas palabras distintas hay, sin distinguir mayúsculas). Una **palabra** es una secuencia seguida de letras (con tildes y `ñ` incluidas) o dígitos; todo lo demás separa palabras. `"R2D2 y C3PO"` tiene 3 palabras.
- `function cifrarCesar(texto: string, k: number): string`: desplaza cada letra **a-z / A-Z** `k` posiciones en el abecedario inglés (de la `z` se vuelve a la `a`), conservando mayúsculas y minúsculas. Cualquier otro carácter (espacios, signos, `ñ`, tildes, dígitos) se queda igual. `k` puede ser negativo o mayor que 26: `cifrarCesar("Hola, Mundo!", 3)` da `"Krod, Pxqgr!"`.""",
         starter="""interface Analisis {
  // ...
}

function analizar(texto: string): Analisis {
  // ...
}

function cifrarCesar(texto: string, k: number): string {
  // ...
}
""",
         solution=r'''interface Analisis {
  palabras: number;
  masLarga: string;
  unicas: number;
}

function analizar(texto: string): Analisis {
  const palabras: string[] = texto.toLowerCase().match(/[\p{L}\p{N}]+/gu) ?? [];
  const masLarga: string = palabras.reduce((mejor: string, p: string) => (p.length > mejor.length ? p : mejor), "");
  return { palabras: palabras.length, masLarga, unicas: new Set(palabras).size };
}

function cifrarCesar(texto: string, k: number): string {
  const desplazamiento: number = ((k % 26) + 26) % 26;
  return texto.replace(/[a-z]/gi, (letra: string): string => {
    const base: number = letra <= "Z" ? 65 : 97;
    return String.fromCharCode(((letra.charCodeAt(0) - base + desplazamiento) % 26) + base);
  });
}

console.log(analizar("Hola, mundo! Hola."));
console.log(cifrarCesar("Hola, Mundo!", 3));
'''),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el libro mayor de la tienda de pociones",
         statement="""La tienda de pociones te manda su libro de ventas como **texto JSON**: un arreglo de ventas `{ "vendedor": "Ana", "monto": 100, "fecha": "2024-03-05" }`. Escribe `function procesarVentas(json: string): ResumenVentas`, con `interface ResumenVentas` de exactamente cuatro propiedades:

- `totalPorVendedor: Record<string, number>`: `{ nombre: suma de sus montos }`.
- `mejorVendedor: string | null`: el nombre con mayor total (si empatan, el que apareció primero en la lista; `null` si no hay ventas válidas).
- `ventasPorMes: Record<string, number>`: `{ "AAAA-MM": cuántas ventas válidas hubo ese mes }` (el mes son los primeros 7 caracteres de la fecha).
- `descartadas: number`: cuántas ventas se ignoraron.

Una venta es **inválida** (se descarta y no cuenta en nada más) si su `monto` no es un **número** mayor que 0: un monto de texto como `"99"`, `0`, negativo o `null`. Un arreglo vacío es válido. `JSON.parse` devuelve `any`: guárdalo como `unknown` y valida cada venta con un type guard `function esVenta(x: unknown): x is Venta`, sin `any`.""",
         starter="""interface Venta {
  // ...
}

interface ResumenVentas {
  // ...
}

function esVenta(x: unknown): x is Venta {
  // ...
}

function procesarVentas(json: string): ResumenVentas {
  // ...
}
""",
         solution=r'''interface Venta {
  vendedor: string;
  monto: number;
  fecha: string;
}

interface ResumenVentas {
  totalPorVendedor: Record<string, number>;
  mejorVendedor: string | null;
  ventasPorMes: Record<string, number>;
  descartadas: number;
}

function esVenta(x: unknown): x is Venta {
  if (typeof x !== "object" || x === null) return false;
  const o = x as Record<string, unknown>;
  return typeof o.vendedor === "string" && typeof o.monto === "number" && typeof o.fecha === "string";
}

function procesarVentas(json: string): ResumenVentas {
  const datos: unknown = JSON.parse(json);
  const ventas: unknown[] = Array.isArray(datos) ? datos : [];
  const totalPorVendedor: Record<string, number> = {};
  const ventasPorMes: Record<string, number> = {};
  let descartadas: number = 0;

  for (const v of ventas) {
    if (!esVenta(v) || !(v.monto > 0)) {
      descartadas++;
      continue;
    }
    totalPorVendedor[v.vendedor] = (totalPorVendedor[v.vendedor] ?? 0) + v.monto;
    const mes: string = v.fecha.slice(0, 7);
    ventasPorMes[mes] = (ventasPorMes[mes] ?? 0) + 1;
  }

  let mejorVendedor: string | null = null;
  let mayor: number = -1;
  for (const [nombre, total] of Object.entries(totalPorVendedor)) {
    if (total > mayor) {
      mayor = total;
      mejorVendedor = nombre;
    }
  }
  return { totalPorVendedor, mejorVendedor, ventasPorMes, descartadas };
}

const datos = '[{"vendedor":"Ana","monto":100,"fecha":"2024-03-05"},{"vendedor":"Luis","monto":0,"fecha":"2024-03-06"}]';
console.log(procesarVentas(datos));
'''),
    dict(id="D6", week=6, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la mochila sin fondo del aventurero",
         statement="""Tu aventurero carga objetos y la capacidad manda. Crea:

- `class Inventario` con `constructor(capacidad: number)` (guárdala en un campo privado `#`) y:
  - `costo(peso: number): number`: lo que pesa un objeto dentro de este inventario (aquí, el peso tal cual).
  - `agregar(nombre: string, peso: number): boolean`: añade el objeto y devuelve `true`; devuelve `false` si el peso no es mayor que 0, si ya hay un objeto con ese nombre o si, sumando su `costo(peso)`, se pasaría de la capacidad (llegar justo a la capacidad es válido). Usa siempre `this.costo(peso)`.
  - `quitar(nombre: string): boolean`: lo saca y devuelve `true`, o `false` si no estaba.
  - getter `pesoTotal: number`: suma de los costos de lo que hay dentro.
  - getter `items: string[]`: una **copia** del arreglo de nombres, en orden de llegada.
  - `masPesado(): string | null`: el nombre del objeto de mayor costo (el primero si empatan; `null` si está vacío).
- `class MochilaMagica extends Inventario`: igual, pero cada objeto cuenta **la mitad** de su peso.

Todos los miembros llevan tipos explícitos; sin `any`.""",
         starter="""class Inventario {
  // ...
}

class MochilaMagica extends Inventario {
  // ...
}
""",
         solution=r'''class Inventario {
  #objetos: Map<string, number> = new Map<string, number>();
  #capacidad: number;

  constructor(capacidad: number) {
    this.#capacidad = capacidad;
  }

  costo(peso: number): number {
    return peso;
  }

  agregar(nombre: string, peso: number): boolean {
    if (!(peso > 0) || this.#objetos.has(nombre)) return false;
    const costo: number = this.costo(peso);
    if (this.pesoTotal + costo > this.#capacidad) return false;
    this.#objetos.set(nombre, costo);
    return true;
  }

  quitar(nombre: string): boolean {
    return this.#objetos.delete(nombre);
  }

  get pesoTotal(): number {
    let suma: number = 0;
    for (const costo of this.#objetos.values()) suma += costo;
    return suma;
  }

  get items(): string[] {
    return [...this.#objetos.keys()];
  }

  masPesado(): string | null {
    let elegido: string | null = null;
    let mayor: number = -1;
    for (const [nombre, costo] of this.#objetos) {
      if (costo > mayor) {
        mayor = costo;
        elegido = nombre;
      }
    }
    return elegido;
  }
}

class MochilaMagica extends Inventario {
  override costo(peso: number): number {
    return peso / 2;
  }
}

const mochila = new MochilaMagica(10);
console.log(mochila.agregar("yunque", 16), mochila.pesoTotal);
'''),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el mensajero terco y la fila del banco",
         statement="""Dos utilidades asíncronas y **genéricas** para un servidor que no se rinde:

- `async function reintentar<T>(tarea: () => Promise<T>, intentos: number, esperaMs: number): Promise<T>`: llama a `tarea`; si falla, espera `esperaMs` milisegundos y vuelve a intentarlo, hasta `intentos` llamadas **en total**. Devuelve lo que devuelva el primer intento exitoso. Si todos fallan, lanza `new Error("Falló tras N intentos: <mensaje del último error>")` (con `N = intentos`). **No** esperes después del último fallo. Si `intentos` es menor que 1, lanza `new Error("Intentos inválidos")`.
- `async function conLimite<T>(tareas: (() => Promise<T>)[], limite: number): Promise<T[]>`: ejecuta las tareas haciendo que **como máximo `limite` corran a la vez** y devuelve un arreglo con los resultados **en el mismo orden** que las tareas. Si una falla, `conLimite` falla con ese error. Con `[]` devuelve `[]`.

Lo que captura un `catch` es `unknown`: estréchalo (`error instanceof Error`) antes de leer su mensaje. Sin `any`.""",
         starter="""function esperar(ms: number): Promise<void> {
  return new Promise<void>((resolve) => setTimeout(resolve, ms));
}

async function reintentar<T>(tarea: () => Promise<T>, intentos: number, esperaMs: number): Promise<T> {
  // ...
}

async function conLimite<T>(tareas: (() => Promise<T>)[], limite: number): Promise<T[]> {
  // ...
}
""",
         solution=r'''function esperar(ms: number): Promise<void> {
  return new Promise<void>((resolve) => setTimeout(resolve, ms));
}

async function reintentar<T>(tarea: () => Promise<T>, intentos: number, esperaMs: number): Promise<T> {
  if (intentos < 1) throw new Error("Intentos inválidos");
  let ultimo: unknown;
  for (let i = 1; i <= intentos; i++) {
    try {
      return await tarea();
    } catch (error) {
      ultimo = error;
      if (i < intentos) await esperar(esperaMs);
    }
  }
  const mensaje: string = ultimo instanceof Error ? ultimo.message : String(ultimo);
  throw new Error(`Falló tras ${intentos} intentos: ${mensaje}`);
}

async function conLimite<T>(tareas: (() => Promise<T>)[], limite: number): Promise<T[]> {
  const resultados: T[] = new Array<T>(tareas.length);
  let siguiente: number = 0;

  async function trabajador(): Promise<void> {
    while (siguiente < tareas.length) {
      const i: number = siguiente++;
      resultados[i] = await tareas[i]();
    }
  }

  const trabajadores: Promise<void>[] = [];
  for (let k = 0; k < Math.min(limite, tareas.length); k++) {
    trabajadores.push(trabajador());
  }
  await Promise.all(trabajadores);
  return resultados;
}

reintentar(async () => "ok", 3, 10).then(console.log);
'''),
    dict(id="D8", week=8, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el mini-banco de la terminal",
         statement="""Construye un **mini-banco** tipado que lee comandos con `prompt()` (sin texto), uno por línea, hasta que aparezca `FIN` o la entrada se acabe (`prompt` devuelve `null`). Cada comando imprime su respuesta; al terminar imprime `Fin del programa`. Guarda las cuentas en un `Map<string, number>` y escribe tus funciones con tipos explícitos (por ejemplo, una que reciba las partes del comando como `string[]` y devuelva las líneas como `string[]`).

Los comandos no distinguen mayúsculas (`crear` = `CREAR`), pero los **nombres de cuenta sí**. Las líneas vacías se ignoran. Las partes se separan por uno o más espacios. Los montos son números (decimales permitidos).

| Comando | Qué hace | Respuesta |
|---|---|---|
| `CREAR nombre saldo` | crea una cuenta (saldo inicial ≥ 0) | `OK` |
| `DEPOSITAR nombre monto` | suma un monto > 0 | `OK` |
| `RETIRAR nombre monto` | resta un monto > 0 | `OK` |
| `TRANSFERIR origen destino monto` | mueve un monto > 0 | `OK` |
| `SALDO nombre` | consulta | `nombre: saldo` |
| `RESUMEN` | todas las cuentas, de mayor a menor saldo (si empatan, por nombre alfabético), y al final el total | `nombre: saldo` por línea y `Total: suma` |

Errores (imprime la línea y no cambia nada), comprobados **en este orden**: cantidad de partes incorrecta → `ERROR: argumentos`; cuenta que no existe (`CREAR`: la cuenta ya existe → `ERROR: ya existe`) → `ERROR: no existe`; en `TRANSFERIR`, origen igual a destino → `ERROR: misma cuenta`; monto que no es un número válido o no cumple su regla → `ERROR: monto inválido`; saldo menor que el monto al retirar o transferir → `ERROR: fondos insuficientes`. En `CREAR` el orden es: argumentos, monto inválido, ya existe. Un comando desconocido → `ERROR: comando desconocido`.""",
         starter="""const cuentas: Map<string, number> = new Map<string, number>();

// Tu banco aquí

console.log("Fin del programa");
""",
         stdin="CREAR Ana 100\nCREAR Luis 50\nDEPOSITAR Ana 25\nRETIRAR Luis 20\nTRANSFERIR Ana Luis 45\nSALDO Ana\nRESUMEN\nFIN\n",
         solution=r'''const cuentas: Map<string, number> = new Map<string, number>();

function esMonto(texto: string): number {
  const n: number = Number(texto);
  return Number.isFinite(n) ? n : NaN;
}

function saldoDe(nombre: string): number {
  return cuentas.get(nombre) ?? 0;
}

function ejecutar(partes: string[]): string[] {
  const comando: string = partes[0].toUpperCase();
  const a: string[] = partes.slice(1);
  switch (comando) {
    case "CREAR": {
      if (a.length !== 2) return ["ERROR: argumentos"];
      const saldo: number = esMonto(a[1]);
      if (!(saldo >= 0)) return ["ERROR: monto inválido"];
      if (cuentas.has(a[0])) return ["ERROR: ya existe"];
      cuentas.set(a[0], saldo);
      return ["OK"];
    }
    case "DEPOSITAR":
    case "RETIRAR": {
      if (a.length !== 2) return ["ERROR: argumentos"];
      if (!cuentas.has(a[0])) return ["ERROR: no existe"];
      const monto: number = esMonto(a[1]);
      if (!(monto > 0)) return ["ERROR: monto inválido"];
      if (comando === "DEPOSITAR") {
        cuentas.set(a[0], saldoDe(a[0]) + monto);
      } else {
        if (monto > saldoDe(a[0])) return ["ERROR: fondos insuficientes"];
        cuentas.set(a[0], saldoDe(a[0]) - monto);
      }
      return ["OK"];
    }
    case "TRANSFERIR": {
      if (a.length !== 3) return ["ERROR: argumentos"];
      if (!cuentas.has(a[0]) || !cuentas.has(a[1])) return ["ERROR: no existe"];
      if (a[0] === a[1]) return ["ERROR: misma cuenta"];
      const monto: number = esMonto(a[2]);
      if (!(monto > 0)) return ["ERROR: monto inválido"];
      if (monto > saldoDe(a[0])) return ["ERROR: fondos insuficientes"];
      cuentas.set(a[0], saldoDe(a[0]) - monto);
      cuentas.set(a[1], saldoDe(a[1]) + monto);
      return ["OK"];
    }
    case "SALDO":
      if (a.length !== 1) return ["ERROR: argumentos"];
      if (!cuentas.has(a[0])) return ["ERROR: no existe"];
      return [`${a[0]}: ${saldoDe(a[0])}`];
    case "RESUMEN": {
      if (a.length !== 0) return ["ERROR: argumentos"];
      const orden: [string, number][] = [...cuentas].sort((x, y) => y[1] - x[1] || (x[0] < y[0] ? -1 : 1));
      const total: number = orden.reduce((suma: number, [, saldo]) => suma + saldo, 0);
      return [...orden.map(([nombre, saldo]) => `${nombre}: ${saldo}`), `Total: ${total}`];
    }
    default:
      return ["ERROR: comando desconocido"];
  }
}

let entrada: string | null = prompt();
while (entrada !== null && entrada.trim().toUpperCase() !== "FIN") {
  if (entrada.trim() !== "") {
    for (const linea of ejecutar(entrada.trim().split(/\s+/))) console.log(linea);
  }
  entrada = prompt();
}
console.log("Fin del programa");
'''),
]
