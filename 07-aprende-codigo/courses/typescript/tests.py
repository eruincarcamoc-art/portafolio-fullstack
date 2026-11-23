# -*- coding: utf-8 -*-
"""Pruebas automáticas de cada misión y desafío de TypeScript.

El código se compila con `tsc --strict` (si hay errores de tipos la misión no se califica) y las pruebas corren sobre el
JavaScript emitido, con el mismo formato que el curso de JavaScript (que se reutiliza para las misiones y desafíos que
comparten lógica).

Cada entrada de TESTS[id] puede tener:
  stdout   : casos {stdin, asserts:[(etiqueta, tipo, argumento)]} que ejecutan el programa con esa entrada.
             tipos: regex | lines | min_lines | digit_lines
  harness  : lista de comprobaciones (etiqueta, expresión JS, valor esperado en JS) o textos con una instrucción de
             preparación (por ejemplo "var c = new Clase();"). Se evalúan tras cargar el JS compilado del estudiante.
             Si la expresión devuelve una promesa, se espera su resultado. Las pruebas ven el JavaScript, así que no
             llevan tipos; los tipos se exigen con tsc --strict y con las revisiones de estructura (checks.py).
  requires : lo que debe definir el código; se muestra si falta.
  strict   : si es True, las "revisiones de estructura" también bloquean la aprobación.
Las etiquetas que empiezan con "🔒 " son pruebas ocultas: el runner no muestra su detalle.
"""
import copy

from ..javascript.tests import H, R, L, error_de, caso_celsius, TESTS as _JT


def _js(clave):
    return copy.deepcopy(_JT[clave])


USUARIOS = ('[{id: 1, nombre: "Ana", correo: "ana@Mail.com"}, {id: 2, nombre: "Luis"}, '
            '{id: 3, nombre: "Eva", correo: "eva-sin-arroba"}, {id: 4, nombre: "Zoe"}]')
JSON_API = ("'[{\"id\":1,\"name\":\"Ana\",\"email\":\"a@x\",\"active\":true},{\"id\":2,\"name\":\"Luis\",\"email\":\"l@x\",\"active\":false},"
            "{\"id\":3,\"name\":\"Marta\",\"email\":\"m@x\",\"active\":true}]'")
JSON_MEZCLA = ("'[{\"id\":1,\"name\":\"Ana\",\"email\":\"a@x\",\"active\":true},{\"id\":\"2\",\"name\":\"X\",\"email\":\"x\",\"active\":true},"
               "null,5,{\"id\":3,\"name\":\"Eva\",\"email\":\"e\",\"active\":\"yes\"},{\"id\":4,\"name\":\"Zoe\",\"email\":\"z\",\"active\":true}]'")
CARRITO = ("var __c = [{nombre: 'a', precio: 10, cantidad: 2}, {nombre: 'b', precio: 5.5, cantidad: 4, descuento: 50}, "
           "{nombre: 'c', precio: 40, cantidad: 1, descuento: 25}];")
ITEM = lambda n, p, c, k: '{nombre: "%s", precio: %s, cantidad: %s, categoria: "%s"}' % (n, p, c, k)


def post(titulo=None, crudo=None):
    cuerpo = crudo if crudo is not None else ("{titulo: %s}" % titulo)
    return 'manejar({metodo: "POST", ruta: "/tareas", cuerpo: %s})' % cuerpo


def pet(metodo, ruta):
    return 'manejar({metodo: "%s", ruta: "%s"})' % (metodo, ruta)


def respuesta(estado, cuerpo):
    return "{estado: %d, cuerpo: %s}" % (estado, cuerpo)


# ---- misiones 1.1 a 3.2: mismas pruebas que JavaScript (los tipos los vigila tsc y las revisiones de checks.py)
_t13 = _js("1.3")
_t13["stdout"].append(caso_celsius("", "32", "273.15"))  # sin respuesta (null): se trabaja con 0
_t13["stdout"][-1]["stdin"] = ""
_t13["stdout"][-1]["asserts"][0] = R("Sin respuesta (null) se trabaja con 0 °C", r"^0 °C = 32 °F = 273\.15 K$")

