# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): más difíciles que cualquier misión de su semana, cronometrados y sin
# pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]… (la mayoría ocultas 🔒).

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8,
         title="Jefe final: la cuenta regresiva del cohete",
         statement="""El cohete **Calcetín-1** despega dentro de una cantidad de segundos y el centro de control necesita un reloj legible.

Lee con `prompt()` (sin texto) un entero `s >= 0` de segundos e imprime **exactamente dos líneas**:

1. `<d> d <h> h <m> m <s> s`: el tiempo descompuesto en días, horas, minutos y segundos, usando el máximo posible de cada unidad (por ejemplo, `3661` es `0 d 1 h 1 m 1 s`).
2. `Minutos totales: <s ÷ 60>`: la misma cantidad en minutos, con decimales si no es exacta (`90` → `1.5`).

Te servirán `%`, `/` y `Math.floor(x)`, que redondea hacia abajo. Se prueba con muchas entradas, incluido el 0.""",
         starter="""const total = Number(prompt());
// Tu cuenta regresiva aquí
""",
         stdin="3661\n",
         solution=r'''const total = Number(prompt());
const dias = Math.floor(total / 86400);
const horas = Math.floor((total % 86400) / 3600);
const minutos = Math.floor((total % 3600) / 60);
const segundos = total % 60;
console.log(`${dias} d ${horas} h ${minutos} m ${segundos} s`);
console.log(`Minutos totales: ${total / 60}`);
'''),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el dragón de Collatz",
         statement="""Un dragón guarda un número `n` y se aburre con este juego: si el número es **par** lo divide entre 2; si es **impar** lo multiplica por 3 y le suma 1; y repite hasta llegar a **1**. Se dice que siempre termina... pero nadie lo ha demostrado.

Lee con `prompt()` (sin texto) el número `n` e imprime **tres líneas**:

- `Pasos: <k>`: cuántas veces aplicó la regla hasta llegar a 1.
- `Máximo: <m>`: el valor más grande que apareció en el camino (contando `n`).
- `Pares: <p>`: cuántas veces el número era par (cuando se dividió).

Si `n` no es un entero mayor o igual que 1, imprime solo `Inválido`. Para `n = 1`: `Pasos: 0`, `Máximo: 1`, `Pares: 0`.""",
         starter="""const n = Number(prompt());
// Tu juego del dragón aquí
""",
         stdin="6\n",
         solution=r'''const n = Number(prompt());

if (!Number.isInteger(n) || n < 1) {
  console.log("Inválido");
} else {
  let x = n;
  let pasos = 0;
  let maximo = n;
  let pares = 0;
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

- `function fusionar(a, b)`: recibe dos arreglos ya ordenados ascendentemente y devuelve un arreglo **nuevo**, también ordenado, con todos los elementos de ambos (los repetidos se conservan). Recórrelos con dos índices a la vez.
- `function rotar(arreglo, k)`: devuelve un arreglo **nuevo** con los elementos desplazados `k` posiciones a la derecha (`rotar([1, 2, 3, 4, 5], 2)` da `[4, 5, 1, 2, 3]`). Con `k` negativo gira a la izquierda; `k` puede ser mayor que el largo del arreglo y el arreglo puede estar vacío.

Ninguna función debe modificar los arreglos que recibe.""",
         starter="""function fusionar(a, b) {
  // ...
}

function rotar(arreglo, k) {
  // ...
}
""",
         solution=r'''function fusionar(a, b) {
  const resultado = [];
  let i = 0;
  let j = 0;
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

function rotar(arreglo, k) {
  const n = arreglo.length;
  if (n === 0) return [];
  const desplazamiento = ((k % n) + n) % n;
  const resultado = [];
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

- `function analizar(texto)`: devuelve un objeto con exactamente tres propiedades: `palabras` (cuántas palabras hay), `masLarga` (la palabra más larga, en minúsculas; si empatan, la primera; `""` si no hay) y `unicas` (cuántas palabras distintas hay, sin distinguir mayúsculas). Una **palabra** es una secuencia seguida de letras (con tildes y `ñ` incluidas) o dígitos; todo lo demás separa palabras. `"R2D2 y C3PO"` tiene 3 palabras.
- `function cifrarCesar(texto, k)`: desplaza cada letra **a-z / A-Z** `k` posiciones en el abecedario inglés (de la `z` se vuelve a la `a`), conservando mayúsculas y minúsculas. Cualquier otro carácter (espacios, signos, `ñ`, tildes, dígitos) se queda igual. `k` puede ser negativo o mayor que 26: `cifrarCesar("Hola, Mundo!", 3)` da `"Krod, Pxqgr!"`.""",
         starter="""function analizar(texto) {
  // ...
}

function cifrarCesar(texto, k) {
  // ...
}
""",
         solution=r'''function analizar(texto) {
  const palabras = texto.toLowerCase().match(/[\p{L}\p{N}]+/gu) ?? [];
  const masLarga = palabras.reduce((mejor, p) => (p.length > mejor.length ? p : mejor), "");
  return { palabras: palabras.length, masLarga, unicas: new Set(palabras).size };
}

function cifrarCesar(texto, k) {
  const desplazamiento = ((k % 26) + 26) % 26;
  return texto.replace(/[a-z]/gi, (letra) => {
    const base = letra <= "Z" ? 65 : 97;
    return String.fromCharCode(((letra.charCodeAt(0) - base + desplazamiento) % 26) + base);
  });
}

console.log(analizar("Hola, mundo! Hola."));
console.log(cifrarCesar("Hola, Mundo!", 3));
'''),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el libro mayor de la tienda de pociones",
         statement="""La tienda de pociones te manda su libro de ventas como **texto JSON**: un arreglo de ventas `{ "vendedor": "Ana", "monto": 100, "fecha": "2024-03-05" }`. Escribe `function procesarVentas(json)` que devuelva un objeto con exactamente cuatro propiedades:

- `totalPorVendedor`: objeto `{ nombre: suma de sus montos }`.
- `mejorVendedor`: el nombre con mayor total (si empatan, el que apareció primero en la lista; `null` si no hay ventas válidas).
- `ventasPorMes`: objeto `{ "AAAA-MM": cuántas ventas válidas hubo ese mes }` (el mes son los primeros 7 caracteres de la fecha).
- `descartadas`: cuántas ventas se ignoraron.

Una venta es **inválida** (se descarta y no cuenta en nada más) si su `monto` no es un **número** mayor que 0: un monto de texto como `"99"`, `0`, negativo o `null`. Un arreglo vacío es válido.""",
         starter="""function procesarVentas(json) {
  // ...
}
""",
         solution=r'''function procesarVentas(json) {
  const ventas = JSON.parse(json);
  const totalPorVendedor = {};
  const ventasPorMes = {};
  let descartadas = 0;

  for (const v of ventas) {
    if (typeof v.monto !== "number" || !(v.monto > 0)) {
      descartadas++;
      continue;
    }
    totalPorVendedor[v.vendedor] = (totalPorVendedor[v.vendedor] ?? 0) + v.monto;
    const mes = v.fecha.slice(0, 7);
    ventasPorMes[mes] = (ventasPorMes[mes] ?? 0) + 1;
  }

  let mejorVendedor = null;
  let mayor = -1;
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

- `class Inventario` con `constructor(capacidad)` (guárdala en un campo privado) y:
  - `costo(peso)`: lo que pesa un objeto dentro de este inventario (aquí, el peso tal cual).
  - `agregar(nombre, peso)`: añade el objeto y devuelve `true`; devuelve `false` si el peso no es mayor que 0, si ya hay un objeto con ese nombre o si, sumando su `costo(peso)`, se pasaría de la capacidad (llegar justo a la capacidad es válido). Usa siempre `this.costo(peso)`.
  - `quitar(nombre)`: lo saca y devuelve `true`, o `false` si no estaba.
  - getter `pesoTotal`: suma de los costos de lo que hay dentro.
  - getter `items`: una **copia** del arreglo de nombres, en orden de llegada.
  - `masPesado()`: el nombre del objeto de mayor costo (el primero si empatan; `null` si está vacío).
- `class MochilaMagica extends Inventario`: igual, pero cada objeto cuenta **la mitad** de su peso.""",
         starter="""class Inventario {
  // ...
}

class MochilaMagica extends Inventario {
  // ...
}
""",
         solution=r'''class Inventario {
  #objetos = new Map();
  #capacidad;

  constructor(capacidad) {
    this.#capacidad = capacidad;
  }

  costo(peso) {
    return peso;
  }

  agregar(nombre, peso) {
    if (!(peso > 0) || this.#objetos.has(nombre)) return false;
    const costo = this.costo(peso);
    if (this.pesoTotal + costo > this.#capacidad) return false;
    this.#objetos.set(nombre, costo);
    return true;
  }

  quitar(nombre) {
    return this.#objetos.delete(nombre);
  }

  get pesoTotal() {
    let suma = 0;
    for (const costo of this.#objetos.values()) suma += costo;
    return suma;
  }

  get items() {
    return [...this.#objetos.keys()];
  }

  masPesado() {
    let elegido = null;
    let mayor = -1;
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
  costo(peso) {
    return peso / 2;
  }
}

const mochila = new MochilaMagica(10);
console.log(mochila.agregar("yunque", 16), mochila.pesoTotal);
'''),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el mensajero terco y la fila del banco",
         statement="""Dos utilidades asíncronas para un servidor que no se rinde:

- `async function reintentar(tarea, intentos, esperaMs)`: `tarea` es una función `async` sin parámetros. Llámala; si falla, espera `esperaMs` milisegundos y vuelve a intentarlo, hasta `intentos` llamadas **en total**. Devuelve lo que devuelva el primer intento exitoso. Si todos fallan, lanza `new Error("Falló tras N intentos: <mensaje del último error>")` (con `N = intentos`). **No** esperes después del último fallo. Si `intentos` es menor que 1, lanza `new Error("Intentos inválidos")`.
- `async function conLimite(tareas, limite)`: `tareas` es un arreglo de funciones que devuelven promesas. Ejecútalas haciendo que **como máximo `limite` corran a la vez** y devuelve un arreglo con los resultados **en el mismo orden** que las tareas. Si una falla, `conLimite` falla con ese error. Con `[]` devuelve `[]`.""",
         starter="""function esperar(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function reintentar(tarea, intentos, esperaMs) {
  // ...
}

async function conLimite(tareas, limite) {
  // ...
}
""",
         solution=r'''function esperar(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function reintentar(tarea, intentos, esperaMs) {
  if (intentos < 1) throw new Error("Intentos inválidos");
  let ultimo;
  for (let i = 1; i <= intentos; i++) {
    try {
      return await tarea();
    } catch (error) {
      ultimo = error;
      if (i < intentos) await esperar(esperaMs);
    }
  }
  throw new Error(`Falló tras ${intentos} intentos: ${ultimo.message}`);
}

async function conLimite(tareas, limite) {
  const resultados = new Array(tareas.length);
  let siguiente = 0;

  async function trabajador() {
    while (siguiente < tareas.length) {
      const i = siguiente++;
      resultados[i] = await tareas[i]();
    }
  }

  const trabajadores = [];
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
         statement="""Construye un **mini-banco** que lee comandos con `prompt()` (sin texto), uno por línea, hasta que aparezca `FIN` o la entrada se acabe (`prompt` devuelve `null`). Cada comando imprime su respuesta; al terminar imprime `Fin del programa`.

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
         starter="""const cuentas = new Map();

// Tu banco aquí

console.log("Fin del programa");
""",
         stdin="CREAR Ana 100\nCREAR Luis 50\nDEPOSITAR Ana 25\nRETIRAR Luis 20\nTRANSFERIR Ana Luis 45\nSALDO Ana\nRESUMEN\nFIN\n",
         solution=r'''const cuentas = new Map();

function esMonto(texto) {
  const n = Number(texto);
  return Number.isFinite(n) ? n : NaN;
}

function ejecutar(partes) {
  const [comando, ...a] = partes;
  switch (comando.toUpperCase()) {
    case "CREAR": {
      if (a.length !== 2) return ["ERROR: argumentos"];
      const saldo = esMonto(a[1]);
      if (!(saldo >= 0)) return ["ERROR: monto inválido"];
      if (cuentas.has(a[0])) return ["ERROR: ya existe"];
      cuentas.set(a[0], saldo);
      return ["OK"];
    }
    case "DEPOSITAR":
    case "RETIRAR": {
      if (a.length !== 2) return ["ERROR: argumentos"];
      if (!cuentas.has(a[0])) return ["ERROR: no existe"];
      const monto = esMonto(a[1]);
      if (!(monto > 0)) return ["ERROR: monto inválido"];
      if (comando.toUpperCase() === "DEPOSITAR") {
        cuentas.set(a[0], cuentas.get(a[0]) + monto);
      } else {
        if (monto > cuentas.get(a[0])) return ["ERROR: fondos insuficientes"];
        cuentas.set(a[0], cuentas.get(a[0]) - monto);
      }
      return ["OK"];
    }
    case "TRANSFERIR": {
      if (a.length !== 3) return ["ERROR: argumentos"];
      if (!cuentas.has(a[0]) || !cuentas.has(a[1])) return ["ERROR: no existe"];
      if (a[0] === a[1]) return ["ERROR: misma cuenta"];
      const monto = esMonto(a[2]);
      if (!(monto > 0)) return ["ERROR: monto inválido"];
      if (monto > cuentas.get(a[0])) return ["ERROR: fondos insuficientes"];
      cuentas.set(a[0], cuentas.get(a[0]) - monto);
      cuentas.set(a[1], cuentas.get(a[1]) + monto);
      return ["OK"];
    }
    case "SALDO":
      if (a.length !== 1) return ["ERROR: argumentos"];
      if (!cuentas.has(a[0])) return ["ERROR: no existe"];
      return [`${a[0]}: ${cuentas.get(a[0])}`];
    case "RESUMEN": {
      if (a.length !== 0) return ["ERROR: argumentos"];
      const orden = [...cuentas].sort((x, y) => y[1] - x[1] || (x[0] < y[0] ? -1 : 1));
      const total = orden.reduce((suma, [, saldo]) => suma + saldo, 0);
      return [...orden.map(([nombre, saldo]) => `${nombre}: ${saldo}`), `Total: ${total}`];
    }
    default:
      return ["ERROR: comando desconocido"];
  }
}

let entrada = prompt();
while (entrada !== null && entrada.trim().toUpperCase() !== "FIN") {
  if (entrada.trim() !== "") {
    for (const linea of ejecutar(entrada.trim().split(/\s+/))) console.log(linea);
  }
  entrada = prompt();
}
console.log("Fin del programa");
'''),
]
