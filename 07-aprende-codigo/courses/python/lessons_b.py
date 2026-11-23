# -*- coding: utf-8 -*-
# Semanas 4 y 5 del curso de Python.
from .lessons import L

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="Strings y f-strings",
  ideas=[
    "Un string es una secuencia inmutable de caracteres: se indexa y se corta igual que una lista (`texto[0]`, `texto[-3:]`, `texto[::-1]`), pero no se puede modificar en el lugar; los métodos devuelven un texto nuevo.",
    "Métodos de todos los días: `lower()`, `upper()`, `strip()`, `split(\" \")`, `\" \".join(lista)`, `replace(a, b)`, `startswith(x)`, `find(x)`, `count(x)`.",
    "Las **f-strings** aceptan expresiones y formato: `f\"{precio:.2f}\"` da dos decimales, `f\"{n:05d}\"` rellena con ceros, `f\"{x:>8}\"` alinea a la derecha.",
    "`isalnum()` dice si un carácter es letra o número; `isdigit()` si es dígito. Sirven para limpiar texto antes de compararlo.",
    "Con `\"\"\"...\"\"\"` escribes textos de varias líneas. Para un salto de línea dentro de un texto normal usa `\\n`.",
  ],
  code=r'''frase = "  Aprender Python es divertido  "
limpia = frase.strip()
print(limpia.upper())
print(limpia.split(" "))
print("-".join(["a", "b", "c"]))
print(limpia.replace("divertido", "genial"))
print("¿Empieza con Aprender?", limpia.startswith("Aprender"))
print("Al revés:", limpia[::-1])

precio = 1234.5
print(f"Precio: ${precio:,.2f}")
print(f"Ticket n.º {7:04d}")
print(f"{'Ana':>8}|{'Luis':<8}|")
''',
  exercise="Escribe `es_palindromo(texto)` que devuelva `True` si el texto se lee igual al derecho y al revés, ignorando mayúsculas, espacios y signos (por ejemplo `\"Anita lava la tina\"`). Escribe también `iniciales(nombre)` que convierta `\"ana maria lopez\"` en `\"A.M.L.\"`.",
  solution=r'''def es_palindromo(texto):
    limpio = "".join(c.lower() for c in texto if c.isalnum())
    return limpio == limpio[::-1]


def iniciales(nombre):
    return "".join(p[0].upper() + "." for p in nombre.split())


if __name__ == "__main__":
    print(es_palindromo("Anita lava la tina"))
    print(iniciales("ana maria lopez"))
''',
  quiz=[
    ("¿Qué devuelve `\"hola\"[::-1]`?",
     ["\"hola\"", "\"aloh\"", "\"h\"", "Un error"], 1,
     "El paso `-1` recorre el texto de atrás hacia adelante: `\"aloh\"`."),
    ("¿Qué hace `f\"{3.14159:.2f}\"`?",
     ["Imprime 3.14159", "Imprime 3.14", "Imprime 3", "Da un error"], 1,
     "`.2f` redondea a dos decimales: `3.14`."),
    ("¿Qué pasa con `texto = \"hola\"` y luego `texto[0] = \"H\"`?",
     ["texto queda como \"Hola\"", "TypeError: los strings no se pueden modificar", "IndexError", "SyntaxError"], 1,
     "Los strings son inmutables: para cambiarlos creas uno nuevo, por ejemplo `\"H\" + texto[1:]`."),
  ])