TESTS = {
    "1.1": _js("1.1"),
    "1.2": _js("1.2"),
    "1.3": _t13,
    "2.1": _js("2.1"),
    "2.2": _js("2.2"),
    "3.1": _js("3.1"),
    "3.2": _js("3.2"),
    "4.1": dict(
        strict=True,
        requires="interface Producto, function subtotal(p: Producto): number, totalCarrito(items: Producto[]): number y masCaro(items: Producto[]): Producto | undefined",
        harness=[
            CARRITO,
            H("subtotal sin descuento: 10 × 2 = 20", "subtotal(__c[0])", "20", oculta=False),
            H("totalCarrito del ejemplo: 20 + 11 + 30 = 61", "totalCarrito(__c)", "61", oculta=False),
            H("subtotal con 50 % de descuento", "subtotal(__c[1])", "11"),
            H("subtotal con 25 % de descuento", "subtotal(__c[2])", "30"),
            H("Descuento 100 deja el subtotal en 0", "subtotal({nombre: 'x', precio: 9, cantidad: 3, descuento: 100})", "0"),
            H("Descuento 0 explícito no cambia nada", "subtotal({nombre: 'x', precio: 9, cantidad: 3, descuento: 0})", "27"),
            H("Cantidad 0 da subtotal 0", "subtotal({nombre: 'x', precio: 9, cantidad: 0})", "0"),
            H("totalCarrito([]) es 0", "totalCarrito([])", "0"),
            H("totalCarrito de un solo producto con descuento", "totalCarrito([{nombre: 'x', precio: 200, cantidad: 1, descuento: 10}])", "180"),
            H("masCaro compara el precio unitario, no el subtotal", "masCaro(__c).nombre", '"c"'),
            H("masCaro: si empatan gana el primero", "masCaro([{nombre: 'x', precio: 5, cantidad: 1}, {nombre: 'y', precio: 5, cantidad: 9}]).nombre", '"x"'),
            H("masCaro de una lista vacía es undefined", "masCaro([])", "undefined"),
            H("No modifica el carrito recibido", "(() => { totalCarrito(__c); masCaro(__c); return __c.length + ':' + __c[1].cantidad; })()", '"3:4"'),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime el total del carrito de ejemplo", "digit_lines", 1)])],
    ),
    "4.2": dict(
        strict=True,
        requires='type Estado (4 literales) y function siguiente, esFinal, avanzar(e: Estado, pasos: number) y contarPorEstado(lista: Estado[]): Record<Estado, number>',
        harness=[
            H("siguiente(pendiente) es enProceso", 'siguiente("pendiente")', '"enProceso"', oculta=False),
            H("esFinal(hecho) es true", 'esFinal("hecho")', "true", oculta=False),
            H("siguiente(enProceso) es hecho", 'siguiente("enProceso")', '"hecho"'),
            H("siguiente(hecho) se queda en hecho", 'siguiente("hecho")', '"hecho"'),
            H("siguiente(cancelado) se queda en cancelado", 'siguiente("cancelado")', '"cancelado"'),
            H("esFinal(cancelado) es true", 'esFinal("cancelado")', "true"),
            H("esFinal(pendiente) es false", 'esFinal("pendiente")', "false"),
            H("esFinal(enProceso) es false", 'esFinal("enProceso")', "false"),
            H("avanzar 1 paso desde pendiente", 'avanzar("pendiente", 1)', '"enProceso"'),
            H("avanzar 2 pasos desde pendiente", 'avanzar("pendiente", 2)', '"hecho"'),
            H("avanzar de más se queda en hecho", 'avanzar("pendiente", 9)', '"hecho"'),
            H("avanzar 0 pasos no cambia", 'avanzar("enProceso", 0)', '"enProceso"'),
            H("avanzar con pasos negativos no cambia", 'avanzar("pendiente", -3)', '"pendiente"'),
            H("avanzar desde cancelado no cambia", 'avanzar("cancelado", 5)', '"cancelado"'),
            H("contarPorEstado([]) trae los 4 estados en 0", "contarPorEstado([])", "{pendiente: 0, enProceso: 0, hecho: 0, cancelado: 0}"),
            H("contarPorEstado cuenta cada estado", 'contarPorEstado(["hecho", "pendiente", "hecho", "cancelado"])',
              "{pendiente: 1, enProceso: 0, hecho: 2, cancelado: 1}"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
    "5.1": dict(
        strict=True,
        requires="type Forma (3 variantes), function area(f: Forma): number, describir(f: Forma): string y formatearId(id: number | string): string",
        harness=[
            H("área de un rectángulo 3×4 es 12", 'area({tipo: "rectangulo", ancho: 3, alto: 4})', "12", oculta=False),
            H("formatearId(7) es ID-007", "formatearId(7)", '"ID-007"', oculta=False),
            H("área de un círculo de radio 1 es π", 'area({tipo: "circulo", radio: 1})', "Math.PI"),
            H("área de un círculo de radio 2", 'area({tipo: "circulo", radio: 2})', "4 * Math.PI"),
            H("círculo de radio 0", 'area({tipo: "circulo", radio: 0})', "0"),
            H("área de un triángulo base 6 y altura 5", 'area({tipo: "triangulo", base: 6, altura: 5})', "15"),
            H("área de un triángulo con decimales", 'area({tipo: "triangulo", base: 3, altura: 1.5})', "2.25"),
            H("describir un círculo", 'describir({tipo: "circulo", radio: 2})', '"círculo de radio 2"'),
            H("describir un círculo con decimales", 'describir({tipo: "circulo", radio: 1.5})', '"círculo de radio 1.5"'),
            H("describir un rectángulo", 'describir({tipo: "rectangulo", ancho: 3, alto: 4})', '"rectángulo de 3x4"'),
            H("describir un triángulo", 'describir({tipo: "triangulo", base: 5, altura: 2})', '"triángulo de base 5 y altura 2"'),
            H("formatearId(123) es ID-123", "formatearId(123)", '"ID-123"'),
            H("formatearId(0) es ID-000", "formatearId(0)", '"ID-000"'),
            H("Más de 3 dígitos no se recorta", "formatearId(1000)", '"ID-1000"'),
            H("Número negativo es inválido", "formatearId(-5)", '"ID-INVALIDO"'),
            H("Número decimal es inválido", "formatearId(2.5)", '"ID-INVALIDO"'),
            H("Texto: recorta y pasa a mayúsculas", 'formatearId("  ab-9 ")', '"AB-9"'),
            H("Texto de una sola letra", 'formatearId("x")', '"X"'),
            H("Texto de solo espacios: ID-VACIO", 'formatearId("   ")', '"ID-VACIO"'),
            H("Texto vacío: ID-VACIO", 'formatearId("")', '"ID-VACIO"'),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 3 líneas", "min_lines", 3)])],
    ),
    "5.2": dict(
        strict=True,
        requires="interface Usuario, function buscarNombre, correoDe, dominioDe(u: Usuario): string | null y nombresSinCorreo",
        harness=[
            "var __us = %s;" % USUARIOS,
            H("buscarNombre encuentra al 2", "buscarNombre(__us, 2)", '"Luis"', oculta=False),
            H("correoDe con correo", "correoDe(__us[0])", '"ana@Mail.com"', oculta=False),
            H("buscarNombre encuentra al 1", "buscarNombre(__us, 1)", '"Ana"'),
            H("buscarNombre con id inexistente: desconocido", "buscarNombre(__us, 9)", '"desconocido"'),
            H("buscarNombre con lista vacía: desconocido", "buscarNombre([], 1)", '"desconocido"'),
            H("correoDe sin correo: sin correo", "correoDe(__us[1])", '"sin correo"'),
            H("dominioDe pasa a minúsculas", "dominioDe(__us[0])", '"mail.com"'),
            H("dominioDe sin correo es null", "dominioDe(__us[1])", "null"),
            H("dominioDe sin @ es null", "dominioDe(__us[2])", "null"),
            H("dominioDe con subdominios", 'dominioDe({id: 9, nombre: "T", correo: "t@Uni.EDU.ec"})', '"uni.edu.ec"'),
            H("nombresSinCorreo en orden", "nombresSinCorreo(__us)", '["Luis", "Zoe"]'),
            H("nombresSinCorreo de lista vacía", "nombresSinCorreo([])", "[]"),
            H("Un correo sin @ cuenta como correo", "nombresSinCorreo([__us[2]])", "[]"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
    "6.1": dict(
        strict=True,
        requires='type Talla, const precios: Record<Talla, number>, precioDe, enum Prioridad, etiqueta, desdeNumero y mayorPrioridad',
        harness=[
            H("precioDe(S, 2) es 20", 'precioDe("S", 2)', "20", oculta=False),
            H("precioDe(M, 3) es 36", 'precioDe("M", 3)', "36", oculta=False),
            H("precioDe(L, 1) es 15", 'precioDe("L", 1)', "15"),
            H("10 unidades de L: descuento del 10 %", 'precioDe("L", 10)', "135"),
            H("9 unidades todavía no tienen descuento", 'precioDe("S", 9)', "90"),
            H("10 unidades de M", 'precioDe("M", 10)', "108"),
            H("20 unidades de S", 'precioDe("S", 20)', "180"),
            H("0 unidades cuestan 0", 'precioDe("M", 0)', "0"),
            H("etiqueta(1) es Baja", "etiqueta(1)", '"Baja"'),
            H("etiqueta(2) es Media", "etiqueta(2)", '"Media"'),
            H("etiqueta(3) es Alta", "etiqueta(3)", '"Alta"'),
            H("Prioridad.Alta vale 3", "Prioridad.Alta", "3"),
            H("desdeNumero(1) es Baja", "desdeNumero(1)", "1"),
            H("desdeNumero(3) es Alta", "desdeNumero(3)", "3"),
            H("desdeNumero(0) es undefined", "desdeNumero(0)", "undefined"),
            H("desdeNumero(4) es undefined", "desdeNumero(4)", "undefined"),
            H("desdeNumero(2.5) es undefined", "desdeNumero(2.5)", "undefined"),
            H("mayorPrioridad de una lista", "mayorPrioridad([1, 3, 2])", "3"),
            H("mayorPrioridad de un solo elemento", "mayorPrioridad([2])", "2"),
            H("mayorPrioridad de una lista vacía es undefined", "mayorPrioridad([])", "undefined"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
    "6.2": dict(
        strict=True,
        requires="class CuentaBancaria con constructor(titular, saldoInicial), depositar, retirar, transferir, saldoActual y movimientos",
        harness=[
            'var __c = new CuentaBancaria("Ana", 100); var __d = new CuentaBancaria("Luis", 0);',
            H("El titular se guarda", "__c.titular", '"Ana"', oculta=False),
            H("saldoActual() empieza en 100", "__c.saldoActual()", "100", oculta=False),
            H("Una cuenta nueva sin movimientos", "__d.movimientos()", "[]"),
            "__c.depositar(50);",
            H("Tras depositar 50, el saldo es 150", "__c.saldoActual()", "150"),
            H("El depósito queda en el historial", "__c.movimientos()", '["deposito 50"]'),
            H("Depositar un monto negativo lanza error", error_de("__c.depositar(-5)"), '"Monto inválido"'),
            H("Depositar 0 lanza error", error_de("__c.depositar(0)"), '"Monto inválido"'),
            H("Los depósitos inválidos no cambian el saldo", "__c.saldoActual()", "150"),
            H("retirar(500) devuelve false", "__c.retirar(500)", "false"),
            H("retirar(0) devuelve false", "__c.retirar(0)", "false"),
            H("retirar(-1) devuelve false", "__c.retirar(-1)", "false"),
            H("Los retiros fallidos no cambian el saldo", "__c.saldoActual()", "150"),
            H("retirar(30) devuelve true", "__c.retirar(30)", "true"),
            H("Tras retirar 30, el saldo es 120", "__c.saldoActual()", "120"),
            H("transferir(destino, 70) devuelve true", "__c.transferir(__d, 70)", "true"),
            H("El origen queda con 50", "__c.saldoActual()", "50"),
            H("El destino recibe 70", "__d.saldoActual()", "70"),
            H("transferir más de lo que hay devuelve false", "__c.transferir(__d, 500)", "false"),
            H("transferir 0 devuelve false", "__c.transferir(__d, 0)", "false"),
            H("transferir un monto negativo devuelve false", "__c.transferir(__d, -4)", "false"),
            H("Las transferencias fallidas no mueven dinero", "[__c.saldoActual(), __d.saldoActual()]", "[50, 70]"),
            H("Historial del origen", "__c.movimientos()", '["deposito 50", "retiro 30", "retiro 70"]'),
            H("Historial del destino", "__d.movimientos()", '["deposito 70"]'),
            H("movimientos() devuelve una copia", "(__c.movimientos().push('x'), __c.movimientos().length)", "3"),
            H("Un saldo inicial negativo lanza error", error_de('new CuentaBancaria("Z", -1)'), '"Saldo inicial inválido"'),
            H("Saldo inicial 0 es válido", 'new CuentaBancaria("Z", 0).saldoActual()', "0"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
    "7.1": dict(
        strict=True,
        requires="function primero<T>, ultimo<T>, emparejar<A, B> y class Pila<T> (apilar, desapilar, ver, estaVacia, tamano)",
        harness=[
            H("primero([5, 6]) es 5", "primero([5, 6])", "5", oculta=False),
            H("ultimo([5, 6]) es 6", "ultimo([5, 6])", "6", oculta=False),
            H('primero(["a"]) es "a"', 'primero(["a"])', '"a"'),
            H("primero([]) es undefined", "primero([])", "undefined"),
            H("ultimo([]) es undefined", "ultimo([])", "undefined"),
            H("ultimo de un solo elemento", "ultimo([7])", "7"),
            H("emparejar de dos arreglos iguales", 'emparejar([1, 2], ["a", "b"])', '[[1, "a"], [2, "b"]]'),
            H("emparejar corta en el más corto (a)", 'emparejar([1, 2, 3], ["a", "b"])', '[[1, "a"], [2, "b"]]'),
            H("emparejar corta en el más corto (b)", 'emparejar([1], ["a", "b", "c"])', '[[1, "a"]]'),
            H("emparejar con un arreglo vacío", "emparejar([], [1, 2])", "[]"),
            "var __p = new Pila();",
            H("Pila nueva: tamano() es 0", "__p.tamano()", "0", oculta=False),
            H("Pila nueva: estaVacia() es true", "__p.estaVacia()", "true"),
            H("Pila nueva: ver() es undefined", "__p.ver()", "undefined"),
            "__p.apilar(1); __p.apilar(2); __p.apilar(3);",
            H("Tras 3 apilar, tamano() es 3", "__p.tamano()", "3"),
            H("ver() mira el último sin sacarlo", "[__p.ver(), __p.tamano()]", "[3, 3]"),
            H("estaVacia() es false con elementos", "__p.estaVacia()", "false"),
            H("desapilar() devuelve el último (3)", "__p.desapilar()", "3"),
            H("tamano() es 2", "__p.tamano()", "2"),
            "__p.desapilar(); __p.desapilar();",
            H("Pila vacía: desapilar() es undefined", "__p.desapilar()", "undefined"),
            H("Pila vaciada: estaVacia() es true", "__p.estaVacia()", "true"),
            H("Funciona con textos", '(() => { const q = new Pila(); q.apilar("a"); q.apilar("b"); return q.desapilar() + q.desapilar(); })()', '"ba"'),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
    "7.2": dict(
        strict=True,
        requires="interface Usuario, function actualizar, resumen, sinCorreo, congelar y contarPalabras",
        harness=[
            'var __u = {id: 1, nombre: "Ana", correo: "a@mail.com"};',
            H("actualizar cambia solo el nombre", 'actualizar(__u, {nombre: "Bea"})', '{id: 1, nombre: "Bea", correo: "a@mail.com"}', oculta=False),
            H("resumen devuelve solo id y nombre", "resumen(__u)", '{id: 1, nombre: "Ana"}', oculta=False),
            H("actualizar sin cambios deja igual", "actualizar(__u, {})", '{id: 1, nombre: "Ana", correo: "a@mail.com"}'),
            H("actualizar varios campos a la vez", 'actualizar(__u, {id: 7, correo: "z@z.com"})', '{id: 7, nombre: "Ana", correo: "z@z.com"}'),
            H("actualizar devuelve un objeto nuevo", "actualizar(__u, {}) !== __u", "true"),
            H("actualizar no modifica el original", '(actualizar(__u, {nombre: "Z"}), __u.nombre)', '"Ana"'),
            H("sinCorreo quita la propiedad correo", "sinCorreo(__u)", '{id: 1, nombre: "Ana"}'),
            H("sinCorreo no modifica el original", "(sinCorreo(__u), __u.correo)", '"a@mail.com"'),
            H("congelar devuelve un objeto congelado", "Object.isFrozen(congelar(__u))", "true"),
            H("congelar devuelve una copia", "congelar(__u) !== __u", "true"),
            H("congelar no congela el original", "Object.isFrozen(__u)", "false"),
            H("congelar conserva los datos", "congelar(__u)", '{id: 1, nombre: "Ana", correo: "a@mail.com"}'),
            H("contarPalabras('a b a')", 'contarPalabras("a b a")', "{a: 2, b: 1}"),
            H("contarPalabras ignora mayúsculas", 'contarPalabras("Hola hola MUNDO")', "{hola: 2, mundo: 1}"),
            H("contarPalabras ignora la puntuación", 'contarPalabras("Hola, hola!")', "{hola: 2}"),
            H("contarPalabras con tildes y signos de apertura", 'contarPalabras("¡Qué día! Qué DÍA, qué...")', '{"qué": 3, "día": 2}'),
            H("contarPalabras con dígitos", 'contarPalabras("a1 b2 a1")', "{a1: 2, b2: 1}"),
            H("contarPalabras del texto vacío", 'contarPalabras("")', "{}"),
            H("contarPalabras de solo signos", 'contarPalabras("  ... ,, ")', "{}"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
    "8.1": dict(
        strict=True,
        requires="interface UsuarioApi, function esUsuarioApi(x: unknown): x is UsuarioApi y async function nombresActivos(json: string): Promise<string[]>",
        harness=[
            H("Devuelve los nombres de los activos, en orden", "nombresActivos(%s)" % JSON_API, '["Ana", "Marta"]', oculta=False),
            H("Es una promesa", "nombresActivos('[]') instanceof Promise", "true", oculta=False),
            H("Lista vacía da lista vacía", 'nombresActivos("[]")', "[]"),
            H("Ignora los elementos con forma incorrecta", "nombresActivos(%s)" % JSON_MEZCLA, '["Ana", "Zoe"]'),
            H("Un JSON que no es un arreglo se rechaza", "nombresActivos('{\"a\":1}').then(() => 'no falló', (e) => e.message)", '"JSON inválido"'),
            H("Un texto que no es JSON se rechaza", "nombresActivos('{').then(() => 'no falló', (e) => e.message)", '"JSON inválido"'),
            H("Un texto vacío se rechaza", "nombresActivos('').then(() => 'no falló', (e) => e.message)", '"JSON inválido"'),
            H("esUsuarioApi acepta un usuario completo", 'esUsuarioApi({id: 1, name: "a", email: "e", active: true})', "true"),
            H("esUsuarioApi rechaza null", "esUsuarioApi(null)", "false"),
            H("esUsuarioApi rechaza un texto", 'esUsuarioApi("x")', "false"),
            H("esUsuarioApi rechaza un arreglo", "esUsuarioApi([])", "false"),
            H("esUsuarioApi rechaza un objeto incompleto", "esUsuarioApi({id: 1})", "false"),
            H("esUsuarioApi rechaza un id de texto", 'esUsuarioApi({id: "1", name: "a", email: "e", active: true})', "false"),
            H("esUsuarioApi rechaza active que no es booleano", 'esUsuarioApi({id: 1, name: "a", email: "e", active: "si"})', "false"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime el resultado de ejemplo", "regex", r"\S")])],
    ),
    "8.2": dict(
        strict=True,
        requires="interface Peticion, interface Respuesta y function manejar(p: Peticion): Respuesta",
        harness=[
            H("GET /tareas al inicio: 200 y lista vacía", pet("GET", "/tareas"), respuesta(200, "[]"), oculta=False),
            H("POST crea la primera tarea (id 1)", post('"Estudiar"'), respuesta(201, '{id: 1, titulo: "Estudiar", hecha: false}'), oculta=False),
            H("POST crea la segunda tarea (id 2)", post('"Dormir"'), respuesta(201, '{id: 2, titulo: "Dormir", hecha: false}')),
            H("GET /tareas devuelve las 2 tareas", pet("GET", "/tareas") + ".cuerpo.length", "2"),
            H("POST sin cuerpo: 400", 'manejar({metodo: "POST", ruta: "/tareas"})', respuesta(400, '"Cuerpo inválido"')),
            H("POST con título numérico: 400", post("5"), respuesta(400, '"Cuerpo inválido"')),
            H("POST con título vacío: 400", post('""'), respuesta(400, '"Cuerpo inválido"')),
            H("POST con título de solo espacios: 400", post('"   "'), respuesta(400, '"Cuerpo inválido"')),
            H("POST con cuerpo null: 400", post(crudo="null"), respuesta(400, '"Cuerpo inválido"')),
            H("POST con cuerpo de texto: 400", post(crudo='"hola"'), respuesta(400, '"Cuerpo inválido"')),
            H("Una tarea inválida no consume id: la siguiente es la 3", post('"Leer"') + ".cuerpo.id", "3"),
            H("GET /tareas/2 devuelve esa tarea", pet("GET", "/tareas/2"), respuesta(200, '{id: 2, titulo: "Dormir", hecha: false}')),
            H("GET /tareas/99: no existe", pet("GET", "/tareas/99"), respuesta(404, '"No existe"')),
            H("DELETE /tareas/2 la elimina", pet("DELETE", "/tareas/2"), respuesta(200, '"Eliminada"')),
            H("Tras eliminarla, GET /tareas/2 da 404", pet("GET", "/tareas/2"), respuesta(404, '"No existe"')),
            H("Eliminar dos veces: 404", pet("DELETE", "/tareas/2"), respuesta(404, '"No existe"')),
            H("Quedan 2 tareas", pet("GET", "/tareas") + ".cuerpo.length", "2"),
            H("Los ids eliminados no se reutilizan (sigue el 4)", post('"Nueva"') + ".cuerpo.id", "4"),
            H("GET /tareas/abc: no encontrado", pet("GET", "/tareas/abc"), respuesta(404, '"No encontrado"')),
            H("Ruta desconocida: 404", pet("GET", "/otra"), respuesta(404, '"No encontrado"')),
            H("DELETE /tareas sin id: no encontrado", pet("DELETE", "/tareas"), respuesta(404, '"No encontrado"')),
            H("POST /tareas/1 no existe como ruta", pet("POST", "/tareas/1"), respuesta(404, '"No encontrado"')),
            H("Barra final no cuenta: /tareas/", pet("GET", "/tareas/"), respuesta(404, '"No encontrado"')),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
    "8.3": dict(
        strict=True,
        requires="type Categoria, interface Item y class Inventario (agregar, buscar, quitar, bajoStock, valorTotal, valorPorCategoria, resumen)",
        harness=[
            "var __i = new Inventario();",
            H("Inventario vacío: valorTotal() es 0", "__i.valorTotal()", "0", oculta=False),
            H("buscar en vacío da undefined", '__i.buscar("Manzana")', "undefined", oculta=False),
            H("resumen() vacío", "__i.resumen()", '"0 productos, valor 0"'),
            H("valorPorCategoria() vacío", "__i.valorPorCategoria()", "{}"),
            H("bajoStock en vacío", "__i.bajoStock(5)", "[]"),
            H("quitar de un ítem que no existe", '__i.quitar("Zzz", 1)', "false"),
            "__i.agregar(%s); __i.agregar(%s); __i.agregar(%s);" % (ITEM("Manzana", 2, 10, "comida"), ITEM("Camisa", 20, 2, "ropa"),
                                                                    ITEM("Audífonos", 30, 3, "tecnologia")),
            H("valorTotal() = 20 + 40 + 90 = 150", "__i.valorTotal()", "150", oculta=False),
            H("resumen() con 3 productos", "__i.resumen()", '"3 productos, valor 150"', oculta=False),
            H("buscar devuelve el ítem", '__i.buscar("Camisa")', '{nombre: "Camisa", precio: 20, cantidad: 2, categoria: "ropa"}'),
            H("valorPorCategoria agrupa los totales", "__i.valorPorCategoria()", "{comida: 20, ropa: 40, tecnologia: 90}"),
            H("Precio negativo lanza error", error_de("__i.agregar(%s)" % ITEM("X", -1, 1, "ropa")), '"Item inválido"'),
            H("Cantidad 0 lanza error", error_de("__i.agregar(%s)" % ITEM("X", 1, 0, "ropa")), '"Item inválido"'),
            H("Cantidad negativa lanza error", error_de("__i.agregar(%s)" % ITEM("X", 1, -2, "ropa")), '"Item inválido"'),
            H("Los ítems inválidos no se agregan", "__i.resumen()", '"3 productos, valor 150"'),
            "__i.agregar(%s);" % ITEM("Manzana", 2, 5, "comida"),
            H("Agregar un nombre repetido suma la cantidad", '__i.buscar("Manzana").cantidad', "15"),
            H("Sigue habiendo 3 productos distintos", "__i.resumen()", '"3 productos, valor 160"'),
            H("agregar guarda una copia del ítem",
              '(() => { const x = %s; __i.agregar(x); x.cantidad = 999; return __i.buscar("Teclado").cantidad; })()' % ITEM("Teclado", 1, 1, "tecnologia"), "1"),
            '__i.quitar("Teclado", 1);',
            H("bajoStock(4): nombres en orden alfabético", "__i.bajoStock(4)", '["Audífonos", "Camisa"]'),
            H("bajoStock(3) es estricto (menor que)", "__i.bajoStock(3)", '["Camisa"]'),
            H("bajoStock(0) no incluye a nadie", "__i.bajoStock(0)", "[]"),
            H("bajoStock(100) incluye a todos", "__i.bajoStock(100)", '["Audífonos", "Camisa", "Manzana"]'),
            H("quitar 3 unidades de Manzana", '__i.quitar("Manzana", 3)', "true"),
            H("Quedan 12 manzanas", '__i.buscar("Manzana").cantidad', "12"),
            H("No se puede quitar más de lo que hay", '__i.quitar("Manzana", 13)', "false"),
            H("No se puede quitar 0", '__i.quitar("Manzana", 0)', "false"),
            H("No se puede quitar una cantidad negativa", '__i.quitar("Manzana", -1)', "false"),
            H("Un ítem inexistente no se puede quitar", '__i.quitar("Zzz", 1)', "false"),
            H("Los intentos fallidos no cambian las unidades", '__i.buscar("Manzana").cantidad', "12"),
            H("Quitar todas las unidades devuelve true", '__i.quitar("Camisa", 2)', "true"),
            H("Un ítem sin unidades desaparece", '__i.buscar("Camisa")', "undefined"),
            H("El resumen se actualiza", "__i.resumen()", '"2 productos, valor 114"'),
            H("valorPorCategoria solo trae las categorías presentes", "__i.valorPorCategoria()", "{comida: 24, tecnologia: 90}"),
        ],
        stdout=[dict(stdin="", asserts=[("Imprime al menos 2 líneas", "min_lines", 2)])],
    ),
}

# ---- desafíos de la semana (D1-D8): misma lógica que los de JavaScript, con tipos estrictos (las revisiones de
# checks.py exigen anotaciones y prohíben `any`). Las pruebas corren sobre el JS emitido.
for _d in ("D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8"):
    TESTS[_d] = _js(_d)
    TESTS[_d]["strict"] = True
