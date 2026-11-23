# -*- coding: utf-8 -*-
# Fuente única del curso de PHP. Cada lección: teoría, código de ejemplo, ejercicio, solución y quiz.
# `stdin` alimenta a fgets(STDIN) (solo para generar la salida de ejemplo). Las salidas se generan con
#   py -3 tools/generar_salidas.py php

WEEKS = [
    (1, "Primeros pasos", "Tu primer script, variables, tipos y entrada con fgets(STDIN)."),
    (2, "Control de flujo", "Tomar decisiones con if y match, y repetir tareas con bucles."),
    (3, "Arrays y funciones", "Listas, arrays asociativos y funciones tipadas reutilizables."),
    (4, "Texto y funciones de arrays", "Strings y las herramientas estrella: array_map, array_filter, array_reduce y usort."),
    (5, "JSON y objetos", "json_encode y json_decode, el idioma de las APIs, y tus primeras clases."),
    (6, "Clases y herencia", "Encapsulamiento, readonly, herencia, interfaces y traits."),
    (7, "Excepciones y enums", "Manejar errores con try/catch y modelar opciones con enums (PHP 8.1+)."),
    (8, "Backend y proyecto", "Fechas, un router que responde JSON y un proyecto final."),
]

LESSONS = []


def L(**kw):
    LESSONS.append(kw)


# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Hola, mundo",
  ideas=[
    "PHP corre en el servidor y genera la respuesta que ve el usuario. Hoy mueve una enorme parte de la web (WordPress, por ejemplo).",
    "Todo archivo PHP empieza con la etiqueta `<?php`. Lo que escribas después es código.",
    "`echo` imprime textos y números. Puedes pasarle varios valores separados por comas.",
    "Los textos van entre comillas dobles `\"...\"` o simples `'...'`. El salto de línea se escribe `\\n` y solo funciona entre comillas dobles.",
    "Cada instrucción termina con `;`. Olvidarlo es el error número uno de quien empieza.",
    "Para que tu programa **pregunte** algo usa `$visitante = trim(fgets(STDIN));`: guarda lo que escriba la persona. `strlen($visitante)` dice cuántos caracteres tiene. Lo verás a fondo en la lección 1.3.",
  ],
  code=r'''<?php
echo "¡Hola, mundo!\n";
echo "Estoy aprendiendo", " PHP.", "\n";
echo 2 + 3, "\n";
print("2 + 3 = " . (2 + 3) . "\n");

$visitante = trim(fgets(STDIN));
echo "Mucho gusto, ", $visitante, " - ", strlen($visitante), " letras\n";
''',
  stdin="Ana\n",
  exercise="Credencial de agente secreto. Lee con `fgets(STDIN)` (limpiado con `trim`) el nombre del agente y su meta, en ese orden. Imprime exactamente cuatro líneas: `Hola, <nombre>`, `Meta: <meta>`, `<nombre> -> <meta>` y `Letras en tu nombre: <cantidad>` (usa `strlen`). Con `Ana` y `construir un juego` la primera línea es `Hola, Ana`. Ojo: tu programa se prueba con otros agentes, no solo con Ana.",
  solution=r'''<?php
$nombre = trim(fgets(STDIN));
$meta = trim(fgets(STDIN));
echo "Hola, $nombre\n";
echo "Meta: $meta\n";
echo "$nombre -> $meta\n";
echo "Letras en tu nombre: " . strlen($nombre) . "\n";
''',
  solution_stdin="Ana\nconstruir un juego\n",
  quiz=[
    ("¿Con qué debe empezar un archivo PHP?",
     ["<php>", "<?php", "#!php", "echo"], 1,
     "La etiqueta de apertura `<?php` le dice al intérprete que desde ahí hay código PHP."),
    ("¿Qué imprime `echo \"a\", \"b\";`?",
     ["a b", "ab", "a,b", "Un error"], 1,
     "`echo` con comas imprime los valores uno tras otro, sin separador. El espacio habría que escribirlo tú."),
    ("¿Qué imprime `echo 'Hola\\nMundo';`?",
     ["Hola y Mundo en dos líneas", "HolaMundo", "Hola\\nMundo tal cual, en una línea", "Un error de sintaxis"], 2,
     "Con comillas simples PHP no interpreta `\\n`: lo imprime literalmente. El salto de línea solo funciona entre comillas dobles."),
  ])

L(week=1, id="1.2", title="Variables y tipos",
  ideas=[
    "Las variables en PHP empiezan con `$`: `$nombre`, `$edad`. No se declaran con ninguna palabra: se crean al asignarlas.",
    "Los tipos básicos son `string`, `int`, `float` y `bool` (más `null` y `array`). `gettype()` te dice cuál es, y `var_dump()` muestra tipo y valor.",
    "Dentro de comillas dobles las variables se **interpolan**: `\"Hola $nombre\"`. Con comillas simples no. Para expresiones usa llaves: `\"{$a['x']}\"`.",
    "El punto `.` une textos: `\"a\" . \"b\"`. Con números puedes sumar, restar, multiplicar (con el símbolo de asterisco), dividir con `/`, sacar el residuo con `%` y elevar con una potencia.",
    "`const IVA = 0.15;` define una constante que no cambia. Los nombres de variables distinguen mayúsculas de minúsculas.",
    "Para leer un número de la entrada: `$precio = (float) trim(fgets(STDIN));` (los detalles, en la lección 1.3). Así tu programa funciona con cualquier compra.",
  ],
  code=r'''<?php
const IVA = 0.15;
$nombre = "Ana";
$edad = 25;
$precio = 19.99;
$activo = true;
echo "Hola $nombre, tienes $edad años.\n";
echo gettype($edad), " ", gettype($precio), " ", gettype($activo), "\n";
echo "Precio con IVA: " . ($precio * (1 + IVA)) . "\n";
var_dump(0.1 + 0.2);
var_dump("10" + 5);
''',
  exercise="Factura con IVA. Lee el precio unitario y las unidades (cada uno en su línea, pueden ser decimales). Imprime exactamente cuatro líneas: `Subtotal: <precio × unidades>`, `IVA: <15 % del subtotal>`, `Total: <subtotal + IVA>` y `Cada unidad cuesta: <total ÷ unidades>`. Con precio 12.5 y 4 unidades el subtotal es 50. Tu programa se prueba con otras compras.",
  solution=r'''<?php
const IVA = 0.15;
$precio = (float) trim(fgets(STDIN));
$unidades = (float) trim(fgets(STDIN));
$subtotal = $precio * $unidades;
$iva = $subtotal * IVA;
$total = $subtotal + $iva;
echo "Subtotal: $subtotal\n";
echo "IVA: $iva\n";
echo "Total: $total\n";
echo "Cada unidad cuesta: " . ($total / $unidades) . "\n";
''',
  solution_stdin="12.5\n4\n",
  quiz=[
    ("¿Qué muestra `$a = 5; echo \"Valor: $a\";`?",
     ["Valor: $a", "Valor: 5", "Valor: a", "Un error"], 1,
     "En comillas dobles PHP reemplaza la variable por su valor. Con comillas simples saldría literalmente `$a`."),
    ("¿Cómo se une texto en PHP?",
     ["Con +", "Con &", "Con .", "Con ,"], 2,
     "El operador de concatenación es el punto. El `+` solo suma números."),
    ("¿Qué muestra `var_dump(0.1 + 0.2 == 0.3);`?",
     ["bool(true)", "float(0.3)", "Un error de tipos", "bool(false)"], 3,
     "Los decimales se guardan en binario y 0.1 + 0.2 da 0.30000000000000004. Por eso no se comparan floats con `==` de forma directa."),
  ])