L(week=4, id="4.2", title="Comprensiones de listas",
  ideas=[
    "Una **comprensión** crea una lista en una sola línea: `[expresión for x in secuencia]`. Equivale a un bucle que hace `append`, pero más corto y claro.",
    "Se puede filtrar con `if` al final: `[n for n in numeros if n % 2 == 0]` se queda solo con los pares.",
    "También hay comprensiones de diccionarios `{k: v for ...}` y de sets `{x for ...}`; y las funciones `sum`, `min`, `max`, `any` y `all` aceptan una comprensión directamente.",
    "`sorted(lista, key=funcion)` ordena por un criterio; `lambda x: x[1]` es una función pequeña sin nombre. `zip(a, b)` empareja dos listas elemento por elemento.",
    "Si la comprensión se vuelve difícil de leer, usa un bucle normal. Claridad primero.",
  ],
  code=r'''numeros = [1, 2, 3, 4, 5, 6]
cuadrados = [n * n for n in numeros]
pares = [n for n in numeros if n % 2 == 0]
print("cuadrados:", cuadrados)
print("pares:", pares)
print("suma de cuadrados:", sum(n * n for n in numeros))

palabras = ["kiwi", "manzana", "pera"]
print([p.upper() for p in palabras if len(p) > 4])
print({p: len(p) for p in palabras})
print(sorted(palabras, key=lambda p: len(p)))
print(list(zip(palabras, numeros)))
print("¿alguno > 5?", any(n > 5 for n in numeros))
''',
  exercise="Escribe tres funciones usando comprensiones: `pares(numeros)` (solo los pares), `cuadrados(numeros)` (cada número al cuadrado) y `sumar(numeros)` (la suma de todos; si la lista está vacía, 0).",
  solution=r'''def pares(numeros):
    return [n for n in numeros if n % 2 == 0]


def cuadrados(numeros):
    return [n * n for n in numeros]


def sumar(numeros):
    return sum(n for n in numeros)


if __name__ == "__main__":
    datos = [1, 2, 3, 4, 5]
    print(pares(datos), cuadrados(datos), sumar(datos))
''',
  quiz=[
    ("¿Qué produce `[n + 1 for n in [1, 2, 3]]`?",
     ["[1, 2, 3]", "[2, 3, 4]", "6", "[2, 3]"], 1,
     "Aplica `n + 1` a cada elemento y junta los resultados en una lista nueva."),
    ("¿Qué hace el `if` al final de `[x for x in datos if x > 0]`?",
     ["Cambia los valores", "Filtra: se queda solo con los que cumplen", "Ordena la lista", "Detiene el programa"], 1,
     "Es un filtro: solo entran a la lista nueva los elementos que cumplen la condición."),
    ("¿Qué produce `[x * 2 for x in range(3)]`?",
     ["[0, 2, 4]", "[2, 4, 6]", "[0, 1, 2]", "[0, 2, 4, 6]"], 0,
     "`range(3)` da 0, 1 y 2; al duplicarlos queda `[0, 2, 4]`."),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="Diccionarios y sets",
  ideas=[
    "Un **diccionario** guarda pares clave-valor: `{\"nombre\": \"Ana\", \"edad\": 25}`. Se lee con `d[\"nombre\"]`; si la clave no existe lanza `KeyError`.",
    "`d.get(clave, defecto)` devuelve el valor o el defecto sin fallar. `d[clave] = valor` crea o actualiza, `del d[clave]` borra, `clave in d` pregunta si existe.",
    "Recorre con `d.items()` (clave y valor), `d.keys()` o `d.values()`. Desde Python 3.7 el diccionario conserva el orden de inserción.",
    "Un **set** `{1, 2, 3}` guarda valores únicos sin orden: `set([1, 1, 2])` da `{1, 2}`. Sirve para quitar repetidos y para operar con `&` (intersección) y `|` (unión).",
    "Los diccionarios pueden anidarse (un diccionario dentro de otro): es justo la forma de los datos JSON que manda un backend.",
  ],
  code=r'''usuario = {"nombre": "Ana", "edad": 25, "direccion": {"ciudad": "Quito"}}
print(usuario["nombre"], usuario.get("telefono", "sin teléfono"))
usuario["edad"] += 1
usuario["activo"] = True
for clave, valor in usuario.items():
    print(clave, "->", valor)
print("Ciudad:", usuario["direccion"]["ciudad"])

conteo = {}
for letra in "banana":
    conteo[letra] = conteo.get(letra, 0) + 1
print(conteo)

print(set([3, 1, 3, 2, 1]))
print({1, 2, 3} & {2, 3, 4})
''',
  exercise="Escribe tres funciones: `contar_palabras(texto)` que devuelva un diccionario con cuántas veces aparece cada palabra (en minúsculas); `unicos(lista)` que devuelva la lista sin repetidos **conservando el orden** en que aparecen; y `ciudad_de(usuario)` que devuelva `usuario[\"direccion\"][\"ciudad\"]` o `\"Desconocida\"` si falta la dirección o la ciudad.",
  solution=r'''def contar_palabras(texto):
    conteo = {}
    for palabra in texto.lower().split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def unicos(lista):
    vistos = set()
    resultado = []
    for x in lista:
        if x not in vistos:
            vistos.add(x)
            resultado.append(x)
    return resultado


def ciudad_de(usuario):
    return usuario.get("direccion", {}).get("ciudad", "Desconocida")


if __name__ == "__main__":
    print(contar_palabras("el gato y el perro"))
    print(unicos([3, 1, 3, 2, 1]))
    print(ciudad_de({"nombre": "Ana"}))
''',
  quiz=[
    ("¿Qué pasa con `d[\"x\"]` si la clave no existe?",
     ["Devuelve None", "Devuelve 0", "Lanza KeyError", "Crea la clave"], 2,
     "Leer una clave inexistente lanza `KeyError`. Con `d.get(\"x\")` obtienes `None` (o el valor por defecto)."),
    ("¿Qué da `set([1, 2, 2, 3, 3])`?",
     ["{1, 2, 2, 3, 3}", "{1, 2, 3}", "[1, 2, 3]", "Un error"], 1,
     "Un set no admite repetidos: queda `{1, 2, 3}`."),
    ("¿Qué pasa con `d = {[1, 2]: \"x\"}`?",
     ["Crea la clave [1, 2]", "TypeError: las listas no pueden ser claves", "Crea dos claves, 1 y 2", "KeyError"], 1,
     "Las claves deben ser inmutables (hashables). Usa una tupla: `{(1, 2): \"x\"}`."),
  ])

L(week=5, id="5.2", title="JSON",
  ideas=[
    "**JSON** es el formato de texto con el que casi todas las APIs intercambian datos. Se parece mucho a un diccionario de Python, pero es solo texto.",
    "El módulo `json` viene incluido: `import json`. `json.loads(texto)` convierte texto JSON en diccionarios y listas; `json.dumps(objeto)` hace lo contrario.",
    "Equivalencias: objeto JSON = `dict`, arreglo = `list`, `true`/`false` = `True`/`False`, `null` = `None`. Las claves de JSON siempre van entre comillas dobles.",
    "`json.dumps(obj, indent=2, ensure_ascii=False)` da un texto bonito y conserva las tildes. Si el texto no es JSON válido, `loads` lanza `json.JSONDecodeError`.",
    "Un backend típico recibe JSON, lo convierte con `loads`, trabaja con diccionarios y responde con `dumps`.",
  ],
  code=r'''import json

texto = '{"cliente": "Ana", "activo": true, "tags": ["vip", "nuevo"], "deuda": null}'
datos = json.loads(texto)
print(datos["cliente"], datos["activo"], datos["tags"][0], datos["deuda"])
print(type(datos))

respuesta = {"ok": True, "mensaje": "Guardado", "ids": [1, 2]}
print(json.dumps(respuesta))
print(json.dumps(respuesta, indent=2, ensure_ascii=False))
''',
  exercise="Escribe `resumen_pedido(texto_json)`: recibe un JSON como `{\"cliente\": \"Ana\", \"items\": [{\"nombre\": \"Lápiz\", \"precio\": 2.5, \"cantidad\": 4}]}` y devuelve un diccionario `{\"cliente\": ..., \"unidades\": ..., \"total\": ...}` con el total de unidades y el total de precio × cantidad. Escribe también `pedido_a_json(cliente, total)` que devuelva el texto JSON de `{\"cliente\": cliente, \"total\": total}` con `json.dumps`.",
  solution=r'''import json


def resumen_pedido(texto_json):
    pedido = json.loads(texto_json)
    unidades = sum(item["cantidad"] for item in pedido["items"])
    total = sum(item["precio"] * item["cantidad"] for item in pedido["items"])
    return {"cliente": pedido["cliente"], "unidades": unidades, "total": total}


def pedido_a_json(cliente, total):
    return json.dumps({"cliente": cliente, "total": total}, ensure_ascii=False)


if __name__ == "__main__":
    ejemplo = '{"cliente": "Ana", "items": [{"nombre": "Lápiz", "precio": 2.5, "cantidad": 4}]}'
    print(resumen_pedido(ejemplo))
    print(pedido_a_json("Ana", 10.0))
''',
  quiz=[
    ("¿Qué convierte un texto JSON en un diccionario de Python?",
     ["json.dumps", "json.loads", "json.parse", "str"], 1,
     "`loads` (load string) lee texto y devuelve estructuras de Python; `dumps` hace el camino inverso."),
    ("¿A qué equivale `null` de JSON en Python?",
     ["0", "\"\"", "None", "False"], 2,
     "`null` se convierte en `None`; `true` y `false` se convierten en `True` y `False`."),
    ("¿Qué devuelve `json.dumps(\"é\")` con la configuración por defecto?",
     ["é", "\"é\"", "\"\\u00e9\"", "Un error"], 2,
     "Por defecto escapa los caracteres no ASCII. Con `ensure_ascii=False` conserva las tildes."),
  ])
