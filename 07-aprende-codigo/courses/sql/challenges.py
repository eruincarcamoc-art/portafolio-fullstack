# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): más difíciles que cualquier misión de su semana, cronometrados y sin
# pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]… (casi todas ocultas 🔒 y sobre bases con
# otros datos, así que una respuesta con valores escritos a mano no pasa).
from .lessons import TIENDA, ESCUELA

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8, setup=TIENDA,
         title="Jefe final: el cazador de gangas",
         statement="""La tienda necesita tres listados para el boletín de ofertas. Escribe **tres consultas, en este orden** (sobre `productos` y `clientes`):

1. `nombre` y `precio` de los productos de las categorías 'Audio', 'Accesorios' o 'Periféricos' (usa `IN`) que tengan stock, cuyo precio esté entre 5 y 50 (ambos incluidos) y cuyo nombre **no** contenga la letra `o` (`NOT LIKE`).
2. `nombre` y `ciudad` de los clientes que tengan la edad desconocida **o** que vivan en 'Lima' o 'Quito' y tengan 30 años o más. Cuidado con los paréntesis.
3. `nombre` de los clientes cuyo nombre tiene **exactamente 4 letras** (te servirá el comodín `_`).

Se prueba con varias tiendas distintas: nada de escribir los resultados a mano.""",
         solution=r'''SELECT nombre, precio
FROM productos
WHERE categoria IN ('Audio', 'Accesorios', 'Periféricos')
  AND stock > 0
  AND precio BETWEEN 5 AND 50
  AND nombre NOT LIKE '%o%';

SELECT nombre, ciudad
FROM clientes
WHERE edad IS NULL OR (ciudad IN ('Lima', 'Quito') AND edad >= 30);

SELECT nombre FROM clientes WHERE nombre LIKE '____';
'''),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8, setup=TIENDA,
         title="Jefe final: el dragón contable",
         statement="""Un dragón guarda su tesoro (la tienda) y exige tres informes. Escribe **tres consultas, en este orden**:

1. `UPPER(nombre)` y `precio` de los productos del 2.º al 4.º más caros (de mayor a menor precio). Usa `LIMIT` con `OFFSET`.
2. Una sola fila de `productos` con: el valor del inventario (suma de `precio * stock`, redondeada a 2 decimales), el precio promedio redondeado a 1 decimal y la longitud del nombre más largo (`MAX(LENGTH(nombre))`), en ese orden.
3. Una sola fila de `clientes` con: cuántos clientes hay, cuántos tienen ciudad, cuántos tienen edad, la edad mínima, la edad máxima y la edad promedio redondeada a 1 decimal, en ese orden. Recuerda cómo tratan los agregados a los NULL.

Se prueba con varias tiendas distintas.""",
         solution=r'''SELECT UPPER(nombre), precio
FROM productos
ORDER BY precio DESC
LIMIT 3 OFFSET 1;

SELECT ROUND(SUM(precio * stock), 2), ROUND(AVG(precio), 1), MAX(LENGTH(nombre))
FROM productos;

SELECT COUNT(*), COUNT(ciudad), COUNT(edad), MIN(edad), MAX(edad), ROUND(AVG(edad), 1)
FROM clientes;
'''),
    dict(id="D3", week=3, minutes=20, attempts=3, min_grade=8, setup=ESCUELA,
         title="Jefe final: el consejo escolar",
         statement="""El consejo de la escuela revisa las notas (`notas`). Escribe **tres consultas, en este orden**:

1. Por `materia_id`: cuántas notas hay, el promedio (2 decimales) y el `rango` (nota máxima menos nota mínima), solo para las materias con rango de **3 o más**, ordenado por promedio de mayor a menor y, en empate, por `materia_id`. Columnas: `materia_id`, `n`, `promedio`, `rango`.
2. Por `estudiante_id`: su promedio (2 decimales), solo de quienes tienen promedio de 7 o más **y** ninguna nota menor que 6, ordenado por `estudiante_id`.
3. Por `estudiante_id`: cuántas notas menores que 6 tiene (`bajas`) y su peor nota (`peor`), solo de quienes tienen al menos una, ordenado por `bajas` de mayor a menor y, en empate, por `estudiante_id`.

Se prueba con varias escuelas distintas.""",
         solution=r'''SELECT materia_id, COUNT(*) AS n, ROUND(AVG(nota), 2) AS promedio, MAX(nota) - MIN(nota) AS rango
FROM notas
GROUP BY materia_id
HAVING MAX(nota) - MIN(nota) >= 3
ORDER BY promedio DESC, materia_id;

SELECT estudiante_id, ROUND(AVG(nota), 2) AS promedio
FROM notas
GROUP BY estudiante_id
HAVING AVG(nota) >= 7 AND MIN(nota) >= 6
ORDER BY estudiante_id;

SELECT estudiante_id, COUNT(*) AS bajas, MIN(nota) AS peor
FROM notas
WHERE nota < 6
GROUP BY estudiante_id
ORDER BY bajas DESC, estudiante_id;
'''),
    dict(id="D4", week=4, minutes=25, attempts=3, min_grade=8, setup=TIENDA,
         title="Jefe final: el contador de la tienda",
         statement="""Fin de mes: el contador pide tres informes que cruzan varias tablas. Escribe **tres consultas, en este orden**:

1. `nombre` de cada cliente y su `gasto` (suma de `precio * cantidad`, redondeada a 2 decimales) en pedidos que **no** estén 'cancelado'. Solo los clientes con gasto, del que más gastó al que menos y, en empate, por nombre.
2. `nombre` de **todos** los productos (hayan vendido o no) y sus `unidades` vendidas en total (0 si nunca se pidió, no NULL; cuenta todos los pedidos), ordenado por unidades de mayor a menor y, en empate, por nombre.
3. Por `categoria`: a cuántos clientes distintos se les ha vendido algo de ella (`COUNT(DISTINCT pedidos.cliente_id)`), con las columnas `categoria` y `compradores`, ordenado por compradores de mayor a menor y, en empate, por categoría.

Se prueba con varias tiendas distintas.""",
         solution=r'''SELECT c.nombre, ROUND(SUM(pr.precio * d.cantidad), 2) AS gasto
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
JOIN detalle d ON d.pedido_id = p.id
JOIN productos pr ON pr.id = d.producto_id
WHERE p.estado <> 'cancelado'
GROUP BY c.id
ORDER BY gasto DESC, c.nombre;

SELECT pr.nombre, COALESCE(SUM(d.cantidad), 0) AS unidades
FROM productos pr
LEFT JOIN detalle d ON d.producto_id = pr.id
GROUP BY pr.id
ORDER BY unidades DESC, pr.nombre;

SELECT pr.categoria, COUNT(DISTINCT p.cliente_id) AS compradores
FROM productos pr
JOIN detalle d ON d.producto_id = pr.id
JOIN pedidos p ON p.id = d.pedido_id
GROUP BY pr.categoria
ORDER BY compradores DESC, pr.categoria;
'''),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8, setup=TIENDA,
         title="Jefe final: el detective de precios",
         statement="""El detective sospecha de precios inflados y clientes raros. Escribe **tres consultas, en este orden**:

1. `nombre`, `categoria` y `precio` de los productos que cuestan **más que el promedio de su propia categoría** (subconsulta que compara con los productos de la misma categoría), ordenado por categoría y nombre.
2. Segmenta a los clientes con `CASE` según `edad`: 'sin dato' si es NULL, 'joven' si es menor de 25, 'adulto' si es menor de 40 y 'senior' en los demás casos. Muestra `segmento` y `cuantos`, ordenado por segmento (alfabético).
3. `nombre` de los clientes que **tienen pedidos pero ninguno entregado**, ordenado por nombre.

Se prueba con varias tiendas distintas.""",
         solution=r'''SELECT nombre, categoria, precio
FROM productos
WHERE precio > (SELECT AVG(p2.precio) FROM productos p2 WHERE p2.categoria = productos.categoria)
ORDER BY categoria, nombre;

SELECT CASE
         WHEN edad IS NULL THEN 'sin dato'
         WHEN edad < 25 THEN 'joven'
         WHEN edad < 40 THEN 'adulto'
         ELSE 'senior'
       END AS segmento,
       COUNT(*) AS cuantos
FROM clientes
GROUP BY segmento
ORDER BY segmento;

SELECT nombre
FROM clientes
WHERE id IN (SELECT cliente_id FROM pedidos)
  AND id NOT IN (SELECT cliente_id FROM pedidos WHERE estado = 'entregado')
ORDER BY nombre;
'''),
    dict(id="D6", week=6, minutes=25, attempts=3, min_grade=8, setup=TIENDA,
         title="Jefe final: el programa de puntos",
         statement="""La tienda lanza un programa de lealtad. Escribe este guion, **en orden**, sin escribir los puntos a mano:

1. Crea la tabla `lealtad` con `cliente_id` (entero, clave primaria, referencia a `clientes(id)`) y `puntos` (entero, obligatorio, **por defecto 0**, que nunca sea negativo con `CHECK`).
2. Con **un solo `INSERT ... SELECT`**, llénala: cada cliente con pedidos 'entregado' recibe 10 puntos por cada pedido entregado.
3. Suma 5 puntos a los clientes que vivan en 'Lima' (y que estén en la tabla).
4. Borra de `lealtad` a quienes quedaron con **menos de 20** puntos.

Se prueba con otras tiendas (otros clientes y pedidos) y con inserciones que deben fallar o funcionar.""",
         solution=r'''CREATE TABLE lealtad (
  cliente_id INTEGER PRIMARY KEY REFERENCES clientes(id),
  puntos INTEGER NOT NULL DEFAULT 0 CHECK (puntos >= 0)
);

INSERT INTO lealtad (cliente_id, puntos)
SELECT cliente_id, COUNT(*) * 10
FROM pedidos
WHERE estado = 'entregado'
GROUP BY cliente_id;

UPDATE lealtad SET puntos = puntos + 5
WHERE cliente_id IN (SELECT id FROM clientes WHERE ciudad = 'Lima');

DELETE FROM lealtad WHERE puntos < 20;
'''),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8, setup=TIENDA,
         title="Jefe final: el cierre de inventario",
         statement="""Es fin de año y hay que cerrar el inventario sin que nada se corrompa. Escribe este guion, **en orden**:

1. Crea el índice `idx_detalle_producto` sobre `detalle(producto_id)` y el índice **único** `ux_productos_nombre` sobre `productos(nombre)`.
2. En **una transacción confirmada**: descuenta de cada producto su `stock` las unidades que aparecen en pedidos 'entregado' (suma de `cantidad`), pero **sin dejar el stock por debajo de 0** (en SQLite, `MAX(a, b)` con dos valores devuelve el mayor). Los productos sin ventas entregadas no cambian.
3. En **otra transacción confirmada**: borra de `pedidos` los de estado 'cancelado'.
4. En **una tercera transacción que deshaces con `ROLLBACK`**: borra todas las filas de `detalle`. Después de ella `detalle` debe seguir intacta.

Se prueba con otras tiendas y con inserciones que deben fallar o funcionar.""",
         solution=r'''CREATE INDEX idx_detalle_producto ON detalle (producto_id);
CREATE UNIQUE INDEX ux_productos_nombre ON productos (nombre);

BEGIN;
UPDATE productos
SET stock = MAX(0, stock - COALESCE((
  SELECT SUM(d.cantidad)
  FROM detalle d
  JOIN pedidos p ON p.id = d.pedido_id
  WHERE d.producto_id = productos.id AND p.estado = 'entregado'
), 0));
COMMIT;

BEGIN;
DELETE FROM pedidos WHERE estado = 'cancelado';
COMMIT;

BEGIN;
DELETE FROM detalle;
ROLLBACK;
'''),
    dict(id="D8", week=8, minutes=25, attempts=3, min_grade=8, setup=TIENDA,
         title="Jefe final: el informe del dueño",
         statement="""El dueño quiere un informe por categoría. Escribe, **en orden**:

1. La vista `v_ventas_categoria` con las columnas `categoria`, `unidades` (suma de `cantidad`) e `ingresos` (suma de `precio * cantidad`, redondeada a 2 decimales), contando solo pedidos que **no** estén 'cancelado'.
2. Una consulta con **CTE** (`WITH`) sobre la vista: `categoria`, `ingresos` y `porcentaje` (ingresos de la categoría sobre el total de ingresos de todas, por 100, redondeado a 1 decimal), solo de las categorías cuyos ingresos superan el **promedio** de ingresos entre categorías, de mayor a menor ingreso.
3. La **página 2** (2 por página) del ranking de todas las categorías por ingresos de mayor a menor (en empate, por categoría): `categoria` y `unidades`.

Se prueba con otras tiendas.""",
         solution=r'''CREATE VIEW v_ventas_categoria AS
SELECT pr.categoria,
       SUM(d.cantidad) AS unidades,
       ROUND(SUM(pr.precio * d.cantidad), 2) AS ingresos
FROM detalle d
JOIN productos pr ON pr.id = d.producto_id
JOIN pedidos p ON p.id = d.pedido_id
WHERE p.estado <> 'cancelado'
GROUP BY pr.categoria;

WITH total AS (
  SELECT SUM(ingresos) AS t, AVG(ingresos) AS prom FROM v_ventas_categoria
)
SELECT v.categoria, v.ingresos, ROUND(v.ingresos * 100.0 / total.t, 1) AS porcentaje
FROM v_ventas_categoria v, total
WHERE v.ingresos > total.prom
ORDER BY v.ingresos DESC;

SELECT categoria, unidades
FROM v_ventas_categoria
ORDER BY ingresos DESC, categoria
LIMIT 2 OFFSET 2;
'''),
]
