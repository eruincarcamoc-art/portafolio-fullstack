# -*- coding: utf-8 -*-
"""Pruebas automáticas de cada misión y desafío de PHP.

Cada entrada de TESTS[id] puede tener:
  stdout   : casos {stdin, asserts:[(etiqueta, tipo, argumento)]} que ejecutan el programa con esa entrada.
             tipos: regex | lines | min_lines | digit_lines
  harness  : lista de comprobaciones (etiqueta, expresión PHP, valor esperado en PHP) o textos con una instrucción de
             preparación (por ejemplo "$__c = new Clase();"). Se evalúan con eval() tras incluir el main.php del estudiante
             con la entrada vacía (fgets devuelve false). Usa variables que empiecen por `$__`. Los arrays se comparan
             con claves y valores; los números con tolerancia 1e-6. Las etiquetas no pueden llevar el símbolo |.
  requires : lo que debe definir el código; se muestra si falta.
  strict   : si es True, las "revisiones de estructura" también bloquean la aprobación.
Las etiquetas que empiezan con "🔒 " son pruebas ocultas: el runner no muestra su detalle.
"""
import json
import re

LOCK = "\U0001F512 "


def error_de(llamada):
    """Expresión PHP que devuelve el mensaje de la excepción lanzada por `llamada`, o "no lanzó error"."""
    return '(function () { try { %s; return "no lanzó error"; } catch (Throwable $e) { return $e->getMessage(); } })()' % llamada


def clase_de(llamada):
    """Expresión PHP que devuelve la clase de la excepción lanzada por `llamada`."""
    return '(function () { try { %s; return "no lanzó error"; } catch (Throwable $e) { return get_class($e); } })()' % llamada


def phpf(x):
    """Número como lo imprime `echo` en PHP (precision = 14)."""
    x = float(x)
    return '%.14G' % x


def phps(texto):
    """Texto como literal PHP entre comillas simples."""
    return "'" + texto.replace("\\", "\\\\").replace("'", "\\'") + "'"


def H(label, expr, esperado, oculta=True):
    """Prueba de harness; por defecto oculta (🔒)."""
    return ((LOCK if oculta else "") + label, expr, esperado)


def R(label, patron, oculta=True):
    """Aserción de salida por expresión regular (multilínea)."""
    return ((LOCK if oculta else "") + label, "regex", patron)


def L(label, lineas, oculta=True):
    """Aserción de salida exacta por líneas."""
    return ((LOCK if oculta else "") + label, "lines", lineas)


def hs(visibles, *items):
    """Lista de harness: las primeras `visibles` pruebas se ven; el resto son 🔒. Los textos son preparación."""
    out, n = [], 0
    for it in items:
        if isinstance(it, str):
            out.append(it)
        else:
            out.append(H(it[0], it[1], it[2], oculta=n >= visibles))
            n += 1
    return out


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
    return ["Mínimo: " + phpf(min(notas)), "Máximo: " + phpf(max(notas)), "Promedio: " + phpf(prom),
            "Por encima del promedio: %d" % sum(1 for x in notas if x > prom)]


