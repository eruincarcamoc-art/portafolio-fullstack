# -*- coding: utf-8 -*-
"""Pruebas automáticas de cada misión de SQL.

Cada entrada de TESTS[id] puede tener:
  harness  : lista de comprobaciones (etiqueta, consulta, filas esperadas). Se ejecutan sobre la BD en memoria DESPUÉS del
             script del estudiante (que parte de las tablas ocultas `setup` de la lección). Las filas esperadas son una
             lista de tuplas; los decimales se comparan con tolerancia 1e-6. La consulta puede ser:
               "@ultima"  filas del último SELECT del estudiante;  "@1", "@2"...  las del n-ésimo SELECT
               "~..."     prefijo: compara sin importar el orden de las filas (p. ej. "~@ultima")
               "!SQL"     ejecuta SQL (puede ser varias sentencias) sobre una COPIA de la BD y devuelve [("ok",)] o
                          [("error",)] según si lanzó error: sirve para probar restricciones (CHECK, UNIQUE...)
               otro texto se ejecuta como SELECT sobre la BD (para comprobar el efecto de INSERT, UPDATE, CREATE...)
  requires : lo que debe hacer el código; se muestra si falta.
  strict   : si es True, las "revisiones de estructura" también bloquean la aprobación.
"""

T = "~@ultima"

