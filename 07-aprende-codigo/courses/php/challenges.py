# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): más difíciles que cualquier misión de su semana, cronometrados y sin
# pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]… (la mayoría ocultas 🔒).

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8,
         title="Jefe final: la cuenta regresiva del cohete",
         statement="""El cohete **Calcetín-1** despega dentro de una cantidad de segundos y el centro de control necesita un reloj legible.

Lee con `fgets(STDIN)` un entero `s >= 0` de segundos e imprime **exactamente dos líneas**:

1. `<d> d <h> h <m> m <s> s`: el tiempo descompuesto en días, horas, minutos y segundos, usando el máximo posible de cada unidad (por ejemplo, `3661` es `0 d 1 h 1 m 1 s`).
2. `Minutos totales: <s ÷ 60>`: la misma cantidad en minutos, con decimales si no es exacta (`90` → `1.5`; PHP imprime hasta 14 cifras significativas).

Te servirán `%`, `/` e `intdiv(a, b)`, que divide y descarta los decimales. Se prueba con muchas entradas, incluido el 0.""",
         starter="""<?php
$total = (int) trim(fgets(STDIN));
// Tu cuenta regresiva aquí
""",
         stdin="3661\n",
         solution=r'''<?php
$total = (int) trim(fgets(STDIN));
$dias = intdiv($total, 86400);
$horas = intdiv($total % 86400, 3600);
$minutos = intdiv($total % 3600, 60);
$segundos = $total % 60;
echo "$dias d $horas h $minutos m $segundos s\n";
echo "Minutos totales: " . ($total / 60) . "\n";
'''),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el dragón de Collatz",
         statement="""Un dragón guarda un número `n` y se aburre con este juego: si el número es **par** lo divide entre 2; si es **impar** lo multiplica por 3 y le suma 1; y repite hasta llegar a **1**. Se dice que siempre termina... pero nadie lo ha demostrado.

Lee con `fgets(STDIN)` el número `n` e imprime **tres líneas**:

- `Pasos: <k>`: cuántas veces aplicó la regla hasta llegar a 1.
- `Máximo: <m>`: el valor más grande que apareció en el camino (contando `n`).
- `Pares: <p>`: cuántas veces el número era par (cuando se dividió).

Si `n` no es un entero mayor o igual que 1 (por ejemplo `0`, `-5` o `2.5`), imprime solo `Inválido`. Para `n = 1`: `Pasos: 0`, `Máximo: 1`, `Pares: 0`.""",
         starter="""<?php
$entrada = trim(fgets(STDIN));
// Tu juego del dragón aquí
""",
         stdin="6\n",
         solution=r'''<?php
$entrada = trim((string) fgets(STDIN));
$n = filter_var($entrada, FILTER_VALIDATE_INT, ["options" => ["min_range" => 1]]);

if ($n === false) {
    echo "Inválido\n";
} else {
    $x = $n;
    $pasos = 0;
    $maximo = $n;
    $pares = 0;
    while ($x !== 1) {
        if ($x % 2 === 0) {
            $pares++;
            $x = intdiv($x, 2);
        } else {
            $x = 3 * $x + 1;
        }
        $pasos++;
        if ($x > $maximo) {
            $maximo = $x;
        }
    }
    echo "Pasos: $pasos\n";
    echo "Máximo: $maximo\n";
    echo "Pares: $pares\n";
}
'''),
    dict(id="D3", week=3, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el mago de los pergaminos",
         statement="""El mago Arreglón tiene dos pergaminos con números **ordenados de menor a mayor** y un hechizo para girar listas. Tú escribes sus dos funciones, **sin usar `sort`, `usort` ni `array_merge`** (el mago es purista):

- `function fusionar(array $a, array $b): array`: recibe dos arrays ya ordenados ascendentemente y devuelve un array **nuevo**, también ordenado, con todos los elementos de ambos (los repetidos se conservan). Recórrelos con dos índices a la vez.
- `function rotar(array $arreglo, int $k): array`: devuelve un array **nuevo** (lista con claves 0, 1, 2...) con los elementos desplazados `k` posiciones a la derecha (`rotar([1, 2, 3, 4, 5], 2)` da `[4, 5, 1, 2, 3]`). Con `k` negativo gira a la izquierda; `k` puede ser mayor que el largo del array y el array puede estar vacío.

Cuidado: en PHP el operador `%` con números negativos da un resultado negativo.""",
         starter="""<?php
function fusionar(array $a, array $b): array {
    // ...
}

function rotar(array $arreglo, int $k): array {
    // ...
}
""",
         solution=r'''<?php
function fusionar(array $a, array $b): array {
    $resultado = [];
    $i = 0;
    $j = 0;
    while ($i < count($a) && $j < count($b)) {
        if ($a[$i] <= $b[$j]) {
            $resultado[] = $a[$i];
            $i++;
        } else {
            $resultado[] = $b[$j];
            $j++;
        }
    }
    while ($i < count($a)) {
        $resultado[] = $a[$i++];
    }
    while ($j < count($b)) {
        $resultado[] = $b[$j++];
    }
    return $resultado;
}

function rotar(array $arreglo, int $k): array {
    $n = count($arreglo);
    if ($n === 0) {
        return [];
    }
    $desplazamiento = (($k % $n) + $n) % $n;
    $resultado = array_fill(0, $n, null);
    for ($i = 0; $i < $n; $i++) {
        $resultado[($i + $desplazamiento) % $n] = $arreglo[$i];
    }
    return $resultado;
}

echo json_encode(fusionar([1, 3, 5], [2, 4, 6])), "\n";
echo json_encode(rotar([1, 2, 3, 4, 5], 2)), "\n";
'''),
    dict(id="D4", week=4, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el detective y el agente secreto",
         statement="""La agencia necesita dos herramientas para sus mensajes interceptados:

- `function analizar(string $texto): array`: devuelve un array asociativo con exactamente tres claves: `palabras` (cuántas palabras hay), `masLarga` (la palabra más larga, en minúsculas; si empatan, la primera; `""` si no hay) y `unicas` (cuántas palabras distintas hay, sin distinguir mayúsculas). Una **palabra** es una secuencia seguida de letras **a-z / A-Z** o dígitos; todo lo demás (espacios, signos, tildes, `ñ`) separa palabras. `"R2D2 y C3PO"` tiene 3 palabras.
- `function cifrarCesar(string $texto, int $k): string`: desplaza cada letra **a-z / A-Z** `k` posiciones en el abecedario inglés (de la `z` se vuelve a la `a`), conservando mayúsculas y minúsculas. Cualquier otro carácter (espacios, signos, `ñ`, tildes, dígitos) se queda igual. `k` puede ser negativo o mayor que 26: `cifrarCesar("Hola, Mundo!", 3)` da `"Krod, Pxqgr!"`.""",
         starter="""<?php
function analizar(string $texto): array {
    // ...
}

function cifrarCesar(string $texto, int $k): string {
    // ...
}
""",
         solution=r'''<?php
function analizar(string $texto): array {
    preg_match_all('/[a-z0-9]+/', strtolower($texto), $m);
    $palabras = $m[0];
    $masLarga = "";
    foreach ($palabras as $p) {
        if (strlen($p) > strlen($masLarga)) {
            $masLarga = $p;
        }
    }
    return ["palabras" => count($palabras), "masLarga" => $masLarga, "unicas" => count(array_unique($palabras))];
}

function cifrarCesar(string $texto, int $k): string {
    $desplazamiento = (($k % 26) + 26) % 26;
    $resultado = "";
    for ($i = 0; $i < strlen($texto); $i++) {
        $c = ord($texto[$i]);
        if ($c >= 97 && $c <= 122) {
            $resultado .= chr((($c - 97 + $desplazamiento) % 26) + 97);
        } elseif ($c >= 65 && $c <= 90) {
            $resultado .= chr((($c - 65 + $desplazamiento) % 26) + 65);
        } else {
            $resultado .= $texto[$i];
        }
    }
    return $resultado;
}

echo json_encode(analizar("Hola, mundo! Hola.")), "\n";
echo cifrarCesar("Hola, Mundo!", 3), "\n";
'''),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el libro mayor de la tienda de pociones",
         statement="""La tienda de pociones te manda su libro de ventas como **texto JSON**: una lista de ventas `{ "vendedor": "Ana", "monto": 100, "fecha": "2024-03-05" }`. Escribe `function procesarVentas(string $json): array` que devuelva un array asociativo con exactamente cuatro claves:

- `totalPorVendedor`: array `[nombre => suma de sus montos]`.
- `mejorVendedor`: el nombre con mayor total (si empatan, el que apareció primero en la lista; `null` si no hay ventas válidas).
- `ventasPorMes`: array `["AAAA-MM" => cuántas ventas válidas hubo ese mes]` (el mes son los primeros 7 caracteres de la fecha).
- `descartadas`: cuántas ventas se ignoraron.

Una venta es **inválida** (se descarta y no cuenta en nada más) si su `monto` no es un **número** mayor que 0: un monto de texto como `"99"`, `0`, negativo o `null`. Una lista vacía es válida. Ojo: `json_decode($json, true)` convierte los objetos en arrays asociativos.""",
         starter="""<?php
function procesarVentas(string $json): array {
    // ...
}
""",
         solution=r'''<?php
function procesarVentas(string $json): array {
    $ventas = json_decode($json, true) ?? [];
    $totalPorVendedor = [];
    $ventasPorMes = [];
    $descartadas = 0;

    foreach ($ventas as $v) {
        $monto = $v["monto"] ?? null;
        if ((!is_int($monto) && !is_float($monto)) || $monto <= 0) {
            $descartadas++;
            continue;
        }
        $totalPorVendedor[$v["vendedor"]] = ($totalPorVendedor[$v["vendedor"]] ?? 0) + $monto;
        $mes = substr($v["fecha"], 0, 7);
        $ventasPorMes[$mes] = ($ventasPorMes[$mes] ?? 0) + 1;
    }

    $mejorVendedor = null;
    $mayor = -1;
    foreach ($totalPorVendedor as $nombre => $total) {
        if ($total > $mayor) {
            $mayor = $total;
            $mejorVendedor = $nombre;
        }
    }
    return [
        "totalPorVendedor" => $totalPorVendedor,
        "mejorVendedor" => $mejorVendedor,
        "ventasPorMes" => $ventasPorMes,
        "descartadas" => $descartadas,
    ];
}

$datos = '[{"vendedor":"Ana","monto":100,"fecha":"2024-03-05"},{"vendedor":"Luis","monto":0,"fecha":"2024-03-06"}]';
echo json_encode(procesarVentas($datos)), "\n";
'''),
    dict(id="D6", week=6, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la mochila sin fondo del aventurero",
         statement="""Tu aventurero carga objetos y la capacidad manda. Los nombres de los objetos son textos no numéricos (`"espada"`). Crea:

- `class Inventario` con `__construct(float $capacidad)` (guárdala en una propiedad `private`) y los métodos:
  - `costo(float $peso): float`: lo que pesa un objeto dentro de este inventario (aquí, el peso tal cual).
  - `agregar(string $nombre, float $peso): bool`: añade el objeto y devuelve `true`; devuelve `false` si el peso no es mayor que 0, si ya hay un objeto con ese nombre o si, sumando su `costo($peso)`, se pasaría de la capacidad (llegar justo a la capacidad es válido). Usa siempre `$this->costo($peso)`.
  - `quitar(string $nombre): bool`: lo saca y devuelve `true`, o `false` si no estaba.
  - `pesoTotal(): float`: suma de los costos de lo que hay dentro.
  - `items(): array`: los nombres, en orden de llegada.
  - `masPesado(): ?string`: el nombre del objeto de mayor costo (el primero si empatan; `null` si está vacío).
- `class MochilaMagica extends Inventario`: igual, pero cada objeto cuenta **la mitad** de su peso.""",
         starter="""<?php
class Inventario {
    // ...
}

class MochilaMagica extends Inventario {
    // ...
}
""",
         solution=r'''<?php
class Inventario {
    private array $objetos = [];

    public function __construct(private float $capacidad) {}

    public function costo(float $peso): float {
        return $peso;
    }

    public function agregar(string $nombre, float $peso): bool {
        if ($peso <= 0 || isset($this->objetos[$nombre])) {
            return false;
        }
        $costo = $this->costo($peso);
        if ($this->pesoTotal() + $costo > $this->capacidad) {
            return false;
        }
        $this->objetos[$nombre] = $costo;
        return true;
    }

    public function quitar(string $nombre): bool {
        if (!isset($this->objetos[$nombre])) {
            return false;
        }
        unset($this->objetos[$nombre]);
        return true;
    }

    public function pesoTotal(): float {
        return (float) array_sum($this->objetos);
    }

    public function items(): array {
        return array_keys($this->objetos);
    }

    public function masPesado(): ?string {
        $elegido = null;
        $mayor = -1;
        foreach ($this->objetos as $nombre => $costo) {
            if ($costo > $mayor) {
                $mayor = $costo;
                $elegido = $nombre;
            }
        }
        return $elegido;
    }
}

class MochilaMagica extends Inventario {
    public function costo(float $peso): float {
        return $peso / 2;
    }
}

$mochila = new MochilaMagica(10);
var_dump($mochila->agregar("yunque", 16));
echo $mochila->pesoTotal(), "\n";
'''),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el mensajero terco y la sala de alertas",
         statement="""Dos utilidades para un servidor que no se rinde:

**1. `function reintentar(callable $tarea, int $intentos): mixed`.** Llama a `$tarea($intento)` pasándole el número de intento (1, 2, 3...). Si lanza una `Exception`, vuelve a intentarlo, hasta `$intentos` llamadas **en total**. Devuelve lo que devuelva el primer intento exitoso. Si todos fallan, lanza `new RuntimeException("Falló tras N intentos: <mensaje del último error>")` (con `N = $intentos`). Si `$intentos` es menor que 1, lanza `new InvalidArgumentException("Intentos inválidos")`. Los `Error` de PHP (que no son `Exception`) **no se reintentan**: se dejan pasar.

**2. Alertas.** Crea el enum `Gravedad: int` con los casos `Info = 1`, `Aviso = 2` y `Critico = 3`, con:
- `etiqueta(): string`: el nombre del caso en mayúsculas (`"CRITICO"`).
- `static desdeTexto(string $texto): Gravedad`: busca el caso por su etiqueta, sin distinguir mayúsculas y ignorando espacios de los extremos; si no existe lanza `InvalidArgumentException("Gravedad desconocida: <texto original>")`.

Y `function procesarAlertas(array $lineas): array`: cada línea es `gravedad|mensaje` (el mensaje puede contener más barras `|` y se guarda sin espacios en los extremos). Devuelve `["criticas" => [...mensajes de las críticas, en orden...], "conteo" => ["INFO" => n, "AVISO" => n, "CRITICO" => n], "invalidas" => n]`. Una línea es **inválida** si no tiene `|`, si su mensaje queda vacío o si la gravedad es desconocida (y no cuenta en nada más). El conteo siempre trae las tres claves.""",
         starter="""<?php
function reintentar(callable $tarea, int $intentos): mixed {
    // ...
}

enum Gravedad: int {
    // ...
}

function procesarAlertas(array $lineas): array {
    // ...
}
""",
         solution=r'''<?php
function reintentar(callable $tarea, int $intentos): mixed {
    if ($intentos < 1) {
        throw new InvalidArgumentException("Intentos inválidos");
    }
    $ultimo = null;
    for ($i = 1; $i <= $intentos; $i++) {
        try {
            return $tarea($i);
        } catch (Exception $e) {
            $ultimo = $e;
        }
    }
    throw new RuntimeException("Falló tras $intentos intentos: " . $ultimo->getMessage());
}

enum Gravedad: int {
    case Info = 1;
    case Aviso = 2;
    case Critico = 3;

    public function etiqueta(): string {
        return strtoupper($this->name);
    }

    public static function desdeTexto(string $texto): Gravedad {
        foreach (self::cases() as $caso) {
            if ($caso->etiqueta() === strtoupper(trim($texto))) {
                return $caso;
            }
        }
        throw new InvalidArgumentException("Gravedad desconocida: $texto");
    }
}

function procesarAlertas(array $lineas): array {
    $conteo = ["INFO" => 0, "AVISO" => 0, "CRITICO" => 0];
    $criticas = [];
    $invalidas = 0;
    foreach ($lineas as $linea) {
        $partes = explode("|", $linea, 2);
        $mensaje = trim($partes[1] ?? "");
        try {
            if ($mensaje === "") {
                throw new InvalidArgumentException("Línea inválida");
            }
            $gravedad = Gravedad::desdeTexto($partes[0]);
        } catch (InvalidArgumentException $e) {
            $invalidas++;
            continue;
        }
        $conteo[$gravedad->etiqueta()]++;
        if ($gravedad === Gravedad::Critico) {
            $criticas[] = $mensaje;
        }
    }
    return ["criticas" => $criticas, "conteo" => $conteo, "invalidas" => $invalidas];
}

echo reintentar(fn(int $i) => "intento $i", 3), "\n";
echo json_encode(procesarAlertas(["info|Todo bien", "critico|Disco lleno"])), "\n";
'''),
    dict(id="D8", week=8, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el mini-banco de la terminal",
         statement="""Construye un **mini-banco** que lee comandos con `fgets(STDIN)`, uno por línea, hasta que aparezca `FIN` o la entrada se acabe (`fgets` devuelve `false`). Cada comando imprime su respuesta; al terminar imprime `Fin del programa`.

Los comandos no distinguen mayúsculas (`crear` = `CREAR`), pero los **nombres de cuenta sí**. Las líneas vacías se ignoran. Las partes se separan por uno o más espacios. Los montos son números (decimales permitidos). Los nombres de cuenta son textos no numéricos.

| Comando | Qué hace | Respuesta |
|---|---|---|
| `CREAR nombre saldo` | crea una cuenta (saldo inicial ≥ 0) | `OK` |
| `DEPOSITAR nombre monto` | suma un monto > 0 | `OK` |
| `RETIRAR nombre monto` | resta un monto > 0 | `OK` |
| `TRANSFERIR origen destino monto` | mueve un monto > 0 | `OK` |
| `SALDO nombre` | consulta | `nombre: saldo` |
| `RESUMEN` | todas las cuentas, de mayor a menor saldo (si empatan, por nombre alfabético), y al final el total | `nombre: saldo` por línea y `Total: suma` |

Errores (imprime la línea y no cambia nada), comprobados **en este orden**: cantidad de partes incorrecta → `ERROR: argumentos`; cuenta que no existe (`CREAR`: la cuenta ya existe → `ERROR: ya existe`) → `ERROR: no existe`; en `TRANSFERIR`, origen igual a destino → `ERROR: misma cuenta`; monto que no es un número válido o no cumple su regla → `ERROR: monto inválido`; saldo menor que el monto al retirar o transferir → `ERROR: fondos insuficientes`. En `CREAR` el orden es: argumentos, monto inválido, ya existe. Un comando desconocido → `ERROR: comando desconocido`.""",
         starter="""<?php
$cuentas = [];

// Tu banco aquí

echo "Fin del programa\\n";
""",
         stdin="CREAR Ana 100\nCREAR Luis 50\nDEPOSITAR Ana 25\nRETIRAR Luis 20\nTRANSFERIR Ana Luis 45\nSALDO Ana\nRESUMEN\nFIN\n",
         solution=r'''<?php
$cuentas = [];

function ejecutar(array $partes, array &$cuentas): array {
    $comando = strtoupper(array_shift($partes));
    $a = $partes;
    switch ($comando) {
        case "CREAR":
            if (count($a) !== 2) {
                return ["ERROR: argumentos"];
            }
            if (!is_numeric($a[1]) || (float) $a[1] < 0) {
                return ["ERROR: monto inválido"];
            }
            if (isset($cuentas[$a[0]])) {
                return ["ERROR: ya existe"];
            }
            $cuentas[$a[0]] = (float) $a[1];
            return ["OK"];
        case "DEPOSITAR":
        case "RETIRAR":
            if (count($a) !== 2) {
                return ["ERROR: argumentos"];
            }
            if (!isset($cuentas[$a[0]])) {
                return ["ERROR: no existe"];
            }
            if (!is_numeric($a[1]) || (float) $a[1] <= 0) {
                return ["ERROR: monto inválido"];
            }
            $monto = (float) $a[1];
            if ($comando === "DEPOSITAR") {
                $cuentas[$a[0]] += $monto;
            } else {
                if ($monto > $cuentas[$a[0]]) {
                    return ["ERROR: fondos insuficientes"];
                }
                $cuentas[$a[0]] -= $monto;
            }
            return ["OK"];
        case "TRANSFERIR":
            if (count($a) !== 3) {
                return ["ERROR: argumentos"];
            }
            if (!isset($cuentas[$a[0]]) || !isset($cuentas[$a[1]])) {
                return ["ERROR: no existe"];
            }
            if ($a[0] === $a[1]) {
                return ["ERROR: misma cuenta"];
            }
            if (!is_numeric($a[2]) || (float) $a[2] <= 0) {
                return ["ERROR: monto inválido"];
            }
            $monto = (float) $a[2];
            if ($monto > $cuentas[$a[0]]) {
                return ["ERROR: fondos insuficientes"];
            }
            $cuentas[$a[0]] -= $monto;
            $cuentas[$a[1]] += $monto;
            return ["OK"];
        case "SALDO":
            if (count($a) !== 1) {
                return ["ERROR: argumentos"];
            }
            if (!isset($cuentas[$a[0]])) {
                return ["ERROR: no existe"];
            }
            return ["{$a[0]}: {$cuentas[$a[0]]}"];
        case "RESUMEN":
            if (count($a) !== 0) {
                return ["ERROR: argumentos"];
            }
            $nombres = array_keys($cuentas);
            usort($nombres, fn($x, $y) => $cuentas[$y] <=> $cuentas[$x] ?: strcmp($x, $y));
            $salida = [];
            foreach ($nombres as $nombre) {
                $salida[] = "$nombre: {$cuentas[$nombre]}";
            }
            $salida[] = "Total: " . array_sum($cuentas);
            return $salida;
        default:
            return ["ERROR: comando desconocido"];
    }
}

while (($entrada = fgets(STDIN)) !== false) {
    $entrada = trim($entrada);
    if (strtoupper($entrada) === "FIN") {
        break;
    }
    if ($entrada === "") {
        continue;
    }
    foreach (ejecutar(preg_split('/\s+/', $entrada), $cuentas) as $linea) {
        echo $linea, "\n";
    }
}
echo "Fin del programa\n";
'''),
]
