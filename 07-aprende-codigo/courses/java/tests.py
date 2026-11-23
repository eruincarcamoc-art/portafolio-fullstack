# -*- coding: utf-8 -*-
"""Pruebas automáticas de cada misión y desafío de Java.

Cada entrada de TESTS[id] puede tener:
  stdout   : casos {stdin, asserts:[(etiqueta, tipo, argumento)]} que ejecutan `Main` con esa entrada.
             tipos: regex | lines | min_lines | digit_lines
  harness  : comprobaciones (etiqueta, expresión Java, valor esperado en Java) o textos con una instrucción de
             preparación (por ejemplo "Tienda t = new Tienda();"). Se compilan en una clase Test aparte que llama
             a `Main` y a las clases del estudiante. `Arnes` es una lista que el runner lee como texto Java.
  requires : lo que debe definir el código; se muestra si falta.
  helpers  : métodos estáticos auxiliares para la clase Test.
  strict   : si es True, las "revisiones de estructura" también bloquean la aprobación.
Las etiquetas que empiezan con "🔒 " son pruebas ocultas: el runner no muestra su detalle.
"""
import json
import re

LOCK = "\U0001F512 "


def jstr(s):
    """Texto como literal de Java."""
    return json.dumps(s, ensure_ascii=False)


def jd(x):
    """Número decimal como lo imprime Java (siempre con .0 si es entero)."""
    return repr(float(x))


def jb(b):
    return "true" if b else "false"


class Arnes(list):
    """Lista de pruebas (etiqueta, expresión, esperado) y de instrucciones de preparación (texto)."""

    def splitlines(self):
        out = []
        for h in self:
            if isinstance(h, str):
                out.append(h)
            else:
                lab = h[0].replace("\\", "\\\\").replace('"', '\\"').replace("|", "/")
                out.append('check("%s", () -> %s, %s);' % (lab, h[1], h[2]))
        return "\n".join(out).splitlines()


def H(label, expr, esperado, oculta=True):
    """Prueba de harness; por defecto oculta (🔒)."""
    return ((LOCK if oculta else "") + label, expr, esperado)


def R(label, patron, oculta=True):
    """Aserción de salida por expresión regular (multilínea)."""
    return ((LOCK if oculta else "") + label, "regex", patron)


def L(label, lineas, oculta=True):
    """Aserción de salida exacta por líneas (sin espacios sobrantes ni líneas vacías)."""
    return ((LOCK if oculta else "") + label, "lines", [x.strip() for x in lineas if x.strip()])


def linea(texto):
    return r"^" + re.escape(texto) + r"$"


def contiene(texto):
    """Como `linea`, pero sin anclas: sirve cuando un mensaje de petición (`print`) queda delante en la misma línea."""
    return re.escape(texto) + r"(?!\d)"


def msg_de(llamada, exc="IllegalArgumentException"):
    """Expresión Java (cuerpo de lambda) que devuelve el mensaje de la excepción lanzada por `llamada`."""
    return '{ try { %s; return "no lanzo"; } catch (%s e) { return e.getMessage(); } }' % (llamada, exc)