TESTS = {
    "1.1": dict(
        harness=[("Muestra nombre y ciudad de los 8 clientes", T,
                  [("Ana", "Lima"), ("Bruno", "Quito"), ("Carla", "Lima"), ("Diego", "Bogotá"), ("Elena", "Quito"),
                   ("Fabio", "Lima"), ("Gina", "Bogotá"), ("Hugo", None)])],
        requires="un SELECT de nombre y ciudad desde clientes"),
    "1.2": dict(
        harness=[("Productos con stock y precio hasta 30", T, [("Teclado", 25.0), ("Cable HDMI", 6.0), ("Mochila", 29.9)])],
        requires="un SELECT de nombre y precio con WHERE stock > 0 AND precio <= 30"),
    "1.3": dict(
        harness=[
            ("1) De Lima o Quito con 25 a 40 años", "~@1", [("Ana",), ("Bruno",), ("Elena",)]),
            ("2) Sin edad o sin ciudad", "~@2", [("Gina",), ("Hugo",)]),
            ("3) Nombres que terminan en a", "~@3", [("Ana",), ("Carla",), ("Elena",), ("Gina",)]),
        ],
        requires="tres SELECT de nombre sobre clientes, en el orden del enunciado"),
    "2.1": dict(
        harness=[
            ("1) Los 3 productos más caros, en orden", "@1", [("Laptop", 750.0), ("Tablet", 320.0), ("Monitor", 180.0)]),
            ("2) Clientes por ciudad y nombre Z-A, 4 filas", "@2",
             [("Hugo", None), ("Gina", "Bogotá"), ("Diego", "Bogotá"), ("Fabio", "Lima")]),
        ],
        requires="dos SELECT con ORDER BY y LIMIT, en el orden del enunciado"),
    "2.2": dict(
        harness=[
            ("1) Total, suma de stock, promedio, mínimo y máximo", "@1", [(10, 235, 146.69, 6.0, 750.0)]),
            ("2) Nombre en mayúsculas y su longitud", "@2", [("DIEGO", 5)]),
        ],
        requires="dos SELECT con agregados y funciones de texto, en el orden del enunciado"),
    "3.1": dict(
        harness=[
            ("1) Productos y promedio por categoría", "@1",
             [("Accesorios", 2, 17.95), ("Audio", 2, 52.5), ("Computadoras", 2, 535.0), ("Pantallas", 1, 180.0),
              ("Periféricos", 3, 25.33)]),
            ("2) Pedidos por estado", "@2", [("cancelado", 1), ("entregado", 5), ("enviado", 2), ("pendiente", 2)]),
        ],
        requires="dos SELECT con GROUP BY, en el orden del enunciado"),
    "3.2": dict(
        harness=[
            ("1) Estudiantes con promedio de 7 o más", "@1", [(1, 8.17), (3, 9.0), (5, 8.5)]),
            ("2) Materias con al menos 5 notas de 6 o más", "@2", [(1, 5), (2, 5)]),
        ],
        requires="dos SELECT con GROUP BY y HAVING sobre notas, en el orden del enunciado"),
    "4.1": dict(
        harness=[
            ("1) Cada pedido con su cliente y estado", "@1",
             [(1, "Ana", "entregado"), (2, "Ana", "entregado"), (3, "Bruno", "enviado"), (4, "Carla", "entregado"),
              (5, "Diego", "cancelado"), (6, "Elena", "entregado"), (7, "Bruno", "pendiente"), (8, "Diego", "enviado"),
              (9, "Ana", "pendiente"), (10, "Elena", "entregado")]),
            ("2) Productos y cantidades del pedido 3", "@2", [("Laptop", 1), ("Webcam", 1)]),
        ],
        requires="dos SELECT con JOIN, en el orden del enunciado"),
    "4.2": dict(
        harness=[
            ("1) Pedidos por cliente (incluye a los de 0)", "@1",
             [("Ana", 3), ("Bruno", 2), ("Carla", 1), ("Diego", 2), ("Elena", 2), ("Fabio", 0), ("Gina", 0), ("Hugo", 0)]),
            ("2) Clientes sin pedidos", "@2", [("Fabio",), ("Gina",), ("Hugo",)]),
        ],
        requires="dos SELECT con LEFT JOIN, en el orden del enunciado"),
    "5.1": dict(
        harness=[
            ("1) Productos más baratos que la Webcam", "@1",
             [("Cable HDMI", 6.0), ("Mochila", 29.9), ("Ratón", 12.5), ("Teclado", 25.0)]),
            ("2) Clientes con pedidos pendientes", "@2", [("Ana",), ("Bruno",)]),
        ],
        requires="dos SELECT con subconsultas, en el orden del enunciado"),
    "5.2": dict(
        harness=[
            ("1) Disponibilidad de cada producto", "@1",
             [("Auriculares", "disponible"), ("Cable HDMI", "disponible"), ("Laptop", "poco"), ("Mochila", "disponible"),
              ("Monitor", "poco"), ("Parlante", "disponible"), ("Ratón", "agotado"), ("Tablet", "agotado"),
              ("Teclado", "disponible"), ("Webcam", "disponible")]),
            ("2) Entregados y pendientes en una fila", "@2", [(5, 2)]),
        ],
        requires="dos SELECT con CASE, en el orden del enunciado"),
    "6.1": dict(
        strict=True,
        harness=[
            ("Existe el cliente Iris de Lima con 33 años", "SELECT nombre, ciudad, edad FROM clientes WHERE nombre = 'Iris'",
             [("Iris", "Lima", 33)]),
            ("Ahora hay 9 clientes", "SELECT COUNT(*) FROM clientes", [(9,)]),
            ("El Ratón tiene stock 10", "SELECT stock FROM productos WHERE id = 2", [(10,)]),
            ("Los demás stocks no cambiaron", "SELECT SUM(stock) FROM productos", [(245,)]),
            ("No quedan pedidos cancelados", "SELECT COUNT(*) FROM pedidos WHERE estado = 'cancelado'", [(0,)]),
            ("Siguen los otros 9 pedidos", "SELECT COUNT(*) FROM pedidos", [(9,)]),
        ],
        requires="un INSERT en clientes, un UPDATE de stock y un DELETE de pedidos cancelados"),
    "6.2": dict(
        harness=[
            ("Acepta una reseña válida", "!INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, 'Ana', 5)", [("ok",)]),
            ("Rechaza repetir producto y autor (UNIQUE)",
             "!INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, 'Ana', 5);"
             "INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, 'Ana', 4)", [("error",)]),
            ("Rechaza 9 estrellas (CHECK)", "!INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, 'Ana', 9)", [("error",)]),
            ("Rechaza autor vacío (NOT NULL)", "!INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, NULL, 3)", [("error",)]),
            ("Rechaza un producto que no existe (clave foránea)",
             "!INSERT INTO resenas (producto_id, autor, estrellas) VALUES (999, 'Ana', 3)", [("error",)]),
            ("Dos reseñas distintas sí caben",
             "!INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, 'Ana', 5);"
             "INSERT INTO resenas (producto_id, autor, estrellas) VALUES (2, 'Ana', 4)", [("ok",)]),
        ],
        requires="la tabla resenas(id, producto_id, autor, estrellas) con sus restricciones"),
    "7.1": dict(
        harness=[
            ("Existen los tres índices en sus tablas",
             "SELECT name, tbl_name FROM sqlite_master WHERE type = 'index' AND name IN "
             "('idx_pedidos_cliente', 'idx_productos_categoria', 'ux_clientes_nombre') ORDER BY name",
             [("idx_pedidos_cliente", "pedidos"), ("idx_productos_categoria", "productos"), ("ux_clientes_nombre", "clientes")]),
            ("El índice de nombres de clientes es único",
             "!INSERT INTO clientes (nombre, ciudad, edad) VALUES ('Ana', 'Lima', 1)", [("error",)]),
            ("Un nombre nuevo sí entra",
             "!INSERT INTO clientes (nombre, ciudad, edad) VALUES ('Zoe', 'Lima', 1)", [("ok",)]),
        ],
        requires="CREATE INDEX idx_pedidos_cliente, idx_productos_categoria y CREATE UNIQUE INDEX ux_clientes_nombre"),
    "7.2": dict(
        strict=True,
        harness=[
            ("El producto 1 quedó con 35 y el 7 con 105",
             "SELECT id, stock FROM productos WHERE id IN (1, 7) ORDER BY id", [(1, 35), (7, 105)]),
            ("El ROLLBACK dejó el precio de la Laptop en 750.0", "SELECT precio FROM productos WHERE id = 4", [(750.0,)]),
        ],
        requires="una transacción confirmada con COMMIT y otra deshecha con ROLLBACK"),
    "8.1": dict(
        harness=[
            ("La vista v_pedidos_total tiene los totales por pedido",
             "SELECT pedido_id, cliente, total FROM v_pedidos_total ORDER BY pedido_id",
             [(1, "Ana", 37.0), (2, "Ana", 45.0), (3, "Bruno", 788.5), (4, "Carla", 43.0), (5, "Diego", 180.0),
              (6, "Elena", 149.9), (7, "Bruno", 50.0), (8, "Diego", 410.0), (9, "Ana", 119.7), (10, "Elena", 225.0)]),
            ("La CTE muestra quién gastó más de 300", "@ultima", [("Bruno", 838.5), ("Diego", 590.0), ("Elena", 374.9)]),
        ],
        requires="CREATE VIEW v_pedidos_total (pedido_id, cliente, total) y luego un SELECT con WITH"),
    "8.2": dict(
        harness=[
            ("1) Página 2 con 3 por página", "@1", [(4, "Laptop"), (5, "Auriculares"), (6, "Parlante")]),
            ("2) Búsqueda con 'a', con stock, 3 más baratos", "@2", [("Cable HDMI", 6.0), ("Teclado", 25.0), ("Mochila", 29.9)]),
            ("3) Número de páginas", "@3", [(4,)]),
        ],
        requires="tres SELECT: página con LIMIT y OFFSET, búsqueda con LIKE y número de páginas"),
    "8.3": dict(
        harness=[
            ("Hay 2 autores, 4 libros y 5 ventas",
             "SELECT (SELECT COUNT(*) FROM autores), (SELECT COUNT(*) FROM libros), (SELECT COUNT(*) FROM ventas)", [(2, 4, 5)]),
            ("Rechaza un libro de precio negativo",
             "!INSERT INTO libros (titulo, autor_id, precio) VALUES ('X', 1, -5)", [("error",)]),
            ("Rechaza un libro de un autor que no existe",
             "!INSERT INTO libros (titulo, autor_id, precio) VALUES ('X', 99, 5)", [("error",)]),
            ("Rechaza una venta de cantidad 0", "!INSERT INTO ventas (libro_id, cantidad) VALUES (1, 0)", [("error",)]),
            ("Rechaza un autor sin nombre", "!INSERT INTO autores (nombre) VALUES (NULL)", [("error",)]),
            ("Acepta un libro válido", "!INSERT INTO libros (titulo, autor_id, precio) VALUES ('Nuevo', 1, 9.5)", [("ok",)]),
            ("El reporte de ingresos por autor", "@ultima", [("Ana Ríos", 122.0), ("Luis Mora", 66.0)]),
        ],
        requires="las tablas autores(id, nombre), libros(id, titulo, autor_id, precio), ventas(id, libro_id, cantidad), sus datos y el reporte final"),
}


