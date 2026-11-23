# -*- coding: utf-8 -*-
"""Pruebas automáticas de cada misión y desafío de C#.

Cada entrada de TESTS[id] puede tener:
  stdout   : casos {stdin, asserts:[(etiqueta, tipo, argumento)]} que ejecutan el programa con esa entrada.
             tipos: regex | lines | min_lines | digit_lines
  harness  : lista de comprobaciones (etiqueta, expresión C#, valor esperado en C#) o textos con una sentencia de
             preparación (por ejemplo "var __c = new Clase();"). Se compilan JUNTO con main.cs en un archivo de prueba que,
             por un [ModuleInitializer], corre antes de Main y termina con Environment.Exit(0): el código suelto y el menú
             del estudiante NO se ejecutan. Por eso lo que se prueba debe vivir en clases. Si la expresión devuelve una
             Task, se espera su resultado. Los valores se comparan con tolerancia 1e-6 y las colecciones elemento a elemento.
             `__fallo(() => ...)` devuelve el mensaje de la excepción lanzada, o "no lanzó error".
  requires : lo que debe definir el código; se muestra si falta.
  strict   : si es True, las "revisiones de estructura" también bloquean la aprobación.
Las etiquetas que empiezan con "🔒 " son pruebas ocultas: el runner no muestra su detalle.
"""
from decimal import Decimal, ROUND_HALF_UP

LOCK = "\U0001F512 "


def H(label, expr, esperado, oculta=True):
    """Prueba de harness; por defecto oculta (🔒)."""
    return ((LOCK if oculta else "") + label, expr, esperado)


def L(label, lineas, oculta=True):
    """Aserción de salida exacta por líneas."""
    return ((LOCK if oculta else "") + label, "lines", lineas)


def bs(x):
    return str(x).lower()


def arr(tipo, xs):
    """Arreglo C# literal: arr('int', [1,2]) -> new[] { 1, 2 }."""
    if not xs:
        return "new %s[0]" % tipo
    if tipo == "string":
        return "new[] { %s }" % ", ".join('"%s"' % x for x in xs)
    return "new[] { %s }" % ", ".join(str(x) for x in xs)


