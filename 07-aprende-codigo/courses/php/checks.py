# -*- coding: utf-8 -*-
# Revisión automática básica por lección: (etiqueta, expresión regular, mínimo de coincidencias).
# Se aplica al código del estudiante sin comentarios. Cada solución de referencia debe pasarlas todas.

FGETS = r"\bfgets\s*\(\s*STDIN"

CHECKS = {
    "1.1": [
        ("Imprime al menos 4 líneas con `echo`", r"\b(echo|print)\b", 4),
        ("Lee el nombre y la meta con `fgets(STDIN)`", FGETS, 2),
        ("Cuenta las letras con `strlen`", r"\bstrlen\s*\(", 1),
    ],
    "1.2": [
        ("Guarda los datos en variables `$`", r"\$\w+\s*=", 4),
        ("Usa el IVA del 15 % (0.15)", r"0\.15|15\s*/\s*100", 1),
        ("Multiplica (precio por unidades)", r"\*", 1),
        ("Lee precio y unidades con `fgets(STDIN)`", FGETS, 2),
        ("Imprime las 4 líneas", r"\becho\b|\bprint\b", 4),
        ("Divide para el precio por unidad", r"/", 1),
    ],
    "1.3": [
        ("Lee el dato con `fgets(STDIN)` o `readline`", r"\b(fgets\s*\(\s*STDIN|readline\s*\()", 1),
        ("Convierte el texto a número", r"\((int|float|double)\)|\b(floatval|intval)\s*\(|\+\s*trim", 1),
        ("Aplica la fórmula C × 9 / 5 + 32", r"(9\s*/\s*5|1\.8)", 1),
        ("Suma 32", r"\+\s*32", 1),
        ("Suma 273.15 para Kelvin", r"273\.15", 1),
    ],
    "2.1": [
        ("Define la función `diasDelMes`", r"function\s+diasDelMes\b", 1),
        ("Usa el residuo `% 4`", r"%\s*4\b", 1),
        ("Usa el residuo `% 100`", r"%\s*100\b", 1),
        ("Usa el residuo `% 400`", r"%\s*400\b", 1),
        ("Decide con `match`, `switch` o `if`", r"\b(match|switch|if)\s*[\(\{]", 1),
    ],
    "2.2": [
        ("Usa un bucle `for` o `while`", r"\b(for|while)\s*\(", 1),
        ("Comprueba múltiplos de 3 y de 5", r"%\s*3[\s\S]*%\s*5|%\s*5[\s\S]*%\s*3|%\s*15", 1),
        ("Imprime `Fizz`", r"[\"']Fizz", 1),
        ("Imprime `Buzz`", r"[\"']Buzz", 1),
        ("Imprime `FizzBuzz`", r"[\"']FizzBuzz", 1),
        ("Cuenta con contadores (`++` o `+= 1`)", r"\+\+|\+=\s*1", 3),
        ("Lee `n` con `fgets(STDIN)`", FGETS, 1),
    ],
    "3.1": [
        ("Declara el array con `[ ]`", r"\$\w+\s*=\s*\[", 1),
        ("Usa `count`", r"\bcount\s*\(", 1),
        ("Recorre con un bucle", r"\b(foreach|for)\s*\(", 1),
        ("Compara valores con `<` o `>`", r"[<>]", 2),
        ("Calcula sin `min()` ni `max()`", r"^(?![\s\S]*\b(min|max)\s*\()", 1),
        ("Lee las notas con `fgets(STDIN)`", FGETS, 1),
    ],
    "3.2": [
        ("Define la función `esPrimo`", r"function\s+esPrimo\b", 1),
        ("Define la función `factorizar`", r"function\s+factorizar\b", 1),
        ("Declara los tipos (`int` y `bool`)", r"int\s+\$\w+[\s\S]*\)\s*:\s*bool", 1),
        ("Usa `return`", r"\breturn\b", 3),
        ("Usa el residuo `%`", r"%", 1),
        ("Recorre con un bucle", r"\b(for|while)\s*\(", 1),
    ],
    "4.1": [
        ("Ignora mayúsculas con `strtolower` o `strtoupper`", r"\b(mb_)?str(to)(lower|upper)\s*\(", 1),
        ("Quita espacios y signos", r"\b(str_replace|preg_replace|explode)\s*\(", 1),
        ("Invierte el texto (`strrev` o un bucle)", r"\bstrrev\s*\(|\bfor\s*\(", 1),
        ("Define `palabraMasLarga`", r"function\s+palabraMasLarga\b", 1),
        ("Mide palabras con `strlen`", r"\bstrlen\s*\(", 1),
    ],
    "4.2": [
        ("Usa `array_filter`", r"\barray_filter\s*\(", 1),
        ("Usa `array_map`", r"\barray_map\s*\(", 1),
        ("Usa `array_reduce`", r"\barray_reduce\s*\(", 1),
        ("Usa `usort`", r"\busort\s*\(", 1),
        ("Usa funciones flecha `fn` o `function`", r"\bfn\s*\(|\bfunction\s*\(", 3),
        ("Define `contarPorInicial`", r"function\s+contarPorInicial\b", 1),
    ],
    "5.1": [
        ("Usa `json_decode`", r"\bjson_decode\s*\(", 1),
        ("Usa `json_encode`", r"\bjson_encode\s*\(", 1),
        ("Define `resumenPedido` y `respuestaOk`", r"function\s+(resumenPedido|respuestaOk)\b", 2),
        ("Aplica el cupón `DESC10`", r"DESC10", 1),
    ],
    "5.2": [
        ("Define la clase `Persona`", r"\bclass\s+Persona\b", 1),
        ("Usa un constructor", r"__construct\s*\(", 1),
        ("Usa `$this->`", r"\$this\s*->", 1),
        ("Tipa las propiedades (`string $nombre`, `int $edad`)", r"string\s+\$nombre[\s\S]*int\s+\$edad", 1),
        ("Define `esMayor` y `cumplirAnios`", r"function\s+(esMayor|cumplirAnios)\b", 2),
    ],
    "6.1": [
        ("Define la clase `CuentaBancaria`", r"\bclass\s+CuentaBancaria\b", 1),
        ("Guarda el saldo como `private`", r"\bprivate\s+(float\s+)?\$saldo", 1),
        ("Usa `readonly` en el titular", r"\breadonly\b", 1),
        ("Define `depositar`, `retirar` y `transferir`", r"function\s+(depositar|retirar|transferir)\b", 3),
    ],
    "6.2": [
        ("Define la interfaz `Figura`", r"\binterface\s+Figura\b", 1),
        ("Usa herencia con `extends`", r"\bextends\b", 3),
        ("Implementa la interfaz con `implements`", r"\bimplements\s+Figura\b", 1),
        ("Declara `abstract class Forma`", r"\babstract\s+class\s+Forma\b", 1),
        ("Define la clase `Rectangulo`", r"\bclass\s+Rectangulo\b", 1),
    ],
    "7.1": [
        ("Lanza excepciones con `throw`", r"\bthrow\b", 2),
        ("Atrapa con `try` y `catch`", r"\btry\b[\s\S]*\bcatch\b", 1),
        ("Define `leerEdad` y `edadSegura`", r"function\s+(leerEdad|edadSegura)\b", 2),
    ],
    "7.2": [
        ("Define el `enum Estado`", r"\benum\s+Estado\b", 1),
        ("Usa `tryFrom`", r"\btryFrom\s*\(", 1),
        ("Usa `readonly`", r"\breadonly\b", 1),
        ("Define la clase `Punto`", r"\bclass\s+Punto\b", 1),
        ("Define `siguiente`", r"function\s+siguiente\b", 1),
    ],
    "8.1": [
        ("Usa `DateTimeImmutable` (o `DateTime`)", r"\bDateTime(Immutable)?\b", 1),
        ("Define las 5 funciones", r"function\s+(formatear|sumarDias|diasEntre|esFinDeSemana|proximoLaboral)\b", 5),
        ("Usa `format`", r"->\s*format\s*\(", 1),
    ],
    "8.2": [
        ("Define `crearServidor`", r"function\s+crearServidor\b", 1),
        ("Devuelve una función anónima (`Closure`)", r"\bfunction\s*\(|\bfn\s*\(", 1),
        ("Usa el código de estado 404", r"\b404\b", 1),
        ("Atiende `DELETE`", r"DELETE", 1),
    ],
    "8.3": [
        ("Define la clase `GestorTareas`", r"\bclass\s+GestorTareas\b", 1),
        ("Define los 4 métodos", r"function\s+(agregar|completar|pendientes|listar)\b", 4),
        ("Lee la entrada con `fgets(STDIN)`", FGETS, 1),
        ("Usa un bucle", r"\b(while|for|foreach)\s*\(", 1),
    ],
    # Desafíos de la semana
    "D3": [("Sin `sort`, `usort` ni `array_merge` (el mago es purista)", r"^(?![\s\S]*\b(sort|usort|asort|array_merge)\s*\()", 1)],
    "D6": [
        ("Define `class Inventario`", r"\bclass\s+Inventario\b", 1),
        ("`MochilaMagica` hereda con `extends`", r"\bclass\s+MochilaMagica\s+extends\s+Inventario\b", 1),
        ("La capacidad es `private`", r"\bprivate\b", 1),
    ],
}
