# -*- coding: utf-8 -*-
"""Pruebas automáticas de cada misión y desafío de Ruby.

Cada entrada de TESTS[id] puede tener:
  stdout   : casos {stdin, asserts:[(etiqueta, tipo, argumento)]} que ejecutan el programa con esa entrada.
             tipos: regex | lines | min_lines | digit_lines
  harness  : lista de comprobaciones (etiqueta, expresión Ruby, valor esperado en Ruby) o textos con una instrucción de
             preparación (por ejemplo '$__c = Clase.new'; usa globales que empiecen con `$__`). Se evalúan en el
             contexto principal tras cargar main.rb con $stdin vacío (gets devuelve nil) y $stdout capturado.
             Los números decimales se comparan con tolerancia 1e-6; arrays y hashes, elemento a elemento.
             El harness no ejecuta el código de `if __FILE__ == $PROGRAM_NAME`.
  requires : lo que debe definir el código; se muestra si falta.
  strict   : si es True, las "revisiones de estructura" también bloquean la aprobación.
Las etiquetas que empiezan con "🔒 " son pruebas ocultas: el runner no muestra su detalle.
"""
import json
import re

LOCK = "\U0001F512 "

# Ayuda de prueba: devuelve "Clase: mensaje" del error lanzado por el bloque, o "no lanzó error".
ERR = 'def __err; yield; "no lanzó error"; rescue StandardError => e; "#{e.class}: #{e.message}"; end'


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


def num(x):
    """Patrón de un número tal como lo imprime Ruby (los enteros valen con o sin `.0`)."""
    x = float(x)
    if x.is_integer():
        return r"%d(?:\.0+)?" % int(x)
    return re.escape(repr(x))


def rx(x):
    """Texto de un número para la entrada (sin .0 si es entero)."""
    x = float(x)
    return str(int(x)) if x.is_integer() else repr(x)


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