# =====================================================================================================================
# Pruebas OCULTAS 🔒 con BASE ALTERNATIVA (antitrampa). Cada prueba lleva un 4.º elemento: el `setup` con otros datos.
# El motor vuelve a ejecutar TODO el SQL del estudiante sobre esa base y compara con lo que da la solución de
# referencia sobre los mismos datos (calculado aquí al importar). Una respuesta con valores escritos a mano acierta en
# los datos del enunciado y falla en las demás bases.
# =====================================================================================================================
import sqlite3 as _sq

from .bases import TIENDAS, ESCUELAS
from .lessons import LESSONS as _LESSONS
from .challenges import CHALLENGES as _CHALLENGES

_SOL = {l["id"]: (l["solution"], l.get("setup", "")) for l in list(_LESSONS) + list(_CHALLENGES)}


def _stmts(text):
    out, buf = [], ""
    for line in text.splitlines(True):
        buf += line
        if _sq.complete_statement(buf):
            out.append(buf.strip())
            buf = ""
    if buf.strip():
        out.append(buf.strip())
    return [s for s in out if s.strip("; \n")]


def _run(setup, script, q):
    """Ejecuta setup y luego script en una BD limpia y devuelve las filas de q ("@n" = n-ésimo SELECT del script)."""
    con = _sq.connect(":memory:", isolation_level=None)
    con.execute("PRAGMA foreign_keys = ON")
    for s in _stmts(setup):
        con.execute(s)
    sel = []
    for s in _stmts(script):
        cur = con.execute(s)
        if cur.description is not None:
            sel.append(cur.fetchall())
    qq = q.lstrip("~")
    if qq.startswith("@"):
        return sel[-1 if qq == "@ultima" else int(qq[1:]) - 1]
    return con.execute(qq).fetchall()