def cs(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"


def f2(x):
    return "%.2f" % x


def d2(x):
    return str(Decimal(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


# ------------------------------------------------------------------ salidas esperadas (semana 1-2)
def credencial(nombre, meta):
    return ["Hola, %s" % nombre, "Meta: %s" % meta, "%s -> %s" % (nombre, meta), "Letras en tu nombre: %d" % len(nombre)]


def tienda(precio, unidades):
    p = Decimal(precio)
    sub = p * unidades
    iva = sub * Decimal("0.15")
    tot = sub + iva
    return ["Subtotal: " + d2(sub), "IVA: " + d2(iva), "Total: " + d2(tot), "Cada unidad cuesta: " + d2(tot / unidades)]


def clima(c):
    c = float(c)
    return ["%s °C = %s °F = %s K" % (f2(c), f2(c * 9 / 5 + 32), f2(c + 273.15))]


def fizz(n):
    sal, a, b, c = [], 0, 0, 0
    for i in range(1, n + 1):
        if i % 15 == 0:
            sal.append("FizzBuzz"); c += 1
        elif i % 3 == 0:
            sal.append("Fizz"); a += 1
        elif i % 5 == 0:
            sal.append("Buzz"); b += 1
        else:
            sal.append(str(i))
    return sal + ["Fizz: %d, Buzz: %d, FizzBuzz: %d" % (a, b, c)]


def segundos(s):
    d, r = divmod(s, 86400)
    h, r = divmod(r, 3600)
    m, sg = divmod(r, 60)
    return ["%d d %d h %d m %d s" % (d, h, m, sg), "Minutos totales: " + f2(s / 60)]


def collatz(txt):
    try:
        n = int(txt)
    except ValueError:
        return ["Inválido"]
    if n < 1:
        return ["Inválido"]
    x, pasos, mx, pares = n, 0, n, 0
    while x != 1:
        if x % 2 == 0:
            pares += 1
            x //= 2
        else:
            x = 3 * x + 1
        pasos += 1
        mx = max(mx, x)
    return ["Pasos: %d" % pasos, "Máximo: %d" % mx, "Pares: %d" % pares]


def menu(entrada):
    """Simula el menú del gestor de tareas (8.3)."""
    lin = entrada.split("\n")
    if lin and lin[-1] == "":
        lin.pop()
    tareas, out, i = [], [], 0

    def nxt():
        nonlocal i
        if i < len(lin):
            i += 1
            return lin[i - 1]
        return None
    while True:
        op = nxt()
        if op is None or op == "0":
            break
        if op == "1":
            tareas.append([nxt() or "", False])
        elif op == "2":
            for k, (t, h) in enumerate(tareas, 1):
                out.append("%d. [%s] %s" % (k, "x" if h else " ", t))
            out.append("Pendientes: %d" % sum(1 for t in tareas if not t[1]))
        elif op in ("3", "4"):
            v = nxt()
            try:
                num = int(v)
            except (TypeError, ValueError):
                num = -1
            if 1 <= num <= len(tareas):
                if op == "3":
                    tareas[num - 1][1] = True
                else:
                    tareas.pop(num - 1)
            else:
                out.append("No existe esa tarea")
        else:
            out.append("Opción no válida")
    return out + ["¡Hasta pronto!"]


TESTS = {
    "1.1": dict(
        strict=True,
        stdout=[dict(stdin="%s\n%s\n" % ag, asserts=[L("Credencial de %s" % ag[0], credencial(*ag), oculta=i > 0)])
                for i, ag in enumerate([("Ana", "construir un juego"), ("Zoe", "volar"), ("Bartolomé", "dominar el mundo con C#"),
                                        ("X", "a"), ("María José", "ganar la copa")])],
    ),
    "1.2": dict(
        strict=True,
        stdout=[dict(stdin="%s\n%d\n" % c, asserts=[L("Compra de %d a %s" % (c[1], c[0]), tienda(*c), oculta=i > 0)])
                for i, c in enumerate([("20", 3), ("12.5", 4), ("0", 5), ("19.99", 7), ("100", 1), ("3.33", 3)])],
    ),
    "1.3": dict(
        stdout=[dict(stdin="%s\n" % t, asserts=[L("%s °C en las tres escalas" % t, clima(t), oculta=i > 0)])
                for i, t in enumerate(["100", "0", "-40", "36.6", "21.5", "-273.15"])],
    ),
    "2.1": dict(
        strict=True,
        requires="public static class Utilidades con public static bool EsBisiesto(int anio) y public static int DiasDelMes(int mes, int anio)",
        harness=[H("EsBisiesto(%d) es %s" % (a, bs(r)), "Utilidades.EsBisiesto(%d)" % a, bs(r), oculta=i > 1)
                 for i, (a, r) in enumerate([(1900, False), (2024, True), (2000, True), (2023, False), (2100, False), (1600, True), (1996, True)])]
        + [H("DiasDelMes(2, 2024) es 29", "Utilidades.DiasDelMes(2, 2024)", "29", oculta=False),
           H("DiasDelMes(1, 2023) es 31", "Utilidades.DiasDelMes(1, 2023)", "31", oculta=False)]
        + [H("DiasDelMes(%d, %d) es %d" % (m, a, r), "Utilidades.DiasDelMes(%d, %d)" % (m, a), str(r))
           for m, a, r in [(2, 1900, 28), (2, 2000, 29), (2, 2023, 28), (4, 2023, 30), (6, 2024, 30), (9, 2022, 30), (11, 2022, 30),
                           (3, 2023, 31), (7, 2023, 31), (8, 2023, 31), (10, 2023, 31), (12, 2023, 31), (5, 2023, 31),
                           (0, 2023, 0), (13, 2023, 0), (-1, 2024, 0)]],
        stdout=[dict(stdin="", asserts=[("Imprime el resultado de al menos 3 años", "min_lines", 3)])],
    ),
    "2.2": dict(
        strict=True,
        stdout=[dict(stdin="%d\n" % n, asserts=[L("FizzBuzz hasta %d con marcador" % n, fizz(n), oculta=i > 0)])
                for i, n in enumerate([15, 0, 1, 5, 30, 47])],
    ),
    "3.1": dict(
        strict=True,
        requires="public static class Estadisticas con Minimo, Maximo, Promedio, SobrePromedio y Mediana (reciben int[])",
        harness=[
            H("Minimo({10,2,12,5}) es 2", "Estadisticas.Minimo(new[] { 10, 2, 12, 5 })", "2", oculta=False),
            H("Maximo({10,2,12,5}) es 12", "Estadisticas.Maximo(new[] { 10, 2, 12, 5 })", "12", oculta=False),
            H("Minimo con negativos {-3,4,-8}", "Estadisticas.Minimo(new[] { -3, 4, -8 })", "-8"),
            H("Maximo con negativos {-3,-4,-8}", "Estadisticas.Maximo(new[] { -3, -4, -8 })", "-3"),
            H("Minimo de un solo elemento", "Estadisticas.Minimo(new[] { 7 })", "7"),
            H("Maximo con repetidos", "Estadisticas.Maximo(new[] { 5, 9, 9, 1 })", "9"),
            H("Promedio({10,2,12,5,8,3,7,5}) es 6.5", "Estadisticas.Promedio(new[] { 10, 2, 12, 5, 8, 3, 7, 5 })", "6.5", oculta=False),
            H("Promedio({1,2}) es 1.5", "Estadisticas.Promedio(new[] { 1, 2 })", "1.5"),
            H("Promedio con negativos {-4,4,-1}", "Estadisticas.Promedio(new[] { -4, 4, -1 })", "-1.0 / 3"),
            H("SobrePromedio({10,2,12,5,8,3,7,5}) es 4", "Estadisticas.SobrePromedio(new[] { 10, 2, 12, 5, 8, 3, 7, 5 })", "4"),
            H("SobrePromedio({4,4,4}) es 0", "Estadisticas.SobrePromedio(new[] { 4, 4, 4 })", "0"),
            H("SobrePromedio es estricto {1,2,3}", "Estadisticas.SobrePromedio(new[] { 1, 2, 3 })", "1"),
            H("Mediana de cantidad impar {9,1,5}", "Estadisticas.Mediana(new[] { 9, 1, 5 })", "5", oculta=False),
            H("Mediana de cantidad par {4,1,3,2}", "Estadisticas.Mediana(new[] { 4, 1, 3, 2 })", "2.5"),
            H("Mediana de un solo elemento", "Estadisticas.Mediana(new[] { 42 })", "42"),
            H("Mediana con negativos {-5,-1,-9,-3}", "Estadisticas.Mediana(new[] { -5, -1, -9, -3 })", "-4"),
            H("Mediana con repetidos {2,2,2,10}", "Estadisticas.Mediana(new[] { 2, 2, 2, 10 })", "2"),
            H("Mediana no modifica el arreglo original",
              "((Func<int[]>)(() => { var a = new[] { 3, 1, 2 }; Estadisticas.Mediana(a); return a; }))()", "new[] { 3, 1, 2 }"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 1 línea", "min_lines", 1)])],
    ),
    "3.2": dict(
        requires="public static class Utilidades con EsPrimo(int), Factorial(int), Saludar(string nombre, string saludo = \"Hola\") y Factorizar(int) -> List<int>",
        harness=[H("EsPrimo(%d) es %s" % (n, bs(r)), "Utilidades.EsPrimo(%d)" % n, bs(r), oculta=i > 1)
                 for i, (n, r) in enumerate([(17, True), (21, False), (0, False), (1, False), (2, True), (3, True), (4, False),
                                             (97, True), (-7, False), (7919, True), (7917, False)])]
        + [H("Factorial(0) es 1", "Utilidades.Factorial(0)", "1"),
           H("Factorial(5) es 120", "Utilidades.Factorial(5)", "120", oculta=False),
           H("Factorial(15) es 1307674368000", "Utilidades.Factorial(15)", "1307674368000L"),
           H("Factorial(20) cabe en un long", "Utilidades.Factorial(20)", "2432902008176640000L"),
           H('Saludar("Ana") es "Hola, Ana"', 'Utilidades.Saludar("Ana")', '"Hola, Ana"', oculta=False),
           H('Saludar("Luis", "Buenas") es "Buenas, Luis"', 'Utilidades.Saludar("Luis", "Buenas")', '"Buenas, Luis"')]
        + [H("Factorizar(%d) da %s" % (n, cs(r)), "Utilidades.Factorizar(%d)" % n, arr("int", r), oculta=i > 0)
           for i, (n, r) in enumerate([(12, [2, 2, 3]), (360, [2, 2, 2, 3, 3, 5]), (97, [97]), (1, []), (0, []), (-8, []),
                                       (1001, [7, 11, 13]), (1024, [2] * 10), (999999937, [999999937]), (2, [2]), (49, [7, 7])])],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 3 resultados", "min_lines", 3)])],
    ),
    "4.1": dict(
        requires="public static class Textos con EsPalindromo(string), ContarVocales(string), Titulo(string) y Comprimir(string)",
        harness=[
            H('EsPalindromo("Anita lava la tina") es true', 'Textos.EsPalindromo("Anita lava la tina")', "true", oculta=False),
            H('EsPalindromo("hola") es false', 'Textos.EsPalindromo("hola")', "false", oculta=False),
            H('EsPalindromo("radar") es true', 'Textos.EsPalindromo("radar")', "true"),
            H('EsPalindromo("") es true', 'Textos.EsPalindromo("")', "true"),
            H("EsPalindromo ignora signos de puntuación", 'Textos.EsPalindromo("A man, a plan, a canal: Panama")', "true"),
            H("EsPalindromo con comas y mayúsculas", 'Textos.EsPalindromo("No lemon, no melon")', "true"),
            H("EsPalindromo con dígitos", 'Textos.EsPalindromo("12321")', "true"),
            H("EsPalindromo con dígitos que no lo son", 'Textos.EsPalindromo("1231")', "false"),
            H("EsPalindromo de solo signos es true", 'Textos.EsPalindromo("¡¿...?!")', "true"),
            H("EsPalindromo casi (una letra distinta)", 'Textos.EsPalindromo("abcdba")', "false"),
            H('ContarVocales("Murcielago") es 5', 'Textos.ContarVocales("Murcielago")', "5", oculta=False),
            H('ContarVocales("AEIOU xyz") es 5', 'Textos.ContarVocales("AEIOU xyz")', "5"),
            H('ContarVocales("rhythm") es 0', 'Textos.ContarVocales("rhythm")', "0"),
            H('ContarVocales("") es 0', 'Textos.ContarVocales("")', "0"),
            H('ContarVocales("aaa eee") es 6', 'Textos.ContarVocales("aaa eee")', "6"),
            H('Titulo("hola MUNDO") es "Hola Mundo"', 'Textos.Titulo("hola MUNDO")', '"Hola Mundo"', oculta=False),
            H('Titulo("c# es genial") es "C# Es Genial"', 'Textos.Titulo("c# es genial")', '"C# Es Genial"'),
            H("Titulo con espacios de sobra", 'Textos.Titulo("  hOLA   mundo ")', '"Hola Mundo"'),
            H('Titulo("") es ""', 'Textos.Titulo("")', '""'),
            H("Titulo de una sola letra", 'Textos.Titulo("a")', '"A"'),
            H('Comprimir("aaabcc") es "a3b1c2"', 'Textos.Comprimir("aaabcc")', '"a3b1c2"', oculta=False),
            H('Comprimir("") es ""', 'Textos.Comprimir("")', '""'),
            H('Comprimir("x") es "x1"', 'Textos.Comprimir("x")', '"x1"'),
            H("Comprimir distingue mayúsculas", 'Textos.Comprimir("aAaa")', '"a1A1a2"'),
            H("Comprimir con una racha larga", 'Textos.Comprimir(new string(\'z\', 12))', '"z12"'),
            H("Comprimir sin repetidos", 'Textos.Comprimir("abc")', '"a1b1c1"'),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 3 líneas", "min_lines", 3)])],
    ),
    "4.2": dict(
        requires="public static class Colecciones con ContarPalabras(string) -> Dictionary<string, int>, Unicos(int[]) -> List<int>, MasRepetida(string) -> string? e Interseccion(int[], int[]) -> List<int>",
        harness=[
            H('ContarPalabras("hola mundo hola")["hola"] es 2', 'Colecciones.ContarPalabras("hola mundo hola")["hola"]', "2", oculta=False),
            H('ContarPalabras("hola mundo hola")["mundo"] es 1', 'Colecciones.ContarPalabras("hola mundo hola")["mundo"]', "1", oculta=False),
            H('ContarPalabras("hola mundo hola") tiene 2 claves', 'Colecciones.ContarPalabras("hola mundo hola").Count', "2"),
            H("Ignora mayúsculas y espacios repetidos", 'Colecciones.ContarPalabras("Hola  HOLA hola")["hola"]', "3"),
            H('ContarPalabras("") está vacío', 'Colecciones.ContarPalabras("").Count', "0"),
            H("ContarPalabras con espacios en los extremos", 'Colecciones.ContarPalabras("  a b  ").Count', "2"),
            H("Unicos({3,1,3,2,1}) da [3, 1, 2]", "Colecciones.Unicos(new[] { 3, 1, 3, 2, 1 })", "new[] { 3, 1, 2 }", oculta=False),
            H("Unicos({}) da []", "Colecciones.Unicos(new int[0])", "new int[0]"),
            H("Unicos con negativos y ceros", "Colecciones.Unicos(new[] { 0, -1, 0, -1, 5 })", "new[] { 0, -1, 5 }"),
            H("Unicos sin repetidos conserva todo", "Colecciones.Unicos(new[] { 4, 3, 2 })", "new[] { 4, 3, 2 }"),
            H('MasRepetida("a b a c b a") es "a"', 'Colecciones.MasRepetida("a b a c b a")', '"a"', oculta=False),
            H("MasRepetida ignora mayúsculas", 'Colecciones.MasRepetida("Sol LUNA sol")', '"sol"'),
            H("MasRepetida en empate gana la que apareció primero", 'Colecciones.MasRepetida("pera uva uva pera")', '"pera"'),
            H("MasRepetida de una sola palabra", 'Colecciones.MasRepetida("hola")', '"hola"'),
            H('MasRepetida("") es null', 'Colecciones.MasRepetida("")', "null"),
            H("MasRepetida de solo espacios es null", 'Colecciones.MasRepetida("   ")', "null"),
            H("Interseccion({1,2,3,4},{3,4,5}) da [3, 4]", "Colecciones.Interseccion(new[] { 1, 2, 3, 4 }, new[] { 3, 4, 5 })", "new[] { 3, 4 }", oculta=False),
            H("Interseccion sin repetidos y en el orden de a", "Colecciones.Interseccion(new[] { 5, 1, 5, 2, 1 }, new[] { 1, 5, 9, 5 })", "new[] { 5, 1 }"),
            H("Interseccion sin elementos en común", "Colecciones.Interseccion(new[] { 1, 2 }, new[] { 3, 4 })", "new int[0]"),
            H("Interseccion con un arreglo vacío", "Colecciones.Interseccion(new int[0], new[] { 1 })", "new int[0]"),
            H("Interseccion con negativos", "Colecciones.Interseccion(new[] { -1, 0, -1 }, new[] { 0, -1 })", "new[] { -1, 0 }"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 1 línea", "min_lines", 1)])],
    ),
    "5.1": dict(
        strict=True,
        requires="public class CuentaBancaria(string titular, decimal saldoInicial) con Titular, Saldo (private set), Depositar, Retirar, Transferir y Movimientos (List<string>)",
        harness=[
            'var __c = new CuentaBancaria("Ana", 100m);',
            H('Titular es "Ana"', "__c.Titular", '"Ana"', oculta=False),
            H("Saldo inicial 100", "__c.Saldo", "100", oculta=False),
            H("Saldo tiene setter privado", 'typeof(CuentaBancaria).GetProperty("Saldo")!.SetMethod!.IsPublic', "false"),
            H("Depositar(50) no falla", "__fallo(() => __c.Depositar(50m))", '"no lanzó error"'),
            H("Saldo después de depositar 50", "__c.Saldo", "150"),
            H('Depositar(-5) lanza "Monto inválido"', "__fallo(() => __c.Depositar(-5m))", '"Monto inválido"'),
            H('Depositar(0) lanza "Monto inválido"', "__fallo(() => __c.Depositar(0m))", '"Monto inválido"'),
            H("Los depósitos inválidos no cambian el saldo", "__c.Saldo", "150"),
            H("Retirar(500) devuelve false", "__c.Retirar(500m)", "false"),
            H("Retirar(500) no cambia el saldo", "__c.Saldo", "150"),
            H("Retirar(-1) devuelve false", "__c.Retirar(-1m)", "false"),
            H("Retirar(0) devuelve false", "__c.Retirar(0m)", "false"),
            H("Retirar(30) devuelve true", "__c.Retirar(30m)", "true"),
            H("Saldo final 120", "__c.Saldo", "120"),
            H("Retirar todo el saldo sí se puede", "__c.Retirar(120m)", "true"),
            H("Saldo queda en 0", "__c.Saldo", "0"),
            H("Se puede depositar decimales", "((Func<decimal>)(() => { var x = new CuentaBancaria(\"Z\", 0m); x.Depositar(0.25m); x.Depositar(0.5m); return x.Saldo; }))()", "0.75"),
            'var __a = new CuentaBancaria("A", 100m); var __b = new CuentaBancaria("B", 10m);',
            H("Transferir(30) devuelve true", "__a.Transferir(__b, 30m)", "true"),
            H("La cuenta origen baja a 70", "__a.Saldo", "70"),
            H("La cuenta destino sube a 40", "__b.Saldo", "40"),
            H("Transferir más que el saldo devuelve false", "__a.Transferir(__b, 500m)", "false"),
            H("Si falla, ninguna cuenta cambia", "__a.Saldo + __b.Saldo", "110"),
            H("Transferir 0 devuelve false", "__a.Transferir(__b, 0m)", "false"),
            H("Transferir un monto negativo devuelve false", "__a.Transferir(__b, -5m)", "false"),
            H("Si falla, el origen sigue en 70", "__a.Saldo", "70"),
            H("El historial del origen solo tiene el retiro", "__a.Movimientos", 'new[] { "retiro 30" }'),
            H("El historial del destino solo tiene el depósito", "__b.Movimientos", 'new[] { "depósito 30" }'),
            'var __h = new CuentaBancaria("H", 0m); __h.Depositar(50m); __h.Retirar(20m); __h.Retirar(999m); __h.Depositar(5m);',
            H("Movimientos en orden y solo las operaciones exitosas", "__h.Movimientos", 'new[] { "depósito 50", "retiro 20", "depósito 5" }'),
            H("Movimientos devuelve una copia",
              "((Func<int>)(() => { var x = new CuentaBancaria(\"Z\", 5m); x.Movimientos.Add(\"trampa\"); return x.Movimientos.Count; }))()", "0"),
            H("El saldo inicial no cuenta como movimiento", 'new CuentaBancaria("Q", 500m).Movimientos', "new string[0]"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 1 línea", "min_lines", 1)])],
    ),
    "5.2": dict(
        requires="abstract class Figura (Nombre, Area(), Describir()), Circulo(double), Cuadrado(double), Triangulo(double, double) y static class Geometria con AreaTotal y Mayor",
        harness=[
            H("Circulo de radio 1: área π", "new Circulo(1).Area()", "Math.PI", oculta=False),
            H("Circulo de radio 2: área 4π", "new Circulo(2).Area()", "4 * Math.PI"),
            H("Cuadrado de lado 3: área 9", "new Cuadrado(3).Area()", "9", oculta=False),
            H("Triangulo de base 4 y altura 3: área 6", "new Triangulo(4, 3).Area()", "6"),
            H("Un Circulo es una Figura", "(object)new Circulo(1) is Figura", "true"),
            H("Un Triangulo es una Figura", "(object)new Triangulo(1, 1) is Figura", "true"),
            H("Figura es abstracta", "typeof(Figura).IsAbstract", "true"),
            H('Nombre de un Circulo es "Círculo"', "new Circulo(1).Nombre", '"Círculo"'),
            H('Nombre de un Triangulo es "Triángulo"', "new Triangulo(1, 1).Nombre", '"Triángulo"'),
            H('Describir un Circulo de radio 1', "new Circulo(1).Describir()", '"Círculo: área 3.14"', oculta=False),
            H('Describir un Cuadrado de lado 2.5', "new Cuadrado(2.5).Describir()", '"Cuadrado: área 6.25"'),
            H('Describir un Triangulo', "new Triangulo(5, 3).Describir()", '"Triángulo: área 7.50"'),
            H("Describir está definido solo en Figura (no se repite en las hijas)",
              '((string)(typeof(Circulo).GetMethod("Describir")!.DeclaringType!.Name + typeof(Cuadrado).GetMethod("Describir")!.DeclaringType!.Name + typeof(Triangulo).GetMethod("Describir")!.DeclaringType!.Name))',
              '"FiguraFiguraFigura"'),
            H("AreaTotal de cuadrados 2 y 3 es 13", "Geometria.AreaTotal(new Figura[] { new Cuadrado(2), new Cuadrado(3) })", "13", oculta=False),
            H("AreaTotal de un círculo y un cuadrado", "Geometria.AreaTotal(new Figura[] { new Circulo(1), new Cuadrado(2) })", "Math.PI + 4"),
            H("AreaTotal de las tres figuras", "Geometria.AreaTotal(new Figura[] { new Triangulo(2, 3), new Cuadrado(1), new Circulo(1) })", "4 + Math.PI"),
            H("AreaTotal(vacío) es 0", "Geometria.AreaTotal(new Figura[0])", "0"),
            H("Mayor elige el círculo", 'Geometria.Mayor(new Figura[] { new Cuadrado(1), new Circulo(1), new Triangulo(1, 1) })!.Nombre', '"Círculo"'),
            H("Mayor elige el cuadrado grande", 'Geometria.Mayor(new Figura[] { new Cuadrado(5), new Circulo(1) })!.Nombre', '"Cuadrado"'),
            "var __f1 = new Cuadrado(2); var __f2 = new Cuadrado(2);",
            H("Mayor en empate devuelve la primera", "object.ReferenceEquals(Geometria.Mayor(new Figura[] { __f1, __f2 }), __f1)", "true"),
            H("Mayor de una lista vacía es null", "Geometria.Mayor(new Figura[0]) == null", "true"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
    "6.1": dict(
        requires="public static class Validador con int LeerEdad(string), int? EdadSegura(string) y double? PromedioEdades(IEnumerable<string>)",
        harness=[
            H('LeerEdad("25") devuelve 25', 'Validador.LeerEdad("25")', "25", oculta=False),
            H('LeerEdad("abc") lanza "Edad inválida"', '__fallo(() => Validador.LeerEdad("abc"))', '"Edad inválida"', oculta=False),
            H('LeerEdad("2.5") lanza "Edad inválida"', '__fallo(() => Validador.LeerEdad("2.5"))', '"Edad inválida"'),
            H('LeerEdad("") lanza "Edad inválida"', '__fallo(() => Validador.LeerEdad(""))', '"Edad inválida"'),
            H('LeerEdad("   ") lanza "Edad inválida"', '__fallo(() => Validador.LeerEdad("   "))', '"Edad inválida"'),
            H('LeerEdad("-3") lanza "Edad fuera de rango"', '__fallo(() => Validador.LeerEdad("-3"))', '"Edad fuera de rango"'),
            H('LeerEdad("200") lanza "Edad fuera de rango"', '__fallo(() => Validador.LeerEdad("200"))', '"Edad fuera de rango"'),
            H('LeerEdad("121") lanza "Edad fuera de rango"', '__fallo(() => Validador.LeerEdad("121"))', '"Edad fuera de rango"'),
            H('LeerEdad("120") devuelve 120', 'Validador.LeerEdad("120")', "120"),
            H('LeerEdad("0") devuelve 0', 'Validador.LeerEdad("0")', "0"),
            H("LeerEdad quita los espacios de los extremos", 'Validador.LeerEdad("  30 ")', "30"),
            H("LeerEdad lanza ArgumentException",
              '((Func<string>)(() => { try { Validador.LeerEdad("x"); return "no"; } catch (Exception e) { return e.GetType().Name; } }))()', '"ArgumentException"'),
            H('EdadSegura("40") devuelve 40', 'Validador.EdadSegura("40")', "40", oculta=False),
            H('EdadSegura("hola") devuelve null', 'Validador.EdadSegura("hola")', "null"),
            H('EdadSegura("150") devuelve null', 'Validador.EdadSegura("150")', "null"),
            H('EdadSegura("0") devuelve 0, no null', 'Validador.EdadSegura("0") == 0', "true"),
            H("PromedioEdades ignora las que fallan", 'Validador.PromedioEdades(new[] { "20", "x", "40", "300" })', "30"),
            H("PromedioEdades de edades válidas", 'Validador.PromedioEdades(new[] { "10", "11" })', "10.5"),
            H("PromedioEdades sin edades válidas es null", 'Validador.PromedioEdades(new[] { "a", "-1" }) == null', "true"),
            H("PromedioEdades de una lista vacía es null", 'Validador.PromedioEdades(new string[0]) == null', "true"),
            H("PromedioEdades con una sola edad", 'Validador.PromedioEdades(new[] { " 7 ", "?" })', "7"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 3 líneas", "min_lines", 3)])],
    ),
    "6.2": dict(
        requires="public static class Consultas con CuadradosDePares, PalabrasLargas, ContarPorLongitud y PorInicial",
        harness=[
            H("CuadradosDePares({1,2,3,4,6}) da [4, 16, 36]", "Consultas.CuadradosDePares(new[] { 1, 2, 3, 4, 6 })", "new[] { 4, 16, 36 }", oculta=False),
            H("CuadradosDePares({1,3}) da []", "Consultas.CuadradosDePares(new[] { 1, 3 })", "new int[0]"),
            H("CuadradosDePares con negativos y cero", "Consultas.CuadradosDePares(new[] { -4, -3, 0, 5 })", "new[] { 16, 0 }"),
            H('PalabrasLargas({"sol","cielo","luna","mar"}, 4)', 'Consultas.PalabrasLargas(new[] { "sol", "cielo", "luna", "mar" }, 4)', 'new[] { "CIELO", "LUNA" }', oculta=False),
            H('PalabrasLargas ordena alfabéticamente', 'Consultas.PalabrasLargas(new[] { "zorro", "abeja", "mono" }, 4)', 'new[] { "ABEJA", "MONO", "ZORRO" }'),
            H("PalabrasLargas sin coincidencias", 'Consultas.PalabrasLargas(new[] { "a" }, 3)', "new string[0]"),
            H("PalabrasLargas con mínimo 0 incluye todas", 'Consultas.PalabrasLargas(new[] { "b", "a" }, 0)', 'new[] { "A", "B" }'),
            H('ContarPorLongitud({"sol","mar","luna"})[3] es 2', 'Consultas.ContarPorLongitud(new[] { "sol", "mar", "luna" })[3]', "2", oculta=False),
            H('ContarPorLongitud({"sol","mar","luna"})[4] es 1', 'Consultas.ContarPorLongitud(new[] { "sol", "mar", "luna" })[4]', "1"),
            H("ContarPorLongitud tiene 2 claves", 'Consultas.ContarPorLongitud(new[] { "sol", "mar", "luna" }).Count', "2"),
            H("ContarPorLongitud de una lista vacía", 'Consultas.ContarPorLongitud(new string[0]).Count', "0"),
            H("PorInicial agrupa por la inicial en minúscula", 'Consultas.PorInicial(new[] { "sol", "mar", "luna", "mono", "sal" }).Count', "3"),
            H("PorInicial ordena cada grupo alfabéticamente", 'Consultas.PorInicial(new[] { "sol", "mar", "luna", "mono", "sal" })[\'s\']', 'new[] { "sal", "sol" }', oculta=False),
            H("PorInicial junta mayúsculas y minúsculas", 'Consultas.PorInicial(new[] { "Mar", "mono" }).Count', "1"),
            H("PorInicial conserva todas las palabras del grupo", 'Consultas.PorInicial(new[] { "mono", "mar", "mapa" })[\'m\']', 'new[] { "mapa", "mar", "mono" }'),
            H("PorInicial ignora las palabras vacías", 'Consultas.PorInicial(new[] { "", "ave", "" }).Count', "1"),
            H("PorInicial de una lista vacía", 'Consultas.PorInicial(new string[0]).Count', "0"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 3 líneas", "min_lines", 3)])],
    ),
    "7.1": dict(
        requires="record Producto(string Nombre, decimal Precio), enum Nivel { Bajo, Medio, Alto } y static class Inventario con Clasificar, NombreSeguro, ConDescuento y MasCaro",
        harness=[
            H("Clasificar(0) es Bajo", "Inventario.Clasificar(0).ToString()", '"Bajo"', oculta=False),
            H("Clasificar(9) es Bajo", "Inventario.Clasificar(9).ToString()", '"Bajo"'),
            H("Clasificar(-3) es Bajo", "Inventario.Clasificar(-3).ToString()", '"Bajo"'),
            H("Clasificar(10) es Medio", "Inventario.Clasificar(10).ToString()", '"Medio"', oculta=False),
            H("Clasificar(49) es Medio", "Inventario.Clasificar(49).ToString()", '"Medio"'),
            H("Clasificar(50) es Alto", "Inventario.Clasificar(50).ToString()", '"Alto"'),
            H("Clasificar(1000) es Alto", "Inventario.Clasificar(1000).ToString()", '"Alto"'),
            H('NombreSeguro(new Producto("Mouse", 5m)) es "Mouse"', 'Inventario.NombreSeguro(new Producto("Mouse", 5m))', '"Mouse"'),
            H('NombreSeguro(null) es "Sin producto"', "Inventario.NombreSeguro(null)", '"Sin producto"'),
            H("ConDescuento: 10 % sobre 100 da 90", 'Inventario.ConDescuento(new Producto("Mouse", 100m), 10m).Precio', "90", oculta=False),
            H("ConDescuento: 25 % sobre 80 da 60", 'Inventario.ConDescuento(new Producto("Cable", 80m), 25m).Precio', "60"),
            H("ConDescuento del 0 % deja el precio igual", 'Inventario.ConDescuento(new Producto("A", 7.5m), 0m).Precio', "7.5"),
            H("ConDescuento del 100 % deja el precio en 0", 'Inventario.ConDescuento(new Producto("A", 7.5m), 100m).Precio', "0"),
            H("ConDescuento conserva el nombre", 'Inventario.ConDescuento(new Producto("Mouse", 100m), 10m).Nombre', '"Mouse"'),
            H("ConDescuento con 0 % da un producto igual (record)", 'new Producto("Mouse", 100m) == Inventario.ConDescuento(new Producto("Mouse", 100m), 0m)', "true"),
            H('ConDescuento(-1 %) lanza "Porcentaje inválido"', '__fallo(() => Inventario.ConDescuento(new Producto("A", 5m), -1m))', '"Porcentaje inválido"'),
            H('ConDescuento(101 %) lanza "Porcentaje inválido"', '__fallo(() => Inventario.ConDescuento(new Producto("A", 5m), 101m))', '"Porcentaje inválido"'),
            "var __orig = new Producto(\"Mouse\", 100m);",
            "var __nuevo = Inventario.ConDescuento(__orig, 50m);",
            H("El producto original sigue en 100", "__orig.Precio", "100"),
            H("El nuevo vale 50", "__nuevo.Precio", "50"),
            H("MasCaro elige el de mayor precio", 'Inventario.MasCaro(new Producto?[] { new Producto("A", 5m), new Producto("B", 9m) })!.Nombre', '"B"', oculta=False),
            H("MasCaro ignora los null", 'Inventario.MasCaro(new Producto?[] { null, new Producto("A", 5m), null })!.Nombre', '"A"'),
            H("MasCaro en empate devuelve el primero", 'Inventario.MasCaro(new Producto?[] { new Producto("A", 9m), new Producto("B", 9m) })!.Nombre', '"A"'),
            H("MasCaro de solo null es null", "Inventario.MasCaro(new Producto?[] { null, null }) == null", "true"),
            H("MasCaro de una lista vacía es null", "Inventario.MasCaro(new Producto?[0]) == null", "true"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 3 líneas", "min_lines", 3)])],
    ),
    "7.2": dict(
        requires="public static class Servicio con Task EsperarAsync(int), Task<string> ObtenerUsuarioAsync(int), Task<string> NombreDeAsync(int) y Task<string[]> NombresDeVariosAsync(int[])",
        harness=[
            H("EsperarAsync(50) devuelve una Task", "(object)Servicio.EsperarAsync(50) is Task", "true", oculta=False),
            H("EsperarAsync(50) se completa", "Servicio.EsperarAsync(50).Wait(2000)", "true"),
            H("EsperarAsync espera de verdad",
              "((Func<bool>)(() => { var sw = System.Diagnostics.Stopwatch.StartNew(); Servicio.EsperarAsync(150).GetAwaiter().GetResult(); return sw.ElapsedMilliseconds >= 140; }))()", "true"),
            H("ObtenerUsuarioAsync(1) trae a Ana", "Servicio.ObtenerUsuarioAsync(1)", '"Ana"', oculta=False),
            H("ObtenerUsuarioAsync(2) trae a Luis", "Servicio.ObtenerUsuarioAsync(2)", '"Luis"'),
            H("ObtenerUsuarioAsync espera unos 100 ms",
              "((Func<bool>)(() => { var sw = System.Diagnostics.Stopwatch.StartNew(); Servicio.ObtenerUsuarioAsync(1).GetAwaiter().GetResult(); return sw.ElapsedMilliseconds >= 90; }))()", "true"),
            H('ObtenerUsuarioAsync(9) falla con "Usuario no encontrado"',
              "__fallo(() => Servicio.ObtenerUsuarioAsync(9).GetAwaiter().GetResult())", '"Usuario no encontrado"'),
            H("ObtenerUsuarioAsync(0) también falla",
              "__fallo(() => Servicio.ObtenerUsuarioAsync(0).GetAwaiter().GetResult())", '"Usuario no encontrado"'),
            H("ObtenerUsuarioAsync(9) lanza KeyNotFoundException",
              "((Func<string>)(() => { try { Servicio.ObtenerUsuarioAsync(9).GetAwaiter().GetResult(); return \"no\"; } catch (Exception e) { return e.GetType().Name; } }))()",
              '"KeyNotFoundException"'),
            H('NombreDeAsync(1) es "Ana"', "Servicio.NombreDeAsync(1)", '"Ana"'),
            H('NombreDeAsync(2) es "Luis"', "Servicio.NombreDeAsync(2)", '"Luis"'),
            H('NombreDeAsync(9) es "desconocido"', "Servicio.NombreDeAsync(9)", '"desconocido"'),
            H('NombreDeAsync(-5) es "desconocido"', "Servicio.NombreDeAsync(-5)", '"desconocido"'),
            H("NombresDeVariosAsync conserva el orden y usa desconocido", "Servicio.NombresDeVariosAsync(new[] { 2, 9, 1 })", 'new[] { "Luis", "desconocido", "Ana" }', oculta=False),
            H("NombresDeVariosAsync con una lista vacía", "Servicio.NombresDeVariosAsync(new int[0])", "new string[0]"),
            H("NombresDeVariosAsync con ids repetidos", "Servicio.NombresDeVariosAsync(new[] { 1, 1, 2 })", 'new[] { "Ana", "Ana", "Luis" }'),
            H("NombresDeVariosAsync consulta todos a la vez (5 ids en menos de 350 ms)",
              "((Func<bool>)(() => { var sw = System.Diagnostics.Stopwatch.StartNew(); Servicio.NombresDeVariosAsync(new[] { 1, 2, 1, 2, 1 }).GetAwaiter().GetResult(); return sw.ElapsedMilliseconds < 350; }))()", "true"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
    "8.1": dict(
        requires="public class Pila<T> (Push, Pop, Peek, Count) y static class Funciones con Filtrar<T>, Contar<T>, Mapear<T, R> y Mayor<T>",
        harness=[
            "var __p = new Pila<int>();",
            H("Una pila nueva tiene Count 0", "__p.Count", "0", oculta=False),
            H('Pop en pila vacía lanza "La pila está vacía"', "__fallo(() => __p.Pop())", '"La pila está vacía"'),
            H('Peek en pila vacía lanza "La pila está vacía"', "__fallo(() => __p.Peek())", '"La pila está vacía"'),
            H("Pop en pila vacía lanza InvalidOperationException",
              "((Func<string>)(() => { try { new Pila<int>().Pop(); return \"no\"; } catch (Exception e) { return e.GetType().Name; } }))()", '"InvalidOperationException"'),
            "__p.Push(1); __p.Push(2); __p.Push(3);",
            H("Count es 3 tras 3 Push", "__p.Count", "3"),
            H("Peek devuelve 3 sin sacarlo", "__p.Peek()", "3", oculta=False),
            H("Count sigue en 3", "__p.Count", "3"),
            H("Pop devuelve 3 (último en entrar)", "__p.Pop()", "3"),
            H("Pop devuelve 2", "__p.Pop()", "2"),
            H("Count es 1", "__p.Count", "1"),
            H("Pop devuelve 1", "__p.Pop()", "1"),
            H("La pila vacía otra vez lanza error", "__fallo(() => __p.Pop())", '"La pila está vacía"'),
            H("Funciona con texto", '((Func<string>)(() => { var s = new Pila<string>(); s.Push("a"); s.Push("b"); return s.Pop() + s.Pop(); }))()', '"ba"'),
            H("Se puede volver a usar tras vaciarla", '((Func<int>)(() => { var s = new Pila<int>(); s.Push(1); s.Pop(); s.Push(9); return s.Peek() * 10 + s.Count; }))()', "91"),
            H("Filtrar impares", "Funciones.Filtrar(new[] { 1, 2, 3, 4, 5 }, n => n % 2 == 1)", "new[] { 1, 3, 5 }", oculta=False),
            H("Filtrar textos largos", 'Funciones.Filtrar(new[] { "sol", "cielo" }, s => s.Length > 3)', 'new[] { "cielo" }'),
            H("Filtrar sin coincidencias", "Funciones.Filtrar(new[] { 1, 2 }, n => n > 5)", "new int[0]"),
            H("Filtrar una lista vacía", "Funciones.Filtrar(new int[0], n => true)", "new int[0]"),
            H("Contar textos de 3 letras", 'Funciones.Contar(new[] { "sol", "luna", "mar" }, s => s.Length == 3)', "2"),
            H("Contar en vacío es 0", "Funciones.Contar(new int[0], n => true)", "0"),
            H("Contar con negativos", "Funciones.Contar(new[] { -1, 2, -3 }, n => n < 0)", "2"),
            H("Mapear duplica", "Funciones.Mapear(new[] { 1, 2, 3 }, n => n * 2)", "new[] { 2, 4, 6 }", oculta=False),
            H("Mapear cambia de tipo (texto a largo)", 'Funciones.Mapear(new[] { "sol", "cielo" }, s => s.Length)', "new[] { 3, 5 }"),
            H("Mapear una lista vacía", "Funciones.Mapear(new int[0], n => n.ToString())", "new string[0]"),
            H("Mayor elige el de mayor puntaje", 'Funciones.Mayor(new[] { "a", "ccc", "bb" }, s => s.Length)', '"ccc"', oculta=False),
            H("Mayor en empate devuelve el primero", 'Funciones.Mayor(new[] { "aa", "bb" }, s => s.Length)', '"aa"'),
            H("Mayor con puntajes negativos", "Funciones.Mayor(new[] { 5, 9, 2 }, n => -n)", "2"),
            H('Mayor de una lista vacía lanza "Sin elementos"', "__fallo(() => Funciones.Mayor(new int[0], n => n))", '"Sin elementos"'),
        ],
    ),
    "8.2": dict(
        requires="records Producto(int Id, string Nombre, decimal Precio), Peticion(string Metodo, string Ruta, Producto? Cuerpo = null), Respuesta(int Status, object? Cuerpo) y la clase Servidor con Respuesta Manejar(Peticion)",
        harness=[
            "var __api = new Servidor();",
            H("GET /productos responde 200", '__api.Manejar(new Peticion("GET", "/productos")).Status', "200", oculta=False),
            H("GET /productos trae 2 productos", '((List<Producto>)__api.Manejar(new Peticion("GET", "/productos")).Cuerpo!).Count', "2", oculta=False),
            H("GET /productos devuelve una copia de la lista",
              '((Func<int>)(() => { ((List<Producto>)__api.Manejar(new Peticion("GET", "/productos")).Cuerpo!).Clear(); return ((List<Producto>)__api.Manejar(new Peticion("GET", "/productos")).Cuerpo!).Count; }))()', "2"),
            H("GET /productos/2 responde 200", '__api.Manejar(new Peticion("GET", "/productos/2")).Status', "200"),
            H("GET /productos/2 trae el Mouse", '((Producto)__api.Manejar(new Peticion("GET", "/productos/2")).Cuerpo!).Nombre', '"Mouse"'),
            H("GET /productos/1 trae el Teclado de 30", '((Producto)__api.Manejar(new Peticion("GET", "/productos/1")).Cuerpo!).Precio', "30"),
            H("GET /productos/99 responde 404", '__api.Manejar(new Peticion("GET", "/productos/99")).Status', "404"),
            H('GET /productos/99 trae el texto "No encontrado"', '__api.Manejar(new Peticion("GET", "/productos/99")).Cuerpo', '"No encontrado"'),
            H("GET /productos/abc responde 404", '__api.Manejar(new Peticion("GET", "/productos/abc")).Status', "404"),
            H("GET /productos/2/extra responde 404", '__api.Manejar(new Peticion("GET", "/productos/2/extra")).Status', "404"),
            H("GET /productos/ responde 404", '__api.Manejar(new Peticion("GET", "/productos/")).Status', "404"),
            "var __r = __api.Manejar(new Peticion(\"POST\", \"/productos\", new Producto(0, \"Monitor\", 150m)));",
            H("POST válido responde 201", "__r.Status", "201", oculta=False),
            H("POST devuelve el producto con id 3", "((Producto)__r.Cuerpo!).Id", "3"),
            H("POST devuelve el nombre Monitor", "((Producto)__r.Cuerpo!).Nombre", '"Monitor"'),
            H("Después del POST hay 3 productos", '((List<Producto>)__api.Manejar(new Peticion("GET", "/productos")).Cuerpo!).Count', "3"),
            H("El producto nuevo se puede consultar", '((Producto)__api.Manejar(new Peticion("GET", "/productos/3")).Cuerpo!).Precio', "150"),
            H("El siguiente POST recibe el id 4",
              '((Producto)__api.Manejar(new Peticion("POST", "/productos", new Producto(0, "Cable", 5m))).Cuerpo!).Id', "4"),
            H("POST sin cuerpo responde 400", '__api.Manejar(new Peticion("POST", "/productos")).Status', "400"),
            H('POST sin cuerpo trae "Datos inválidos"', '__api.Manejar(new Peticion("POST", "/productos")).Cuerpo', '"Datos inválidos"'),
            H("POST sin nombre responde 400", '__api.Manejar(new Peticion("POST", "/productos", new Producto(0, "", 5m))).Status', "400"),
            H("POST con nombre de solo espacios responde 400", '__api.Manejar(new Peticion("POST", "/productos", new Producto(0, "   ", 5m))).Status', "400"),
            H("POST con precio 0 responde 400", '__api.Manejar(new Peticion("POST", "/productos", new Producto(0, "Gratis", 0m))).Status', "400"),
            H("POST con precio negativo responde 400", '__api.Manejar(new Peticion("POST", "/productos", new Producto(0, "Raro", -2m))).Status', "400"),
            H("Un POST inválido no gasta ids", '((Producto)__api.Manejar(new Peticion("POST", "/productos", new Producto(0, "Pad", 3m))).Cuerpo!).Id', "5"),
            H("DELETE /productos/2 responde 200", '__api.Manejar(new Peticion("DELETE", "/productos/2")).Status', "200", oculta=False),
            H("DELETE devuelve el producto eliminado", '((Producto)__api.Manejar(new Peticion("DELETE", "/productos/1")).Cuerpo!).Nombre', '"Teclado"'),
            H("DELETE de un id ya borrado responde 404", '__api.Manejar(new Peticion("DELETE", "/productos/2")).Status', "404"),
            H("Tras 2 DELETE quedan 3 productos", '((List<Producto>)__api.Manejar(new Peticion("GET", "/productos")).Cuerpo!).Count', "3"),
            H("GET de un producto borrado responde 404", '__api.Manejar(new Peticion("GET", "/productos/1")).Status', "404"),
            H("Los ids nuevos no reutilizan los borrados (siguiente es 6)",
              '((Producto)__api.Manejar(new Peticion("POST", "/productos", new Producto(0, "Nuevo", 9m))).Cuerpo!).Id', "6"),
            H("DELETE /productos (sin id) responde 404", '__api.Manejar(new Peticion("DELETE", "/productos")).Status', "404"),
            H("Otra ruta responde 404", '__api.Manejar(new Peticion("GET", "/usuarios")).Status', "404"),
            H("Otro método responde 404", '__api.Manejar(new Peticion("PUT", "/productos")).Status', "404"),
            H("Cada servidor tiene sus propios datos",
              '((List<Producto>)new Servidor().Manejar(new Peticion("GET", "/productos")).Cuerpo!).Count', "2"),
        ],
    ),
    "8.3": dict(
        requires="public class GestorTareas con Agregar, Completar, Eliminar, Pendientes y Listar; y el menú del enunciado",
        harness=[
            "var __g = new GestorTareas();",
            H('Agregar("A") devuelve 1', '__g.Agregar("A")', "1", oculta=False),
            H('Agregar("B") devuelve 2', '__g.Agregar("B")', "2"),
            H('Agregar("C") devuelve 3', '__g.Agregar("C")', "3"),
            H("Completar(1) devuelve true", "__g.Completar(1)", "true", oculta=False),
            H("Completar(5) devuelve false", "__g.Completar(5)", "false"),
            H("Completar(0) devuelve false", "__g.Completar(0)", "false"),
            H("Completar(-1) devuelve false", "__g.Completar(-1)", "false"),
            H("Pendientes() es 2", "__g.Pendientes()", "2"),
            H('Listar() da ["[x] A", "[ ] B", "[ ] C"]', "__g.Listar()", 'new[] { "[x] A", "[ ] B", "[ ] C" }'),
            H("Eliminar(2) devuelve true", "__g.Eliminar(2)", "true"),
            H("Eliminar(9) devuelve false", "__g.Eliminar(9)", "false"),
            H("Eliminar(0) devuelve false", "__g.Eliminar(0)", "false"),
            H("Tras eliminar, Listar tiene 2 tareas", "__g.Listar()", 'new[] { "[x] A", "[ ] C" }'),
            H("Tras eliminar, Pendientes() es 1", "__g.Pendientes()", "1"),
            H("Los números se recorren: Completar(2) marca la C", "__g.Completar(2)", "true"),
            H("Todo hecho, Pendientes() es 0", "__g.Pendientes()", "0"),
            H("Agregar tras eliminar devuelve la cantidad actual", '__g.Agregar("D")', "3"),
            H("Una lista nueva está vacía", "new GestorTareas().Listar()", "new string[0]"),
            H("Una lista nueva no tiene pendientes", "new GestorTareas().Pendientes()", "0"),
            H("Eliminar en una lista vacía devuelve false", "new GestorTareas().Eliminar(1)", "false"),
        ],
        stdout=[dict(stdin=e, asserts=[L(n, menu(e), oculta=i > 0)])
                for i, (n, e) in enumerate([
                    ("Menú: agregar, completar y listar", "1\nComprar pan\n1\nEstudiar C#\n3\n1\n2\n0\n"),
                    ("Termina solo cuando se acaba la entrada", "1\nLeer\n2\n"),
                    ("Eliminar, errores y opción desconocida", "1\nA\n1\nB\n1\nC\n4\n2\n4\n9\n3\n0\n3\nx\n7\n2\n0\n"),
                    ("Lista vacía", "2\n0\n"),
                    ("Eliminar una tarea completada", "1\nX\n3\n1\n4\n1\n2\n"),
                ])],
    ),
}


# ------------------------------------------------------------------ desafíos de la semana (D1-D8)
_VENTAS = 'new[] { "Mouse;2;12.50", "Teclado;1;30", "mouse;1;12.50", " Cable ;3;2", "roto", "Mouse;x;5", "Mouse;0;5", "Mouse;1;-5", "Mouse;1;5;9", ";1;5" }'

TESTS.update({
    "D1": dict(
        stdout=[dict(stdin="%d\n" % t, asserts=[L("Cuenta regresiva de %d segundos" % t, segundos(t), oculta=i > 0)])
                for i, t in enumerate([3661, 0, 59, 60, 86400, 100000, 1234567, 90])],
    ),
    "D2": dict(
        stdout=[dict(stdin="%s\n" % n, asserts=[L("Dragón de Collatz con n = %s" % n, collatz(n), oculta=i > 0)])
                for i, n in enumerate(["6", "1", "27", "7", "97", "0", "-5", "2.5"])],
    ),
    "D3": dict(
        strict=True,
        requires="public static class Laboratorio con int[] Fusionar(int[] a, int[] b) e int[] Rotar(int[] a, int k)",
        harness=[
            H("Fusionar intercala dos arreglos", "Laboratorio.Fusionar(new[] { 1, 3, 5 }, new[] { 2, 4, 6 })", "new[] { 1, 2, 3, 4, 5, 6 }", oculta=False),
            H("Rotar 2 posiciones a la derecha", "Laboratorio.Rotar(new[] { 1, 2, 3, 4, 5 }, 2)", "new[] { 4, 5, 1, 2, 3 }", oculta=False),
            H("Fusionar con un arreglo vacío", "Laboratorio.Fusionar(new int[0], new[] { 1, 2 })", "new[] { 1, 2 }"),
            H("Fusionar conserva los repetidos", "Laboratorio.Fusionar(new[] { 1, 1 }, new[] { 1 })", "new[] { 1, 1, 1 }"),
            H("Fusionar con uno corto", "Laboratorio.Fusionar(new[] { 5 }, new[] { 1, 2 })", "new[] { 1, 2, 5 }"),
            H("Fusionar con negativos", "Laboratorio.Fusionar(new[] { -3, 0 }, new[] { -5, -1, 7 })", "new[] { -5, -3, -1, 0, 7 }"),
            H("Fusionar dos vacíos", "Laboratorio.Fusionar(new int[0], new int[0])", "new int[0]"),
            H("Fusionar con el vacío a la derecha", "Laboratorio.Fusionar(new[] { 4, 9 }, new int[0])", "new[] { 4, 9 }"),
            H("Fusionar arreglos que no se mezclan", "Laboratorio.Fusionar(new[] { 7, 8 }, new[] { 1, 2 })", "new[] { 1, 2, 7, 8 }"),
            H("Fusionar no modifica los originales",
              "((Func<int[][]>)(() => { var a = new[] { 1, 4 }; var b = new[] { 2, 3 }; Laboratorio.Fusionar(a, b); return new[] { a, b }; }))()",
              "new[] { new[] { 1, 4 }, new[] { 2, 3 } }"),
            H("Rotar hacia la izquierda con k negativo", "Laboratorio.Rotar(new[] { 1, 2, 3, 4, 5 }, -1)", "new[] { 2, 3, 4, 5, 1 }"),
            H("Rotar con k mayor que el largo", "Laboratorio.Rotar(new[] { 1, 2, 3, 4, 5 }, 7)", "new[] { 4, 5, 1, 2, 3 }"),
            H("Rotar 0 posiciones", "Laboratorio.Rotar(new[] { 1, 2, 3 }, 0)", "new[] { 1, 2, 3 }"),
            H("Rotar un arreglo vacío", "Laboratorio.Rotar(new int[0], 3)", "new int[0]"),
            H("Rotar con k negativo mayor que el largo", "Laboratorio.Rotar(new[] { 1, 2, 3, 4, 5 }, -6)", "new[] { 2, 3, 4, 5, 1 }"),
            H("Rotar un solo elemento", "Laboratorio.Rotar(new[] { 9 }, 5)", "new[] { 9 }"),
            H("Rotar una vuelta completa", "Laboratorio.Rotar(new[] { 1, 2, 3 }, 3)", "new[] { 1, 2, 3 }"),
            H("Rotar no modifica el original",
              "((Func<int[]>)(() => { var a = new[] { 1, 2, 3 }; Laboratorio.Rotar(a, 1); return a; }))()", "new[] { 1, 2, 3 }"),
        ],
    ),
    "D4": dict(
        requires="public static class Cifrados con Cesar(string, int), EsAnagrama(string, string) y AgruparAnagramas(string[])",
        harness=[
            H('Cesar("Hola, Mundo!", 3)', 'Cifrados.Cesar("Hola, Mundo!", 3)', '"Krod, Pxqgr!"', oculta=False),
            H('EsAnagrama("Roma", "a mor") es true', 'Cifrados.EsAnagrama("Roma", "a mor")', "true", oculta=False),
            H("Cesar da la vuelta al alfabeto", 'Cifrados.Cesar("xyz XYZ", 3)', '"abc ABC"'),
            H("Cesar con k negativo", 'Cifrados.Cesar("abc", -3)', '"xyz"'),
            H("Cesar con k mayor que 26", 'Cifrados.Cesar("abc", 29)', '"def"'),
            H("Cesar con k = 26 no cambia nada", 'Cifrados.Cesar("Hola", 26)', '"Hola"'),
            H("Cesar con k negativo mayor que 26", 'Cifrados.Cesar("b", -27)', '"a"'),
            H("Cesar respeta dígitos, signos y la ñ", 'Cifrados.Cesar("ñandú 123 ¡ok!", 1)', '"ñboeú 123 ¡pl!"'),
            H("Cesar de un texto vacío", 'Cifrados.Cesar("", 5)', '""'),
            H("Descifrar es cifrar al revés", 'Cifrados.Cesar(Cifrados.Cesar("Secreto Z", 11), -11)', '"Secreto Z"'),
            H("EsAnagrama ignora mayúsculas", 'Cifrados.EsAnagrama("Listen", "SILENT")', "true"),
            H("EsAnagrama distingue las cantidades de letras", 'Cifrados.EsAnagrama("abc", "abcc")', "false"),
            H("EsAnagrama con letras distintas", 'Cifrados.EsAnagrama("hola", "halo!")', "false"),
            H("EsAnagrama de dos textos vacíos", 'Cifrados.EsAnagrama("", "")', "true"),
            H("EsAnagrama ignora los espacios", 'Cifrados.EsAnagrama("a b", "ba")', "true"),
            H("AgruparAnagramas agrupa en orden de aparición",
              'Cifrados.AgruparAnagramas(new[] { "roma", "sol", "amor", "los", "ramo", "luz" })',
              'new[] { new[] { "roma", "amor", "ramo" }, new[] { "sol", "los" }, new[] { "luz" } }'),
            H("AgruparAnagramas conserva la forma original", 'Cifrados.AgruparAnagramas(new[] { "Roma", "amor" })', 'new[] { new[] { "Roma", "amor" } }'),
            H("AgruparAnagramas sin anagramas", 'Cifrados.AgruparAnagramas(new[] { "a", "b" })', 'new[] { new[] { "a" }, new[] { "b" } }'),
            H("AgruparAnagramas de un arreglo vacío", "Cifrados.AgruparAnagramas(new string[0]).Count", "0"),
            H("AgruparAnagramas con palabras repetidas", 'Cifrados.AgruparAnagramas(new[] { "ab", "ba", "ab" })', 'new[] { new[] { "ab", "ba", "ab" } }'),
        ],
    ),
    "D5": dict(
        requires="public class Biblioteca con Agregar, Prestar, Devolver, Prestados y Disponibles",
        harness=[
            "var __b = new Biblioteca();",
            H("Agregar un libro nuevo devuelve true", '__b.Agregar("Zorro")', "true", oculta=False),
            H("Agregar un título repetido devuelve false", '__b.Agregar("Zorro")', "false", oculta=False),
            H("Agregar más libros", '__b.Agregar("Anillo") && __b.Agregar("Mapa") && __b.Agregar("Brujula")', "true"),
            H("Disponibles en orden alfabético", "__b.Disponibles()", 'new[] { "Anillo", "Brujula", "Mapa", "Zorro" }', oculta=False),
            H("Prestar un libro disponible", '__b.Prestar("ana", "Mapa")', "true"),
            H("El libro prestado ya no está disponible", "__b.Disponibles()", 'new[] { "Anillo", "Brujula", "Zorro" }'),
            H("No se presta un libro ya prestado", '__b.Prestar("luis", "Mapa")', "false"),
            H("No se presta un libro que no existe", '__b.Prestar("ana", "Fantasma")', "false"),
            H("Segundo préstamo del mismo socio", '__b.Prestar("ana", "Anillo")', "true"),
            H("Un socio no puede tener más de 2 libros", '__b.Prestar("ana", "Zorro")', "false"),
            H("Un libro rechazado sigue disponible", "__b.Disponibles()", 'new[] { "Brujula", "Zorro" }'),
            H("Otro socio sí puede pedirlo", '__b.Prestar("luis", "Zorro")', "true"),
            H("Prestados en el orden en que se pidieron", '__b.Prestados("ana")', 'new[] { "Mapa", "Anillo" }'),
            H("Prestados de un socio sin libros", '__b.Prestados("nadie")', "new string[0]"),
            H("Prestados devuelve una copia",
              '((Func<int>)(() => { __b.Prestados("ana").Clear(); return __b.Prestados("ana").Count; }))()', "2"),
            H("Devolver un libro que el socio no tiene", '__b.Devolver("luis", "Mapa")', "false"),
            H("Devolver un libro que no existe", '__b.Devolver("ana", "Fantasma")', "false"),
            H("Devolver un libro propio", '__b.Devolver("ana", "Mapa")', "true"),
            H("Devolver dos veces falla", '__b.Devolver("ana", "Mapa")', "false"),
            H("Tras devolver, el socio puede pedir otro", '__b.Prestar("ana", "Brujula")', "true"),
            H("Prestados tras devolver", '__b.Prestados("ana")', 'new[] { "Anillo", "Brujula" }'),
            H("Disponibles al final", "__b.Disponibles()", 'new[] { "Mapa" }'),
            H("Una biblioteca nueva no tiene libros", "new Biblioteca().Disponibles()", "new string[0]"),
        ],
    ),
    "D6": dict(
        requires="public static class Ventas con TotalPorProducto, LineasInvalidas y Top",
        harness=[
            H("TotalPorProducto suma sin distinguir mayúsculas", 'Ventas.TotalPorProducto(%s)["mouse"]' % _VENTAS, "37.5", oculta=False),
            H("LineasInvalidas cuenta las líneas rotas", "Ventas.LineasInvalidas(%s)" % _VENTAS, "6", oculta=False),
            H("TotalPorProducto de Teclado", 'Ventas.TotalPorProducto(%s)["teclado"]' % _VENTAS, "30"),
            H("TotalPorProducto recorta los espacios del nombre", 'Ventas.TotalPorProducto(%s)["cable"]' % _VENTAS, "6"),
            H("TotalPorProducto tiene solo los productos válidos", "Ventas.TotalPorProducto(%s).Count" % _VENTAS, "3"),
            H("Top 2 por total", "Ventas.Top(%s, 2)" % _VENTAS, 'new[] { "mouse", "teclado" }'),
            H("Top con n mayor que los productos", "Ventas.Top(%s, 10)" % _VENTAS, 'new[] { "mouse", "teclado", "cable" }'),
            H("Top con n = 0 es vacío", "Ventas.Top(%s, 0)" % _VENTAS, "new string[0]"),
            H("Top con n negativo es vacío", "Ventas.Top(%s, -3)" % _VENTAS, "new string[0]"),
            H("Top en empate ordena por nombre", 'Ventas.Top(new[] { "b;1;10", "a;2;5" }, 2)', 'new[] { "a", "b" }'),
            H("Sin líneas, sin productos", "Ventas.TotalPorProducto(new string[0]).Count", "0"),
            H("Sin líneas, 0 inválidas", "Ventas.LineasInvalidas(new string[0])", "0"),
            H("Una línea vacía es inválida", 'Ventas.LineasInvalidas(new[] { "" })', "1"),
            H("Un precio con letras es inválido", 'Ventas.LineasInvalidas(new[] { "a;1;abc" })', "1"),
            H("Una cantidad decimal es inválida", 'Ventas.LineasInvalidas(new[] { "a;1.5;3" })', "1"),
            H("Un precio de 0 es inválido", 'Ventas.LineasInvalidas(new[] { "a;1;0" })', "1"),
            H("Líneas válidas no cuentan como inválidas", 'Ventas.LineasInvalidas(new[] { "a;1;3", "b;2;0.5" })', "0"),
            H("Totales con decimales", 'Ventas.TotalPorProducto(new[] { "x;3;0.1", "X;1;0.7" })["x"]', "1.0"),
        ],
    ),
    "D7": dict(
        requires="public record Resultado(int Id, bool Ok, string Detalle) y public static class Resiliencia con ReintentarAsync<T> y ProcesarAsync",
        harness=[
            H("ReintentarAsync devuelve el resultado al primer intento", "Resiliencia.ReintentarAsync(n => Task.FromResult(n * 10), 3)", "10", oculta=False),
            H("ReintentarAsync reintenta hasta tener éxito",
              'Resiliencia.ReintentarAsync(n => n < 3 ? Task.FromException<string>(new Exception("boom")) : Task.FromResult("ok" + n), 5)', '"ok3"', oculta=False),
            H("ReintentarAsync no vuelve a llamar tras un éxito",
              "((Func<int>)(() => { int c = 0; Resiliencia.ReintentarAsync(n => { c++; return Task.FromResult(n); }, 5).GetAwaiter().GetResult(); return c; }))()", "1"),
            H("ReintentarAsync llama exactamente las veces permitidas",
              "((Func<int>)(() => { int c = 0; try { Resiliencia.ReintentarAsync<string>(n => { c++; throw new Exception(\"x\"); }, 4).GetAwaiter().GetResult(); } catch { } return c; }))()", "4"),
            H("ReintentarAsync cuenta los intentos hasta el éxito",
              "((Func<int>)(() => { int c = 0; Resiliencia.ReintentarAsync(n => { c++; return n == 2 ? Task.FromResult(1) : Task.FromException<int>(new Exception(\"f\")); }, 9).GetAwaiter().GetResult(); return c; }))()", "2"),
            H("Si se agotan los intentos, el mensaje trae el último error",
              '__fallo(() => Resiliencia.ReintentarAsync<int>(n => throw new Exception("boom " + n), 3).GetAwaiter().GetResult())', '"Falló tras 3 intentos: boom 3"'),
            H("Si se agotan, lanza InvalidOperationException",
              "((Func<string>)(() => { try { Resiliencia.ReintentarAsync<int>(n => throw new Exception(\"b\"), 2).GetAwaiter().GetResult(); return \"no\"; } catch (Exception e) { return e.GetType().Name; } }))()",
              '"InvalidOperationException"'),
            H("Con tareas fallidas (no solo lanzadas) también reintenta",
              '__fallo(() => Resiliencia.ReintentarAsync<int>(n => Task.FromException<int>(new Exception("e" + n)), 2).GetAwaiter().GetResult())', '"Falló tras 2 intentos: e2"'),
            H('Con 0 intentos lanza "Intentos inválidos"', "__fallo(() => Resiliencia.ReintentarAsync(n => Task.FromResult(1), 0).GetAwaiter().GetResult())", '"Intentos inválidos"'),
            H("Con un solo intento y éxito devuelve el valor", 'Resiliencia.ReintentarAsync(n => Task.FromResult("listo"), 1)', '"listo"'),
            H("ProcesarAsync devuelve un Resultado por id y captura los fallos",
              'Resiliencia.ProcesarAsync(new[] { 1, 2, 3 }, async id => { await Task.Delay(10); if (id == 2) throw new Exception("falla 2"); return "dato" + id; })',
              'new[] { new Resultado(1, true, "dato1"), new Resultado(2, false, "falla 2"), new Resultado(3, true, "dato3") }', oculta=False),
            H("ProcesarAsync con una lista vacía", "Resiliencia.ProcesarAsync(new int[0], async id => \"x\")", "new Resultado[0]"),
            H("ProcesarAsync lanza todo a la vez (4 operaciones de 100 ms en menos de 300 ms)",
              "((Func<bool>)(() => { var sw = System.Diagnostics.Stopwatch.StartNew(); Resiliencia.ProcesarAsync(new[] { 1, 2, 3, 4 }, async id => { await Task.Delay(100); return \"x\"; }).GetAwaiter().GetResult(); return sw.ElapsedMilliseconds < 300; }))()", "true"),
            H("ProcesarAsync conserva el orden aunque terminen al revés",
              'Resiliencia.ProcesarAsync(new[] { 1, 2, 3 }, async id => { await Task.Delay(120 - id * 30); return "r" + id; })',
              'new[] { new Resultado(1, true, "r1"), new Resultado(2, true, "r2"), new Resultado(3, true, "r3") }'),
            H("ProcesarAsync captura los fallos lanzados de inmediato",
              'Resiliencia.ProcesarAsync(new[] { 7 }, id => throw new InvalidOperationException("no hay luz"))', 'new[] { new Resultado(7, false, "no hay luz") }'),
            H("ProcesarAsync no lanza aunque todas fallen",
              'Resiliencia.ProcesarAsync(new[] { 1, 2 }, async id => { await Task.Delay(5); throw new Exception("mal"); })',
              'new[] { new Resultado(1, false, "mal"), new Resultado(2, false, "mal") }'),
            H("Resultado es un record (igualdad por valor)", 'new Resultado(1, true, "a") == new Resultado(1, true, "a")', "true"),
        ],
    ),
    "D8": dict(
        requires="public class CacheLru<TClave, TValor> con Poner, Obtener, Contiene, ObtenerOCrear, Claves y Count",
        harness=[
            "var __c = new CacheLru<int, string>(2);",
            "__c.Poner(1, \"a\"); __c.Poner(2, \"b\");",
            H("Count tras dos Poner", "__c.Count", "2", oculta=False),
            H("Obtener devuelve el valor", "__c.Obtener(1)", '"a"', oculta=False),
            H("Obtener marca la clave como la más reciente", "__c.Claves()", "new[] { 1, 2 }"),
            "__c.Poner(3, \"c\");",
            H("Al llenarse se elimina la menos reciente (la 2)", "__c.Contiene(2)", "false"),
            H("Las demás siguen", "__c.Contiene(1) && __c.Contiene(3)", "true"),
            H("Claves de la más reciente a la menos", "__c.Claves()", "new[] { 3, 1 }"),
            H("Count nunca pasa de la capacidad", "__c.Count", "2"),
            H("Poner sobre una clave existente la reemplaza sin eliminar nada",
              "((Func<string>)(() => { var x = new CacheLru<int, string>(2); x.Poner(1, \"a\"); x.Poner(2, \"b\"); x.Poner(1, \"z\"); return x.Obtener(1) + x.Count + string.Join(\"\", x.Claves()); }))()", '"z212"'),
            H("Reemplazar una clave la marca como reciente",
              "((Func<bool>)(() => { var x = new CacheLru<int, string>(2); x.Poner(1, \"a\"); x.Poner(2, \"b\"); x.Poner(1, \"z\"); x.Poner(3, \"c\"); return x.Contiene(1) && !x.Contiene(2); }))()", "true"),
            H("Contiene no cuenta como uso",
              "((Func<bool>)(() => { var x = new CacheLru<int, string>(2); x.Poner(1, \"a\"); x.Poner(2, \"b\"); x.Contiene(1); x.Poner(3, \"c\"); return x.Contiene(1); }))()", "false"),
            H('Obtener de una clave ausente lanza "Clave no encontrada"', "__fallo(() => __c.Obtener(99))", '"Clave no encontrada"'),
            H("Obtener ausente lanza KeyNotFoundException",
              "((Func<string>)(() => { try { __c.Obtener(99); return \"no\"; } catch (Exception e) { return e.GetType().Name; } }))()", '"KeyNotFoundException"'),
            H('Capacidad 0 lanza "Capacidad inválida"', "__fallo(() => new CacheLru<int, int>(0))", '"Capacidad inválida"'),
            H("Capacidad negativa lanza error", "__fallo(() => new CacheLru<int, int>(-1))", '"Capacidad inválida"'),
            H("Con capacidad 1 solo queda el último",
              "((Func<string>)(() => { var x = new CacheLru<string, int>(1); x.Poner(\"a\", 1); x.Poner(\"b\", 2); return x.Contiene(\"a\") + \"-\" + x.Obtener(\"b\"); }))()", '"False-2"'),
            H("Funciona con claves de texto y valores de lista",
              "((Func<int>)(() => { var x = new CacheLru<string, List<int>>(2); x.Poner(\"k\", new List<int> { 1, 2, 3 }); return x.Obtener(\"k\").Count; }))()", "3"),
            H("ObtenerOCrear calcula una vez y reutiliza",
              "((Func<int>)(() => { var x = new CacheLru<int, int>(2); int llamadas = 0; Func<int, int> f = k => { llamadas++; return k * 10; }; x.ObtenerOCrear(1, f); x.ObtenerOCrear(1, f); x.ObtenerOCrear(2, f); return llamadas; }))()", "2"),
            H("ObtenerOCrear devuelve el valor creado", "new CacheLru<int, int>(2).ObtenerOCrear(5, k => k * 10)", "50"),
            H("ObtenerOCrear también expulsa al menos reciente",
              "((Func<bool>)(() => { var x = new CacheLru<int, int>(1); x.ObtenerOCrear(1, k => k); x.ObtenerOCrear(2, k => k); return x.Contiene(1); }))()", "false"),
            H("ObtenerOCrear con una clave existente la marca como reciente",
              "((Func<string>)(() => { var x = new CacheLru<int, int>(3); x.Poner(1, 1); x.Poner(2, 2); x.Poner(3, 3); x.ObtenerOCrear(1, k => 0); return string.Join(\",\", x.Claves()); }))()", '"1,3,2"'),
        ],
    ),
})
