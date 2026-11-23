# -*- coding: utf-8 -*-
# Fuente única del curso de Python. Cada lección: teoría, código de ejemplo, ejercicio, solución y quiz.
# `stdin` alimenta a input() (solo para generar la salida de ejemplo). Las salidas se generan con
#   python tools/generar_salidas.py python
# Las lecciones están repartidas en lessons.py (semanas 1-3), lessons_b.py (4-5), lessons_c.py (6-7) y lessons_d.py (8).

WEEKS = [
    (1, "Primeros pasos", "Tu primer programa, variables, tipos y entrada de datos con input()."),
    (2, "Control de flujo", "Tomar decisiones y repetir tareas con if, for y while."),
    (3, "Funciones y listas", "Dividir el código en funciones reutilizables y guardar muchos datos en listas."),
    (4, "Texto y comprensiones", "Dominar strings, f-strings y las comprensiones de listas."),
    (5, "Diccionarios, sets y JSON", "Estructuras clave-valor y JSON, el idioma en que hablan frontend y backend."),
    (6, "Clases", "Clases, encapsulamiento, herencia y polimorfismo."),
    (7, "Errores y archivos", "Manejar excepciones y leer y escribir archivos con with."),
    (8, "Biblioteca estándar y proyecto", "datetime, collections, decoradores, tu primer backend simulado y un proyecto final."),
]

LESSONS = []


def L(**kw):
    LESSONS.append(kw)


# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Hola, mundo",
  ideas=[
    "Python es uno de los lenguajes más usados en backend, datos e inteligencia artificial. Su sintaxis se lee casi como inglés, por eso es ideal para empezar.",
    "`print(...)` imprime en la terminal. Si le pasas varios valores separados por comas, los muestra separados por un espacio.",
    "Los textos (strings) van entre comillas dobles `\"...\"` o simples `'...'`. Los números se escriben tal cual.",
    "No hay `;` ni llaves: cada instrucción va en su propia línea, y los comentarios empiezan con `#`.",
    "Python es **interpretado**: no hay paso de compilación; el intérprete lee tu archivo `main.py` y lo ejecuta línea por línea.",
    "Para que tu programa **pregunte** algo usa `nombre = input(\"¿Cómo te llamas? \")`: guarda lo que escriba la persona. Un texto sabe cuántos caracteres tiene con `len(nombre)`. Lo verás a fondo en la lección 1.3.",
    "Ojo: `input(\"texto\")` también **imprime** ese texto en la salida. Cuando una misión compara la salida exacta, lee con `input()` sin texto.",
  ],
  code=r'''print("¡Hola, mundo!")
print("Estoy aprendiendo", "Python.")
print(2 + 3)
print("2 + 3 =", 2 + 3)

visitante = input("¿Cómo te llamas? ")
print("Mucho gusto,", visitante, "-", len(visitante), "letras")
''',
  stdin="Ana\n",
  exercise="Credencial de agente secreto. Pide con `input` el nombre del agente y su meta (el nombre primero). Imprime exactamente cuatro líneas: `Hola, <nombre>`, `Meta: <meta>`, `<nombre> -> <meta>` (pasa tres valores separados por comas al mismo `print`) y `Letras en tu nombre: <cantidad>`. Lee con `input()` **sin texto** (si imprimes la pregunta, se mezcla con la salida exacta que se compara). Se prueba con varios agentes.",
  solution=r'''nombre = input()
meta = input()
print("Hola, " + nombre)
print(f"Meta: {meta}")
print(nombre, "->", meta)
print("Letras en tu nombre:", len(nombre))
''',
  solution_stdin="Ana\nconstruir un juego\n",
  quiz=[
    ("¿Qué hace `print(\"Hola\")`?",
     ["Muestra una ventana emergente", "Imprime Hola en la terminal", "Guarda Hola en un archivo", "Crea una variable llamada Hola"], 1,
     "`print` escribe en la salida estándar: la terminal o el panel de salida de este programa."),
    ("¿Qué imprime `print(\"Hola\", \"mundo\")`?",
     ["Holamundo", "Hola,mundo", "Hola mundo", "Un error"], 2,
     "Con varios valores separados por comas, `print` los une con un espacio."),
    ("¿Qué pasa al ejecutar `print(\"Hola)`?",
     ["Imprime Hola)", "SyntaxError: la comilla nunca se cierra", "Imprime una línea vacía", "Imprime None"], 1,
     "La comilla de apertura nunca se cierra, así que Python ni siquiera empieza a ejecutar: `SyntaxError`."),
  ])