def caso_notas(notas, visibles=0):
    esperado = boletin(notas)
    return dict(stdin="%d\n%s\n" % (len(notas), "\n".join(phpf(x) for x in notas)),
                asserts=[R(("Boletín de %s: %s" % (notas, e.split(":")[0])), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_factura(precio, uds, visibles=0):
    sub = precio * uds
    iva = sub * 0.15
    tot = sub + iva
    esperado = ["Subtotal: " + phpf(sub), "IVA: " + phpf(iva), "Total: " + phpf(tot), "Cada unidad cuesta: " + phpf(tot / uds)]
    return dict(stdin="%s\n%s\n" % (phpf(precio), phpf(uds)),
                asserts=[R("Compra %sx%s: %s" % (phpf(precio), phpf(uds), e.split(":")[0]), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_agente(nombre, meta, visibles=0):
    esperado = ["Hola, " + nombre, "Meta: " + meta, nombre + " -> " + meta, "Letras en tu nombre: %d" % len(nombre)]
    return dict(stdin="%s\n%s\n" % (nombre, meta),
                asserts=[R("Agente %s: %s" % (nombre, e.split(":")[0].split(" ")[0]), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_celsius(c, oculta=True):
    x = float(c)
    esperado = "%s °C = %s °F = %s K" % (phpf(x), phpf(x * 9 / 5 + 32), phpf(x + 273.15))
    return dict(stdin="%s\n" % c, asserts=[R("%s °C en Fahrenheit y Kelvin" % c, linea(esperado), oculta)])


def caso_fizz(n, oculta=True):
    patron = r"^" + r"\n".join(re.escape(x) for x in fizz(n)) + r"$"
    asserts = [R("FizzBuzz hasta %d con su marcador" % n, patron, oculta)]
    if n == 0:
        asserts.append(R("Con n = 0 no se imprime ningún número", r"\A(?![\s\S]*^1$)"))
    return dict(stdin="%d\n" % n, asserts=asserts)


API = '$__api(["metodo" => "%s", "ruta" => "%s"%s])'


def api(metodo, ruta, cuerpo=None):
    return API % (metodo, ruta, ', "cuerpo" => ' + cuerpo if cuerpo else "")


def pedido(cliente, items, cupon=None):
    d = {"cliente": cliente, "items": items}
    if cupon:
        d["cupon"] = cupon
    return phps(json.dumps(d, ensure_ascii=False))


def item(precio, cantidad):
    return {"producto": "x", "precio": precio, "cantidad": cantidad}


TESTS = {
    "1.1": dict(
        strict=True,
        stdout=[
            caso_agente("Ana", "construir un juego", visibles=2),
            caso_agente("Bartolome", "ser maestro ninja"),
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
            caso_celsius("100", oculta=False),
            caso_celsius("0"),
            caso_celsius("-40"),
            caso_celsius("25"),
            caso_celsius("36.6"),
        ],
    ),
    "2.1": dict(
        strict=True,
        requires="function diasDelMes(int $mes, int $anio): int",
        harness=hs(2,
            ("diasDelMes(2, 2024) es 29", "diasDelMes(2, 2024)", "29"),
            ("diasDelMes(1, 2024) es 31", "diasDelMes(1, 2024)", "31"),
            ("Febrero de 1900 (no bisiesto)", "diasDelMes(2, 1900)", "28"),
            ("Febrero de 2000 (bisiesto)", "diasDelMes(2, 2000)", "29"),
            ("Febrero de 2100 (no bisiesto)", "diasDelMes(2, 2100)", "28"),
            ("Febrero de 2023", "diasDelMes(2, 2023)", "28"),
            ("Abril tiene 30", "diasDelMes(4, 2023)", "30"),
            ("Septiembre tiene 30", "diasDelMes(9, 2024)", "30"),
            ("Noviembre tiene 30", "diasDelMes(11, 2024)", "30"),
            ("Diciembre tiene 31", "diasDelMes(12, 2023)", "31"),
            ("Mes 0 es inválido", "diasDelMes(0, 2024)", "0"),
            ("Mes 13 es inválido", "diasDelMes(13, 2024)", "0"),
            ("Un mes negativo es inválido", "diasDelMes(-1, 2024)", "0"),
        ),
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
            caso_notas([10, 20.5]),
        ],
    ),
    "3.2": dict(
        requires="function esPrimo(int $n): bool y function factorizar(int $n): array",
        harness=hs(2,
            ("esPrimo(2) es true", "esPrimo(2)", "true"),
            ("esPrimo(17) es true", "esPrimo(17)", "true"),
            ("esPrimo(0) es false", "esPrimo(0)", "false"),
            ("esPrimo(1) es false", "esPrimo(1)", "false"),
            ("esPrimo(-7) es false", "esPrimo(-7)", "false"),
            ("esPrimo(4) es false", "esPrimo(4)", "false"),
            ("esPrimo(9) es false", "esPrimo(9)", "false"),
            ("esPrimo(25) es false", "esPrimo(25)", "false"),
            ("esPrimo(29) es true", "esPrimo(29)", "true"),
            ("esPrimo(97) es true", "esPrimo(97)", "true"),
            ("esPrimo(7919) es true", "esPrimo(7919)", "true"),
            ("factorizar(12)", "factorizar(12)", "[2, 2, 3]"),
            ("factorizar(360)", "factorizar(360)", "[2, 2, 2, 3, 3, 5]"),
            ("factorizar un primo", "factorizar(97)", "[97]"),
            ("factorizar una potencia de 2", "factorizar(64)", "[2, 2, 2, 2, 2, 2]"),
            ("factorizar(1) es vacío", "factorizar(1)", "[]"),
            ("factorizar(0) es vacío", "factorizar(0)", "[]"),
            ("factorizar un negativo es vacío", "factorizar(-12)", "[]"),
            ("factorizar un cuadrado de primo", "factorizar(49)", "[7, 7]"),
        ),
        stdout=[dict(stdin="", asserts=[("Imprime los primos hasta 30 (incluye el 29)", "regex", r"(?<!\d)29(?!\d)"),
                                        ("No imprime el 25", "regex", r"\A(?![\s\S]*^25$)")])],
    ),
    "4.1": dict(
        requires="function esPalindromo(string $texto): bool y function palabraMasLarga(string $frase): string",
        harness=hs(2,
            ('"Anita lava la tina" es palíndromo', 'esPalindromo("Anita lava la tina")', "true"),
            ('"Hola mundo" no es palíndromo', 'esPalindromo("Hola mundo")', "false"),
            ("\"Php\" ignorando mayúsculas es palíndromo", 'esPalindromo("Php")', "true"),
            ('"Reconocer" es palíndromo', 'esPalindromo("Reconocer")', "true"),
            ('"Oso" es palíndromo', 'esPalindromo("Oso")', "true"),
            ("Ignora la puntuación", 'esPalindromo("A man, a plan, a canal: Panama")', "true"),
            ("Ignora signos y mayúsculas", 'esPalindromo("No lemon, no melon!")', "true"),
            ("Los dígitos cuentan", 'esPalindromo("12321")', "true"),
            ("Dígitos y letras que no coinciden", 'esPalindromo("a1b")', "false"),
            ("Un solo carácter es palíndromo", 'esPalindromo("x")', "true"),
            ("palabraMasLarga elige la más larga", 'palabraMasLarga("el perro corre rapido")', '"rapido"'),
            ("palabraMasLarga conserva las mayúsculas", 'palabraMasLarga("un Dos TRES")', '"TRES"'),
            ("En un empate gana la primera", 'palabraMasLarga("ab cd ef")', '"ab"'),
            ("La puntuación cuenta como parte de la palabra", 'palabraMasLarga("hola, mundo!")', '"mundo!"'),
            ("Espacios repetidos y en los bordes", 'palabraMasLarga("   uno    tres  ")', '"tres"'),
            ("Texto vacío", 'palabraMasLarga("")', '""'),
            ("Solo espacios", 'palabraMasLarga("    ")', '""'),
        ),
    ),
    "4.2": dict(
        requires="las funciones pares, cuadrados, sumar, porLongitud y contarPorInicial",
        harness=hs(2,
            ("pares([1, 2, 3, 4, 5, 6]) da [2, 4, 6]", "pares([1, 2, 3, 4, 5, 6])", "[2, 4, 6]"),
            ("pares([1, 3]) da []", "pares([1, 3])", "[]"),
            ("pares renumera las claves", "array_keys(pares([1, 2, 3, 4]))", "[0, 1]"),
            ("pares con negativos y cero", "pares([-4, -3, 0, 7])", "[-4, 0]"),
            ("pares([]) da []", "pares([])", "[]"),
            ("cuadrados([1, 2, 3]) da [1, 4, 9]", "cuadrados([1, 2, 3])", "[1, 4, 9]"),
            ("cuadrados con negativos", "cuadrados([-3, 0])", "[9, 0]"),
            ("cuadrados([]) da []", "cuadrados([])", "[]"),
            ("sumar([10, 20, 30]) da 60", "sumar([10, 20, 30])", "60"),
            ("sumar([]) da 0", "sumar([])", "0"),
            ("sumar con decimales y negativos", "sumar([1.5, -0.5, 2])", "3"),
            ("porLongitud ordena de la más larga a la más corta",
             'porLongitud(["pan", "queso", "te", "arroz"])', '["queso", "arroz", "pan", "te"]'),
            ("porLongitud con empates conserva el orden", 'porLongitud(["aa", "bb", "c", "dd"])', '["aa", "bb", "dd", "c"]'),
            ("porLongitud([]) da []", "porLongitud([])", "[]"),
            ("No modifica el array original",
             '(function () { $a = ["aa", "b", "cccc"]; porLongitud($a); pares([1, 2]); cuadrados([1]); return $a; })()',
             '["aa", "b", "cccc"]'),
            ("contarPorInicial agrupa sin distinguir mayúsculas",
             'json_encode(contarPorInicial(["Pan", "pera", "Queso"]))', "'{\"p\":2,\"q\":1}'"),
            ("contarPorInicial ordena las letras", 'json_encode(contarPorInicial(["zeta", "alfa", "Zorro", "beta"]))',
             "'{\"a\":1,\"b\":1,\"z\":2}'"),
            ("contarPorInicial ignora los textos vacíos", 'json_encode(contarPorInicial(["", "uno", "", "uva"]))', "'{\"u\":2}'"),
            ("contarPorInicial([]) da []", "contarPorInicial([])", "[]"),
        ),
    ),
    "5.1": dict(
        requires="function resumenPedido(string $json): array y function respuestaOk(array $datos): string",
        harness=hs(2,
            ("Pedido de Ana: 3 unidades y total 49",
             "resumenPedido(%s)" % pedido("Ana", [item(25, 1), item(12, 2)]),
             '["cliente" => "Ana", "unidades" => 3, "total" => 49]'),
            ("Pedido vacío: 0 unidades y total 0",
             "resumenPedido(%s)" % pedido("Luis", []), '["cliente" => "Luis", "unidades" => 0, "total" => 0]'),
            ("Precios con decimales: 4 por 2.5 = 10",
             "resumenPedido(%s)" % pedido("Eva", [item(2.5, 4)]), '["cliente" => "Eva", "unidades" => 4, "total" => 10]'),
            ("Cupón DESC10: 10 % de descuento",
             "resumenPedido(%s)" % pedido("Ana", [item(100, 1)], "DESC10"), '["cliente" => "Ana", "unidades" => 1, "total" => 90]'),
            ("Un cupón en minúsculas no vale",
             "resumenPedido(%s)" % pedido("Ana", [item(100, 1)], "desc10"), '["cliente" => "Ana", "unidades" => 1, "total" => 100]'),
            ("Un cupón desconocido no descuenta",
             "resumenPedido(%s)" % pedido("Bea", [item(10, 3)], "OTRO"), '["cliente" => "Bea", "unidades" => 3, "total" => 30]'),
            ("Descuento sobre varios ítems",
             "resumenPedido(%s)" % pedido("Cris", [item(50, 2), item(20, 5)], "DESC10"), '["cliente" => "Cris", "unidades" => 7, "total" => 180]'),
            ("Texto que no es JSON", "resumenPedido('esto no es json')", '["error" => "Pedido inválido"]'),
            ("Texto vacío", "resumenPedido('')", '["error" => "Pedido inválido"]'),
            ("JSON sin items", """resumenPedido('{"cliente":"Eva"}')""", '["error" => "Pedido inválido"]'),
            ("JSON que no es un objeto", "resumenPedido('42')", '["error" => "Pedido inválido"]'),
            ("respuestaOk con datos", 'respuestaOk(["id" => 1])', """'{"ok":true,"datos":{"id":1}}'"""),
            ("respuestaOk con lista vacía", "respuestaOk([])", """'{"ok":true,"datos":[]}'"""),
            ("respuestaOk con una lista", "respuestaOk([1, 2, 3])", """'{"ok":true,"datos":[1,2,3]}'"""),
            ("respuestaOk con un número decimal", 'respuestaOk(["precio" => 2.5])', """'{"ok":true,"datos":{"precio":2.5}}'"""),
        ),
    ),
    "5.2": dict(
        requires="class Persona con constructor(string $nombre, int $edad), saludar(), esMayor() y cumplirAnios(int $anios = 1)",
        harness=hs(3,
            "$__p = new Persona('Ana', 25); $__q = $__p->cumplirAnios();",
            ('nombre es "Ana"', "$__p->nombre", '"Ana"'),
            ("edad es 25", "$__p->edad", "25"),
            ('saludar() es "Hola, soy Ana"', "$__p->saludar()", '"Hola, soy Ana"'),
            ("cumplirAnios devuelve la edad 26", "$__q->edad", "26"),
            ("El original sigue con 25", "$__p->edad", "25"),
            ("Devuelve un objeto nuevo (no el mismo)", "$__q !== $__p", "true"),
            ("La copia conserva el nombre", "$__q->nombre", '"Ana"'),
            ("cumplirAnios(10) suma 10", "$__p->cumplirAnios(10)->edad", "35"),
            ("cumplirAnios encadenado", "$__p->cumplirAnios()->cumplirAnios()->edad", "27"),
            ("Tras encadenar, el original sigue en 25", "$__p->edad", "25"),
            ("Con 25 años es mayor", "$__p->esMayor()", "true"),
            ("Con 18 años es mayor", "(new Persona('Eva', 18))->esMayor()", "true"),
            ("Con 17 años no es mayor", "(new Persona('Leo', 17))->esMayor()", "false"),
            ("Con 0 años no es mayor", "(new Persona('Bebe', 0))->esMayor()", "false"),
            ("Un menor al cumplir 1 año pasa a mayor", "(new Persona('Leo', 17))->cumplirAnios()->esMayor()", "true"),
            ("Una edad que no es número lanza TypeError",
             '(function () { try { new Persona("Ana", "abc"); return "no lanzó"; } catch (TypeError $e) { return "TypeError"; } })()',
             '"TypeError"'),
        ),
    ),
    "6.1": dict(
        requires="class CuentaBancaria con constructor(titular, saldoInicial), depositar, retirar, getSaldo y transferir",
        harness=hs(2,
            "$__c = new CuentaBancaria('Ana', 100); $__d = new CuentaBancaria('Luis', 10);",
            ('titular es "Ana"', "$__c->titular", '"Ana"'),
            ("depositar(50) devuelve true", "$__c->depositar(50)", "true"),
            ("retirar(500) con saldo 150 devuelve false", "$__c->retirar(500)", "false"),
            ("retirar(30) devuelve true", "$__c->retirar(30)", "true"),
            ("depositar(-10) devuelve false", "$__c->depositar(-10)", "false"),
            ("depositar(0) devuelve false", "$__c->depositar(0)", "false"),
            ("retirar(-5) devuelve false", "$__c->retirar(-5)", "false"),
            ("retirar(0) devuelve false", "$__c->retirar(0)", "false"),
            ("getSaldo() queda en 120", "$__c->getSaldo()", "120"),
            ("Retirar justo todo el saldo es válido", "(new CuentaBancaria('Eva', 40))->retirar(40)", "true"),
            ("Una cuenta nueva sin saldo inicial empieza en 0", "(new CuentaBancaria('Eva'))->getSaldo()", "0"),
            ("El saldo no se puede cambiar desde fuera",
             '(function () use ($__c) { try { $__c->saldo = 999; } catch (Error $e) {} return $__c->getSaldo(); })()', "120"),
            ("El titular es readonly",
             '(function () use ($__c) { try { $__c->titular = "X"; return "cambió"; } catch (Error $e) { return "Error"; } })()',
             '"Error"'),
            ("transferir(20) devuelve true", "$__c->transferir($__d, 20)", "true"),
            ("El origen baja a 100", "$__c->getSaldo()", "100"),
            ("El destino sube a 30", "$__d->getSaldo()", "30"),
            ("transferir más de lo que hay devuelve false", "$__c->transferir($__d, 500)", "false"),
            ("Una transferencia fallida no mueve nada", "[$__c->getSaldo(), $__d->getSaldo()]", "[100, 30]"),
            ("Transferir a la misma cuenta devuelve false", "$__c->transferir($__c, 10)", "false"),
            ("Transferir a la misma cuenta no cambia el saldo", "$__c->getSaldo()", "100"),
            ("Transferir un monto negativo devuelve false", "$__c->transferir($__d, -5)", "false"),
            ("Transferir cero devuelve false", "$__c->transferir($__d, 0)", "false"),
            ("Tras los rechazos todo sigue igual", "[$__c->getSaldo(), $__d->getSaldo()]", "[100, 30]"),
        ),
    ),
    "6.2": dict(
        requires="interface Figura, abstract class Forma, class Circulo(radio), Cuadrado(lado) y Rectangulo(ancho, alto), areaTotal(array) y mayorArea(array)",
        harness=hs(2,
            ("Circulo de radio 1: área π", "(new Circulo(1))->area()", "M_PI"),
            ("Circulo de radio 2: área 4π", "(new Circulo(2))->area()", "4 * M_PI"),
            ("Cuadrado de lado 3: área 9", "(new Cuadrado(3))->area()", "9"),
            ("Rectangulo de 2 por 5: área 10", "(new Rectangulo(2, 5))->area()", "10"),
            ("Un Circulo es una Figura", "(new Circulo(1)) instanceof Figura", "true"),
            ("Un Cuadrado es una Forma", "(new Cuadrado(1)) instanceof Forma", "true"),
            ("Un Rectangulo es una Forma", "(new Rectangulo(1, 2)) instanceof Forma", "true"),
            ("describir() de un Cuadrado de lado 3", "(new Cuadrado(3))->describir()", '"Cuadrado con área 9"'),
            ("describir() de un Circulo de radio 2", "(new Circulo(2))->describir()", '"Circulo con área 12.57"'),
            ("describir() de un Rectangulo", "(new Rectangulo(2, 3.5))->describir()", '"Rectangulo con área 7"'),
            ("areaTotal de cuadrados 2 y 3 es 13", "areaTotal([new Cuadrado(2), new Cuadrado(3)])", "13"),
            ("areaTotal([]) es 0", "areaTotal([])", "0"),
            ("areaTotal mezcla figuras", "areaTotal([new Rectangulo(1, 2), new Cuadrado(1), new Circulo(1)])", "3 + M_PI"),
            ("mayorArea elige la de mayor área",
             "mayorArea([new Cuadrado(2), new Circulo(1), new Rectangulo(1, 5)])->describir()", '"Rectangulo con área 5"'),
            ("mayorArea con empate gana la primera",
             "mayorArea([new Cuadrado(2), new Rectangulo(1, 4)])->describir()", '"Cuadrado con área 4"'),
            ("mayorArea([]) es null", "mayorArea([])", "null"),
            ("mayorArea de una sola figura", "mayorArea([new Circulo(1)]) instanceof Circulo", "true"),
        ),
    ),
    "7.1": dict(
        requires="function leerEdad(string $texto): int y function edadSegura(string $texto): ?int",
        harness=hs(3,
            ('leerEdad("25") devuelve 25', 'leerEdad("25")', "25"),
            ('leerEdad("abc") lanza "Edad inválida"', error_de('leerEdad("abc")'), '"Edad inválida"'),
            ('leerEdad("-3") lanza "Edad fuera de rango"', error_de('leerEdad("-3")'), '"Edad fuera de rango"'),
            ('leerEdad("2.5") lanza "Edad inválida"', error_de('leerEdad("2.5")'), '"Edad inválida"'),
            ('leerEdad("200") lanza "Edad fuera de rango"', error_de('leerEdad("200")'), '"Edad fuera de rango"'),
            ('leerEdad("") lanza "Edad inválida"', error_de('leerEdad("")'), '"Edad inválida"'),
            ('leerEdad("12abc") lanza "Edad inválida"', error_de('leerEdad("12abc")'), '"Edad inválida"'),
            ('leerEdad("0") es válida', 'leerEdad("0")', "0"),
            ('leerEdad("120") es válida', 'leerEdad("120")', "120"),
            ('leerEdad("121") está fuera de rango', error_de('leerEdad("121")'), '"Edad fuera de rango"'),
            ('Los espacios de los extremos no molestan', 'leerEdad(" 42 ")', "42"),
            ("Texto inválido lanza InvalidArgumentException", clase_de('leerEdad("hola")'), '"InvalidArgumentException"'),
            ("Fuera de rango lanza RangeException", clase_de('leerEdad("999")'), '"RangeException"'),
            ('edadSegura("40") devuelve 40', 'edadSegura("40")', "40"),
            ('edadSegura("hola") devuelve null', 'edadSegura("hola")', "null"),
            ('edadSegura("150") devuelve null', 'edadSegura("150")', "null"),
            ('edadSegura("0") devuelve 0 (no null)', 'edadSegura("0")', "0"),
            ('edadSegura("") devuelve null', 'edadSegura("")', "null"),
        ),
    ),
    "7.2": dict(
        requires="enum Estado: string (Pendiente, Hecho, Archivado) con etiqueta() y siguiente(), function estadoDe(string): ?Estado y class Punto con x, y readonly y mover()",
        harness=hs(2,
            ('Estado::Hecho tiene el valor "hecho"', "Estado::Hecho->value", '"hecho"'),
            ('etiqueta() de Pendiente es "Pendiente"', "Estado::Pendiente->etiqueta()", '"Pendiente"'),
            ('etiqueta() de Archivado es "Archivado"', "Estado::Archivado->etiqueta()", '"Archivado"'),
            ("Hay tres casos", "count(Estado::cases())", "3"),
            ('estadoDe("hecho") es Estado::Hecho', 'estadoDe("hecho")', "Estado::Hecho"),
            ('estadoDe("archivado") es Estado::Archivado', 'estadoDe("archivado")', "Estado::Archivado"),
            ('estadoDe("otro") es null', 'estadoDe("otro")', "null"),
            ('estadoDe("Hecho") con mayúscula es null', 'estadoDe("Hecho")', "null"),
            ('estadoDe("") es null', 'estadoDe("")', "null"),
            ("Pendiente pasa a Hecho", "Estado::Pendiente->siguiente()", "Estado::Hecho"),
            ("Hecho pasa a Archivado", "Estado::Hecho->siguiente()", "Estado::Archivado"),
            ("Archivado se queda en Archivado", "Estado::Archivado->siguiente()", "Estado::Archivado"),
            ("siguiente encadenado", "Estado::Pendiente->siguiente()->siguiente()", "Estado::Archivado"),
            "$__p = new Punto(1, 2); $__m = $__p->mover(3, 4);",
            ("mover(3, 4) da x = 4", "$__m->x", "4"),
            ("mover(3, 4) da y = 6", "$__m->y", "6"),
            ("El punto original no cambia", "$__p->x", "1"),
            ("mover con negativos", "$__p->mover(-1, -2)->y", "0"),
            ("mover encadenado", "$__p->mover(1, 1)->mover(1, 1)->x", "3"),
            ("Punto es inmutable (readonly)",
             '(function () use ($__p) { try { $__p->x = 9; return "cambió"; } catch (Error $e) { return "Error"; } })()', '"Error"'),
        ),
    ),
    "8.1": dict(
        requires="las funciones formatear, sumarDias, diasEntre, esFinDeSemana y proximoLaboral",
        harness=hs(2,
            ('formatear("2024-12-25") da "25/12/2024"', 'formatear("2024-12-25")', '"25/12/2024"'),
            ('formatear("2024-01-05") conserva el cero', 'formatear("2024-01-05")', '"05/01/2024"'),
            ('sumarDias("2024-02-27", 3) cruza el 29 de febrero', 'sumarDias("2024-02-27", 3)', '"2024-03-01"'),
            ('sumarDias("2023-12-30", 5) cambia de año', 'sumarDias("2023-12-30", 5)', '"2024-01-04"'),
            ("sumarDias con días negativos", 'sumarDias("2024-03-01", -1)', '"2024-02-29"'),
            ("sumarDias con 0 días", 'sumarDias("2024-05-05", 0)', '"2024-05-05"'),
            ('diasEntre("2024-01-01", "2024-03-01") es 60', 'diasEntre("2024-01-01", "2024-03-01")', "60"),
            ("diasEntre en el mismo día es 0", 'diasEntre("2024-05-05", "2024-05-05")', "0"),
            ("diasEntre es negativo si la segunda es anterior", 'diasEntre("2024-03-01", "2024-01-01")', "-60"),
            ("diasEntre cruza años", 'diasEntre("2023-12-31", "2024-01-01")', "1"),
            ("2024-06-15 es sábado", 'esFinDeSemana("2024-06-15")', "true"),
            ("2024-06-16 es domingo", 'esFinDeSemana("2024-06-16")', "true"),
            ("2024-06-17 es lunes", 'esFinDeSemana("2024-06-17")', "false"),
            ("2024-06-14 es viernes", 'esFinDeSemana("2024-06-14")', "false"),
            ("Del viernes se pasa al lunes", 'proximoLaboral("2024-06-14")', '"2024-06-17"'),
            ("Del sábado se pasa al lunes", 'proximoLaboral("2024-06-15")', '"2024-06-17"'),
            ("Del domingo se pasa al lunes", 'proximoLaboral("2024-06-16")', '"2024-06-17"'),
            ("Del lunes se pasa al martes", 'proximoLaboral("2024-06-17")', '"2024-06-18"'),
            ("proximoLaboral cruza el fin de año", 'proximoLaboral("2023-12-29")', '"2024-01-01"'),
        ),
    ),
    "8.2": dict(
        requires="function crearServidor(): Closure que devuelva manejar(array $peticion): array",
        harness=hs(2,
            "$__api = crearServidor();",
            ("GET /productos responde 200", api("GET", "/productos") + '["status"]', "200"),
            ("GET /productos trae 2 productos", "count(" + api("GET", "/productos") + '["body"])', "2"),
            ("GET /productos/2 trae el Mouse", api("GET", "/productos/2") + '["body"]',
             '["id" => 2, "nombre" => "Mouse", "precio" => 12]'),
            ("GET /productos/99 responde 404", api("GET", "/productos/99") + '["status"]', "404"),
            ("GET /productos/abc responde 404", api("GET", "/productos/abc") + '["status"]', "404"),
            '$__r = ' + api("POST", "/productos", '["nombre" => "Monitor", "precio" => 150]') + ';',
            ("POST válido responde 201", '$__r["status"]', "201"),
            ("POST devuelve el producto con id 3", '$__r["body"]', '["id" => 3, "nombre" => "Monitor", "precio" => 150]'),
            ("Después del POST hay 3 productos", "count(" + api("GET", "/productos") + '["body"])', "3"),
            ("POST sin nombre responde 400", api("POST", "/productos", '["precio" => 5]') + '["status"]', "400"),
            ("POST con precio 0 responde 400",
             api("POST", "/productos", '["nombre" => "Gratis", "precio" => 0]') + '["status"]', "400"),
            ("POST con precio negativo responde 400",
             api("POST", "/productos", '["nombre" => "Raro", "precio" => -4]') + '["status"]', "400"),
            ("Un POST rechazado no agrega nada", "count(" + api("GET", "/productos") + '["body"])', "3"),
            ("POST sin cuerpo responde 400", api("POST", "/productos") + '["status"]', "400"),
            ("Otra ruta responde 404", api("DELETE", "/usuarios") + '["status"]', "404"),
            ("PUT a /productos responde 404", api("PUT", "/productos") + '["status"]', "404"),
            ("DELETE /productos/99 responde 404", api("DELETE", "/productos/99") + '["status"]', "404"),
            '$__borr = ' + api("DELETE", "/productos/2") + ';',
            ("DELETE /productos/2 responde 200", '$__borr["status"]', "200"),
            ("DELETE devuelve el producto borrado", '$__borr["body"]', '["id" => 2, "nombre" => "Mouse", "precio" => 12]'),
            ("Tras borrar quedan 2 productos", "count(" + api("GET", "/productos") + '["body"])', "2"),
            ("El producto borrado ya no existe", api("GET", "/productos/2") + '["status"]', "404"),
            ("Borrarlo otra vez responde 404", api("DELETE", "/productos/2") + '["status"]', "404"),
            '$__nuevo = ' + api("POST", "/productos", '["nombre" => "Cable", "precio" => 3]') + ';',
            ("Los ids nunca se reutilizan: el nuevo es el 4", '$__nuevo["body"]["id"]', "4"),
            ("GET /productos/4 encuentra el Cable", api("GET", "/productos/4") + '["body"]["nombre"]', '"Cable"'),
            ("Cada servidor tiene sus propios datos", 'count(crearServidor()(["metodo" => "GET", "ruta" => "/productos"])["body"])', "2"),
        ),
    ),
    "8.3": dict(
        requires="class GestorTareas con agregar, completar, pendientes y listar",
        harness=hs(2,
            "$__g = new GestorTareas();",
            ('agregar("A") devuelve 1', '$__g->agregar("A")', "1"),
            ('agregar("B") devuelve 2', '$__g->agregar("B")', "2"),
            ("completar(1) devuelve true", "$__g->completar(1)", "true"),
            ("completar(5) devuelve false", "$__g->completar(5)", "false"),
            ("completar(0) devuelve false", "$__g->completar(0)", "false"),
            ("completar(-1) devuelve false", "$__g->completar(-1)", "false"),
            ("pendientes() es 1", "$__g->pendientes()", "1"),
            ('listar() da ["[x] A", "[ ] B"]', "$__g->listar()", '["[x] A", "[ ] B"]'),
            ("Completar dos veces sigue siendo válido", "$__g->completar(1)", "true"),
            ("Completar dos veces no cambia pendientes", "$__g->pendientes()", "1"),
            ("El tercer id es 3", '$__g->agregar("C")', "3"),
            ("Una tarea nueva está pendiente", "$__g->pendientes()", "2"),
            ('listar() mantiene el orden', "$__g->listar()", '["[x] A", "[ ] B", "[ ] C"]'),
            ("Un gestor nuevo no tiene tareas", "(new GestorTareas())->listar()", "[]"),
            ("Un gestor nuevo tiene 0 pendientes", "(new GestorTareas())->pendientes()", "0"),
            ("Los gestores no comparten tareas", '(function () { $a = new GestorTareas(); $a->agregar("x"); return (new GestorTareas())->agregar("y"); })()', "1"),
        ),
        stdout=[
            dict(stdin="1\nComprar pan\n1\nEstudiar PHP\n3\n1\n2\n0\n", asserts=[
                ("Lista la tarea completada: [x] Comprar pan", "regex", r"^\[x\] Comprar pan$"),
                ("Lista la tarea pendiente: [ ] Estudiar PHP", "regex", r"^\[ \] Estudiar PHP$"),
                R("Muestra Pendientes: 1", r"^Pendientes: 1$"),
            ]),
            dict(stdin="1\nLeer\n2\n", asserts=[
                ("Termina solo cuando se acaba la entrada", "regex", r"^\[ \] Leer$"),
            ]),
            dict(stdin="1\nA\n1\nB\n3\n9\n3\nabc\n3\n2\n2\n0\n1\nNo debe entrar\n", asserts=[
                R("Ids inexistentes no rompen y B sigue pendiente", r"^\[x\] B$"),
                R("El menú se detiene en el 0", r"\A(?![\s\S]*No debe entrar)"),
                R("Dos tareas con una completada: Pendientes 1", r"^Pendientes: 1$"),
            ]),
            dict(stdin="2\n", asserts=[
                R("Lista vacía: Pendientes 0", r"^Pendientes: 0$"),
            ]),
            dict(stdin="1\nTarea con varias palabras\n3\n1\n2\n", asserts=[
                R("Títulos con espacios", r"^\[x\] Tarea con varias palabras$"),
            ]),
        ],
    ),
}


# ------------------------------------------------------------------ desafíos de la semana (D1-D8)
def seg(total):
    d, r = divmod(total, 86400)
    h, r = divmod(r, 3600)
    m, s = divmod(r, 60)
    return ["%d d %d h %d m %d s" % (d, h, m, s), "Minutos totales: " + phpf(total / 60)]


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


def ventas_php(lista, esperado, etiqueta, oculta=True):
    return H(etiqueta, "procesarVentas(%s)" % phps(json.dumps(lista, ensure_ascii=False)), esperado, oculta)


VENTAS_A = [venta("Ana", 100, "2024-03-05"), venta("Luis", 50, "2024-03-20"), venta("Ana", 30, "2024-04-01"),
            venta("Luis", 90, "2024-04-02")]
VENTAS_B = [venta("Ana", 100, "2024-03-05"), venta("Bea", "99", "2024-03-06"), venta("Bea", 0, "2024-03-07"),
            venta("Bea", -5, "2024-05-01"), venta("Bea", None, "2024-05-02"), venta("Cris", 10.5, "2025-01-31")]
VENTAS_EMPATE = [venta("Zoe", 40, "2024-01-01"), venta("Ana", 20, "2024-01-02"), venta("Ana", 20, "2024-02-02")]

MOCHILA = "$__i = new Inventario(10); $__m = new MochilaMagica(10);"


def banco(*lineas_entrada):
    return "\n".join(lineas_entrada) + ("\n" if lineas_entrada else "")


ALERTAS = ('["info|Todo bien", "CRITICO|Disco lleno", "aviso|Poca RAM", "critico|CPU al 100", "mal formato", '
           '"extra|algo raro", "aviso|"]')

TESTS.update({
    "D1": dict(
        stdout=[dict(stdin="%d\n" % t, asserts=[L("Cuenta regresiva de %d segundos" % t, seg(t), oculta=i > 0)])
                for i, t in enumerate([3661, 0, 59, 60, 86400, 100000, 1234567, 90])],
    ),
    "D2": dict(
        stdout=[dict(stdin="%s\n" % n, asserts=[L("Dragón de Collatz con n = %s" % n, collatz(float(n)), oculta=i > 0)])
                for i, n in enumerate(["6", "1", "27", "7", "97", "0", "-5", "2.5"])],
    ),
    "D3": dict(
        requires="function fusionar(array $a, array $b): array y function rotar(array $arreglo, int $k): array",
        harness=hs(2,
            ("fusionar intercala dos listas", "fusionar([1, 3, 5], [2, 4, 6])", "[1, 2, 3, 4, 5, 6]"),
            ("rotar 2 posiciones a la derecha", "rotar([1, 2, 3, 4, 5], 2)", "[4, 5, 1, 2, 3]"),
            ("fusionar con una lista vacía", "fusionar([], [1, 2])", "[1, 2]"),
            ("fusionar conserva los repetidos", "fusionar([1, 1], [1])", "[1, 1, 1]"),
            ("fusionar con una sola lista corta", "fusionar([5], [1, 2])", "[1, 2, 5]"),
            ("fusionar con negativos", "fusionar([-3, 0], [-5, -1, 7])", "[-5, -3, -1, 0, 7]"),
            ("fusionar dos vacías", "fusionar([], [])", "[]"),
            ("fusionar no modifica las originales",
             "(function () { $a = [1, 4]; $b = [2, 3]; fusionar($a, $b); return [$a, $b]; })()", "[[1, 4], [2, 3]]"),
            ("rotar hacia la izquierda con k negativo", "rotar([1, 2, 3, 4, 5], -1)", "[2, 3, 4, 5, 1]"),
            ("rotar con k mayor que el largo", "rotar([1, 2, 3, 4, 5], 7)", "[4, 5, 1, 2, 3]"),
            ("rotar 0 posiciones", "rotar([1, 2, 3], 0)", "[1, 2, 3]"),
            ("rotar una lista vacía", "rotar([], 3)", "[]"),
            ("rotar con k negativo mayor que el largo", "rotar([1, 2, 3, 4, 5], -6)", "[2, 3, 4, 5, 1]"),
            ("rotar un solo elemento", "rotar([9], 5)", "[9]"),
            ("rotar devuelve las claves ordenadas", "json_encode(rotar([1, 2, 3], 1))", "'[3,1,2]'"),
            ("rotar no modifica el original", "(function () { $a = [1, 2, 3]; rotar($a, 1); return $a; })()", "[1, 2, 3]"),
        ),
    ),
    "D4": dict(
        requires="function analizar(string $texto): array y function cifrarCesar(string $texto, int $k): string",
        harness=hs(2,
            ("analizar con puntuación", 'analizar("Hola, mundo! Hola.")', '["palabras" => 3, "masLarga" => "mundo", "unicas" => 2]'),
            ("cifrarCesar con k = 3", 'cifrarCesar("Hola, Mundo!", 3)', '"Krod, Pxqgr!"'),
            ("analizar un texto vacío", 'analizar("")', '["palabras" => 0, "masLarga" => "", "unicas" => 0]'),
            ("Las tildes separan palabras (solo a-z y dígitos)", 'analizar("¡Canción, canción!")', '["palabras" => 4, "masLarga" => "canci", "unicas" => 2]'),
            ("analizar: la más larga", 'analizar("uno dos tres")', '["palabras" => 3, "masLarga" => "tres", "unicas" => 3]'),
            ("analizar: en empate gana la primera", 'analizar("ab cd")', '["palabras" => 2, "masLarga" => "ab", "unicas" => 2]'),
            ("analizar: dígitos cuentan como parte de la palabra", 'analizar("R2D2 y C3PO")', '["palabras" => 3, "masLarga" => "r2d2", "unicas" => 3]'),
            ("analizar: mayúsculas y minúsculas son la misma palabra", 'analizar("A a A")', '["palabras" => 3, "masLarga" => "a", "unicas" => 1]'),
            ("analizar: solo signos", 'analizar("... ??? !!!")', '["palabras" => 0, "masLarga" => "", "unicas" => 0]'),
            ("cifrarCesar descifra con k negativo", 'cifrarCesar("Krod, Pxqgr!", -3)', '"Hola, Mundo!"'),
            ("cifrarCesar con k > 26", 'cifrarCesar("Hola, Mundo!", 29)', '"Krod, Pxqgr!"'),
            ("cifrarCesar da la vuelta al abecedario", 'cifrarCesar("xyz", 3)', '"abc"'),
            ("cifrarCesar conserva mayúsculas", 'cifrarCesar("XYZ", -3)', '"UVW"'),
            ("cifrarCesar no toca ñ ni tildes", 'cifrarCesar("Año", 1)', '"Bñp"'),
            ("cifrarCesar no toca dígitos", 'cifrarCesar("a1b2", 1)', '"b1c2"'),
            ("cifrarCesar con texto vacío", 'cifrarCesar("", 5)', '""'),
            ("cifrarCesar con k = 0", 'cifrarCesar("Hola", 0)', '"Hola"'),
            ("cifrarCesar con k = -52", 'cifrarCesar("Hola", -52)', '"Hola"'),
        ),
    ),
    "D5": dict(
        requires="function procesarVentas(string $json): array",
        harness=[
            ventas_php(VENTAS_A, '["totalPorVendedor" => ["Ana" => 130, "Luis" => 140], "mejorVendedor" => "Luis", "ventasPorMes" => ["2024-03" => 2, "2024-04" => 2], "descartadas" => 0]',
                       "Ventas de dos vendedores en dos meses", oculta=False),
            ventas_php([], '["totalPorVendedor" => [], "mejorVendedor" => null, "ventasPorMes" => [], "descartadas" => 0]', "Sin ventas"),
            ventas_php(VENTAS_B, '["totalPorVendedor" => ["Ana" => 100, "Cris" => 10.5], "mejorVendedor" => "Ana", "ventasPorMes" => ["2024-03" => 1, "2025-01" => 1], "descartadas" => 4]',
                       "Descarta montos de texto, cero, negativos y nulos"),
            ventas_php(VENTAS_EMPATE, '["totalPorVendedor" => ["Zoe" => 40, "Ana" => 40], "mejorVendedor" => "Zoe", "ventasPorMes" => ["2024-01" => 2, "2024-02" => 1], "descartadas" => 0]',
                       "Empate de totales: gana quien apareció primero"),
            ventas_php([venta("Eva", -1, "2024-01-01")], '["totalPorVendedor" => [], "mejorVendedor" => null, "ventasPorMes" => [], "descartadas" => 1]',
                       "Todas las ventas son inválidas"),
            ventas_php([venta("Ñu", 5, "2023-12-31"), venta("Ñu", 7, "2024-01-01")],
                       '["totalPorVendedor" => ["Ñu" => 12], "mejorVendedor" => "Ñu", "ventasPorMes" => ["2023-12" => 1, "2024-01" => 1], "descartadas" => 0]',
                       "Meses distintos y nombres con ñ"),
            ventas_php([venta("Ana", 0.5, "2024-02-29"), venta("Ana", 0.25, "2024-02-01")],
                       '["totalPorVendedor" => ["Ana" => 0.75], "mejorVendedor" => "Ana", "ventasPorMes" => ["2024-02" => 2], "descartadas" => 0]',
                       "Montos decimales válidos"),
        ],
    ),
    "D6": dict(
        strict=True,
        requires="class Inventario(capacidad) y class MochilaMagica que hereda de Inventario",
        harness=hs(2,
            MOCHILA,
            ("agregar cabe en la capacidad", '$__i->agregar("espada", 6)', "true"),
            ("agregar no cabe (11 > 10)", '$__i->agregar("escudo", 5)', "false"),
            ("Llenar la capacidad exacta sí vale", '$__i->agregar("daga", 4)', "true"),
            ("pesoTotal es 10", "$__i->pesoTotal()", "10"),
            ("No admite nombres repetidos", '$__i->agregar("espada", 1)', "false"),
            ("No admite peso 0", '$__i->agregar("aire", 0)', "false"),
            ("No admite peso negativo", '$__i->agregar("globo", -1)', "false"),
            ("items en orden de llegada", "$__i->items()", '["espada", "daga"]'),
            ("masPesado es la espada", "$__i->masPesado()", '"espada"'),
            ("quitar devuelve true", '$__i->quitar("espada")', "true"),
            ("quitar de algo que no está devuelve false", '$__i->quitar("espada")', "false"),
            ("Tras quitar, items se actualiza", "$__i->items()", '["daga"]'),
            ("Tras quitar, el peso baja", "$__i->pesoTotal()", "4"),
            ("Tras quitar, vuelve a caber", '$__i->agregar("martillo", 6)', "true"),
            ("masPesado cambia al martillo", "$__i->masPesado()", '"martillo"'),
            ("masPesado de un inventario vacío es null", "(new Inventario(5))->masPesado()", "null"),
            ("En un empate, masPesado es el primero", '(function () { $v = new Inventario(9); $v->agregar("a", 3); $v->agregar("b", 3); return $v->masPesado(); })()', '"a"'),
            ("Un objeto rechazado no queda guardado", '(function () { $v = new Inventario(5); $v->agregar("roca", 9); return $v->items(); })()', "[]"),
            ("La mochila es un Inventario", "$__m instanceof Inventario", "true"),
            ("En la mochila un yunque de 16 pesa 8", '$__m->agregar("yunque", 16)', "true"),
            ("Pesa la mitad en pesoTotal", "$__m->pesoTotal()", "8"),
            ("Otro objeto que llena justo", '$__m->agregar("pesa", 4)', "true"),
            ("La mochila también tiene límite", '$__m->agregar("pluma", 1)', "false"),
            ("pesoTotal de la mochila llena es 10", "$__m->pesoTotal()", "10"),
            ("costo en el inventario normal es el peso", "(new Inventario(1))->costo(3)", "3"),
            ("costo en la mochila es la mitad", "(new MochilaMagica(1))->costo(3)", "1.5"),
        ),
    ),
    "D7": dict(
        requires="function reintentar(callable $tarea, int $intentos), enum Gravedad: int y function procesarAlertas(array $lineas): array",
        harness=hs(3,
            ("Éxito a la primera: un solo intento",
             '(function () { $n = 0; $r = reintentar(function ($i) use (&$n) { $n++; return "ok"; }, 3); return [$r, $n]; })()', '["ok", 1]'),
            ("Falla dos veces y a la tercera funciona",
             '(function () { $n = 0; $r = reintentar(function ($i) use (&$n) { $n++; if ($n < 3) { throw new Exception("boom"); } return "listo"; }, 5); return [$r, $n]; })()',
             '["listo", 3]'),
            ("La tarea recibe el número de intento (desde 1)",
             'reintentar(function ($i) { if ($i < 3) { throw new Exception("x"); } return $i; }, 5)', "3"),
            ("Si todas fallan, el mensaje es el del último error",
             error_de('reintentar(function ($i) { throw new Exception("e$i"); }, 3)'), '"Falló tras 3 intentos: e3"'),
            ("Con 1 intento también avisa", error_de('reintentar(function ($i) { throw new Exception("x"); }, 1)'), '"Falló tras 1 intentos: x"'),
            ("Con 0 intentos es un error", error_de("reintentar(fn() => 1, 0)"), '"Intentos inválidos"'),
            ("Con 0 intentos lanza InvalidArgumentException", clase_de("reintentar(fn() => 1, 0)"), '"InvalidArgumentException"'),
            ("Si todas fallan lanza RuntimeException", clase_de('reintentar(function ($i) { throw new Exception("x"); }, 2)'), '"RuntimeException"'),
            ("No espera nada ni hace más intentos de los pedidos",
             '(function () { $n = 0; try { reintentar(function ($i) use (&$n) { $n++; throw new Exception("x"); }, 4); } catch (RuntimeException $e) {} return $n; })()', "4"),
            ("Un Error de PHP no se reintenta: se propaga",
             '(function () { $n = 0; try { reintentar(function ($i) use (&$n) { $n++; throw new Error("fatal"); }, 5); } catch (Error $e) { return [$n, $e->getMessage()]; } catch (Throwable $e) { return "otro"; } return "nada"; })()',
             '[1, "fatal"]'),
            ("Gravedad::Critico vale 3", "Gravedad::Critico->value", "3"),
            ("etiqueta de Info", "Gravedad::Info->etiqueta()", '"INFO"'),
            ("etiqueta de Critico", "Gravedad::Critico->etiqueta()", '"CRITICO"'),
            ('desdeTexto("aviso") sin distinguir mayúsculas', 'Gravedad::desdeTexto("aviso")', "Gravedad::Aviso"),
            ("desdeTexto ignora espacios", 'Gravedad::desdeTexto("  CRITICO ")', "Gravedad::Critico"),
            ("desdeTexto con un texto desconocido", error_de('Gravedad::desdeTexto("xyz")'), '"Gravedad desconocida: xyz"'),
            ("desdeTexto lanza InvalidArgumentException", clase_de('Gravedad::desdeTexto("xyz")'), '"InvalidArgumentException"'),
            ("procesarAlertas completo", "procesarAlertas(%s)" % ALERTAS,
             '["criticas" => ["Disco lleno", "CPU al 100"], "conteo" => ["INFO" => 1, "AVISO" => 1, "CRITICO" => 2], "invalidas" => 3]'),
            ("procesarAlertas([]) deja todo en 0", "procesarAlertas([])",
             '["criticas" => [], "conteo" => ["INFO" => 0, "AVISO" => 0, "CRITICO" => 0], "invalidas" => 0]'),
            ("El mensaje puede llevar una barra vertical", 'procesarAlertas(["critico| a|b "])',
             '["criticas" => ["a|b"], "conteo" => ["INFO" => 0, "AVISO" => 0, "CRITICO" => 1], "invalidas" => 0]'),
            ("Todas inválidas", 'procesarAlertas(["", "|x", "info", "grave|x"])',
             '["criticas" => [], "conteo" => ["INFO" => 0, "AVISO" => 0, "CRITICO" => 0], "invalidas" => 4]'),
        ),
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
