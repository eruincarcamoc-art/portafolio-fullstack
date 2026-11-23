# -*- coding: utf-8 -*-
"""Pruebas automáticas de cada misión y desafío de JavaScript.

Cada entrada de TESTS[id] puede tener:
  stdout   : casos {stdin, asserts:[(etiqueta, tipo, argumento)]} que ejecutan el programa con esa entrada.
             tipos: regex | lines | min_lines | digit_lines
  harness  : lista de comprobaciones (etiqueta, expresión JS, valor esperado en JS) o textos con una instrucción de
             preparación (por ejemplo "var c = new Clase();"). Se evalúan tras cargar el código del estudiante.
             Si la expresión devuelve una promesa, se espera su resultado.
  requires : lo que debe definir el código; se muestra si falta.
  strict   : si es True, las "revisiones de estructura" también bloquean la aprobación.
Las etiquetas que empiezan con "🔒 " son pruebas ocultas: el runner no muestra su detalle.
"""
import json
import re

LOCK = "\U0001F512 "


def error_de(llamada):
    """Expresión JS que devuelve el mensaje del error lanzado por `llamada`, o "no lanzó error"."""
    return '(() => { try { %s; return "no lanzó error"; } catch (e) { return e.message; } })()' % llamada


def js(x):
    """Número como lo imprime JavaScript (enteros sin .0)."""
    x = float(x)
    return str(int(x)) if x.is_integer() else repr(x)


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


def boletin(notas):
    prom = sum(notas) / len(notas)
    return ["Mínimo: " + js(min(notas)), "Máximo: " + js(max(notas)), "Promedio: " + js(prom),
            "Por encima del promedio: %d" % sum(1 for x in notas if x > prom)]