L(week=1, id="1.2", title="Variables y tipos de datos",
  ideas=[
    "En Python una variable se crea al asignarla con `=`: no hay `let` ni `const`. Por convención los nombres van en `snake_case` (minúsculas con guion bajo).",
    "Tipos básicos: `int` (enteros), `float` (decimales), `str` (texto), `bool` (`True` o `False`) y `None` (ausencia de valor, escrito con mayúscula).",
    "`type(valor)` te dice el tipo: `type(42)` da `int`. Python no tiene constantes de verdad; si algo no debe cambiar, se escribe en MAYÚSCULAS como aviso.",
    "Las **f-strings** llevan una `f` antes de la comilla y `{expresión}` para meter valores dentro del texto: `f\"Hola {nombre}\"`.",
    "Aparte de suma, resta y multiplicación: `/` siempre da decimal (`7 / 2` es `3.5`), `//` es la división entera, `%` el residuo y la potencia usa dos asteriscos (mira el ejemplo).",
    "Para leer números del teclado: `float(input())` da un decimal e `int(input())` un entero. En la lección 1.3 lo verás a fondo.",
  ],
  code=r'''nombre = "Ana"
edad = 25
altura = 1.75
es_estudiante = True
mascota = None          # sin valor

print(f"{nombre} tiene {edad} años y mide {altura} m")
edad = edad + 1
print("El próximo año tendrá", edad)
print(type(nombre), type(edad), type(es_estudiante), type(mascota))
print("7 / 2 =", 7 / 2)
print("7 // 2 =", 7 // 2)
print("7 % 2 =", 7 % 2)
print("2 ** 10 =", 2 ** 10)
print("0.1 + 0.2 =", 0.1 + 0.2)
''',
  exercise="Factura con IVA. Lee con `input()` el precio de un producto y la cantidad que compras (el precio primero; convierte el precio con `float` y la cantidad con `int`). El IVA es del 15 % del subtotal. Imprime exactamente cuatro líneas: `Subtotal: <precio × cantidad>`, `IVA: <15 % del subtotal>`, `Total: <subtotal + IVA>` y `Cada unidad cuesta: <total ÷ cantidad>`. Lee con `input()` sin texto. Imprime los números tal como los muestra `print`, sin redondear.",
  solution=r'''precio = float(input())
cantidad = int(input())
tasa_iva = 0.15

subtotal = precio * cantidad
iva = subtotal * tasa_iva
total = subtotal + iva

print("Subtotal:", subtotal)
print("IVA:", iva)
print("Total:", total)
print("Cada unidad cuesta:", total / cantidad)
''',
  solution_stdin="12.5\n4\n",
  quiz=[
    ("¿Cuánto vale `7 // 2` en Python?",
     ["3.5", "3", "4", "Un error"], 1,
     "`//` es la división entera: descarta la parte decimal. `7 / 2` sí da `3.5`."),
    ("¿Qué tipo tiene el valor `None`?",
     ["Es un número cero", "Es un texto vacío", "Es el valor que representa ausencia de dato", "No existe en Python"], 2,
     "`None` es el valor especial para decir 'aquí no hay nada'. Su tipo es `NoneType`."),
    ("¿Qué imprime `print(10 / 5)`?",
     ["2", "2.0", "2.5", "Un error"], 1,
     "`/` siempre devuelve un decimal, aunque la división sea exacta: `2.0`. Para obtener `2` se usa `//`."),
  ])

