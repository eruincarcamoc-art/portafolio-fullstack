# -*- coding: utf-8 -*-
# Revisión automática básica por lección: (etiqueta, expresión regular, mínimo de coincidencias).
# Se aplica al código del estudiante (el calificador solo quita comentarios al estilo // y /* */). Cada solución de referencia las pasa todas.

PRINT = r"\bprint\s*\("
MAIN = r"""if\s+__name__\s*==\s*["']__main__["']\s*:"""

CHECKS = {
    "1.1": [
        ("Pide el nombre y la meta con `input`", r"\binput\s*\(", 2),
        ("Imprime las 4 líneas con `print`", PRINT, 4),
        ("Cuenta las letras con `len`", r"\blen\s*\(", 1),
    ],
    "1.2": [
        ("Lee el precio y la cantidad con `input`", r"\binput\s*\(", 2),
        ("Convierte el texto a número", r"\b(int|float)\s*\(", 2),
        ("Guarda los datos en variables", r"(?m)^\s*\w+\s*=[^=]", 3),
        ("Usa el IVA del 15 % (0.15)", r"0\.15", 1),
        ("Multiplica (precio × cantidad)", r"\*", 1),
        ("Imprime las 4 líneas de la factura", PRINT, 4),
    ],
    "1.3": [
        ("Lee el dato con `input`", r"\binput\s*\(", 1),
        ("Convierte el texto a número", r"\b(int|float)\s*\(", 1),
        ("Aplica la fórmula C × 9 / 5 + 32", r"(9\s*/\s*5|1\.8)", 1),
        ("Suma 32", r"\+\s*32", 1),
        ("Calcula Kelvin con 273.15", r"273\.15", 1),
    ],
    "2.1": [
        ("Lee el mes y el año con `input`", r"\binput\s*\(", 2),
        ("Usa el residuo `% 4`", r"%\s*4\b", 1),
        ("Usa el residuo `% 100`", r"%\s*100\b", 1),
        ("Usa el residuo `% 400`", r"%\s*400\b", 1),
        ("Usa `if` y `else`", r"\b(if|else)\b", 2),
    ],
    "2.2": [
        ("Lee `n` con `input`", r"\binput\s*\(", 1),
        ("Usa un bucle `for` o `while`", r"\b(for|while)\b", 1),
        ("Usa el residuo `% 3`", r"%\s*3\b", 1),
        ("Usa el residuo `% 5`", r"%\s*5\b", 1),
    ],
    "3.1": [
        ("Define la función `es_primo`", r"\bdef\s+es_primo\s*\(", 1),
        ("Usa `return`", r"\breturn\b", 2),
        ("Usa el bloque `if __name__ == \"__main__\":`", MAIN, 1),
    ],
    "3.2": [
        ("Define `mayor_menor`, `promedio` e `invertir`", r"\bdef\s+(mayor_menor|promedio|invertir)\s*\(", 3),
        ("Usa `return`", r"\breturn\b", 3),
    ],
    "4.1": [
        ("Define `es_palindromo` e `iniciales`", r"\bdef\s+(es_palindromo|iniciales)\s*\(", 2),
        ("Usa métodos de texto", r"\.(lower|upper|isalnum|split|join|replace)\s*\(", 2),
    ],
    "4.2": [
        ("Define `pares`, `cuadrados` y `sumar`", r"\bdef\s+(pares|cuadrados|sumar)\s*\(", 3),
        ("Usa al menos 2 comprensiones `[... for ... in ...]`", r"\[[^\]\n]*\bfor\b[^\]\n]*\bin\b[^\]\n]*\]", 2),
    ],
    "5.1": [
        ("Define `contar_palabras`, `unicos` y `ciudad_de`", r"\bdef\s+(contar_palabras|unicos|ciudad_de)\s*\(", 3),
        ("Trabaja con diccionarios (`.get` o `[...] =`)", r"\.get\s*\(|\]\s*=", 1),
    ],
    "5.2": [
        ("Importa `json`", r"\bimport\s+json\b", 1),
        ("Convierte con `json.loads`", r"\bjson\.loads\s*\(", 1),
        ("Convierte con `json.dumps`", r"\bjson\.dumps\s*\(", 1),
    ],
    "6.1": [
        ("Define `class CuentaBancaria`", r"\bclass\s+CuentaBancaria\b", 1),
        ("Define el constructor `__init__`", r"\bdef\s+__init__\s*\(", 1),
        ("Usa `@property` para `saldo`", r"@property", 1),
        ("Define `__str__`", r"\bdef\s+__str__\s*\(", 1),
    ],
    "6.2": [
        ("Define `Figura`, `Circulo` y `Cuadrado`", r"\bclass\s+(Figura|Circulo|Cuadrado)\b", 3),
        ("Las hijas heredan de `Figura`", r"\bclass\s+(Circulo|Cuadrado)\s*\(\s*Figura\s*\)", 2),
        ("Define `area_total`", r"\bdef\s+area_total\s*\(", 1),
    ],
    "7.1": [
        ("Define `leer_edad` y `edad_segura`", r"\bdef\s+(leer_edad|edad_segura)\s*\(", 2),
        ("Usa `try` y `except`", r"\b(try|except)\b", 2),
        ("Lanza errores con `raise`", r"\braise\b", 1),
    ],
    "7.2": [
        ("Define `guardar_notas`, `leer_notas` y `agregar_nota`", r"\bdef\s+(guardar_notas|leer_notas|agregar_nota)\s*\(", 3),
        ("Abre archivos con `with open`", r"\bwith\s+open\s*\(", 2),
    ],
    "8.1": [
        ("Define `dias_entre`, `dia_semana` y `mas_comunes`", r"\bdef\s+(dias_entre|dia_semana|mas_comunes)\s*\(", 3),
        ("Importa `datetime` y `collections`", r"\b(from|import)\s+(datetime|collections)\b", 2),
    ],
    "8.2": [
        ("Define `crear_api`", r"\bdef\s+crear_api\s*\(", 1),
        ("Responde con códigos de estado", r"\b(200|201|400|404)\b", 3),
    ],
    "8.3": [
        ("Define `class GestorTareas`", r"\bclass\s+GestorTareas\b", 1),
        ("Lee opciones con `input`", r"\binput\s*\(", 1),
        ("Usa el bloque `if __name__ == \"__main__\":`", MAIN, 1),
        ("Atrapa `EOFError`", r"\bEOFError\b", 1),
    ],
}
