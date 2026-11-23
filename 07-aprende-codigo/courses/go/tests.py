# -*- coding: utf-8 -*-
"""Pruebas automáticas de cada misión de Go.

Cada entrada de TESTS[id] puede tener:
  stdout   : casos {stdin, asserts:[(etiqueta, tipo, argumento)]} que ejecutan el programa con esa entrada.
             tipos: regex | lines | min_lines | digit_lines
  harness  : lista de comprobaciones (etiqueta, expresión Go, valor esperado en Go) o textos con una instrucción de
             preparación (por ejemplo '__c := &Cuenta{Titular: "Ana", Saldo: 100}'). Se generan en un archivo
             aprende_test.go (mismo paquete, func TestAprende) que corre `go test`; cada expresión se evalúa dentro de
             un recover() y se compara con tolerancia 1e-6 en números y reflect.DeepEqual en lo demás.
             Si la expresión devuelve varios valores, envuélvela: func() interface{} { a, b := f(); return []interface{}{a, b} }()
             El archivo de pruebas ya importa errors, fmt, reflect, strings, testing y time.
  requires : lo que debe definir el código; se muestra si falta.
  strict   : si es True, las "revisiones de estructura" también bloquean la aprobación.
"""


def par(llamada):
    """Expresión Go: [resultado, ¿error == nil?] de una llamada que devuelve (valor, error)."""
    return "func() interface{} { __v, __e := %s; return []interface{}{__v, __e == nil} }()" % llamada


def hay_error(llamada):
    """Expresión Go: true si la llamada (valor, error) devolvió un error."""
    return "func() interface{} { _, __e := %s; return __e != nil }()" % llamada


def esperado(lista):
    return "[]interface{}{%s}" % ", ".join(lista)


def http(metodo, ruta, cuerpo, codigo, texto):
    etiqueta = "%s %s → %d" % (metodo, ruta, codigo)
    llamada = 'func() interface{} { __c, __b := Manejar(%s, %s, %s); return []interface{}{__c, __b} }()' % (
        '"%s"' % metodo, '"%s"' % ruta, "`%s`" % cuerpo)
    return (etiqueta, llamada, "[]interface{}{%d, `%s`}" % (codigo, texto))


NO_JSON = '{"error":"json inválido"}'
NO_MET = '{"error":"método no permitido"}'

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


def caso_notas(notas):
    prom = sum(notas) / len(notas)
    esperado = ["Mínimo: %d" % min(notas), "Máximo: %d" % max(notas), "Promedio: %.2f" % prom,
                "Por encima del promedio: %d" % sum(1 for x in notas if x > prom)]
    return dict(stdin="%d\n%s\n" % (len(notas), "\n".join(str(x) for x in notas)),
                asserts=[("Notas %s" % notas, "lines", esperado)])