L(week=1, id="1.3", title="Entrada de datos con input()",
  ideas=[
    "`input(\"pregunta\")` muestra la pregunta, espera que escribas una línea y la devuelve **siempre como texto** (`str`).",
    "Para operar con números convierte el texto: `int(\"25\")` da `25` y `float(\"1.75\")` da `1.75`.",
    "Si conviertes un texto que no es número (`int(\"abc\")`) Python lanza un `ValueError`. Más adelante aprenderás a atraparlo.",
    "Aquí, lo que escribas en el cuadro de entrada se lee con `input()` en orden, una línea por llamada.",
    "Sumar textos los pega: `\"2\" + \"3\"` da `\"23\"`. Por eso convertir a número es el primer paso con cualquier dato de entrada.",
  ],
  code=r'''nombre = input("¿Cómo te llamas? ")
edad = int(input("¿Cuántos años tienes? "))
print(f"Hola, {nombre}.")
print(f"El año que viene tendrás {edad + 1}.")
print("Tu edad como texto repetida 2 veces:", str(edad) * 2)
''',
  stdin="Ana\n20\n",
  exercise="Lee una temperatura en grados Celsius con `input()` y muéstrala en Fahrenheit (`C × 9 / 5 + 32`) y en Kelvin (`C + 273.15`). Imprime una sola línea con este formato exacto: `<C>°C = <F>°F = <K> K`, por ejemplo `100.0°C = 212.0°F = 373.15 K`. Lee con `input()` sin texto y conviértelo con `float`; ojo con los negativos.",
  solution=r'''celsius = float(input())
fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
print(f"{celsius}°C = {fahrenheit}°F = {kelvin} K")
''',
  solution_stdin="100\n",
  quiz=[
    ("¿Qué tipo devuelve `input()`?",
     ["int", "float", "str", "Depende de lo que escribas"], 2,
     "Siempre `str`, aunque escribas un número. Hay que convertirlo con `int()` o `float()`."),
    ("¿Qué da `\"2\" + \"3\"`?",
     ["5", "\"23\"", "\"5\"", "Un error"], 1,
     "Con textos, `+` concatena (pega). Para sumar números hay que convertirlos primero."),
    ("¿Qué pasa con `int(input())` si la persona escribe `3.5`?",
     ["Devuelve 3", "Devuelve 4", "Lanza ValueError", "Devuelve 3.5"], 2,
     "`int(\"3.5\")` falla porque el texto no es un entero. Si esperas decimales, convierte con `float`."),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="Condicionales: if, elif y else",
  ideas=[
    "`if condición:` ejecuta el bloque sangrado solo si la condición es verdadera. En Python la **indentación** (4 espacios) define el bloque: es obligatoria.",
    "`elif` encadena condiciones alternativas y `else` atrapa todo lo demás. Se evalúan de arriba abajo y entra solo la primera que se cumple.",
    "Comparas con `==`, `!=`, `<`, `>`, `<=`, `>=` y combinas con `and`, `or` y `not`. Puedes encadenar: `0 <= nota <= 10`.",
    "`in` pregunta si algo está dentro de otra cosa: `\"a\" in \"casa\"` es `True`. Valen como falsos: `0`, `\"\"`, `[]`, `None` y `False`.",
    "Existe una forma corta de una línea: `\"mayor\" if edad >= 18 else \"menor\"`.",
  ],
  code=r'''nota = 7.5

if nota >= 9:
    print("Excelente")
elif nota >= 6:
    print("Aprobado")
else:
    print("Reprobado")

edad = 20
print("Puede votar" if edad >= 18 else "Aún no puede votar")
print("Rango válido:", 0 <= nota <= 10)
print("¿Tiene 'a'?", "a" in "casa")
''',
  exercise="Lee un mes (1 a 12) y un año, en ese orden, y di cuántos días tiene ese mes. Febrero tiene 29 días en año bisiesto (divisible entre 4, salvo los divisibles entre 100 que no lo sean entre 400) y 28 si no; abril, junio, septiembre y noviembre tienen 30; los demás, 31. Imprime exactamente `Días: <n>`; si el mes no está entre 1 y 12, imprime `Mes inválido`. Lee con `input()` sin texto.",
  solution=r'''mes = int(input())
anio = int(input())

if mes < 1 or mes > 12:
    print("Mes inválido")
elif mes == 2:
    if anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0):
        print("Días: 29")
    else:
        print("Días: 28")
elif mes in (4, 6, 9, 11):
    print("Días: 30")
else:
    print("Días: 31")
''',
  solution_stdin="2\n2024\n",
  quiz=[
    ("¿Qué delimita el bloque de un `if` en Python?",
     ["Las llaves { }", "La indentación", "Un punto y coma", "La palabra `end`"], 1,
     "Python usa la sangría. Después de los dos puntos, todo lo que esté sangrado pertenece al bloque."),
    ("¿Cuál de estos valores cuenta como falso en un `if`?",
     ["\"0\"", "[0]", "0", "\" \""], 2,
     "El número `0` es falso. Los textos y listas no vacíos (aunque contengan ceros o espacios) son verdaderos."),
    ("Con `x = 5`, ¿qué imprime un `if x > 3: print(\"A\")` seguido de `elif x > 1: print(\"B\")`?",
     ["Solo A", "A y B", "Solo B", "No imprime nada"], 0,
     "Con `elif` entra únicamente la primera condición cierta. Si fueran dos `if` independientes, imprimiría A y B."),
  ])

L(week=2, id="2.2", title="Bucles: for y while",
  ideas=[
    "`for x in secuencia:` recorre una secuencia elemento por elemento. `range(n)` genera `0, 1, ..., n-1`; `range(1, 6)` genera de 1 a 5.",
    "`while condición:` repite mientras la condición sea verdadera. Si nunca se vuelve falsa, tienes un bucle infinito.",
    "`break` sale del bucle y `continue` salta a la siguiente vuelta. `enumerate(lista)` te da el índice y el valor a la vez.",
    "El residuo `%` sirve para saber si un número es múltiplo de otro: `n % 3 == 0` significa 'n es múltiplo de 3'.",
    "Los bucles `for` pueden llevar un `else` que corre solo si no hubo `break`. Es raro, pero útil para búsquedas.",
  ],
  code=r'''for i in range(1, 4):
    print("Vuelta", i)

contador = 3
while contador > 0:
    print("Cuenta regresiva:", contador)
    contador -= 1

for i, fruta in enumerate(["pera", "uva", "kiwi"]):
    print(i, fruta)

for n in range(1, 10):
    if n % 2 == 0:
        continue
    if n > 7:
        break
    print("impar:", n)
''',
  exercise="Lee un entero `n` e imprime los números del 1 al `n`, uno por línea, pero: si el número es múltiplo de 3 imprime `Fizz`, si lo es de 5 imprime `Buzz` y si lo es de ambos imprime `FizzBuzz`. Al final imprime una última línea `Fizz: <a>, Buzz: <b>, FizzBuzz: <c>` con cuántas veces salió cada palabra. Lee con `input()` sin texto. Con `n = 0` solo se imprime esa última línea.",
  solution=r'''n = int(input())
fizz = buzz = fizzbuzz = 0

for i in range(1, n + 1):
    if i % 15 == 0:
        print("FizzBuzz")
        fizzbuzz += 1
    elif i % 3 == 0:
        print("Fizz")
        fizz += 1
    elif i % 5 == 0:
        print("Buzz")
        buzz += 1
    else:
        print(i)

print(f"Fizz: {fizz}, Buzz: {buzz}, FizzBuzz: {fizzbuzz}")
''',
  solution_stdin="15\n",
  quiz=[
    ("¿Qué números genera `range(1, 4)`?",
     ["1, 2, 3, 4", "0, 1, 2, 3", "1, 2, 3", "2, 3"], 2,
     "`range(inicio, fin)` incluye el inicio y excluye el fin."),
    ("¿Qué hace `continue` dentro de un bucle?",
     ["Termina el bucle", "Salta a la siguiente vuelta", "Reinicia el programa", "No hace nada"], 1,
     "`continue` se salta el resto de la vuelta actual y sigue con la siguiente. `break` es el que termina el bucle."),
    ("¿Qué imprime `for i in range(3): pass` seguido de `print(i)`?",
     ["0", "2", "3", "Un error: i ya no existe"], 1,
     "La variable del bucle sigue viva al terminar y conserva su último valor: `2`."),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="Funciones",
  ideas=[
    "Una función se define con `def nombre(parametros):` y su cuerpo va sangrado. `return` devuelve un valor; sin `return` la función devuelve `None`.",
    "Los parámetros pueden tener valor por defecto (`def saludar(nombre, saludo=\"Hola\")`) y puedes llamarlos por nombre: `saludar(saludo=\"Buenas\", nombre=\"Ana\")`.",
    "Las variables creadas dentro de una función son **locales**: no existen fuera de ella.",
    "Al final de tus archivos pon el código que ejecuta el programa dentro de `if __name__ == \"__main__\":`. Así el bloque corre cuando ejecutas el archivo, pero no cuando otro programa o una prueba lo importa.",
    "Esa costumbre separa lo reutilizable (las funciones) de lo interactivo (`input`, `print`). En el curso la usarás siempre que una misión lea datos.",
  ],
  code=r'''def saludar(nombre, saludo="Hola"):
    return f"{saludo}, {nombre}"


def es_par(n):
    return n % 2 == 0


def main():
    print(saludar("Ana"))
    print(saludar("Luis", saludo="Buenas"))
    print("¿4 es par?", es_par(4))
    print("¿7 es par?", es_par(7))


if __name__ == "__main__":
    main()
''',
  exercise="Escribe la función `es_primo(n)` que devuelva `True` si `n` es primo y `False` si no (el 0, el 1 y los negativos no lo son). Después, dentro de `if __name__ == \"__main__\":`, imprime los primos del 1 al 30, uno por línea.",
  solution=r'''def es_primo(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


if __name__ == "__main__":
    for numero in range(1, 31):
        if es_primo(numero):
            print(numero)
''',
  quiz=[
    ("¿Qué devuelve una función que no tiene `return`?",
     ["0", "Un texto vacío", "None", "Da error"], 2,
     "Sin `return` explícito, Python devuelve `None`."),
    ("¿Para qué sirve `if __name__ == \"__main__\":`?",
     ["Para que el código dentro corra solo al ejecutar el archivo directamente", "Para declarar la función principal obligatoria", "Para importar módulos", "Para evitar errores de sintaxis"], 0,
     "Cuando el archivo se importa, `__name__` vale otra cosa y ese bloque no se ejecuta."),
    ("¿Qué imprime `def f(x, lista=[]): lista.append(x); return lista` y luego `f(1); print(f(2))`?",
     ["[2]", "[1, 2]", "[1]", "Un error"], 1,
     "El valor por defecto se crea una sola vez y se comparte entre llamadas: la segunda ve el 1 de la primera. Usa `None` como valor por defecto."),
  ])

L(week=3, id="3.2", title="Listas y tuplas",
  ideas=[
    "Una lista guarda varios valores en orden: `[10, 20, 30]`. Se accede por índice desde 0 y los índices negativos cuentan desde el final: `lista[-1]` es el último.",
    "Métodos clave: `append(x)` añade al final, `insert(i, x)` en una posición, `pop()` quita y devuelve el último, `remove(x)` borra un valor, `sort()` ordena en el lugar.",
    "El **slicing** corta listas y textos: `lista[1:3]` toma los elementos 1 y 2; `lista[::-1]` da la lista al revés (sin modificar la original).",
    "Una **tupla** `(1, 2)` es como una lista que no se puede modificar. Es lo que obtienes cuando una función devuelve varios valores: `return a, b`.",
    "Funciones útiles: `len`, `sum`, `min`, `max`, `sorted`. Ojo: `b = a` no copia la lista, solo crea otro nombre para la misma; copia con `a.copy()` o `a[:]`.",
  ],
  code=r'''numeros = [5, 3, 8, 1]
numeros.append(10)
print(numeros, "tiene", len(numeros), "elementos")
print("Primero:", numeros[0], "Último:", numeros[-1])
print("Cortes:", numeros[1:3], numeros[::-1])
print("sorted:", sorted(numeros), "original:", numeros)
print("suma:", sum(numeros), "mayor:", max(numeros))


def extremos(lista):
    return min(lista), max(lista)


menor, mayor = extremos(numeros)
print("menor =", menor, "mayor =", mayor)
''',
  exercise="Escribe tres funciones: `mayor_menor(lista)` que devuelva una tupla `(mayor, menor)`; `promedio(lista)` que devuelva el promedio; e `invertir(lista)` que devuelva una lista nueva al revés **sin modificar** la original.",
  solution=r'''def mayor_menor(lista):
    return max(lista), min(lista)


def promedio(lista):
    return sum(lista) / len(lista)


def invertir(lista):
    return lista[::-1]


if __name__ == "__main__":
    datos = [4, 9, 2, 7]
    print(mayor_menor(datos))
    print(promedio(datos))
    print(invertir(datos), datos)
''',
  quiz=[
    ("¿Qué devuelve `[1, 2, 3, 4][1:3]`?",
     ["[1, 2, 3]", "[2, 3]", "[2, 3, 4]", "[1, 2]"], 1,
     "El slice incluye el inicio (índice 1) y excluye el fin (índice 3): quedan los elementos 2 y 3."),
    ("Haces `b = a` con una lista y luego `b.append(1)`. ¿Qué pasa con `a`?",
     ["No cambia", "También recibe el 1, porque son la misma lista", "Da error", "Se vacía"], 1,
     "La asignación no copia: ambos nombres apuntan a la misma lista. Para copiar usa `a.copy()`."),
    ("¿Qué devuelve `[3, 1, 2].sort()`?",
     ["[1, 2, 3]", "[3, 1, 2]", "None", "Un error"], 2,
     "`sort()` ordena en el lugar y devuelve `None`. `sorted(lista)` es la que devuelve una lista nueva."),
  ])

from . import lessons_b, lessons_c, lessons_d  # noqa: E402,F401