def caso_agente(nombre, meta, visibles=0):
    esperado = ["Hola, " + nombre, "Meta: " + meta, nombre + " -> " + meta, "Letras en tu nombre: %d" % len(nombre)]
    return dict(stdin="%s\n%s\n" % (nombre, meta),
                asserts=[R("Agente %s: %s" % (nombre, e.split(":")[0].split(" ")[0]), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_factura(precio, uds, visibles=0):
    sub = precio * uds
    iva = sub * 0.15
    tot = sub + iva
    esperado = [("Subtotal: ", sub), ("IVA: ", iva), ("Total: ", tot), ("Cada unidad cuesta: ", tot / uds)]
    return dict(stdin="%s\n%s\n" % (rx(precio), uds),
                asserts=[R("Compra %sx%s: %s" % (rx(precio), uds, e[0].strip(": ")), r"^" + re.escape(e[0]) + num(e[1]) + r"$",
                           oculta=i >= visibles) for i, e in enumerate(esperado)])


def caso_celsius(c, f, k, oculta=True):
    patron = r"^" + num(c) + r" °C = " + num(f) + r" °F = " + (num(k) + r" K$" if k is not None else r".* K$")
    return dict(stdin="%s\n" % rx(c), asserts=[R("%s °C en Fahrenheit y Kelvin" % rx(c), patron, oculta)])


def caso_dias(mes, anio, dias, oculta=True):
    return dict(stdin="%d\n%d\n" % (mes, anio),
                asserts=[R("Mes %d del año %d tiene %d días" % (mes, anio, dias), r"^\s*%d\s*$" % dias, oculta)])


def caso_fizz(n, oculta=True):
    ls = fizz(n)
    patron = r"^" + r"\n".join(re.escape(x) for x in ls) + r"$"
    asserts = [R("FizzBuzz hasta %d con su marcador" % n, patron, oculta)]
    if n == 0:
        asserts.append(R("Con n = 0 no se imprime ningún número", r"\A(?![\s\S]*^1$)"))
    return dict(stdin="%d\n" % n, asserts=asserts)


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
            caso_celsius(100, 212, 373.15, oculta=False),
            caso_celsius(0, 32, 273.15),
            caso_celsius(-40, -40, None),
            caso_celsius(25, 77, 298.15),
            caso_celsius(20, 68, 293.15),
        ],
    ),
    "2.1": dict(
        strict=True,
        stdout=[
            caso_dias(2, 2024, 29, oculta=False),
            caso_dias(1, 2024, 31, oculta=False),
            caso_dias(2, 1900, 28),
            caso_dias(2, 2000, 29),
            caso_dias(2, 2100, 28),
            caso_dias(2, 2023, 28),
            caso_dias(4, 2023, 30),
            caso_dias(11, 2024, 30),
            caso_dias(12, 2023, 31),
            caso_dias(0, 2024, 0),
            caso_dias(13, 2024, 0),
            caso_dias(-3, 2020, 0),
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
        requires="def resumen(lista), def pares(lista) y def con_inicio(lista, x)",
        harness=[
            "$__l = [4, 8, 15, 16, 23, 42]",
            ("resumen([4, 8, 15, 16, 23, 42]) da [4, 42, 108]", "resumen($__l)", "[4, 42, 108]"),
            ("resumen([5]) da [5, 5, 5]", "resumen([5])", "[5, 5, 5]"),
            ("pares([4, 8, 15, 16, 23, 42]) da [4, 8, 16, 42]", "pares($__l)", "[4, 8, 16, 42]"),
            ("pares([1, 3]) da []", "pares([1, 3])", "[]"),
            ("con_inicio([2, 3], 1) da [1, 2, 3]", "con_inicio([2, 3], 1)", "[1, 2, 3]"),
            ("con_inicio no modifica la lista original", "(con_inicio($__l, 0); $__l.length)", "6"),
        ],
    ),
    "3.2": dict(
        requires="def contar_palabras(texto) y def mas_frecuente(texto)",
        harness=[
            ('contar_palabras("hola mundo hola")', 'contar_palabras("hola mundo hola")', '{ "hola" => 2, "mundo" => 1 }'),
            ("Ignora mayúsculas y espacios repetidos", 'contar_palabras("Hola  HOLA hola")', '{ "hola" => 3 }'),
            ("Texto vacío da un hash vacío", 'contar_palabras("")', "{}"),
            ('mas_frecuente("a b b c")', 'mas_frecuente("a b b c")', '"b"'),
            ('mas_frecuente("Sol sol luna")', 'mas_frecuente("Sol sol luna")', '"sol"'),
        ],
    ),
    "4.1": dict(
        requires="def saludar(nombre, saludo: ...), def factorial(n) y def primo?(n)",
        harness=[
            ('saludar("Ana") es "Hola, Ana!"', 'saludar("Ana")', '"Hola, Ana!"'),
            ('saludar("Ana", saludo: "Buenas")', 'saludar("Ana", saludo: "Buenas")', '"Buenas, Ana!"'),
            ("factorial(0) es 1", "factorial(0)", "1"),
            ("factorial(5) es 120", "factorial(5)", "120"),
            ("factorial(10) es 3628800", "factorial(10)", "3628800"),
            ("primo?(7) es true", "primo?(7)", "true"),
            ("primo?(1) es false", "primo?(1)", "false"),
            ("primo?(2) es true", "primo?(2)", "true"),
            ("primo?(9) es false", "primo?(9)", "false"),
            ("primo?(97) es true", "primo?(97)", "true"),
        ],
    ),
    "4.2": dict(
        requires="def palindromo?(texto), def titulo(texto) y def contar_vocales(texto)",
        harness=[
            ('palindromo?("Anita lava la tina")', 'palindromo?("Anita lava la tina")', "true"),
            ('palindromo?("Ruby")', 'palindromo?("Ruby")', "false"),
            ('palindromo?("Ana")', 'palindromo?("Ana")', "true"),
            ('titulo("hola mundo cruel")', 'titulo("hola mundo cruel")', '"Hola Mundo Cruel"'),
            ("titulo pasa el resto a minúsculas", 'titulo("rUBY es GENIAL")', '"Ruby Es Genial"'),
            ('contar_vocales("Murciélago")', 'contar_vocales("Murcielago")', "5"),
            ("contar_vocales cuenta mayúsculas", 'contar_vocales("AEIOU xyz")', "5"),
            ('contar_vocales("rhythm")', 'contar_vocales("rhythm")', "0"),
        ],
    ),
    "5.1": dict(
        requires="def repetir(n) con yield, def crear_multiplicador(factor) y def aplicar(valor, &bloque)",
        harness=[
            "$__a = []",
            "repetir(3) { |i| $__a << i }",
            ("repetir(3) entrega 1, 2 y 3 al bloque", "$__a", "[1, 2, 3]"),
            ("aplicar(4) { |x| x + 1 } da 5", "aplicar(4) { |x| x + 1 }", "5"),
            ('aplicar("ruby", &:upcase) da "RUBY"', 'aplicar("ruby", &:upcase)', '"RUBY"'),
            ("crear_multiplicador(3).call(5) da 15", "crear_multiplicador(3).call(5)", "15"),
            ("crear_multiplicador(10) sirve con map", "[1, 2].map(&crear_multiplicador(10))", "[10, 20]"),
            ("Cada multiplicador recuerda su factor", "crear_multiplicador(2).call(4) + crear_multiplicador(3).call(4)", "20"),
        ],
    ),
    "5.2": dict(
        requires="def nombres_baratos(productos, tope), def total(productos), def por_categoria(productos) y def mas_caro(productos)",
        harness=[
            '$__p = [{ nombre: "Teclado", precio: 30, categoria: :oficina }, { nombre: "Mouse", precio: 12, categoria: :oficina }, '
            '{ nombre: "Cafetera", precio: 45, categoria: :hogar }, { nombre: "Lámpara", precio: 20, categoria: :hogar }]',
            ("nombres_baratos con tope 30", "nombres_baratos($__p, 30)", '["Lámpara", "Mouse", "Teclado"]'),
            ("nombres_baratos con tope 10", "nombres_baratos($__p, 10)", "[]"),
            ("total suma los precios (107)", "total($__p)", "107"),
            ("total de lista vacía es 0", "total([])", "0"),
            ("por_categoria agrupa los nombres", "por_categoria($__p)",
             '{ oficina: ["Teclado", "Mouse"], hogar: ["Cafetera", "Lámpara"] }'),
            ("mas_caro es Cafetera", "mas_caro($__p)", '"Cafetera"'),
        ],
    ),
    "6.1": dict(
        requires="class CuentaBancaria con titular, saldo, depositar, retirar y to_s",
        harness=[
            '$__c = CuentaBancaria.new("Ana", 100)',
            ('titular es "Ana"', "$__c.titular", '"Ana"'),
            ("saldo inicial 100", "$__c.saldo", "100"),
            ("depositar(50) devuelve true", "$__c.depositar(50)", "true"),
            ("saldo 150 tras depositar", "$__c.saldo", "150"),
            ("depositar(-5) devuelve false", "$__c.depositar(-5)", "false"),
            ("retirar(500) devuelve false", "$__c.retirar(500)", "false"),
            ("retirar(30) devuelve true", "$__c.retirar(30)", "true"),
            ("saldo 120 tras retirar", "$__c.saldo", "120"),
            ('to_s es "Cuenta de Ana: $120"', "$__c.to_s", '"Cuenta de Ana: $120"'),
            ("Saldo inicial por defecto 0", 'CuentaBancaria.new("Luis").saldo', "0"),
            ("saldo no se puede asignar desde fuera", "$__c.respond_to?(:saldo=)", "false"),
            ("puts usa to_s", '"#{$__c}"', '"Cuenta de Ana: $120"'),
        ],
    ),
    "6.2": dict(
        requires="module Presentable, class Animal y las clases Perro y Gato que heredan de Animal",
        harness=[
            ('Perro.new("Rex").presentar', 'Perro.new("Rex").presentar', '"Rex dice Guau"'),
            ('Gato.new("Misi").presentar', 'Gato.new("Misi").presentar', '"Misi dice Miau"'),
            ('Animal.new("Bicho").hablar es "..."', 'Animal.new("Bicho").hablar', '"..."'),
            ("Perro hereda de Animal", "Perro < Animal", "true"),
            ("Gato hereda de Animal", "Gato < Animal", "true"),
            ("Animal incluye Presentable", "Animal.include?(Presentable)", "true"),
            ("Un Perro es un Animal", 'Perro.new("a").is_a?(Animal)', "true"),
            ("Un perro no es un gato", 'Perro.new("a").is_a?(Gato)', "false"),
        ],
    ),
    "7.1": dict(
        requires="def dividir(a, b), def a_entero(texto), class SaldoInsuficiente y def retirar(saldo, monto)",
        harness=[
            ERR,
            ("dividir(10, 2) es 5", "dividir(10, 2)", "5"),
            ("dividir(1, 0) lanza ArgumentError con mensaje", "__err { dividir(1, 0) }",
             '"ArgumentError: No se puede dividir entre cero"'),
            ('a_entero("42") es 42', 'a_entero("42")', "42"),
            ('a_entero("abc") es nil', 'a_entero("abc")', "nil"),
            ('a_entero("12abc") es nil', 'a_entero("12abc")', "nil"),
            ("retirar(100, 30) es 70", "retirar(100, 30)", "70"),
            ("retirar(50, 80) lanza SaldoInsuficiente", "__err { retirar(50, 80) }", '"SaldoInsuficiente: Saldo insuficiente"'),
            ("SaldoInsuficiente hereda de StandardError", "SaldoInsuficiente < StandardError", "true"),
        ],
    ),
    "7.2": dict(
        requires="Punto = Struct.new(:x, :y) con distancia_a, Usuario = Struct.new(:nombre, :rol, keyword_init: true), def nombres(lista) y def admins(lista)",
        harness=[
            "$__u = [Usuario.new(nombre: 'Ana', rol: :admin), Usuario.new(nombre: 'Luis', rol: :editor), Usuario.new(nombre: 'Eva', rol: :admin)]",
            ("distancia_a entre (0,0) y (3,4) es 5", "Punto.new(0, 0).distancia_a(Punto.new(3, 4))", "5.0"),
            ("distancia_a entre (1,1) y (1,1) es 0", "Punto.new(1, 1).distancia_a(Punto.new(1, 1))", "0"),
            ("Dos puntos iguales son ==", "Punto.new(1, 2) == Punto.new(1, 2)", "true"),
            ("Punto tiene :x y :y", "Punto.members", "[:x, :y]"),
            ("Usuario con nombre y rol", "$__u[0].rol", ":admin"),
            ("nombres(lista)", "nombres($__u)", '["Ana", "Luis", "Eva"]'),
            ("admins(lista) devuelve solo los admin", "admins($__u).map(&:nombre)", '["Ana", "Eva"]'),
        ],
    ),
    "8.1": dict(
        requires="require \"json\", def a_json(hash), def nombre_de(texto) y def total_carrito(texto)",
        harness=[
            ("a_json genera JSON en una línea", 'a_json({ nombre: "Ana", edad: 30 })', "'{\"nombre\":\"Ana\",\"edad\":30}'"),
            ("a_json con un array", "a_json({ a: [1, 2] })", "'{\"a\":[1,2]}'"),
            ('nombre_de lee el nombre', "nombre_de('{\"nombre\":\"Luis\"}')", '"Luis"'),
            ('nombre_de con JSON inválido', 'nombre_de("esto no es json")', '"JSON inválido"'),
            ("total_carrito suma precio × cantidad",
             "total_carrito('[{\"precio\":10,\"cantidad\":2},{\"precio\":5.5,\"cantidad\":2}]')", "31.0"),
            ("total_carrito con JSON inválido da nil", 'total_carrito("[")', "nil"),
        ],
    ),
    "8.2": dict(
        requires="def crear_servidor que devuelva una lambda (metodo, ruta, cuerpo = nil)",
        harness=[
            "$__api = crear_servidor",
            ("GET /productos responde 200", '$__api.call("GET", "/productos")[:status]', "200"),
            ("GET /productos trae 2 productos", '$__api.call("GET", "/productos")[:body].length', "2"),
            ("GET /productos/2 trae el Mouse", '$__api.call("GET", "/productos/2")[:body]', '{ id: 2, nombre: "Mouse", precio: 12 }'),
            ("GET /productos/99 responde 404", '$__api.call("GET", "/productos/99")[:status]', "404"),
            '$__r = $__api.call("POST", "/productos", { nombre: "Monitor", precio: 150 })',
            ("POST válido responde 201", "$__r[:status]", "201"),
            ("POST devuelve el producto con id 3", "$__r[:body]", '{ id: 3, nombre: "Monitor", precio: 150 }'),
            ("Después del POST hay 3 productos", '$__api.call("GET", "/productos")[:body].length', "3"),
            ("POST sin nombre responde 400", '$__api.call("POST", "/productos", { precio: 5 })[:status]', "400"),
            ("POST con precio 0 responde 400", '$__api.call("POST", "/productos", { nombre: "Gratis", precio: 0 })[:status]', "400"),
            ("POST sin cuerpo responde 400", '$__api.call("POST", "/productos")[:status]', "400"),
            ("Otra ruta responde 404", '$__api.call("DELETE", "/usuarios")[:status]', "404"),
            ("Cada servidor tiene sus propios datos", 'crear_servidor.call("GET", "/productos")[:body].length', "2"),
        ],
    ),
    "8.3": dict(
        requires="class GestorTareas con agregar, completar, pendientes y listar",
        harness=[
            "$__g = GestorTareas.new",
            ('agregar("A") devuelve 1', '$__g.agregar("A")', "1"),
            ('agregar("B") devuelve 2', '$__g.agregar("B")', "2"),
            ("completar(1) devuelve true", "$__g.completar(1)", "true"),
            ("completar(5) devuelve false", "$__g.completar(5)", "false"),
            ("pendientes es 1", "$__g.pendientes", "1"),
            ('listar da ["[x] A", "[ ] B"]', "$__g.listar", '["[x] A", "[ ] B"]'),
        ],
        stdout=[
            dict(stdin="1\nComprar pan\n1\nEstudiar Ruby\n3\n1\n2\n0\n", asserts=[
                ("Lista la tarea completada: [x] Comprar pan", "regex", r"\[x\]\s*Comprar pan"),
                ("Lista la tarea pendiente: [ ] Estudiar Ruby", "regex", r"\[ \]\s*Estudiar Ruby"),
            ]),
            dict(stdin="1\nLeer\n2\n", asserts=[
                ("Termina solo cuando se acaba la entrada", "regex", r"\[ \]\s*Leer"),
            ]),
        ],
    ),
}


# ------------------------------------------------------------------ pruebas extra (ocultas) de las misiones con harness
EXTRA = {
    "3.1": [
        H("resumen de una lista vacía", "resumen([])", "[nil, nil, 0]"),
        H("resumen con negativos", "resumen([-5, -1, -9])", "[-9, -1, -15]"),
        H("resumen con repetidos", "resumen([3, 3, 3])", "[3, 3, 9]"),
        H("resumen no modifica la lista", "(resumen($__l); $__l)", "[4, 8, 15, 16, 23, 42]"),
        H("pares con negativos y cero", "pares([-4, -3, 0, 7])", "[-4, 0]"),
        H("pares de una lista vacía", "pares([])", "[]"),
        H("pares no modifica la lista", "(pares($__l); $__l.length)", "6"),
        H("con_inicio sobre una lista vacía", "con_inicio([], 7)", "[7]"),
        H("con_inicio devuelve un array distinto", "con_inicio($__l, 0).equal?($__l)", "false"),
        H("con_inicio con un texto", 'con_inicio(["b"], "a")', '["a", "b"]'),
    ],
    "3.2": [
        H("Ignora los signos de puntuación", 'contar_palabras("¡Hola,  HOLA mundo!")', '{ "hola" => 2, "mundo" => 1 }'),
        H("Ignora ?, ; y :", 'contar_palabras("¿Qué? qué; QUÉ:")', '{ "qué" => 3 }'),
        H("Una sola palabra", 'contar_palabras("ruby")', '{ "ruby" => 1 }'),
        H("Solo signos da un hash vacío", 'contar_palabras("... !!!")', "{}"),
        H("mas_frecuente de un texto vacío es nil", 'mas_frecuente("")', "nil"),
        H("mas_frecuente en un empate gana la primera", 'mas_frecuente("luna sol")', '"luna"'),
        H("mas_frecuente con signos", 'mas_frecuente("No, no, NO! sí")', '"no"'),
    ],
    "4.1": [
        H("saludar con otro saludo", 'saludar("Luis", saludo: "Hey")', '"Hey, Luis!"'),
        H("saludar con un nombre vacío", 'saludar("")', '"Hola, !"'),
        H("factorial(1) es 1", "factorial(1)", "1"),
        H("factorial(2) es 2", "factorial(2)", "2"),
        H("factorial(20)", "factorial(20)", "2432902008176640000"),
        H("primo?(0) es false", "primo?(0)", "false"),
        H("primo?(-7) es false", "primo?(-7)", "false"),
        H("primo?(3) es true", "primo?(3)", "true"),
        H("primo?(4) es false", "primo?(4)", "false"),
        H("primo?(25) es false", "primo?(25)", "false"),
        H("primo?(49) es false", "primo?(49)", "false"),
        H("primo?(91) es false (7 × 13)", "primo?(91)", "false"),
        H("primo?(7919) es true", "primo?(7919)", "true"),
    ],
    "4.2": [
        H("palíndromo con signos", 'palindromo?("A man, a plan, a canal: Panama")', "true"),
        H("palíndromo de una frase", 'palindromo?("Ana lava lana")', "true"),
        H("no es palíndromo", 'palindromo?("ab")', "false"),
        H("texto vacío es palíndromo", 'palindromo?("")', "true"),
        H("titulo con espacios de sobra", 'titulo("  hola   mundo ")', '"Hola Mundo"'),
        H("titulo de un texto vacío", 'titulo("")', '""'),
        H("titulo de una sola letra", 'titulo("a")', '"A"'),
        H("contar_vocales de un texto vacío", 'contar_vocales("")', "0"),
        H("contar_vocales de una frase", 'contar_vocales("Ruby on Rails")', "4"),
    ],
    "5.1": [
        "$__b = []",
        "repetir(0) { |i| $__b << i }",
        H("repetir(0) no ejecuta el bloque", "$__b", "[]"),
        "$__c = []",
        "repetir(1) { |i| $__c << i }",
        H("repetir(1) entrega solo el 1", "$__c", "[1]"),
        H("repetir devuelve cada número en orden", "(r = []; repetir(5) { |i| r << i * i }; r)", "[1, 4, 9, 16, 25]"),
        H("multiplicador por 0", "crear_multiplicador(0).call(9)", "0"),
        H("multiplicador negativo", "crear_multiplicador(-2).call(3)", "-6"),
        H("multiplicador decimal", "crear_multiplicador(1.5).call(2)", "3.0"),
        H("crear_multiplicador devuelve una lambda", "crear_multiplicador(2).lambda?", "true"),
        H("aplicar con un bloque que devuelve texto", "aplicar(3) { |x| x.to_s * 2 }", '"33"'),
        H("aplicar con un array", "aplicar([1, 2, 3], &:sum)", "6"),
    ],
    "5.2": [
        H("nombres_baratos con tope 12", "nombres_baratos($__p, 12)", '["Mouse"]'),
        H("nombres_baratos con tope alto", "nombres_baratos($__p, 100)", '["Cafetera", "Lámpara", "Mouse", "Teclado"]'),
        H("nombres_baratos de una lista vacía", "nombres_baratos([], 5)", "[]"),
        H("nombres_baratos no modifica la lista", "(nombres_baratos($__p, 30); $__p.length)", "4"),
        H("total con decimales", "total([{ nombre: 'X', precio: 0.5, categoria: :a }, { nombre: 'Y', precio: 0.25, categoria: :a }])", "0.75"),
        H("por_categoria de una lista vacía", "por_categoria([])", "{}"),
        H("por_categoria con una sola categoría", "por_categoria([{ nombre: 'A', precio: 1, categoria: :x }])", '{ x: ["A"] }'),
        H("mas_caro de una lista vacía es nil", "mas_caro([])", "nil"),
        H("mas_caro con un solo producto", "mas_caro([{ nombre: 'Solo', precio: 3, categoria: :x }])", '"Solo"'),
        H("mas_caro no reordena la lista", "(mas_caro($__p); $__p.map { |p| p[:nombre] })", '["Teclado", "Mouse", "Cafetera", "Lámpara"]'),
    ],
    "6.1": [
        '$__e = CuentaBancaria.new("Eva", 10)',
        H("depositar(0) devuelve false", "$__e.depositar(0)", "false"),
        H("retirar(0) devuelve false", "$__e.retirar(0)", "false"),
        H("retirar un monto negativo devuelve false", "$__e.retirar(-5)", "false"),
        H("El saldo no cambió con operaciones inválidas", "$__e.saldo", "10"),
        H("retirar todo el saldo es válido", "$__e.retirar(10)", "true"),
        H("saldo 0 tras retirar todo", "$__e.saldo", "0"),
        H("to_s con saldo 0", "$__e.to_s", '"Cuenta de Eva: $0"'),
        H("depositar con decimales", "($__e.depositar(2.5); $__e.saldo)", "2.5"),
        H("Cada cuenta lleva su propio saldo", "$__c.saldo", "120"),
        H("titular tampoco se puede asignar", "$__e.respond_to?(:titular=)", "false"),
    ],
    "6.2": [
        H("Perro guarda su nombre", 'Perro.new("Fido").nombre', '"Fido"'),
        H("Gato presenta con su sonido", 'Gato.new("Tom").presentar', '"Tom dice Miau"'),
        H("Presentable es un módulo", "Presentable.class", "Module"),
        H("presentar viene del módulo", "Animal.instance_method(:presentar).owner", "Presentable"),
        H("Perro hereda directamente de Animal", "Perro.superclass", "Animal"),
        H("Un Gato es Presentable", 'Gato.new("a").is_a?(Presentable)', "true"),
        "$__v = Class.new(Animal) { def hablar; 'Muu'; end }",
        H("presentar usa el hablar de la hija (polimorfismo)", '$__v.new("Lola").presentar', '"Lola dice Muu"'),
        H("Los animales nuevos heredan presentar", '$__v.new("Lola").is_a?(Presentable)', "true"),
    ],
    "7.1": [
        H("dividir(-9, 3) es -3", "dividir(-9, 3)", "-3"),
        H("dividir(0, 5) es 0", "dividir(0, 5)", "0"),
        H("dividir(7, 2) es 3 (entera)", "dividir(7, 2)", "3"),
        H("dividir(0, 0) también lanza el error", "__err { dividir(0, 0) }", '"ArgumentError: No se puede dividir entre cero"'),
        H('a_entero("-7") es -7', 'a_entero("-7")', "-7"),
        H('a_entero("") es nil', 'a_entero("")', "nil"),
        H('a_entero("3.5") es nil', 'a_entero("3.5")', "nil"),
        H('a_entero("007") es 7', 'a_entero("007")', "7"),
        H("retirar(50, 50) deja 0", "retirar(50, 50)", "0"),
        H("retirar(0, 1) lanza el error", "__err { retirar(0, 1) }", '"SaldoInsuficiente: Saldo insuficiente"'),
        H("El error se puede atrapar por su clase", "(begin; retirar(1, 2); rescue SaldoInsuficiente => e; e.class; end)", "SaldoInsuficiente"),
    ],
    "7.2": [
        H("distancia_a con negativos", "Punto.new(0, 0).distancia_a(Punto.new(-3, -4))", "5.0"),
        H("distancia_a entre (1,2) y (4,6)", "Punto.new(1, 2).distancia_a(Punto.new(4, 6))", "5.0"),
        H("Punto se convierte a array", "Punto.new(1, 2).to_a", "[1, 2]"),
        H("Puntos distintos no son ==", "Punto.new(1, 2) == Punto.new(2, 1)", "false"),
        H("Usuario tiene :nombre y :rol", "Usuario.members", "[:nombre, :rol]"),
        H("Usuario a hash", "Usuario.new(nombre: 'A', rol: :admin).to_h", "{ nombre: 'A', rol: :admin }"),
        H("Usuario exige argumentos con nombre", "(Usuario.new('A', :admin) rescue 'error')", '"error"'),
        H("nombres de una lista vacía", "nombres([])", "[]"),
        H("admins de una lista vacía", "admins([])", "[]"),
        H("Un rol de texto no es :admin", "admins([Usuario.new(nombre: 'X', rol: 'admin')])", "[]"),
    ],
    "8.1": [
        H("a_json de un hash vacío", "a_json({})", "'{}'"),
        H("a_json con nil y true", "a_json({ a: nil, b: true })", "'{\"a\":null,\"b\":true}'"),
        H("a_json con acentos", "a_json({ 'x' => 'ñandú' })", "'{\"x\":\"ñandú\"}'"),
        H("nombre_de con más campos", "nombre_de('{\"nombre\":\"Ana\",\"edad\":3}')", '"Ana"'),
        H("nombre_de sin nombre es nil", "nombre_de('{\"edad\":3}')", "nil"),
        H("nombre_de con texto vacío", 'nombre_de("")', '"JSON inválido"'),
        H("total_carrito de un carrito vacío", 'total_carrito("[]")', "0"),
        H("total_carrito con un producto", "total_carrito('[{\"precio\":3,\"cantidad\":3}]')", "9"),
        H("total_carrito con texto vacío es nil", 'total_carrito("")', "nil"),
    ],
    "8.2": [
        "$__s = crear_servidor",
        H("GET /productos/1 trae el Teclado", '$__s.call("GET", "/productos/1")[:body]', '{ id: 1, nombre: "Teclado", precio: 30 }'),
        H("GET /productos/abc responde 404", '$__s.call("GET", "/productos/abc")[:status]', "404"),
        H("GET /productos/3 antes del POST responde 404", '$__s.call("GET", "/productos/3")[:status]', "404"),
        H("GET /productos/ (con barra final) responde 404", '$__s.call("GET", "/productos/")[:status]', "404"),
        H("PUT /productos/1 responde 404", '$__s.call("PUT", "/productos/1", { nombre: "X", precio: 1 })[:status]', "404"),
        H("POST con precio negativo responde 400", '$__s.call("POST", "/productos", { nombre: "X", precio: -5 })[:status]', "400"),
        H("POST con precio de texto responde 400", '$__s.call("POST", "/productos", { nombre: "X", precio: "12" })[:status]', "400"),
        H("POST con nombre en blanco responde 400", '$__s.call("POST", "/productos", { nombre: "   ", precio: 5 })[:status]', "400"),
        H("Un POST inválido no gasta ids", '$__s.call("POST", "/productos", { nombre: "Cable", precio: 9.99 })[:body]',
          '{ id: 3, nombre: "Cable", precio: 9.99 }'),
        H("Los ids siguen consecutivos", '$__s.call("POST", "/productos", { nombre: "Hub", precio: 20 })[:body][:id]', "4"),
        H("GET /productos/4 trae el producto nuevo", '$__s.call("GET", "/productos/4")[:body][:nombre]', '"Hub"'),
        H("La lista tiene 4 productos", '$__s.call("GET", "/productos")[:body].length', "4"),
    ],
    "8.3": [
        "$__h = GestorTareas.new",
        H("Un gestor nuevo no tiene pendientes", "$__h.pendientes", "0"),
        H("Un gestor nuevo lista []", "$__h.listar", "[]"),
        H("completar(0) devuelve false", "$__h.completar(0)", "false"),
        H("completar(-1) devuelve false", "$__h.completar(-1)", "false"),
        H('Los ids empiezan en 1', '$__h.agregar("Uno")', "1"),
        H("Los ids son consecutivos", '$__h.agregar("Dos")', "2"),
        H("Completar dos veces la misma devuelve true", "[$__h.completar(2), $__h.completar(2)]", "[true, true]"),
        H("Completar dos veces no cambia los pendientes", "$__h.pendientes", "1"),
        H("listar mantiene el orden", "$__h.listar", '["[ ] Uno", "[x] Dos"]'),
        H("Cada gestor tiene sus tareas", "GestorTareas.new.listar", "[]"),
    ],
}

EXTRA_STDOUT = {
    "8.3": [
        dict(stdin="1\nA\n1\nB\n3\n2\n2\n0\n", asserts=[
            R("Completar la tarea 2 marca solo B", r"\[ \]\s*A[\s\S]*\[x\]\s*B"),
            R("A sigue pendiente", r"^\[ \] A$"),
        ]),
        dict(stdin="1\nTarea con  espacios y más\n2\n", asserts=[
            R("Conserva el título tal cual", r"^\[ \] Tarea con  espacios y más$"),
        ]),
        dict(stdin="3\n9\n1\nSola\n3\nabc\n2\n0\n", asserts=[
            R("Completar con un id que no existe no marca nada", r"^\[ \] Sola$"),
            R("Nada quedó completado", r"\A(?![\s\S]*\[x\])"),
        ]),
        dict(stdin="2\n0\n", asserts=[
            R("Con la lista vacía no imprime tareas", r"\A(?![\s\S]*\[[ x]\])"),
        ]),
    ],
}

# Cuántas pruebas se dejan visibles (las demás se ocultan con 🔒): harness / casos de stdout
VISIBLES = {"3.1": (2, 0), "3.2": (2, 0), "4.1": (2, 0), "4.2": (2, 0), "5.1": (2, 0), "5.2": (2, 0), "6.1": (3, 0),
            "6.2": (2, 0), "7.1": (3, 0), "7.2": (2, 0), "8.1": (2, 0), "8.2": (3, 0), "8.3": (2, 1)}


def _ocultar():
    for lid, (kh, ks) in VISIBLES.items():
        t = TESTS[lid]
        n = 0
        nuevo = []
        for h in t.get("harness", []) + EXTRA.get(lid, []):
            if isinstance(h, str):
                nuevo.append(h)
                continue
            if n >= kh and not h[0].startswith(LOCK):
                h = (LOCK + h[0],) + tuple(h[1:])
            n += 1
            nuevo.append(h)
        if nuevo:
            t["harness"] = nuevo
        casos = t.get("stdout", []) + EXTRA_STDOUT.get(lid, [])
        for i, c in enumerate(casos):
            if i >= ks:
                c["asserts"] = [a if a[0].startswith(LOCK) else (LOCK + a[0],) + tuple(a[1:]) for a in c["asserts"]]
        if casos:
            t["stdout"] = casos


_ocultar()


# ------------------------------------------------------------------ desafíos de la semana (D1-D8)
def seg(total):
    d, r = divmod(total, 86400)
    h, r = divmod(r, 3600)
    m, s = divmod(r, 60)
    return "%d d %d h %d m %d s" % (d, h, m, s), total / 60


def collatz(n):
    try:
        v = int(n)
        if str(v) != str(n).strip() or v < 1:
            return ["Inválido"]
    except ValueError:
        return ["Inválido"]
    x, pasos, maximo, pares = v, 0, v, 0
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


def ventas_rb(lista, esperado, etiqueta, oculta=True):
    return H(etiqueta, "procesar_ventas(%s)" % json.dumps(json.dumps(lista, ensure_ascii=False), ensure_ascii=False), esperado, oculta)


VENTAS_A = [venta("Ana", 100, "2024-03-05"), venta("Luis", 50, "2024-03-20"), venta("Ana", 30, "2024-04-01"),
            venta("Luis", 90, "2024-04-02")]
VENTAS_B = [venta("Ana", 100, "2024-03-05"), venta("Bea", "99", "2024-03-06"), venta("Bea", 0, "2024-03-07"),
            venta("Bea", -5, "2024-05-01"), venta("Bea", None, "2024-05-02"), venta("Cris", 10.5, "2025-01-31")]
VENTAS_EMPATE = [venta("Zoe", 40, "2024-01-01"), venta("Ana", 20, "2024-01-02"), venta("Ana", 20, "2024-02-02")]

MOCHILA = "$__i = Inventario.new(10); $__m = MochilaMagica.new(10)"


def banco_modelo(texto):
    """Modelo en Python del mini-banco: devuelve las líneas que debe imprimir."""
    cuentas, sal = {}, []

    def monto(t):
        try:
            return float(t)
        except ValueError:
            return None

    for linea_ in texto.split("\n"):
        partes = linea_.split()
        if not partes:
            continue
        c, a = partes[0].upper(), partes[1:]
        if c == "FIN":
            break
        if c == "CREAR":
            if len(a) != 2:
                sal.append("ERROR: argumentos")
            elif monto(a[1]) is None or monto(a[1]) < 0:
                sal.append("ERROR: monto inválido")
            elif a[0] in cuentas:
                sal.append("ERROR: ya existe")
            else:
                cuentas[a[0]] = monto(a[1]); sal.append("OK")
        elif c in ("DEPOSITAR", "RETIRAR"):
            if len(a) != 2:
                sal.append("ERROR: argumentos")
            elif a[0] not in cuentas:
                sal.append("ERROR: no existe")
            elif monto(a[1]) is None or monto(a[1]) <= 0:
                sal.append("ERROR: monto inválido")
            elif c == "DEPOSITAR":
                cuentas[a[0]] += monto(a[1]); sal.append("OK")
            elif monto(a[1]) > cuentas[a[0]]:
                sal.append("ERROR: fondos insuficientes")
            else:
                cuentas[a[0]] -= monto(a[1]); sal.append("OK")
        elif c == "TRANSFERIR":
            if len(a) != 3:
                sal.append("ERROR: argumentos")
            elif a[0] not in cuentas or a[1] not in cuentas:
                sal.append("ERROR: no existe")
            elif a[0] == a[1]:
                sal.append("ERROR: misma cuenta")
            elif monto(a[2]) is None or monto(a[2]) <= 0:
                sal.append("ERROR: monto inválido")
            elif monto(a[2]) > cuentas[a[0]]:
                sal.append("ERROR: fondos insuficientes")
            else:
                cuentas[a[0]] -= monto(a[2]); cuentas[a[1]] += monto(a[2]); sal.append("OK")
        elif c == "SALDO":
            if len(a) != 1:
                sal.append("ERROR: argumentos")
            elif a[0] not in cuentas:
                sal.append("ERROR: no existe")
            else:
                sal.append("%s: %.2f" % (a[0], cuentas[a[0]]))
        elif c == "RESUMEN":
            if a:
                sal.append("ERROR: argumentos")
            else:
                for n, s in sorted(cuentas.items(), key=lambda kv: (-kv[1], kv[0])):
                    sal.append("%s: %.2f" % (n, s))
                sal.append("Total: %.2f" % sum(cuentas.values()))
        else:
            sal.append("ERROR: comando desconocido")
    return sal + ["Fin del programa"]


def banco(*lineas_entrada):
    return "\n".join(lineas_entrada) + ("\n" if lineas_entrada else "")


def caso_banco(etiqueta, *lineas_entrada, oculta=True):
    ent = banco(*lineas_entrada)
    return dict(stdin=ent, asserts=[L(etiqueta, banco_modelo(ent), oculta=oculta)])


def caso_seg(t, oculta=True):
    texto, minutos = seg(t)
    return dict(stdin="%d\n" % t, asserts=[
        R("Cuenta regresiva de %d s: reloj" % t, linea(texto), oculta),
        R("Cuenta regresiva de %d s: minutos totales" % t, r"^Minutos totales: " + num(minutos) + r"$", oculta)])


TESTS.update({
    "D1": dict(
        strict=True,
        stdout=[caso_seg(t, oculta=i > 0) for i, t in enumerate([3661, 0, 59, 60, 86400, 100000, 1234567, 90])],
    ),
    "D2": dict(
        stdout=[dict(stdin="%s\n" % n, asserts=[L("Dragón de Collatz con n = %s" % n, collatz(n), oculta=i > 0)])
                for i, n in enumerate(["6", "1", "27", "7", "97", "0", "-5", "2.5", "hola"])],
    ),
    "D3": dict(
        strict=True,
        requires="def fusionar(a, b) y def rotar(lista, k)",
        harness=[
            H("fusionar intercala dos listas", "fusionar([1, 3, 5], [2, 4, 6])", "[1, 2, 3, 4, 5, 6]", oculta=False),
            H("rotar 2 posiciones a la derecha", "rotar([1, 2, 3, 4, 5], 2)", "[4, 5, 1, 2, 3]", oculta=False),
            H("fusionar con una lista vacía", "fusionar([], [1, 2])", "[1, 2]"),
            H("fusionar con la otra vacía", "fusionar([1, 2], [])", "[1, 2]"),
            H("fusionar conserva los repetidos", "fusionar([1, 1], [1])", "[1, 1, 1]"),
            H("fusionar con una sola lista corta", "fusionar([5], [1, 2])", "[1, 2, 5]"),
            H("fusionar con negativos", "fusionar([-3, 0], [-5, -1, 7])", "[-5, -3, -1, 0, 7]"),
            H("fusionar dos vacías", "fusionar([], [])", "[]"),
            H("fusionar listas que no se mezclan", "fusionar([1, 2], [8, 9])", "[1, 2, 8, 9]"),
            H("fusionar no modifica las originales", "(a = [1, 4]; b = [2, 3]; fusionar(a, b); [a, b])", "[[1, 4], [2, 3]]"),
            H("fusionar devuelve un array nuevo", "(a = [1]; fusionar(a, []).equal?(a))", "false"),
            H("fusionar con textos ordenados", 'fusionar(["a", "c"], ["b"])', '["a", "b", "c"]'),
            H("rotar hacia la izquierda con k negativo", "rotar([1, 2, 3, 4, 5], -1)", "[2, 3, 4, 5, 1]"),
            H("rotar con k mayor que el largo", "rotar([1, 2, 3, 4, 5], 7)", "[4, 5, 1, 2, 3]"),
            H("rotar 0 posiciones", "rotar([1, 2, 3], 0)", "[1, 2, 3]"),
            H("rotar una lista vacía", "rotar([], 3)", "[]"),
            H("rotar con k negativo mayor que el largo", "rotar([1, 2, 3, 4, 5], -6)", "[2, 3, 4, 5, 1]"),
            H("rotar un solo elemento", "rotar([9], 5)", "[9]"),
            H("rotar tantas posiciones como el largo", "rotar([1, 2, 3], 3)", "[1, 2, 3]"),
            H("rotar no modifica el original", "(a = [1, 2, 3]; rotar(a, 1); a)", "[1, 2, 3]"),
        ],
    ),
    "D4": dict(
        requires="def analizar(texto) y def cifrar_cesar(texto, k)",
        harness=[
            H("analizar con puntuación", 'analizar("Hola, mundo! Hola.")', '{ palabras: 3, mas_larga: "mundo", unicas: 2 }', oculta=False),
            H("cifrar_cesar con k = 3", 'cifrar_cesar("Hola, Mundo!", 3)', '"Krod, Pxqgr!"', oculta=False),
            H("analizar un texto vacío", 'analizar("")', '{ palabras: 0, mas_larga: "", unicas: 0 }'),
            H("analizar ignora mayúsculas al contar únicas", 'analizar("¡Canción, CANCIÓN!")', '{ palabras: 2, mas_larga: "canción", unicas: 1 }'),
            H("analizar: la más larga", 'analizar("uno dos tres")', '{ palabras: 3, mas_larga: "tres", unicas: 3 }'),
            H("analizar: en empate gana la primera", 'analizar("ab cd")', '{ palabras: 2, mas_larga: "ab", unicas: 2 }'),
            H("analizar: dígitos cuentan como parte de la palabra", 'analizar("R2D2 y C3PO")', '{ palabras: 3, mas_larga: "r2d2", unicas: 3 }'),
            H("analizar: la ñ es una letra", 'analizar("el ñandú corre")', '{ palabras: 3, mas_larga: "ñandú", unicas: 3 }'),
            H("analizar: solo signos", 'analizar("... ??? !!!")', '{ palabras: 0, mas_larga: "", unicas: 0 }'),
            H("cifrar_cesar descifra con k negativo", 'cifrar_cesar("Krod, Pxqgr!", -3)', '"Hola, Mundo!"'),
            H("cifrar_cesar con k > 26", 'cifrar_cesar("Hola, Mundo!", 29)', '"Krod, Pxqgr!"'),
            H("cifrar_cesar da la vuelta al abecedario", 'cifrar_cesar("xyz", 3)', '"abc"'),
            H("cifrar_cesar conserva mayúsculas", 'cifrar_cesar("XYZ", -3)', '"UVW"'),
            H("cifrar_cesar no toca ñ ni tildes", 'cifrar_cesar("Año", 1)', '"Bñp"'),
            H("cifrar_cesar no toca dígitos", 'cifrar_cesar("a1b2", 1)', '"b1c2"'),
            H("cifrar_cesar con texto vacío", 'cifrar_cesar("", 5)', '""'),
            H("cifrar_cesar con k = 0", 'cifrar_cesar("Hola", 0)', '"Hola"'),
        ],
    ),
    "D5": dict(
        requires="def procesar_ventas(json)",
        harness=[
            ventas_rb(VENTAS_A, '{ total_por_vendedor: { "Ana" => 130, "Luis" => 140 }, mejor_vendedor: "Luis", ventas_por_mes: { "2024-03" => 2, "2024-04" => 2 }, descartadas: 0 }',
                      "Ventas de dos vendedores en dos meses", oculta=False),
            ventas_rb([], '{ total_por_vendedor: {}, mejor_vendedor: nil, ventas_por_mes: {}, descartadas: 0 }', "Sin ventas"),
            ventas_rb(VENTAS_B, '{ total_por_vendedor: { "Ana" => 100, "Cris" => 10.5 }, mejor_vendedor: "Ana", ventas_por_mes: { "2024-03" => 1, "2025-01" => 1 }, descartadas: 4 }',
                      "Descarta montos de texto, cero, negativos y nulos"),
            ventas_rb(VENTAS_EMPATE, '{ total_por_vendedor: { "Zoe" => 40, "Ana" => 40 }, mejor_vendedor: "Zoe", ventas_por_mes: { "2024-01" => 2, "2024-02" => 1 }, descartadas: 0 }',
                      "Empate de totales: gana quien apareció primero"),
            ventas_rb([venta("Eva", -1, "2024-01-01")], '{ total_por_vendedor: {}, mejor_vendedor: nil, ventas_por_mes: {}, descartadas: 1 }',
                      "Todas las ventas son inválidas"),
            ventas_rb([venta("Ñu", 5, "2023-12-31"), venta("Ñu", 7, "2024-01-01")],
                      '{ total_por_vendedor: { "Ñu" => 12 }, mejor_vendedor: "Ñu", ventas_por_mes: { "2023-12" => 1, "2024-01" => 1 }, descartadas: 0 }',
                      "Meses distintos y nombres con ñ"),
            ventas_rb([venta("Ana", 0.5, "2024-02-01"), venta("Ana", 0.25, "2024-02-02"), venta("Bo", 0.7, "2024-02-03")],
                      '{ total_por_vendedor: { "Ana" => 0.75, "Bo" => 0.7 }, mejor_vendedor: "Ana", ventas_por_mes: { "2024-02" => 3 }, descartadas: 0 }',
                      "Montos decimales"),
        ],
    ),
    "D6": dict(
        strict=True,
        requires="class Inventario(capacidad) y class MochilaMagica que hereda de Inventario",
        harness=[
            MOCHILA,
            H("agregar cabe en la capacidad", '$__i.agregar("espada", 6)', "true", oculta=False),
            H("agregar no cabe (11 > 10)", '$__i.agregar("escudo", 5)', "false", oculta=False),
            H("Llenar la capacidad exacta sí vale", '$__i.agregar("daga", 4)', "true"),
            H("peso_total es 10", "$__i.peso_total", "10"),
            H("No admite nombres repetidos", '$__i.agregar("espada", 1)', "false"),
            H("No admite peso 0", '$__i.agregar("aire", 0)', "false"),
            H("No admite peso negativo", '$__i.agregar("globo", -1)', "false"),
            H("items en orden de llegada", "$__i.items", '["espada", "daga"]'),
            H("items devuelve una copia", "($__i.items << 'x'; $__i.items.length)", "2"),
            H("mas_pesado es la espada", "$__i.mas_pesado", '"espada"'),
            H("La capacidad no tiene lector público", "$__i.respond_to?(:capacidad)", "false"),
            H("quitar devuelve true", '$__i.quitar("espada")', "true"),
            H("quitar de algo que no está devuelve false", '$__i.quitar("espada")', "false"),
            H("Tras quitar, el peso baja", "$__i.peso_total", "4"),
            H("Tras quitar, vuelve a caber", '$__i.agregar("martillo", 6)', "true"),
            H("mas_pesado de un inventario vacío es nil", "Inventario.new(5).mas_pesado", "nil"),
            H("En un empate, mas_pesado es el primero", "(v = Inventario.new(9); v.agregar('a', 3); v.agregar('b', 3); v.mas_pesado)", '"a"'),
            H("La mochila es un Inventario", "$__m.is_a?(Inventario)", "true"),
            H("En la mochila un yunque de 16 pesa 8", '$__m.agregar("yunque", 16)', "true"),
            H("Pesa la mitad en peso_total", "$__m.peso_total", "8"),
            H("Otro objeto que llena justo", '$__m.agregar("pesa", 4)', "true"),
            H("La mochila también tiene límite", '$__m.agregar("pluma", 1)', "false"),
            H("peso_total de la mochila llena es 10", "$__m.peso_total", "10"),
            H("agregar usa costo (una subclase que lo duplica)",
              "(k = Class.new(Inventario) { def costo(p) = p * 2 }.new(10); [k.agregar('a', 3), k.peso_total, k.agregar('b', 3)])", "[true, 6, false]"),
        ],
    ),
    "D7": dict(
        requires="class ReintentosAgotados, def reintentar(intentos), Informe = Struct.new(...) y def procesar_tareas(tareas)",
        harness=[
            ERR,
            H("Éxito a la primera: un solo intento",
              "(n = 0; r = reintentar(3) { n += 1; 'ok' }; [r, n])", '["ok", 1]', oculta=False),
            H("Falla dos veces y a la tercera funciona",
              "(n = 0; r = reintentar(5) { |i| n += 1; raise 'boom' if i < 3; \"listo en #{i}\" }; [r, n])", '["listo en 3", 3]', oculta=False),
            H("Si todas fallan lanza ReintentosAgotados con el último error",
              "__err { reintentar(2) { |i| raise \"boom #{i}\" } }", '"ReintentosAgotados: Falló tras 2 intentos: boom 2"'),
            H("Con 1 intento también avisa", "__err { reintentar(1) { raise ArgumentError, 'x' } }", '"ReintentosAgotados: Falló tras 1 intentos: x"'),
            H("Con 0 intentos es un ArgumentError", "__err { reintentar(0) { 1 } }", '"ArgumentError: Intentos inválidos"'),
            H("Con intentos negativos también", "__err { reintentar(-2) { 1 } }", '"ArgumentError: Intentos inválidos"'),
            H("Un resultado nil es un éxito (un solo intento)", "(n = 0; r = reintentar(3) { n += 1; nil }; [r, n])", "[nil, 1]"),
            H("Un resultado false es un éxito", "(n = 0; r = reintentar(3) { n += 1; false }; [r, n])", "[false, 1]"),
            H("Intenta exactamente `intentos` veces", "(n = 0; (reintentar(4) { n += 1; raise 'x' } rescue nil); n)", "4"),
            H("ReintentosAgotados es un StandardError", "ReintentosAgotados < StandardError", "true"),
            H("Un Exception que no es StandardError no se atrapa y corta al primer intento",
              "(n = 0; m = (begin; reintentar(3) { n += 1; raise Exception, 'grave' }; rescue Exception => e; e.message; end); [m, n])", '["grave", 1]'),
            H("Informe tiene exitos y fallos", "Informe.members", "[:exitos, :fallos]"),
            H("procesar_tareas([]) devuelve un Informe vacío", "(i = procesar_tareas([]); [i.exitos, i.fallos, i.total, i.ok?])", "[[], [], 0, true]"),
            "$__t = [-> { 1 }, -> { raise 'x' }, -> { 3 }, -> { 1 / 0 }, -> { nil }]",
            H("Ejecuta todas en orden y junta los éxitos", "procesar_tareas($__t).exitos", "[1, 3, nil]"),
            H("Los fallos son «Clase: mensaje»", "procesar_tareas($__t).fallos", '["RuntimeError: x", "ZeroDivisionError: divided by 0"]'),
            H("total cuenta éxitos y fallos", "procesar_tareas($__t).total", "5"),
            H("ok? es false si hubo fallos", "procesar_tareas($__t).ok?", "false"),
            H("ok? es true si todo salió bien", "procesar_tareas([-> { 1 }, -> { 2 }]).ok?", "true"),
            H("Una tarea que falla no detiene a las siguientes",
              "(n = 0; procesar_tareas([-> { raise 'a' }, -> { n += 1 }, -> { raise 'b' }, -> { n += 1 }]); n)", "2"),
            H("Cada llamada produce su propio Informe",
              "(a = procesar_tareas([-> { 1 }]); b = procesar_tareas([-> { 2 }]); [a.exitos, b.exitos])", "[[1], [2]]"),
        ],
    ),
    "D8": dict(
        stdout=[
            caso_banco("Sesión de ejemplo", "CREAR Ana 100", "CREAR Luis 50", "DEPOSITAR Ana 25", "RETIRAR Luis 20", "TRANSFERIR Ana Luis 45",
                       "SALDO Ana", "RESUMEN", "FIN", oculta=False),
            caso_banco("Errores, mayúsculas y línea vacía (la entrada se acaba sin FIN)",
                       "crear Ana 10", "CREAR Ana 5", "CREAR Bea -5", "CREAR Bea abc", "CREAR Bea", "", "DEPOSITAR Zoe 5",
                       "DEPOSITAR Ana 0", "DEPOSITAR Ana -3", "RETIRAR Ana 11", "RETIRAR Ana 10", "SALDO Ana", "SALDO Zoe",
                       "BAILAR", "TRANSFERIR Ana Ana 1", "TRANSFERIR Ana Zoe 1"),
            caso_banco("RESUMEN ordena por saldo y luego por nombre; nada se ejecuta después de FIN",
                       "RESUMEN", "CREAR Carla 50", "CREAR Ana 50", "CREAR Beto 70.5", "CREAR Dani 0", "RESUMEN", "RESUMEN extra", "FIN", "CREAR Tarde 1"),
            caso_banco("Transferencias con decimales y errores",
                       "CREAR A 100", "CREAR B 0", "TRANSFERIR A B 100", "TRANSFERIR A B 1", "TRANSFERIR B A abc",
                       "TRANSFERIR B A 50.5", "tranSferir A B 0.5", "SALDO A", "SALDO B", "RESUMEN"),
            caso_banco("Varios espacios entre partes y nombres que distinguen mayúsculas",
                       "  CREAR   ana   10  ", "CREAR Ana 20", "SALDO ana", "SALDO ANA", "resumen"),
            caso_banco("Orden de los errores en TRANSFERIR",
                       "CREAR A 10", "CREAR B 10", "TRANSFERIR A", "TRANSFERIR A Z 1", "TRANSFERIR Z A 1", "TRANSFERIR A A 99",
                       "TRANSFERIR A B x", "TRANSFERIR A B 11", "SALDO A extra"),
            caso_banco("Sin entrada solo se despide"),
            caso_banco("FIN corta de inmediato", "FIN", "CREAR X 1"),
            caso_banco("fin en minúsculas también corta", "CREAR X 1", "fin", "SALDO X"),
        ],
    ),
})
