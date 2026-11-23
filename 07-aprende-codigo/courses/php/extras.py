# -*- coding: utf-8 -*-
# Variedad por lección: predice la salida, caza el bug (solución saboteada) y 3 pistas progresivas.
# Verificar con: python tools/verificar_extras.py php

PROJECT = dict(
    name="Backend PHP: catálogo y gestor de tareas",
    goal="De cero a un backend web real en PHP: lee la entrada, valida, aplica reglas, modela los datos, habla JSON y responde rutas HTTP, todo con capas propias y sin frameworks.",
    layers=['Entrada', 'Utilidades', 'Reglas de negocio', 'Modelos', 'Contratos', 'Errores y estados', 'Enrutador'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Entrada', name='Lectura de consola', why='Recibe los datos crudos que llegan al programa y los limpia antes de usarlos.'),
        incident=dict(
            story='Soporte: las credenciales salen con una línea en blanco de más y el agente Ana figura con 4 letras en el nombre.',
            log='Hola, Ana\n\nLetras en tu nombre: 4\nAna\n -> construir un juego',
            code=r'''<?php
$nombre = fgets(STDIN);
$meta = trim(fgets(STDIN));
echo "Hola, $nombre\n";
echo "Letras en tu nombre: " . strlen($nombre) . "\n";
echo "$nombre -> $meta\n";
''',
            options=[
                'strlen cuenta bytes y por eso suma uno de más con cualquier texto.',
                'fgets conserva el salto de línea final, y como $nombre no pasó por trim, ese salto se imprime y se cuenta.',
                'Las comillas dobles añaden un salto de línea extra después de cada variable interpolada.',
                'STDIN solo permite leer bien una línea por programa; la segunda lectura contamina la primera.',
            ],
            correct=1,
            why='`fgets` devuelve la línea completa, con su `\\n`. Limpia cada lectura con `trim(fgets(STDIN))` y el largo y el formato vuelven a ser los esperados.'),
        decide=dict(
            kind='edge',
            q='El agente cierra la entrada sin escribir nada y `fgets(STDIN)` devuelve false. Tu programa ya hace `trim(fgets(STDIN))`. ¿Qué haces?',
            options=[
                'Le pongo un @ delante a fgets para silenciar cualquier aviso.',
                'Repito fgets dentro de un while(true) hasta que llegue algo.',
                'Reviso el resultado de fgets antes de usarlo; si es false, termino con un mensaje claro o tomo un texto vacío a propósito.',
                'Lo dejo así: nadie cierra la entrada a propósito.',
            ],
            correct=2,
            why='Un false convertido sin querer en texto vacío produce credenciales fantasma. Comprobar el resultado hace explícito qué pasa sin datos. Si el programa solo recibe datos de otro programa de confianza, el chequeo extra puede sobrar.'),
        refactor=dict(
            story='La credencial funciona, pero las variables no dicen nada y todo está pegado a golpe de concatenación.',
            code=r'''<?php
$a = trim(fgets(STDIN));
$b = trim(fgets(STDIN));
echo "Hola, " . $a . "\n";
echo "Meta: " . $b . "\n";
echo $a . " -> " . $b . "\n";
echo "Letras en tu nombre: " . strlen(trim($a)) . "\n";
''',
            smells=[
                'Variables de una letra que no dicen qué contienen.',
                'Concatenaciones donde bastaba interpolar.',
                'Un trim repetido sobre algo que ya está limpio.',
            ],
            rules=[
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Interpola en vez de concatenar variables', r'"\s*\.\s*\$|\$\w+\s*\.\s*"', 0, 0),
                ('trim solo al leer (a lo sumo 2)', r'\btrim\(', 0, 2),
            ],
            solution=r'''<?php
$nombre = trim(fgets(STDIN));
$meta = trim(fgets(STDIN));
echo "Hola, $nombre\n";
echo "Meta: $meta\n";
echo "$nombre -> $meta\n";
echo "Letras en tu nombre: " . strlen($nombre) . "\n";
'''),
        predict=dict(
            code=r'''<?php
echo "A", "B";
echo "\n";
echo 'A\nB';
echo "\n";
echo 1 + 2 . "3";
''',
            options=["AB\nA\nB\n33", "AB\nAB\n6", "AB\nA\\nB\n33", "A B\nA\\nB\n33"],
            correct=2,
            why="Las comillas simples no interpretan `\\n`: se imprime tal cual. Y `+` pesa más que `.`, así que primero suma 1 + 2 y luego pega el 3: 33."),
        sabotage=dict(
            code=r'''<?php
$nombre = trim(fgets(STDIN));
$meta = trim(fgets(STDIN));
echo "Hola, $nombre";
echo "Meta: $meta\n";
echo "$nombre -> $meta\n";
echo "Letras en tu nombre: " . strlen($meta) . "\n";
''',
            story="El becario quitó un salto de línea y contó las letras de la meta en vez de las del nombre. Los agentes reciben credenciales ilegibles.",
            bugs=2),
        hints=[
            "Tu programa recibe los datos de la entrada: dos lecturas seguidas, una por dato. Luego imprime cuatro líneas.",
            "Pasos: lee y limpia el nombre; lee y limpia la meta; imprime las cuatro líneas, cada una con su `\\n`. El largo de un texto lo da una función de texto.",
            "Cada lectura tiene la forma `$x = trim(fgets(STDIN));`. Para la tercera línea basta interpolar ambas variables en un texto con comillas dobles.",
        ]),
    "1.2": dict(
        piece=dict(layer='Reglas de negocio', name='Cálculo de factura', why='Convierte precio y unidades en subtotal, impuesto y total sin errores de redondeo tontos.'),
        incident=dict(
            story="Soporte: el sistema de facturación se cae con 'Division by zero' cuando alguien pide 0 unidades.",
            log='Total: 0\nFatal error: Uncaught DivisionByZeroError: Division by zero in main.php:8\nStack trace:\n#0 main.php(8): intdiv(0, 0)\n#1 {main}\n  thrown in main.php on line 8',
            code=r'''<?php
const IVA = 0.15;
$precio = (float) trim(fgets(STDIN));
$unidades = (float) trim(fgets(STDIN));
$subtotal = $precio * $unidades;
$total = $subtotal + $subtotal * IVA;
echo "Total: $total\n";
echo "Cada unidad cuesta: " . intdiv((int) $total, (int) $unidades) . "\n";
''',
            options=[
                'Nadie valida que las unidades sean mayores que cero antes de dividir entre ellas.',
                'const IVA no puede usarse dentro de una multiplicación, por eso falla el cálculo.',
                'Los números decimales no se pueden convertir con (float) si vienen de STDIN.',
                'intdiv solo funciona con números negativos, así que revienta con cero.',
            ],
            correct=0,
            why='Dividir entre cero lanza un error en PHP. Antes de calcular el precio por unidad comprueba `$unidades > 0` y responde con un mensaje o un valor definido (por ejemplo, no imprimir esa línea).'),
        decide=dict(
            kind='tradeoff',
            q='Facturas dinero con float y `0.1 + 0.2` da 0.30000000000000004. ¿Qué decides para un sistema de cobros real?',
            options=[
                'Seguir con float: esa diferencia de 1e-16 nunca se nota.',
                'Guardar los importes como texto y concatenarlos.',
                'Comparar siempre con == para verificar que los importes cuadran.',
                'Guardar los importes en centavos como enteros y convertir a decimales solo al mostrarlos.',
            ],
            correct=3,
            why='Los enteros no acumulan el error binario y las sumas cuadran al centavo; el costo es convertir al mostrar. Para una calculadora de juguete o estimaciones, float con round() basta.'),
        refactor=dict(
            story='La factura da el total correcto, pero el 15 % vive escondido en fórmulas copiadas una y otra vez.',
            code=r'''<?php
$p = (float) trim(fgets(STDIN));
$u = (float) trim(fgets(STDIN));
echo "Subtotal: " . $p * $u . "\n";
echo "IVA: " . $p * $u * 0.15 . "\n";
echo "Total: " . ($p * $u + $p * $u * 0.15) . "\n";
echo "Cada unidad cuesta: " . (($p * $u + $p * $u * 0.15) / $u) . "\n";
''',
            smells=[
                'El mismo producto precio por unidades se recalcula en cada línea.',
                'El 15 % aparece suelto, sin nombre, varias veces.',
                'Variables de una letra.',
            ],
            rules=[
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('El 0.15 escrito una sola vez', r'0\.15', 0, 1),
                ('El subtotal se calcula una sola vez', r'\$\w+\s*\*\s*\$\w+', 0, 1),
            ],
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
'''),
        predict=dict(
            code=r'''<?php
$a = "5";
$b = 5;
var_dump($a == $b);
var_dump($a === $b);
echo 7 / 2, "\n";
echo intdiv(7, 2), "\n";
echo gettype(10 / 5);
''',
            options=["bool(true)\nbool(false)\n3.5\n3\ninteger", "bool(true)\nbool(true)\n3.5\n3.5\ninteger", "bool(true)\nbool(false)\n3\n3\ndouble", "bool(false)\nbool(false)\n3.5\n3\ninteger"],
            correct=0,
            why="`==` compara tras convertir tipos, `===` exige el mismo tipo. Y en PHP `/` devuelve decimales (3.5), aunque 10 / 5 da un entero exacto."),
        sabotage=dict(
            code=r'''<?php
const IVA = 0.15;
$precio = (float) trim(fgets(STDIN));
$unidades = (float) trim(fgets(STDIN));
$subtotal = $precio * $unidades;
$iva = $subtotal * 15;
$total = $precio + $iva;
echo "Subtotal: $subtotal\n";
echo "IVA: $iva\n";
echo "Total: $total\n";
echo "Cada unidad cuesta: " . ($total / $unidades) . "\n";
''',
            story="El sistema de facturación cobró un IVA gigantesco y olvidó las unidades en el total. El cliente pidió hablar con el gerente y con su abogado.",
            bugs=2),
        hints=[
            "Todo se calcula a partir de dos datos que llegan por la entrada; guárdalos en variables numéricas.",
            "Orden de cálculo: subtotal, luego IVA sobre el subtotal, luego total, y al final el precio por unidad. El 15 % es un número decimal.",
            "Las lecturas llegan como texto: conviértelas con `(float)` antes de multiplicar. La última línea necesita paréntesis alrededor de la división al concatenar.",
        ]),
    "1.3": dict(
        piece=dict(layer='Utilidades', name='Conversor de unidades', why='Traduce valores entre escalas; una función pequeña que cualquier capa puede reutilizar.'),
        incident=dict(
            story='Soporte: un usuario escribió 36,6 y el termómetro respondió que son 36 grados. Febrícula de la buena.',
            log='36 C = 96.8 F = 309.15 K',
            code=r'''<?php
$c = (float) trim(fgets(STDIN));
$f = $c * 9 / 5 + 32;
$k = $c + 273.15;
echo "$c C = $f F = $k K\n";
''',
            options=[
                'La coma no es separador decimal en PHP: (float) corta el texto en la coma y se queda con 36.',
                'La fórmula de Fahrenheit usa la división entera y pierde los decimales.',
                'trim recorta también los dígitos que vienen después de la coma.',
                'La variable $c es de tipo entero y descarta lo que sobra.',
            ],
            correct=0,
            why='El cast `(float)` lee solo el prefijo numérico: `36,6` queda en 36 sin avisar. Valida con `is_numeric` (o cambia la coma por punto con `str_replace`) y avisa si el dato no es válido.'),
        decide=dict(
            kind='edge',
            q='Te piden convertir -300 °C. Está por debajo del cero absoluto (-273.15 °C) y el Kelvin saldría negativo. ¿Qué haces?',
            options=[
                'Valido el rango: si es menor que -273.15 aviso que es físicamente imposible y no calculo nada.',
                'Imprimo el Kelvin negativo: la fórmula no se equivoca.',
                'Lo redondeo a 0 K para que no se vea raro.',
                'Le aplico abs() al resultado para que quede positivo.',
            ],
            correct=0,
            why='Una fórmula correcta con una entrada imposible devuelve basura con apariencia seria. Validar el dominio evita propagar el dato. Si fuera un simulador de ciencia ficción, podrías permitirlo.'),
        refactor=dict(
            story='Las conversiones funcionan, pero fórmulas, números mágicos y textos están todos apretados en una sola línea.',
            code=r'''<?php
$c = (float) trim(fgets(STDIN));
echo $c . " °C = " . ($c * 9 / 5 + 32) . " °F = " . ($c + 273.15) . " K\n";
''',
            smells=[
                'Variable de una letra.',
                'Las fórmulas están enterradas dentro del echo.',
                'El 273.15 no tiene nombre ni se puede reutilizar.',
            ],
            rules=[
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Una función por conversión', r'\bfunction\s+\w+', 2, 6),
                ('Constante con nombre para el cero absoluto', r'\bconst\s+\w+', 1, 4),
            ],
            solution=r'''<?php
const KELVIN_CERO = 273.15;

function aFahrenheit(float $celsius): float {
    return $celsius * 9 / 5 + 32;
}

function aKelvin(float $celsius): float {
    return $celsius + KELVIN_CERO;
}

$celsius = (float) trim(fgets(STDIN));
echo "$celsius °C = " . aFahrenheit($celsius) . " °F = " . aKelvin($celsius) . " K\n";
'''),
        predict=dict(
            code=r'''<?php
$linea = fgets(STDIN);
echo strlen($linea), "\n";
echo strlen(trim($linea)), "\n";
var_dump((int) "12abc");
''',
            stdin="hola\n",
            options=["4\n4\nint(0)", "5\n5\nint(12)", "4\n5\nint(12)", "5\n4\nint(12)"],
            correct=3,
            why="`fgets` conserva el salto de línea, así que cuenta 5 caracteres; `trim` lo quita y quedan 4. Y `(int) \"12abc\"` toma los dígitos del inicio."),
        sabotage=dict(
            code=r'''<?php
$c = (float) trim(fgets(STDIN));
$f = $c * 9 / 5;
$k = $c - 273.15;
echo "$c °C = $f °F = $k K\n";
''',
            story="La estación meteorológica olvidó sumar 32 y restó en vez de sumar para los Kelvin. El pronóstico: helado en el Sahara.",
            bugs=2),
        hints=[
            "Un solo dato de entrada y dos conversiones independientes que salen del mismo valor en Celsius.",
            "Lee, limpia y convierte a número; calcula Fahrenheit y Kelvin en variables aparte; imprime todo en una línea con el formato del enunciado.",
            "Para el símbolo ° y las letras F y K basta un texto entre comillas dobles que interpole las tres variables; cuida el orden de la fórmula de Fahrenheit.",
        ]),
    "2.1": dict(
        piece=dict(layer='Reglas de negocio', name='Calendario del mes', why='Decide cuántos días tiene un mes, la base de plazos y vencimientos.'),
        incident=dict(
            story='Soporte: la factura de febrero de 1900 salió con 29 días de interés, y ese año nunca tuvo 29 de febrero.',
            log='Febrero de 1900: 29\nFebrero de 2000: 29\nFebrero de 2024: 29',
            code=r'''<?php
function diasDelMes(int $mes, int $anio): int {
    if ($mes < 1 || $mes > 12) {
        return 0;
    }
    if ($mes == 2) {
        return $anio % 4 == 0 ? 29 : 28;
    }
    return in_array($mes, [4, 6, 9, 11]) ? 30 : 31;
}

foreach ([1900, 2000, 2024] as $anio) {
    echo "Febrero de $anio: ", diasDelMes(2, $anio), "\n";
}
''',
            options=[
                'El rango de meses está mal: debería aceptar del 0 al 12 para incluir febrero.',
                'in_array devuelve 30 para febrero porque la lista de meses está desordenada.',
                'La regla del bisiesto está incompleta: solo mira si el año es divisible entre 4 y olvida las excepciones de 100 y 400.',
                'El foreach pasa el año como texto y por eso la división siempre da cero.',
            ],
            correct=2,
            why='Un año es bisiesto si es divisible entre 4 y no entre 100, o si lo es entre 400. Cambia la condición a ($anio % 4 == 0 && $anio % 100 != 0) || $anio % 400 == 0.'),
        decide=dict(
            kind='edge',
            q='Llaman a diasDelMes(13, 2024). El contrato dice que un mes inválido devuelve 0. ¿Dónde y cómo lo resuelves?',
            options=[
                'Lo dejo caer al final: devuelvo 31, que es lo que dan casi todos los meses.',
                'Al principio de la función, con un if que devuelve 0 cuando el mes no está entre 1 y 12 (cláusula de guarda).',
                'Calculo $mes % 12 para que el 13 se convierta en enero y nadie note nada.',
                'No lo valido: PHP ya avisará si algo sale mal.',
            ],
            correct=1,
            why='Una cláusula de guarda al principio aparta el caso inválido antes de que contamine el resto, y el 0 no se confunde con ningún mes real. Si quien llama nunca revisa el 0, cambiaría a lanzar una excepción.'),
        refactor=dict(
            story='diasDelMes funciona, pero la lógica del bisiesto está enterrada en un laberinto de else.',
            code=r'''<?php
function diasDelMes(int $m, int $a): int {
    if ($m < 1 || $m > 12) {
        return 0;
    } else {
        if ($m == 2) {
            if (($a % 4 == 0 && $a % 100 != 0) || $a % 400 == 0) {
                return 29;
            } else {
                return 28;
            }
        } elseif ($m == 4 || $m == 6 || $m == 9 || $m == 11) {
            return 30;
        } else {
            return 31;
        }
    }
}

foreach ([1900, 2000, 2024] as $a) {
    echo diasDelMes(2, $a), "\n";
}
''',
            smells=[
                'Nombres de una letra que no dicen qué guardan.',
                'Condicionales anidados con else que esconden las salidas tempranas.',
                'La regla del bisiesto no tiene nombre propio y no se puede reutilizar.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Sin if anidados', r'(?m)^ {8,}if\b', 0, 0),
            ],
            solution=r'''<?php
function esBisiesto(int $anio): bool {
    return ($anio % 4 == 0 && $anio % 100 != 0) || $anio % 400 == 0;
}

function diasDelMes(int $mes, int $anio): int {
    if ($mes < 1 || $mes > 12) {
        return 0;
    }
    if ($mes == 2) {
        return esBisiesto($anio) ? 29 : 28;
    }
    return in_array($mes, [4, 6, 9, 11]) ? 30 : 31;
}

foreach ([1900, 2000, 2024] as $anio) {
    echo diasDelMes(2, $anio), "\n";
}
'''),
        predict=dict(
            code=r'''<?php
$n = 3;
echo match (true) { $n < 2 => "bajo", $n < 5 => "medio", default => "alto" }, "\n";
$x = "0";
echo $x ? "verdad" : "falso", "\n";
echo null ?? "vacío", "\n";
echo 0 == "a" ? "igual" : "distinto", "\n";
''',
            options=["medio\nverdad\nvacío\nigual", "medio\nfalso\nvacío\ndistinto", "bajo\nfalso\nnull\ndistinto", "medio\nfalso\nvacío\nigual"],
            correct=1,
            why="El texto \"0\" cuenta como falso en PHP. `??` reemplaza el null por el valor de la derecha. Y desde PHP 8, 0 == \"a\" ya no es verdadero."),
        sabotage=dict(
            code=r'''<?php
function esBisiesto(int $anio): bool {
    return $anio % 4 === 0;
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
            story="Un calendario creyó que 1900 fue bisiesto y todas las facturas de febrero salieron un día tarde.",
            bugs=1),
        hints=[
            "Son dos decisiones: cuántos días tiene el mes y, solo para febrero, si el año es bisiesto.",
            "Agrupa los meses de 30 días, trata febrero aparte y deja los demás en 31; lo que no sea un mes válido devuelve 0. Para el año hay una regla con tres divisores.",
            "Los años de siglo (1900, 2100) son la trampa: se salvan solo si son divisibles entre 400. Un `match` o una cadena de `if` sirve para elegir el caso.",
        ]),
    "2.2": dict(
        piece=dict(layer='Reglas de negocio', name='Bucle de reglas', why='Repite una regla sobre una secuencia entera y lleva la cuenta de lo que pasó.'),
        incident=dict(
            story='Soporte: el 15 imprime Fizz en vez de FizzBuzz y el contador final nunca lo cuenta.',
            log='1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizz',
            code=r'''<?php
$n = (int) trim(fgets(STDIN));
for ($i = 1; $i <= $n; $i++) {
    if ($i % 3 === 0) {
        echo "Fizz\n";
    } elseif ($i % 5 === 0) {
        echo "Buzz\n";
    } elseif ($i % 15 === 0) {
        echo "FizzBuzz\n";
    } else {
        echo "$i\n";
    }
}
''',
            options=[
                'El orden de las condiciones está al revés: los múltiplos de 15 entran en la rama de 3 y la de 15 nunca llega a evaluarse.',
                'El bucle for debería empezar en 0 para que el 15 sea contado como múltiplo.',
                'El operador % devuelve decimales y por eso === no encuentra el 15.',
                'echo no puede imprimir texto y número dentro de la misma estructura.',
            ],
            correct=0,
            why='En una cadena if/elseif gana la primera rama que se cumple. Pon primero el caso más específico (múltiplo de 15) y después los generales.'),
        decide=dict(
            kind='tradeoff',
            q='Mañana piden que los múltiplos de 7 digan Bang, y la semana siguiente dos reglas más. ¿Cómo estructuras FizzBuzz?',
            options=[
                'Seguir con if/elseif y escribir cada combinación: 3, 5, 7, 15, 21, 35, 105.',
                "Una tabla de reglas como [3 => 'Fizz', 5 => 'Buzz', 7 => 'Bang'] que se recorre y concatena la palabra de cada divisor.",
                'Un switch gigante con todos los casos escritos a mano.',
                'Copiar el programa entero una vez por cada regla nueva.',
            ],
            correct=1,
            why='Con una tabla, una regla nueva es una línea y las combinaciones salen solas. Si las reglas son solo dos y jamás cambian, el if/elseif es más directo.'),
        refactor=dict(
            story='FizzBuzz da la salida correcta, pero está hecho con ifs anidados, contadores sueltos y nombres que no dicen nada.',
            code=r'''<?php
$n = (int) trim(fgets(STDIN));
$a = 0;
$b = 0;
$c = 0;
for ($i = 1; $i <= $n; $i++) {
    if ($i % 3 == 0) {
        if ($i % 5 == 0) {
            echo "FizzBuzz\n";
            $c++;
        } else {
            echo "Fizz\n";
            $a++;
        }
    } else {
        if ($i % 5 == 0) {
            echo "Buzz\n";
            $b++;
        } else {
            echo $i . "\n";
        }
    }
}
echo "Fizz: $a, Buzz: $b, FizzBuzz: $c\n";
''',
            smells=[
                'Condicionales anidados con else en cada nivel.',
                'Contadores a, b, c que no dicen qué cuentan.',
                'La decisión de qué imprimir está mezclada con el conteo.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables a, b ni c', r'\$[abc]\b', 0, 0),
                ('Una función que decide la etiqueta', r'\bfunction\s+\w+', 1, 4),
            ],
            solution=r'''<?php
function etiqueta(int $numero): string {
    if ($numero % 15 === 0) {
        return "FizzBuzz";
    }
    if ($numero % 3 === 0) {
        return "Fizz";
    }
    if ($numero % 5 === 0) {
        return "Buzz";
    }
    return (string) $numero;
}

$n = (int) trim(fgets(STDIN));
$conteo = ["Fizz" => 0, "Buzz" => 0, "FizzBuzz" => 0];
for ($i = 1; $i <= $n; $i++) {
    $texto = etiqueta($i);
    echo $texto, "\n";
    if (isset($conteo[$texto])) {
        $conteo[$texto]++;
    }
}
echo "Fizz: {$conteo['Fizz']}, Buzz: {$conteo['Buzz']}, FizzBuzz: {$conteo['FizzBuzz']}\n";
'''),
        predict=dict(
            code=r'''<?php
$total = 0;
for ($i = 1; $i <= 10; $i++) {
    if ($i % 2 === 0) continue;
    if ($i > 7) break;
    $total += $i;
}
echo $total, "\n";
echo $i;
''',
            options=["16\n8", "16\n9", "16\n10", "25\n9"],
            correct=1,
            why="`continue` salta los pares y `break` corta en el 9 (impar y mayor que 7) antes de sumarlo. Por eso `$i` sigue vivo después del bucle y vale 9."),
        sabotage=dict(
            code=r'''<?php
$n = (int) trim(fgets(STDIN));
$fizz = 0;
$buzz = 0;
$fizzbuzz = 0;
for ($i = 1; $i <= $n; $i++) {
    if ($i % 3 === 0) {
        echo "FizzBuzz\n";
        $fizz++;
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
            story="El Fizz se comió al FizzBuzz y el contador final quedó mal: el jefe de la fábrica de palabras no se lo perdona.",
            bugs=2),
        hints=[
            "Un bucle de 1 a `n` con una decisión por vuelta, y tres contadores que se acumulan fuera del bucle.",
            "El orden de las preguntas importa: el caso más específico (múltiplo de ambos) debe preguntarse antes que los otros. Cada rama suma a su contador.",
            "Un múltiplo de 3 y de 5 a la vez lo es de 15. Los contadores se imprimen después del bucle, también cuando `n` es 0.",
        ]),
    "3.1": dict(
        piece=dict(layer='Modelos', name='Colección de notas', why='Guarda varios valores en un array y calcula estadísticas sobre ellos.'),
        incident=dict(
            story='Soporte: el boletín de un curso con notas 7, 9 y 8 dice que la nota mínima fue 0, y nadie sacó 0.',
            log='Mínimo: 0\nMáximo: 9\nPromedio: 8\nPor encima del promedio: 1',
            code=r'''<?php
$cantidad = (int) trim(fgets(STDIN));
$notas = [];
for ($leidas = 0; $leidas < $cantidad; $leidas++) {
    $notas[] = (float) trim(fgets(STDIN));
}
$minimo = 0;
$maximo = 0;
$suma = 0;
foreach ($notas as $nota) {
    if ($nota < $minimo) {
        $minimo = $nota;
    }
    if ($nota > $maximo) {
        $maximo = $nota;
    }
    $suma += $nota;
}
$promedio = $suma / $cantidad;
$encima = 0;
foreach ($notas as $nota) {
    if ($nota > $promedio) {
        $encima++;
    }
}
echo "Mínimo: $minimo\n";
echo "Máximo: $maximo\n";
echo "Promedio: $promedio\n";
echo "Por encima del promedio: $encima\n";
''',
            options=[
                'El mínimo y el máximo arrancan en 0, un valor que no sale de las notas; deben arrancar con la primera nota.',
                'El promedio se divide entre $cantidad y debería dividirse entre count($notas).',
                'El foreach trabaja con una copia del array y no ve los cambios.',
                'Falta convertir las notas con (float) y por eso se comparan como texto.',
            ],
            correct=0,
            why='Ninguna nota es menor que 0, así que $minimo nunca se actualiza. Inicializa $minimo y $maximo con $notas[0] (siempre hay al menos una nota) y recorre el resto.'),
        decide=dict(
            kind='edge',
            q='Mañana alguien ejecuta el boletín con n = 0 (cero notas). Tu código lee $notas[0] y divide entre $cantidad. ¿Qué haces?',
            options=[
                'Nada: $notas[0] devolverá 0 y todo seguirá funcionando.',
                'Pongo una arroba delante de $notas[0] para silenciar el aviso.',
                'Inicializo todo en 0 y sigo; el promedio ya saldrá.',
                'Compruebo al principio que $cantidad sea al menos 1; si no, imprimo un mensaje claro y termino.',
            ],
            correct=3,
            why='Con cero notas, $notas[0] no existe y la división entre cero lanza un error fatal en PHP 8. Validar al inicio da un mensaje útil. Si el enunciado garantizara siempre una nota, esa guarda sobraría.'),
        refactor=dict(
            story='El boletín da las notas correctas, pero entre a, b, i y j nadie sabe quién es quién.',
            code=r'''<?php
$n = (int) trim(fgets(STDIN));
$x = [];
for ($i = 0; $i < $n; $i++) {
    $x[] = (float) trim(fgets(STDIN));
}
$a = $x[0];
$b = $x[0];
$c = 0;
for ($i = 0; $i < count($x); $i++) {
    if ($x[$i] < $a) {
        $a = $x[$i];
    }
    if ($x[$i] > $b) {
        $b = $x[$i];
    }
    $c = $c + $x[$i];
}
$d = $c / count($x);
$e = 0;
for ($i = 0; $i < count($x); $i++) {
    if ($x[$i] > $d) {
        $e = $e + 1;
    }
}
echo "Mínimo: " . $a . "\n";
echo "Máximo: " . $b . "\n";
echo "Promedio: " . $d . "\n";
echo "Por encima del promedio: " . $e . "\n";
''',
            smells=[
                'Variables como $a, $b, $c que nadie entiende sin leer todo.',
                'Se accede a los elementos por índice cuando un foreach bastaría.',
                'count() se repite en cada vuelta del bucle.',
            ],
            rules=[
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Sin acceso por índice $x[$i]', r'\$\w+\[\$', 0, 0),
                ('count() a lo sumo una vez', r'count\(', 0, 1),
            ],
            solution=r'''<?php
$cantidad = (int) trim(fgets(STDIN));
$notas = [];
for ($leidas = 0; $leidas < $cantidad; $leidas++) {
    $notas[] = (float) trim(fgets(STDIN));
}
$minimo = $notas[0];
$maximo = $notas[0];
$suma = 0;
foreach ($notas as $nota) {
    $minimo = $nota < $minimo ? $nota : $minimo;
    $maximo = $nota > $maximo ? $nota : $maximo;
    $suma += $nota;
}
$promedio = $suma / count($notas);
$encima = 0;
foreach ($notas as $nota) {
    if ($nota > $promedio) {
        $encima++;
    }
}
echo "Mínimo: $minimo\n";
echo "Máximo: $maximo\n";
echo "Promedio: $promedio\n";
echo "Por encima del promedio: $encima\n";
'''),
        predict=dict(
            code=r'''<?php
$a = [1, 2, 3];
$b = $a;
$b[] = 4;
echo count($a), count($b), "\n";
$m = ["x" => 1, "y" => 2];
unset($m["x"]);
$m[] = 9;
echo implode(",", array_keys($m));
''',
            options=["44\ny,1", "34\nx,y,0", "33\ny,9", "34\ny,0"],
            correct=3,
            why="Los arrays se copian por valor: cambiar `$b` no toca a `$a`. Y tras borrar una clave, el nuevo elemento recibe el siguiente índice numérico libre: 0."),
        sabotage=dict(
            code=r'''<?php
$cantidad = (int) trim(fgets(STDIN));
$notas = [];
for ($i = 0; $i < $cantidad; $i++) {
    $notas[] = (float) trim(fgets(STDIN));
}
$minimo = 0;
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
    if ($n >= $promedio) {
        $arriba++;
    }
}
echo "Mínimo: $minimo\n";
echo "Máximo: $maximo\n";
echo "Promedio: $promedio\n";
echo "Por encima del promedio: $arriba\n";
''',
            story="El boletín inicia el mínimo en 0, así que nadie sacó nunca menos que cero, y las notas iguales al promedio cuentan como superiores.",
            bugs=2),
        hints=[
            "Necesitas guardar las notas en un array antes de poder recorrerlas varias veces.",
            "Primero lee todas las notas; después un recorrido saca mínimo, máximo y suma; el promedio sale de la suma y la cantidad; otro recorrido cuenta las que lo superan.",
            "Inicializar mínimo y máximo con un valor real del array evita errores con notas negativas. Con una sola nota, todo coincide.",
        ]),
    "3.2": dict(
        piece=dict(layer='Utilidades', name='Funciones tipadas', why='Encapsula lógica reutilizable con tipos declarados, para que los errores salten pronto.'),
        incident=dict(
            story='Soporte: factorizar(49) devuelve [49] y factorizar(9) devuelve [9]. Los cuadrados de primos se hacen pasar por primos.',
            log='12: 2 x 2 x 3\n9: 9\n49: 49',
            code=r'''<?php
function factorizar(int $n): array {
    $factores = [];
    for ($d = 2; $d * $d < $n; $d++) {
        while ($n % $d === 0) {
            $factores[] = $d;
            $n = intdiv($n, $d);
        }
    }
    if ($n > 1) {
        $factores[] = $n;
    }
    return $factores;
}

foreach ([12, 9, 49] as $x) {
    echo $x . ": " . implode(" x ", factorizar($x)) . "\n";
}
''',
            options=[
                'La condición del bucle usa < en vez de <=, así que cuando d * d es exactamente n el divisor nunca se prueba.',
                'implode une los factores con la letra x y los repite sin querer.',
                'intdiv redondea hacia arriba y el valor de n se queda en un número mayor.',
                'El bucle debería empezar en d = 1 para incluir al número uno.',
            ],
            correct=0,
            why='Cuando `d * d == n` el último factor es justo `d`. Cambia la condición a `$d * $d <= $n` y el cuadrado de un primo se factoriza como [7, 7].'),
        decide=dict(
            kind='tradeoff',
            q='Hoy esPrimo se usa para los números del 1 al 30. Mañana te piden todos los primos hasta 10 millones. ¿Qué decides?',
            options=[
                'Dejo siempre la prueba de divisores: es la única manera de saber si un número es primo.',
                'Uso siempre la criba, incluso para tres números, para que el código sea uniforme.',
                'Pruebo todos los divisores del 2 al n - 1 en ambos casos, así es más fácil de leer.',
                'Para 30 números dejo la prueba de divisores hasta la raíz; para 10 millones cambio a una criba de Eratóstenes que calcula todos de una vez.',
            ],
            correct=3,
            why='La prueba por divisores es simple y suficiente con pocos números; la criba gasta memoria pero amortiza el trabajo cuando se piden muchos. El cambio de decisión llega cuando el volumen crece.'),
        refactor=dict(
            story='Las funciones primo y factorizar dan los resultados correctos, pero están llenas de banderas, else y nombres sueltos.',
            code=r'''<?php
function esPrimo(int $n): bool {
    if ($n < 2) {
        return false;
    } else {
        $r = true;
        for ($i = 2; $i * $i <= $n; $i++) {
            if ($n % $i === 0) {
                $r = false;
            }
        }
        return $r;
    }
}

function factorizar(int $n): array {
    $f = [];
    $d = 2;
    while ($n >= 2 && $d * $d <= $n) {
        if ($n % $d === 0) {
            $f[] = $d;
            $n = intdiv($n, $d);
        } else {
            $d++;
        }
    }
    if ($n >= 2) {
        $f[] = $n;
    }
    return $f;
}

for ($i = 1; $i <= 30; $i++) {
    if (esPrimo($i)) {
        echo $i . "\n";
    }
}
''',
            smells=[
                'Bandera booleana en vez de salir en cuanto se encuentra un divisor.',
                'else que anida el cuerpo de la función.',
                'Variables f y r que no dicen qué guardan.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables f ni r', r'\$[fr]\b', 0, 0),
                ('Sin bandera booleana', r'=\s*(true|false)\s*;', 0, 0),
            ],
            solution=r'''<?php
function esPrimo(int $n): bool {
    if ($n < 2) {
        return false;
    }
    for ($divisor = 2; $divisor * $divisor <= $n; $divisor++) {
        if ($n % $divisor === 0) {
            return false;
        }
    }
    return true;
}

function factorizar(int $n): array {
    $factores = [];
    $divisor = 2;
    while ($n >= 2 && $divisor * $divisor <= $n) {
        while ($n % $divisor === 0) {
            $factores[] = $divisor;
            $n = intdiv($n, $divisor);
        }
        $divisor++;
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
'''),
        predict=dict(
            code=r'''<?php
function agregar(array $l, int $n): array { $l[] = $n; return $l; }
function sumar(int $a, int $b = 10): int { return $a + $b; }
$v = [1];
agregar($v, 2);
echo count($v), "\n";
echo sumar(5), "\n";
echo sumar(b: 1, a: 2), "\n";
''',
            options=["1\n15\n3", "2\n15\n3", "1\n5\n3", "1\n15\n21"],
            correct=0,
            why="El array entra a la función por valor: la copia crece, el original no. Con argumentos con nombre el orden da igual: `a: 2` y `b: 1` suman 3."),
        sabotage=dict(
            code=r'''<?php
function esPrimo(int $n): bool {
    if ($n < 2) {
        return false;
    }
    for ($i = 2; $i * $i < $n; $i++) {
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
            $n = $n - $d;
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
            story="Con el límite `<` el 4 y el 9 se creen primos, y el factorizador resta en vez de dividir. El banco de claves está aterrado.",
            bugs=2),
        hints=[
            "Dos funciones: una responde sí o no, la otra devuelve una lista. La segunda puede apoyarse en la misma idea de buscar divisores.",
            "Para esPrimo descarta lo menor que 2 y prueba divisores mientras tenga sentido. Para factorizar, divide por cada candidato todas las veces que se pueda antes de pasar al siguiente.",
            "Basta probar divisores hasta que `$i * $i` supere a `$n`. Si al final `$n` sigue siendo mayor o igual que 2, ese resto también es un factor primo.",
        ]),
    "4.1": dict(
        piece=dict(layer='Utilidades', name='Normalizador de texto', why='Limpia y compara cadenas, porque todo dato de usuario llega sucio.'),
        incident=dict(
            story="Soporte: el verificador de palíndromos dice que 12345 es palíndromo. Y que 'a1b2' también.",
            log='Anita lava la tina: si\n12345: si\nHola: no',
            code=r'''<?php
function esPalindromo(string $texto): bool {
    $limpio = preg_replace('/[^a-z]/', '', strtolower($texto));
    return $limpio === strrev($limpio);
}

foreach (["Anita lava la tina", "12345", "Hola"] as $t) {
    echo $t . ": " . (esPalindromo($t) ? "si" : "no") . "\n";
}
''',
            options=[
                'strrev no sabe invertir textos que tienen números.',
                "El patrón solo conserva letras: los dígitos se borran y '12345' queda como texto vacío, que es igual a su reverso.",
                'strtolower convierte los dígitos en letras antes de limpiar.',
                'La comparación === falla con textos que contienen espacios.',
            ],
            correct=1,
            why='La clase `[^a-z]` elimina todo lo que no sea letra, dígitos incluidos. Usa `[^a-z0-9]` y, de paso, protege el caso de un texto que queda vacío tras limpiar.'),
        decide=dict(
            kind='edge',
            q="palabraMasLarga recibe '' o una frase de solo espacios. ¿Qué debe devolver y cómo lo garantizas?",
            options=[
                "Devuelvo '' (el contrato dice que no hay palabras) y separo con PREG_SPLIT_NO_EMPTY para que no cuenten los trozos vacíos.",
                'Devuelvo null: dará igual, PHP lo convierte a texto.',
                'Lanzo una excepción siempre que la frase venga vacía.',
                "Uso explode(' ', $frase) y dejo que el primer trozo vacío gane.",
            ],
            correct=0,
            why='Con explode, una frase vacía produce un arreglo con un solo texto vacío y varios espacios seguidos crean palabras fantasma. Separar sin vacíos hace que el caso límite desaparezca. Si el contrato exigiera error, lanzarías una excepción.'),
        refactor=dict(
            story='Las dos funciones de texto andan bien, pero tienen nombres de una letra y ramas if/else que devuelven true y false a mano.',
            code=r'''<?php
function esPalindromo(string $t): bool {
    $t = strtolower($t);
    $t = preg_replace('/[^a-z0-9]/', '', $t);
    $r = strrev($t);
    if ($t === $r) {
        return true;
    } else {
        return false;
    }
}

function palabraMasLarga(string $f): string {
    $p = preg_split('/\s+/', trim($f), -1, PREG_SPLIT_NO_EMPTY);
    $m = "";
    foreach ($p as $x) {
        if (strlen($x) > strlen($m)) {
            $m = $x;
        }
    }
    return $m;
}

foreach (["Anita lava la tina", "PHP"] as $z) {
    if (esPalindromo($z)) {
        echo $z . ": sí\n";
    } else {
        echo $z . ": no\n";
    }
}
''',
            smells=[
                'Variables de una letra.',
                'Un if/else que devuelve true o false cuando bastaba devolver la comparación.',
                'Se sobrescribe el parámetro varias veces.',
            ],
            rules=[
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin return true/false a mano', r'return\s+(true|false)\s*;', 0, 0),
            ],
            solution=r'''<?php
function esPalindromo(string $texto): bool {
    $limpio = preg_replace('/[^a-z0-9]/', '', strtolower($texto));
    return $limpio === strrev($limpio);
}

function palabraMasLarga(string $frase): string {
    $palabras = preg_split('/\s+/', trim($frase), -1, PREG_SPLIT_NO_EMPTY);
    $mejor = "";
    foreach ($palabras as $palabra) {
        if (strlen($palabra) > strlen($mejor)) {
            $mejor = $palabra;
        }
    }
    return $mejor;
}

foreach (["Anita lava la tina", "PHP"] as $texto) {
    echo $texto . ": " . (esPalindromo($texto) ? "sí" : "no") . "\n";
}
'''),
        predict=dict(
            code=r'''<?php
$s = "Hola";
echo strlen("canción"), "\n";
echo strpos("hola", "h") == false ? "no" : "si", "\n";
echo strtoupper($s[0]) . substr($s, -2), "\n";
echo str_pad("7", 3, "0", STR_PAD_LEFT), "\n";
''',
            options=["7\nno\nHla\n007", "8\nsi\nHla\n007", "8\nno\nHla\n007", "8\nno\nHOla\n700"],
            correct=2,
            why="`strlen` cuenta bytes y la ó ocupa dos: 8. `strpos` devuelve 0 si lo encuentra al inicio, y `0 == false`: trampa clásica, usa `===`. `substr` con -2 toma las dos últimas letras: `la`."),
        sabotage=dict(
            code=r'''<?php
function esPalindromo(string $texto): bool {
    $limpio = preg_replace('/[^a-z0-9]/', '', $texto);
    return $limpio === strrev($limpio);
}

function palabraMasLarga(string $frase): string {
    $mejor = "";
    foreach (preg_split('/\s+/', trim($frase), -1, PREG_SPLIT_NO_EMPTY) as $palabra) {
        if (strlen($palabra) >= strlen($mejor)) {
            $mejor = $palabra;
        }
    }
    return $mejor;
}

foreach (["Anita lava la tina", "PHP"] as $t) {
    echo $t . ": " . (esPalindromo($t) ? "sí" : "no") . "\n";
}
''',
            story="El detective ya no ignora mayúsculas (\"Oso\" ya no es palíndromo) y, ante un empate, se queda con la última palabra en vez de la primera.",
            bugs=2),
        hints=[
            "Para comparar, primero limpia el texto hasta dejar solo lo que cuenta. La segunda función recorre las palabras guardando la mejor.",
            "Limpiar: todo a minúsculas y quitar lo que no sea letra o dígito. Palabras: separa por espacios (cuidado con espacios repetidos o al borde) y compara largos.",
            "Una expresión regular con `[^a-z0-9]` y `preg_replace` quita todo lo ajeno. Para el empate, cambia la mejor palabra solo con una estrictamente más larga.",
        ]),
    "4.2": dict(
        piece=dict(layer='Utilidades', name='Transformador de colecciones', why='Filtra, mapea y reduce listas sin bucles a mano, como piden los listados de la API.'),
        incident=dict(
            story="Soporte: contar iniciales de ['Pan', '', 'queso'] ensucia el log con avisos y cuenta una letra vacía.",
            log='Warning: Uninitialized string offset 0 in main.php on line 5\n{"":1,"p":1,"q":1}',
            code=r'''<?php
function contarPorInicial(array $palabras): array {
    $conteo = [];
    foreach ($palabras as $p) {
        $inicial = strtolower($p[0]);
        $conteo[$inicial] = ($conteo[$inicial] ?? 0) + 1;
    }
    ksort($conteo);
    return $conteo;
}

echo json_encode(contarPorInicial(["Pan", "", "queso"])), "\n";
''',
            options=[
                'strtolower no admite textos de más de una letra.',
                'ksort no puede ordenar claves de texto, solo números.',
                'El operador ?? no sirve para arreglos que se están llenando en un foreach.',
                'Se lee $p[0] sin comprobar que el texto tiene al menos una letra; en un texto vacío esa posición no existe.',
            ],
            correct=3,
            why='`$p[0]` en un texto vacío genera un aviso y una clave vacía. Ignora los textos vacíos con `if ($p === "") continue;` antes de leer la inicial, o usa `array_filter` primero.'),
        decide=dict(
            kind='tradeoff',
            q='Procesas una lista de 100 elementos: filtras, transformas y sumas. ¿Cómo lo escribes?',
            options=[
                'Con un solo foreach que lo hace todo, siempre, porque es más rápido.',
                'Con recursión, porque es la forma más elegante.',
                'Con array_filter, array_map y array_reduce en pasos pequeños y con nombre, porque la lista es corta y la claridad pesa más que la velocidad.',
                'Con tres foreach separados y variables globales entre ellos.',
            ],
            correct=2,
            why='Cada paso funcional se lee de un vistazo y no muta nada. Un solo foreach recorre una vez, algo que importa con millones de elementos o con memoria justa; ahí cambiarías de decisión.'),
        refactor=dict(
            story='Las cinco funciones salen bien, pero todas son bucles manuales con acumuladores y comparaciones largas.',
            code=r'''<?php
function pares(array $n): array {
    $r = [];
    foreach ($n as $x) {
        if ($x % 2 === 0) {
            $r[] = $x;
        }
    }
    return $r;
}
function cuadrados(array $n): array {
    $r = [];
    foreach ($n as $x) {
        $r[] = $x * $x;
    }
    return $r;
}
function sumar(array $n): int|float {
    $s = 0;
    foreach ($n as $x) {
        $s = $s + $x;
    }
    return $s;
}
function porLongitud(array $p): array {
    usort($p, function ($a, $b) {
        if (strlen($a) > strlen($b)) {
            return -1;
        } elseif (strlen($a) < strlen($b)) {
            return 1;
        } else {
            return 0;
        }
    });
    return $p;
}
function contarPorInicial(array $p): array {
    $c = [];
    foreach ($p as $x) {
        if ($x !== "") {
            $i = strtolower($x[0]);
            if (isset($c[$i])) {
                $c[$i] = $c[$i] + 1;
            } else {
                $c[$i] = 1;
            }
        }
    }
    ksort($c);
    return $c;
}

echo implode(",", pares([1, 2, 3, 4, 5, 6])), "\n";
echo implode(",", cuadrados([1, 2, 3])), "\n";
echo sumar([10, 20, 30]), "\n";
echo implode(",", porLongitud(["pan", "queso", "te"])), "\n";
echo json_encode(contarPorInicial(["Pan", "pera", "Queso"])), "\n";
''',
            smells=[
                'Bucles manuales que repiten el mismo esqueleto de acumulador.',
                'Comparador con tres ramas donde existe el operador nave espacial.',
                'Parámetros y acumuladores de una letra.',
            ],
            rules=[
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('Usa array_filter, array_map y array_reduce', r'\barray_(filter|map|reduce)\(', 3, 9),
                ('Sin foreach para pares, cuadrados y sumar', r'\bforeach\b', 0, 1),
            ],
            solution=r'''<?php
function pares(array $numeros): array {
    return array_values(array_filter($numeros, fn($numero) => $numero % 2 === 0));
}
function cuadrados(array $numeros): array {
    return array_map(fn($numero) => $numero * $numero, $numeros);
}
function sumar(array $numeros): int|float {
    return array_reduce($numeros, fn($acum, $numero) => $acum + $numero, 0);
}
function porLongitud(array $palabras): array {
    usort($palabras, fn($primera, $segunda) => strlen($segunda) <=> strlen($primera));
    return $palabras;
}
function contarPorInicial(array $palabras): array {
    $conteo = [];
    foreach ($palabras as $palabra) {
        if ($palabra !== "") {
            $inicial = strtolower($palabra[0]);
            $conteo[$inicial] = ($conteo[$inicial] ?? 0) + 1;
        }
    }
    ksort($conteo);
    return $conteo;
}

echo implode(",", pares([1, 2, 3, 4, 5, 6])), "\n";
echo implode(",", cuadrados([1, 2, 3])), "\n";
echo sumar([10, 20, 30]), "\n";
echo implode(",", porLongitud(["pan", "queso", "te"])), "\n";
echo json_encode(contarPorInicial(["Pan", "pera", "Queso"])), "\n";
'''),
        predict=dict(
            code=r'''<?php
$n = [1, 2, 3, 4, 5];
$p = array_filter($n, fn($x) => $x % 2 === 1);
echo implode(",", array_keys($p)), "\n";
echo implode(",", array_map(fn($x) => $x * 2, $p)), "\n";
echo array_reduce($n, fn($c, $x) => $c * $x, 1), "\n";
''',
            options=["0,1,2\n2,6,10\n120", "1,3,5\n2,6,10\n15", "0,2,4\n2,6,10\n0", "0,2,4\n2,6,10\n120"],
            correct=3,
            why="`array_filter` conserva las claves originales (0, 2, 4), no renumera. Con `array_reduce` y valor inicial 1, el producto de 1 a 5 es 120."),
        sabotage=dict(
            code=r'''<?php
function pares(array $numeros): array {
    return array_values(array_filter($numeros, fn($n) => $n % 2 === 0);
}
function cuadrados(array $numeros): array {
    return array_map(fn($n) => $n * $n, $numeros);
}
function sumar(array $numeros): int|float {
    return array_reduce($numeros, fn($acum, $n) => $acum + $n, 0);
}
function porLongitud(array $palabras): array {
    usort($palabras, fn($a, $b) => strlen($a) <=> strlen($b));
    return $palabras;
}
function contarPorInicial(array $palabras): array {
    $conteo = array_reduce($palabras, function (array $acum, string $p): array {
        if ($p !== "") {
            $inicial = $p[0];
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
            story="Las pares dejan huecos en las claves, porLongitud ordena al revés y las iniciales distinguen mayúsculas. La biblioteca amaneció patas arriba.",
            bugs=3),
        hints=[
            "Cada función encaja con una herramienta: filtrar, transformar, acumular, ordenar. La quinta acumula un array asociativo.",
            "`array_filter` conserva claves; `usort` necesita una función que compare dos elementos y trabaja sobre una copia si no quieres alterar el original. Para contar, acumula en `array_reduce` empezando con `[]`.",
            "El comparador devuelve negativo, cero o positivo con `<=>`; para ir de mayor a menor, invierte los operandos. Ordena las claves del conteo al final con una función de ordenar por clave.",
        ]),
    "5.1": dict(
        piece=dict(layer='Contratos', name='Pedidos en JSON', why='Entiende y produce JSON, el idioma en que el backend habla con el mundo.'),
        incident=dict(
            story='Soporte: un pedido con una coma de más en el JSON hace que la API responda con avisos y total en cero.',
            log='Warning: Trying to access array offset on null in main.php on line 5\nWarning: foreach() argument must be of type array|object, null given in main.php on line 5\nWarning: Trying to access array offset on null in main.php on line 8\n{"cliente":null,"total":0}',
            code=r'''<?php
function resumenPedido(string $json): array {
    $pedido = json_decode($json, true);
    $total = 0;
    foreach ($pedido["items"] as $item) {
        $total += $item["precio"] * $item["cantidad"];
    }
    return ["cliente" => $pedido["cliente"], "total" => $total];
}

$json = '{"cliente":"Ana","items":[{"precio":25,"cantidad":1},]}';
echo json_encode(resumenPedido($json)), "\n";
''',
            options=[
                'json_decode devuelve null cuando el JSON es inválido (aquí por la coma final) y nadie comprueba el resultado antes de usarlo como arreglo.',
                'foreach no puede recorrer un arreglo asociativo que venga de JSON.',
                'El segundo argumento true de json_decode vuelve el resultado en texto.',
                'json_encode no admite arreglos con una clave llamada total.',
            ],
            correct=0,
            why='Un JSON roto da `null`, y leer claves de `null` solo avisa y sigue. Valida con `is_array($pedido)` y `isset($pedido["items"])` y responde un error claro, o usa `JSON_THROW_ON_ERROR` y atrapa la excepción.'),
        decide=dict(
            kind='edge',
            q='Llega un pedido con un ítem como {"precio": "abc", "cantidad": 2}. 25 × 2 funciona, pero "abc" × 2 lanza un TypeError. ¿Qué haces?',
            options=[
                'Nada: PHP convierte solo y siempre acierta.',
                'Valido los tipos en la entrada (is_numeric en precio y cantidad) y rechazo el pedido con un error claro antes de calcular.',
                'Aplico intval a todo para que cualquier texto se vuelva número.',
                'Atrapo la excepción y devuelvo un total de 0 sin avisar.',
            ],
            correct=1,
            why='Los datos que vienen de fuera no son de confianza: validar en la frontera evita totales basura. Si ambos sistemas son tuyos y el contrato está garantizado, un cast puede bastar.'),
        refactor=dict(
            story='resumenPedido funciona, pero anida los if como matrioskas y repite el mensaje de error.',
            code=r'''<?php
function resumenPedido(string $json): array {
    $p = json_decode($json, true);
    if (!is_array($p)) {
        return ["error" => "Pedido inválido"];
    } else {
        if (!isset($p["items"])) {
            return ["error" => "Pedido inválido"];
        } else {
            $u = 0;
            $t = 0;
            foreach ($p["items"] as $i) {
                $u += $i["cantidad"];
                $t += $i["precio"] * $i["cantidad"];
            }
            if (isset($p["cupon"])) {
                if ($p["cupon"] === "DESC10") {
                    $t = $t * 0.9;
                }
            }
            return ["cliente" => $p["cliente"], "unidades" => $u, "total" => $t];
        }
    }
}

function respuestaOk(array $datos): string {
    return json_encode(["ok" => true, "datos" => $datos]);
}
''',
            smells=[
                'Condicionales anidados con else que esconden las salidas tempranas.',
                'El mensaje de error está duplicado.',
                'Variables de una letra.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('El mensaje de error escrito una sola vez', r'Pedido inválido', 0, 1),
            ],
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
'''),
        predict=dict(
            code=r'''<?php
$j = '{"a":1,"b":[true,null]}';
$o = json_decode($j);
$d = json_decode($j, true);
echo gettype($o), " ", gettype($d), "\n";
echo $o->a + $d["a"], "\n";
echo json_encode(["x" => 1.5, "l" => []]), "\n";
''',
            options=["array array\n2\n{\"x\":1.5,\"l\":{}}", "object array\n2\n{\"x\":1.5,\"l\":[]}", "object object\n2\n{\"x\":1.5,\"l\":[]}", "object array\n11\n{\"x\":\"1.5\",\"l\":[]}"],
            correct=1,
            why="Sin el segundo argumento `true`, `json_decode` da un objeto; con él, un array asociativo. Y un array vacío se codifica como lista: `[]`."),
        sabotage=dict(
            code=r'''<?php
function resumenPedido(string $json): array {
    $pedido = json_decode($json, true);
    if (!is_array($pedido) || !isset($pedido["items"])) {
        return ["error" => "Pedido inválido"];
    }
    $unidades = 0;
    $total = 0;
    foreach ($pedido["items"] as $item) {
        $unidades += $item["cantidad"];
        $total += $item["precio"];
    }
    if (($pedido["cupon"] ?? "") === "DESC10") {
        $total = $total * 0.1;
    }
    return ["cliente" => $pedido["cliente"], "unidades" => $unidades, "total" => $total];
}

function respuestaOk(array $datos): string {
    return json_encode(["ok" => "true", "datos" => $datos]);
}

$r = resumenPedido('{"cliente":"Ana","items":[{"precio":25,"cantidad":1},{"precio":12,"cantidad":2}]}');
echo json_encode($r), "\n";
echo respuestaOk(["id" => 1]), "\n";
''',
            story="El cupón regala el 90 % de la tienda, el total ignora las cantidades y la API responde con el texto \"true\" en vez del booleano.",
            bugs=3),
        hints=[
            "`json_decode` devuelve `null` si el texto no es JSON válido: eso te dice cuándo hay error.",
            "Valida primero (¿se decodificó? ¿existe `items`?); luego recorre los ítems acumulando unidades y dinero; al final aplica el cupón si corresponde.",
            "El descuento del 10 % es multiplicar por 0.9; compara el cupón con `===` y un valor por defecto de `??` por si no viene. La respuesta usa `json_encode` sobre un array asociativo.",
        ]),
    "5.2": dict(
        piece=dict(layer='Modelos', name='Entidad Persona', why='Representa una cosa real como un objeto con datos y comportamiento propios.'),
        incident=dict(
            story="Soporte: el reporte 'Ana el año que viene' también cambió a Ana de hoy. Tiene 26 y todavía no cumple.",
            log='Ana: 26 / copia: 26',
            code=r'''<?php
class Persona {
    public function __construct(public string $nombre, public int $edad) {}

    public function cumplirAnios(int $anios = 1): Persona {
        $this->edad += $anios;
        return $this;
    }
}

$ana = new Persona("Ana", 25);
$mayor = $ana->cumplirAnios();
echo "Ana: " . $ana->edad . " / copia: " . $mayor->edad . "\n";
''',
            options=[
                'El constructor promovido crea dos copias de la propiedad edad.',
                'El tipo de retorno Persona obliga a PHP a clonar el objeto al devolverlo.',
                'cumplirAnios modifica $this y devuelve ese mismo objeto, no una Persona nueva: $ana y $mayor son el mismo objeto.',
                'Los objetos se pasan por valor, por eso al asignarlos a otra variable se copian.',
            ],
            correct=2,
            why='Dos variables pueden apuntar al mismo objeto. Para devolver una copia con cambios, crea `new Persona($this->nombre, $this->edad + $anios)` y deja intacto el original.'),
        decide=dict(
            kind='tradeoff',
            q='cumplirAnios puede mutar el objeto o devolver uno nuevo. Tu app guarda un millón de personas y la llamas en un bucle diario. ¿Qué decides?',
            options=[
                'Mutar siempre: es más rápido y no tiene ninguna desventaja.',
                'Guardar las edades en un arreglo global que cada función modifique.',
                'Devolver siempre void y que quien llama adivine si algo cambió.',
                'Devolver un objeto nuevo por defecto: evita efectos laterales y estados compartidos por accidente; si medir el rendimiento muestra que crear objetos es el cuello de botella, mutar.',
            ],
            correct=3,
            why='Lo inmutable es más fácil de razonar y de probar; el costo son más objetos pequeños, que PHP maneja muy bien. Cámbialo solo con una medición que demuestre el problema.'),
        refactor=dict(
            story='Persona funciona, pero escribe a mano lo que PHP ya resume y usa if/else donde bastaba devolver la comparación.',
            code=r'''<?php
class Persona {
    public $nombre;
    public $edad;

    public function __construct(string $n, int $e) {
        $this->nombre = $n;
        $this->edad = $e;
    }

    public function saludar() {
        return "Hola, soy " . $this->nombre;
    }

    public function esMayor() {
        if ($this->edad >= 18) {
            return true;
        } else {
            return false;
        }
    }

    public function cumplirAnios($anios = 1) {
        return new Persona($this->nombre, $this->edad + $anios);
    }
}
''',
            smells=[
                'Propiedades y constructor escritos a mano.',
                'Falta de tipos en parámetros y retornos.',
                'if/else que devuelve true o false.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Constructor promovido', r'__construct\(\s*public', 1, 1),
                ('Sin return true/false a mano', r'return\s+(true|false)\s*;', 0, 0),
                ('Tipos de retorno en los métodos', r'\)\s*:\s*(string|bool|Persona)\s*\{', 3, 9),
            ],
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
'''),
        predict=dict(
            code=r'''<?php
class C { public int $n = 0; }
function inc(C $c) { $c->n++; }
$a = new C();
$b = $a;
inc($a);
$c = clone $a;
$c->n = 10;
echo $a->n, $b->n, $c->n;
''',
            options=["0010", "1010", "1110", "0110"],
            correct=2,
            why="Los objetos se pasan como un identificador al mismo objeto: `$a` y `$b` son el mismo, y `inc` los cambia a ambos. `clone` crea una copia aparte que ya no los afecta."),
        sabotage=dict(
            code=r'''<?php
class Persona {
    public function __construct(public string $nombre, public int $edad) {}

    public function saludar(): string {
        return "Hola, soy {$this->nombre}";
    }

    public function esMayor(): bool {
        return $this->edad > 18;
    }

    public function cumplirAnios(int $anios = 1): Persona {
        $this->edad += $anios;
        return $this;
    }
}

$ana = new Persona("Ana", 25);
$mayor = $ana->cumplirAnios();
echo $ana->saludar(), "\n";
echo $ana->edad . " -> " . $mayor->edad . "\n";
''',
            story="cumplirAnios envejece a la persona original (y devuelve el mismo objeto) y los de exactamente 18 años no entran a la fiesta.",
            bugs=2),
        hints=[
            "Una clase con constructor promovido y tres métodos; uno de ellos devuelve otro objeto del mismo tipo.",
            "`cumplirAnios` no debe tocar `$this`: construye y devuelve un objeto nuevo con la edad actualizada. El parámetro tiene un valor por defecto.",
            "Dentro de la clase, cada dato propio se alcanza con `$this->` seguido del nombre; `esMayor` es solo una comparación que devuelve un booleano.",
        ]),
    "6.1": dict(
        piece=dict(layer='Modelos', name='Cuenta protegida', why='Esconde el estado interno para que nadie lo rompa desde fuera.'),
        incident=dict(
            story='Soporte: Ana tenía 50, intentó transferir 80 y la transferencia falló... pero Bea ahora tiene 80. Dinero gratis.',
            log='bool(false)\nAna: 50 / Bea: 80',
            code=r'''<?php
class CuentaBancaria {
    public function __construct(public readonly string $titular, private float $saldo = 0) {}
    public function getSaldo(): float { return $this->saldo; }
    public function depositar(float $monto): void { $this->saldo += $monto; }
    public function retirar(float $monto): bool {
        if ($monto > $this->saldo) { return false; }
        $this->saldo -= $monto;
        return true;
    }
    public function transferir(CuentaBancaria $destino, float $monto): bool {
        $destino->depositar($monto);
        return $this->retirar($monto);
    }
}
$ana = new CuentaBancaria("Ana", 50);
$bea = new CuentaBancaria("Bea");
var_dump($ana->transferir($bea, 80));
echo "Ana: {$ana->getSaldo()} / Bea: {$bea->getSaldo()}\n";
''',
            options=[
                'El saldo private impide que retirar lea el valor y por eso devuelve false.',
                'transferir deposita en el destino antes de saber si el retiro es posible, así que el dinero se crea aunque falle.',
                'retirar y depositar deberían ser public static para poder usarse en transferir.',
                'El parámetro de tipo CuentaBancaria copia la cuenta destino y la modifica por fuera.',
            ],
            correct=1,
            why='El orden importa: primero comprueba y retira del origen, y solo si funciona deposita en el destino. Así, cuando falla, ninguna cuenta cambia.'),
        decide=dict(
            kind='edge',
            q='Alguien llama $ana->transferir($ana, 50): origen y destino son la misma cuenta. ¿Qué haces?',
            options=[
                'Nada: retirar y depositar sobre el mismo objeto se anulan, así que da igual.',
                'Lanzo un error fatal que termine todo el programa.',
                'Rechazo la operación con false antes de mover dinero (cláusula de guarda con ===) y no toco ningún saldo.',
                'Clono la cuenta para que origen y destino sean objetos distintos.',
            ],
            correct=2,
            why='Aunque el saldo final no cambie, quedaría un movimiento sin sentido que un historial o una comisión registrarían. Si tu API distingue errores, lanzaría una excepción propia en lugar de false.'),
        refactor=dict(
            story='CuentaBancaria funciona, pero está hecha de else anidados, nombres de una letra y retornos true/false escritos a mano.',
            code=r'''<?php
class CuentaBancaria {
    private float $saldo;
    public readonly string $titular;

    public function __construct(string $t, float $s = 0) {
        $this->titular = $t;
        $this->saldo = $s;
    }

    public function depositar(float $m): bool {
        if ($m > 0) {
            $this->saldo += $m;
            return true;
        } else {
            return false;
        }
    }

    public function retirar(float $m): bool {
        if ($m > 0) {
            if ($m <= $this->saldo) {
                $this->saldo -= $m;
                return true;
            } else {
                return false;
            }
        } else {
            return false;
        }
    }

    public function getSaldo(): float {
        return $this->saldo;
    }

    public function transferir(CuentaBancaria $d, float $m): bool {
        if ($d !== $this) {
            if ($this->retirar($m)) {
                $d->depositar($m);
                return true;
            } else {
                return false;
            }
        } else {
            return false;
        }
    }
}
''',
            smells=[
                'Condicionales anidados con else a varios niveles.',
                'Parámetros de una letra que no dicen qué son.',
                'La misma validación del monto aparece en dos métodos.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Constructor promovido', r'__construct\(\s*public', 1, 1),
            ],
            solution=r'''<?php
class CuentaBancaria {
    public function __construct(public readonly string $titular, private float $saldo = 0) {}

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
'''),
        predict=dict(
            code=r'''<?php
class A {
    public function __construct(private int $x) {}
    public function dame(): int { return $this->x; }
}
$a = new A(5);
try {
    echo $a->x;
} catch (Error $e) {
    echo "bloqueado\n";
}
echo $a->dame();
''',
            options=["bloqueado\n5", "5\n5", "bloqueado\n0", "55"],
            correct=0,
            why="Leer una propiedad `private` desde fuera lanza un `Error`. Solo el método `dame()` de la propia clase puede entregar el valor."),
        sabotage=dict(
            code=r'''<?php
class CuentaBancaria {
    private float $saldo;

    public function __construct(public readonly string $titular, float $saldoInicial = 0) {
        $this->saldo = $saldoInicial;
    }

    public function depositar(float $monto): bool {
        if ($monto == 0) {
            return false;
        }
        $this->saldo += $monto;
        return true;
    }

    public function retirar(float $monto): bool {
        if ($monto <= 0) {
            return false;
        }
        $this->saldo -= $monto;
        return true;
    }

    public function getSaldo(): float {
        return $this->saldo;
    }

    public function transferir(CuentaBancaria $destino, float $monto): bool {
        if (!$this->retirar($monto)) {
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
            story="Ahora se puede retirar más de lo que hay, depositar montos negativos y transferirse dinero a uno mismo. El banco quebró el martes.",
            bugs=3),
        hints=[
            "Cuatro operaciones con una regla común: validar el monto antes de tocar el saldo, y avisar con un booleano.",
            "`transferir` puede apoyarse en `retirar` y `depositar` en vez de repetir sus reglas; piensa qué casos deben devolver `false` antes de mover nada.",
            "Comparar dos objetos con `===` dice si son el mismo. El saldo es `private`: solo se lee mediante un método y solo cambian los métodos de la clase.",
        ]),
    "6.2": dict(
        piece=dict(layer='Modelos', name='Figuras con contrato', why='Define un contrato común con interfaces y herencia para tratar piezas distintas por igual.'),
        incident=dict(
            story='Soporte: el reporte de la figura más grande tira el servidor cuando el cliente aún no ha dibujado nada.',
            log='9\nFatal error: Uncaught Error: Call to a member function area() on null in main.php:15\nStack trace:\n#0 {main}\n  thrown in main.php on line 15',
            code=r'''<?php
interface Figura { public function area(): float; }
class Cuadrado implements Figura {
    public function __construct(private float $lado) {}
    public function area(): float { return $this->lado ** 2; }
}
function mayorArea(array $figuras): ?Figura {
    $mayor = null;
    foreach ($figuras as $f) {
        if ($mayor === null || $f->area() > $mayor->area()) { $mayor = $f; }
    }
    return $mayor;
}
echo mayorArea([new Cuadrado(3)])->area(), "\n";
echo mayorArea([])->area(), "\n";
''',
            options=[
                'La interfaz Figura no puede usarse como tipo de retorno en una función.',
                'El operador ?-> es obligatorio para llamar a cualquier método de un objeto.',
                'foreach nunca ejecuta su cuerpo con arreglos de objetos.',
                'Con una lista vacía mayorArea devuelve null por contrato y quien la llama usa el resultado sin comprobarlo.',
            ],
            correct=3,
            why='Un tipo `?Figura` promete que a veces no hay figura. Quien lo usa debe comprobarlo con `if ($figura !== null)` o encadenar con `?->`, y decidir qué mostrar.'),
        decide=dict(
            kind='tradeoff',
            q='Circulo, Cuadrado y Rectangulo comparten describir(), que solo usa area(). ¿Dónde lo pones?',
            options=[
                'En la clase abstracta Forma que implementa la interfaz: el código se escribe una vez y cada subclase solo define area().',
                'Copiado en cada clase, para que cada una sea totalmente independiente.',
                'Escrito dentro de la interfaz Figura, que en PHP puede llevar cuerpo de métodos.',
                'En una función global que reciba la clase como texto y adivine cómo calcular el área.',
            ],
            correct=0,
            why='Con una jerarquía clara (todas son una Forma), una clase abstracta evita duplicar. Usarías un trait si clases sin parentesco necesitaran el mismo comportamiento, y solo la interfaz si basta el contrato.'),
        refactor=dict(
            story='Las figuras funcionan, pero areaTotal y mayorArea son bucles torpes con else, nombres de una letra y recorridos repetidos.',
            code=r'''<?php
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

function areaTotal(array $f): float {
    $t = 0;
    foreach ($f as $x) {
        $t = $t + $x->area();
    }
    return $t;
}

function mayorArea(array $f): ?Figura {
    $f = array_values($f);
    if (count($f) == 0) {
        return null;
    } else {
        $m = $f[0];
        for ($i = 1; $i < count($f); $i++) {
            if ($f[$i]->area() > $m->area()) {
                $m = $f[$i];
            }
        }
        return $m;
    }
}
''',
            smells=[
                'Parámetros y acumuladores de una letra.',
                'Un bucle manual para sumar donde hay una función de arreglos.',
                'else que anida el cuerpo de la función.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('areaTotal con array_sum o array_reduce', r'\barray_(sum|reduce)\(', 1, 3),
            ],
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
    return array_sum(array_map(fn(Figura $figura) => $figura->area(), $figuras));
}

function mayorArea(array $figuras): ?Figura {
    $mayor = null;
    foreach ($figuras as $figura) {
        if ($mayor === null || $figura->area() > $mayor->area()) {
            $mayor = $figura;
        }
    }
    return $mayor;
}
'''),
        predict=dict(
            code=r'''<?php
class A {
    public function quien() { return "A"; }
    public function llamar() { return $this->quien(); }
    public static function crear() { return new static(); }
    public static function basica() { return new self(); }
}
class B extends A {
    public function quien() { return "B"; }
}
echo (new B())->llamar(), "\n";
echo get_class(B::crear()), get_class(B::basica()), "\n";
echo (new B()) instanceof A ? "si" : "no";
''',
            options=["B\nBA\nsi", "A\nAA\nsi", "B\nBB\nsi", "B\nAB\nno"],
            correct=0,
            why="`$this->quien()` usa la versión de la clase real (B). `new static` crea la clase que hizo la llamada (B), mientras que `new self` siempre crea la clase donde se escribió (A)."),
        sabotage=dict(
            code=r'''<?php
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
        return M_PI * $this->radio * 2;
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
        if ($mayor === null || $f->area() >= $mayor->area()) {
            $mayor = $f;
        }
    }
    return $mayor;
}

echo (new Circulo(2))->describir(), "\n";
echo (new Cuadrado(3))->describir(), "\n";
echo areaTotal([new Cuadrado(2), new Cuadrado(3)]), "\n";
''',
            story="El círculo ahora calcula su perímetro en vez de su área y, en los empates, mayorArea elige a la última figura.",
            bugs=2),
        hints=[
            "Un contrato (interfaz), una base compartida (abstracta) y tres figuras concretas. `describir` vive en la base y llama a un método que cada hija define.",
            "Cada figura implementa `area()`; la base puede usar `static::class` para el nombre. `mayorArea` recorre guardando la mejor figura vista hasta ahora.",
            "El área del círculo lleva el radio al cuadrado. Para la figura mayor, empieza con `null` y reemplaza solo cuando la nueva sea estrictamente mayor.",
        ]),
    "7.1": dict(
        piece=dict(layer='Errores y estados', name='Validador de edad', why='Filtra lo que llega del formulario y lanza un error con nombre propio cuando algo no cuadra.'),
        incident=dict(
            story='Soporte: el formulario aceptó la edad "2.5" y guardó 2, y con "1e2" guardó 100.',
            log='"42" -> 42\n"2.5" -> 2\n"1e2" -> 100\n"abc" -> "abc" -> Edad inválida',
            code=r'''<?php
function leerEdad(string $texto): int {
    $texto = trim($texto);
    if (!is_numeric($texto)) {
        throw new InvalidArgumentException("Edad inválida");
    }
    $edad = (int) $texto;
    if ($edad < 0 || $edad > 120) {
        throw new RangeException("Edad fuera de rango");
    }
    return $edad;
}

foreach (["42", "2.5", "1e2", "abc"] as $entrada) {
    try {
        echo "\"$entrada\" -> ", leerEdad($entrada), "\n";
    } catch (Exception $error) {
        echo "\"$entrada\" -> ", $error->getMessage(), "\n";
    }
}
''',
            options=[
                'Falta atrapar la excepción dentro de leerEdad.',
                'El trim deja pasar espacios y por eso los números salen mal.',
                'RangeException debería ser InvalidArgumentException.',
                'is_numeric acepta decimales y notación científica, y el (int) posterior los trunca en silencio; hay que exigir solo dígitos.',
            ],
            correct=3,
            why='is_numeric("2.5") y is_numeric("1e2") son true, y el cast a (int) tira la parte decimal sin avisar. Valida con preg_match y el patrón ^-?\\d+$, o con filter_var y FILTER_VALIDATE_INT.'),
        decide=dict(
            kind='tradeoff',
            q='edadSegura debe devolver null en vez de lanzar el error. ¿Qué atrapas en el catch?',
            code=r'''function edadSegura(string $texto): ?int {
    try {
        return leerEdad($texto);
    } catch (???) {
        return null;
    }
}
''',
            options=[
                'Throwable: así nada se cae nunca y el usuario está tranquilo.',
                'Nada: es mejor que edadSegura deje subir siempre la excepción.',
                'InvalidArgumentException | RangeException: solo lo que leerEdad promete lanzar; un fallo inesperado seguirá siendo visible.',
                'Ninguna: antes del try compruebo is_numeric y evito las excepciones.',
            ],
            correct=2,
            why='Atrapar solo los tipos que sabes manejar no esconde bugs reales (un TypeError, por ejemplo). Atrapar Throwable tendría sentido en la frontera del sistema, registrando el error antes de seguir.'),
        refactor=dict(
            story='La validación de edades acierta, pero anida tantos if que parece una muñeca rusa.',
            code=r'''<?php
function leerEdad(string $t): int {
    $t = trim($t);
    if (preg_match('/^-?\d+$/', $t) === 1) {
        $x = (int) $t;
        if ($x >= 0) {
            if ($x <= 120) {
                return $x;
            } else {
                throw new RangeException("Edad fuera de rango");
            }
        } else {
            throw new RangeException("Edad fuera de rango");
        }
    } else {
        throw new InvalidArgumentException("Edad inválida");
    }
}

function edadSegura(string $t): ?int {
    try {
        return leerEdad($t);
    } catch (Throwable $e) {
        return null;
    }
}
''',
            smells=[
                'El mensaje de rango aparece escrito dos veces.',
                'if y else anidados para una sola idea: validar y salir.',
                'Un catch genérico esconde errores que no esperabas.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin catch genérico (Throwable o Exception)', r'catch\s*\(\s*(Throwable|Exception)\b', 0, 0),
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Mensaje de rango escrito una sola vez', r'Edad fuera de rango', 1, 1),
            ],
            solution=r'''<?php
function leerEdad(string $texto): int {
    $texto = trim($texto);
    if (preg_match('/^-?\d+$/', $texto) !== 1) {
        throw new InvalidArgumentException("Edad inválida");
    }
    $edad = (int) $texto;
    if ($edad < 0 || $edad > 120) {
        throw new RangeException("Edad fuera de rango");
    }
    return $edad;
}

function edadSegura(string $texto): ?int {
    try {
        return leerEdad($texto);
    } catch (InvalidArgumentException | RangeException $error) {
        return null;
    }
}
'''),
        predict=dict(
            code=r'''<?php
function f() {
    try {
        echo "a";
        throw new Exception("x");
        echo "b";
    } catch (Exception $e) {
        echo "c";
        return "d";
    } finally {
        echo "e";
    }
}
echo f(), "\n";
try { intdiv(1, 0); } catch (DivisionByZeroError $e) { echo get_class($e), "\n"; }
''',
            options=["abcde\nDivisionByZeroError", "acde\nDivisionByZeroError", "aced\nDivisionByZeroError", "aced\nException"],
            correct=2,
            why="El `finally` se ejecuta siempre, incluso con `return` en el catch: sale `ace` y luego `echo` imprime la `d`. Dividir entre cero con `intdiv` lanza `DivisionByZeroError`."),
        sabotage=dict(
            code=r'''<?php
function leerEdad(string $texto): int {
    $edad = filter_var($texto, FILTER_VALIDATE_INT);
    if (!$edad) {
        throw new InvalidArgumentException("Edad inválida");
    }
    if ($edad < 0 || $edad >= 120) {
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
            story="La edad 120 se rechaza por un límite mal puesto y la edad 0 se toma por inválida. Los recién nacidos no pueden registrarse.",
            bugs=2),
        hints=[
            "Dos errores distintos para dos situaciones distintas, y una función que convierte el error en `null`.",
            "Valida primero que sea un entero; luego el rango (los extremos 0 y 120 son válidos). La segunda función intenta llamar a la primera y atrapa el error.",
            "Cuidado: `0` es falso en una condición, pero es una edad válida. Compara con `===` contra `false`.",
        ]),
    "7.2": dict(
        piece=dict(layer='Errores y estados', name='Estados con enum', why='Limita los estados posibles de una tarea a un conjunto cerrado y seguro.'),
        incident=dict(
            story="Soporte: el formulario manda 'Hecho' con mayúscula y el servidor se cae en vez de responder 'estado desconocido'.",
            log='Hecho\nFatal error: Uncaught ValueError: "Hecho" is not a valid backing value for enum Estado in main.php:8\nStack trace:\n#0 main.php(8): Estado::from(\'Hecho\')\n#1 main.php(12): estadoDe(\'Hecho\')\n#2 {main}\n  thrown in main.php on line 8',
            code=r'''<?php
enum Estado: string {
    case Pendiente = "pendiente";
    case Hecho = "hecho";
}

function estadoDe(string $v): ?Estado {
    return Estado::from($v);
}

echo estadoDe("hecho")->name, "\n";
echo estadoDe("Hecho")->name, "\n";
''',
            options=[
                'Estado::from lanza ValueError con un valor que no existe; el contrato pedía null y para eso está tryFrom.',
                'El enum respaldado distingue mayúsculas de minúsculas solo en su propiedad name.',
                'El tipo de retorno ?Estado obliga a PHP a lanzar una excepción si el valor es raro.',
                'El acceso ->name solo funciona con los casos de enums sin valor de respaldo.',
            ],
            correct=0,
            why='`from` exige un valor válido y lanza `ValueError`; `tryFrom` devuelve `null` si no existe. Usa `Estado::tryFrom($v)` y decide qué responder cuando sea null.'),
        decide=dict(
            kind='edge',
            q="Un formulario manda 'Hecho' (con mayúscula) o ' hecho ' (con espacios) y estadoDe debía ser exacto. ¿Dónde lo arreglas?",
            options=[
                'Dentro de estadoDe, perdonando mayúsculas, espacios y lo que venga.',
                'estadoDe sigue exacto y devuelve null; normalizo (trim y strtolower) en la capa de entrada, que es la que sabe de formularios.',
                'Lanzo un error fatal para obligar al usuario a escribirlo bien.',
                'Uso from con un @ delante para silenciar el error.',
            ],
            correct=1,
            why='El modelo debe tener un contrato estricto y la entrada se limpia donde nace el dato. Así el mismo enum sirve para formularios, JSON y bases de datos. Si todo tu sistema fuera un solo formulario, normalizar dentro simplificaría.'),
        refactor=dict(
            story='Estado y Punto funcionan, pero buscan a mano lo que el enum ya sabe, hacen if/else en cadena y repiten asignaciones.',
            code=r'''<?php
enum Estado: string {
    case Pendiente = "pendiente";
    case Hecho = "hecho";
    case Archivado = "archivado";

    public function etiqueta(): string {
        if ($this == Estado::Pendiente) {
            return "Pendiente";
        } elseif ($this == Estado::Hecho) {
            return "Hecho";
        } else {
            return "Archivado";
        }
    }

    public function siguiente(): Estado {
        if ($this == Estado::Pendiente) {
            return Estado::Hecho;
        } else {
            return Estado::Archivado;
        }
    }
}

function estadoDe(string $v): ?Estado {
    foreach (Estado::cases() as $c) {
        if ($c->value === $v) {
            return $c;
        }
    }
    return null;
}

final class Punto {
    public readonly int $x;
    public readonly int $y;

    public function __construct(int $x, int $y) {
        $this->x = $x;
        $this->y = $y;
    }

    public function mover(int $dx, int $dy): Punto {
        return new Punto($this->x + $dx, $this->y + $dy);
    }
}
''',
            smells=[
                'Textos de etiqueta escritos a mano, uno por caso.',
                'Búsqueda manual en cases() cuando existe una función del enum.',
                'Constructor que asigna propiedades una por una.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('estadoDe con tryFrom', r'\btryFrom\(', 1, 2),
                ('siguiente con match', r'\bmatch\b', 1, 2),
                ('Constructor promovido', r'__construct\(\s*public', 1, 1),
            ],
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

function estadoDe(string $valor): ?Estado {
    return Estado::tryFrom($valor);
}

final class Punto {
    public function __construct(public readonly int $x, public readonly int $y) {}

    public function mover(int $dx, int $dy): Punto {
        return new Punto($this->x + $dx, $this->y + $dy);
    }
}
'''),
        predict=dict(
            code=r'''<?php
enum Dir: string {
    case Arriba = "up";
    case Abajo = "down";
}
echo Dir::from("up")->name, "\n";
var_dump(Dir::tryFrom("left"));
echo count(Dir::cases()), "\n";
final class P { public function __construct(public readonly int $x) {} }
$p = new P(1);
try { $p->x = 2; } catch (Error $e) { echo "no se puede\n"; }
echo $p->x;
''',
            options=["up\nNULL\n2\nno se puede\n1", "Arriba\nNULL\n2\nno se puede\n1", "Arriba\nNULL\n2\n2", "Arriba\nfalse\n2\nno se puede\n1"],
            correct=1,
            why="`name` es el nombre del caso (Arriba); `value` sería \"up\". `tryFrom` devuelve `null` si no existe, y una propiedad `readonly` no se puede reasignar."),
        sabotage=dict(
            code=r'''<?php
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
            Estado::Hecho, Estado::Archivado => Estado::Pendiente,
        };
    }
}

function estadoDe(string $v): ?Estado {
    return Estado::tryFrom($v);
}

final class Punto {
    public function __construct(public readonly int $x, public readonly int $y) {}

    public function mover(int $dx, int $dy): Punto {
        return new Punto($this->x + $dx, $this->y + $dx);
    }
}

echo estadoDe("hecho")?->etiqueta(), "\n";
$p = (new Punto(1, 2))->mover(3, 4);
echo $p->x . "," . $p->y . "\n";
''',
            story="Los archivados vuelven a Pendiente en cada ciclo y el punto se mueve en diagonal con la distancia equivocada. El mapa del tesoro apunta al mar.",
            bugs=2),
        hints=[
            "Un enum con valores de texto (respaldado) puede tener métodos; una clase inmutable devuelve objetos nuevos al cambiar.",
            "`tryFrom` busca un caso por su valor y devuelve `null` si no existe; `siguiente` puede ser un `match` sobre `$this`. Las propiedades `readonly` no se reasignan.",
            "`ucfirst` convierte la primera letra en mayúscula. En `mover`, el nuevo punto suma cada desplazamiento a su propia coordenada.",
        ]),
    "8.1": dict(
        piece=dict(layer='Utilidades', name='Fechas inmutables', why='Maneja plazos y fechas sin sorpresas con objetos que no cambian por debajo.'),
        incident=dict(
            story='Soporte: el contador de plazos dice que entre el 1 de enero y el 1 de marzo hay 0 días. Los vencimientos nunca llegan.',
            log='30\n0\n0',
            code=r'''<?php
function diasEntre(string $a, string $b): int {
    $dif = (new DateTimeImmutable($a))->diff(new DateTimeImmutable($b));
    return $dif->d;
}

echo diasEntre("2024-01-01", "2024-01-31"), "\n";
echo diasEntre("2024-01-01", "2024-03-01"), "\n";
echo diasEntre("2024-03-01", "2024-01-01"), "\n";
''',
            options=[
                'DateTimeImmutable redondea cualquier fecha al mes más cercano.',
                'diff no admite dos fechas que estén en meses distintos.',
                'diff devuelve la diferencia por partes (meses y días); ->d es solo el componente de días, no el total, y el total vive en ->days.',
                'El tipo de retorno int obliga a PHP a truncar el resultado a cero.',
            ],
            correct=2,
            why='`$dif->d` es el resto de días después de contar meses y años. Para el total de días usa `$dif->days`, y revisa `$dif->invert` si el orden de las fechas puede venir al revés.'),
        decide=dict(
            kind='edge',
            q="Necesitas 'el último día del mes siguiente' a partir del 31 de enero. modify('+1 month') te manda a marzo. ¿Qué haces?",
            options=[
                'Sumo 30 días: es lo que dura un mes casi siempre.',
                'Resto días con un while hasta que el mes coincida.',
                'Calculo yo los días de cada mes con una tabla propia.',
                "Uso modify('last day of next month'), que expresa la intención y no depende del desborde de días.",
            ],
            correct=3,
            why="Con '+1 month' el 31 de enero pasa al 31 de febrero, que no existe, y PHP lo corrige a marzo. Las expresiones 'first/last day of' dicen exactamente lo que quieres. Si quisieras 'misma fecha el mes siguiente, o la más cercana', ajustarías con min()."),
        refactor=dict(
            story='Las cinco funciones de fechas funcionan, pero repiten new DateTimeImmutable, usan números mágicos y devuelven true o false a mano.',
            code=r'''<?php
function formatear(string $f): string {
    $d = new DateTimeImmutable($f);
    return $d->format("d/m/Y");
}

function sumarDias(string $f, int $n): string {
    $d = new DateTimeImmutable($f);
    $d = $d->modify("$n days");
    return $d->format("Y-m-d");
}

function diasEntre(string $a, string $b): int {
    $x = new DateTimeImmutable($a);
    $y = new DateTimeImmutable($b);
    $r = $x->diff($y);
    if ($r->invert == 1) {
        return -1 * $r->days;
    } else {
        return $r->days;
    }
}

function esFinDeSemana(string $f): bool {
    $d = new DateTimeImmutable($f);
    $n = $d->format("N");
    if ($n == 6 || $n == 7) {
        return true;
    } else {
        return false;
    }
}

function proximoLaboral(string $f): string {
    $d = new DateTimeImmutable($f);
    $d = $d->modify("+1 day");
    while ($d->format("N") == 6 || $d->format("N") == 7) {
        $d = $d->modify("+1 day");
    }
    return $d->format("Y-m-d");
}
''',
            smells=[
                'new DateTimeImmutable repetido en cada función.',
                'Los números 6 y 7 aparecen sueltos sin explicar qué significan.',
                'Variables de una letra y if/else que devuelve true o false.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Sin los números 6 y 7 sueltos', r'==\s*[67]\b', 0, 0),
                ('new DateTimeImmutable a lo sumo 2 veces', r'new DateTimeImmutable', 0, 2),
            ],
            solution=r'''<?php
function fecha(string $texto): DateTimeImmutable {
    return new DateTimeImmutable($texto);
}

function formatear(string $dia): string {
    return fecha($dia)->format("d/m/Y");
}

function sumarDias(string $dia, int $cantidad): string {
    return fecha($dia)->modify("$cantidad days")->format("Y-m-d");
}

function diasEntre(string $desde, string $hasta): int {
    $dif = fecha($desde)->diff(fecha($hasta));
    return $dif->invert ? -$dif->days : $dif->days;
}

function esFinDeSemana(string $dia): bool {
    return (int) fecha($dia)->format("N") >= 6;
}

function proximoLaboral(string $dia): string {
    $siguiente = fecha($dia)->modify("+1 day");
    while (esFinDeSemana($siguiente->format("Y-m-d"))) {
        $siguiente = $siguiente->modify("+1 day");
    }
    return $siguiente->format("Y-m-d");
}
'''),
        predict=dict(
            code=r'''<?php
$a = new DateTimeImmutable("2024-01-31");
$b = $a->modify("+1 month");
echo $a->format("m-d"), " ", $b->format("Y-m-d"), "\n";
echo $a->diff(new DateTimeImmutable("2024-03-01"))->days, "\n";
echo $a->format("N l");
''',
            options=["01-31 2024-02-29\n30\n3 Wednesday", "02-29 2024-02-29\n29\n3 Wednesday", "01-31 2024-03-02\n29\n4 Thursday", "01-31 2024-03-02\n30\n3 Wednesday"],
            correct=3,
            why="Enero 31 más un mes cae en el 31 de febrero, que no existe: PHP se desborda y llega al 2 de marzo. Además `DateTimeImmutable` no cambia el original."),
        sabotage=dict(
            code=r'''<?php
function formatear(string $f): string {
    return (new DateTimeImmutable($f))->format("d/m/Y");
}

function sumarDias(string $f, int $n): string {
    return (new DateTimeImmutable($f))->modify("$n days")->format("Y-m-d");
}

function diasEntre(string $a, string $b): int {
    $dif = (new DateTimeImmutable($a))->diff(new DateTimeImmutable($b));
    return $dif->days;
}

function esFinDeSemana(string $f): bool {
    return (int) (new DateTimeImmutable($f))->format("N") > 6;
}

function proximoLaboral(string $f): string {
    $dia = (new DateTimeImmutable($f))->modify("+1 day");
    while (false) {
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
            story="diasEntre pierde el signo, el sábado se cuela como día laborable y proximoLaboral te manda a trabajar en fin de semana.",
            bugs=3),
        hints=[
            "`DateTimeImmutable` hace casi todo: dar formato, sumar con texto relativo y calcular diferencias. Cada operación devuelve un objeto nuevo.",
            "`diff` devuelve un objeto con los días y una marca que indica si el orden estaba invertido; `format('N')` da el número del día de la semana (lunes es 1).",
            "Para el próximo día laborable avanza un día y sigue avanzando mientras caiga en fin de semana (números 6 y 7).",
        ]),
    "8.2": dict(
        piece=dict(layer='Enrutador', name='Router de peticiones', why='Recibe una petición, elige la ruta y responde con el código HTTP correcto.'),
        incident=dict(
            story='Soporte: tras borrar el Teclado y crear un Monitor, dos productos comparten el id 2 y borrar uno borra al otro.',
            log='[{"id":2,"nombre":"Mouse"},{"id":2,"nombre":"Monitor"}]',
            code=r'''<?php
function agregar(array &$productos, string $nombre): array {
    $nuevo = ["id" => count($productos) + 1, "nombre" => $nombre];
    $productos[] = $nuevo;
    return $nuevo;
}

$productos = [["id" => 1, "nombre" => "Teclado"], ["id" => 2, "nombre" => "Mouse"]];
array_shift($productos);
agregar($productos, "Monitor");
echo json_encode($productos), "\n";
''',
            options=[
                'array_shift reasigna los ids de los productos que quedan.',
                'El id nuevo sale de count() + 1: al borrar un producto el conteo baja y el siguiente id repite uno que ya existe.',
                'json_encode reutiliza el id anterior cuando imprime dos productos.',
                'El paso por referencia & duplica el arreglo y por eso el id se repite.',
            ],
            correct=1,
            why='El id debe salir de un contador que solo sube, no del tamaño de la lista. Guarda `$siguiente` aparte y haz `$siguiente++` en cada alta, aunque se borren productos.'),
        decide=dict(
            kind='tradeoff',
            q='Tu servidor guarda los productos en una lista y busca con foreach por id. ¿Qué decides si el catálogo crece?',
            options=[
                'Dejar la lista y el foreach: con cualquier volumen es igual de rápido.',
                'Guardar cada producto en un archivo distinto en cada petición.',
                'Guardarlos en un arreglo indexado por id ($productos[$id]) para buscar y borrar directo, con un contador aparte para los ids nuevos.',
                'Usar una variable global compartida por todos los servidores.',
            ],
            correct=2,
            why='Un arreglo por id convierte la búsqueda lineal en acceso directo, y borrar es un unset. Con una docena de productos la lista simple se lee más fácil y no hay diferencia medible.'),
        refactor=dict(
            story='El servidor responde bien, pero es un solo bloque con else en cascada, nombres de una letra y las respuestas armadas a mano en seis sitios.',
            code=r'''<?php
function crearServidor(): Closure {
    $p = [["id" => 1, "nombre" => "Teclado", "precio" => 25], ["id" => 2, "nombre" => "Mouse", "precio" => 12]];
    $s = 3;
    return function (array $req) use (&$p, &$s): array {
        $m = $req["metodo"] ?? "";
        $r = $req["ruta"] ?? "";
        if ($r === "/productos") {
            if ($m === "GET") {
                return ["status" => 200, "body" => $p];
            } elseif ($m === "POST") {
                $c = $req["cuerpo"] ?? [];
                if (($c["nombre"] ?? "") === "" || ($c["precio"] ?? 0) <= 0) {
                    return ["status" => 400, "body" => ["error" => "Datos inválidos"]];
                } else {
                    $n = ["id" => $s++, "nombre" => $c["nombre"], "precio" => $c["precio"]];
                    $p[] = $n;
                    return ["status" => 201, "body" => $n];
                }
            } else {
                return ["status" => 404, "body" => ["error" => "Ruta no encontrada"]];
            }
        } elseif (preg_match('#^/productos/(\d+)$#', $r, $x)) {
            if ($m === "GET" || $m === "DELETE") {
                foreach ($p as $i => $q) {
                    if ($q["id"] === (int) $x[1]) {
                        if ($m === "DELETE") {
                            array_splice($p, $i, 1);
                        }
                        return ["status" => 200, "body" => $q];
                    }
                }
                return ["status" => 404, "body" => ["error" => "Producto no encontrado"]];
            } else {
                return ["status" => 404, "body" => ["error" => "Ruta no encontrada"]];
            }
        } else {
            return ["status" => 404, "body" => ["error" => "Ruta no encontrada"]];
        }
    };
}
''',
            smells=[
                'Condicionales anidados con else en cascada.',
                'El arreglo de respuesta status y body se arma a mano en cada salida.',
                'Nombres de una letra y textos de error repetidos.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Función auxiliar para las respuestas', r'(?m)^function \w+', 2, 6),
                ('El 404 de ruta escrito una sola vez', r'Ruta no encontrada', 0, 1),
            ],
            solution=r'''<?php
function respuesta(int $status, array $body): array {
    return ["status" => $status, "body" => $body];
}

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
            return respuesta(200, $productos);
        }
        if (in_array($metodo, ["GET", "DELETE"], true) && preg_match('#^/productos/(\d+)$#', $ruta, $coincidencia)) {
            foreach ($productos as $posicion => $producto) {
                if ($producto["id"] === (int) $coincidencia[1]) {
                    if ($metodo === "DELETE") {
                        array_splice($productos, $posicion, 1);
                    }
                    return respuesta(200, $producto);
                }
            }
            return respuesta(404, ["error" => "Producto no encontrado"]);
        }
        if ($ruta === "/productos" && $metodo === "POST") {
            $cuerpo = $peticion["cuerpo"] ?? [];
            $nombre = $cuerpo["nombre"] ?? "";
            $precio = $cuerpo["precio"] ?? 0;
            if ($nombre === "" || $precio <= 0) {
                return respuesta(400, ["error" => "Datos inválidos"]);
            }
            $nuevo = ["id" => $siguiente++, "nombre" => $nombre, "precio" => $precio];
            $productos[] = $nuevo;
            return respuesta(201, $nuevo);
        }
        return respuesta(404, ["error" => "Ruta no encontrada"]);
    };
}
'''),
        predict=dict(
            code=r'''<?php
$rutas = ["GET /a" => 200];
function resp(array $r, string $k): int { return $r[$k] ?? 404; }
echo resp($rutas, "GET /a"), resp($rutas, "POST /a"), "\n";
preg_match('#^/p/(\d+)$#', "/p/42", $m);
echo $m[1] + 1, "\n";
echo json_encode(["ok" => true, "n" => null]);
''',
            options=["200200\n43\n{\"ok\":true}", "200404\n421\n{\"ok\":true,\"n\":null}", "200404\n43\n{\"ok\":true,\"n\":null}", "404404\n43\n{\"ok\":1,\"n\":null}"],
            correct=2,
            why="`??` devuelve 404 cuando la clave no existe. Lo capturado por `preg_match` es texto, pero `+ 1` lo convierte a número: 43. Y `null` sí aparece en el JSON."),
        sabotage=dict(
            code=r'''<?php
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
            if ($nombre === "") {
                return ["status" => 400, "body" => ["error" => "Datos inválidos"]];
            }
            $nuevo = ["id" => count($productos) + 1, "nombre" => $nombre, "precio" => $precio];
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
            story="Los ids se repiten tras borrar, el POST acepta precios de 0 o negativos y el DELETE responde 200 sin borrar nada. La tienda vende gratis.",
            bugs=3),
        hints=[
            "Un servidor es una función que mira método y ruta y responde con estado y cuerpo; los datos viven fuera de ella y deben recordarse entre llamadas.",
            "Para `/productos/{id}` extrae el número con `preg_match`; GET y DELETE comparten la búsqueda. Para ids que no se repiten necesitas un contador aparte, no `count`.",
            "La función anónima debe capturar por referencia (`use (&...)`) lo que cambia. Borrar un elemento de un array lo hace una función de eliminar un tramo.",
        ]),
    "8.3": dict(
        piece=dict(layer='Reglas de negocio', name='Gestor de tareas', why='Junta modelo, estados y reglas en el servicio central del backend.'),
        incident=dict(
            story="Soporte: marcar como hecha la tarea 7 (que no existe) deja una línea fantasma '[x] ' y llena el log de avisos.",
            log='Warning: Undefined array key "titulo" in main.php on line 12\n[ ] Comprar pan\n[x]',
            code=r'''<?php
class GestorTareas {
    private array $tareas = [];
    public function agregar(string $titulo): int {
        $this->tareas[] = ["titulo" => $titulo, "hecha" => false];
        return count($this->tareas);
    }
    public function completar(int $id): void {
        $this->tareas[$id - 1]["hecha"] = true;
    }
    public function listar(): array {
        return array_map(fn($t) => ($t["hecha"] ? "[x] " : "[ ] ") . $t["titulo"], $this->tareas);
    }
}
$gestor = new GestorTareas();
$gestor->agregar("Comprar pan");
$gestor->completar(7);
foreach ($gestor->listar() as $linea) { echo $linea, "\n"; }
''',
            options=[
                'array_map no puede recorrer arreglos con índices numéricos.',
                'El tipo de retorno void obliga a PHP a ignorar los errores del método.',
                'fn() no permite leer claves de texto de los elementos.',
                'completar escribe en la posición sin comprobar que exista: PHP crea una tarea fantasma sin título y listar choca con ella.',
            ],
            correct=3,
            why="Escribir en `$this->tareas[7]` crea la clave sin avisar. Comprueba con `isset($this->tareas[$id])` antes de tocar nada y devuelve `false` si no existe, para que el menú diga 'No existe esa tarea'."),
        decide=dict(
            kind='edge',
            q='La entrada se acaba (fin de archivo) sin que nadie escriba 0 y tu menú usa while(true). ¿Qué haces?',
            options=[
                'Leo con while (($linea = fgets(STDIN)) !== false): al acabarse la entrada fgets devuelve false y el programa termina solo.',
                'Dejo while(true): alguien escribirá 0 tarde o temprano.',
                'Cuento las líneas leídas y corto en 100 por seguridad.',
                'Compruebo feof(STDIN) una sola vez antes de empezar el bucle.',
            ],
            correct=0,
            why='Con while(true), cuando no queda entrada fgets devuelve false, trim(false) da un texto vacío que nunca es 0, y el programa gira para siempre. Poner la condición de fin en el while lo evita. Si el menú siempre fuera interactivo con una persona, el riesgo sería menor.'),
        refactor=dict(
            story='El gestor y el menú funcionan, pero el menú es una torre de else/if anidados y las clases usan nombres de una letra.',
            code=r'''<?php
class GestorTareas {
    private array $t = [];

    public function agregar(string $x): int {
        $id = count($this->t) + 1;
        $this->t[$id] = ["titulo" => $x, "hecha" => false];
        return $id;
    }

    public function completar(int $id): bool {
        if (isset($this->t[$id])) {
            $this->t[$id]["hecha"] = true;
            return true;
        } else {
            return false;
        }
    }

    public function pendientes(): int {
        $n = 0;
        foreach ($this->t as $x) {
            if ($x["hecha"] == false) {
                $n++;
            }
        }
        return $n;
    }

    public function listar(): array {
        $r = [];
        foreach ($this->t as $x) {
            if ($x["hecha"]) {
                $r[] = "[x] " . $x["titulo"];
            } else {
                $r[] = "[ ] " . $x["titulo"];
            }
        }
        return $r;
    }
}

$g = new GestorTareas();
while (($linea = fgets(STDIN)) !== false) {
    $o = trim($linea);
    if ($o === "0") {
        break;
    } else {
        if ($o === "1") {
            $id = $g->agregar(trim((string) fgets(STDIN)));
            echo "Tarea $id agregada\n";
        } else {
            if ($o === "2") {
                foreach ($g->listar() as $l) {
                    echo $l, "\n";
                }
                echo "Pendientes: " . $g->pendientes() . "\n";
            } else {
                if ($o === "3") {
                    $ok = $g->completar((int) trim((string) fgets(STDIN)));
                    echo $ok ? "Completada\n" : "No existe esa tarea\n";
                }
            }
        }
    }
}
''',
            smells=[
                'Menú con if/else anidados a cuatro niveles.',
                'Nombres de una letra en propiedades y variables.',
                'Bucles manuales donde existen array_filter y array_map.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables de una letra', r'\$[a-z]\b', 0, 0),
                ('Una función para ejecutar cada opción del menú', r'(?m)^function \w+', 1, 4),
            ],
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
        return count(array_filter($this->tareas, fn($tarea) => !$tarea["hecha"]));
    }

    public function listar(): array {
        return array_map(fn($tarea) => ($tarea["hecha"] ? "[x] " : "[ ] ") . $tarea["titulo"], array_values($this->tareas));
    }
}

function ejecutar(GestorTareas $gestor, string $opcion): void {
    if ($opcion === "1") {
        $id = $gestor->agregar(trim((string) fgets(STDIN)));
        echo "Tarea $id agregada\n";
    } elseif ($opcion === "2") {
        foreach ($gestor->listar() as $linea) {
            echo $linea, "\n";
        }
        echo "Pendientes: " . $gestor->pendientes() . "\n";
    } elseif ($opcion === "3") {
        $ok = $gestor->completar((int) trim((string) fgets(STDIN)));
        echo $ok ? "Completada\n" : "No existe esa tarea\n";
    }
}

$gestor = new GestorTareas();
while (($linea = fgets(STDIN)) !== false) {
    $opcion = trim($linea);
    if ($opcion === "0") {
        break;
    }
    ejecutar($gestor, $opcion);
}
'''),
        predict=dict(
            code=r'''<?php
$tareas = [["t" => "A", "h" => false], ["t" => "B", "h" => false]];
$c = $tareas;
$c[0]["h"] = true;
$p1 = array_filter($tareas, fn($x) => !$x["h"]);
$p2 = array_filter($c, fn($x) => !$x["h"]);
echo count($p1), "\n", count($p2), "\n";
$n = [1, 2, 3];
foreach ($n as &$x) {}
foreach ($n as $x) {}
echo implode(",", $n);
''',
            options=["1\n1\n1,2,3", "2\n1\n1,2,2", "2\n2\n1,2,3", "1\n2\n1,2,2"],
            correct=1,
            why="La copia `$c` es independiente: completar en ella no afecta a las pendientes de `$tareas`. Y el `&$x` que sobrevive al primer `foreach` es la trampa: el segundo pisa el último elemento."),
        sabotage=dict(
            code=r'''<?php
class GestorTareas {
    private array $tareas = [];

    public function agregar(string $titulo): int {
        $id = count($this->tareas);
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
        return count($this->tareas);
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
        $ok = $gestor->completar((int) trim((string) fgets(STDIN)) + 1);
        echo $ok ? "Completada\n" : "No existe esa tarea\n";
    }
}
''',
            story="Los ids empiezan en 0, pendientes() cuenta también las hechas y el menú completa siempre la tarea siguiente a la que pediste.",
            bugs=3),
        hints=[
            "Una clase que guarda tareas con su estado y un menú aparte que solo habla con ella.",
            "El id es la posición natural de la tarea (empieza en 1); `completar` debe comprobar que exista. El menú lee una opción y, según ella, una línea más.",
            "El bucle del menú termina cuando `fgets` devuelve `false` o llega el `0`. Para contar pendientes, filtra con la negación del estado de cada tarea.",
        ]),
}