def _expected(lid, base, q):
    sol, own = _SOL[lid]
    return [tuple(r) for r in _run(base if base is not None else own, sol, q)]


def hid(lid, label, q, bases=(None,)):
    """Pruebas ocultas: una por base. base None = los datos del propio enunciado (sin base alternativa)."""
    out = []
    for i, b in enumerate(bases, 1):
        tag = "" if b is None else " (otros datos %d)" % i
        t = ("🔒 " + label + tag, q, _expected(lid, b, q))
        out.append(t if b is None else t + (b,))
    return out


def auto(lid, bases, real=False):
    """Una prueba oculta por cada SELECT de la solución, sobre cada base (y sobre los datos del enunciado si real)."""
    sol, _ = _SOL[lid]
    n, out = 0, []
    for s in _stmts(sol):
        if not s.lstrip().lower().startswith(("select", "with")):
            continue
        n += 1
        q = ("" if "order by" in s.lower() else "~") + "@%d" % n
        out += hid(lid, "Consulta %d" % n, q, ((None,) if real else ()) + tuple(bases))
    return out


def _hide(items, first_visible=1):
    """Marca como ocultas todas las pruebas salvo las primeras."""
    return [h if i < first_visible else ("🔒 " + h[0],) + tuple(h[1:]) for i, h in enumerate(items)]


# --- Misión 1.1 (enunciado nuevo): alias y edad + 1
TESTS["1.1"]["harness"] = [("Nombre con alias, ciudad y edad del próximo año", T,
                            [("Ana", "Lima", 29), ("Bruno", "Quito", 36), ("Carla", "Lima", 23), ("Diego", "Bogotá", 42),
                             ("Elena", "Quito", 31), ("Fabio", "Lima", 20), ("Gina", "Bogotá", None), ("Hugo", None, 53)])]
TESTS["1.1"]["requires"] = "un SELECT de nombre (alias cliente), ciudad y edad + 1 (alias proxima_edad) desde clientes"
# --- Misión 4.1 (consulta 2 ahora con subtotal)
TESTS["4.1"]["harness"][1] = ("2) Productos, cantidades y subtotales del pedido 3", "@2", [("Laptop", 1, 750.0), ("Webcam", 1, 38.5)])

# Misiones de consulta: ≥3 pruebas ocultas = cada SELECT × 3 bases alternativas (tienda) o 2 (escuela)
for _lid in ("1.1", "1.2", "1.3", "2.1", "2.2", "3.1", "4.1", "4.2", "5.1", "5.2", "8.2"):
    TESTS[_lid]["harness"] += auto(_lid, TIENDAS)
TESTS["3.2"]["harness"] += auto("3.2", ESCUELAS)