L(week=1, id="1.3", title="Leer datos del usuario",
  ideas=[
    "`fgets(STDIN)` lee una línea de la entrada. Devuelve el texto **con** el salto de línea al final, o `false` si ya no hay datos.",
    "`trim()` quita los espacios y saltos de línea de los extremos: casi siempre se usa así: `trim(fgets(STDIN))`.",
    "Lo que se lee es siempre texto. Para convertir: `(int) $x`, `(float) $x`, o `intval()` y `floatval()`.",
    "PHP convierte textos numéricos solo cuando opera con ellos (`\"10\" + 5` da 15), pero conviene convertir tú de forma explícita.",
    "En un backend real los datos llegan de `$_GET`, `$_POST` o un JSON; aquí usamos la entrada estándar para practicar.",
  ],
  code=r'''<?php
echo "¿Cómo te llamas? ";
$nombre = trim(fgets(STDIN));
echo "¿Cuántos años tienes? ";
$edad = (int) trim(fgets(STDIN));
echo "Hola, $nombre. En 10 años tendrás " . ($edad + 10) . ".\n";
''',
  stdin="Ana\n25\n",
  exercise="Lee los grados Celsius (pueden ser negativos o decimales) e imprime una línea con Fahrenheit (C × 9 / 5 + 32) y Kelvin (C + 273.15): `100 °C = 212 °F = 373.15 K`. Tu programa se prueba con varias temperaturas, incluida `-40`.",
  solution=r'''<?php
$c = (float) trim(fgets(STDIN));
$f = $c * 9 / 5 + 32;
$k = $c + 273.15;
echo "$c °C = $f °F = $k K\n";
''',
  solution_stdin="100\n",
  quiz=[
    ("¿Qué hace `trim()`?",
     ["Convierte a número", "Quita espacios y saltos de línea de los extremos", "Pone todo en mayúsculas", "Corta el texto a 10 letras"], 1,
     "`fgets` deja el salto de línea al final; `trim` lo limpia."),
    ("¿Qué devuelve `fgets(STDIN)` cuando ya no hay más entrada?",
     ["Un texto vacío", "0", "false", "null"], 2,
     "Devuelve `false`. Por eso los programas interactivos comprueban ese valor para terminar."),
    ("¿Qué devuelve `(int) \"12abc\"`?",
     ["Un error", "0", "12", "\"12\""], 2,
     "El casteo lee el número del principio y se detiene en la primera letra: 12. No lanza error; por eso conviene validar la entrada."),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="Condicionales y match",
  ideas=[
    "`if`, `elseif` y `else` eligen un camino según una condición. Las llaves agrupan el bloque.",
    "Compara con `===` (mismo valor **y** tipo) en vez de `==`, que convierte tipos y a veces sorprende.",
    "Combina condiciones con `&&` (y), `||` (o) y `!` (no). El operador ternario `cond ? a : b` es un if en una línea.",
    "`match` (PHP 8) devuelve un valor, compara de forma estricta y no necesita `break`. Sin rama que coincida y sin `default`, lanza un error.",
    "El operador `??` da un valor por defecto cuando algo es `null` o no existe: `$x ?? \"nada\"`.",
  ],
  code=r'''<?php
$nota = 85;
if ($nota >= 90) {
    echo "Excelente\n";
} elseif ($nota >= 70) {
    echo "Aprobado\n";
} else {
    echo "Reprobado\n";
}
$dia = 3;
$nombre = match ($dia) {
    1 => "Lunes",
    2 => "Martes",
    3 => "Miércoles",
    default => "Otro día",
};
echo "Día $dia: $nombre\n";
echo $nota >= 70 ? "Pasas\n" : "No pasas\n";
echo null ?? "valor por defecto", "\n";
''',
  exercise="Escribe `diasDelMes(int $mes, int $anio): int` que devuelva cuántos días tiene ese mes: 31, 30, y febrero 28 o 29 (un año es bisiesto si es divisible entre 4 y no entre 100, o si es divisible entre 400). Si el mes no está entre 1 y 12 devuelve `0`. Luego imprime, una por línea, los días de febrero de los años 1900, 2000 y 2024.",
  solution=r'''<?php
function esBisiesto(int $anio): bool {
    return ($anio % 4 === 0 && $anio % 100 !== 0) || $anio % 400 === 0;
}

function diasDelMes(int $mes, int $anio): int {
    return match (true) {
        $mes === 2 => esBisiesto($anio) ? 29 : 28,
        in_array($mes, [4, 6, 9, 11], true) => 30,
        $mes >= 1 && $mes <= 12 => 31,
        default => 0,
    };
}

foreach ([1900, 2000, 2024] as $anio) {
    echo "Febrero de $anio: " . diasDelMes(2, $anio) . "\n";
}
''',
  quiz=[
    ("¿Qué ventaja tiene `match` sobre `switch`?",
     ["Es más lento pero más seguro", "Devuelve un valor, compara estricto y no necesita break", "Solo sirve con números", "Permite varias ramas a la vez"], 1,
     "`match` es una expresión: devuelve un valor, usa `===` y no tiene caída entre ramas."),
    ("¿Qué muestra `echo null ?? \"hola\";`?",
     ["Nada", "null", "hola", "Un error"], 2,
     "`??` devuelve el lado derecho cuando el izquierdo es `null` o no existe."),
    ("¿Qué pasa si ninguna rama de un `match` coincide y no hay `default`?",
     ["Devuelve null", "Devuelve false", "Ejecuta la primera rama", "Lanza un UnhandledMatchError"], 3,
     "A diferencia de `switch`, `match` es estricto y exhaustivo: sin rama que coincida lanza `UnhandledMatchError`."),
  ])

L(week=2, id="2.2", title="Bucles",
  ideas=[
    "`for` repite un número conocido de veces: inicio, condición y paso en una línea.",
    "`while` repite mientras una condición sea verdadera; `do { } while` ejecuta al menos una vez.",
    "`foreach` recorre arrays: `foreach ($lista as $item)` o, con claves, `foreach ($datos as $clave => $valor)`.",
    "`break` sale del bucle y `continue` salta a la siguiente vuelta. Cuidado con los bucles infinitos.",
    "El residuo `%` sirve para saber si algo es múltiplo de otro: `$i % 3 === 0`.",
  ],
  code=r'''<?php
for ($i = 1; $i <= 3; $i++) {
    echo "Vuelta $i\n";
}
$n = 3;
while ($n > 0) {
    echo "Cuenta atrás: $n\n";
    $n--;
}
foreach (["rojo", "verde", "azul"] as $color) {
    if ($color === "verde") {
        continue;
    }
    echo "Color: $color\n";
}
''',
  exercise="Lee un entero `n`. Imprime del 1 a `n`, uno por línea: `Fizz` si es múltiplo de 3, `Buzz` si lo es de 5 y `FizzBuzz` si lo es de ambos. Al final imprime `Fizz: <a>, Buzz: <b>, FizzBuzz: <c>` con cuántas veces salió cada palabra (los múltiplos de 15 cuentan solo como FizzBuzz). Con `n = 0` solo se imprime esa última línea.",
  solution=r'''<?php
$n = (int) trim(fgets(STDIN));
$fizz = 0;
$buzz = 0;
$fizzbuzz = 0;
for ($i = 1; $i <= $n; $i++) {
    if ($i % 15 === 0) {
        echo "FizzBuzz\n";
        $fizzbuzz++;
    } elseif ($i % 3 === 0) {
        echo "Fizz\n";
        $fizz++;
    } elseif ($i % 5 === 0) {
        echo "Buzz\n";
        $buzz++;
    } else {
        echo $i . "\n";
    }
}
echo "Fizz: $fizz, Buzz: $buzz, FizzBuzz: $fizzbuzz\n";
''',
  solution_stdin="15\n",
  quiz=[
    ("¿Qué hace `continue` dentro de un bucle?",
     ["Termina el bucle", "Salta a la siguiente vuelta", "Reinicia el programa", "No hace nada"], 1,
     "`continue` se salta lo que falta de esta vuelta y sigue con la próxima."),
    ("¿Cuál recorre un array con sus claves?",
     ["foreach ($a as $k => $v)", "for ($a as $k)", "while ($a)", "loop ($a)"], 0,
     "`foreach ($a as $clave => $valor)` entrega cada clave y su valor."),
    ("¿Qué imprime `for ($i = 1; $i <= 10; $i++) { if ($i % 2 === 0) continue; if ($i > 5) break; echo $i; }`?",
     ["135", "12345", "246", "1357"], 0,
     "`continue` salta los pares y `break` corta al llegar al 7: se imprimen solo 1, 3 y 5."),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="Arrays indexados y asociativos",
  ideas=[
    "Un array guarda varios valores: `$notas = [8, 5, 12];`. Se accede por posición, empezando en 0: `$notas[0]`.",
    "`count($a)` da el tamaño y `$a[] = valor` agrega al final. `in_array()` busca un valor.",
    "Un array **asociativo** usa claves de texto: `['nombre' => 'Ana', 'edad' => 25]`. Se lee con `$p['nombre']`.",
    "En PHP la lista y el diccionario son el mismo tipo: un mapa ordenado. Por eso un solo `array` sirve para casi todo.",
    "Leer una clave que no existe da una advertencia: usa `isset($a['x'])` o `$a['x'] ?? 0`.",
  ],
  code=r'''<?php
$frutas = ["manzana", "pera", "uva"];
$frutas[] = "kiwi";
echo "Tengo " . count($frutas) . " frutas; la primera es $frutas[0].\n";

$persona = ["nombre" => "Ana", "edad" => 25];
$persona["ciudad"] = "Quito";
foreach ($persona as $clave => $valor) {
    echo "$clave: $valor\n";
}
echo isset($persona["telefono"]) ? "Tiene teléfono\n" : "Sin teléfono\n";
echo $persona["telefono"] ?? "sin dato", "\n";
''',
  exercise="Boletín de notas. Lee la cantidad `n` de notas y luego las `n` notas (una por línea, pueden ser decimales o negativas). Sin usar `min()` ni `max()`, recorre el array e imprime cuatro líneas: `Mínimo: <x>`, `Máximo: <x>`, `Promedio: <x>` y `Por encima del promedio: <cuántas notas son mayores que el promedio>`. Siempre hay al menos una nota.",
  solution=r'''<?php
$cantidad = (int) trim(fgets(STDIN));
$notas = [];
for ($i = 0; $i < $cantidad; $i++) {
    $notas[] = (float) trim(fgets(STDIN));
}
$minimo = $notas[0];
$maximo = $notas[0];
$suma = 0;
foreach ($notas as $n) {
    if ($n < $minimo) {
        $minimo = $n;
    }
    if ($n > $maximo) {
        $maximo = $n;
    }
    $suma += $n;
}
$promedio = $suma / count($notas);
$arriba = 0;
foreach ($notas as $n) {
    if ($n > $promedio) {
        $arriba++;
    }
}
echo "Mínimo: $minimo\n";
echo "Máximo: $maximo\n";
echo "Promedio: $promedio\n";
echo "Por encima del promedio: $arriba\n";
''',
  solution_stdin="6\n4\n12\n2\n9\n7\n5\n",
  quiz=[
    ("¿Qué es `$a['nombre']`?",
     ["La posición 0", "El valor guardado bajo la clave nombre", "Una función", "Un error"], 1,
     "En un array asociativo se accede a los valores por su clave."),
    ("¿Cómo agregas un elemento al final de `$lista`?",
     ["$lista.add(x)", "$lista[] = x;", "push($lista, x)", "$lista + x"], 1,
     "`$lista[] = valor;` agrega al final del array."),
    ("¿Qué imprime `$a = [3 => 'x']; $a[] = 'y'; echo array_key_last($a);`?",
     ["0", "4", "3", "1"], 1,
     "`$a[] = ...` agrega con la siguiente clave entera libre, que es el mayor índice usado más uno: 4."),
  ])

L(week=3, id="3.2", title="Funciones tipadas",
  ideas=[
    "Una función se define con `function nombre(tipo $param): tipoRetorno { ... }` y devuelve con `return`.",
    "Declarar tipos (`int`, `string`, `array`, `bool`, `?int` para \"int o null\") hace que PHP te avise si pasas algo incorrecto.",
    "Los parámetros pueden tener valor por defecto: `function saludar(string $n = \"amigo\")`.",
    "PHP 8 permite **argumentos con nombre**: `saludar(n: \"Ana\")`. Y las funciones flecha `fn($x) => $x * 2` son atajos de una línea.",
    "Las variables de fuera no se ven dentro de una función: lo que necesite, pásalo como parámetro.",
  ],
  code=r'''<?php
function saludar(string $nombre = "amigo"): string {
    return "Hola, $nombre";
}
function area(float $base, float $altura): float {
    return $base * $altura / 2;
}
$doble = fn(int $x): int => $x * 2;

echo saludar(), "\n";
echo saludar(nombre: "Ana"), "\n";
echo area(3, 4), "\n";
echo $doble(21), "\n";
''',
  exercise="Escribe `esPrimo(int $n): bool` (0, 1 y los negativos no son primos) y `factorizar(int $n): array`, que devuelve los factores primos en orden ascendente con repeticiones (`factorizar(12)` da `[2, 2, 3]`; para 0, 1 o negativos devuelve `[]`). Luego imprime, uno por línea, los primos del 1 al 30.",
  solution=r'''<?php
function esPrimo(int $n): bool {
    if ($n < 2) {
        return false;
    }
    for ($i = 2; $i * $i <= $n; $i++) {
        if ($n % $i === 0) {
            return false;
        }
    }
    return true;
}

function factorizar(int $n): array {
    $factores = [];
    $d = 2;
    while ($n >= 2 && $d * $d <= $n) {
        while ($n % $d === 0) {
            $factores[] = $d;
            $n = intdiv($n, $d);
        }
        $d++;
    }
    if ($n >= 2) {
        $factores[] = $n;
    }
    return $factores;
}

for ($i = 1; $i <= 30; $i++) {
    if (esPrimo($i)) {
        echo $i . "\n";
    }
}
''',
  quiz=[
    ("¿Qué significa `?int` como tipo?",
     ["Un entero opcional en la llamada", "Un int o null", "Un int muy grande", "Un error de sintaxis"], 1,
     "El signo de interrogación permite que el valor sea del tipo indicado o `null`."),
    ("¿Qué hace la función `fn($x) => $x * 2`?",
     ["Declara una clase", "Es una función flecha que devuelve el doble", "Imprime el doble", "No es válida en PHP"], 1,
     "Las funciones flecha (PHP 7.4+) son funciones anónimas de una expresión."),
    ("¿Qué pasa al ejecutar `function f(int $n) { return $n; } f(\"abc\");`?",
     ["Devuelve 0", "Se ignora el tipo", "Devuelve null", "Lanza un TypeError"], 3,
     "Un texto no numérico no se puede convertir a `int`: PHP lanza `TypeError`. Solo los textos numéricos como \"5\" se convierten solos."),
  ])

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="Strings",
  ideas=[
    "`strlen()` mide, `strtoupper()` y `strtolower()` cambian mayúsculas, `ucfirst()` pone la primera en mayúscula.",
    "`str_contains()`, `str_starts_with()` y `str_ends_with()` (PHP 8) responden sí o no; `strpos()` da la posición.",
    "`substr($t, inicio, largo)` corta, `str_replace(buscar, nuevo, $t)` reemplaza y `trim()` limpia los bordes.",
    "`explode(\",\", $t)` convierte texto en array e `implode(\", \", $a)` hace lo contrario. `sprintf(\"%.2f\", $x)` da formato.",
    "Con tildes o la ñ, `strlen` cuenta bytes, no letras. Existen las versiones `mb_` (`mb_strlen`...) si tu PHP tiene la extensión mbstring activada.",
  ],
  code=r'''<?php
$t = "  PHP es genial  ";
$limpio = trim($t);
echo strtoupper($limpio), "\n";
echo strlen($limpio), " letras\n";
echo str_replace("genial", "poderoso", $limpio), "\n";
echo substr($limpio, 0, 3), "\n";
print_r(explode(" ", $limpio));
echo implode("-", ["a", "b", "c"]), "\n";
echo sprintf("%.2f", 3.14159), "\n";
echo strlen("niño"), "\n"; // 5: strlen cuenta bytes, y la ñ ocupa 2
''',
  exercise="Escribe `esPalindromo(string $texto): bool`: debe ignorar mayúsculas, espacios y signos de puntuación (solo cuentan las letras a-z y los dígitos; \"A man, a plan, a canal: Panama\" es palíndromo). Escribe también `palabraMasLarga(string $frase): string`: separa por espacios, devuelve la primera palabra más larga (la puntuación cuenta como parte de la palabra) y `\"\"` si no hay palabras. Imprime el resultado de `esPalindromo` para dos textos de ejemplo.",
  solution=r'''<?php
function esPalindromo(string $texto): bool {
    $limpio = preg_replace('/[^a-z0-9]/', '', strtolower($texto));
    return $limpio === strrev($limpio);
}

function palabraMasLarga(string $frase): string {
    $mejor = "";
    foreach (preg_split('/\s+/', trim($frase), -1, PREG_SPLIT_NO_EMPTY) as $palabra) {
        if (strlen($palabra) > strlen($mejor)) {
            $mejor = $palabra;
        }
    }
    return $mejor;
}

foreach (["Anita lava la tina", "PHP"] as $t) {
    echo $t . ": " . (esPalindromo($t) ? "sí" : "no") . "\n";
}
''',
  quiz=[
    ("¿Qué devuelve `strlen(\"niño\")`?",
     ["4", "5", "3", "Un error"], 1,
     "`strlen` cuenta bytes y la ñ ocupa 2 en UTF-8. `mb_strlen` devolvería 4."),
    ("¿Qué hace `explode(\",\", \"a,b,c\")`?",
     ["Une los textos", "Devuelve el array [\"a\", \"b\", \"c\"]", "Cuenta las comas", "Borra las comas"], 1,
     "`explode` parte un texto por un separador y devuelve un array."),
    ("¿Qué devuelve `substr(\"abcdef\", 1, 3)`?",
     ["abc", "bcd", "bcde", "cde"], 1,
     "`substr($t, inicio, largo)` empieza en la posición 1 (la segunda letra) y toma 3 caracteres: bcd."),
  ])

L(week=4, id="4.2", title="array_map, array_filter y array_reduce",
  ideas=[
    "`array_map(fn, $a)` transforma cada elemento y devuelve un array nuevo del mismo tamaño.",
    "`array_filter($a, fn)` se queda con los elementos que cumplen la condición. Conserva las claves: usa `array_values()` para renumerar.",
    "`array_reduce($a, fn($acum, $x) => ..., inicial)` resume el array en un solo valor.",
    "`usort($a, fn($x, $y) => ...)` ordena con tu propia regla; el operador `<=>` compara y devuelve -1, 0 o 1. Modifica el array que recibe.",
    "Fíjate en el orden de argumentos: `array_map` lleva primero la función y `array_filter` primero el array.",
  ],
  code=r'''<?php
$numeros = [1, 2, 3, 4, 5, 6];
$pares = array_values(array_filter($numeros, fn($n) => $n % 2 === 0));
$dobles = array_map(fn($n) => $n * 2, $numeros);
$suma = array_reduce($numeros, fn($acum, $n) => $acum + $n, 0);
echo implode(",", $pares), "\n";
echo implode(",", $dobles), "\n";
echo $suma, "\n";

$personas = [["nombre" => "Luis", "edad" => 30], ["nombre" => "Ana", "edad" => 25]];
usort($personas, fn($a, $b) => $a["edad"] <=> $b["edad"]);
echo implode(", ", array_column($personas, "nombre")), "\n";
''',
  exercise="Escribe cinco funciones: `pares(array $n)` (solo los pares, renumerados), `cuadrados(array $n)`, `sumar(array $n)`, `porLongitud(array $palabras)` (de la más larga a la más corta, sin modificar el array original) y `contarPorInicial(array $palabras): array` (cuántas palabras empiezan con cada letra, sin distinguir mayúsculas, ignorando textos vacíos, con las letras ordenadas alfabéticamente: `[\"Pan\", \"pera\", \"Queso\"]` da `[\"p\" => 2, \"q\" => 1]`). Usa `array_filter`, `array_map`, `array_reduce` y `usort`.",
  solution=r'''<?php
function pares(array $numeros): array {
    return array_values(array_filter($numeros, fn($n) => $n % 2 === 0));
}
function cuadrados(array $numeros): array {
    return array_map(fn($n) => $n * $n, $numeros);
}
function sumar(array $numeros): int|float {
    return array_reduce($numeros, fn($acum, $n) => $acum + $n, 0);
}
function porLongitud(array $palabras): array {
    usort($palabras, fn($a, $b) => strlen($b) <=> strlen($a));
    return $palabras;
}
function contarPorInicial(array $palabras): array {
    $conteo = array_reduce($palabras, function (array $acum, string $p): array {
        if ($p !== "") {
            $inicial = strtolower($p[0]);
            $acum[$inicial] = ($acum[$inicial] ?? 0) + 1;
        }
        return $acum;
    }, []);
    ksort($conteo);
    return $conteo;
}

echo implode(",", pares([1, 2, 3, 4, 5, 6])), "\n";
echo implode(",", cuadrados([1, 2, 3])), "\n";
echo sumar([10, 20, 30]), "\n";
echo implode(",", porLongitud(["pan", "queso", "te"])), "\n";
echo json_encode(contarPorInicial(["Pan", "pera", "Queso"])), "\n";
''',
  quiz=[
    ("¿Qué devuelve `array_map(fn($x) => $x + 1, [1, 2])`?",
     ["[2, 3]", "3", "[1, 2]", "true"], 0,
     "`array_map` aplica la función a cada elemento y devuelve el array transformado."),
    ("¿Para qué sirve el operador `<=>` en `usort`?",
     ["Para asignar", "Para comparar y devolver -1, 0 o 1", "Para unir textos", "Para crear arrays"], 1,
     "Es el operador \"nave espacial\": compara dos valores y devuelve un número que `usort` usa para ordenar."),
    ("¿Por qué `pares` usa `array_values` después de `array_filter`?",
     ["Para ordenar los números", "Para eliminar duplicados", "Porque `array_filter` conserva las claves originales y deja huecos", "Porque `array_filter` devuelve un texto"], 2,
     "`array_filter` mantiene las claves de los elementos que sobreviven (por ejemplo 1, 3, 5). `array_values` renumera desde 0."),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="JSON",
  ideas=[
    "JSON es el formato de texto con el que casi todas las APIs intercambian datos. Se parece a un array asociativo.",
    "`json_encode($datos)` convierte un array en texto JSON. Con `JSON_PRETTY_PRINT` queda legible y con `JSON_UNESCAPED_UNICODE` conserva las tildes.",
    "`json_decode($texto, true)` convierte JSON en array asociativo. Sin el `true` obtienes objetos genéricos.",
    "Un JSON inválido hace que `json_decode` devuelva `null`. Con `JSON_THROW_ON_ERROR` lanza una excepción, que es más seguro.",
    "Un array vacío se codifica como `[]` y uno asociativo como `{...}`.",
  ],
  code=r'''<?php
$producto = ["id" => 1, "nombre" => "Teclado", "precio" => 25.5, "etiquetas" => ["pc", "usb"]];
$json = json_encode($producto, JSON_UNESCAPED_UNICODE);
echo $json, "\n";

$datos = json_decode('{"cliente":"Ana","items":[{"producto":"Mouse","precio":12,"cantidad":2}]}', true);
echo $datos["cliente"], " compró ", $datos["items"][0]["cantidad"], " ", $datos["items"][0]["producto"], "\n";
echo json_encode(["ok" => true, "datos" => []], JSON_PRETTY_PRINT), "\n";
''',
  exercise="Escribe `resumenPedido(string $json): array` que reciba un pedido en JSON (con `cliente`, `items` —cada uno con `precio` y `cantidad`— y opcionalmente `cupon`) y devuelva `['cliente' => ..., 'unidades' => ..., 'total' => ...]`. Si el cupón es exactamente `DESC10` el total lleva 10 % de descuento. Si el texto no es JSON válido o falta `items`, devuelve `['error' => 'Pedido inválido']`. Escribe también `respuestaOk(array $datos): string` que devuelva el JSON de `['ok' => true, 'datos' => $datos]`.",
  solution=r'''<?php
function resumenPedido(string $json): array {
    $pedido = json_decode($json, true);
    if (!is_array($pedido) || !isset($pedido["items"])) {
        return ["error" => "Pedido inválido"];
    }
    $unidades = 0;
    $total = 0;
    foreach ($pedido["items"] as $item) {
        $unidades += $item["cantidad"];
        $total += $item["precio"] * $item["cantidad"];
    }
    if (($pedido["cupon"] ?? "") === "DESC10") {
        $total = $total * 0.9;
    }
    return ["cliente" => $pedido["cliente"], "unidades" => $unidades, "total" => $total];
}

function respuestaOk(array $datos): string {
    return json_encode(["ok" => true, "datos" => $datos]);
}

$r = resumenPedido('{"cliente":"Ana","items":[{"precio":25,"cantidad":1},{"precio":12,"cantidad":2}]}');
echo json_encode($r), "\n";
echo respuestaOk(["id" => 1]), "\n";
''',
  quiz=[
    ("¿Qué hace `json_decode($t, true)`?",
     ["Crea un archivo", "Convierte el JSON en un array asociativo", "Valida el JSON sin devolver nada", "Convierte un array en JSON"], 1,
     "El segundo argumento `true` pide arrays asociativos en lugar de objetos."),
    ("¿Qué devuelve `json_decode` si el texto no es JSON válido?",
     ["false", "Un array vacío", "null", "Siempre lanza una excepción"], 2,
     "Devuelve `null` (salvo que uses `JSON_THROW_ON_ERROR`, que lanza una excepción)."),
    ("¿Qué imprime `echo json_encode([1, 2, 3]);`?",
     ["{\"0\":1,\"1\":2,\"2\":3}", "1,2,3", "[1,2,3]", "\"[1,2,3]\""], 2,
     "Un array con claves 0, 1, 2... es una lista y se codifica como arreglo JSON. Un array asociativo se codifica como objeto `{}`."),
  ])

L(week=5, id="5.2", title="Clases y objetos",
  ideas=[
    "Una clase es un molde y un objeto es una pieza hecha con ese molde: `$p = new Persona(\"Ana\", 25);`.",
    "`__construct` se ejecuta al crear el objeto. Con **promoción de propiedades** (PHP 8) declaras y asignas en la firma: `public function __construct(public string $nombre) {}`.",
    "Las propiedades pueden llevar tipo (`public int $edad`). Si asignas un valor de tipo incorrecto, PHP lanza `TypeError`.",
    "Dentro de la clase te refieres al objeto con `$this->`: `$this->nombre`. Los métodos se llaman con flecha: `$p->saludar()`.",
    "Los objetos se pasan por referencia (un identificador): para no modificar el original, devuelve un objeto nuevo.",
  ],
  code=r'''<?php
class Persona {
    public function __construct(public string $nombre, public int $edad) {}

    public function saludar(): string {
        return "Hola, soy {$this->nombre}";
    }
}

$p = new Persona("Ana", 25);
echo $p->saludar(), "\n";
echo $p->nombre . " tiene " . $p->edad . " años\n";
$p->edad = 26;
echo $p->edad, "\n";
''',
  exercise="Crea la clase `Persona` con constructor promovido (`string $nombre`, `int $edad`), `saludar()` que devuelve `Hola, soy <nombre>`, `esMayor()` (true si la edad es 18 o más) y `cumplirAnios(int $anios = 1)` que devuelve una Persona **nueva** con esos años más, sin cambiar la original.",
  solution=r'''<?php
class Persona {
    public function __construct(public string $nombre, public int $edad) {}

    public function saludar(): string {
        return "Hola, soy {$this->nombre}";
    }

    public function esMayor(): bool {
        return $this->edad >= 18;
    }

    public function cumplirAnios(int $anios = 1): Persona {
        return new Persona($this->nombre, $this->edad + $anios);
    }
}

$ana = new Persona("Ana", 25);
$mayor = $ana->cumplirAnios();
echo $ana->saludar(), "\n";
echo $ana->edad . " -> " . $mayor->edad . "\n";
''',
  quiz=[
    ("¿Qué hace `public function __construct(public string $nombre) {}`?",
     ["Nada: el cuerpo está vacío", "Declara la propiedad y la asigna al crear el objeto", "Crea una función global", "Solo es válido en interfaces"], 1,
     "La promoción de propiedades (PHP 8.0) declara y asigna en un solo paso."),
    ("¿Cómo accedes a una propiedad dentro de un método?",
     ["nombre", "$nombre", "$this->nombre", "this.nombre"], 2,
     "`$this` es el objeto actual y `->` accede a sus miembros."),
    ("Con `$b = $a;` (ambas variables guardan un objeto `Persona`) y luego `$b->edad = 30;`, ¿cuánto vale `$a->edad`?",
     ["Lo de antes: `$b` es una copia independiente", "Lanza un Error por copiar un objeto", "30: ambas variables apuntan al mismo objeto", "null, porque `$b` es otra variable"], 2,
     "Los objetos se asignan por referencia (identificador): `$b` y `$a` son el mismo objeto. Para una copia independiente usa `clone` o crea uno nuevo."),
  ])

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="Encapsulamiento y readonly",
  ideas=[
    "`private` oculta una propiedad: solo se toca desde dentro de la clase. `protected` también deja pasar a las clases hijas.",
    "Así proteges las reglas del negocio: un saldo no debe modificarse desde fuera sin validar.",
    "Expón lo necesario con métodos (`depositar`, `getSaldo`) que validen los datos.",
    "`readonly` (PHP 8.1) permite asignar una propiedad una sola vez, en el constructor; después ya no cambia.",
    "Intentar tocar una propiedad privada desde fuera lanza un `Error`.",
  ],
  code=r'''<?php
class Contador {
    private int $cuenta = 0;

    public function __construct(public readonly string $nombre) {}

    public function subir(): void {
        $this->cuenta++;
    }

    public function valor(): int {
        return $this->cuenta;
    }
}

$c = new Contador("clics");
$c->subir();
$c->subir();
echo $c->nombre . ": " . $c->valor() . "\n";
try {
    $c->nombre = "otro";
} catch (Error $e) {
    echo "Error: ", $e->getMessage(), "\n";
}
''',
  exercise="Crea `CuentaBancaria` con el titular `readonly`, el saldo `private` (empieza en un valor inicial), `depositar(float)` y `retirar(float)` que devuelvan `true` si funcionó y `false` si el monto es negativo o cero (o supera el saldo al retirar), `getSaldo(): float` y `transferir(CuentaBancaria $destino, float $monto): bool` que mueva dinero a otra cuenta (`false` si la transferencia es a la misma cuenta, el monto no es válido o no alcanza el saldo; en ese caso ninguna cuenta cambia).",
  solution=r'''<?php
class CuentaBancaria {
    private float $saldo;

    public function __construct(public readonly string $titular, float $saldoInicial = 0) {
        $this->saldo = $saldoInicial;
    }

    public function depositar(float $monto): bool {
        if ($monto <= 0) {
            return false;
        }
        $this->saldo += $monto;
        return true;
    }

    public function retirar(float $monto): bool {
        if ($monto <= 0 || $monto > $this->saldo) {
            return false;
        }
        $this->saldo -= $monto;
        return true;
    }

    public function getSaldo(): float {
        return $this->saldo;
    }

    public function transferir(CuentaBancaria $destino, float $monto): bool {
        if ($destino === $this || !$this->retirar($monto)) {
            return false;
        }
        return $destino->depositar($monto);
    }
}

$cuenta = new CuentaBancaria("Ana", 100);
$cuenta->depositar(50);
$cuenta->retirar(30);
echo $cuenta->titular . ": " . $cuenta->getSaldo() . "\n";
''',
  quiz=[
    ("¿Qué pasa si modificas desde fuera una propiedad `private`?",
     ["Se modifica igual", "Se lanza un Error", "Se crea una copia", "Se ignora en silencio"], 1,
     "PHP lanza un `Error` (\"Cannot access private property\")."),
    ("¿Qué significa `readonly`?",
     ["La propiedad es privada", "Se puede asignar una sola vez", "Solo guarda textos", "Se borra al terminar"], 1,
     "Una propiedad `readonly` se inicializa una vez (normalmente en el constructor) y luego es inmutable."),
    ("¿Qué diferencia hay entre `private` y `protected`?",
     ["`private` permite acceso desde fuera de la clase", "No hay diferencia", "`protected` solo funciona en enums", "`protected` también es accesible desde las clases hijas; `private` no"], 3,
     "Ambas bloquean el acceso desde fuera, pero `protected` deja que las clases que heredan usen el miembro."),
  ])

L(week=6, id="6.2", title="Herencia, interfaces y traits",
  ideas=[
    "`class Hija extends Padre` hereda propiedades y métodos. PHP solo permite **un** padre.",
    "Una clase `abstract` no se puede instanciar y puede obligar a las hijas a implementar métodos `abstract`.",
    "Una `interface` es un contrato: lista los métodos que una clase debe tener. Una clase puede implementar varias (`implements A, B`).",
    "Un `trait` reutiliza código entre clases sin herencia: `use MiTrait;` dentro de la clase.",
    "El **polimorfismo** deja tratar objetos distintos igual: cada uno responde a `area()` a su manera. `instanceof` comprueba el tipo.",
  ],
  code=r'''<?php
interface Figura {
    public function area(): float;
}

trait Saludable {
    public function presentarse(): string {
        return "Soy " . static::class;
    }
}

abstract class Forma implements Figura {
    use Saludable;
    public function describir(): string {
        return static::class . " con área " . round($this->area(), 2);
    }
}

class Rectangulo extends Forma {
    public function __construct(private float $ancho, private float $alto) {}
    public function area(): float {
        return $this->ancho * $this->alto;
    }
}

$r = new Rectangulo(3, 4);
echo $r->describir(), "\n";
echo $r->presentarse(), "\n";
var_dump($r instanceof Figura);
''',
  exercise="Crea la interfaz `Figura` (método `area(): float`), la clase abstracta `Forma` que la implementa y tiene `describir()` (devuelve `<Clase> con área <área redondeada a 2 decimales>`), y las clases `Circulo(radio)`, `Cuadrado(lado)` y `Rectangulo(ancho, alto)` que heredan de `Forma`. Escribe también `areaTotal(array $figuras): float` y `mayorArea(array $figuras): ?Figura` (la figura de mayor área; la primera si empatan; `null` si no hay figuras).",
  solution=r'''<?php
interface Figura {
    public function area(): float;
}

abstract class Forma implements Figura {
    public function describir(): string {
        return static::class . " con área " . round($this->area(), 2);
    }
}

class Circulo extends Forma {
    public function __construct(private float $radio) {}
    public function area(): float {
        return M_PI * $this->radio ** 2;
    }
}

class Cuadrado extends Forma {
    public function __construct(private float $lado) {}
    public function area(): float {
        return $this->lado ** 2;
    }
}

class Rectangulo extends Forma {
    public function __construct(private float $ancho, private float $alto) {}
    public function area(): float {
        return $this->ancho * $this->alto;
    }
}

function areaTotal(array $figuras): float {
    $total = 0.0;
    foreach ($figuras as $f) {
        $total += $f->area();
    }
    return $total;
}

function mayorArea(array $figuras): ?Figura {
    $mayor = null;
    foreach ($figuras as $f) {
        if ($mayor === null || $f->area() > $mayor->area()) {
            $mayor = $f;
        }
    }
    return $mayor;
}

echo (new Circulo(2))->describir(), "\n";
echo (new Cuadrado(3))->describir(), "\n";
echo areaTotal([new Cuadrado(2), new Cuadrado(3)]), "\n";
''',
  quiz=[
    ("¿Cuántas clases puede extender una clase en PHP?",
     ["Ninguna", "Solo una", "Hasta tres", "Las que quiera"], 1,
     "PHP tiene herencia simple. Para compartir más código se usan interfaces y traits."),
    ("¿Para qué sirve un trait?",
     ["Para crear objetos", "Para reutilizar métodos en varias clases sin herencia", "Para validar tipos", "Para leer archivos"], 1,
     "Un trait agrupa métodos que cualquier clase puede incluir con `use`."),
    ("¿Qué pasa si intentas hacer `new Forma()` siendo `Forma` una clase abstracta?",
     ["Se crea un objeto vacío", "Devuelve null", "Funciona solo si no tiene constructor", "Lanza un Error: no se puede instanciar una clase abstracta"], 3,
     "Las clases abstractas son moldes incompletos: solo sirven para ser extendidas por clases concretas."),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="Excepciones",
  ideas=[
    "Cuando algo sale mal, el código puede lanzar una excepción con `throw new Exception(\"mensaje\")`.",
    "`try { ... } catch (Exception $e) { ... }` atrapa el error y deja que el programa siga. `$e->getMessage()` da el mensaje.",
    "`finally` se ejecuta siempre, haya o no error: sirve para limpiar recursos.",
    "Hay excepciones específicas (`InvalidArgumentException`, `RangeException`...). Atrapa la más precisa primero, o varias con `catch (A | B $e)`.",
    "`Exception` y `Error` (como `TypeError`) implementan `Throwable`; para atrapar ambos usa `catch (Throwable $e)`.",
  ],
  code=r'''<?php
function dividir(float $a, float $b): float {
    if ($b == 0) {
        throw new InvalidArgumentException("No se puede dividir entre cero");
    }
    return $a / $b;
}

try {
    echo dividir(10, 2), "\n";
    echo dividir(1, 0), "\n";
} catch (InvalidArgumentException $e) {
    echo "Error: ", $e->getMessage(), "\n";
} finally {
    echo "Fin del cálculo\n";
}
''',
  exercise="Escribe `leerEdad(string $texto): int`: ignora los espacios de los extremos (`\" 42 \"` vale 42); lanza `InvalidArgumentException(\"Edad inválida\")` si el texto no es un entero (vacío, decimales, letras) y `RangeException(\"Edad fuera de rango\")` si no está entre 0 y 120. Escribe también `edadSegura(string $texto): ?int` que devuelva `null` en vez de lanzar el error.",
  solution=r'''<?php
function leerEdad(string $texto): int {
    $edad = filter_var($texto, FILTER_VALIDATE_INT);
    if ($edad === false) {
        throw new InvalidArgumentException("Edad inválida");
    }
    if ($edad < 0 || $edad > 120) {
        throw new RangeException("Edad fuera de rango");
    }
    return $edad;
}

function edadSegura(string $texto): ?int {
    try {
        return leerEdad($texto);
    } catch (Exception $e) {
        return null;
    }
}

foreach (["25", "abc", "200"] as $t) {
    echo $t . " -> " . (edadSegura($t) ?? "null") . "\n";
}
''',
  quiz=[
    ("¿Cuándo se ejecuta el bloque `finally`?",
     ["Solo si hay error", "Solo si no hay error", "Siempre", "Nunca"], 2,
     "`finally` corre siempre, con o sin excepción."),
    ("¿Qué atrapa `catch (Throwable $e)`?",
     ["Solo Exception", "Solo Error", "Exception y Error", "Ninguna"], 2,
     "Tanto `Exception` como `Error` implementan la interfaz `Throwable`."),
    ("¿Qué imprime `try { echo 'A'; throw new Exception('x'); } catch (Exception $e) { echo 'B'; } finally { echo 'C'; }`?",
     ["AB", "AC", "ABC", "BC"], 2,
     "Se imprime A antes del `throw`, el `catch` imprime B y el `finally` siempre se ejecuta, así que C también."),
  ])

L(week=7, id="7.2", title="Enums y readonly (PHP 8.1+)",
  ideas=[
    "Un `enum` define un conjunto cerrado de opciones: `enum Estado { case Pendiente; case Hecho; }`.",
    "Un enum **respaldado** guarda un valor: `enum Estado: string { case Hecho = \"hecho\"; }`. `->value` lo lee, `from()` y `tryFrom()` lo buscan.",
    "`tryFrom()` devuelve `null` si el valor no existe; `from()` lanza `ValueError`.",
    "Los enums pueden tener métodos, y combinan de maravilla con `match`.",
    "Una clase con propiedades `readonly` es **inmutable**: para \"cambiar\" algo devuelves un objeto nuevo.",
  ],
  code=r'''<?php
enum Estado: string {
    case Pendiente = "pendiente";
    case Hecho = "hecho";

    public function etiqueta(): string {
        return match ($this) {
            Estado::Pendiente => "Por hacer",
            Estado::Hecho => "Listo",
        };
    }
}

$e = Estado::from("hecho");
echo $e->value, " -> ", $e->etiqueta(), "\n";
var_dump(Estado::tryFrom("otro"));
echo count(Estado::cases()), " estados\n";
''',
  exercise="Crea el enum respaldado `Estado: string` con los casos `Pendiente = \"pendiente\"`, `Hecho = \"hecho\"` y `Archivado = \"archivado\"`, el método `etiqueta()` (el valor con la primera letra en mayúscula) y `siguiente()` (Pendiente pasa a Hecho; Hecho y Archivado pasan a Archivado). Escribe `estadoDe(string $v): ?Estado` (exacto, sin tolerar mayúsculas) y la clase `Punto` con `x` e `y` readonly y `mover(int $dx, int $dy): Punto` que devuelva un punto nuevo.",
  solution=r'''<?php
enum Estado: string {
    case Pendiente = "pendiente";
    case Hecho = "hecho";
    case Archivado = "archivado";

    public function etiqueta(): string {
        return ucfirst($this->value);
    }

    public function siguiente(): Estado {
        return match ($this) {
            Estado::Pendiente => Estado::Hecho,
            Estado::Hecho, Estado::Archivado => Estado::Archivado,
        };
    }
}

function estadoDe(string $v): ?Estado {
    return Estado::tryFrom($v);
}

final class Punto {
    public function __construct(public readonly int $x, public readonly int $y) {}

    public function mover(int $dx, int $dy): Punto {
        return new Punto($this->x + $dx, $this->y + $dy);
    }
}

echo estadoDe("hecho")?->etiqueta(), "\n";
$p = (new Punto(1, 2))->mover(3, 4);
echo $p->x . "," . $p->y . "\n";
''',
  quiz=[
    ("¿Qué devuelve `Estado::tryFrom(\"xyz\")` si no existe ese valor?",
     ["Lanza un error", "null", "false", "El primer caso"], 1,
     "`tryFrom` devuelve `null`; `from` lanzaría `ValueError`."),
    ("¿Qué pasa al asignar otra vez una propiedad `readonly`?",
     ["Se cambia", "Se lanza un Error", "Se ignora", "Se crea otra propiedad"], 1,
     "Una propiedad `readonly` solo se asigna una vez: el segundo intento lanza `Error`."),
    ("¿Qué hace `Estado::from(\"xyz\")` si ningún caso tiene ese valor?",
     ["Devuelve null", "Devuelve false", "Lanza un ValueError", "Devuelve el primer caso"], 2,
     "`from` es la versión estricta y lanza `ValueError`; `tryFrom` es la tolerante y devuelve `null`."),
  ])

# ---------------------------------------------------------------- SEMANA 8
L(week=8, id="8.1", title="Fechas con DateTimeImmutable",
  ideas=[
    "`new DateTimeImmutable(\"2024-03-15\")` crea una fecha fija. Sin argumento sería \"ahora\", pero para pruebas usamos fechas fijas.",
    "`->format(\"d/m/Y\")` da formato: `Y` año, `m` mes, `d` día, `H:i:s` hora, `N` día de la semana (1 = lunes ... 7 = domingo).",
    "`->modify(\"+3 days\")` devuelve una fecha **nueva**: `DateTimeImmutable` nunca cambia la original (`DateTime` sí).",
    "`$a->diff($b)->days` da los días de diferencia entre dos fechas.",
    "En un backend guarda y envía las fechas en formato `Y-m-d` o ISO 8601 y formatea solo al mostrar.",
  ],
  code=r'''<?php
$f = new DateTimeImmutable("2024-03-15");
echo $f->format("d/m/Y"), "\n";
echo $f->modify("+20 days")->format("Y-m-d"), "\n";
echo $f->format("N"), "\n";
$a = new DateTimeImmutable("2024-01-01");
$b = new DateTimeImmutable("2024-12-25");
echo $a->diff($b)->days, " días\n";
echo $f->format("Y-m-d"), "\n";
''',
  exercise="Escribe cinco funciones con fechas en formato `Y-m-d`: `formatear(string $f)` (devuelve `d/m/Y`), `sumarDias(string $f, int $n)` (devuelve `Y-m-d`; `$n` puede ser negativo), `diasEntre(string $a, string $b): int` (negativo si `$b` es anterior a `$a`), `esFinDeSemana(string $f): bool` (sábado o domingo) y `proximoLaboral(string $f): string` (el siguiente día entre lunes y viernes posterior a esa fecha).",
  solution=r'''<?php
function formatear(string $f): string {
    return (new DateTimeImmutable($f))->format("d/m/Y");
}

function sumarDias(string $f, int $n): string {
    return (new DateTimeImmutable($f))->modify("$n days")->format("Y-m-d");
}

function diasEntre(string $a, string $b): int {
    $dif = (new DateTimeImmutable($a))->diff(new DateTimeImmutable($b));
    return $dif->invert ? -$dif->days : $dif->days;
}

function esFinDeSemana(string $f): bool {
    return (int) (new DateTimeImmutable($f))->format("N") >= 6;
}

function proximoLaboral(string $f): string {
    $dia = (new DateTimeImmutable($f))->modify("+1 day");
    while ((int) $dia->format("N") >= 6) {
        $dia = $dia->modify("+1 day");
    }
    return $dia->format("Y-m-d");
}

echo formatear("2024-12-25"), "\n";
echo sumarDias("2024-02-27", 3), "\n";
echo diasEntre("2024-01-01", "2024-03-01"), "\n";
echo esFinDeSemana("2024-06-15") ? "fin de semana" : "entre semana", "\n";
echo proximoLaboral("2024-06-14"), "\n";
''',
  quiz=[
    ("¿Qué diferencia hay entre `DateTime` y `DateTimeImmutable`?",
     ["Ninguna", "Immutable devuelve una fecha nueva en vez de modificar la original", "DateTime no tiene formato", "Immutable solo guarda horas"], 1,
     "Con `DateTimeImmutable`, métodos como `modify` devuelven un objeto nuevo y la original queda intacta."),
    ("¿Qué devuelve `format(\"N\")` para un lunes?",
     ["0", "1", "7", "Lun"], 1,
     "`N` es el día de la semana en formato ISO: 1 = lunes ... 7 = domingo."),
    ("¿Qué imprime `(new DateTimeImmutable('2024-01-31'))->modify('+1 month')->format('Y-m-d')`?",
     ["2024-02-29", "2024-02-31", "Un error", "2024-03-02"], 3,
     "Sumar un mes a un 31 de enero da \"31 de febrero\", que PHP desborda al 2 de marzo. Cuidado con los fines de mes."),
  ])

L(week=8, id="8.2", title="Tu primer backend: un router",
  ideas=[
    "Un backend recibe una **petición** (método + ruta + cuerpo) y devuelve una **respuesta** (código de estado + cuerpo JSON).",
    "Códigos habituales: 200 todo bien, 201 creado, 400 petición inválida, 404 no encontrado.",
    "Un router decide qué hacer según el método y la ruta; aquí lo simulamos con una función que recibe un array y devuelve otro.",
    "Una función puede devolver otra función (un `Closure`) que recuerda los datos con `use (&$datos)`: así cada servidor tiene su propio estado.",
    "En el mundo real la respuesta se manda con `json_encode`, y PHP lee la petición de `$_SERVER` y `$_POST`.",
  ],
  code=r'''<?php
function crearApi(): Closure {
    $saludos = ["es" => "Hola", "en" => "Hello"];
    return function (array $peticion) use (&$saludos): array {
        $ruta = $peticion["ruta"];
        if ($peticion["metodo"] === "GET" && str_starts_with($ruta, "/saludo/")) {
            $idioma = substr($ruta, strlen("/saludo/"));
            if (!isset($saludos[$idioma])) {
                return ["status" => 404, "body" => ["error" => "Idioma no encontrado"]];
            }
            return ["status" => 200, "body" => ["saludo" => $saludos[$idioma]]];
        }
        return ["status" => 404, "body" => ["error" => "Ruta no encontrada"]];
    };
}

$api = crearApi();
echo json_encode($api(["metodo" => "GET", "ruta" => "/saludo/es"])), "\n";
echo json_encode($api(["metodo" => "GET", "ruta" => "/saludo/xx"])), "\n";
''',
  exercise="Escribe `crearServidor(): Closure` que devuelva una función `manejar(array $peticion): array`. Empieza con los productos `[id 1 Teclado 25, id 2 Mouse 12]`. Rutas: `GET /productos` (200, la lista), `GET /productos/{id}` (200 o 404), `POST /productos` con `cuerpo` de `nombre` y `precio` (201 con el producto nuevo; 400 si falta el nombre o el precio no es mayor que 0) y `DELETE /productos/{id}` (200 con el producto borrado, o 404). Los ids nuevos son siempre el siguiente número y **nunca se reutilizan**, aunque se borre un producto. Cualquier otra ruta: 404. Las respuestas son `['status' => ..., 'body' => ...]` y cada servidor tiene sus propios datos.",
  solution=r'''<?php
function crearServidor(): Closure {
    $productos = [
        ["id" => 1, "nombre" => "Teclado", "precio" => 25],
        ["id" => 2, "nombre" => "Mouse", "precio" => 12],
    ];
    $siguiente = 3;
    return function (array $peticion) use (&$productos, &$siguiente): array {
        $metodo = $peticion["metodo"] ?? "";
        $ruta = $peticion["ruta"] ?? "";
        if ($ruta === "/productos" && $metodo === "GET") {
            return ["status" => 200, "body" => $productos];
        }
        if (in_array($metodo, ["GET", "DELETE"], true) && preg_match('#^/productos/(\d+)$#', $ruta, $m)) {
            foreach ($productos as $i => $p) {
                if ($p["id"] === (int) $m[1]) {
                    if ($metodo === "DELETE") {
                        array_splice($productos, $i, 1);
                    }
                    return ["status" => 200, "body" => $p];
                }
            }
            return ["status" => 404, "body" => ["error" => "Producto no encontrado"]];
        }
        if ($ruta === "/productos" && $metodo === "POST") {
            $cuerpo = $peticion["cuerpo"] ?? [];
            $nombre = $cuerpo["nombre"] ?? "";
            $precio = $cuerpo["precio"] ?? 0;
            if ($nombre === "" || $precio <= 0) {
                return ["status" => 400, "body" => ["error" => "Datos inválidos"]];
            }
            $nuevo = ["id" => $siguiente++, "nombre" => $nombre, "precio" => $precio];
            $productos[] = $nuevo;
            return ["status" => 201, "body" => $nuevo];
        }
        return ["status" => 404, "body" => ["error" => "Ruta no encontrada"]];
    };
}

$api = crearServidor();
echo json_encode($api(["metodo" => "GET", "ruta" => "/productos/2"])), "\n";
echo json_encode($api(["metodo" => "POST", "ruta" => "/productos", "cuerpo" => ["nombre" => "Monitor", "precio" => 150]])), "\n";
''',
  quiz=[
    ("¿Qué código de estado HTTP indica \"creado\"?",
     ["200", "201", "400", "404"], 1,
     "201 Created se usa cuando un POST crea un recurso nuevo."),
    ("¿Para qué sirve `use (&$datos)` en una función anónima?",
     ["Para importar una clase", "Para que la función recuerde y pueda modificar la variable de fuera", "Para declarar un tipo", "Para imprimir"], 1,
     "`use` captura variables del exterior; con `&` se captura por referencia y los cambios se conservan."),
    ("¿Qué significa un código HTTP 400?",
     ["El servidor falló por dentro", "No existe la ruta", "Se creó el recurso", "La petición del cliente es inválida"], 3,
     "Los 4xx son errores del cliente: 400 es una petición mal formada o con datos inválidos y 404 es un recurso que no existe."),
  ])

L(week=8, id="8.3", title="Proyecto final: gestor de tareas",
  ideas=[
    "Vas a juntar todo: una clase con estado, arrays, validaciones, un menú que lee la entrada y salida con formato.",
    "La clase `GestorTareas` guarda las tareas en un array privado y expone `agregar`, `completar`, `pendientes` y `listar`.",
    "El menú lee opciones con `fgets(STDIN)` en un bucle y **termina solo** cuando ya no hay entrada (`false`) o se elige 0.",
    "Separa la lógica (la clase) de la parte interactiva: así puedes probar la clase sin escribir nada por teclado.",
    "Cuando algo falle, no adivines: imprime con `var_dump` y mira qué hay realmente en las variables.",
  ],
  code=r'''<?php
class Contador {
    private array $conteos = [];

    public function sumar(string $clave): void {
        $this->conteos[$clave] = ($this->conteos[$clave] ?? 0) + 1;
    }

    public function resumen(): array {
        arsort($this->conteos);
        return $this->conteos;
    }
}

$c = new Contador();
foreach (explode(" ", "a b a c a b") as $letra) {
    $c->sumar($letra);
}
foreach ($c->resumen() as $letra => $n) {
    echo "$letra: $n\n";
}
''',
  exercise="Crea `GestorTareas` con `agregar(string $titulo): int` (devuelve el id, empezando en 1), `completar(int $id): bool`, `pendientes(): int` y `listar(): array` (líneas como `[x] Comprar pan` o `[ ] Estudiar PHP`, en orden de creación). Después, un menú que lea de la entrada: `1` agrega (la siguiente línea es el título), `2` imprime la lista (una línea por tarea) y luego `Pendientes: <n>`, `3` completa (la siguiente línea es el id) y `0` sale. Si la entrada se acaba, el programa debe terminar solo. Los ids inexistentes no deben romper el programa.",
  solution=r'''<?php
class GestorTareas {
    private array $tareas = [];

    public function agregar(string $titulo): int {
        $id = count($this->tareas) + 1;
        $this->tareas[$id] = ["titulo" => $titulo, "hecha" => false];
        return $id;
    }

    public function completar(int $id): bool {
        if (!isset($this->tareas[$id])) {
            return false;
        }
        $this->tareas[$id]["hecha"] = true;
        return true;
    }

    public function pendientes(): int {
        return count(array_filter($this->tareas, fn($t) => !$t["hecha"]));
    }

    public function listar(): array {
        return array_map(fn($t) => ($t["hecha"] ? "[x] " : "[ ] ") . $t["titulo"], array_values($this->tareas));
    }
}

$gestor = new GestorTareas();
while (($linea = fgets(STDIN)) !== false) {
    $opcion = trim($linea);
    if ($opcion === "0") {
        break;
    }
    if ($opcion === "1") {
        $id = $gestor->agregar(trim((string) fgets(STDIN)));
        echo "Tarea $id agregada\n";
    } elseif ($opcion === "2") {
        foreach ($gestor->listar() as $l) {
            echo $l, "\n";
        }
        echo "Pendientes: " . $gestor->pendientes() . "\n";
    } elseif ($opcion === "3") {
        $ok = $gestor->completar((int) trim((string) fgets(STDIN)));
        echo $ok ? "Completada\n" : "No existe esa tarea\n";
    }
}
''',
  solution_stdin="1\nComprar pan\n1\nEstudiar PHP\n3\n1\n2\n0\n",
  quiz=[
    ("¿Cómo debe terminar un menú que lee con `fgets(STDIN)` cuando no hay más entrada?",
     ["Con un bucle infinito", "Comprobando que `fgets` no devuelva `false`", "Con `exit` al inicio", "No termina nunca"], 1,
     "`fgets` devuelve `false` al acabarse la entrada; el bucle debe detenerse ahí."),
    ("¿Por qué separar la clase de la parte interactiva?",
     ["Es obligatorio en PHP", "Para poder probar la lógica sin teclado", "Para que corra más rápido", "Para usar menos memoria"], 1,
     "La lógica pura se prueba fácil con llamadas directas; la interacción queda aparte."),
    ("¿Qué hace `array_values()` sobre un array con las claves 1, 2 y 3?",
     ["Lo ordena de menor a mayor", "Devuelve solo las claves", "Elimina los elementos vacíos", "Devuelve los mismos valores con claves reindexadas desde 0"], 3,
     "`array_values` descarta las claves y renumera desde 0. Es útil tras `array_filter` o cuando los ids no empiezan en cero."),
  ])
