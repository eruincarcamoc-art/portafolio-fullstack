# -*- coding: utf-8 -*-
"""Pruebas automáticas de cada misión y desafío de Python.

Cada entrada de TESTS[id] puede tener:
  stdout   : casos {stdin, asserts:[(etiqueta, tipo, argumento)]} que ejecutan el programa con esa entrada.
             tipos: regex | lines | min_lines | digit_lines
  harness  : lista de comprobaciones (etiqueta, expresión Python, valor esperado como literal Python) o textos con una
             instrucción de preparación (por ejemplo "__c = Cuenta('Ana')"). main.py se carga con __name__ == "__aprende__"
             (los bloques `if __name__ == "__main__":` no corren), con print silenciado y stdin vacío. Los decimales se
             comparan con tolerancia 1e-6. Las variables auxiliares empiezan con `__`.
  requires : lo que debe definir el código; se muestra si falta.
  strict   : si es True, las "revisiones de estructura" también bloquean la aprobación.
Las etiquetas que empiezan con "🔒 " son pruebas ocultas: el runner no muestra su detalle.
"""
import json
import re

LOCK = "\U0001F512 "

# Auxiliares para comprobar errores: devuelven el nombre del error o su mensaje.
ERR_TIPO = ("def __tipo_error(f):\n    try:\n        f()\n        return 'no lanzó error'\n"
            "    except Exception as e:\n        return type(e).__name__")
ERR_MSG = ("def __msg_error(f):\n    try:\n        f()\n        return 'no lanzó error'\n"
           "    except Exception as e:\n        return str(e)")


def H(label, expr, esperado, oculta=True):
    """Prueba de harness; por defecto oculta (🔒)."""
    return ((LOCK if oculta else "") + label, expr, esperado)


def R(label, patron, oculta=True):
    """Aserción de salida por expresión regular (multilínea)."""
    return ((LOCK if oculta else "") + label, "regex", patron)


def L(label, lineas, oculta=True):
    """Aserción de salida exacta por líneas."""
    return ((LOCK if oculta else "") + label, "lines", lineas)


def linea(texto):
    return r"^" + re.escape(texto) + r"$"