# --- 6.1: INSERT/UPDATE/DELETE. Estado final de las tablas sobre otros datos (un WHERE mal puesto o un valor fijo falla)
_h = TESTS["6.1"]["harness"]
TESTS["6.1"]["harness"] = _h[:2] + _hide(_h[2:], 0)
for _q, _l in (("SELECT id, nombre, ciudad, edad FROM clientes ORDER BY id", "Clientes tras el INSERT"),
               ("SELECT id, stock FROM productos ORDER BY id", "Stock de todos los productos"),
               ("SELECT id, estado FROM pedidos ORDER BY id", "Pedidos que quedan")):
    TESTS["6.1"]["harness"] += hid("6.1", _l, _q, TIENDAS)

# --- 6.2: restricciones. Una visible; el resto ocultas + prueba de la clave foránea contra productos de otras bases
TESTS["6.2"]["harness"] = _hide(TESTS["6.2"]["harness"], 1)
_ins = "!INSERT INTO resenas (producto_id, autor, estrellas) VALUES (%d, 'Ana', 5)"
TESTS["6.2"]["harness"] += [
    ("🔒 La clave foránea apunta a productos: el producto 11 existe aquí (otros datos 2)", _ins % 11, [("ok",)], TIENDAS[1]),
    ("🔒 La clave foránea apunta a productos: el producto 11 no existe aquí (otros datos 3)", _ins % 11, [("error",)], TIENDAS[2]),
    ("🔒 Acepta 1 y 5 estrellas pero no 0",
     "!INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, 'A', 1);INSERT INTO resenas (producto_id, autor, estrellas) "
     "VALUES (2, 'A', 5);INSERT INTO resenas (producto_id, autor, estrellas) VALUES (3, 'A', 0)", [("error",)]),
]

# --- 7.1: índices. Columnas correctas y unicidad sobre otros datos
TESTS["7.1"]["harness"] = _hide(TESTS["7.1"]["harness"], 1)
_cols = ("SELECT m.name, ii.name FROM sqlite_master m, pragma_index_info(m.name) ii WHERE m.type = 'index' AND m.name IN "
         "('idx_pedidos_cliente','idx_productos_categoria','ux_clientes_nombre') ORDER BY m.name")
TESTS["7.1"]["harness"] += [
    ("🔒 Cada índice cubre la columna pedida", _cols,
     [("idx_pedidos_cliente", "cliente_id"), ("idx_productos_categoria", "categoria"), ("ux_clientes_nombre", "nombre")]),
    ("🔒 Con otros datos: 'Zoe' ya existe y no se puede repetir (otros datos 1)",
     "!INSERT INTO clientes (nombre, ciudad, edad) VALUES ('Zoe', 'Lima', 1)", [("error",)], TIENDAS[0]),
    ("🔒 Con otros datos: 'Ana' sí cabe, no existe aquí (otros datos 1)",
     "!INSERT INTO clientes (nombre, ciudad, edad) VALUES ('Ana', 'Lima', 1)", [("ok",)], TIENDAS[0]),
    ("🔒 Con otros datos: 'Ana' ya existe (otros datos 3)",
     "!INSERT INTO clientes (nombre, ciudad, edad) VALUES ('Ana', 'Lima', 1)", [("error",)], TIENDAS[2]),
    ("🔒 Los índices no únicos permiten repetir categoría y cliente",
     "!INSERT INTO pedidos (cliente_id, fecha, estado) VALUES (1,'x','y');INSERT INTO pedidos (cliente_id, fecha, estado) VALUES (1,'x','y');"
     "INSERT INTO productos (nombre, categoria, precio, stock) VALUES ('P1','Audio',1,1);"
     "INSERT INTO productos (nombre, categoria, precio, stock) VALUES ('P2','Audio',1,1)", [("ok",)]),
]

# --- 7.2: transacciones. Estado de stock y precio sobre otros datos
for _q, _l in (("SELECT id, stock FROM productos ORDER BY id", "Stock tras la transferencia"),
               ("SELECT id, precio FROM productos ORDER BY id", "Precios tras el ROLLBACK")):
    TESTS["7.2"]["harness"] += hid("7.2", _l, _q, TIENDAS[:2])

# --- 8.1: la vista y la CTE sobre otros datos
TESTS["8.1"]["harness"] += hid("8.1", "La vista da los totales", "SELECT pedido_id, cliente, total FROM v_pedidos_total ORDER BY pedido_id", TIENDAS)
TESTS["8.1"]["harness"] += hid("8.1", "La CTE de quienes gastaron más de 300", "@ultima", TIENDAS)

