# -*- coding: utf-8 -*-
# Revisión automática básica por lección: (etiqueta, expresión regular, mínimo de coincidencias).
# Se aplica al código del estudiante sin comentarios. Cada solución de referencia debe pasarlas todas.

LOG = r"console\.log\s*\("

CHECKS = {
    "1.1": [
        ("Pide el nombre y la meta con `prompt`", r"\bprompt\s*\(", 2),
        ("Cuenta las letras con `length`", r"\.length\b", 1),
        ("Imprime 4 líneas con `console.log`", LOG, 4),
    ],
    "1.2": [
        ("Guarda los datos con `const` o `let`", r"\b(const|let)\s+\w+\s*=", 3),
        ("Lee precio y unidades con `prompt`", r"\bprompt\s*\(", 2),
        ("Convierte el texto a número", r"\b(Number|parseFloat|parseInt)\s*\(|\+\s*prompt", 1),
        ("Usa el IVA del 15 % (0.15)", r"0\.15", 1),
        ("Multiplica (precio × unidades)", r"\*", 1),
        ("Divide para el precio por unidad", r"/", 1),
        ("Imprime 4 líneas", LOG, 4),
    ],
    "1.3": [
        ("Lee el dato con `prompt`", r"\bprompt\s*\(", 1),
        ("Convierte el texto a número", r"\b(Number|parseFloat|parseInt)\s*\(|\+\s*prompt", 1),
        ("Aplica la fórmula C × 9 / 5 + 32", r"(9\s*/\s*5|1\.8)", 1),
        ("Suma 32", r"\+\s*32", 1),
        ("Calcula Kelvin con 273.15", r"273\.15", 1),
    ],
    "2.1": [
        ("Define `function diasDelMes`", r"function\s+diasDelMes\b|diasDelMes\s*=", 1),
        ("Usa el residuo `% 4`", r"%\s*4\b", 1),
        ("Usa el residuo `% 100`", r"%\s*100\b", 1),
        ("Usa el residuo `% 400`", r"%\s*400\b", 1),
        ("Combina condiciones con `&&` o `||`", r"(&&|\|\|)", 1),
        ("Decide con `switch` o `if`", r"\b(switch|if)\s*\(", 1),
        ("Compara con `===` o `!==`", r"(===|!==|\bcase\b)", 1),
    ],
    "2.2": [
        ("Lee `n` con `prompt`", r"\bprompt\s*\(", 1),
        ("Usa un bucle `for` o `while`", r"\b(for|while)\s*\(", 1),
        ("Comprueba múltiplos de 3 y de 5", r"%\s*3[\s\S]*%\s*5|%\s*5[\s\S]*%\s*3|%\s*15", 1),
        ("Imprime `Fizz`", r"[\"'`]Fizz[\"'`]", 1),
        ("Imprime `Buzz`", r"[\"'`]Buzz[\"'`]", 1),
        ("Imprime `FizzBuzz`", r"[\"'`]FizzBuzz[\"'`]", 1),
        ("Lleva contadores (`++` o `+= 1`)", r"\+\+|\+=\s*1", 3),
    ],
    "3.1": [
        ("Declara el arreglo con `[ ]`", r"\b(const|let)\s+\w+\s*=\s*\[", 1),
        ("Agrega las notas con `push`", r"\.push\s*\(", 1),
        ("Lee con `prompt`", r"\bprompt\s*\(", 2),
        ("Usa `length`", r"\.length\b", 1),
        ("Recorre con un bucle", r"\bfor\s*\(", 2),
        ("Compara valores con `<` o `>`", r"[<>]", 2),
        ("Calcula sin `Math.min` ni `Math.max`", r"^(?![\s\S]*Math\.(min|max))", 1),
    ],
    "3.2": [
        ("Define la función `esPrimo`", r"function\s+esPrimo\b|esPrimo\s*=", 1),
        ("Define la función `factorizar`", r"function\s+factorizar\b|factorizar\s*=", 1),
        ("Usa `return`", r"\breturn\b", 3),
        ("Usa el residuo `%`", r"%", 1),
        ("Recorre con un bucle", r"\b(for|while)\s*\(", 2),
    ],
    "4.1": [
        ("Ignora mayúsculas con `toLowerCase` o `toUpperCase`", r"\.to(Lower|Upper)Case\s*\(", 2),
        ("Limpia el texto con `replace`, `replaceAll` o `filter`", r"\.(replaceAll|replace|filter)\s*\(", 1),
        ("Invierte el texto (`reverse` o un bucle)", r"\.reverse\s*\(|\bfor\s*\(", 1),
        ("Separa las palabras con `split`", r"\.split\s*\(", 2),
    ],
    "4.2": [
        ("Usa `filter`", r"\.filter\s*\(", 1),
        ("Usa `map`", r"\.map\s*\(", 1),
        ("Usa `reduce`", r"\.reduce\s*\(", 1),
        ("Usa funciones flecha `=>`", r"=>", 4),
    ],
    "5.1": [
        ("Devuelve un objeto literal", r"return\s*\{|=>\s*\(\s*\{", 1),
        ("Copia el objeto con spread `...`", r"\.\.\.", 1),
        ("Usa `this` en el método", r"\bthis\.", 1),
        ("Recorre las propiedades (`Object.entries`, `keys` o `for...in`)", r"Object\.(entries|keys)\s*\(|\bfor\s*\(\s*(const|let)\s+\w+\s+in\b", 1),
    ],
    "5.2": [
        ("Convierte el texto con `JSON.parse`", r"JSON\.parse\s*\(", 1),
        ("Recorre los items (`reduce`, `for` o `forEach`)", r"\.reduce\s*\(|\bfor\s*\(|\.forEach\s*\(", 1),
        ("Maneja el descuento opcional (`??`, `||` o `if`)", r"\?\?|\|\||\bif\s*\(", 1),
    ],
    "6.1": [
        ("Define `class CuentaBancaria`", r"\bclass\s+CuentaBancaria\b", 1),
        ("Tiene `constructor`", r"\bconstructor\s*\(", 1),
        ("Usa campos privados con `#`", r"#\w+", 4),
        ("Tiene un getter `get saldo()`", r"\bget\s+saldo\s*\(", 1),
        ("Tiene un getter `get movimientos()`", r"\bget\s+movimientos\s*\(", 1),
        ("Define `transferir`", r"\btransferir\s*\(", 1),
    ],
    "6.2": [
        ("Las figuras heredan con `extends Figura`", r"extends\s+Figura\b", 3),
        ("Llama a `super(...)` en los constructores", r"\bsuper\s*\(", 3),
        ("Define `area()` en cada clase", r"\barea\s*\(\s*\)\s*\{", 4),
    ],
    "7.1": [
        ("Lanza errores con `throw new Error`", r"throw\s+new\s+Error\s*\(", 2),
        ("Usa `try`", r"\btry\s*\{", 2),
        ("Usa `catch`", r"\bcatch\b", 2),
    ],
    "7.2": [
        ("Crea una promesa con `new Promise`", r"new\s+Promise\s*\(", 1),
        ("Usa `setTimeout`", r"\bsetTimeout\s*\(", 1),
        ("Declara funciones `async`", r"\basync\b", 3),
        ("Espera con `await`", r"\bawait\b", 2),
        ("Atrapa el error con `try/catch`", r"\btry\s*\{[\s\S]*\bcatch\b", 1),
        ("Consulta en paralelo con `Promise.all`", r"Promise\.all\s*\(", 1),
    ],
    "8.1": [
        ("Usa `new Map`", r"new\s+Map\s*\(", 1),
        ("Usa `new Set`", r"new\s+Set\s*\(", 1),
        ("Usa encadenamiento opcional `?.`", r"\?\.", 1),
        ("Usa `??`", r"\?\?", 1),
    ],
    "8.2": [
        ("Define `crearServidor`", r"function\s+crearServidor\b|crearServidor\s*=", 1),
        ("Devuelve una función (closure)", r"return\s+(function|\(|\w+\s*=>|async)", 1),
        ("Responde 201 al crear", r"\b201\b", 1),
        ("Responde 400 si los datos son inválidos", r"\b400\b", 1),
        ("Responde 404 si no existe", r"\b404\b", 1),
        ("Atiende `DELETE`", r"[\"'`]DELETE[\"'`]", 1),
    ],
    "8.3": [
        ("Define `class GestorTareas`", r"\bclass\s+GestorTareas\b", 1),
        ("El menú usa un bucle `while`", r"\bwhile\s*\(", 1),
        ("Lee opciones con `prompt`", r"\bprompt\s*\(", 2),
        ("Decide con `switch` o `if`", r"\b(switch|if)\s*\(", 1),
        ("Termina si `prompt` devuelve `null`", r"\bnull\b", 1),
        ("Define `eliminar`", r"\beliminar\s*\(", 1),
    ],
    "D3": [
        ("Fusiona sin usar `sort`", r"^(?![\s\S]*\.sort\s*\()", 1),
    ],
    "D6": [
        ("Define `class Inventario`", r"\bclass\s+Inventario\b", 1),
        ("`MochilaMagica` hereda con `extends Inventario`", r"extends\s+Inventario\b", 1),
        ("Protege los datos con un campo privado `#`", r"#\w+", 2),
    ],
}