# ------------------------------------------------------------------ casos de entrada/salida
def caso_agente(nombre, meta, visibles=0):
    esperado = ["Hola, " + nombre, "Meta: " + meta, nombre + " -> " + meta, "Letras en tu nombre: %d" % len(nombre)]
    return dict(stdin="%s\n%s\n" % (nombre, meta),
                asserts=[R("Agente %s: %s" % (nombre, e.split(":")[0].split(" ")[0]), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_factura(precio, uds, visibles=0):
    sub = float(precio) * uds
    iva = sub * 0.15
    tot = sub + iva
    esperado = ["Subtotal: %r" % sub, "IVA: %r" % iva, "Total: %r" % tot, "Cada unidad cuesta: %r" % (tot / uds)]
    return dict(stdin="%s\n%s\n" % (precio, uds),
                asserts=[R("Compra %sx%s: %s" % (precio, uds, e.split(":")[0]), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_celsius(c, oculta=True):
    f = float(c) * 9 / 5 + 32
    k = float(c) + 273.15
    return dict(stdin="%s\n" % c, asserts=[
        R("%s °C en Fahrenheit y Kelvin" % c, linea("%r°C = %r°F = %r K" % (float(c), f, k)), oculta)])


def dias(mes, anio):
    if mes < 1 or mes > 12:
        return "Mes inválido"
    if mes == 2:
        return "Días: 29" if anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0) else "Días: 28"
    return "Días: 30" if mes in (4, 6, 9, 11) else "Días: 31"


def caso_dias(mes, anio, oculta=True):
    return dict(stdin="%d\n%d\n" % (mes, anio), asserts=[
        R("Mes %d del año %d" % (mes, anio), linea(dias(mes, anio)), oculta)])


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
    sal.append("Fizz: %d, Buzz: %d, FizzBuzz: %d" % (a, b, c))
    return sal


def caso_fizz(n, oculta=True):
    ls = fizz(n)
    asserts = [L("FizzBuzz hasta %d con su marcador" % n, ls, oculta)]
    if n == 0:
        asserts.append(R("Con n = 0 no se imprime ningún número", r"\A(?![\s\S]*^1$)"))
    return dict(stdin="%d\n" % n, asserts=asserts)


# ------------------------------------------------------------------ datos de los harness
def pedido(cliente, items):
    return json.dumps({"cliente": cliente, "items": items}, ensure_ascii=False)


def resumen(texto, esperado, etiqueta, oculta=True):
    return H(etiqueta, "resumen_pedido(%r)" % texto, esperado, oculta)


PEDIDO = pedido("Ana", [{"nombre": "Lápiz", "precio": 2.5, "cantidad": 4}, {"nombre": "Cuaderno", "precio": 8, "cantidad": 2}])


def pet(metodo, ruta, cuerpo=None):
    return "__api(%r, %r%s)" % (metodo, ruta, "" if cuerpo is None else ", %r" % (cuerpo,))


TESTS = {
    "1.1": dict(
        strict=True,
        stdout=[
            caso_agente("Ana", "construir un juego", visibles=2),
            caso_agente("Bartolomé", "ser maestro ninja"),
            caso_agente("Al", "volar"),
        ],
    ),
    "1.2": dict(
        strict=True,
        stdout=[
            caso_factura("12.5", 4, visibles=3),
            caso_factura("20", 3),
            caso_factura("4", 10),
            caso_factura("10", 2),
        ],
    ),
    "1.3": dict(
        strict=True,
        stdout=[
            caso_celsius("100", oculta=False),
            caso_celsius("0"),
            caso_celsius("-40"),
            caso_celsius("25"),
            caso_celsius("36.5"),
        ],
    ),
    "2.1": dict(
        strict=True,
        stdout=[
            caso_dias(2, 2024, oculta=False),
            caso_dias(1, 2024, oculta=False),
            caso_dias(2, 1900), caso_dias(2, 2000), caso_dias(2, 2100), caso_dias(2, 2023),
            caso_dias(4, 2023), caso_dias(11, 2024), caso_dias(12, 2023),
            caso_dias(0, 2024), caso_dias(13, 2024), caso_dias(-3, 2024),
        ],
    ),
    "2.2": dict(
        strict=True,
        stdout=[
            caso_fizz(15, oculta=False),
            caso_fizz(30),
            caso_fizz(1),
            caso_fizz(0),
            caso_fizz(100),
        ],
    ),
    "3.1": dict(
        strict=True,
        requires="def es_primo(n)",
        harness=[H("es_primo(%d) es %s" % (n, r), "es_primo(%d)" % n, str(r), oculta=n not in (2, 17))
                 for n, r in [(0, False), (1, False), (2, True), (3, True), (4, False), (17, True), (25, False),
                              (29, True), (97, True), (100, False), (-7, False), (49, False), (91, False),
                              (7919, True), (7917, False), (-2, False)]],
        stdout=[dict(stdin="", asserts=[
            ("Imprime los primos hasta 30 (incluye el 29)", "regex", r"(?<!\d)29(?!\d)"),
            L("Imprime exactamente los 10 primos hasta 30", ["2", "3", "5", "7", "11", "13", "17", "19", "23", "29"]),
            R("No imprime el 25", r"\A(?![\s\S]*(?<!\d)25(?!\d))"),
            R("No imprime el 1 solo", r"\A(?![\s\S]*^1$)"),
        ])],
    ),
    "3.2": dict(
        requires="def mayor_menor(lista), def promedio(lista) y def invertir(lista)",
        harness=[
            H("mayor_menor([4, 9, 2, 7]) es (9, 2)", "mayor_menor([4, 9, 2, 7])", "(9, 2)", oculta=False),
            H("mayor_menor([5]) es (5, 5)", "mayor_menor([5])", "(5, 5)", oculta=False),
            H("mayor_menor con negativos", "mayor_menor([-3, -9, -1])", "(-1, -9)"),
            H("mayor_menor con repetidos", "mayor_menor([2, 2, 2])", "(2, 2)"),
            H("mayor_menor con decimales", "mayor_menor([1.5, 0.5, 1.0])", "(1.5, 0.5)"),
            H("promedio([4, 9, 2, 7]) es 5.5", "promedio([4, 9, 2, 7])", "5.5"),
            H("promedio([10]) es 10", "promedio([10])", "10"),
            H("promedio con negativos", "promedio([-2, 2])", "0"),
            H("promedio de dos enteros da decimal", "promedio([1, 2])", "1.5"),
            "__l = [3, 1, 2]",
            H("invertir([3, 1, 2]) es [2, 1, 3]", "invertir(__l)", "[2, 1, 3]"),
            H("invertir no modifica la lista original", "__l", "[3, 1, 2]"),
            H("invertir una lista vacía", "invertir([])", "[]"),
            H("invertir de textos", "invertir(['a', 'b', 'c', 'd'])", "['d', 'c', 'b', 'a']"),
            H("invertir devuelve una lista nueva", "invertir(__l) is not __l", "True"),
        ],
    ),
    "4.1": dict(
        requires="def es_palindromo(texto) y def iniciales(nombre)",
        harness=[
            H("es_palindromo('Anita lava la tina') es True", "es_palindromo('Anita lava la tina')", "True", oculta=False),
            H("es_palindromo('Hola') es False", "es_palindromo('Hola')", "False", oculta=False),
            H("es_palindromo con signos y mayúsculas", "es_palindromo('A man, a plan, a canal: Panama')", "True"),
            H("es_palindromo('') es True", "es_palindromo('')", "True"),
            H("es_palindromo de un solo carácter", "es_palindromo('x')", "True"),
            H("es_palindromo con números", "es_palindromo('12321')", "True"),
            H("casi palíndromo", "es_palindromo('abca')", "False"),
            H("es_palindromo ignora espacios", "es_palindromo('s o s')", "True"),
            H("iniciales('ana maria lopez') es 'A.M.L.'", "iniciales('ana maria lopez')", "'A.M.L.'"),
            H("iniciales('Luis') es 'L.'", "iniciales('Luis')", "'L.'"),
            H("iniciales ignora espacios de más", "iniciales('  juan   perez ')", "'J.P.'"),
            H("iniciales con tildes y ñ", "iniciales('ángel ñoño')", "'Á.Ñ.'"),
            H("iniciales de texto vacío", "iniciales('')", "''"),
        ],
    ),
    "4.2": dict(
        strict=True,
        requires="def pares(numeros), def cuadrados(numeros) y def sumar(numeros)",
        harness=[
            H("pares([1, 2, 3, 4, 5, 6]) es [2, 4, 6]", "pares([1, 2, 3, 4, 5, 6])", "[2, 4, 6]", oculta=False),
            H("cuadrados([1, 2, 3]) es [1, 4, 9]", "cuadrados([1, 2, 3])", "[1, 4, 9]", oculta=False),
            H("pares([1, 3]) es []", "pares([1, 3])", "[]"),
            H("pares con negativos y cero", "pares([-2, -1, 0, 1, 2])", "[-2, 0, 2]"),
            H("pares de una lista vacía", "pares([])", "[]"),
            H("pares conserva repetidos y orden", "pares([4, 4, 2, 4])", "[4, 4, 2, 4]"),
            H("cuadrados([]) es []", "cuadrados([])", "[]"),
            H("cuadrados con negativos", "cuadrados([-3, 2])", "[9, 4]"),
            H("cuadrados con decimales", "cuadrados([1.5])", "[2.25]"),
            H("sumar([1, 2, 3, 4]) es 10", "sumar([1, 2, 3, 4])", "10"),
            H("sumar([]) es 0", "sumar([])", "0"),
            H("sumar con negativos", "sumar([5, -5, 10])", "10"),
            H("sumar decimales", "sumar([2.5, 2.5])", "5"),
        ],
    ),
    "5.1": dict(
        requires="def contar_palabras(texto), def unicos(lista) y def ciudad_de(usuario)",
        harness=[
            H("contar_palabras cuenta sin importar mayúsculas", "contar_palabras('El gato y el perro y EL loro')",
              "{'el': 3, 'gato': 1, 'y': 2, 'perro': 1, 'loro': 1}", oculta=False),
            H("unicos conserva el orden", "unicos([3, 1, 3, 2, 1])", "[3, 1, 2]", oculta=False),
            H("contar_palabras('') es {}", "contar_palabras('')", "{}"),
            H("contar_palabras con una sola palabra repetida", "contar_palabras('a A a')", "{'a': 3}"),
            H("contar_palabras con espacios de más", "contar_palabras('  hola   mundo  hola ')", "{'hola': 2, 'mundo': 1}"),
            H("unicos de textos", "unicos(['a', 'b', 'a'])", "['a', 'b']"),
            H("unicos de lista vacía", "unicos([])", "[]"),
            H("unicos de todos iguales", "unicos([1, 1, 1])", "[1]"),
            H("unicos de textos con orden", "unicos(['b', 'a', 'b', 'c', 'a'])", "['b', 'a', 'c']"),
            "__u = [2, 2, 1]",
            H("unicos no modifica la original", "(unicos(__u), __u)", "([2, 1], [2, 2, 1])"),
            H("ciudad_de con ciudad", "ciudad_de({'direccion': {'ciudad': 'Quito'}})", "'Quito'"),
            H("ciudad_de sin dirección", "ciudad_de({'nombre': 'Ana'})", "'Desconocida'"),
            H("ciudad_de con dirección sin ciudad", "ciudad_de({'direccion': {}})", "'Desconocida'"),
            H("ciudad_de de un diccionario vacío", "ciudad_de({})", "'Desconocida'"),
            H("ciudad_de con más datos", "ciudad_de({'direccion': {'calle': 'X', 'ciudad': 'Lima'}})", "'Lima'"),
        ],
    ),
    "5.2": dict(
        strict=True,
        requires="def resumen_pedido(texto_json) y def pedido_a_json(cliente, total)",
        harness=[
            resumen(PEDIDO, "{'cliente': 'Ana', 'unidades': 6, 'total': 26.0}", "resumen_pedido suma unidades y total", oculta=False),
            resumen(pedido("Luis", []), "{'cliente': 'Luis', 'unidades': 0, 'total': 0}", "resumen_pedido sin items", oculta=False),
            resumen(pedido("José", [{"nombre": "Té", "precio": 3, "cantidad": 1}]),
                    "{'cliente': 'José', 'unidades': 1, 'total': 3}", "resumen_pedido con un item y tildes"),
            resumen(pedido("Eva", [{"nombre": "A", "precio": 10, "cantidad": 3}, {"nombre": "B", "precio": 0.5, "cantidad": 4},
                                   {"nombre": "C", "precio": 1, "cantidad": 1}]),
                    "{'cliente': 'Eva', 'unidades': 8, 'total': 33.0}", "resumen_pedido con tres items"),
            resumen(pedido("Íñigo", [{"nombre": "X", "precio": 5, "cantidad": 0}]),
                    "{'cliente': 'Íñigo', 'unidades': 0, 'total': 0}", "resumen_pedido con cantidad cero"),
            H("pedido_a_json devuelve texto JSON", "pedido_a_json('Ana', 15.5)", "'{\"cliente\": \"Ana\", \"total\": 15.5}'", oculta=False),
            H("pedido_a_json conserva las tildes", "pedido_a_json('José', 1)", "'{\"cliente\": \"José\", \"total\": 1}'"),
            H("pedido_a_json conserva la ñ", "pedido_a_json('Íñigo', 0)", "'{\"cliente\": \"Íñigo\", \"total\": 0}'"),
            H("pedido_a_json devuelve un texto, no un diccionario", "isinstance(pedido_a_json('A', 1), str)", "True"),
            H("pedido_a_json se puede leer de vuelta", "__import__('json').loads(pedido_a_json('Eva', 3.5))",
              "{'cliente': 'Eva', 'total': 3.5}"),
        ],
    ),
    "6.1": dict(
        requires="class CuentaBancaria con __init__(titular, saldo_inicial=0), saldo (property), depositar, retirar y __str__",
        harness=[
            "__c = CuentaBancaria('Ana', 100)",
            H("saldo inicial es 100", "__c.saldo", "100", oculta=False),
            H("depositar(50) devuelve True", "__c.depositar(50)", "True", oculta=False),
            H("el saldo ahora es 150", "__c.saldo", "150"),
            H("depositar(-5) devuelve False", "__c.depositar(-5)", "False"),
            H("depositar(0) devuelve False", "__c.depositar(0)", "False"),
            H("el saldo sigue en 150 tras depósitos inválidos", "__c.saldo", "150"),
            H("retirar(30) devuelve True", "__c.retirar(30)", "True"),
            H("retirar(500) devuelve False", "__c.retirar(500)", "False"),
            H("retirar(0) devuelve False", "__c.retirar(0)", "False"),
            H("retirar(-10) devuelve False", "__c.retirar(-10)", "False"),
            H("el saldo queda en 120", "__c.saldo", "120"),
            H("str(cuenta) es 'Ana: $120.00'", "str(__c)", "'Ana: $120.00'"),
            H("retirar todo el saldo es válido", "__c.retirar(120)", "True"),
            H("el saldo llega a 0", "__c.saldo", "0"),
            H("saldo_inicial por defecto es 0", "CuentaBancaria('Luis').saldo", "0"),
            H("str con saldo cero", "str(CuentaBancaria('Luis'))", "'Luis: $0.00'"),
            "__d = CuentaBancaria('Eva', 10)",
            "__d.depositar(0.5)",
            H("str con centavos", "str(__d)", "'Eva: $10.50'"),
            H("cada cuenta tiene su propio saldo", "(CuentaBancaria('A', 5).saldo, CuentaBancaria('B', 7).saldo)", "(5, 7)"),
            ERR_TIPO,
            H("saldo es de solo lectura", "__tipo_error(lambda: setattr(__c, 'saldo', 5))", "'AttributeError'"),
        ],
    ),
    "6.2": dict(
        requires="class Figura, class Circulo(radio), class Cuadrado(lado) (hijas de Figura) y def area_total(figuras)",
        harness=[
            ERR_TIPO,
            H("Cuadrado(3).area() es 9", "Cuadrado(3).area()", "9", oculta=False),
            H("Circulo(1).area() es pi", "Circulo(1).area()", "3.141592653589793", oculta=False),
            H("Circulo(2).area() es 4 pi", "Circulo(2).area()", "12.566370614359172"),
            H("Cuadrado(0).area() es 0", "Cuadrado(0).area()", "0"),
            H("Circulo(0).area() es 0", "Circulo(0).area()", "0"),
            H("Cuadrado con decimales", "Cuadrado(1.5).area()", "2.25"),
            H("Circulo hereda de Figura", "isinstance(Circulo(1), Figura)", "True"),
            H("Cuadrado hereda de Figura", "issubclass(Cuadrado, Figura)", "True"),
            H("Cuadrado no es un Circulo", "isinstance(Cuadrado(1), Circulo)", "False"),
            H("Figura().area() lanza NotImplementedError", "__tipo_error(lambda: Figura().area())", "'NotImplementedError'"),
            H("area_total([Cuadrado(2), Cuadrado(3)]) es 13", "area_total([Cuadrado(2), Cuadrado(3)])", "13"),
            H("area_total mezcla figuras", "area_total([Cuadrado(1), Circulo(1)])", "4.141592653589793"),
            H("area_total([]) es 0", "area_total([])", "0"),
            H("area_total con una sola figura", "area_total([Cuadrado(5)])", "25"),
            H("area_total con tres figuras", "area_total([Circulo(2), Cuadrado(2), Cuadrado(1)])", "17.566370614359172"),
        ],
    ),
    "7.1": dict(
        requires="def leer_edad(texto) y def edad_segura(texto)",
        harness=[
            ERR_MSG, ERR_TIPO,
            H("leer_edad('25') es 25", "leer_edad('25')", "25", oculta=False),
            H("'abc' lanza el error de número", "__msg_error(lambda: leer_edad('abc'))", "'La edad debe ser un número'", oculta=False),
            H("leer_edad(' 30 ') es 30", "leer_edad(' 30 ')", "30"),
            H("'-5' lanza el error de rango", "__msg_error(lambda: leer_edad('-5'))", "'La edad debe estar entre 0 y 120'"),
            H("'200' lanza el error de rango", "__msg_error(lambda: leer_edad('200'))", "'La edad debe estar entre 0 y 120'"),
            H("el límite 0 es válido", "leer_edad('0')", "0"),
            H("el límite 120 es válido", "leer_edad('120')", "120"),
            H("121 está fuera de rango", "__msg_error(lambda: leer_edad('121'))", "'La edad debe estar entre 0 y 120'"),
            H("texto vacío no es número", "__msg_error(lambda: leer_edad(''))", "'La edad debe ser un número'"),
            H("un decimal no es entero", "__msg_error(lambda: leer_edad('3.5'))", "'La edad debe ser un número'"),
            H("el error es un ValueError", "__tipo_error(lambda: leer_edad('x'))", "'ValueError'"),
            H("edad_segura('40') es 40", "edad_segura('40')", "40"),
            H("edad_segura('x') es -1", "edad_segura('x')", "-1"),
            H("edad_segura('999') es -1", "edad_segura('999')", "-1"),
            H("edad_segura('') es -1", "edad_segura('')", "-1"),
            H("edad_segura('-1') es -1", "edad_segura('-1')", "-1"),
            H("edad_segura('0') es 0", "edad_segura('0')", "0"),
        ],
    ),
    "7.2": dict(
        strict=True,
        requires="def guardar_notas(ruta, notas), def leer_notas(ruta) y def agregar_nota(ruta, nota)",
        harness=[
            "guardar_notas('__notas.txt', [7, 8.5, 10])",
            H("leer_notas devuelve lo guardado como float", "leer_notas('__notas.txt')", "[7.0, 8.5, 10.0]", oculta=False),
            "agregar_nota('__notas.txt', 9)",
            H("agregar_nota añade al final", "leer_notas('__notas.txt')", "[7.0, 8.5, 10.0, 9.0]", oculta=False),
            "guardar_notas('__notas.txt', [5])",
            H("guardar_notas reemplaza el contenido", "leer_notas('__notas.txt')", "[5.0]"),
            H("un archivo que no existe da []", "leer_notas('__no_existe.txt')", "[]"),
            "open('__vacias.txt', 'w').write('6\\n\\n7\\n')",
            H("ignora las líneas vacías", "leer_notas('__vacias.txt')", "[6.0, 7.0]"),
            "guardar_notas('__n2.txt', [])",
            H("guardar una lista vacía deja []", "leer_notas('__n2.txt')", "[]"),
            "agregar_nota('__n3.txt', 4.5)",
            H("agregar_nota crea el archivo si no existe", "leer_notas('__n3.txt')", "[4.5]"),
            "guardar_notas('__n4.txt', [1, 2, 3])",
            H("guarda una nota por línea", "open('__n4.txt', encoding='utf-8').read().split()", "['1', '2', '3']"),
            "agregar_nota('__n4.txt', 4)",
            "agregar_nota('__n4.txt', 5)",
            H("varios agregar seguidos", "leer_notas('__n4.txt')", "[1.0, 2.0, 3.0, 4.0, 5.0]"),
            H("leer_notas no altera el archivo", "leer_notas('__n4.txt') == leer_notas('__n4.txt')", "True"),
        ],
    ),
    "8.1": dict(
        requires="def dias_entre(fecha1, fecha2), def dia_semana(fecha) y def mas_comunes(palabras, n)",
        harness=[
            H("dias_entre del 1-ene al 1-mar de 2024 es 60", "dias_entre('2024-01-01', '2024-03-01')", "60", oculta=False),
            H("2024-01-01 fue lunes", "dia_semana('2024-01-01')", "'lunes'", oculta=False),
            H("dias_entre en año no bisiesto", "dias_entre('2023-01-01', '2023-03-01')", "59"),
            H("dias_entre con fechas invertidas es negativo", "dias_entre('2024-03-01', '2024-01-01')", "-60"),
            H("dias_entre misma fecha es 0", "dias_entre('2024-05-05', '2024-05-05')", "0"),
            H("dias_entre cruza el año", "dias_entre('2023-12-31', '2024-01-01')", "1"),
            H("dias_entre cruza el 29 de febrero", "dias_entre('2024-02-28', '2024-03-01')", "2"),
            H("2026-01-01 es jueves", "dia_semana('2026-01-01')", "'jueves'"),
            H("2025-03-01 es sábado", "dia_semana('2025-03-01')", "'sábado'"),
            H("2024-03-03 es domingo", "dia_semana('2024-03-03')", "'domingo'"),
            H("2024-01-03 es miércoles", "dia_semana('2024-01-03')", "'miércoles'"),
            H("2000-02-29 fue martes", "dia_semana('2000-02-29')", "'martes'"),
            H("mas_comunes devuelve las 2 más frecuentes", "mas_comunes(['a', 'b', 'a', 'c', 'a', 'b'], 2)", "[('a', 3), ('b', 2)]"),
            H("mas_comunes con n = 1", "mas_comunes(['x', 'y', 'y'], 1)", "[('y', 2)]"),
            H("mas_comunes con lista vacía", "mas_comunes([], 3)", "[]"),
            H("mas_comunes con n mayor que las palabras distintas", "mas_comunes(['a', 'b'], 5)", "[('a', 1), ('b', 1)]"),
            H("mas_comunes con n = 0", "mas_comunes(['a', 'a'], 0)", "[]"),
            H("mas_comunes es sensible a mayúsculas", "mas_comunes(['a', 'A', 'a'], 1)", "[('a', 2)]"),
        ],
    ),
    "8.2": dict(
        requires="def crear_api() que devuelva manejar(metodo, ruta, cuerpo=None)",
        harness=[
            "__api = crear_api()",
            H("GET /productos responde 200", pet("GET", "/productos") + "['status']", "200", oculta=False),
            H("GET /productos trae 2 productos", "len(%s['body'])" % pet("GET", "/productos"), "2", oculta=False),
            H("GET /productos/2 trae el Mouse", pet("GET", "/productos/2") + "['body']", "{'id': 2, 'nombre': 'Mouse', 'precio': 12}"),
            H("GET /productos/1 trae el Teclado", pet("GET", "/productos/1") + "['body']", "{'id': 1, 'nombre': 'Teclado', 'precio': 30}"),
            H("GET /productos/99 responde 404", pet("GET", "/productos/99") + "['status']", "404"),
            H("GET /productos/abc responde 404", pet("GET", "/productos/abc") + "['status']", "404"),
            "__r = __api('POST', '/productos', {'nombre': 'Monitor', 'precio': 150})",
            H("POST válido responde 201", "__r['status']", "201"),
            H("POST devuelve el producto con id 3", "__r['body']", "{'id': 3, 'nombre': 'Monitor', 'precio': 150}"),
            H("Después del POST hay 3 productos", "len(__api('GET', '/productos')['body'])", "3"),
            H("El producto nuevo se puede consultar", pet("GET", "/productos/3") + "['status']", "200"),
            "__r2 = __api('POST', '/productos', {'nombre': 'Cable', 'precio': 9.5})",
            H("Un precio decimal es válido y el id sigue", "(__r2['status'], __r2['body']['id'])", "(201, 4)"),
            H("POST sin nombre responde 400", pet("POST", "/productos", {"precio": 5}) + "['status']", "400"),
            H("POST con nombre vacío responde 400", pet("POST", "/productos", {"nombre": "", "precio": 5}) + "['status']", "400"),
            H("POST con precio 0 responde 400", pet("POST", "/productos", {"nombre": "Gratis", "precio": 0}) + "['status']", "400"),
            H("POST con precio negativo responde 400", pet("POST", "/productos", {"nombre": "X", "precio": -5}) + "['status']", "400"),
            H("POST con precio de texto responde 400", pet("POST", "/productos", {"nombre": "X", "precio": "caro"}) + "['status']", "400"),
            H("POST sin cuerpo responde 400", pet("POST", "/productos") + "['status']", "400"),
            H("Los POST inválidos no agregan nada", "len(__api('GET', '/productos')['body'])", "4"),
            H("Otra ruta responde 404", pet("DELETE", "/usuarios") + "['status']", "404"),
            H("DELETE /productos responde 404", pet("DELETE", "/productos") + "['status']", "404"),
            H("GET a una ruta desconocida responde 404", pet("GET", "/otra") + "['status']", "404"),
            H("Cada servidor tiene sus propios datos", "len(crear_api()('GET', '/productos')['body'])", "2"),
        ],
    ),
    "8.3": dict(
        requires="class GestorTareas con agregar, completar, pendientes y listar",
        harness=[
            "__g = GestorTareas()",
            H("un gestor nuevo no tiene pendientes", "(__g.pendientes(), __g.listar())", "(0, [])", oculta=False),
            H("agregar('A') devuelve 1", "__g.agregar('A')", "1", oculta=False),
            H("agregar('B') devuelve 2", "__g.agregar('B')", "2"),
            H("agregar('C') devuelve 3", "__g.agregar('C')", "3"),
            H("completar(1) devuelve True", "__g.completar(1)", "True"),
            H("completar(5) devuelve False", "__g.completar(5)", "False"),
            H("completar(0) devuelve False", "__g.completar(0)", "False"),
            H("completar dos veces la misma tarea sigue siendo True", "__g.completar(1)", "True"),
            H("pendientes() es 2", "__g.pendientes()", "2"),
            H("listar() marca las hechas", "__g.listar()", "['[x] A', '[ ] B', '[ ] C']"),
            H("completar(3) y el conteo baja", "(__g.completar(3), __g.pendientes())", "(True, 1)"),
            H("listar conserva el orden", "__g.listar()", "['[x] A', '[ ] B', '[x] C']"),
            H("cada gestor es independiente", "GestorTareas().pendientes()", "0"),
        ],
        stdout=[
            dict(stdin="1\nComprar pan\n1\nEstudiar Python\n3\n1\n2\n0\n", asserts=[
                ("Lista la tarea completada: [x] Comprar pan", "regex", r"\[x\]\s*Comprar pan"),
                ("Lista la tarea pendiente: [ ] Estudiar Python", "regex", r"\[ \]\s*Estudiar Python"),
                R("Avisa que completó la tarea", r"^Completada$"),
                R("Al final imprime Pendientes: 1", r"^Pendientes: 1$"),
            ]),
            dict(stdin="1\nLeer\n2\n", asserts=[
                ("Termina solo cuando se acaba la entrada", "regex", r"\[ \]\s*Leer"),
                R("Al acabarse la entrada imprime Pendientes: 1", r"^Pendientes: 1$"),
            ]),
            dict(stdin="1\nA\n3\n9\n3\nabc\n0\n", asserts=[
                R("Un id que no existe: No existe esa tarea", r"^No existe esa tarea$"),
                R("Un id que no es número no rompe el programa", r"(?s)No existe esa tarea.*No existe esa tarea"),
                R("Pendientes: 1 tras ids inválidos", r"^Pendientes: 1$"),
            ]),
            dict(stdin="0\n", asserts=[
                R("Sin tareas: Pendientes: 0", r"^Pendientes: 0$"),
            ]),
        ],
    ),
}


# ------------------------------------------------------------------ desafíos de la semana (D1-D8)
def seg(t):
    return ["%d d %d h %d m %d s" % (t // 86400, t % 86400 // 3600, t % 3600 // 60, t % 60),
            "Minutos totales: %r" % (t / 60)]


def collatz(n):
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


def banco_ref(entrada):
    """Referencia independiente del mini-banco: devuelve las líneas esperadas."""
    cuentas, out = {}, []

    def num(t):
        try:
            v = float(t)
        except ValueError:
            return None
        return v if v == v and abs(v) != float("inf") else None

    for linea in entrada:
        p = linea.split()
        if not p:
            continue
        c, a = p[0].upper(), p[1:]
        if c == "FIN":
            break
        if c == "CREAR":
            if len(a) != 2: out.append("ERROR: argumentos")
            elif a[0] in cuentas: out.append("ERROR: ya existe")
            elif num(a[1]) is None or num(a[1]) < 0: out.append("ERROR: monto inválido")
            else: cuentas[a[0]] = num(a[1]); out.append("OK")
        elif c in ("DEPOSITAR", "RETIRAR"):
            if len(a) != 2: out.append("ERROR: argumentos")
            elif a[0] not in cuentas: out.append("ERROR: no existe")
            elif num(a[1]) is None or num(a[1]) <= 0: out.append("ERROR: monto inválido")
            elif c == "RETIRAR" and num(a[1]) > cuentas[a[0]]: out.append("ERROR: saldo insuficiente")
            else:
                cuentas[a[0]] += num(a[1]) * (1 if c == "DEPOSITAR" else -1); out.append("OK")
        elif c == "TRANSFERIR":
            if len(a) != 3: out.append("ERROR: argumentos")
            elif a[0] not in cuentas or a[1] not in cuentas: out.append("ERROR: no existe")
            elif a[0] == a[1]: out.append("ERROR: misma cuenta")
            elif num(a[2]) is None or num(a[2]) <= 0: out.append("ERROR: monto inválido")
            elif num(a[2]) > cuentas[a[0]]: out.append("ERROR: saldo insuficiente")
            else:
                cuentas[a[0]] -= num(a[2]); cuentas[a[1]] += num(a[2]); out.append("OK")
        elif c == "SALDO":
            if len(a) != 1: out.append("ERROR: argumentos")
            elif a[0] not in cuentas: out.append("ERROR: no existe")
            else: out.append("%s: %.2f" % (a[0], cuentas[a[0]]))
        elif c == "RESUMEN":
            if a: out.append("ERROR: argumentos")
            else:
                for n, s in sorted(cuentas.items(), key=lambda kv: (-kv[1], kv[0])):
                    out.append("%s: %.2f" % (n, s))
                out.append("Total: %.2f" % sum(cuentas.values()))
        else:
            out.append("ERROR: comando desconocido")
    out.append("Fin del programa")
    return out


def caso_banco(entrada, etiqueta, oculta=True):
    return dict(stdin="\n".join(entrada) + "\n", asserts=[L(etiqueta, banco_ref(entrada), oculta)])


def ventas_py(datos, esperado, etiqueta, oculta=True):
    return H(etiqueta, "procesar_ventas(%r)" % json.dumps(datos, ensure_ascii=False), esperado, oculta)


V = lambda v, m, f: {"vendedor": v, "monto": m, "fecha": f}
VENTAS_A = [V("Ana", 100, "2024-03-05"), V("Luis", 80, "2024-03-07"), V("Ana", 30, "2024-04-01"), V("Luis", 60, "2024-04-02")]

LOG1 = ("2024-03-01 10:00 INFO Servidor iniciado\n2024-03-01 10:05 WARN Disco al 90%\n\n"
        "2024-03-01 10:07 ERROR No se pudo conectar\n2024-03-01 10:08 INFO Reintento\nbasura sin formato\n")
LOG2 = "2024-03-01 10:00 INFO\n2024-03-01 10:00  INFO doble espacio\n2024-03-01 10:00 info minúscula\n2024-3-1 10:00 INFO fecha corta\n"
LOG3 = "   2024-05-05 23:59 ERROR Ñandú caído   \n\n\n2024-05-05 23:59 ERROR Otra vez\n"

FABRICA = ("def __fabrica(fallos, valor='ok'):\n    estado = {'n': 0}\n    def tarea():\n        estado['n'] += 1\n"
           "        if estado['n'] <= fallos:\n            raise ConnectionError('sin red %d' % estado['n'])\n"
           "        return valor\n    tarea.estado = estado\n    return tarea")


def escribir(ruta, texto):
    return "open(%r, 'w', encoding='utf-8').write(%r)" % (ruta, texto)


TESTS.update({
    "D1": dict(
        stdout=[dict(stdin="%d\n" % t, asserts=[L("Cuenta regresiva de %d segundos" % t, seg(t), oculta=i > 0)])
                for i, t in enumerate([3661, 0, 59, 60, 86400, 100000, 1234567, 90])],
    ),
    "D2": dict(
        stdout=[dict(stdin="%s\n" % n, asserts=[L("Dragón de Collatz con n = %s" % n, collatz(n), oculta=i > 0)])
                for i, n in enumerate([6, 1, 27, 7, 97, 0, -5, 871])],
    ),
    "D3": dict(
        strict=True,
        requires="def fusionar(a, b) y def rotar(lista, k)",
        harness=[
            H("fusionar intercala dos listas", "fusionar([1, 3, 5], [2, 4, 6])", "[1, 2, 3, 4, 5, 6]", oculta=False),
            H("rotar 2 posiciones a la derecha", "rotar([1, 2, 3, 4, 5], 2)", "[4, 5, 1, 2, 3]", oculta=False),
            H("fusionar con una lista vacía", "fusionar([], [1, 2])", "[1, 2]"),
            H("fusionar conserva los repetidos", "fusionar([1, 1], [1])", "[1, 1, 1]"),
            H("fusionar con una sola lista corta", "fusionar([5], [1, 2])", "[1, 2, 5]"),
            H("fusionar con negativos", "fusionar([-3, 0], [-5, -1, 7])", "[-5, -3, -1, 0, 7]"),
            H("fusionar dos vacías", "fusionar([], [])", "[]"),
            H("fusionar listas que no se mezclan", "fusionar([1, 2], [10, 20, 30])", "[1, 2, 10, 20, 30]"),
            "__a, __b = [1, 4], [2, 3]",
            "__f = fusionar(__a, __b)",
            H("fusionar no modifica las originales", "(__a, __b)", "([1, 4], [2, 3])"),
            H("fusionar devuelve una lista nueva", "__f is not __a and __f is not __b", "True"),
            H("rotar hacia la izquierda con k negativo", "rotar([1, 2, 3, 4, 5], -1)", "[2, 3, 4, 5, 1]"),
            H("rotar con k mayor que el largo", "rotar([1, 2, 3, 4, 5], 7)", "[4, 5, 1, 2, 3]"),
            H("rotar 0 posiciones", "rotar([1, 2, 3], 0)", "[1, 2, 3]"),
            H("rotar una lista vacía", "rotar([], 3)", "[]"),
            H("rotar con k negativo mayor que el largo", "rotar([1, 2, 3, 4, 5], -6)", "[2, 3, 4, 5, 1]"),
            H("rotar un solo elemento", "rotar([9], 5)", "[9]"),
            H("rotar el largo exacto no cambia nada", "rotar([1, 2, 3], 3)", "[1, 2, 3]"),
            "__o = [1, 2, 3]",
            "__r = rotar(__o, 1)",
            H("rotar no modifica el original", "__o", "[1, 2, 3]"),
            H("rotar con k = 0 devuelve una copia", "rotar(__o, 0) is not __o", "True"),
        ],
    ),
    "D4": dict(
        requires="def analizar(texto) y def cifrar_cesar(texto, k)",
        harness=[
            H("analizar con puntuación", "analizar('Hola, mundo! Hola.')", "{'palabras': 3, 'mas_larga': 'mundo', 'unicas': 2}", oculta=False),
            H("cifrar_cesar con k = 3", "cifrar_cesar('Hola, Mundo!', 3)", "'Krod, Pxqgr!'", oculta=False),
            H("analizar un texto vacío", "analizar('')", "{'palabras': 0, 'mas_larga': '', 'unicas': 0}"),
            H("analizar ignora mayúsculas y tildes al contar únicas", "analizar('¡Canción, canción!')", "{'palabras': 2, 'mas_larga': 'canción', 'unicas': 1}"),
            H("analizar: la más larga", "analizar('uno dos tres')", "{'palabras': 3, 'mas_larga': 'tres', 'unicas': 3}"),
            H("analizar: en empate gana la primera", "analizar('ab cd')", "{'palabras': 2, 'mas_larga': 'ab', 'unicas': 2}"),
            H("analizar: los dígitos son parte de la palabra", "analizar('R2D2 y C3PO')", "{'palabras': 3, 'mas_larga': 'r2d2', 'unicas': 3}"),
            H("analizar: la ñ es una letra", "analizar('el ñandú corre')", "{'palabras': 3, 'mas_larga': 'ñandú', 'unicas': 3}"),
            H("analizar: solo signos", "analizar('... ??? !!!')", "{'palabras': 0, 'mas_larga': '', 'unicas': 0}"),
            H("analizar: el guion bajo separa", "analizar('a_b')", "{'palabras': 2, 'mas_larga': 'a', 'unicas': 2}"),
            H("analizar: saltos de línea y tabuladores", "analizar('uno\\ndos\\ttres\\n')", "{'palabras': 3, 'mas_larga': 'tres', 'unicas': 3}"),
            H("cifrar_cesar descifra con k negativo", "cifrar_cesar('Krod, Pxqgr!', -3)", "'Hola, Mundo!'"),
            H("cifrar_cesar con k > 26", "cifrar_cesar('Hola, Mundo!', 29)", "'Krod, Pxqgr!'"),
            H("cifrar_cesar da la vuelta al abecedario", "cifrar_cesar('xyz', 3)", "'abc'"),
            H("cifrar_cesar conserva mayúsculas", "cifrar_cesar('XYZ', -3)", "'UVW'"),
            H("cifrar_cesar no toca ñ ni tildes", "cifrar_cesar('Año á', 1)", "'Bñp á'"),
            H("cifrar_cesar no toca los números", "cifrar_cesar('a1b2', 1)", "'b1c2'"),
            H("cifrar_cesar con texto vacío", "cifrar_cesar('', 5)", "''"),
            H("cifrar_cesar con k = 0", "cifrar_cesar('Hola', 0)", "'Hola'"),
            H("cifrar_cesar con k = 26", "cifrar_cesar('Hola', 26)", "'Hola'"),
            H("cifrar_cesar con k negativo grande", "cifrar_cesar('abc', -55)", "'xyz'"),
        ],
    ),
    "D5": dict(
        requires="def procesar_ventas(texto_json)",
        harness=[
            ventas_py(VENTAS_A, "{'total_por_vendedor': {'Ana': 130, 'Luis': 140}, 'mejor_vendedor': 'Luis', "
                      "'ventas_por_mes': {'2024-03': 2, '2024-04': 2}, 'descartadas': 0}",
                      "Ventas de dos vendedores en dos meses", oculta=False),
            ventas_py([], "{'total_por_vendedor': {}, 'mejor_vendedor': None, 'ventas_por_mes': {}, 'descartadas': 0}",
                      "Una lista vacía de ventas"),
            ventas_py([V("Ana", 50, "2024-01-10"), V("Ana", 0, "2024-01-11"), V("Ana", -5, "2024-01-12"), V("Ana", "99", "2024-01-13"),
                       V("Ana", None, "2024-01-14"), V("Ana", True, "2024-01-15")],
                      "{'total_por_vendedor': {'Ana': 50}, 'mejor_vendedor': 'Ana', 'ventas_por_mes': {'2024-01': 1}, 'descartadas': 5}",
                      "Montos inválidos: cero, negativo, texto, null y true"),
            ventas_py([V("Ana", 0, "2024-01-10"), V("Luis", "5", "2024-01-11")],
                      "{'total_por_vendedor': {}, 'mejor_vendedor': None, 'ventas_por_mes': {}, 'descartadas': 2}",
                      "Todas las ventas son inválidas"),
            ventas_py([V("Luis", 10, "2024-05-01"), V("Ana", 10, "2024-05-02")],
                      "{'total_por_vendedor': {'Luis': 10, 'Ana': 10}, 'mejor_vendedor': 'Luis', 'ventas_por_mes': {'2024-05': 2}, 'descartadas': 0}",
                      "Si empatan gana el primero que apareció"),
            ventas_py([V("Ana", 2.5, "2023-12-31"), V("Ana", 2.5, "2024-01-01"), V("José", 4, "2024-01-02")],
                      "{'total_por_vendedor': {'Ana': 5.0, 'José': 4}, 'mejor_vendedor': 'Ana', "
                      "'ventas_por_mes': {'2023-12': 1, '2024-01': 2}, 'descartadas': 0}",
                      "Montos decimales y cambio de año"),
            ventas_py([V("Ana", 1, "2024-01-01"), V("Luis", 3, "2024-01-02"), V("Ana", 3, "2024-02-02")],
                      "{'total_por_vendedor': {'Ana': 4, 'Luis': 3}, 'mejor_vendedor': 'Ana', "
                      "'ventas_por_mes': {'2024-01': 2, '2024-02': 1}, 'descartadas': 0}",
                      "El mejor vendedor suma varias ventas"),
            H("El resultado tiene exactamente cuatro claves", "sorted(procesar_ventas('[]'))",
              "['descartadas', 'mejor_vendedor', 'total_por_vendedor', 'ventas_por_mes']"),
        ],
    ),
    "D6": dict(
        requires="class Inventario y class MochilaMagica(Inventario)",
        harness=[
            "__i = Inventario(10)",
            H("agregar un objeto cabe", "__i.agregar('espada', 4)", "True", oculta=False),
            H("peso_total suma", "__i.peso_total", "4", oculta=False),
            H("agregar un nombre repetido da False", "__i.agregar('espada', 1)", "False"),
            H("peso 0 da False", "__i.agregar('aire', 0)", "False"),
            H("peso negativo da False", "__i.agregar('antimateria', -2)", "False"),
            H("pasarse de la capacidad da False", "__i.agregar('yunque', 7)", "False"),
            H("llegar justo a la capacidad es válido", "__i.agregar('escudo', 6)", "True"),
            H("peso_total llega a la capacidad", "__i.peso_total", "10"),
            H("items conserva el orden de llegada", "__i.items", "['espada', 'escudo']"),
            H("mas_pesado devuelve el de mayor costo", "__i.mas_pesado()", "'escudo'"),
            "__i.items.append('trampa')",
            H("items es una copia", "__i.items", "['espada', 'escudo']"),
            H("quitar un objeto existente da True", "__i.quitar('escudo')", "True"),
            H("quitar uno que no estaba da False", "__i.quitar('escudo')", "False"),
            H("tras quitar, peso_total baja", "__i.peso_total", "4"),
            H("tras quitar ya cabe de nuevo", "__i.agregar('yunque', 6)", "True"),
            "__v = Inventario(5)",
            H("un inventario vacío no tiene más pesado", "__v.mas_pesado()", "None"),
            H("un inventario vacío pesa 0", "__v.peso_total", "0"),
            "__v.agregar('a', 2)",
            "__v.agregar('b', 2)",
            H("mas_pesado: si empatan gana el primero", "__v.mas_pesado()", "'a'"),
            "__m = MochilaMagica(10)",
            H("MochilaMagica es un Inventario", "isinstance(__m, Inventario)", "True"),
            H("en la mochila, 16 de peso cuestan 8", "__m.agregar('yunque', 16)", "True"),
            H("peso_total cuenta la mitad", "__m.peso_total", "8"),
            H("la mochila se llena con los costos reducidos", "__m.agregar('piedra', 5)", "False"),
            H("en la mochila 4 de peso cuestan 2 y llena justo", "__m.agregar('pluma', 4)", "True"),
            H("peso_total llega a 10", "__m.peso_total", "10"),
            H("costo de la mochila es la mitad", "MochilaMagica(1).costo(7)", "3.5"),
            H("costo del inventario es el peso", "Inventario(1).costo(7)", "7"),
            H("mas_pesado usa los costos de la mochila", "__m.mas_pesado()", "'yunque'"),
        ],
    ),
    "D7": dict(
        strict=True,
        requires="def reintentar(tarea, intentos) y def contar_niveles(ruta)",
        harness=[
            ERR_MSG, ERR_TIPO, FABRICA,
            "__t0 = __fabrica(0)",
            H("reintentar devuelve el resultado de una tarea que funciona", "reintentar(__t0, 3)", "'ok'", oculta=False),
            H("no llama de nuevo tras un éxito", "__t0.estado['n']", "1", oculta=False),
            "__t2 = __fabrica(2)",
            H("reintentar se recupera tras dos fallos", "reintentar(__t2, 3)", "'ok'"),
            H("usó exactamente 3 llamadas", "__t2.estado['n']", "3"),
            "__t5 = __fabrica(5)",
            H("si todos fallan lanza RuntimeError con el último error",
              "__msg_error(lambda: reintentar(__t5, 3))", "'Falló tras 3 intentos: sin red 3'"),
            H("el error es un RuntimeError", "__tipo_error(lambda: reintentar(__fabrica(9), 2))", "'RuntimeError'"),
            H("no hizo más llamadas que los intentos", "__t5.estado['n']", "3"),
            H("con un solo intento que falla", "__msg_error(lambda: reintentar(__fabrica(1), 1))", "'Falló tras 1 intentos: sin red 1'"),
            "__t4 = __fabrica(0)",
            H("intentos = 0 lanza ValueError", "__msg_error(lambda: reintentar(__t4, 0))", "'Intentos inválidos'"),
            H("intentos negativos lanzan ValueError", "__tipo_error(lambda: reintentar(__t4, -1))", "'ValueError'"),
            H("no llamó a la tarea con intentos inválidos", "__t4.estado['n']", "0"),
            H("un éxito que devuelve None no se reintenta", "reintentar(__fabrica(0, None), 3)", "None"),
            H("el valor devuelto puede ser cualquier cosa", "reintentar(__fabrica(1, [1, 2]), 2)", "[1, 2]"),
            escribir("__log1.txt", LOG1),
            H("contar_niveles cuenta cada nivel y las inválidas", "contar_niveles('__log1.txt')",
              "{'INFO': 2, 'WARN': 1, 'ERROR': 1, 'invalidas': 1}", oculta=False),
            escribir("__log2.txt", LOG2),
            H("formatos casi correctos son inválidos", "contar_niveles('__log2.txt')",
              "{'INFO': 0, 'WARN': 0, 'ERROR': 0, 'invalidas': 4}"),
            escribir("__log3.txt", LOG3),
            H("ignora espacios en los bordes y líneas vacías, con ñ", "contar_niveles('__log3.txt')",
              "{'INFO': 0, 'WARN': 0, 'ERROR': 2, 'invalidas': 0}"),
            escribir("__log4.txt", ""),
            H("un archivo vacío da todo en cero", "contar_niveles('__log4.txt')",
              "{'INFO': 0, 'WARN': 0, 'ERROR': 0, 'invalidas': 0}"),
            H("un archivo que no existe lanza FileNotFoundError con mensaje",
              "__msg_error(lambda: contar_niveles('__no_hay.log'))", "'No existe el log: __no_hay.log'"),
            H("el error es FileNotFoundError", "__tipo_error(lambda: contar_niveles('__no_hay.log'))", "'FileNotFoundError'"),
        ],
    ),
    "D8": dict(
        strict=True,
        stdout=[
            caso_banco(["CREAR Ana 100", "CREAR Luis 50", "DEPOSITAR Ana 25", "RETIRAR Luis 20", "TRANSFERIR Ana Luis 45",
                        "SALDO Ana", "RESUMEN", "FIN"], "Sesión de ejemplo del banco", oculta=False),
            caso_banco(["resumen"], "Sin cuentas, RESUMEN imprime solo el total"),
            caso_banco(["CREAR Ana 10", "CREAR Ana 20", "CREAR ana 5", "CREAR Luis -1", "CREAR Luis abc", "CREAR Luis nan",
                        "CREAR Luis", "CREAR Pepe 0", "SALDO Pepe", "SALDO ana", "RESUMEN"], "Errores de CREAR y mayúsculas en los nombres"),
            caso_banco(["CREAR Ana 100", "RETIRAR Ana 100.5", "RETIRAR Ana 0", "RETIRAR Ana -3", "RETIRAR Ana x", "RETIRAR Zoe 5",
                        "DEPOSITAR Ana", "DEPOSITAR Ana 1 2", "DEPOSITAR Ana inf", "RETIRAR Ana 100", "SALDO Ana"],
                       "Errores de RETIRAR y DEPOSITAR en su orden"),
            caso_banco(["CREAR A 50", "CREAR B 10", "TRANSFERIR A A 5", "TRANSFERIR A B 60", "TRANSFERIR A C 5", "TRANSFERIR C A 5",
                        "TRANSFERIR A B 0", "TRANSFERIR A B 2.5", "TRANSFERIR A", "RESUMEN"], "Errores de TRANSFERIR y una transferencia con decimales"),
            caso_banco(["CREAR Zoe 30", "CREAR Ana 30", "CREAR Beto 70.256", "", "   ", "depositar Zoe 0.5", "RESUMEN", "BAILAR Ana", "SALDO Beto"],
                       "Desempate por nombre, líneas vacías y comandos en minúsculas"),
            caso_banco(["CREAR   Ana    10  ", "  SALDO   Ana", "RESUMEN x", "SALDO", "SALDO Ana Luis", "FIN", "CREAR Luis 1"],
                       "Espacios de más, argumentos incorrectos y FIN corta la lectura"),
            caso_banco(["CREAR Ana 1", "SALDO Ana"], "Si la entrada se acaba, termina con Fin del programa"),
        ],
    ),
})