# --- 8.3: proyecto. Primera visible; el resto ocultas + contenido de las tablas (el reporte debe salir de ellas)
TESTS["8.3"]["harness"] = _hide(TESTS["8.3"]["harness"], 1) + [
    ("🔒 Libros cargados", "SELECT id, titulo, autor_id, precio FROM libros ORDER BY id",
     [(1, "Mapas del viento", 1, 20.0), (2, "La casa de sal", 1, 15.5), (3, "Cien rutas", 2, 30.0), (4, "Un verano corto", 2, 12.0)]),
    ("🔒 Ventas cargadas", "SELECT id, libro_id, cantidad FROM ventas ORDER BY id",
     [(1, 1, 2), (2, 1, 1), (3, 2, 4), (4, 3, 1), (5, 4, 3)]),
    ("🔒 Autores cargados", "SELECT id, nombre FROM autores ORDER BY id", [(1, "Ana Ríos"), (2, "Luis Mora")]),
]
TESTS["8.3"]["strict"] = True   # el reporte debe usar SUM y JOIN (revisión en checks.py): no vale escribirlo a mano

# --- Desafíos D1-D8: casi todo oculto; cada SELECT sobre los datos del enunciado y sobre las otras bases
for _d, _b in (("D1", TIENDAS), ("D2", TIENDAS), ("D3", ESCUELAS), ("D4", TIENDAS), ("D5", TIENDAS)):
    _t = auto(_d, _b, real=True)
    TESTS[_d] = dict(harness=[(_t[0][0][2:].strip(), _t[0][1], _t[0][2])] + _t[1:],
                     requires="tres SELECT en el orden del enunciado")
TESTS["D6"] = dict(strict=True, requires="el guion del programa de puntos: CREATE TABLE, INSERT ... SELECT, UPDATE y DELETE")
TESTS["D6"]["harness"] = (
    hid("D6", "Puntos finales", "SELECT cliente_id, puntos FROM lealtad ORDER BY cliente_id", (None,) + tuple(TIENDAS))
    + [("🔒 La clave foránea rechaza un cliente que no existe", "!INSERT INTO lealtad (cliente_id, puntos) VALUES (999, 5)", [("error",)]),
       ("🔒 Rechaza puntos negativos", "!INSERT INTO lealtad (cliente_id, puntos) VALUES (3, -1)", [("error",)]),
       ("🔒 Los puntos valen 0 por defecto", "!INSERT INTO lealtad (cliente_id) VALUES (3)", [("ok",)])])
TESTS["D7"] = dict(strict=True, requires="índices, dos transacciones confirmadas y una deshecha con ROLLBACK")
_c = ("SELECT m.name, ii.name FROM sqlite_master m, pragma_index_info(m.name) ii WHERE m.type = 'index' AND m.name IN "
      "('idx_detalle_producto','ux_productos_nombre') ORDER BY m.name")
TESTS["D7"]["harness"] = (
    [("Índices sobre las columnas pedidas", _c, [("idx_detalle_producto", "producto_id"), ("ux_productos_nombre", "nombre")])]
    + hid("D7", "Stock tras el cierre", "SELECT id, stock FROM productos ORDER BY id", (None,) + tuple(TIENDAS))
    + hid("D7", "Pedidos que quedan", "SELECT id FROM pedidos ORDER BY id", (None,) + tuple(TIENDAS))
    + hid("D7", "El ROLLBACK dejó detalle intacta", "SELECT COUNT(*), SUM(cantidad) FROM detalle", (None,) + tuple(TIENDAS))
    + [("🔒 Nombre de producto único", "!INSERT INTO productos (nombre, categoria, precio, stock) VALUES ('Laptop', 'x', 1, 1)", [("error",)])])
TESTS["D8"] = dict(strict=True, requires="la vista v_ventas_categoria y dos SELECT (CTE y página 2), en ese orden")
TESTS["D8"]["harness"] = (
    [("La vista existe", "SELECT type FROM sqlite_master WHERE name = 'v_ventas_categoria'", [("view",)])]
    + hid("D8", "Contenido de la vista", "SELECT categoria, unidades, ingresos FROM v_ventas_categoria ORDER BY categoria", (None,) + tuple(TIENDAS))
    + hid("D8", "CTE sobre el promedio", "@1", (None,) + tuple(TIENDAS))
    + hid("D8", "Página 2 del ranking", "@2", (None,) + tuple(TIENDAS)))