TESTS = {
    "1.1": dict(
        strict=True,
        requires="func presentar(nombre string, edad int) string",
        harness=[
            ("presentar(\"Ana\", 25) es \"Ana tiene 25 años\"", 'presentar("Ana", 25)', '"Ana tiene 25 años"'),
            ('presentar("Luis", 31)', 'presentar("Luis", 31)', '"Luis tiene 31 años"'),
            ('Edad cero: presentar("Bebé", 0)', 'presentar("Bebé", 0)', '"Bebé tiene 0 años"'),
            ('Con tilde: presentar("Zoë", 101)', 'presentar("Zoë", 101)', '"Zoë tiene 101 años"'),
            ('Nombre vacío: presentar("", 7)', 'presentar("", 7)', '" tiene 7 años"'),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 3 líneas", "min_lines", 3),
                                        ("Cada línea termina en «años»", "regex", r"(?s)años.*años.*años")])],
    ),
    "1.2": dict(
        strict=True,
        requires="func subtotal(precio float64, cantidad int) float64, func iva(...) float64 y func total(...) float64",
        harness=[
            ("subtotal(12.5, 4) es 50", "subtotal(12.5, 4)", "50.0"),
            ("iva(12.5, 4) es 7.5", "iva(12.5, 4)", "7.5"),
            ("total(12.5, 4) es 57.5", "total(12.5, 4)", "57.5"),
            ("total(10, 1) es 11.5", "total(10, 1)", "11.5"),
            ("Cantidad cero: total(8, 0) es 0", "total(8, 0)", "0.0"),
            ("Decimales: subtotal(0.99, 3) es 2.97", "subtotal(0.99, 3)", "2.97"),
            ("iva(100, 2) es 30", "iva(100, 2)", "30.0"),
            ("total(2.5, 7) es 20.125", "total(2.5, 7)", "20.125"),
        ],
        stdout=[dict(stdin="", asserts=[
            ("Imprime al menos 3 líneas", "min_lines", 3),
            ("Al menos 3 líneas con números (subtotal, IVA y total)", "digit_lines", 3),
        ])],
    ),
    "1.3": dict(
        stdout=[
            dict(stdin="100\n", asserts=[("100 °C → 212 °F", "regex", r"(?<![\d.])212(\.0+)?(?![\d])")]),
            dict(stdin="0\n", asserts=[("0 °C → 32 °F", "regex", r"(?<![\d.-])32(\.0+)?(?![\d])")]),
            dict(stdin="-40\n", asserts=[("-40 °C → -40 °F", "regex", r"-40(\.0+)?\s*°?\s*F")]),
            dict(stdin="37.5\n", asserts=[("Decimales: 37.5 °C → 99.5 °F", "regex", r"(?<![\d.])99\.5(?!\d)")]),
            dict(stdin="  21.5  \n", asserts=[("Con espacios alrededor: 21.5 °C → 70.7 °F", "regex", r"(?<![\d.])70\.7(?!\d)")]),
            dict(stdin="-273.15\n", asserts=[("Cero absoluto: -273.15 °C → -459.67 °F", "regex", r"-459\.[67]\d*")]),
            dict(stdin="abc\n", asserts=[("Texto no numérico: avisa sin inventar un número", "regex", r"\A\D*\S\D*\Z")]),
            dict(stdin="", asserts=[("Sin entrada termina sin romperse", "min_lines", 0)]),
        ],
    ),
    "2.1": dict(
        requires="func esBisiesto(anio int) bool y func diasDelMes(mes, anio int) int",
        harness=[("esBisiesto(%d) es %s" % (a, str(r).lower()), "esBisiesto(%d)" % a, str(r).lower())
                 for a, r in [(1900, False), (2000, True), (2024, True), (2023, False), (2100, False), (1600, True)]] + [
            ("diasDelMes(2, 2024) es 29", "diasDelMes(2, 2024)", "29"),
            ("diasDelMes(2, 1900) es 28", "diasDelMes(2, 1900)", "28"),
            ("diasDelMes(2, 2000) es 29", "diasDelMes(2, 2000)", "29"),
            ("diasDelMes(4, 2023) es 30", "diasDelMes(4, 2023)", "30"),
            ("diasDelMes(1, 2023) es 31", "diasDelMes(1, 2023)", "31"),
            ("diasDelMes(9, 2023) es 30", "diasDelMes(9, 2023)", "30"),
            ("diasDelMes(12, 2023) es 31", "diasDelMes(12, 2023)", "31"),
            ("Mes 13 no existe: da 0", "diasDelMes(13, 2023)", "0"),
            ("Mes 0 no existe: da 0", "diasDelMes(0, 2023)", "0"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 5 líneas", "min_lines", 5)])],
    ),
    "2.2": dict(
        strict=True,
        stdout=[
            dict(stdin="15\n", asserts=[("n = 15: salida exacta", "lines", fizz(15))]),
            dict(stdin="1\n", asserts=[("n = 1", "lines", fizz(1))]),
            dict(stdin="0\n", asserts=[("n = 0: solo el marcador", "lines", fizz(0))]),
            dict(stdin="30\n", asserts=[("n = 30", "lines", fizz(30))]),
            dict(stdin="100\n", asserts=[("n = 100", "lines", fizz(100))]),
            dict(stdin="-7\n", asserts=[("n negativo: solo el marcador", "lines", fizz(0))]),
            dict(stdin="hola\n", asserts=[("Texto no numérico: solo el marcador", "lines", fizz(0))]),
            dict(stdin="", asserts=[("Sin entrada: solo el marcador", "lines", fizz(0))]),
        ],
    ),
    "3.1": dict(
        strict=True,
        stdout=[
            caso_notas([2, 12, 6, 6, 5, 8, 7, 6]),
            caso_notas([10]),
            caso_notas([5, 5, 5]),
            caso_notas([-3, 4, 0, 4, 9, -8]),
            caso_notas([1, 2, 3, 4, 100, 50, 7, 7, 7, 8]),
            dict(stdin="0\n", asserts=[("n = 0: Sin notas", "lines", ["Sin notas"])]),
            dict(stdin="", asserts=[("Sin entrada: Sin notas", "lines", ["Sin notas"])]),
            dict(stdin="3\nx\n4\n6\n", asserts=[("Ignora líneas que no son números", "lines",
                                                  ["Mínimo: 4", "Máximo: 6", "Promedio: 5.00", "Por encima del promedio: 1"])]),
        ],
    ),
    "3.2": dict(
        requires="func contarPalabras(texto string) map[string]int",
        harness=[
            ('contarPalabras("a b a") da a:2 y b:1', 'contarPalabras("a b a")', 'map[string]int{"a": 2, "b": 1}'),
            ('Ignora mayúsculas: "Go go GO" da go:3', 'contarPalabras("Go go GO")', 'map[string]int{"go": 3}'),
            ('Varios espacios: " x   y x "', 'contarPalabras(" x   y x ")', 'map[string]int{"x": 2, "y": 1}'),
            ("Texto vacío da un map vacío", 'len(contarPalabras(""))', "0"),
        ],
    ),
    "4.1": dict(
        requires="func dividir(a, b float64) (float64, error) y func raizEntera(n int) (int, error)",
        harness=[
            ("dividir(10, 4) da 2.5 sin error", par("dividir(10, 4)"), esperado(["2.5", "true"])),
            ("dividir(-9, 3) da -3 sin error", par("dividir(-9, 3)"), esperado(["-3.0", "true"])),
            ("dividir(1, 0) devuelve un error", hay_error("dividir(1, 0)"), "true"),
            ("raizEntera(50) da 7 sin error", par("raizEntera(50)"), esperado(["7", "true"])),
            ("raizEntera(0) da 0 sin error", par("raizEntera(0)"), esperado(["0", "true"])),
            ("raizEntera(-4) devuelve un error", hay_error("raizEntera(-4)"), "true"),
        ],
    ),
    "4.2": dict(
        requires="func sumaCSV(texto string) (int, error) y func invertir(s string) string",
        harness=[
            ('sumaCSV("1, 2, 3") da 6', par('sumaCSV("1, 2, 3")'), esperado(["6", "true"])),
            ('sumaCSV("10,-4") da 6', par('sumaCSV("10,-4")'), esperado(["6", "true"])),
            ('sumaCSV("7") da 7', par('sumaCSV("7")'), esperado(["7", "true"])),
            ('sumaCSV("4,x,5") devuelve un error', hay_error('sumaCSV("4,x,5")'), "true"),
            ('invertir("Go") es "oG"', 'invertir("Go")', '"oG"'),
            ('invertir("canción") es "nóicnac"', 'invertir("canción")', '"nóicnac"'),
            ('invertir("") es ""', 'invertir("")', '""'),
        ],
    ),
    "5.1": dict(
        requires="type Rectangulo struct { Ancho, Alto float64 } con métodos Area(), Perimetro() y EsCuadrado() (receptor por valor)",
        harness=[
            ("Area de 3 × 4 es 12", "Rectangulo{Ancho: 3, Alto: 4}.Area()", "12.0"),
            ("Area de 2.5 × 2 es 5", "Rectangulo{Ancho: 2.5, Alto: 2}.Area()", "5.0"),
            ("Perimetro de 3 × 4 es 14", "Rectangulo{Ancho: 3, Alto: 4}.Perimetro()", "14.0"),
            ("3 × 4 no es cuadrado", "Rectangulo{Ancho: 3, Alto: 4}.EsCuadrado()", "false"),
            ("5 × 5 es cuadrado", "Rectangulo{Ancho: 5, Alto: 5}.EsCuadrado()", "true"),
        ],
    ),
    "5.2": dict(
        requires="type Cuenta struct { Titular string; Saldo float64 }, métodos Depositar y Retirar con receptor puntero, y func duplicar(n *int)",
        harness=[
            '__c := &Cuenta{Titular: "Ana", Saldo: 100}',
            ("Titular es Ana", "__c.Titular", '"Ana"'),
            ("Depositar(50) deja el saldo en 150", "func() interface{} { __c.Depositar(50); return __c.Saldo }()", "150.0"),
            ("Retirar(500) devuelve false", "__c.Retirar(500)", "false"),
            ("Retirar(500) no cambia el saldo", "__c.Saldo", "150.0"),
            ("Retirar(30) devuelve true", "__c.Retirar(30)", "true"),
            ("Después de retirar 30 quedan 120", "__c.Saldo", "120.0"),
            ("duplicar(&n) con n = 4 deja 8", "func() interface{} { n := 4; duplicar(&n); return n }()", "8"),
            ("duplicar dos veces deja 20 con n = 5", "func() interface{} { n := 5; duplicar(&n); duplicar(&n); return n }()", "20"),
        ],
    ),
    "6.1": dict(
        requires="interface Figura con Area() float64; types Circulo{Radio} y Cuadrado{Lado} (receptor por valor); func SumaAreas(figuras []Figura) float64",
        harness=[
            ("Area de Cuadrado de lado 3 es 9", "Cuadrado{Lado: 3}.Area()", "9.0"),
            ("Area de Circulo de radio 1 es π", "Circulo{Radio: 1}.Area()", "3.141592653589793"),
            ("Area de Circulo de radio 2 es 4π", "Circulo{Radio: 2}.Area()", "12.566370614359172"),
            ("SumaAreas de dos cuadrados (2 y 3) es 13", "SumaAreas([]Figura{Cuadrado{Lado: 2}, Cuadrado{Lado: 3}})", "13.0"),
            ("SumaAreas mezcla círculo y cuadrado", "SumaAreas([]Figura{Circulo{Radio: 1}, Cuadrado{Lado: 2}})", "7.141592653589793"),
            ("SumaAreas de una lista vacía es 0", "SumaAreas([]Figura{})", "0.0"),
        ],
    ),
    "6.2": dict(
        requires="var ErrSaldoInsuficiente y ErrMontoInvalido (errors.New) y func retirar(saldo, monto float64) (float64, error)",
        harness=[
            ("retirar(100, 30) deja 70 sin error", par("retirar(100, 30)"), esperado(["70.0", "true"])),
            ("retirar(100, 500) devuelve un error", hay_error("retirar(100, 500)"), "true"),
            ("Ese error es ErrSaldoInsuficiente (errors.Is)",
             "func() interface{} { _, __e := retirar(100, 500); return errors.Is(__e, ErrSaldoInsuficiente) }()", "true"),
            ("retirar(100, -5) es ErrMontoInvalido (errors.Is)",
             "func() interface{} { _, __e := retirar(100, -5); return errors.Is(__e, ErrMontoInvalido) }()", "true"),
            ("El monto inválido no es ErrSaldoInsuficiente",
             "func() interface{} { _, __e := retirar(100, 0); return errors.Is(__e, ErrSaldoInsuficiente) }()", "false"),
            ("El error está envuelto con %w (errors.Unwrap no es nil)",
             "func() interface{} { _, __e := retirar(100, 500); return errors.Unwrap(__e) != nil }()", "true"),
        ],
    ),
    "7.1": dict(
        requires="func sumarEnParalelo(trozos [][]int) []int y func cuadradosCanal(n int) []int",
        harness=[
            ("sumarEnParalelo de tres trozos", "sumarEnParalelo([][]int{{1, 2, 3}, {4, 5}, {}})", "[]int{6, 9, 0}"),
            ("sumarEnParalelo conserva el orden", "sumarEnParalelo([][]int{{10}, {1, 1}, {100, 200}, {-5, 5}})", "[]int{10, 2, 300, 0}"),
            ("sumarEnParalelo con 50 trozos",
             "func() interface{} { __t := make([][]int, 50); for i := range __t { __t[i] = []int{i, 1} }; __r := sumarEnParalelo(__t); return __r[0] + __r[25] + __r[49] }()",
             "77"),
            ("cuadradosCanal(5)", "cuadradosCanal(5)", "[]int{1, 4, 9, 16, 25}"),
            ("cuadradosCanal(0) está vacío", "len(cuadradosCanal(0))", "0"),
        ],
    ),
    "7.2": dict(
        requires="type Producto struct { Nombre string; Precio float64; Stock int } con etiquetas json, func aJSON(p Producto) (string, error) y func deJSON(texto string) (Producto, error)",
        harness=[
            ("aJSON da el JSON esperado",
             'func() interface{} { __s, _ := aJSON(Producto{Nombre: "Té", Precio: 2.5, Stock: 10}); return __s }()',
             '`{"nombre":"Té","precio":2.5,"stock":10}`'),
            ("aJSON sin error", hay_error('aJSON(Producto{Nombre: "x"})'), "false"),
            ("deJSON lee el nombre", 'func() interface{} { __p, _ := deJSON(`{"nombre":"Mouse","precio":12.5,"stock":3}`); return __p.Nombre }()', '"Mouse"'),
            ("deJSON lee el precio", 'func() interface{} { __p, _ := deJSON(`{"nombre":"Mouse","precio":12.5,"stock":3}`); return __p.Precio }()', "12.5"),
            ("deJSON lee el stock", 'func() interface{} { __p, _ := deJSON(`{"nombre":"Mouse","precio":12.5,"stock":3}`); return __p.Stock }()', "3"),
            ("deJSON con JSON roto devuelve un error", hay_error("deJSON(`{nombre:`)"), "true"),
        ],
    ),
    "8.1": dict(
        requires="func Manejar(metodo, ruta, cuerpo string) (int, string)",
        harness=[
            http("GET", "/saludo", "", 200, '{"mensaje":"hola"}'),
            http("GET", "/productos", "", 200, '[{"id":1,"nombre":"Teclado"},{"id":2,"nombre":"Mouse"}]'),
            http("POST", "/productos", '{"nombre":"Cable"}', 201, '{"id":3,"nombre":"Cable"}'),
            http("POST", "/productos", "esto no es json", 400, NO_JSON),
            http("POST", "/productos", '{"nombre":""}', 422, '{"error":"nombre requerido"}'),
            http("DELETE", "/productos", "", 405, NO_MET),
            http("POST", "/saludo", "", 405, NO_MET),
            http("GET", "/nada", "", 404, '{"error":"no encontrado"}'),
        ],
    ),
    "8.2": dict(
        requires="func Filtrar[T any](xs []T, f func(T) bool) []T, func Mapear[T, U any](xs []T, f func(T) U) []U y func Maximo[T cmp.Ordered](xs []T) T",
        harness=[
            ("Filtrar los pares de [1 2 3 4]", "Filtrar([]int{1, 2, 3, 4}, func(n int) bool { return n%2 == 0 })", "[]int{2, 4}"),
            ("Filtrar textos largos", 'Filtrar([]string{"a", "abc", "ab", "abcd"}, func(s string) bool { return len(s) > 2 })', '[]string{"abc", "abcd"}'),
            ("Filtrar sin coincidencias queda vacío", "len(Filtrar([]int{1, 3}, func(n int) bool { return n > 5 }))", "0"),
            ("Mapear números a repeticiones", 'Mapear([]int{1, 2, 3}, func(n int) string { return strings.Repeat("x", n) })', '[]string{"x", "xx", "xxx"}'),
            ("Mapear al doble", "Mapear([]int{1, 2, 3}, func(n int) int { return n * 2 })", "[]int{2, 4, 6}"),
            ("Maximo de enteros", "Maximo([]int{3, 9, 2})", "9"),
            ("Maximo de decimales", "Maximo([]float64{1.5, 9.25, 3})", "9.25"),
            ("Maximo de textos", 'Maximo([]string{"pera", "uva", "kiwi"})', '"uva"'),
        ],
    ),
    "8.3": dict(
        requires="type Tarea struct { ID int; Titulo string; Hecha bool }, type Almacen, func NuevoAlmacen() *Almacen y los métodos Agregar, Completar, Pendientes y ExportarJSON",
        harness=[
            "__a := NuevoAlmacen()",
            ("Agregar devuelve la tarea 1", 'func() interface{} { __t, _ := __a.Agregar("Estudiar Go"); return __t }()',
             'Tarea{ID: 1, Titulo: "Estudiar Go", Hecha: false}'),
            ("Agregar la segunda tarea da el id 2", 'func() interface{} { __t, _ := __a.Agregar("Hacer un backend"); return __t.ID }()', "2"),
            ("Agregar la tercera tarea da el id 3", 'func() interface{} { __t, _ := __a.Agregar("Publicar"); return __t.ID }()', "3"),
            ("Un título vacío devuelve un error", 'func() interface{} { _, __e := __a.Agregar("   "); return __e != nil }()', "true"),
            ("Un título vacío no consume un id", 'func() interface{} { __t, _ := __a.Agregar("Extra"); return __t.ID }()', "4"),
            ("Completar(2) no da error", "__a.Completar(2) == nil", "true"),
            ("Completar(99) da error", "__a.Completar(99) != nil", "true"),
            ("Pendientes quedan 3 (ids 1, 3 y 4)",
             "func() interface{} { __r := []int{}; for _, __t := range __a.Pendientes() { __r = append(__r, __t.ID) }; return __r }()",
             "[]int{1, 3, 4}"),
            ("ExportarJSON de una lista nueva es []",
             "func() interface{} { __s, _ := NuevoAlmacen().ExportarJSON(); return __s }()", '"[]"'),
            ("ExportarJSON con una tarea",
             'func() interface{} { __b := NuevoAlmacen(); __b.Agregar("Uno"); __b.Completar(1); __s, _ := __b.ExportarJSON(); return __s }()',
             '`[{"id":1,"titulo":"Uno","hecha":true}]`'),
        ],
    ),
}


# ---------------------------------------------------------------- pruebas ocultas adicionales (casos borde)
LOCK = "\U0001F512 "


def _h(label, expr, esperado):
    return (label, expr, esperado)


MAS = {
    "3.2": [
        _h('Ñ y tabuladores: "Ñu ñu\\tÑU" da ñu:3', 'contarPalabras("Ñu ñu\\tÑU")', 'map[string]int{"ñu": 3}'),
        _h('Saltos de línea separan palabras', 'contarPalabras("a\\nb\\na")', 'map[string]int{"a": 2, "b": 1}'),
        _h('Cuatro palabras, tres distintas', 'len(contarPalabras("uno dos tres uno"))', "3"),
    ],
    "4.1": [
        _h("dividir(0, 5) da 0 sin error", par("dividir(0, 5)"), esperado(["0.0", "true"])),
        _h("raizEntera(99) da 9 sin error", par("raizEntera(99)"), esperado(["9", "true"])),
        _h("raizEntera(100) da 10 sin error", par("raizEntera(100)"), esperado(["10", "true"])),
        _h("raizEntera(1) da 1 sin error", par("raizEntera(1)"), esperado(["1", "true"])),
    ],
    "4.2": [
        _h('sumaCSV("") devuelve un error', hay_error('sumaCSV("")'), "true"),
        _h('sumaCSV(" 5 ,  6 ,-1") da 10', par('sumaCSV(" 5 ,  6 ,-1")'), esperado(["10", "true"])),
        _h('sumaCSV("1,,2") devuelve un error', hay_error('sumaCSV("1,,2")'), "true"),
        _h('invertir("ab c") es "c ba"', 'invertir("ab c")', '"c ba"'),
        _h('invertir("añb") es "bña"', 'invertir("añb")', '"bña"'),
    ],
    "5.1": [
        _h("Area de 0.5 × 0.5 es 0.25", "Rectangulo{Ancho: 0.5, Alto: 0.5}.Area()", "0.25"),
        _h("Perimetro de 2.5 × 2 es 9", "Rectangulo{Ancho: 2.5, Alto: 2}.Perimetro()", "9.0"),
        _h("0.5 × 0.5 es cuadrado", "Rectangulo{Ancho: 0.5, Alto: 0.5}.EsCuadrado()", "true"),
        _h("Area de 0 × 9 es 0", "Rectangulo{Ancho: 0, Alto: 9}.Area()", "0.0"),
    ],
    "5.2": [
        _h("duplicar(&n) con n = 0 deja 0", "func() interface{} { n := 0; duplicar(&n); return n }()", "0"),
        _h("duplicar(&n) con n = -3 deja -6", "func() interface{} { n := -3; duplicar(&n); return n }()", "-6"),
        _h("Retirar(120) con saldo exacto devuelve true",
           "func() interface{} { c := &Cuenta{Saldo: 120}; return c.Retirar(120) }()", "true"),
        _h("Después de vaciar la cuenta el saldo es 0",
           "func() interface{} { c := &Cuenta{Saldo: 120}; c.Retirar(120); return c.Saldo }()", "0.0"),
    ],
    "6.1": [
        _h("Area de Cuadrado de lado 0.5 es 0.25", "Cuadrado{Lado: 0.5}.Area()", "0.25"),
        _h("SumaAreas con tres figuras",
           "SumaAreas([]Figura{Cuadrado{Lado: 1}, Cuadrado{Lado: 2}, Cuadrado{Lado: 3}})", "14.0"),
        _h("Un Circulo y un Cuadrado cumplen Figura",
           "func() interface{} { var a, b Figura = Circulo{Radio: 1}, Cuadrado{Lado: 1}; return a.Area() > b.Area() }()", "true"),
    ],
    "6.2": [
        _h("retirar(100, 100) deja 0 sin error", par("retirar(100, 100)"), esperado(["0.0", "true"])),
        _h("retirar(0, 5) es ErrSaldoInsuficiente",
           "func() interface{} { _, __e := retirar(0, 5); return errors.Is(__e, ErrSaldoInsuficiente) }()", "true"),
        _h("retirar(50, -1) no es ErrSaldoInsuficiente",
           "func() interface{} { _, __e := retirar(50, -1); return errors.Is(__e, ErrSaldoInsuficiente) }()", "false"),
        _h("El error de monto inválido también está envuelto",
           "func() interface{} { _, __e := retirar(50, 0); return errors.Unwrap(__e) != nil }()", "true"),
    ],
    "7.1": [
        _h("sumarEnParalelo de nada da un slice vacío", "len(sumarEnParalelo([][]int{}))", "0"),
        _h("cuadradosCanal(1)", "cuadradosCanal(1)", "[]int{1}"),
        _h("cuadradosCanal(12) suma 650",
           "func() interface{} { s := 0; for _, v := range cuadradosCanal(12) { s += v }; return s }()", "650"),
        _h("Trozos con negativos", "sumarEnParalelo([][]int{{-1, -2}, {3}, {0, 0, 0}})", "[]int{-3, 3, 0}"),
    ],
    "7.2": [
        _h("aJSON con valores cero",
           'func() interface{} { __s, _ := aJSON(Producto{}); return __s }()', '`{"nombre":"","precio":0,"stock":0}`'),
        _h("deJSON ignora campos desconocidos",
           'func() interface{} { __p, __e := deJSON(`{"nombre":"A","precio":1,"stock":2,"extra":true}`); return []interface{}{__p.Nombre, __e == nil} }()',
           '[]interface{}{"A", true}'),
        _h("deJSON de un objeto vacío da el valor cero",
           'func() interface{} { __p, __e := deJSON(`{}`); return []interface{}{__p.Stock, __e == nil} }()',
           '[]interface{}{0, true}'),
        _h("Ida y vuelta conserva el producto",
           'func() interface{} { __s, _ := aJSON(Producto{Nombre: "Té", Precio: 2.5, Stock: 10}); __p, _ := deJSON(__s); return __p }()',
           'Producto{Nombre: "Té", Precio: 2.5, Stock: 10}'),
    ],
    "8.1": [
        http("PUT", "/saludo", "", 405, NO_MET),
        http("GET", "/", "", 404, '{"error":"no encontrado"}'),
        http("POST", "/nada", "{}", 404, '{"error":"no encontrado"}'),
        http("POST", "/productos", '{"nombre":"Lápiz","extra":1}', 201, '{"id":3,"nombre":"Lápiz"}'),
        http("POST", "/productos", "{}", 422, '{"error":"nombre requerido"}'),
    ],
    "8.2": [
        _h("Filtrar una lista vacía", "len(Filtrar([]string{}, func(s string) bool { return true }))", "0"),
        _h("Mapear una lista vacía", "len(Mapear([]int{}, func(n int) int { return n }))", "0"),
        _h("Maximo de un solo elemento", "Maximo([]int{-7})", "-7"),
        _h("Maximo con negativos", "Maximo([]int{-9, -3, -5})", "-3"),
        _h("Mapear cambia de tipo (len)", 'Mapear([]string{"a", "bcd", ""}, func(s string) int { return len(s) })', "[]int{1, 3, 0}"),
    ],
    "8.3": [
        _h("Pendientes de un almacén nuevo está vacío", "len(NuevoAlmacen().Pendientes())", "0"),
        _h("Completar en un almacén vacío da error", "NuevoAlmacen().Completar(1) != nil", "true"),
        _h("Cada almacén lleva sus propios ids",
           'func() interface{} { __x := NuevoAlmacen(); __x.Agregar("a"); __y := NuevoAlmacen(); __t, _ := __y.Agregar("b"); return __t.ID }()', "1"),
    ],
}

for _id, _extra in MAS.items():
    TESTS[_id]["harness"] = list(TESTS[_id]["harness"]) + _extra


def _ocultar(t, visibles=2):
    """Las primeras pruebas quedan a la vista (explican el formato); el resto son ocultas (🔒)."""
    n = 0
    hs = []
    for h in t.get("harness", []):
        if isinstance(h, str):
            hs.append(h)
            continue
        if n >= visibles and not h[0].startswith(LOCK):
            h = (LOCK + h[0],) + tuple(h[1:])
        hs.append(h)
        n += 1
    if "harness" in t:
        t["harness"] = hs
    n = 0
    for case in t.get("stdout", []):
        nuevos = []
        for a in case["asserts"]:
            if n >= visibles and not a[0].startswith(LOCK):
                a = (LOCK + a[0],) + tuple(a[1:])
            nuevos.append(a)
            n += 1
        case["asserts"] = nuevos


for _t in TESTS.values():
    _ocultar(_t)


# ------------------------------------------------------------------ desafíos de la semana (D1-D8)
def cuenta_regresiva(s):
    return ["%d d %d h %d m %d s" % (s // 86400, s % 86400 // 3600, s % 3600 // 60, s % 60),
            "Minutos totales: %.2f" % (s / 60)]


def collatz(n):
    x, pasos, maximo, pares = n, 0, n, 0
    while x != 1:
        if x % 2 == 0:
            pares += 1
            x //= 2
        else:
            x = 3 * x + 1
        pasos += 1
        maximo = max(maximo, x)
    return ["Pasos: %d" % pasos, "Máximo: %d" % maximo, "Pares: %d" % pares]


def sp(expr, esperado):
    """Prueba cuyo resultado se compara como texto (fmt.Sprint)."""
    return ("%s → %s" % (expr, esperado), "fmt.Sprint(%s)" % expr, '"%s"' % esperado)


def comparar(label, expr, esperado):
    return (label, expr, esperado)


def desc(llamada, ok_expr):
    return "func() interface{} { __v, __e := %s; return %s }()" % (llamada, ok_expr)


def es_error(llamada, centinela):
    return "func() interface{} { _, __e := %s; return errors.Is(__e, %s) }()" % (llamada, centinela)


def rep_json(entrada, salida):
    return ("reporte de %s" % entrada[:60], "func() interface{} { __s, __e := reporte(`%s`); return []interface{}{__s, __e == nil} }()" % entrada,
            "[]interface{}{`%s`, true}" % salida)


DTESTS = {
    "D1": dict(stdout=[
        dict(stdin="3661\n", asserts=[("3661 s", "lines", cuenta_regresiva(3661))]),
        dict(stdin="90\n", asserts=[("90 s", "lines", cuenta_regresiva(90))]),
        dict(stdin="0\n", asserts=[("0 s", "lines", cuenta_regresiva(0))]),
        dict(stdin="59\n", asserts=[("59 s", "lines", cuenta_regresiva(59))]),
        dict(stdin="86400\n", asserts=[("Un día exacto", "lines", cuenta_regresiva(86400))]),
        dict(stdin="1000000\n", asserts=[("Un millón de segundos", "lines", cuenta_regresiva(1000000))]),
        dict(stdin="  7325  \n", asserts=[("Con espacios alrededor", "lines", cuenta_regresiva(7325))]),
        dict(stdin="-5\n", asserts=[("Negativo es inválido", "lines", ["Inválido"])]),
        dict(stdin="abc\n", asserts=[("Texto es inválido", "lines", ["Inválido"])]),
        dict(stdin="", asserts=[("Sin entrada es inválido", "lines", ["Inválido"])]),
    ]),
    "D2": dict(stdout=[
        dict(stdin="6\n", asserts=[("n = 6", "lines", collatz(6))]),
        dict(stdin="1\n", asserts=[("n = 1", "lines", collatz(1))]),
        dict(stdin="27\n", asserts=[("n = 27 (111 pasos)", "lines", collatz(27))]),
        dict(stdin="97\n", asserts=[("n = 97", "lines", collatz(97))]),
        dict(stdin="16\n", asserts=[("Potencia de 2", "lines", collatz(16))]),
        dict(stdin="7\n", asserts=[("n = 7", "lines", collatz(7))]),
        dict(stdin="871\n", asserts=[("n = 871", "lines", collatz(871))]),
        dict(stdin="0\n", asserts=[("Cero es inválido", "lines", ["Inválido"])]),
        dict(stdin="-3\n", asserts=[("Negativo es inválido", "lines", ["Inválido"])]),
        dict(stdin="2.5\n", asserts=[("Decimal es inválido", "lines", ["Inválido"])]),
        dict(stdin="", asserts=[("Sin entrada es inválido", "lines", ["Inválido"])]),
    ]),
    "D3": dict(
        requires="func fusionar(a, b []int) []int, func rotar(xs []int, k int) []int y func repetidos(xs []int) []int",
        harness=[
            sp("fusionar([]int{1, 3, 5}, []int{2, 4, 6})", "[1 2 3 4 5 6]"),
            sp("rotar([]int{1, 2, 3, 4, 5}, 2)", "[4 5 1 2 3]"),
            sp("repetidos([]int{4, 1, 4, 2, 1, 4})", "[4 1]"),
            sp("fusionar([]int{}, []int{7})", "[7]"),
            sp("fusionar([]int{}, []int{})", "[]"),
            sp("fusionar([]int{1, 1, 2}, []int{1, 3})", "[1 1 1 2 3]"),
            sp("fusionar([]int{-5, 0}, []int{-3, -3, 9})", "[-5 -3 -3 0 9]"),
            sp("fusionar([]int{10, 20}, []int{1, 2, 3})", "[1 2 3 10 20]"),
            sp("rotar([]int{1, 2, 3, 4, 5}, -1)", "[2 3 4 5 1]"),
            sp("rotar([]int{1, 2, 3, 4, 5}, 7)", "[4 5 1 2 3]"),
            sp("rotar([]int{1, 2, 3, 4, 5}, 0)", "[1 2 3 4 5]"),
            sp("rotar([]int{1, 2, 3}, -12)", "[1 2 3]"),
            sp("rotar([]int{}, 3)", "[]"),
            sp("rotar([]int{9}, 100)", "[9]"),
            sp("repetidos([]int{1, 2, 3})", "[]"),
            sp("repetidos([]int{})", "[]"),
            sp("repetidos([]int{-1, -1, 0, 0, 0, 5})", "[-1 0]"),
            comparar("rotar no modifica su entrada", "func() interface{} { a := []int{3, 1, 2}; rotar(a, 1); return fmt.Sprint(a) }()", '"[3 1 2]"'),
            comparar("fusionar no modifica sus entradas",
                     "func() interface{} { a := make([]int, 2, 10); a[0], a[1] = 1, 2; b := []int{3, 4}; fusionar(a, b); return fmt.Sprint(a, b, a[:3]) }()",
                     '"[1 2] [3 4] [1 2 0]"'),
            comparar("repetidos no modifica su entrada", "func() interface{} { a := []int{2, 2, 1}; repetidos(a); return fmt.Sprint(a) }()", '"[2 2 1]"'),
        ]),
    "D4": dict(
        requires="func rpn(expr string) (int, error) y func esPalindromo(s string) bool",
        harness=[
            ('rpn("3 4 +") da 7', par('rpn("3 4 +")'), esperado(["7", "true"])),
            ('rpn("5 1 2 + 4 * + 3 -") da 14', par('rpn("5 1 2 + 4 * + 3 -")'), esperado(["14", "true"])),
            ('rpn("2 3 -") da -1', par('rpn("2 3 -")'), esperado(["-1", "true"])),
            ('rpn("7 2 /") da 3', par('rpn("7 2 /")'), esperado(["3", "true"])),
            ('rpn("-7 2 /") da -3', par('rpn("-7 2 /")'), esperado(["-3", "true"])),
            ('rpn("10") da 10', par('rpn("10")'), esperado(["10", "true"])),
            ('rpn("-4 -5 *") da 20', par('rpn("-4 -5 *")'), esperado(["20", "true"])),
            ('rpn("  8   2 /  ") da 4', par('rpn("  8   2 /  ")'), esperado(["4", "true"])),
            ('rpn("2 3 4 * +") da 14', par('rpn("2 3 4 * +")'), esperado(["14", "true"])),
            ('rpn("1 2 3 - -") da 2', par('rpn("1 2 3 - -")'), esperado(["2", "true"])),
            ('rpn("") es un error', hay_error('rpn("")'), "true"),
            ('rpn("1 +") es un error', hay_error('rpn("1 +")'), "true"),
            ('rpn("1 0 /") es un error', hay_error('rpn("1 0 /")'), "true"),
            ('rpn("1 2") es un error (sobra un número)', hay_error('rpn("1 2")'), "true"),
            ('rpn("2 x +") es un error', hay_error('rpn("2 x +")'), "true"),
            ('rpn("+") es un error', hay_error('rpn("+")'), "true"),
            ('esPalindromo("Anita lava la tina")', 'esPalindromo("Anita lava la tina")', "true"),
            ('esPalindromo("Somos o no somos")', 'esPalindromo("Somos o no somos")', "true"),
            ('esPalindromo("12321")', 'esPalindromo("12321")', "true"),
            ('esPalindromo("")', 'esPalindromo("")', "true"),
            ('esPalindromo("A")', 'esPalindromo("A")', "true"),
            ('esPalindromo("Ana, ¿ve a Ana?")', 'esPalindromo("Ana, ¿ve a Ana?")', "false"),
            ('esPalindromo("12a321")', 'esPalindromo("12a321")', "false"),
            ('esPalindromo("Dábale arroz a la zorra el abad")', 'esPalindromo("Dábale arroz a la zorra el abad")', "false"),
            ('esPalindromo("hola")', 'esPalindromo("hola")', "false"),
        ]),
    "D5": dict(
        requires="type Inventario, func NuevoInventario() *Inventario y los métodos Agregar, Quitar, Cantidad, Total y Nombres",
        harness=[
            "__i := NuevoInventario()",
            ("Agregar(\"Tornillo\", 10) no da error", '__i.Agregar("Tornillo", 10) == nil', "true"),
            ("Agregar suma y normaliza el nombre", '__i.Agregar("  tornillo ", 5) == nil', "true"),
            ("Cantidad(\"TORNILLO\") es 15", '__i.Cantidad("TORNILLO")', "15"),
            ("Agregar con cantidad 0 da error", '__i.Agregar("Tuerca", 0) != nil', "true"),
            ("Agregar con nombre de espacios da error", '__i.Agregar("   ", 3) != nil', "true"),
            ("Una pieza que no se agregó tiene cantidad 0", '__i.Cantidad("tuerca")', "0"),
            ("Agregar(\"arandela\", 4) no da error", '__i.Agregar("arandela", 4) == nil', "true"),
            ("Total es 19", "__i.Total()", "19"),
            ("Nombres en orden alfabético", "fmt.Sprint(__i.Nombres())", '"[arandela tornillo]"'),
            ("Quitar más de lo que hay da error", '__i.Quitar("tornillo", 20) != nil', "true"),
            ("Un Quitar fallido no cambia nada", '__i.Cantidad("tornillo")', "15"),
            ("Quitar una pieza inexistente da error", '__i.Quitar("clavo", 1) != nil', "true"),
            ("Quitar con cantidad negativa da error", '__i.Quitar("tornillo", -1) != nil', "true"),
            ("Quitar todo lo que hay no da error", '__i.Quitar("arandela", 4) == nil', "true"),
            ("La pieza en 0 desaparece de Nombres", "fmt.Sprint(__i.Nombres())", '"[tornillo]"'),
            ("Quitar parte deja el resto", 'func() interface{} { __i.Quitar("TORNILLO", 5); return __i.Cantidad("tornillo") }()', "10"),
            ("Total ahora es 10", "__i.Total()", "10"),
            ("Un inventario nuevo está vacío e independiente",
             'func() interface{} { __j := NuevoInventario(); return []interface{}{__j.Total(), len(__j.Nombres()), __i.Total()} }()',
             "[]interface{}{0, 0, 10}"),
        ]),
    "D6": dict(
        requires="var ErrDescuentoInvalido y ErrPrecioInvalido, interface Descuento, types Porcentaje, Fijo y Redondeo, y func Combinar(precio float64, ds []Descuento) (float64, error)",
        harness=[
            ("Porcentaje{10}.Aplicar(200) da 180", par("Porcentaje{Valor: 10}.Aplicar(200)"), esperado(["180.0", "true"])),
            ("Fijo{30}.Aplicar(100) da 70", par("Fijo{Monto: 30}.Aplicar(100)"), esperado(["70.0", "true"])),
            ("Fijo{30}.Aplicar(25) no baja de 0", par("Fijo{Monto: 30}.Aplicar(25)"), esperado(["0.0", "true"])),
            ("Porcentaje{100}.Aplicar(50) da 0", par("Porcentaje{Valor: 100}.Aplicar(50)"), esperado(["0.0", "true"])),
            ("Porcentaje{0}.Aplicar(50) da 50", par("Porcentaje{Valor: 0}.Aplicar(50)"), esperado(["50.0", "true"])),
            ("Redondeo da 2 decimales", par("Redondeo{}.Aplicar(6.6667)"), esperado(["6.67", "true"])),
            ("Porcentaje negativo: ErrDescuentoInvalido", es_error("Porcentaje{Valor: -5}.Aplicar(100)", "ErrDescuentoInvalido"), "true"),
            ("Porcentaje mayor a 100: ErrDescuentoInvalido", es_error("Porcentaje{Valor: 101}.Aplicar(100)", "ErrDescuentoInvalido"), "true"),
            ("Fijo negativo: ErrDescuentoInvalido", es_error("Fijo{Monto: -1}.Aplicar(100)", "ErrDescuentoInvalido"), "true"),
            ("Combinar(200, 10 % y 30) da 150", par("Combinar(200, []Descuento{Porcentaje{Valor: 10}, Fijo{Monto: 30}})"), esperado(["150.0", "true"])),
            ("El orden importa: Combinar(100, 30 y 50 %) da 35", par("Combinar(100, []Descuento{Fijo{Monto: 30}, Porcentaje{Valor: 50}})"), esperado(["35.0", "true"])),
            ("Combinar sin descuentos devuelve el precio", par("Combinar(100, []Descuento{})"), esperado(["100.0", "true"])),
            ("Combinar con nil devuelve el precio", par("Combinar(80, nil)"), esperado(["80.0", "true"])),
            ("Combinar con redondeo final", par("Combinar(10, []Descuento{Porcentaje{Valor: 33.333}, Redondeo{}})"), esperado(["6.67", "true"])),
            ("Precio negativo: ErrPrecioInvalido", es_error("Combinar(-1, nil)", "ErrPrecioInvalido"), "true"),
            ("Un descuento inválido se reconoce con errors.Is",
             es_error("Combinar(100, []Descuento{Porcentaje{Valor: 10}, Porcentaje{Valor: 200}})", "ErrDescuentoInvalido"), "true"),
            ("El error dice en qué descuento falló (descuento 2)",
             'func() interface{} { _, __e := Combinar(100, []Descuento{Porcentaje{Valor: 10}, Porcentaje{Valor: 200}}); return __e != nil && strings.Contains(__e.Error(), "descuento 2") }()',
             "true"),
            ("El error del primer descuento dice descuento 1",
             'func() interface{} { _, __e := Combinar(100, []Descuento{Fijo{Monto: -3}}); return __e != nil && strings.Contains(__e.Error(), "descuento 1") }()',
             "true"),
            ("Un error de descuento no es ErrPrecioInvalido",
             es_error("Combinar(100, []Descuento{Fijo{Monto: -3}})", "ErrPrecioInvalido"), "false"),
        ]),
    "D7": dict(
        requires="func sumaCuadradosPares(nums []int, trabajadores int) int, types Alumno y Resumen y func reporte(entrada string) (string, error)",
        harness=[
            ("sumaCuadradosPares de [1 2 3 4] con 3 obreros", "sumaCuadradosPares([]int{1, 2, 3, 4}, 3)", "20"),
            ("Con 1 obrero da lo mismo", "sumaCuadradosPares([]int{1, 2, 3, 4}, 1)", "20"),
            ("Lista vacía da 0", "sumaCuadradosPares([]int{}, 4)", "0"),
            ("Negativos: [2 -4 5] da 20", "sumaCuadradosPares([]int{2, -4, 5}, 2)", "20"),
            ("Con 0 obreros se usa 1", "sumaCuadradosPares([]int{6, 8}, 0)", "100"),
            ("Con más obreros que números", "sumaCuadradosPares([]int{2, 4, 6}, 1000)", "56"),
            ("Solo impares da 0", "sumaCuadradosPares([]int{1, 3, 5, 7}, 3)", "0"),
            ("Del 1 al 100 con 8 obreros",
             "func() interface{} { __n := make([]int, 100); for i := range __n { __n[i] = i + 1 }; return sumaCuadradosPares(__n, 8) }()", "171700"),
            ("Es determinista en 20 ejecuciones",
             "func() interface{} { __n := make([]int, 50); for i := range __n { __n[i] = i }; __ok := true; for k := 0; k < 20; k++ { if sumaCuadradosPares(__n, 7) != 19600 { __ok = false } }; return __ok }()", "true"),
            rep_json('[{"nombre":"Ana","notas":[8,9]},{"nombre":"Luis","notas":[5,6.5]}]',
                     '[{"nombre":"Ana","promedio":8.5,"aprobado":true},{"nombre":"Luis","promedio":5.75,"aprobado":false}]'),
            rep_json('[{"nombre":"Ana","notas":[7]},{"nombre":"Luis","notas":[9,9]}]',
                     '[{"nombre":"Luis","promedio":9,"aprobado":true},{"nombre":"Ana","promedio":7,"aprobado":true}]'),
            rep_json('[{"nombre":"Zoe","notas":[7]},{"nombre":"Beto","notas":[7]}]',
                     '[{"nombre":"Beto","promedio":7,"aprobado":true},{"nombre":"Zoe","promedio":7,"aprobado":true}]'),
            rep_json('[{"nombre":"Eva","notas":[]},{"nombre":"Tom"}]',
                     '[{"nombre":"Eva","promedio":0,"aprobado":false},{"nombre":"Tom","promedio":0,"aprobado":false}]'),
            rep_json('[{"nombre":"A","notas":[7,7,8]}]', '[{"nombre":"A","promedio":7.33,"aprobado":true}]'),
            rep_json('[{"nombre":"B","notas":[6]}]', '[{"nombre":"B","promedio":6,"aprobado":true}]'),
            rep_json('[{"nombre":"C","notas":[5,5,6]}]', '[{"nombre":"C","promedio":5.33,"aprobado":false}]'),
            rep_json('[]', '[]'),
            ("JSON inválido devuelve un error", hay_error("reporte(`{nombre:`)"), "true"),
            ("Un objeto en vez de arreglo devuelve un error", hay_error('reporte(`{"nombre":"x"}`)'), "true"),
        ]),
    "D8": dict(
        requires="type Cache[K comparable, V any], func NuevoCache, métodos Poner, Obtener, Tamano y Claves, y func Reducir[T, A any]",
        harness=[
            "__c := NuevoCache[string, int](2)",
            ("Una caché nueva está vacía", "__c.Tamano()", "0"),
            ("Claves de más reciente a menos", 'func() interface{} { __c.Poner("a", 1); __c.Poner("b", 2); return fmt.Sprint(__c.Claves()) }()', '"[b a]"'),
            ("Obtener devuelve el valor y true", 'func() interface{} { v, ok := __c.Obtener("a"); return []interface{}{v, ok} }()', "[]interface{}{1, true}"),
            ("Obtener marca la clave como reciente", "fmt.Sprint(__c.Claves())", '"[a b]"'),
            ("Poner con la caché llena olvida la menos reciente",
             'func() interface{} { __c.Poner("c", 3); return fmt.Sprint(__c.Claves()) }()', '"[c a]"'),
            ("La clave olvidada ya no está", 'func() interface{} { v, ok := __c.Obtener("b"); return []interface{}{v, ok} }()', "[]interface{}{0, false}"),
            ("Un Obtener fallido no cambia el orden", "fmt.Sprint(__c.Claves())", '"[c a]"'),
            ("Poner una clave existente actualiza sin olvidar nada",
             'func() interface{} { __c.Poner("a", 10); v, _ := __c.Obtener("a"); return []interface{}{v, __c.Tamano()} }()', "[]interface{}{10, 2}"),
            ("Actualizar también la marca como reciente", "fmt.Sprint(__c.Claves())", '"[a c]"'),
            ("Capacidad 0 no guarda nada", 'func() interface{} { c := NuevoCache[int, string](0); c.Poner(1, "x"); return c.Tamano() }()', "0"),
            ("Capacidad 1 solo recuerda lo último",
             'func() interface{} { c := NuevoCache[int, string](1); c.Poner(1, "x"); c.Poner(2, "y"); _, ok1 := c.Obtener(1); v2, ok2 := c.Obtener(2); return []interface{}{ok1, v2, ok2} }()',
             '[]interface{}{false, "y", true}'),
            ("Funciona con claves de otro tipo (int) y valores float64",
             'func() interface{} { c := NuevoCache[int, float64](3); c.Poner(7, 1.5); v, ok := c.Obtener(7); return []interface{}{v, ok} }()', "[]interface{}{1.5, true}"),
            ("Dos cachés son independientes",
             'func() interface{} { x := NuevoCache[string, int](2); y := NuevoCache[string, int](2); x.Poner("k", 1); return []interface{}{x.Tamano(), y.Tamano()} }()',
             "[]interface{}{1, 0}"),
            ("Reducir suma", "Reducir([]int{1, 2, 3, 4}, 0, func(a, x int) int { return a + x })", "10"),
            ("Reducir concatena textos", 'Reducir([]string{"a", "b", "c"}, "", func(a string, s string) string { return a + s })', '"abc"'),
            ("Reducir cambia de tipo (largo total)", 'Reducir([]string{"hola", "go"}, 0, func(a int, s string) int { return a + len(s) })', "6"),
            ("Reducir de una lista vacía devuelve el inicial", "Reducir([]int{}, 42, func(a, x int) int { return a + x })", "42"),
            ("Reducir respeta el orden", 'Reducir([]int{1, 2, 3}, "", func(a string, x int) string { return a + fmt.Sprint(x) })', '"123"'),
        ]),
}
TESTS.update(DTESTS)
for _id in DTESTS:
    _ocultar(TESTS[_id])
