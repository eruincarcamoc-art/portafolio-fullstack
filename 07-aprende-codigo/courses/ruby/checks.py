# -*- coding: utf-8 -*-
# Revisión automática básica por lección: (etiqueta, expresión regular, mínimo de coincidencias).
# Se aplica al código del estudiante (sus comentarios con # no se quitan). Cada solución de referencia las pasa todas.

PUTS = r"\bputs\b"

CHECKS = {
    "1.1": [
        ("Lee el nombre y la meta con `gets`", r"\bgets\b", 2),
        ("Imprime 4 líneas con `puts`", PUTS, 4),
        ("Cuenta las letras con `length` o `size`", r"\.(length|size)\b", 1),
    ],
    "1.2": [
        ("Lee el precio y las unidades con `gets`", r"\bgets\b", 2),
        ("Convierte el texto a número", r"\.to_[fi]\b|\b(Float|Integer)\s*\(", 2),
        ("Guarda el IVA en la constante `IVA`", r"(?m)^\s*IVA\s*=", 1),
        ("Usa el IVA del 15 % (0.15)", r"0\.15", 1),
        ("Imprime las 4 líneas con `puts`", PUTS, 4),
    ],
    "1.3": [
        ("Lee el dato con `gets`", r"\bgets\b", 1),
        ("Convierte el texto a número", r"\.to_[fi]\b|\b(Float|Integer)\s*\(", 1),
        ("Aplica la fórmula C × 9 / 5 + 32", r"(9\s*/\s*5|1\.8)", 1),
        ("Suma 273.15 para los kelvin", r"273\.15", 1),
    ],
    "2.1": [
        ("Lee el mes y el año con `gets`", r"\bgets\b", 2),
        ("Decide con `if` o `case`", r"\b(if|case)\b", 1),
        ("Aplica la regla del año bisiesto (4, 100 y 400)", r"\b400\b[\s\S]*\b100\b|\b100\b[\s\S]*\b400\b", 1),
    ],
    "2.2": [
        ("Lee `n` con `gets`", r"\bgets\b", 1),
        ("Usa un bucle o iterador", r"\b(each|times|upto|while|until|step|loop|for)\b", 1),
        ("Revisa múltiplos con `%`", r"%\s*(3|5|15)\b", 2),
        ("Imprime con `puts`", PUTS, 2),
    ],
    "3.1": [
        ("Define `resumen`, `pares` y `con_inicio`", r"def\s+(resumen|pares|con_inicio)\b", 3),
        ("Revisa si cada número es par", r"even\?|%\s*2", 1),
    ],
    "3.2": [
        ("Define `contar_palabras` y `mas_frecuente`", r"def\s+(contar_palabras|mas_frecuente)\b", 2),
        ("Usa `split` para separar las palabras", r"\.split\b", 1),
        ("Pasa a minúsculas", r"\.downcase\b", 1),
    ],
    "4.1": [
        ("Define `saludar`, `factorial` y `primo?`", r"def\s+(saludar|factorial|primo\?)", 3),
        ("Usa un argumento con nombre `saludo:`", r"saludo:", 1),
        ("`factorial` tiene caso base", r"\b(return|if|unless)\b", 1),
    ],
    "4.2": [
        ("Define `palindromo?`, `titulo` y `contar_vocales`", r"def\s+(palindromo\?|titulo|contar_vocales)", 3),
        ("Usa `reverse` para el palíndromo", r"\.reverse\b", 1),
    ],
    "5.1": [
        ("Define `repetir`, `crear_multiplicador` y `aplicar`", r"def\s+(repetir|crear_multiplicador|aplicar)\b", 3),
        ("Usa `yield`", r"\byield\b", 1),
        ("Devuelve una lambda o proc", r"->|\blambda\b|\bproc\b|Proc\.new", 1),
    ],
    "5.2": [
        ("Define los cuatro métodos pedidos", r"def\s+(nombres_baratos|total|por_categoria|mas_caro)\b", 4),
        ("Usa métodos de Enumerable", r"\.(map|select|group_by|max_by|sum|sort|reduce|filter)\b", 3),
    ],
    "6.1": [
        ("Define la clase `CuentaBancaria`", r"class\s+CuentaBancaria\b", 1),
        ("Tiene `initialize`", r"def\s+initialize\b", 1),
        ("Usa `attr_reader` o `attr_accessor`", r"\battr_(reader|accessor)\b", 1),
        ("Define `to_s`", r"def\s+to_s\b", 1),
    ],
    "6.2": [
        ("Define el módulo `Presentable`", r"module\s+Presentable\b", 1),
        ("Hereda con `<`", r"class\s+(Perro|Gato)\s*<\s*Animal", 2),
        ("Incluye el módulo", r"\binclude\s+Presentable\b", 1),
    ],
    "7.1": [
        ("Lanza errores con `raise`", r"\braise\b", 2),
        ("Atrapa con `rescue`", r"\brescue\b", 1),
        ("Define `SaldoInsuficiente` como error", r"class\s+SaldoInsuficiente\s*<\s*\w*Error", 1),
    ],
    "7.2": [
        ("Usa `Struct.new`", r"\bStruct\.new\b", 2),
        ("Usa símbolos", r":\w+", 3),
        ("Define `distancia_a`", r"def\s+distancia_a\b", 1),
    ],
    "8.1": [
        ("Carga la librería con `require \"json\"`", r"require\s+['\"]json['\"]", 1),
        ("Usa `JSON.generate` o `to_json`", r"JSON\.generate|\.to_json|pretty_generate", 1),
        ("Usa `JSON.parse`", r"JSON\.parse", 1),
        ("Atrapa `JSON::ParserError`", r"JSON::ParserError", 1),
    ],
    "8.2": [
        ("Define `crear_servidor`", r"def\s+crear_servidor\b", 1),
        ("Devuelve una lambda", r"->|\blambda\b|\bproc\b", 1),
        ("Responde con `status`", r"status:", 3),
        ("Usa los códigos 201, 400 y 404", r"\b(201|400|404)\b", 3),
    ],
    "8.3": [
        ("Define la clase `GestorTareas`", r"class\s+GestorTareas\b", 1),
        ("Tiene los cuatro métodos", r"def\s+(agregar|completar|pendientes|listar)\b", 4),
        ("Lee el menú con `gets`", r"\bgets\b", 1),
    ],
}