def caso_notas(notas, visibles=0):
    esperado = boletin(notas)
    return dict(stdin="%d\n%s\n" % (len(notas), "\n".join(js(x) for x in notas)),
                asserts=[R(("Boletín de %s: %s" % (notas, e.split(":")[0])), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_factura(precio, uds, visibles=0):
    sub = precio * uds
    iva = sub * 0.15
    tot = sub + iva
    esperado = ["Subtotal: " + js(sub), "IVA: " + js(iva), "Total: " + js(tot), "Cada unidad cuesta: " + js(tot / uds)]
    return dict(stdin="%s\n%s\n" % (js(precio), js(uds)),
                asserts=[R("Compra %sx%s: %s" % (js(precio), js(uds), e.split(":")[0]), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_agente(nombre, meta, visibles=0):
    esperado = ["Hola, " + nombre, "Meta: " + meta, nombre + " -> " + meta, "Letras en tu nombre: %d" % len(nombre)]
    return dict(stdin="%s\n%s\n" % (nombre, meta),
                asserts=[R("Agente %s: %s" % (nombre, e.split(":")[0].split(" ")[0]), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_celsius(c, f, k, oculta=True):
    return dict(stdin="%s\n" % c, asserts=[
        R("%s °C en Fahrenheit y Kelvin" % c, r"^" + re.escape("%s °C = %s °F = " % (c, f)) + (re.escape("%s K" % k) + "$" if k else r".*$"),
          oculta)])


def caso_fizz(n, oculta=True):
    ls = fizz(n)
    patron = r"^" + r"\n".join(re.escape(x) for x in ls) + r"$"
    asserts = [R("FizzBuzz hasta %d con su marcador" % n, patron, oculta)]
    if n == 0:
        asserts.append(R("Con n = 0 no se imprime ningún número", r"\A(?![\s\S]*^1$)"))
    return dict(stdin="%d\n" % n, asserts=asserts)


# ------------------------------------------------------------------ datos de los harness
TIENDA = "var __t = [{ nombre: 'Teclado', precio: 25, cantidad: 1 }, { nombre: 'Mouse', precio: 12, cantidad: 2 }, { nombre: 'Monitor', precio: 150, cantidad: 1 }];"


def pedido(cliente, items):
    return json.dumps({"cliente": cliente, "items": items}, ensure_ascii=False)


def resumen(js_text, esperado, etiqueta, oculta=True):
    return H(etiqueta, "resumenPedido(%s)" % json.dumps(js_text, ensure_ascii=False), esperado, oculta)


def pet(metodo, ruta, cuerpo=None):
    if cuerpo is None:
        return '{ metodo: "%s", ruta: "%s" }' % (metodo, ruta)
    return '{ metodo: "%s", ruta: "%s", cuerpo: %s }' % (metodo, ruta, cuerpo)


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
            caso_factura(12.5, 4, visibles=3),
            caso_factura(20, 3),
            caso_factura(4, 10),
            caso_factura(10, 2),
        ],
    ),
    "1.3": dict(
        strict=True,
        stdout=[
            caso_celsius("100", "212", "373.15", oculta=False),
            caso_celsius("0", "32", "273.15"),
            caso_celsius("-40", "-40", None),
            caso_celsius("25", "77", "298.15"),
            caso_celsius("20", "68", "293.15"),
        ],
    ),
    "2.1": dict(
        strict=True,
        requires="function diasDelMes(mes, anio)",
        harness=[
            H("diasDelMes(2, 2024) es 29", "diasDelMes(2, 2024)", "29", oculta=False),
            H("diasDelMes(1, 2024) es 31", "diasDelMes(1, 2024)", "31", oculta=False),
            H("Febrero de 1900 (no bisiesto)", "diasDelMes(2, 1900)", "28"),
            H("Febrero de 2000 (bisiesto)", "diasDelMes(2, 2000)", "29"),
            H("Febrero de 2100 (no bisiesto)", "diasDelMes(2, 2100)", "28"),
            H("Febrero de 2023", "diasDelMes(2, 2023)", "28"),
            H("Abril tiene 30", "diasDelMes(4, 2023)", "30"),
            H("Noviembre tiene 30", "diasDelMes(11, 2024)", "30"),
            H("Diciembre tiene 31", "diasDelMes(12, 2023)", "31"),
            H("Mes 0 es inválido", "diasDelMes(0, 2024)", "0"),
            H("Mes 13 es inválido", "diasDelMes(13, 2024)", "0"),
            H("Mes 2.5 es inválido", "diasDelMes(2.5, 2024)", "0"),
        ],
        stdout=[dict(stdin="", asserts=[
            ("Imprime 28 y 29 (febrero de 1900, 2000 y 2024)", "regex", r"(?<![\d])28(?!\d)[\s\S]*(?<![\d])29(?!\d)[\s\S]*(?<![\d])29(?!\d)"),
            ("Imprime una línea por año", "min_lines", 3),
        ])],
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
        stdout=[
            caso_notas([4, 12, 2, 9, 7, 5], visibles=2),
            caso_notas([7]),
            caso_notas([3, -5, -2, -9]),
            caso_notas([5, 5, 5]),
            caso_notas([10, 20]),
        ],
    ),
    "3.2": dict(
        requires="function esPrimo(n) y function factorizar(n)",
        harness=[H("esPrimo(%d) es %s" % (n, str(r).lower()), "esPrimo(%d)" % n, str(r).lower(), oculta=n not in (2, 17))
                 for n, r in [(-7, False), (0, False), (1, False), (2, True), (3, True), (4, False), (9, False), (17, True),
                              (25, False), (29, True), (97, True), (100, False)]]
        + [
            H("factorizar(12) da [2, 2, 3]", "factorizar(12)", "[2, 2, 3]", oculta=False),
            H("factorizar(97) (primo) da [97]", "factorizar(97)", "[97]"),
            H("factorizar(360)", "factorizar(360)", "[2, 2, 2, 3, 3, 5]"),
            H("factorizar(1) da []", "factorizar(1)", "[]"),
            H("factorizar(0) da []", "factorizar(0)", "[]"),
            H("factorizar(49) da [7, 7]", "factorizar(49)", "[7, 7]"),
            H("factorizar(1001)", "factorizar(1001)", "[7, 11, 13]"),
            H("factorizar(2) da [2]", "factorizar(2)", "[2]"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime los primos hasta 30 (incluye el 29)", "regex", r"(?<!\d)29(?!\d)")])],
    ),
    "4.1": dict(
        requires="function esPalindromo(texto) y function capitalizar(frase)",
        harness=[
            H('"Anita lava la tina" es palíndromo', 'esPalindromo("Anita lava la tina")', "true", oculta=False),
            H('"JavaScript" no es palíndromo', 'esPalindromo("JavaScript")', "false", oculta=False),
            H("Con tildes y signos", 'esPalindromo("¡Acaso hubo búhos acá!")', "true"),
            H("Con comas y mayúsculas", 'esPalindromo("A man, a plan, a canal: Panama")', "true"),
            H('"Hola mundo" no es palíndromo', 'esPalindromo("Hola mundo")', "false"),
            H("Texto vacío", 'esPalindromo("")', "true"),
            H("Solo signos", 'esPalindromo("¿?!")', "true"),
            H("Dígitos: 123 321", 'esPalindromo("123 321")', "true"),
            H("Dígitos: 12 34", 'esPalindromo("12 34")', "false"),
            H('capitalizar("hola mundo")', 'capitalizar("hola mundo")', '"Hola Mundo"', oculta=False),
            H("Espacios de más y mayúsculas mezcladas", 'capitalizar("  hOLA   mundo ")', '"Hola Mundo"'),
            H("Frase vacía", 'capitalizar("")', '""'),
            H("Todo en mayúsculas", 'capitalizar("JAVASCRIPT ES GENIAL")', '"Javascript Es Genial"'),
            H("Con ñ y tildes", 'capitalizar("ñandú vuela")', '"Ñandú Vuela"'),
            H("Una sola letra", 'capitalizar("a")', '"A"'),
        ],
    ),
    "4.2": dict(
        strict=True,
        requires="las funciones nombresCaros(productos, minimo), totalCarrito(productos) y promedioPares(numeros)",
        harness=[
            TIENDA,
            H("nombresCaros con mínimo 20", "nombresCaros(__t, 20)", '["Teclado", "Monitor"]', oculta=False),
            H("totalCarrito de la tienda es 199", "totalCarrito(__t)", "199", oculta=False),
            H("El mínimo es inclusivo (>= 12)", "nombresCaros(__t, 12)", '["Teclado", "Mouse", "Monitor"]'),
            H("Mínimo enorme: lista vacía", "nombresCaros(__t, 1000)", "[]"),
            H("nombresCaros de una lista vacía", "nombresCaros([], 5)", "[]"),
            H("totalCarrito([]) es 0", "totalCarrito([])", "0"),
            H("Cantidad 0 no suma", "totalCarrito([{ nombre: 'x', precio: 9, cantidad: 0 }, { nombre: 'y', precio: 2, cantidad: 3 }])", "6"),
            H("promedioPares de [1..7] es 4", "promedioPares([1, 2, 3, 4, 5, 6, 7])", "4"),
            H("Sin pares da 0", "promedioPares([1, 3, 5])", "0"),
            H("Lista vacía da 0", "promedioPares([])", "0"),
            H("Pares negativos: [-2, 4] da 1", "promedioPares([-2, 4])", "1"),
            H("No modifica los arreglos recibidos",
              "(() => { const a = [3, 2, 1, 4]; promedioPares(a); const t = [{ nombre: 'z', precio: 5, cantidad: 1 }]; nombresCaros(t, 1); totalCarrito(t); return [a, t.length]; })()",
              "[[3, 2, 1, 4], 1]"),
        ],
    ),
    "5.1": dict(
        requires="function crearPersona(nombre, edad), function actualizar(objeto, cambios) y function describir(objeto)",
        harness=[
            H('crearPersona("Ana", 25).nombre es "Ana"', 'crearPersona("Ana", 25).nombre', '"Ana"', oculta=False),
            H('crearPersona("Luis", 30).saludar()', 'crearPersona("Luis", 30).saludar()', '"Hola, soy Luis"', oculta=False),
            "var __p = crearPersona('Ana', 25); var __q = actualizar(__p, { edad: 26, ciudad: 'Quito' });",
            H("actualizar cambia la edad", "__q.edad", "26"),
            H("actualizar agrega propiedades nuevas", "__q.ciudad", '"Quito"'),
            H("actualizar conserva el nombre", "__q.nombre", '"Ana"'),
            H("El original sigue con 25", "__p.edad", "25"),
            H("El original no recibe la propiedad nueva", "'ciudad' in __p", "false"),
            H("Devuelve un objeto nuevo", "__q !== __p", "true"),
            H("El método saludar sigue funcionando en la copia", "actualizar(__p, { nombre: 'Eva' }).saludar()", '"Hola, soy Eva"'),
            H("actualizar sirve para cualquier objeto", "actualizar({ a: 1, b: 2 }, { b: 3 })", "{ a: 1, b: 3 }"),
            H("actualizar con cambios vacíos", "actualizar({ a: 1 }, {})", "{ a: 1 }"),
            H("describir un objeto simple", 'describir({ nombre: "Ana", edad: 25 })', '"nombre=Ana, edad=25"', oculta=False),
            H("describir un objeto vacío", "describir({})", '""'),
            H("describir mezcla de tipos", 'describir({ x: 1, y: true, z: "hola" })', '"x=1, y=true, z=hola"'),
            H("describir respeta el orden del objeto", "describir({ b: 2, a: 1 })", '"b=2, a=1"'),
        ],
    ),
    "5.2": dict(
        requires="function resumenPedido(json)",
        harness=[
            resumen(pedido("Ana", [dict(producto="Teclado", precio=25, cantidad=1), dict(producto="Mouse", precio=12, cantidad=2)]),
                    '{ cliente: "Ana", unidades: 3, total: 49, masCaro: "Teclado" }', "Pedido de Ana: 3 unidades, total 49", oculta=False),
            resumen(pedido("Luis", []), '{ cliente: "Luis", unidades: 0, total: 0, masCaro: null }', "Pedido vacío: sin producto más caro"),
            resumen(pedido("Eva", [dict(producto="Cable", precio=2.5, cantidad=4, descuento=50)]),
                    '{ cliente: "Eva", unidades: 4, total: 5, masCaro: "Cable" }', "Descuento del 50 %"),
            resumen(pedido("Oso", [dict(producto="A", precio=10, cantidad=1), dict(producto="B", precio=5, cantidad=2)]),
                    '{ cliente: "Oso", unidades: 3, total: 20, masCaro: "A" }', "Empate: gana el primero"),
            resumen(pedido("Zoe", [dict(producto="Monitor", precio=100, cantidad=1, descuento=80), dict(producto="Mouse", precio=12, cantidad=2)]),
                    '{ cliente: "Zoe", unidades: 3, total: 44, masCaro: "Mouse" }', "El descuento cambia al más caro"),
            resumen(pedido("Max", [dict(producto="Silla", precio=40, cantidad=3, descuento=0), dict(producto="Mesa", precio=70, cantidad=1, descuento=10)]),
                    '{ cliente: "Max", unidades: 4, total: 183, masCaro: "Silla" }', "Descuento 0 explícito y otro de 10 %"),
            resumen(pedido("Ñu", [dict(producto="Té", precio=3, cantidad=7)]),
                    '{ cliente: "Ñu", unidades: 7, total: 21, masCaro: "Té" }', "Nombres con tildes y un solo item"),
        ],
    ),
    "6.1": dict(
        strict=True,
        requires="class CuentaBancaria con constructor(titular, saldoInicial), depositar, retirar, transferir, get saldo y get movimientos",
        harness=[
            "var __c = new CuentaBancaria('Ana', 100);",
            H('titular es "Ana"', "__c.titular", '"Ana"', oculta=False),
            H("depositar(50) devuelve true", "__c.depositar(50)", "true", oculta=False),
            H("retirar(500) con saldo 150 devuelve false", "__c.retirar(500)", "false"),
            H("retirar(30) devuelve true", "__c.retirar(30)", "true"),
            H("depositar(-10) devuelve false", "__c.depositar(-10)", "false"),
            H("retirar(-5) devuelve false", "__c.retirar(-5)", "false"),
            H("depositar(0) devuelve false", "__c.depositar(0)", "false"),
            H("saldo queda en 120", "__c.saldo", "120"),
            H("El saldo no se puede cambiar desde fuera", "(() => { try { __c.saldo = 999; } catch (e) {} return __c.saldo; })()", "120"),
            H("Solo el titular es público", "Object.keys(__c)", '["titular"]'),
            H("El historial solo guarda lo exitoso, en orden", "__c.movimientos", '["depósito 50", "retiro 30"]'),
            H("movimientos devuelve una copia", "(() => { __c.movimientos.push('trampa'); return __c.movimientos.length; })()", "2"),
            H("Retirar exactamente todo el saldo es válido", "new CuentaBancaria('Z', 40).retirar(40)", "true"),
            "var __a = new CuentaBancaria('A', 100); var __b = new CuentaBancaria('B', 0);",
            H("transferir(40) devuelve true", "__a.transferir(__b, 40)", "true"),
            H("Origen queda con 60", "__a.saldo", "60"),
            H("Destino queda con 40", "__b.saldo", "40"),
            H("transferir más de lo que hay devuelve false", "__a.transferir(__b, 500)", "false"),
            H("Una transferencia fallida no cambia a nadie", "[__a.saldo, __b.saldo]", "[60, 40]"),
            H("transferir un monto negativo devuelve false", "__a.transferir(__b, -5)", "false"),
            H("El destino registra el depósito", "__b.movimientos", '["depósito 40"]'),
            H("El origen registra el retiro", "__a.movimientos", '["retiro 40"]'),
        ],
    ),
    "6.2": dict(
        strict=True,
        requires="class Figura(nombre), class Circulo(radio), Cuadrado(lado) y Triangulo(base, altura) que heredan de Figura, y las funciones areaTotal(figuras) y mayor(figuras)",
        harness=[
            H("new Figura('X').area() es 0", "new Figura('X').area()", "0", oculta=False),
            H("Circulo de radio 1: área π", "new Circulo(1).area()", "Math.PI", oculta=False),
            H("Circulo de radio 2: área 4π", "new Circulo(2).area()", "4 * Math.PI"),
            H("Cuadrado de lado 3: área 9", "new Cuadrado(3).area()", "9"),
            H("Triángulo base 4 altura 3: área 6", "new Triangulo(4, 3).area()", "6"),
            H("Un Circulo es una Figura", "new Circulo(1) instanceof Figura", "true"),
            H("Un Triangulo es una Figura", "new Triangulo(1, 1) instanceof Figura", "true"),
            H("describir() de un Círculo", "new Circulo(1).describir()", '"Círculo: área 3.14"'),
            H("describir() de un Cuadrado", "new Cuadrado(2).describir()", '"Cuadrado: área 4.00"'),
            H("describir() de un Triángulo", "new Triangulo(4, 3).describir()", '"Triángulo: área 6.00"'),
            H("describir() de una Figura base", "new Figura('Rara').describir()", '"Rara: área 0.00"'),
            H("Las hijas heredan describir (no lo repiten)", "[Circulo, Cuadrado, Triangulo].some((C) => Object.hasOwn(C.prototype, 'describir'))", "false"),
            H("areaTotal de cuadrados 2 y 3 es 13", "areaTotal([new Cuadrado(2), new Cuadrado(3)])", "13"),
            H("areaTotal([]) es 0", "areaTotal([])", "0"),
            H("areaTotal mezcla figuras", "areaTotal([new Cuadrado(1), new Triangulo(2, 2), new Circulo(1)])", "3 + Math.PI"),
            H("mayor devuelve la figura de mayor área", "mayor([new Cuadrado(1), new Cuadrado(3), new Circulo(1)]).lado", "3"),
            H("mayor de una lista vacía es null", "mayor([])", "null"),
            H("En un empate gana la primera", "(() => { const a = new Cuadrado(2), b = new Cuadrado(2); return mayor([a, b]) === a; })()", "true"),
        ],
    ),
    "7.1": dict(
        strict=True,
        requires="function leerEdad(texto), function edadSegura(texto, porDefecto) y function promedioEdades(textos)",
        harness=[
            H('leerEdad("25") devuelve 25', 'leerEdad("25")', "25", oculta=False),
            H('leerEdad("abc") lanza "Edad inválida"', error_de('leerEdad("abc")'), '"Edad inválida"', oculta=False),
            H('leerEdad("2.5") lanza "Edad inválida"', error_de('leerEdad("2.5")'), '"Edad inválida"'),
            H('leerEdad("-3") lanza "Edad fuera de rango"', error_de('leerEdad("-3")'), '"Edad fuera de rango"'),
            H('leerEdad("200") lanza "Edad fuera de rango"', error_de('leerEdad("200")'), '"Edad fuera de rango"'),
            H('Con espacios: leerEdad("  30 ") devuelve 30', 'leerEdad("  30 ")', "30"),
            H('El texto vacío es inválido', error_de('leerEdad("")'), '"Edad inválida"'),
            H('Solo espacios es inválido', error_de('leerEdad("   ")'), '"Edad inválida"'),
            H('Límite inferior: leerEdad("0") devuelve 0', 'leerEdad("0")', "0"),
            H('Límite superior: leerEdad("130") devuelve 130', 'leerEdad("130")', "130"),
            H('Pasado el límite: leerEdad("131") lanza error', error_de('leerEdad("131")'), '"Edad fuera de rango"'),
            H('edadSegura("40") devuelve 40', 'edadSegura("40")', "40"),
            H('edadSegura("hola") devuelve null', 'edadSegura("hola")', "null"),
            H('edadSegura("150") devuelve null', 'edadSegura("150")', "null"),
            H('edadSegura("abc", 18) devuelve el valor por defecto', 'edadSegura("abc", 18)', "18"),
            H('edadSegura("200", 18) devuelve el valor por defecto', 'edadSegura("200", 18)', "18"),
            H('edadSegura("30", 18) devuelve la edad real', 'edadSegura("30", 18)', "30"),
            H("promedioEdades ignora las inválidas", 'promedioEdades(["20", "abc", "40", ""])', "30"),
            H("promedioEdades de una lista vacía es null", "promedioEdades([])", "null"),
            H("promedioEdades sin ninguna válida es null", 'promedioEdades(["x", "999"])', "null"),
        ],
    ),
    "7.2": dict(
        strict=True,
        requires="function esperar(ms), async function obtenerUsuario(id), async function nombreDe(id) y async function nombresDeVarios(ids)",
        harness=[
            H("esperar(50) devuelve una promesa", "esperar(50) instanceof Promise", "true", oculta=False),
            H("esperar(50) se cumple", 'esperar(50).then(() => "listo")', '"listo"', oculta=False),
            H("obtenerUsuario(2) trae a Luis", "obtenerUsuario(2).then((u) => u.nombre)", '"Luis"'),
            H('obtenerUsuario(9) falla con "Usuario no encontrado"',
              'obtenerUsuario(9).then(() => "no falló", (e) => e.message)', '"Usuario no encontrado"'),
            H("obtenerUsuario espera de verdad (≥ 90 ms)",
              "(async () => { const t = Date.now(); await obtenerUsuario(2); return Date.now() - t >= 90; })()", "true"),
            H('nombreDe(1) es "Ana"', "nombreDe(1)", '"Ana"'),
            H('nombreDe(9) es "desconocido"', "nombreDe(9)", '"desconocido"'),
            H("nombresDeVarios respeta el orden y los errores", "nombresDeVarios([1, 2, 9])", '["Ana", "Luis", "desconocido"]', oculta=False),
            H("nombresDeVarios en otro orden", "nombresDeVarios([2, 1])", '["Luis", "Ana"]'),
            H("nombresDeVarios([]) da []", "nombresDeVarios([])", "[]"),
            H("Consulta todo a la vez (5 ids en menos de 250 ms)",
              "(async () => { const t = Date.now(); await nombresDeVarios([1, 2, 1, 2, 1]); return Date.now() - t < 250; })()", "true"),
        ],
    ),
    "8.1": dict(
        strict=True,
        requires="function contarPalabras(texto), function masRepetida(texto), function interseccion(a, b) y function ciudadDe(usuario)",
        harness=[
            H('contarPalabras("hola mundo hola")', 'Object.fromEntries(contarPalabras("hola mundo hola"))', "{ hola: 2, mundo: 1 }", oculta=False),
            H("Ignora mayúsculas y espacios repetidos", 'contarPalabras("Hola  HOLA hola").get("hola")', "3"),
            H("Devuelve un Map", 'contarPalabras("a b") instanceof Map', "true"),
            H("Texto vacío: Map sin entradas", 'contarPalabras("").size', "0"),
            H('masRepetida("a b b c") es "b"', 'masRepetida("a b b c")', '"b"', oculta=False),
            H("En un empate gana la primera", 'masRepetida("x y")', '"x"'),
            H("Texto vacío da null", 'masRepetida("")', "null"),
            H("Solo espacios da null", 'masRepetida("   ")', "null"),
            H("Ignora mayúsculas al contar", 'masRepetida("Hola hola MUNDO")', '"hola"'),
            H("interseccion básica", "interseccion([1, 2, 2, 3, 4], [2, 3, 3, 5])", "[2, 3]", oculta=False),
            H("interseccion con un arreglo vacío", "interseccion([], [1])", "[]"),
            H("interseccion respeta el orden del primero", "interseccion([1, 1, 2], [2, 1])", "[1, 2]"),
            H("interseccion sin elementos en común", 'interseccion(["a"], ["b"])', "[]"),
            H("ciudadDe con ciudad Quito", 'ciudadDe({ direccion: { ciudad: "Quito" } })', '"Quito"', oculta=False),
            H("ciudadDe sin dirección (null)", "ciudadDe({ direccion: null })", '"Sin ciudad"'),
            H("ciudadDe(undefined)", "ciudadDe(undefined)", '"Sin ciudad"'),
            H("ciudadDe con ciudad null", "ciudadDe({ direccion: { ciudad: null } })", '"Sin ciudad"'),
            H("Una ciudad vacía sí cuenta como ciudad", 'ciudadDe({ direccion: { ciudad: "" } })', '""'),
        ],
    ),
    "8.2": dict(
        requires="function crearServidor() que devuelva manejar(peticion)",
        harness=[
            "var __api = crearServidor();",
            H("GET /productos responde 200", "__api(%s).status" % pet("GET", "/productos"), "200", oculta=False),
            H("GET /productos trae 2 productos", "__api(%s).body.length" % pet("GET", "/productos"), "2", oculta=False),
            H("GET /productos/2 trae el Mouse", "__api(%s).body" % pet("GET", "/productos/2"), '{ id: 2, nombre: "Mouse", precio: 12 }'),
            H("GET /productos/99 responde 404", "__api(%s).status" % pet("GET", "/productos/99"), "404"),
            H("GET /productos/abc responde 404", "__api(%s).status" % pet("GET", "/productos/abc"), "404"),
            H("GET /productos/2/extra responde 404", "__api(%s).status" % pet("GET", "/productos/2/extra"), "404"),
            "var __r = __api(%s);" % pet("POST", "/productos", '{ nombre: "Monitor", precio: 150 }'),
            H("POST válido responde 201", "__r.status", "201"),
            H("POST devuelve el producto con id 3", "__r.body", '{ id: 3, nombre: "Monitor", precio: 150 }'),
            H("Después del POST hay 3 productos", "__api(%s).body.length" % pet("GET", "/productos"), "3"),
            H("POST sin nombre responde 400", "__api(%s).status" % pet("POST", "/productos", "{ precio: 5 }"), "400"),
            H("POST con precio 0 responde 400", "__api(%s).status" % pet("POST", "/productos", '{ nombre: "Gratis", precio: 0 }'), "400"),
            H("POST con nombre de solo espacios responde 400", "__api(%s).status" % pet("POST", "/productos", '{ nombre: "   ", precio: 5 }'), "400"),
            H("POST con nombre numérico responde 400", "__api(%s).status" % pet("POST", "/productos", "{ nombre: 5, precio: 5 }"), "400"),
            H("POST con precio de texto responde 400", "__api(%s).status" % pet("POST", "/productos", '{ nombre: "Pan", precio: "12" }'), "400"),
            H("POST sin cuerpo responde 400", "__api(%s).status" % pet("POST", "/productos"), "400"),
            H("El 400 trae el mensaje", "__api(%s).body" % pet("POST", "/productos", "{}"), '{ error: "Datos inválidos" }'),
            H("DELETE /productos/1 responde 200 con el producto", "__api(%s)" % pet("DELETE", "/productos/1"),
              '{ status: 200, body: { id: 1, nombre: "Teclado", precio: 25 } }'),
            H("Tras borrar quedan 2 productos", "__api(%s).body.length" % pet("GET", "/productos"), "2"),
            H("Borrar dos veces el mismo responde 404", "__api(%s).status" % pet("DELETE", "/productos/1"), "404"),
            H("DELETE de un id inexistente responde 404", "__api(%s).status" % pet("DELETE", "/productos/77"), "404"),
            "__api(%s);" % pet("DELETE", "/productos/3"),
            H("El id de un producto borrado no se reutiliza", "__api(%s).body.id" % pet("POST", "/productos", '{ nombre: "Otro", precio: 9 }'), "4"),
            H("Otra ruta responde 404", "__api(%s).status" % pet("PUT", "/usuarios"), "404"),
            H("Cada servidor tiene sus propios datos",
              "(() => { const a = crearServidor(), b = crearServidor(); a(%s); return b(%s).body.length; })()"
              % (pet("POST", "/productos", '{ nombre: "X", precio: 1 }'), pet("GET", "/productos")), "2"),
        ],
    ),
    "8.3": dict(
        requires="class GestorTareas con agregar, completar, eliminar, pendientes y listar",
        harness=[
            "var __g = new GestorTareas();",
            H('agregar("A") devuelve 1', '__g.agregar("A")', "1", oculta=False),
            H('agregar("B") devuelve 2', '__g.agregar("B")', "2", oculta=False),
            H("completar(1) devuelve true", "__g.completar(1)", "true"),
            H("completar(5) devuelve false", "__g.completar(5)", "false"),
            H("completar(0) devuelve false", "__g.completar(0)", "false"),
            H("pendientes() es 1", "__g.pendientes()", "1"),
            H('listar() da ["[x] A", "[ ] B"]', "__g.listar()", '["[x] A", "[ ] B"]'),
            H("eliminar(0) devuelve false", "__g.eliminar(0)", "false"),
            H("eliminar(3) devuelve false (solo hay 2)", "__g.eliminar(3)", "false"),
            H("eliminar(1.5) devuelve false", "__g.eliminar(1.5)", "false"),
            H("Un eliminar fallido no borra nada", "__g.listar().length", "2"),
            H("eliminar(1) devuelve true", "__g.eliminar(1)", "true"),
            H("Después de eliminar queda solo B", "__g.listar()", '["[ ] B"]'),
            H("Los números se recorren tras eliminar", "__g.completar(1)", "true"),
            H("Sin pendientes: 0", "__g.pendientes()", "0"),
        ],
        stdout=[
            dict(stdin="1\nComprar pan\n1\nEstudiar JavaScript\n3\n1\n2\n0\n", asserts=[
                ("Lista la tarea completada: [x] Comprar pan", "regex", r"\[x\]\s*Comprar pan"),
                ("Lista la tarea pendiente: [ ] Estudiar JavaScript", "regex", r"\[ \]\s*Estudiar JavaScript"),
            ]),
            dict(stdin="1\nLeer\n2\n", asserts=[
                R("Termina solo cuando se acaba la entrada", r"^1\. \[ \] Leer$"),
                R("Al terminar se despide", r"^¡Hasta pronto!$"),
            ]),
            dict(stdin="1\nLeche\n1\nPan\n3\n2\n2\n0\n", asserts=[
                R("Completar la tarea 2 la marca", r"^2\. \[x\] Pan$"),
                R("Cuenta una pendiente", r"^Pendientes: 1$"),
            ]),
            dict(stdin="1\nA\n1\nB\n1\nC\n4\n2\n2\n0\n", asserts=[
                R("Eliminar la tarea 2 deja A y C", r"^1\. \[ \] A\n2\. \[ \] C$"),
                R("Quedan 2 pendientes", r"^Pendientes: 2$"),
            ]),
            dict(stdin="3\n1\n4\n1\n9\n", asserts=[
                R("Avisa dos veces que no existe y luego la opción inválida", r"No existe esa tarea[\s\S]*No existe esa tarea[\s\S]*Opción no válida"),
                R("Se despide al acabar la entrada", r"^¡Hasta pronto!$"),
            ]),
        ],
    ),
}


# ------------------------------------------------------------------ desafíos de la semana (D1-D8)
def seg(total):
    d, r = divmod(total, 86400)
    h, r = divmod(r, 3600)
    m, s = divmod(r, 60)
    return ["%d d %d h %d m %d s" % (d, h, m, s), "Minutos totales: " + js(total / 60)]


def collatz(n):
    if n < 1 or n != int(n):
        return ["Inválido"]
    x, pasos, maximo, pares = int(n), 0, int(n), 0
    while x != 1:
        if x % 2 == 0:
            pares += 1
            x //= 2
        else:
            x = 3 * x + 1
        pasos += 1
        maximo = max(maximo, x)
    return ["Pasos: %d" % pasos, "Máximo: %d" % maximo, "Pares: %d" % pares]


def venta(vendedor, monto, fecha):
    return dict(vendedor=vendedor, monto=monto, fecha=fecha)


def ventas_js(lista, esperado, etiqueta, oculta=True):
    return H(etiqueta, "procesarVentas(%s)" % json.dumps(json.dumps(lista, ensure_ascii=False), ensure_ascii=False), esperado, oculta)


VENTAS_A = [venta("Ana", 100, "2024-03-05"), venta("Luis", 50, "2024-03-20"), venta("Ana", 30, "2024-04-01"),
            venta("Luis", 90, "2024-04-02")]
VENTAS_B = [venta("Ana", 100, "2024-03-05"), venta("Bea", "99", "2024-03-06"), venta("Bea", 0, "2024-03-07"),
            venta("Bea", -5, "2024-05-01"), venta("Bea", None, "2024-05-02"), venta("Cris", 10.5, "2025-01-31")]
VENTAS_EMPATE = [venta("Zoe", 40, "2024-01-01"), venta("Ana", 20, "2024-01-02"), venta("Ana", 20, "2024-02-02")]

MOCHILA = "var __i = new Inventario(10); var __m = new MochilaMagica(10);"

PAUSA = "var __d = (ms, v) => new Promise((r) => setTimeout(() => r(v), ms));"


def banco(*lineas_entrada, fin=True):
    return "\n".join(lineas_entrada) + ("\n" if lineas_entrada else "")


TESTS.update({
    "D1": dict(
        stdout=[dict(stdin="%d\n" % t, asserts=[L("Cuenta regresiva de %d segundos" % t, seg(t), oculta=i > 0)])
                for i, t in enumerate([3661, 0, 59, 60, 86400, 100000, 1234567, 90])],
    ),
    "D2": dict(
        stdout=[dict(stdin="%s\n" % n, asserts=[L("Dragón de Collatz con n = %s" % n, collatz(n), oculta=i > 0)])
                for i, n in enumerate([6, 1, 27, 7, 97, 0, -5, 2.5])],
    ),
    "D3": dict(
        strict=True,
        requires="function fusionar(a, b) y function rotar(arreglo, k)",
        harness=[
            H("fusionar intercala dos listas", "fusionar([1, 3, 5], [2, 4, 6])", "[1, 2, 3, 4, 5, 6]", oculta=False),
            H("rotar 2 posiciones a la derecha", "rotar([1, 2, 3, 4, 5], 2)", "[4, 5, 1, 2, 3]", oculta=False),
            H("fusionar con una lista vacía", "fusionar([], [1, 2])", "[1, 2]"),
            H("fusionar conserva los repetidos", "fusionar([1, 1], [1])", "[1, 1, 1]"),
            H("fusionar con una sola lista corta", "fusionar([5], [1, 2])", "[1, 2, 5]"),
            H("fusionar con negativos", "fusionar([-3, 0], [-5, -1, 7])", "[-5, -3, -1, 0, 7]"),
            H("fusionar dos vacías", "fusionar([], [])", "[]"),
            H("fusionar no modifica las originales",
              "(() => { const a = [1, 4], b = [2, 3]; fusionar(a, b); return [a, b]; })()", "[[1, 4], [2, 3]]"),
            H("rotar hacia la izquierda con k negativo", "rotar([1, 2, 3, 4, 5], -1)", "[2, 3, 4, 5, 1]"),
            H("rotar con k mayor que el largo", "rotar([1, 2, 3, 4, 5], 7)", "[4, 5, 1, 2, 3]"),
            H("rotar 0 posiciones", "rotar([1, 2, 3], 0)", "[1, 2, 3]"),
            H("rotar una lista vacía", "rotar([], 3)", "[]"),
            H("rotar con k negativo mayor que el largo", "rotar([1, 2, 3, 4, 5], -6)", "[2, 3, 4, 5, 1]"),
            H("rotar un solo elemento", "rotar([9], 5)", "[9]"),
            H("rotar no modifica el original", "(() => { const a = [1, 2, 3]; rotar(a, 1); return a; })()", "[1, 2, 3]"),
        ],
    ),
    "D4": dict(
        requires="function analizar(texto) y function cifrarCesar(texto, k)",
        harness=[
            H("analizar con puntuación", 'analizar("Hola, mundo! Hola.")', '{ palabras: 3, masLarga: "mundo", unicas: 2 }', oculta=False),
            H("cifrarCesar con k = 3", 'cifrarCesar("Hola, Mundo!", 3)', '"Krod, Pxqgr!"', oculta=False),
            H("analizar un texto vacío", 'analizar("")', '{ palabras: 0, masLarga: "", unicas: 0 }'),
            H("analizar ignora tildes y mayúsculas al contar únicas", 'analizar("¡Canción, canción!")', '{ palabras: 2, masLarga: "canción", unicas: 1 }'),
            H("analizar: la más larga", 'analizar("uno dos tres")', '{ palabras: 3, masLarga: "tres", unicas: 3 }'),
            H("analizar: en empate gana la primera", 'analizar("ab cd")', '{ palabras: 2, masLarga: "ab", unicas: 2 }'),
            H("analizar: dígitos cuentan como parte de la palabra", 'analizar("R2D2 y C3PO")', '{ palabras: 3, masLarga: "r2d2", unicas: 3 }'),
            H("analizar: la ñ es una letra", 'analizar("el ñandú corre")', '{ palabras: 3, masLarga: "ñandú", unicas: 3 }'),
            H("analizar: solo signos", 'analizar("... ??? !!!")', '{ palabras: 0, masLarga: "", unicas: 0 }'),
            H("cifrarCesar descifra con k negativo", 'cifrarCesar("Krod, Pxqgr!", -3)', '"Hola, Mundo!"'),
            H("cifrarCesar con k > 26", 'cifrarCesar("Hola, Mundo!", 29)', '"Krod, Pxqgr!"'),
            H("cifrarCesar da la vuelta al abecedario", 'cifrarCesar("xyz", 3)', '"abc"'),
            H("cifrarCesar conserva mayúsculas", 'cifrarCesar("XYZ", -3)', '"UVW"'),
            H("cifrarCesar no toca ñ ni tildes", 'cifrarCesar("Año", 1)', '"Bñp"'),
            H("cifrarCesar con texto vacío", 'cifrarCesar("", 5)', '""'),
            H("cifrarCesar con k = 0", 'cifrarCesar("Hola", 0)', '"Hola"'),
        ],
    ),
    "D5": dict(
        requires="function procesarVentas(json)",
        harness=[
            ventas_js(VENTAS_A, '{ totalPorVendedor: { Ana: 130, Luis: 140 }, mejorVendedor: "Luis", ventasPorMes: { "2024-03": 2, "2024-04": 2 }, descartadas: 0 }',
                      "Ventas de dos vendedores en dos meses", oculta=False),
            ventas_js([], '{ totalPorVendedor: {}, mejorVendedor: null, ventasPorMes: {}, descartadas: 0 }', "Sin ventas"),
            ventas_js(VENTAS_B, '{ totalPorVendedor: { Ana: 100, Cris: 10.5 }, mejorVendedor: "Ana", ventasPorMes: { "2024-03": 1, "2025-01": 1 }, descartadas: 4 }',
                      "Descarta montos de texto, cero, negativos y nulos"),
            ventas_js(VENTAS_EMPATE, '{ totalPorVendedor: { Zoe: 40, Ana: 40 }, mejorVendedor: "Zoe", ventasPorMes: { "2024-01": 2, "2024-02": 1 }, descartadas: 0 }',
                      "Empate de totales: gana quien apareció primero"),
            ventas_js([venta("Eva", -1, "2024-01-01")], '{ totalPorVendedor: {}, mejorVendedor: null, ventasPorMes: {}, descartadas: 1 }',
                      "Todas las ventas son inválidas"),
            ventas_js([venta("Ñu", 5, "2023-12-31"), venta("Ñu", 7, "2024-01-01")],
                      '{ totalPorVendedor: { "Ñu": 12 }, mejorVendedor: "Ñu", ventasPorMes: { "2023-12": 1, "2024-01": 1 }, descartadas: 0 }',
                      "Meses distintos y nombres con ñ"),
        ],
    ),
    "D6": dict(
        strict=True,
        requires="class Inventario(capacidad) y class MochilaMagica que hereda de Inventario",
        harness=[
            MOCHILA,
            H("agregar cabe en la capacidad", '__i.agregar("espada", 6)', "true", oculta=False),
            H("agregar no cabe (11 > 10)", '__i.agregar("escudo", 5)', "false", oculta=False),
            H("Llenar la capacidad exacta sí vale", '__i.agregar("daga", 4)', "true"),
            H("pesoTotal es 10", "__i.pesoTotal", "10"),
            H("No admite nombres repetidos", '__i.agregar("espada", 1)', "false"),
            H("No admite peso 0", '__i.agregar("aire", 0)', "false"),
            H("No admite peso negativo", '__i.agregar("globo", -1)', "false"),
            H("items en orden de llegada", "__i.items", '["espada", "daga"]'),
            H("items devuelve una copia", "(() => { __i.items.push('x'); return __i.items.length; })()", "2"),
            H("masPesado es la espada", "__i.masPesado()", '"espada"'),
            H("quitar devuelve true", '__i.quitar("espada")', "true"),
            H("quitar de algo que no está devuelve false", '__i.quitar("espada")', "false"),
            H("Tras quitar, el peso baja", "__i.pesoTotal", "4"),
            H("Tras quitar, vuelve a caber", '__i.agregar("martillo", 6)', "true"),
            H("masPesado de un inventario vacío es null", "new Inventario(5).masPesado()", "null"),
            H("En un empate, masPesado es el primero", "(() => { const v = new Inventario(9); v.agregar('a', 3); v.agregar('b', 3); return v.masPesado(); })()", '"a"'),
            H("La mochila es un Inventario", "__m instanceof Inventario", "true"),
            H("En la mochila un yunque de 16 pesa 8", '__m.agregar("yunque", 16)', "true"),
            H("Pesa la mitad en pesoTotal", "__m.pesoTotal", "8"),
            H("Otro objeto que llena justo", '__m.agregar("pesa", 4)', "true"),
            H("La mochila también tiene límite", '__m.agregar("pluma", 1)', "false"),
            H("pesoTotal de la mochila llena es 10", "__m.pesoTotal", "10"),
        ],
    ),
    "D7": dict(
        requires="async function reintentar(tarea, intentos, esperaMs) y async function conLimite(tareas, limite)",
        harness=[
            PAUSA,
            H("Éxito a la primera: un solo intento",
              '(async () => { let n = 0; const r = await reintentar(async () => { n++; return "ok"; }, 3, 10); return [r, n]; })()', '["ok", 1]', oculta=False),
            H("Falla dos veces y a la tercera funciona",
              '(async () => { let n = 0; const r = await reintentar(async () => { n++; if (n < 3) throw new Error("boom"); return "listo"; }, 5, 5); return [r, n]; })()',
              '["listo", 3]', oculta=False),
            H("Si todas fallan lanza el mensaje del último error",
              'reintentar(async () => { throw new Error("boom"); }, 2, 5).then(() => "no falló", (e) => e.message)', '"Falló tras 2 intentos: boom"'),
            H("Con 1 intento también avisa",
              'reintentar(async () => { throw new Error("x"); }, 1, 5).then(() => "no falló", (e) => e.message)', '"Falló tras 1 intentos: x"'),
            H("Con 0 intentos es un error",
              'reintentar(async () => "ok", 0, 5).then(() => "no falló", (e) => e.message)', '"Intentos inválidos"'),
            H("Espera entre intentos (2 pausas de 60 ms)",
              '(async () => { let n = 0; const t = Date.now(); await reintentar(async () => { n++; if (n < 3) throw new Error("x"); return 1; }, 3, 60); return Date.now() - t >= 110; })()', "true"),
            H("No espera después del último fallo",
              '(async () => { const t = Date.now(); await reintentar(async () => { throw new Error("x"); }, 2, 200).catch(() => 0); const ms = Date.now() - t; return ms >= 190 && ms < 350; })()', "true"),
            H("conLimite conserva el orden de los resultados",
              'conLimite([() => __d(30, "a"), () => __d(10, "b"), () => __d(20, "c")], 2)', '["a", "b", "c"]'),
            H("conLimite nunca pasa del límite (máx. 2 a la vez)",
              '(async () => { let activas = 0, maximo = 0; const t = () => async () => { activas++; maximo = Math.max(maximo, activas); await __d(30); activas--; return 1; }; await conLimite([t(), t(), t(), t(), t(), t()], 2); return maximo; })()', "2"),
            H("conLimite aprovecha el límite (6 tareas con límite 2 tardan ~3 tandas)",
              '(async () => { const t0 = Date.now(); await conLimite([1, 2, 3, 4, 5, 6].map(() => () => __d(40)), 2); const ms = Date.now() - t0; return ms >= 110 && ms < 220; })()', "true"),
            H("Con límite mayor que las tareas corren todas juntas",
              '(async () => { let activas = 0, maximo = 0; const t = () => async () => { activas++; maximo = Math.max(maximo, activas); await __d(20); activas--; }; await conLimite([t(), t(), t()], 10); return maximo; })()', "3"),
            H("conLimite([]) da []", "conLimite([], 3)", "[]"),
            H("Si una tarea falla, conLimite falla con ese error",
              'conLimite([() => Promise.reject(new Error("fallo"))], 2).then(() => "no falló", (e) => e.message)', '"fallo"'),
        ],
    ),
    "D8": dict(
        stdout=[
            dict(stdin=banco("CREAR Ana 100", "CREAR Luis 50", "DEPOSITAR Ana 25", "RETIRAR Luis 20", "TRANSFERIR Ana Luis 45", "SALDO Ana", "RESUMEN", "FIN"),
                 asserts=[L("Sesión de ejemplo", ["OK", "OK", "OK", "OK", "OK", "Ana: 80", "Ana: 80", "Luis: 75", "Total: 155", "Fin del programa"], oculta=False)]),
            dict(stdin=banco("crear Ana 10", "CREAR Ana 5", "CREAR Bea -5", "CREAR Bea abc", "CREAR Bea", "", "DEPOSITAR Zoe 5",
                             "DEPOSITAR Ana 0", "DEPOSITAR Ana -3", "RETIRAR Ana 11", "RETIRAR Ana 10", "SALDO Ana", "SALDO Zoe",
                             "BAILAR", "TRANSFERIR Ana Ana 1", "TRANSFERIR Ana Zoe 1"),
                 asserts=[L("Errores, mayúsculas y línea vacía (la entrada se acaba sin FIN)",
                            ["OK", "ERROR: ya existe", "ERROR: monto inválido", "ERROR: monto inválido", "ERROR: argumentos",
                             "ERROR: no existe", "ERROR: monto inválido", "ERROR: monto inválido", "ERROR: fondos insuficientes", "OK",
                             "Ana: 0", "ERROR: no existe", "ERROR: comando desconocido", "ERROR: misma cuenta", "ERROR: no existe",
                             "Fin del programa"])]),
            dict(stdin=banco("RESUMEN", "CREAR Carla 50", "CREAR Ana 50", "CREAR Beto 70.5", "CREAR Dani 0", "RESUMEN", "RESUMEN extra", "FIN", "CREAR Tarde 1"),
                 asserts=[L("RESUMEN ordena por saldo y luego por nombre; nada se ejecuta después de FIN",
                            ["Total: 0", "OK", "OK", "OK", "OK", "Beto: 70.5", "Ana: 50", "Carla: 50", "Dani: 0", "Total: 170.5",
                             "ERROR: argumentos", "Fin del programa"])]),
            dict(stdin=banco("CREAR A 100", "CREAR B 0", "TRANSFERIR A B 100", "TRANSFERIR A B 1", "TRANSFERIR B A abc",
                             "TRANSFERIR B A 50.5", "tranSferir A B 0.5", "SALDO A", "SALDO B", "RESUMEN"),
                 asserts=[L("Transferencias con decimales y errores",
                            ["OK", "OK", "OK", "ERROR: fondos insuficientes", "ERROR: monto inválido", "OK", "OK", "A: 50", "B: 50",
                             "A: 50", "B: 50", "Total: 100", "Fin del programa"])]),
            dict(stdin="", asserts=[L("Sin entrada solo se despide", ["Fin del programa"])]),
            dict(stdin="FIN\nCREAR X 1\n", asserts=[L("FIN corta de inmediato", ["Fin del programa"])]),
        ],
    ),
})