# ------------------------------------------------------------------ simuladores y casos de salida
def caso_agente(nombre, meta, visibles=0):
    esperado = ["Hola, " + nombre, "Meta: " + meta, nombre + " -> " + meta, "Letras en tu nombre: %d" % len(nombre)]
    return dict(stdin="%s\n%s\n" % (nombre, meta),
                asserts=[R("Agente %s: línea %d" % (nombre, i + 1), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_factura(precio, uds, visibles=0):
    precio = float(precio)
    sub = precio * uds
    iva = sub * 0.15
    tot = sub + iva
    esperado = ["Subtotal: " + jd(sub), "IVA: " + jd(iva), "Total: " + jd(tot), "Cada unidad cuesta: " + jd(tot / uds)]
    nombres = ["subtotal", "IVA", "total", "precio por unidad"]
    return dict(stdin="%s\n%d\n" % (precio if precio != int(precio) else int(precio), uds),
                asserts=[R("Compra %s x %d: %s" % (precio, uds, nombres[i]), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(esperado)])


def caso_viajero(c, ciudad, visible=False):
    cf = float(c)
    f = cf * 9 / 5 + 32
    k = cf + 273.15
    texto = "%s: %s °C = %s °F = %s K" % (ciudad, jd(cf), jd(f), jd(k))
    return dict(stdin="%s\n%s\n" % (c, ciudad), asserts=[R("%s °C en %s" % (c, ciudad), linea(texto), oculta=not visible)])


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
    return dict(stdin="%d\n" % n, asserts=[L("FizzBuzz hasta %d con su marcador final" % n, fizz(n), oculta)])


def boletin(notas):
    prom = sum(notas) / len(notas)
    return ["Mínimo: %d" % min(notas), "Máximo: %d" % max(notas), "Promedio: " + jd(prom),
            "Por encima del promedio: %d" % sum(1 for x in notas if x > prom), "Ordenados: [" + ", ".join(map(str, sorted(notas))) + "]"]


def caso_notas(notas, visibles=0, por_lineas=False):
    sep = "\n" if por_lineas else " "
    return dict(stdin="%d\n%s\n" % (len(notas), sep.join(map(str, notas))),
                asserts=[R("Boletín de %s: línea %d" % (notas, i + 1), linea(e), oculta=i >= visibles)
                         for i, e in enumerate(boletin(notas))])


def es_primo(n):
    return n >= 2 and all(n % i for i in range(2, int(n ** 0.5) + 1))


def caso_primos(a, b, oculta=True):
    ps = [i for i in range(a, b + 1) if es_primo(i)]
    return dict(stdin="%d\n%d\n" % (a, b), asserts=[
        L("Primos entre %d y %d" % (a, b), ["Primos: " + (" ".join(map(str, ps)) if ps else "ninguno"), "Cantidad: %d" % len(ps)], oculta)])


def caso_impares(nums, oculta=True):
    imp = sorted([x for x in nums if x % 2 != 0], reverse=True)
    return dict(stdin="%d\n%s\n" % (len(nums), " ".join(map(str, nums))), asserts=[
        L("Impares de %s" % nums, ["Impares: [" + ", ".join(map(str, imp)) + "]", "Quitados: %d" % (len(nums) - len(imp))], oculta)])


def caso_letras(texto, oculta=True):
    cuenta = {}
    for ch in texto.lower():
        if ch != " ":
            cuenta[ch] = cuenta.get(ch, 0) + 1
    ls = ["%s: %d" % (ch, cuenta[ch]) for ch in sorted(cuenta)]
    ls.append("Distintas: %d" % len(cuenta))
    if cuenta:
        mejor = max(sorted(cuenta), key=lambda ch: cuenta[ch])   # max devuelve el primero en caso de empate
        ls.append("Más frecuente: %s (%d)" % (mejor, cuenta[mejor]))
    else:
        ls.append("Más frecuente: ninguna")
    return dict(stdin=texto + "\n", asserts=[L("Censo de «%s»" % texto, ls, oculta)])


def caso_streams(nums, oculta=True):
    pares = [x for x in nums if x % 2 == 0]
    imp = [x for x in nums if x % 2 != 0]
    ls = ["Suma de cuadrados de pares: %d" % sum(x * x for x in pares),
          "Mayor impar: " + (str(max(imp)) if imp else "ninguno"),
          "Promedio de pares: " + (jd(sum(pares) / len(pares)) if pares else "0.0")]
    return dict(stdin="%d\n%s\n" % (len(nums), " ".join(map(str, nums))), asserts=[L("Estadísticas de %s" % nums, ls, oculta)])


def caso_dias(mes, anio, esperado, visible=False):
    return dict(stdin="%d\n%d\n" % (mes, anio), asserts=[R("Mes %d del año %d: %s" % (mes, anio, esperado), linea(esperado), oculta=not visible)])


def pares_h(prefijo, casos, expr, visibles=0):
    """Una prueba de harness por caso: casos = [(argumentos Java, esperado Java, texto)]."""
    return [H("%s %s" % (prefijo, t), expr % a, e, oculta=i >= visibles) for i, (a, e, t) in enumerate(casos)]


# ------------------------------------------------------------------ misiones
TESTS = {
    "1.1": dict(
        strict=True,
        stdout=[caso_agente("Ana", "construir un juego", visibles=2), caso_agente("Bartolomé", "ser maestro ninja"),
                caso_agente("Al", "volar")],
    ),
    "1.2": dict(
        strict=True,
        stdout=[caso_factura(12.5, 4, visibles=3), caso_factura(80, 1), caso_factura(9.99, 3), caso_factura(0.5, 10),
                caso_factura(100, 7)],
    ),
    "1.3": dict(
        stdout=[caso_viajero(100, "Quito", visible=True), caso_viajero(0, "Oslo"), caso_viajero(-40, "Mar del Plata"),
                caso_viajero(25, "Lima"), caso_viajero(10, "Bogotá")],
    ),
    "2.1": dict(
        requires="static boolean esBisiesto(int anio) y static int diasDelMes(int mes, int anio)",
        harness=Arnes(
            [H("esBisiesto(1900) es false", "Main.esBisiesto(1900)", "false", False),
             H("esBisiesto(2000) es true", "Main.esBisiesto(2000)", "true", False)]
            + [H("esBisiesto(%d) es %s" % (a, jb(r)), "Main.esBisiesto(%d)" % a, jb(r))
               for a, r in [(2024, True), (2023, False), (2100, False), (1600, True), (4, True), (1, False)]]
            + [H("diasDelMes(2, 2024) es 29", "Main.diasDelMes(2, 2024)", "29", False)]
            + [H("diasDelMes(%d, %d) es %d" % (m, a, r), "Main.diasDelMes(%d, %d)" % (m, a), str(r))
               for m, a, r in [(2, 1900, 28), (2, 2000, 29), (2, 2023, 28), (1, 2023, 31), (4, 2023, 30), (6, 2023, 30),
                               (9, 2023, 30), (11, 2023, 30), (7, 2023, 31), (8, 2023, 31), (12, 2023, 31), (0, 2023, -1),
                               (13, 2023, -1), (-3, 2023, -1)]]),
        stdout=[caso_dias(2, 2024, "Días: 29", True), caso_dias(2, 1900, "Días: 28"), caso_dias(13, 2024, "Mes inválido"),
                caso_dias(11, 2023, "Días: 30"), caso_dias(12, 2023, "Días: 31")],
    ),
    "2.2": dict(
        stdout=[caso_fizz(15, False), caso_fizz(30), caso_fizz(0), caso_fizz(7), caso_fizz(1)],
    ),
    "3.1": dict(
        stdout=[caso_notas([4, 9, 2, 7, 12, 5], visibles=2), caso_notas([5]), caso_notas([-3, -3, -3]),
                caso_notas([10, 20, 30, 40], por_lineas=True), caso_notas([-5, 0, 5, 100, -100, 7, 7])],
    ),
    "3.2": dict(
        requires="static boolean esPrimo(int n) y static int contarPrimos(int a, int b)",
        harness=Arnes(
            [H("esPrimo(%d) es %s" % (n, jb(r)), "Main.esPrimo(%d)" % n, jb(r), oculta=i >= 3)
             for i, (n, r) in enumerate([(0, False), (1, False), (2, True), (3, True), (4, False), (17, True), (25, False),
                                         (29, True), (-7, False), (49, False), (97, True), (91, False)])]
            + [H("contarPrimos(%d, %d) es %d" % (a, b, r), "Main.contarPrimos(%d, %d)" % (a, b), str(r), oculta=i >= 1)
               for i, (a, b, r) in enumerate([(1, 30, 10), (14, 16, 0), (2, 2, 1), (10, 2, 0), (-5, 3, 2), (90, 100, 1)])]),
        stdout=[caso_primos(1, 30, False), caso_primos(14, 16), caso_primos(-5, 3), caso_primos(10, 2), caso_primos(2, 2),
                caso_primos(90, 100)],
    ),
    "4.1": dict(
        requires="static boolean esPalindromo(String s) y static String invertirPalabras(String frase)",
        harness=Arnes(
            [H("esPalindromo(%s) es %s" % (t, jb(r)), "Main.esPalindromo(%s)" % jstr(t), jb(r), oculta=i >= 2)
             for i, (t, r) in enumerate([("Anita lava la tina", True), ("Java", False), ("Reconocer", True), ("Hola mundo", False),
                                         ("A man, a plan, a canal: Panama", True), ("", True), ("ab", False), ("12321", True),
                                         ("No lemon, no melon!", True), ("racecars", False)])]
            + [H("invertirPalabras(%s)" % jstr(t), "Main.invertirPalabras(%s)" % jstr(t), jstr(r), oculta=i >= 1)
               for i, (t, r) in enumerate([("uno dos tres", "tres dos uno"), ("  uno   dos ", "dos uno"), ("solo", "solo"),
                                           ("   ", ""), ("a b c d", "d c b a"), ("", ""), ("Hola  mundo   cruel", "cruel mundo Hola")])]),
    ),
    "4.2": dict(
        stdout=[caso_impares(list(range(1, 11)), False), caso_impares([2, 4, 6, 8]), caso_impares([3, 3, 1, 7, 7]),
                caso_impares([]), caso_impares([-3, -2, -1, 0]), caso_impares([2, 2, 3, 4, 4, 5])],
    ),
    "5.1": dict(
        requires="class Rectangulo con ancho y alto (double) y los métodos area(), perimetro(), esCuadrado() y escalar(double)",
        harness=Arnes([
            'Object r1 = make("Rectangulo", new String[]{"ancho", "alto"}, 4.0, 3.0);',
            'Object r2 = make("Rectangulo", new String[]{"ancho", "alto"}, 10.0, 2.5);',
            'Object r3 = make("Rectangulo", new String[]{"ancho", "alto"}, 5.0, 5.0);',
            'Object r4 = make("Rectangulo", new String[]{"ancho", "alto"}, 0.0, 0.0);',
            H("Rectangulo 4×3: area() = 12.0", 'call(r1, "area")', "12.0", False),
            H("Rectangulo 4×3: perimetro() = 14.0", 'call(r1, "perimetro")', "14.0", False),
            H("Rectangulo 10×2.5: area() = 25.0", 'call(r2, "area")', "25.0"),
            H("Rectangulo 10×2.5: perimetro() = 25.0", 'call(r2, "perimetro")', "25.0"),
            H("Rectangulo 5×5: esCuadrado() es true", 'call(r3, "esCuadrado")', "true"),
            H("Rectangulo 4×3: esCuadrado() es false", 'call(r1, "esCuadrado")', "false"),
            H("Rectangulo 0×0: area() = 0.0", 'call(r4, "area")', "0.0"),
            'Object e1 = call(r1, "escalar", 2.0);',
            'Object e2 = call(r2, "escalar", 0.5);',
            H("escalar(2) de 4×3 tiene area 48.0", 'call(e1, "area")', "48.0"),
            H("escalar(2) de 4×3 tiene perimetro 28.0", 'call(e1, "perimetro")', "28.0"),
            H("escalar(0.5) de 10×2.5 tiene perimetro 12.5", 'call(e2, "perimetro")', "12.5"),
            H("escalar no modifica el rectángulo original", 'call(r1, "area")', "12.0"),
            H("escalar devuelve otro objeto", "e1 != r1", "true"),
        ]),
        stdout=[dict(stdin="", asserts=[("`main` imprime datos de dos rectángulos", "min_lines", 2)])],
    ),
    "5.2": dict(
        requires="class CuentaBancaria(String titular, double saldoInicial) con depositar, retirar, transferir y getSaldo()",
        harness=Arnes([
            'CuentaBancaria c = new CuentaBancaria("Ana", 100);',
            H("depositar(50) devuelve true", "c.depositar(50)", "true", False),
            H("retirar(500) con saldo 150 devuelve false", "c.retirar(500)", "false", False),
            H("retirar(30) devuelve true", "c.retirar(30)", "true"),
            H("depositar(-10) devuelve false", "c.depositar(-10)", "false"),
            H("depositar(0) devuelve false", "c.depositar(0)", "false"),
            H("getSaldo() queda en 120.0", "c.getSaldo()", "120.0"),
            H("retirar(-5) devuelve false", "c.retirar(-5)", "false"),
            H("retirar todo el saldo (120) es válido", "c.retirar(120)", "true"),
            H("el saldo queda en 0.0", "c.getSaldo()", "0.0"),
            H("retirar(0.01) sin saldo devuelve false", "c.retirar(0.01)", "false"),
            'CuentaBancaria neg = new CuentaBancaria("Zoe", -50);',
            H("saldo inicial negativo empieza en 0.0", "neg.getSaldo()", "0.0"),
            'CuentaBancaria t1 = new CuentaBancaria("A", 100);',
            'CuentaBancaria t2 = new CuentaBancaria("B", 20);',
            H("transferir(t2, 70) devuelve true", "t1.transferir(t2, 70)", "true"),
            H("origen queda en 30.0", "t1.getSaldo()", "30.0"),
            H("destino queda en 90.0", "t2.getSaldo()", "90.0"),
            H("transferir más de lo que hay devuelve false", "t2.transferir(t1, 100)", "false"),
            H("si falla, el origen no cambia", "t2.getSaldo()", "90.0"),
            H("si falla, el destino no cambia", "t1.getSaldo()", "30.0"),
            H("transferir monto negativo devuelve false", "t1.transferir(t2, -5)", "false"),
            H("transferir a null devuelve false", "t1.transferir(null, 5)", "false"),
            H("transferir a null no quita dinero", "t1.getSaldo()", "30.0"),
        ]),
    ),
    "6.1": dict(
        requires="class Figura (area, nombre); Circulo(double), Cuadrado(double) y Triangulo(double, double) que heredan; en Main sumarAreas(Figura[]) y mayor(Figura[])",
        harness=Arnes([
            'Figura[] fs = { new Circulo(2), new Cuadrado(2), new Triangulo(4, 3) };',
            'Figura[] emp = { new Cuadrado(2), new Triangulo(4, 2) };',
            H("Cuadrado(3).area() = 9.0", "new Cuadrado(3).area()", "9.0", False),
            H("Circulo(1).area() = π", "new Circulo(1).area()", "Math.PI", False),
            H("Triangulo(4, 3).area() = 6.0", "new Triangulo(4, 3).area()", "6.0"),
            H("Figura().area() = 0.0", "new Figura().area()", "0.0"),
            H("Figura().nombre() es Figura", "new Figura().nombre()", '"Figura"'),
            H("Circulo(1).nombre() es Circulo", "new Circulo(1).nombre()", '"Circulo"'),
            H("Triangulo(1, 1).nombre() es Triangulo", "new Triangulo(1, 1).nombre()", '"Triangulo"'),
            'Figura f5 = new Cuadrado(5);',
            H("polimorfismo: f5.area() usa la versión de Cuadrado", "f5.area()", "25.0"),
            H("polimorfismo: f5.nombre() es Cuadrado", "f5.nombre()", '"Cuadrado"'),
            H("sumarAreas = 4π + 4 + 6", "Main.sumarAreas(fs)", "4 * Math.PI + 10"),
            H("sumarAreas de un arreglo vacío es 0.0", "Main.sumarAreas(new Figura[0])", "0.0"),
            H("mayor(fs) es el Circulo", "Main.mayor(fs).nombre()", '"Circulo"'),
            H("mayor con empate devuelve la primera figura", "Main.mayor(emp).nombre()", '"Cuadrado"'),
            H("mayor de un arreglo vacío es null", "Main.mayor(new Figura[0]) == null", "true"),
        ]),
    ),
    "6.2": dict(
        requires="interface Pagable (monto, default recibo); Empleado(double), Factura(double), Contratista(double, double); en Main total(Pagable[]) y mayorPago(Pagable[])",
        harness=Arnes([
            'Pagable[] ps = { new Empleado(1200), new Factura(100), new Contratista(10, 25.5) };',
            'Pagable[] emp = { new Empleado(100), new Contratista(4, 25) };',
            H("Empleado(1200).monto() = 1200.0", "ps[0].monto()", "1200.0", False),
            H("Contratista(10, 25.5).monto() = 255.0", "ps[2].monto()", "255.0", False),
            H("Factura(100).monto() incluye 15 % de IVA = 115.0", "ps[1].monto()", "115.0"),
            H("Factura(200).monto() = 230.0", "new Factura(200).monto()", "230.0"),
            H("recibo() de un Empleado", "ps[0].recibo()", '"Pagar: 1200.0"'),
            H("recibo() de un Contratista", "ps[2].recibo()", '"Pagar: 255.0"'),
            H("total(ps) = 1570.0", "Main.total(ps)", "1570.0"),
            H("total de un arreglo vacío es 0.0", "Main.total(new Pagable[0])", "0.0"),
            H("mayorPago(ps) es el Empleado", "Main.mayorPago(ps).monto()", "1200.0"),
            H("mayorPago con empate devuelve el primero", "Main.mayorPago(emp) == emp[0]", "true"),
            H("mayorPago de un arreglo vacío es null", "Main.mayorPago(new Pagable[0]) == null", "true"),
        ]),
    ),
    "7.1": dict(
        stdout=[caso_letras("programacion java", False), caso_letras("Ala"), caso_letras(""), caso_letras("Hola Mundo Hola"),
                caso_letras("aAaA bB"), caso_letras("¡Hola, hola!")],
    ),
    "7.2": dict(
        requires="static int dividir(int a, int b), static int sumaSegura(String[] datos) y static void validarEdad(int edad)",
        harness=Arnes(
            [H("dividir(%d, %d) = %d" % (a, b, r), "Main.dividir(%d, %d)" % (a, b), str(r), oculta=i >= 2)
             for i, (a, b, r) in enumerate([(10, 2, 5), (5, 0, -1), (9, 3, 3), (0, 5, 0), (7, 2, 3), (-9, 0, -1)])]
            + [H("sumaSegura(%s) = %d" % (t, r), "Main.sumaSegura(new String[]{%s})" % ", ".join(map(jstr, a)), str(r), oculta=i >= 1)
               for i, (a, r, t) in enumerate([(["4", "x", "10", " 7 ", "3.5", ""], 21, "datos mezclados"), ([], 0, "vacío"),
                                              (["a", "b"], 0, "todo inválido"), (["-3", "+5"], 2, "con signos"),
                                              (["2147483648", "1"], 1, "fuera de rango"), (["10", "20", "30"], 60, "todo válido")])]
            + [H("validarEdad(%d): %s" % (e, "mensaje" if r != "no lanzo" else "sin error"), msg_de("Main.validarEdad(%d)" % e), jstr(r))
               for e, r in [(-5, "Edad fuera de rango: -5"), (151, "Edad fuera de rango: 151"), (150, "no lanzo"), (0, "no lanzo"),
                            (200, "Edad fuera de rango: 200"), (30, "no lanzo")]]),
    ),
    "8.1": dict(
        strict=True,
        stdout=[caso_streams(list(range(1, 11)), False), caso_streams([3, 5, 7]), caso_streams([2, 4]),
                caso_streams([-4, -3, -1, 6]), caso_streams([]), caso_streams([8])],
    ),
    "8.2": dict(
        requires="enum Estado { EXCELENTE, APROBADO, REPROBADO }, record Estudiante(String nombre, double nota) con validación y static Estado evaluar(Estudiante e)",
        harness=Arnes(
            [H("evaluar(%s) es %s" % (n, r), 'Main.evaluar(new Estudiante("X", %s)).toString()' % n, jstr(r), oculta=i >= 2)
             for i, (n, r) in enumerate([("9.1", "EXCELENTE"), ("6.5", "REPROBADO"), ("7.0", "APROBADO"), ("9.0", "EXCELENTE"),
                                         ("8.99", "APROBADO"), ("6.99", "REPROBADO"), ("0", "REPROBADO"), ("10", "EXCELENTE")])]
            + [H("Estudiante con nota %s lanza error" % n, msg_de('new Estudiante("X", %s)' % n), jstr(r))
               for n, r in [("10.5", "Nota fuera de rango: 10.5"), ("-1", "Nota fuera de rango: -1.0"), ("11", "Nota fuera de rango: 11.0"),
                            ("5", "no lanzo")]]
            + [H("record: equals compara los datos", 'new Estudiante("Ana", 9).equals(new Estudiante("Ana", 9))', "true"),
               H("record: toString", 'new Estudiante("Ana", 9).toString()', '"Estudiante[nombre=Ana, nota=9.0]"'),
               H("record: nombre() devuelve el nombre", 'new Estudiante("Luz", 8).nombre()', '"Luz"'),
               H("el enum tiene 3 estados", "Estado.values().length", "3")]),
    ),
    "8.3": dict(
        stdout=[
            dict(stdin="1\nA\n1\nB\n3\n1\n2\n0\n", asserts=[
                R("Completar la tarea 1 muestra [x] junto a A", r"1\.\s*\[x\]\s*A", oculta=False),
                R("La tarea B sigue pendiente", r"2\.\s*\[ \]\s*B")]),
            dict(stdin="1\nA\n1\nB\n4\n1\n2\n0\n", asserts=[
                R("Eliminar la tarea 1 deja a B como primera", r"1\.\s*\[ \]\s*B"),
                R("Tras eliminar, B ya no es la tarea 2 (solo salía antes de eliminar)",
                  r"(?s)\A(?:(?!^2\. \[ \] B$).)*^2\. \[ \] B$(?:(?!^2\. \[ \] B$).)*\Z")]),
            dict(stdin="1\nA\n1\nB\n1\nC\n3\n2\n5\n0\n", asserts=[R("Pendientes: 2 tras completar una de tres", contiene("Pendientes: 2"))]),
            dict(stdin="5\n0\n", asserts=[R("Sin tareas: Pendientes 0", contiene("Pendientes: 0"))]),
            dict(stdin="3\n1\n0\n", asserts=[R("Sin tareas se avisa", contiene("(sin tareas)")),
                                             R("Número inválido si no hay tarea", contiene("Número inválido"))]),
            dict(stdin="1\nA\n4\n7\n0\n", asserts=[R("Número inválido al eliminar la tarea 7", contiene("Número inválido"))]),
            dict(stdin="9\n0\n", asserts=[R("Opción desconocida", contiene("Opción inválida"))]),
        ],
    ),
}


# ------------------------------------------------------------------ desafíos de la semana (D1-D8)
def caso_d1(s, visible=False):
    d, r = divmod(s, 86400)
    h, r = divmod(r, 3600)
    m, seg = divmod(r, 60)
    return dict(stdin="%d\n" % s, asserts=[L("Reloj para %d segundos" % s, ["%d d %d h %d m %d s" % (d, h, m, seg), "Minutos totales: " + jd(s / 60)], not visible)])


def collatz(txt):
    try:
        n = int(txt)
    except ValueError:
        return ["Inválido"]
    if n < 1 or "." in txt:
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


def caso_d2(txt, visible=False):
    return dict(stdin=txt + "\n", asserts=[L("Dragón con la entrada «%s»" % txt, collatz(txt), not visible)])


def caso_d3(a, b, visible=False):
    c = sorted(a + b)
    n = len(c)
    med = float(c[n // 2]) if n % 2 else (c[n // 2 - 1] + c[n // 2]) / 2
    ls = ["Fusión: " + " ".join(map(str, c)), "Mediana: " + jd(med), "Comunes: %d" % len(set(a) & set(b))]
    return dict(stdin="%d\n%s\n%d\n%s\n" % (len(a), " ".join(map(str, a)), len(b), " ".join(map(str, b))),
                asserts=[L("Pergaminos %s y %s" % (a[:6], b[:6]), ls, not visible)])


def cesar(k, texto):
    s = ((k % 26) + 26) % 26
    out = []
    for ch in texto:
        if "a" <= ch <= "z":
            out.append(chr(ord("a") + (ord(ch) - ord("a") + s) % 26))
        elif "A" <= ch <= "Z":
            out.append(chr(ord("A") + (ord(ch) - ord("A") + s) % 26))
        else:
            out.append(ch)
    pal = texto.split()
    larga = "ninguna"
    for w in pal:
        if larga == "ninguna" or len(w) > len(larga):
            larga = w
    return ["Cifrado: " + "".join(out), "Palabras: %d" % len(pal), "Más larga: " + larga]


def caso_d4(k, texto, visible=False):
    return dict(stdin="%d\n%s\n" % (k, texto), asserts=[L("Cifrado César k=%d de «%s»" % (k, texto), cesar(k, texto), not visible)])


class MTienda:
    def __init__(self):
        self.p = []   # [nombre, stock, precio]
        self.ing = 0.0

    def buscar(self, n):
        return next((x for x in self.p if x[0] == n), None)

    def agregar(self, n, u, pr):
        x = self.buscar(n)
        if x:
            x[1] += u
            x[2] = pr
        else:
            self.p.append([n, u, pr])

    def vender(self, n, u):
        x = self.buscar(n)
        if x is None or u <= 0 or u > x[1]:
            return False
        x[1] -= u
        self.ing += u * x[2]
        if x[1] == 0:
            self.p.remove(x)
        return True

    def stock(self, n):
        x = self.buscar(n)
        return x[1] if x else 0

    def valor(self):
        return sum(x[1] * x[2] for x in self.p)

    def mas_caro(self):
        mejor = None
        for x in self.p:
            if mejor is None or x[2] > mejor[2]:
                mejor = x
        return mejor[0] if mejor else "ninguno"


def guion_tienda():
    t = MTienda()
    h = ["Tienda t = new Tienda();"]
    n_chk = [0]

    def chk(label, expr, esp):
        h.append(H(label, expr, esp, oculta=n_chk[0] >= 2))
        n_chk[0] += 1

    def ag(n, u, p):
        t.agregar(n, u, p)
        h.append("t.agregar(%s, %d, %s);" % (jstr(n), u, jd(p)))

    def ve(n, u):
        r = t.vender(n, u)
        chk("vender(%s, %d) devuelve %s" % (n, u, jb(r)), "t.vender(%s, %d)" % (jstr(n), u), jb(r))

    chk("masCaro() de una tienda vacía es ninguno", "t.masCaro()", jstr("ninguno"))
    chk("valorInventario() vacío es 0.0", "t.valorInventario()", "0.0")
    chk("stock() de un producto desconocido es 0", 't.stock("nada")', "0")
    ag("Teclado", 5, 25.0)
    ag("Mouse", 10, 12.5)
    ag("Monitor", 2, 150.0)
    chk("stock(Mouse) = 10", 't.stock("Mouse")', "10")
    chk("valorInventario() = 5*25 + 10*12.5 + 2*150", "t.valorInventario()", jd(t.valor()))
    chk("masCaro() es Monitor", "t.masCaro()", jstr(t.mas_caro()))
    chk("variedad() = 3", "t.variedad()", "3")
    ve("Mouse", 4)
    chk("stock(Mouse) = 6 tras vender 4", 't.stock("Mouse")', "6")
    chk("getIngresos() = 50.0", "t.getIngresos()", jd(t.ing))
    ve("Mouse", 7)
    chk("vender de más no cambia el stock", 't.stock("Mouse")', "6")
    ve("Fantasma", 1)
    ve("Teclado", 0)
    ve("Teclado", -2)
    chk("getIngresos() no cambia tras ventas inválidas", "t.getIngresos()", jd(t.ing))
    ag("Mouse", 4, 15.0)
    chk("agregar de nuevo suma el stock: Mouse 10", 't.stock("Mouse")', "10")
    chk("agregar de nuevo actualiza el precio", "t.valorInventario()", jd(t.valor()))
    ve("Monitor", 2)
    chk("al vender todo, el producto desaparece: variedad 2", "t.variedad()", "2")
    chk("stock(Monitor) = 0", 't.stock("Monitor")', "0")
    chk("masCaro() es Teclado tras agotar Monitor", "t.masCaro()", jstr(t.mas_caro()))
    chk("getIngresos() acumula ventas", "t.getIngresos()", jd(t.ing))
    ag("Cable", 3, 25.0)
    chk("masCaro() con empate devuelve el primero agregado", "t.masCaro()", jstr(t.mas_caro()))
    h.append(H("agregar con 0 unidades lanza error", msg_de('new Tienda().agregar("X", 0, 5.0)'), '"Unidades invalidas"'))
    h.append(H("agregar con precio 0 lanza error", msg_de('new Tienda().agregar("X", 1, 0.0)'), '"Precio invalido"'))
    h.append(H("agregar con ambos inválidos avisa de las unidades", msg_de('new Tienda().agregar("X", -1, -1.0)'), '"Unidades invalidas"'))
    return Arnes(h)


class MCr:
    def __init__(self, tipo, nombre, vida, extra=0):
        self.tipo, self.nombre, self.vida, self.extra = tipo, nombre, max(0, vida), extra

    def viva(self):
        return self.vida > 0

    def danio(self, d):
        if d > 0:
            self.vida = max(0, self.vida - d)

    def ataque(self):
        if self.tipo == "G":
            return self.extra
        if self.tipo == "M":
            a = self.extra * 2
            if self.extra > 0:
                self.extra -= 1
            return a
        return self.vida // 2


def duelo(a, b):
    if not a.viva() and not b.viva():
        return "Empate"
    if not a.viva():
        return b.nombre
    if not b.viva():
        return a.nombre
    for _ in range(100):
        b.danio(a.ataque())
        if not b.viva():
            return a.nombre
        a.danio(b.ataque())
        if not a.viva():
            return b.nombre
    return "Empate"


def jcr(c):
    return {"G": 'new Guerrero(%s, %d, %d)', "M": 'new Mago(%s, %d, %d)', "D": 'new Dragon(%s, %d)'}[c.tipo] % (
        (jstr(c.nombre), c.vida, c.extra) if c.tipo != "D" else (jstr(c.nombre), c.vida))


def guion_criaturas():
    h = [
        H("Criatura es una clase abstracta", "java.lang.reflect.Modifier.isAbstract(Criatura.class.getModifiers())", "true", False),
        H("Guerrero ataca con su fuerza", 'new Guerrero("G", 50, 7).ataque()', "7", False),
        'Criatura m = new Mago("M", 30, 5);',
        H("Mago: primer ataque 2 × maná = 10", "m.ataque()", "10"),
        H("Mago: el maná baja, segundo ataque 8", "m.ataque()", "8"),
        H("Mago: tercer ataque 6", "m.ataque()", "6"),
        'Criatura d = new Dragon("D", 81);',
        H("Dragón ataca con la mitad de su vida (40)", "d.ataque()", "40"),
        'd.recibirDanio(41);',
        H("recibirDanio resta vida: 40", "d.getVida()", "40"),
        H("un dragón herido ataca más débil (20)", "d.ataque()", "20"),
        'd.recibirDanio(-5);',
        H("un daño negativo se ignora", "d.getVida()", "40"),
        'd.recibirDanio(1000);',
        H("la vida nunca baja de 0", "d.getVida()", "0"),
        H("con vida 0 ya no está viva", "d.estaViva()", "false"),
        H("una criatura con vida negativa empieza en 0", 'new Guerrero("X", -9, 1).getVida()', "0"),
        H("getNombre() devuelve el nombre", 'new Dragon("Smaug", 10).getNombre()', '"Smaug"'),
    ]
    combos = [
        (MCr("G", "Conan", 100, 12), MCr("D", "Smaug", 120)),
        (MCr("M", "Merlin", 40, 6), MCr("G", "Tanque", 200, 3)),
        (MCr("G", "Ana", 10, 5), MCr("G", "Beto", 10, 5)),
        (MCr("M", "Gandalf", 50, 10), MCr("D", "Drako", 90)),
        (MCr("M", "Mini", 100, 0), MCr("M", "Maxi", 100, 0)),
        (MCr("G", "Muerto", 0, 50), MCr("G", "Vivo", 5, 1)),
        (MCr("G", "Muerto", 0, 50), MCr("D", "Otro", 0)),
        (MCr("D", "Rex", 60), MCr("G", "Escudo", 1000, 1)),
    ]
    for a, b in combos:
        ja, jb_ = jcr(a), jcr(b)
        esp = duelo(a, b)
        h.append(H("duelo %s contra %s" % (a.nombre, b.nombre), "Main.duelo(%s, %s)" % (ja, jb_), jstr(esp)))
    return Arnes(h)


class Biblio:
    def __init__(self):
        self.pres = {}

    def cuenta(self, s):
        return sum(1 for v in self.pres.values() if v == s)

    def ejecutar(self, texto):
        out = []
        for linea_ in texto.split("\n"):
            linea_ = linea_.strip()
            if not linea_:
                continue
            p = linea_.split()
            c = p[0]
            if c == "FIN":
                break
            if c == "PRESTAR":
                if len(p) != 3:
                    out.append("Error: formato")
                elif p[1] in self.pres:
                    out.append("Error: ya prestado a " + self.pres[p[1]])
                elif self.cuenta(p[2]) >= 2:
                    out.append("Error: limite de prestamos")
                else:
                    self.pres[p[1]] = p[2]
                    out.append("OK")
            elif c == "DEVOLVER":
                if len(p) != 2:
                    out.append("Error: formato")
                elif p[1] not in self.pres:
                    out.append("Error: no estaba prestado")
                else:
                    out.append("OK: devuelto por " + self.pres.pop(p[1]))
            elif c == "ESTADO":
                if len(p) != 2:
                    out.append("Error: formato")
                elif p[1] in self.pres:
                    out.append("%s: prestado a %s" % (p[1], self.pres[p[1]]))
                else:
                    out.append("%s: disponible" % p[1])
            elif c == "RESUMEN":
                socios = sorted(set(self.pres.values()))
                out += ["%s: %d" % (s, self.cuenta(s)) for s in socios] or ["Nadie tiene libros"]
            else:
                out.append("Error: comando desconocido")
        return out


def caso_d7(texto, visible=False):
    return dict(stdin=texto, asserts=[L("Biblioteca con %d órdenes" % len([x for x in texto.split("\n") if x.strip()]), Biblio().ejecutar(texto), not visible)])


def torneo(lineas):
    vals, inv = [], 0
    for ln in lineas:
        p = ln.split(",")
        try:
            if len(p) != 3:
                raise ValueError
            nom, cat, pts = p[0].strip(), p[1].strip().upper(), int(p[2].strip())
            if not nom or cat not in ("ORO", "PLATA", "BRONCE") or pts < 0:
                raise ValueError
            vals.append((nom, cat, pts))
        except ValueError:
            inv += 1
    out = ["Ranking:"]
    for i, (nom, cat, pts) in enumerate(sorted(vals, key=lambda v: (-v[2], v[0]))[:3]):
        out.append("%d. %s (%s) %d" % (i + 1, nom, cat, pts))
    for cat in ("ORO", "PLATA", "BRONCE"):
        g = [v for v in vals if v[1] == cat]
        if g:
            out.append("%s: %d competidores, %d puntos" % (cat, len(g), sum(v[2] for v in g)))
    out.append("Invalidos: %d" % inv)
    return out


def caso_d8(lineas, visible=False):
    return dict(stdin="%d\n%s\n" % (len(lineas), "\n".join(lineas)), asserts=[L("Torneo de %d líneas" % len(lineas), torneo(lineas), not visible)])


TESTS.update({
    "D1": dict(stdout=[caso_d1(3661, True), caso_d1(0), caso_d1(90), caso_d1(86400), caso_d1(59), caso_d1(100000), caso_d1(1000000)]),
    "D2": dict(stdout=[caso_d2("6", True), caso_d2("1"), caso_d2("27"), caso_d2("0"), caso_d2("-5"), caso_d2("abc"), caso_d2("2.5"),
                       caso_d2("97")]),
    "D3": dict(stdout=[caso_d3([1, 3, 5], [2, 4, 6], True), caso_d3([], [7]), caso_d3([1, 1, 2, 2], [2, 2, 3]), caso_d3([-5, 0, 5], [-5, 5, 10, 12]),
                       caso_d3([4], [4]), caso_d3(list(range(0, 2000, 3)), list(range(0, 2000, 2)))]),
    "D4": dict(stdout=[caso_d4(3, "Hola Mundo", True), caso_d4(-3, "Krod Pxqgr"), caso_d4(29, "abc xyz"), caso_d4(0, "Sin cambios, ¿ok?"),
                       caso_d4(13, ""), caso_d4(1000, "  la   zorra   veloz  salta "), caso_d4(-27, "Zebra ZEBRA zebra!")]),
    "D5": dict(requires="class Tienda con agregar(String, int, double), vender(String, int), stock(String), valorInventario(), getIngresos(), masCaro() y variedad()",
               harness=guion_tienda()),
    "D6": dict(requires="abstract class Criatura(String, int) con ataque(), recibirDanio(int), getVida(), getNombre(), estaViva(); Guerrero, Mago, Dragon; static String duelo(Criatura, Criatura) en Main",
               harness=guion_criaturas()),
    "D7": dict(stdout=[
        caso_d7("PRESTAR dune ana\nPRESTAR emma ana\nPRESTAR odisea ana\nRESUMEN\nFIN\n", True),
        caso_d7("PRESTAR dune ana\nPRESTAR dune luis\nESTADO dune\nDEVOLVER dune\nESTADO dune\nDEVOLVER dune\nFIN\n"),
        caso_d7("RESUMEN\nVOLAR\nPRESTAR solo\nDEVOLVER\nESTADO\nFIN\nPRESTAR x y\n"),
        caso_d7("PRESTAR a zoe\nPRESTAR b ana\nPRESTAR c zoe\nPRESTAR d zoe\nDEVOLVER a\nPRESTAR d zoe\nRESUMEN\n"),
        caso_d7("\n  PRESTAR   libro1    mia  \n\nESTADO libro1\nDEVOLVER libro1\nRESUMEN\n"),
        caso_d7("prestar x y\nESTADO x\nFIN\n"),
    ]),
    "D8": dict(stdout=[
        caso_d8(["Ana,ORO,95", "Luis,PLATA,80", "Marta,BRONCE,60", "Zoe,ORO,95", "Beto,oro,70"], True),
        caso_d8(["Solo,BRONCE,10"]),
        caso_d8(["x,ORO", "y,ORO,abc", ",ORO,5", "z,COBRE,7", "w,ORO,-3", "ok,PLATA,9", "a,b,c,d"]),
        caso_d8([" Ana , plata , 50 ", "Bob,PLATA,50", "Cid,Plata,50", "Dan,PLATA,50"]),
        caso_d8(["", "???"]),
        caso_d8(["Uno,ORO,1", "Dos,PLATA,2", "Tres,BRONCE,3", "Cuatro,BRONCE,4", "Cinco,BRONCE,5", "Seis,ORO,6"]),
    ]),
})
