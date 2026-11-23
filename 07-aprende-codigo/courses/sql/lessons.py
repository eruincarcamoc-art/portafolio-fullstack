# -*- coding: utf-8 -*-
# Fuente única del curso de SQL (SQLite). Cada lección trae en `setup` las tablas ocultas que el estudiante consulta.
# Las salidas de ejemplo se generan con:  py -3 tools/generar_salidas.py sql

WEEKS = [
    (1, "Primeras consultas", "SELECT, WHERE y los operadores para filtrar filas."),
    (2, "Ordenar y resumir", "ORDER BY, LIMIT, funciones y agregados como COUNT, SUM y AVG."),
    (3, "Agrupar datos", "GROUP BY y HAVING para sacar estadísticas por categoría."),
    (4, "Unir tablas", "INNER JOIN y LEFT JOIN: combinar varias tablas en una sola consulta."),
    (5, "Subconsultas y CASE", "Consultas dentro de consultas y decisiones con CASE."),
    (6, "Modificar datos y diseñar tablas", "INSERT, UPDATE, DELETE, CREATE TABLE y restricciones."),
    (7, "Índices y transacciones", "Consultas rápidas con índices y cambios seguros con transacciones."),
    (8, "Vistas, CTE y proyecto", "Vistas, WITH, consultas para un backend y el diseño de una tienda completa."),
]

# Base 1: una tienda en línea. Todas las lecciones de tienda parten de estos mismos datos.
TIENDA = r'''CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, ciudad TEXT, edad INTEGER);
CREATE TABLE productos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, categoria TEXT, precio REAL NOT NULL, stock INTEGER NOT NULL);
CREATE TABLE pedidos (id INTEGER PRIMARY KEY, cliente_id INTEGER REFERENCES clientes(id), fecha TEXT, estado TEXT);
CREATE TABLE detalle (pedido_id INTEGER, producto_id INTEGER, cantidad INTEGER);
INSERT INTO clientes VALUES (1,'Ana','Lima',28),(2,'Bruno','Quito',35),(3,'Carla','Lima',22),(4,'Diego','Bogotá',41),
  (5,'Elena','Quito',30),(6,'Fabio','Lima',19),(7,'Gina','Bogotá',NULL),(8,'Hugo',NULL,52);
INSERT INTO productos VALUES (1,'Teclado','Periféricos',25.0,40),(2,'Ratón','Periféricos',12.5,0),(3,'Monitor','Pantallas',180.0,8),
  (4,'Laptop','Computadoras',750.0,5),(5,'Auriculares','Audio',45.0,25),(6,'Parlante','Audio',60.0,12),
  (7,'Cable HDMI','Accesorios',6.0,100),(8,'Webcam','Periféricos',38.5,15),(9,'Mochila','Accesorios',29.9,30),
  (10,'Tablet','Computadoras',320.0,0);
INSERT INTO pedidos VALUES (1,1,'2026-01-05','entregado'),(2,1,'2026-02-10','entregado'),(3,2,'2026-02-14','enviado'),
  (4,3,'2026-03-01','entregado'),(5,4,'2026-03-05','cancelado'),(6,5,'2026-03-20','entregado'),(7,2,'2026-04-02','pendiente'),
  (8,4,'2026-04-15','enviado'),(9,1,'2026-05-01','pendiente'),(10,5,'2026-05-09','entregado');
INSERT INTO detalle VALUES (1,1,1),(1,7,2),(2,5,1),(3,4,1),(3,8,1),(4,2,2),(4,7,3),(5,3,1),(6,6,2),(6,9,1),(7,1,2),
  (8,10,1),(8,5,2),(9,9,3),(9,7,5),(10,3,1),(10,5,1);
'''

# Base 2: una escuela.
ESCUELA = r'''CREATE TABLE estudiantes (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, grado INTEGER);
CREATE TABLE materias (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE notas (estudiante_id INTEGER, materia_id INTEGER, nota REAL);
INSERT INTO estudiantes VALUES (1,'Lucía',10),(2,'Mateo',10),(3,'Sofía',11),(4,'Daniel',11),(5,'Valeria',10),(6,'Andrés',11);
INSERT INTO materias VALUES (1,'Matemáticas'),(2,'Historia'),(3,'Química');
INSERT INTO notas VALUES (1,1,9.0),(1,2,8.0),(1,3,7.5),(2,1,6.0),(2,2,7.0),(2,3,5.5),(3,1,9.5),(3,2,9.0),(3,3,8.5),
  (4,1,5.0),(4,2,6.5),(4,3,6.0),(5,1,8.0),(5,2,8.5),(5,3,9.0),(6,1,7.0),(6,2,4.5);
'''

LESSONS = []


def L(**kw):
    LESSONS.append(kw)


# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Tu primer SELECT", setup=TIENDA,
  ideas=[
    "SQL es el idioma para hablar con bases de datos. Una base de datos guarda la información en **tablas**: filas (cada registro) y columnas (cada dato).",
    "En estas lecciones tienes una tienda en línea con las tablas `clientes` (id, nombre, ciudad, edad), `productos` (id, nombre, categoria, precio, stock), `pedidos` y `detalle`. Ya están creadas y llenas; solo las consultas.",
    "`SELECT columnas FROM tabla;` pide columnas de una tabla. Separa varias columnas con comas. Cada sentencia termina en `;`.",
    "Con `SELECT *` pides todas las columnas. Y `AS` le pone un apodo (alias) a una columna en el resultado.",
    "Los comentarios empiezan con `--`. SQL no distingue mayúsculas de minúsculas en las palabras clave, pero la costumbre es escribirlas en MAYÚSCULAS.",
  ],
  code=r'''-- Todas las columnas de clientes
SELECT * FROM clientes;

-- Solo algunas columnas, con un alias
SELECT nombre, precio AS precio_unitario FROM productos;
''',
  exercise="De todos los clientes (tabla `clientes`) muestra, en este orden: su `nombre` con el alias `cliente`, su `ciudad` y su edad del próximo año (`edad + 1`) con el alias `proxima_edad`. Escribe una sola consulta que termine en `;`.",
  solution=r'''SELECT nombre AS cliente, ciudad, edad + 1 AS proxima_edad FROM clientes;
''',
  quiz=[
    ("¿Qué hace `SELECT nombre FROM clientes;`?",
     ["Borra la columna nombre", "Muestra la columna nombre de todas las filas de clientes", "Crea una tabla llamada nombre", "Cambia todos los nombres"], 1,
     "`SELECT` solo lee: no modifica nada. Pide la columna `nombre` de cada fila de `clientes`."),
    ("¿Para qué sirve `AS` en `SELECT precio AS p`?",
     ["Para ordenar", "Para filtrar", "Para ponerle otro nombre a la columna en el resultado", "Para sumar"], 2,
     "`AS` crea un alias: la columna se muestra con el nombre que elijas, sin cambiar la tabla."),
    ('¿Qué muestra `SELECT edad + 1 AS siguiente FROM clientes;` para Gina, que no tiene edad (NULL)?',
     ['0', '1', 'NULL', 'Un error'], 2,
     'Cualquier operación aritmética con NULL da NULL: un dato desconocido más 1 sigue siendo desconocido.'),
  ])

L(week=1, id="1.2", title="Filtrar con WHERE", setup=TIENDA,
  ideas=[
    "`WHERE` deja pasar solo las filas que cumplen una condición: `SELECT nombre FROM productos WHERE precio < 20;`.",
    "Comparaciones: `=` (ojo, un solo igual), `<>` o `!=` (distinto), `<`, `<=`, `>`, `>=`.",
    "Combina condiciones con `AND` (deben cumplirse las dos), `OR` (basta una) y `NOT` (niega). Usa paréntesis cuando mezcles `AND` con `OR`.",
    "Los textos van entre **comillas simples**: `WHERE ciudad = 'Lima'`. Las comillas dobles son para nombres de columnas, no para textos.",
    "Las columnas de la tienda: `productos(id, nombre, categoria, precio, stock)`. Un producto con `stock = 0` está agotado.",
  ],
  code=r'''SELECT nombre, precio FROM productos WHERE categoria = 'Audio';

SELECT nombre, stock FROM productos WHERE stock = 0 OR precio > 500;
''',
  exercise="Muestra el `nombre` y el `precio` de los productos que tienen stock (mayor que 0) **y** cuestan 30 o menos. Una sola consulta.",
  solution=r'''SELECT nombre, precio
FROM productos
WHERE stock > 0 AND precio <= 30;
''',
  quiz=[
    ("¿Cuál es la condición correcta para productos de la categoría Audio?",
     ["WHERE categoria == Audio", "WHERE categoria = 'Audio'", "WHERE categoria = \"Audio\" AND", "WHERE categoria IS Audio;;"], 1,
     "En SQL la igualdad es un solo `=` y los textos van entre comillas simples."),
    ("`WHERE a > 1 OR b > 1` devuelve las filas donde...",
     ["se cumplen las dos condiciones", "se cumple al menos una", "no se cumple ninguna", "a y b son iguales"], 1,
     "`OR` basta con que una de las condiciones sea verdadera."),
    ('¿Qué productos deja pasar `WHERE NOT (precio > 20 OR stock = 0)`?',
     ['Los de precio 20 o menos y con stock', 'Los de precio mayor que 20 y sin stock', 'Los baratos o los agotados', 'Todos los productos'], 0,
     '`NOT (A OR B)` equivale a `NOT A AND NOT B`: precio no mayor que 20 y stock distinto de 0.'),
  ])

L(week=1, id="1.3", title="IN, BETWEEN, LIKE y NULL", setup=TIENDA,
  ideas=[
    "`IN ('Lima', 'Quito')` es un `OR` abreviado: la columna debe ser uno de esos valores. `BETWEEN 20 AND 40` incluye ambos extremos.",
    "`LIKE` busca patrones en texto: `%` significa cualquier cantidad de caracteres y `_` exactamente uno. `'A%'` empieza con A; `'%a'` termina en a; `'%on%'` contiene on.",
    "En SQLite, `LIKE` no distingue mayúsculas de minúsculas para las letras ASCII (sin tildes).",
    "`NULL` significa *dato desconocido o ausente*. No es cero ni texto vacío. No se compara con `=`: se pregunta con `IS NULL` o `IS NOT NULL`.",
    "En `clientes`, Gina no tiene `edad` y Hugo no tiene `ciudad`: son `NULL`.",
  ],
  code=r'''SELECT nombre, ciudad FROM clientes WHERE ciudad IN ('Lima', 'Bogotá');

SELECT nombre, edad FROM clientes WHERE edad BETWEEN 20 AND 30;

SELECT nombre FROM clientes WHERE nombre LIKE 'E%';

SELECT nombre FROM clientes WHERE edad IS NULL;
''',
  exercise="Escribe **tres** consultas, en este orden, que muestren solo `nombre` de `clientes`: (1) los que viven en 'Lima' o 'Quito' (usa `IN`) y tienen entre 25 y 40 años (usa `BETWEEN`); (2) los que no tienen `edad` o no tienen `ciudad` (usa `IS NULL`); (3) los cuyo nombre termina en la letra a (usa `LIKE`).",
  solution=r'''SELECT nombre FROM clientes
WHERE ciudad IN ('Lima', 'Quito') AND edad BETWEEN 25 AND 40;

SELECT nombre FROM clientes WHERE edad IS NULL OR ciudad IS NULL;

SELECT nombre FROM clientes WHERE nombre LIKE '%a';
''',
  quiz=[
    ("¿Cómo preguntas si la edad no existe?",
     ["WHERE edad = NULL", "WHERE edad == 0", "WHERE edad IS NULL", "WHERE edad = ''"], 2,
     "NULL no se compara con `=`: cualquier comparación con NULL da desconocido. Se usa `IS NULL`."),
    ("¿Qué nombres encuentra `LIKE 'M%a'`?",
     ["Los que contienen M y a en cualquier parte", "Los que empiezan con M y terminan en a", "Solo nombres de 3 letras", "Los que empiezan con a"], 1,
     "El `%` reemplaza cualquier tramo de texto: fija la M al inicio y la a al final."),
    ("¿Qué hace `WHERE ciudad <> 'Lima'` con Hugo, cuya ciudad es NULL?",
     ['Hugo aparece, porque NULL no es Lima', 'Hugo no aparece: comparar con NULL da desconocido', 'Da un error por el NULL', 'Solo aparece Hugo'], 1,
     'Cualquier comparación con NULL no es verdadera; para incluirlo hay que añadir `OR ciudad IS NULL`.'),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="Ordenar y limitar", setup=TIENDA,
  ideas=[
    "Sin `ORDER BY` el orden de las filas no está garantizado. Si el orden importa, pídelo siempre.",
    "`ORDER BY precio` ordena de menor a mayor (`ASC`, el valor por defecto); `ORDER BY precio DESC` de mayor a menor.",
    "Puedes ordenar por varias columnas: `ORDER BY ciudad, nombre DESC` ordena por ciudad y, dentro de cada ciudad, por nombre de Z a A.",
    "`LIMIT n` devuelve solo las primeras n filas. Con `ORDER BY` obtienes rankings: los 3 más caros, los 5 más nuevos...",
    "En SQLite los `NULL` se consideran los más pequeños: aparecen primero con `ASC` y al final con `DESC`.",
  ],
  code=r'''SELECT nombre, precio FROM productos ORDER BY precio DESC;

SELECT nombre, precio FROM productos ORDER BY precio LIMIT 2;
''',
  exercise="Escribe dos consultas en este orden: (1) `nombre` y `precio` de los 3 productos más caros, del más caro al más barato; (2) `nombre` y `ciudad` de `clientes` ordenados por `ciudad` y, dentro de cada ciudad, por `nombre` de Z a A, mostrando solo las primeras 4 filas.",
  solution=r'''SELECT nombre, precio FROM productos ORDER BY precio DESC LIMIT 3;

SELECT nombre, ciudad FROM clientes ORDER BY ciudad, nombre DESC LIMIT 4;
''',
  quiz=[
    ("¿Cómo obtienes los 5 productos más baratos?",
     ["ORDER BY precio DESC LIMIT 5", "ORDER BY precio LIMIT 5", "LIMIT 5 ORDER BY precio", "WHERE precio = 5"], 1,
     "Orden ascendente (el predeterminado) y luego `LIMIT 5`. `LIMIT` va al final."),
    ("Sin `ORDER BY`, ¿en qué orden salen las filas?",
     ["Siempre por id", "Alfabético", "En un orden no garantizado", "Del más reciente al más antiguo"], 2,
     "Si no lo pides, SQL no promete ningún orden. No dependas de la casualidad."),
    ('¿Cómo ordena `ORDER BY ciudad DESC, nombre`?',
     ['Ciudad de Z a A y, dentro de cada ciudad, nombre de A a Z', 'Todo de Z a A', 'Ciudad de A a Z y nombre de Z a A', 'Solo por nombre'], 0,
     'Cada criterio lleva su propio `DESC`; sin él, el orden es ascendente.'),
  ])

L(week=2, id="2.2", title="Funciones y agregados", setup=TIENDA,
  ideas=[
    "Las **funciones de agregado** resumen muchas filas en un valor: `COUNT`, `SUM`, `AVG`, `MIN` y `MAX`.",
    "`COUNT(*)` cuenta filas. `COUNT(edad)` cuenta solo las filas donde `edad` no es `NULL`. Todos los agregados ignoran los `NULL`.",
    "Un `SELECT` con agregados y sin `GROUP BY` devuelve **una sola fila**.",
    "`ROUND(x, 2)` redondea a 2 decimales. Funciones de texto útiles: `UPPER`, `LOWER`, `LENGTH` y `||` para unir textos.",
    "Con `AS` le das nombre legible a cada resultado: `SELECT COUNT(*) AS total FROM productos;`.",
  ],
  code=r'''SELECT COUNT(*) AS filas, COUNT(edad) AS con_edad FROM clientes;

SELECT MIN(precio), MAX(precio), ROUND(AVG(precio), 2) FROM productos;

SELECT nombre || ' vive en ' || ciudad AS frase FROM clientes WHERE id = 2;
''',
  exercise="Escribe dos consultas: (1) una sola fila de `productos` con el total de productos, la suma de `stock`, el precio promedio redondeado a 2 decimales, el precio mínimo y el precio máximo (en ese orden); (2) el nombre en mayúsculas (`UPPER`) y su longitud (`LENGTH`) del cliente con `id` 4.",
  solution=r'''SELECT COUNT(*), SUM(stock), ROUND(AVG(precio), 2), MIN(precio), MAX(precio)
FROM productos;

SELECT UPPER(nombre), LENGTH(nombre) FROM clientes WHERE id = 4;
''',
  quiz=[
    ("¿Qué diferencia hay entre `COUNT(*)` y `COUNT(edad)`?",
     ["Ninguna", "`COUNT(edad)` no cuenta las filas con edad NULL", "`COUNT(*)` no cuenta nada", "`COUNT(edad)` suma las edades"], 1,
     "`COUNT(columna)` ignora los NULL; la versión con asterisco cuenta todas las filas."),
    ("¿Qué devuelve `SELECT AVG(precio) FROM productos;`?",
     ["Una fila por producto", "Una sola fila con el promedio", "El precio más alto", "Un error"], 1,
     "Un agregado sin `GROUP BY` resume toda la tabla en una fila."),
    ('¿Qué devuelve `SELECT ROUND(2.5678, 1);`?',
     ['2.5', '2.6', '2.57', '3.0'], 1,
     '`ROUND(x, 1)` deja un decimal y redondea (no recorta): 2.5678 pasa a 2.6.'),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="GROUP BY", setup=TIENDA,
  ideas=[
    "`GROUP BY columna` forma un grupo por cada valor distinto y calcula los agregados **por grupo**: ventas por ciudad, productos por categoría.",
    "Regla de oro: en el `SELECT` solo van las columnas del `GROUP BY` y funciones de agregado.",
    "`SELECT categoria, COUNT(*) FROM productos GROUP BY categoria;` da una fila por categoría con su cantidad de productos.",
    "`ORDER BY` va después de `GROUP BY` y puede ordenar por un alias: `ORDER BY total DESC`.",
    "`SELECT DISTINCT columna` es la forma corta de obtener los valores sin repetir.",
  ],
  code=r'''SELECT categoria, COUNT(*) AS productos, MAX(precio) AS el_mas_caro
FROM productos
GROUP BY categoria
ORDER BY categoria;

SELECT DISTINCT ciudad FROM clientes ORDER BY ciudad;
''',
  exercise="Escribe dos consultas: (1) por cada `categoria` de `productos`, la categoría, cuántos productos tiene y el precio promedio redondeado a 2 decimales, ordenado por categoría; (2) por cada `estado` de `pedidos`, el estado y cuántos pedidos tiene, ordenado por estado.",
  solution=r'''SELECT categoria, COUNT(*) AS n, ROUND(AVG(precio), 2) AS promedio
FROM productos
GROUP BY categoria
ORDER BY categoria;

SELECT estado, COUNT(*) AS pedidos
FROM pedidos
GROUP BY estado
ORDER BY estado;
''',
  quiz=[
    ("¿Qué hace `GROUP BY ciudad`?",
     ["Ordena por ciudad", "Forma un grupo por cada ciudad distinta para resumirlo", "Borra las ciudades repetidas", "Filtra una ciudad"], 1,
     "Agrupa las filas con el mismo valor para que los agregados se calculen por grupo."),
    ("¿Cuántas filas devuelve `SELECT categoria, COUNT(*) FROM productos GROUP BY categoria` si hay 5 categorías?",
     ["1", "5", "Tantas como productos", "0"], 1,
     "Una fila por grupo."),
    ('Con `GROUP BY categoria`, ¿qué columnas deben ir en el `SELECT` sin función agregada?',
     ['Cualquiera: nombre, precio...', 'Solo la columna de agrupación (o las que dependen de ella)', 'Ninguna', 'Solo las numéricas'], 1,
     'Una columna que no está agrupada ni agregada tiene varios valores por grupo; SQLite elegiría uno al azar sin avisar.'),
  ])

L(week=3, id="3.2", title="HAVING", setup=ESCUELA,
  ideas=[
    "Ahora usamos otra base: una escuela con `estudiantes(id, nombre, grado)`, `materias(id, nombre)` y `notas(estudiante_id, materia_id, nota)`.",
    "`WHERE` filtra **filas antes** de agrupar; `HAVING` filtra **grupos después** de agrupar. Por eso `HAVING` sí puede usar `AVG`, `COUNT`, `SUM`...",
    "El orden lógico es: `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, `ORDER BY`, `LIMIT`.",
    "Ejemplo: estudiantes con 3 o más notas: `SELECT estudiante_id, COUNT(*) FROM notas GROUP BY estudiante_id HAVING COUNT(*) >= 3;`.",
    "Puedes combinar los dos: primero `WHERE` descarta filas, luego se agrupa y `HAVING` descarta grupos.",
  ],
  code=r'''SELECT estudiante_id, COUNT(*) AS cuantas
FROM notas
GROUP BY estudiante_id
HAVING COUNT(*) >= 3
ORDER BY estudiante_id;
''',
  exercise="Escribe dos consultas sobre `notas`: (1) por `estudiante_id`, su promedio de `nota` redondeado a 2 decimales, solo para quienes tienen promedio de 7 o más, ordenado por `estudiante_id`; (2) por `materia_id`, cuántas notas de 6 o más hay (`WHERE nota >= 6`), mostrando solo las materias con al menos 5 de esas notas, ordenado por `materia_id`.",
  solution=r'''SELECT estudiante_id, ROUND(AVG(nota), 2) AS promedio
FROM notas
GROUP BY estudiante_id
HAVING AVG(nota) >= 7
ORDER BY estudiante_id;

SELECT materia_id, COUNT(*) AS aprobadas
FROM notas
WHERE nota >= 6
GROUP BY materia_id
HAVING COUNT(*) >= 5
ORDER BY materia_id;
''',
  quiz=[
    ("¿Cuándo usas `HAVING` y no `WHERE`?",
     ["Cuando filtras por una columna de texto", "Cuando filtras por el resultado de un agregado", "Nunca, son iguales", "Cuando ordenas"], 1,
     "`WHERE` actúa antes de agrupar, así que no ve los agregados; `HAVING` actúa sobre los grupos ya calculados."),
    ("¿Qué se ejecuta primero?",
     ["HAVING", "WHERE", "ORDER BY", "SELECT"], 1,
     "El orden lógico es FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY."),
    ('¿Qué falla en `SELECT materia_id FROM notas WHERE AVG(nota) > 7 GROUP BY materia_id;`?',
     ['Falta el ORDER BY', 'AVG no puede ir en WHERE: el filtro por agregado va en HAVING', 'GROUP BY debe ir antes de WHERE', 'AVG necesita ROUND'], 1,
     '`WHERE` filtra filas antes de agrupar y aún no hay promedios; `HAVING` actúa sobre los grupos.'),
  ])

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="INNER JOIN", setup=TIENDA,
  ideas=[
    "Los datos viven en tablas separadas y se enlazan con **claves**: `pedidos.cliente_id` apunta a `clientes.id`. `JOIN` las une en un solo resultado.",
    "`FROM pedidos p JOIN clientes c ON c.id = p.cliente_id` junta cada pedido con su cliente. `p` y `c` son alias de tabla.",
    "`JOIN` es lo mismo que `INNER JOIN`: solo salen las filas que tienen pareja en ambas tablas.",
    "Con varias tablas, antepón el alias a las columnas (`c.nombre`) para evitar ambigüedad cuando dos tablas comparten un nombre como `id`.",
    "Puedes encadenar uniones: `detalle` conecta `pedidos` con `productos` (columnas `pedido_id`, `producto_id`, `cantidad`).",
  ],
  code=r'''SELECT p.id, c.nombre, p.estado
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
WHERE p.estado = 'pendiente'
ORDER BY p.id;
''',
  exercise="Escribe dos consultas: (1) el `id` de cada pedido, el `nombre` de su cliente y su `estado`, ordenado por el id del pedido; (2) el `nombre` del producto, la `cantidad` y el `subtotal` (`precio * cantidad`) de lo que contiene el pedido número 3 (une `detalle` con `productos`), ordenado por nombre del producto.",
  solution=r'''SELECT p.id, c.nombre, p.estado
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
ORDER BY p.id;

SELECT pr.nombre, d.cantidad, pr.precio * d.cantidad AS subtotal
FROM detalle d
JOIN productos pr ON pr.id = d.producto_id
WHERE d.pedido_id = 3
ORDER BY pr.nombre;
''',
  quiz=[
    ("¿Qué hace la parte `ON c.id = p.cliente_id`?",
     ["Ordena los resultados", "Dice cómo se emparejan las filas de las dos tablas", "Filtra los clientes de Lima", "Crea una clave"], 1,
     "`ON` es la condición de unión: qué columna de una tabla coincide con qué columna de la otra."),
    ("Un `INNER JOIN` entre clientes y pedidos, ¿incluye a los clientes sin pedidos?",
     ["Sí, con valores NULL", "No, solo los que tienen pedidos", "Solo si usas ORDER BY", "Da error"], 1,
     "Solo salen filas con pareja en ambas tablas. Para incluir a los demás se usa `LEFT JOIN`."),
    ('Si un pedido apunta a un `cliente_id` que no existe en `clientes`, ¿qué hace el `INNER JOIN` con ese pedido?',
     ['Lo muestra con el nombre en NULL', 'Lo deja fuera del resultado', 'Da un error', 'Lo muestra con el nombre vacío'], 1,
     'Un `INNER JOIN` solo conserva las filas que tienen pareja en las dos tablas.'),
  ])

L(week=4, id="4.2", title="LEFT JOIN", setup=TIENDA,
  ideas=[
    "`LEFT JOIN` conserva **todas** las filas de la tabla izquierda; si no hay pareja a la derecha, las columnas de la derecha salen `NULL`.",
    "Sirve para preguntas del tipo \"incluso los que no tienen...\": clientes con o sin pedidos.",
    "`COUNT(p.id)` cuenta solo los pedidos reales (ignora NULL), así un cliente sin pedidos da 0. Con `COUNT(` y un asterisco darías 1 por la fila vacía.",
    "Para encontrar los huérfanos: `LEFT JOIN ... WHERE p.id IS NULL` deja solo las filas sin pareja.",
    "Puedes combinar `LEFT JOIN`, `GROUP BY` y `ORDER BY` en una misma consulta.",
  ],
  code=r'''SELECT c.nombre, p.id AS pedido
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
WHERE c.id IN (1, 6)
ORDER BY c.nombre, p.id;
''',
  exercise="Escribe dos consultas: (1) por cada cliente (todos, incluso sin pedidos), su `nombre` y cuántos pedidos tiene (`COUNT(p.id)`), agrupado por `c.id` y ordenado por `nombre`; (2) solo el `nombre` de los clientes que no tienen ningún pedido, ordenado por nombre.",
  solution=r'''SELECT c.nombre, COUNT(p.id) AS pedidos
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.id
ORDER BY c.nombre;

SELECT c.nombre
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
WHERE p.id IS NULL
ORDER BY c.nombre;
''',
  quiz=[
    ("¿Qué muestra un `LEFT JOIN` para una fila de la izquierda sin pareja?",
     ["Nada, la descarta", "La fila con NULL en las columnas de la derecha", "Un error", "Un cero"], 1,
     "Eso lo diferencia del `INNER JOIN`: la fila izquierda se conserva siempre."),
    ("¿Cómo encuentras clientes que nunca han comprado?",
     ["INNER JOIN y WHERE p.id = 0", "LEFT JOIN y WHERE p.id IS NULL", "GROUP BY cliente", "ORDER BY pedidos"], 1,
     "Tras el `LEFT JOIN`, los clientes sin pedidos tienen `p.id` en NULL."),
    ("¿Qué efecto tiene añadir `WHERE p.estado = 'entregado'` a un `LEFT JOIN pedidos p`?",
     ['Ninguno', 'Descarta a los clientes sin pedidos, como si fuera un INNER JOIN', 'Duplica filas', 'Da un error'], 1,
     'Los clientes sin pedido tienen `p.estado` en NULL y el `WHERE` los elimina; el filtro debería ir en el `ON`.'),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="Subconsultas", setup=TIENDA,
  ideas=[
    "Una **subconsulta** es un `SELECT` dentro de otro, entre paréntesis. Se ejecuta primero y su resultado alimenta a la consulta de fuera.",
    "Subconsulta **escalar** (una fila, una columna) se usa como un valor: `WHERE precio > (SELECT AVG(precio) FROM productos)`.",
    "Subconsulta con `IN` devuelve una lista: `WHERE id IN (SELECT cliente_id FROM pedidos WHERE estado = 'pendiente')`.",
    "Es la forma de responder preguntas en dos pasos sin saber el dato de antemano: \"los más caros que el promedio\".",
    "Muchas subconsultas también se pueden escribir con `JOIN`; usa la que te resulte más clara.",
  ],
  code=r'''SELECT nombre, precio
FROM productos
WHERE precio > (SELECT AVG(precio) FROM productos)
ORDER BY precio DESC;
''',
  exercise="Escribe dos consultas: (1) `nombre` y `precio` de los productos más baratos que la Webcam (usa una subconsulta que busque el precio de 'Webcam'), ordenados por nombre; (2) `nombre` de los clientes que tienen algún pedido con estado 'pendiente' (usa `IN` con una subconsulta), ordenados por nombre.",
  solution=r'''SELECT nombre, precio
FROM productos
WHERE precio < (SELECT precio FROM productos WHERE nombre = 'Webcam')
ORDER BY nombre;

SELECT nombre
FROM clientes
WHERE id IN (SELECT cliente_id FROM pedidos WHERE estado = 'pendiente')
ORDER BY nombre;
''',
  quiz=[
    ("¿Qué es una subconsulta escalar?",
     ["Una que devuelve una sola fila y una sola columna", "Una que ordena", "Una que borra filas", "Una con GROUP BY"], 0,
     "Devuelve un único valor, así que puedes usarla donde iría un número o un texto."),
    ("¿Qué operador usas para comparar con una lista que devuelve una subconsulta?",
     ["BETWEEN", "IN", "LIKE", "AS"], 1,
     "`columna IN (SELECT ...)` es verdadero si el valor aparece en la lista."),
    ('Si algún `cliente_id` de `pedidos` fuera NULL, ¿qué devuelve `WHERE id NOT IN (SELECT cliente_id FROM pedidos)`?',
     ['Los clientes sin pedidos', 'Ninguna fila', 'Todos los clientes', 'Un error'], 1,
     'Con un NULL en la lista, `NOT IN` nunca llega a ser verdadero. Se evita filtrando `WHERE cliente_id IS NOT NULL` en la subconsulta.'),
  ])

L(week=5, id="5.2", title="CASE: decidir dentro de la consulta", setup=TIENDA,
  ideas=[
    "`CASE WHEN condición THEN valor ... ELSE otro END` es el `if` de SQL: calcula un valor distinto según la condición.",
    "Se evalúan los `WHEN` de arriba abajo y gana el primero verdadero. Si ninguno lo es, se usa `ELSE` (o `NULL` si falta).",
    "Sirve para etiquetar datos: 'agotado', 'poco stock', 'disponible'. Se escribe en el `SELECT` y se le pone un alias con `AS`.",
    "Dentro de un agregado cuenta condicionalmente: `SUM(CASE WHEN estado = 'entregado' THEN 1 ELSE 0 END)` cuenta los entregados.",
    "Recuerda cerrar siempre con `END`.",
  ],
  code=r'''SELECT nombre,
       CASE WHEN precio >= 100 THEN 'caro' ELSE 'accesible' END AS gama
FROM productos
ORDER BY nombre;
''',
  exercise="Escribe dos consultas: (1) `nombre` de cada producto y una columna con 'agotado' si `stock` es 0, 'poco' si es menor que 10 y 'disponible' en los demás casos, ordenado por nombre; (2) una sola fila de `pedidos` con cuántos pedidos están 'entregado' y cuántos 'pendiente' (usa `SUM` con `CASE`).",
  solution=r'''SELECT nombre,
       CASE
         WHEN stock = 0 THEN 'agotado'
         WHEN stock < 10 THEN 'poco'
         ELSE 'disponible'
       END AS disponibilidad
FROM productos
ORDER BY nombre;

SELECT SUM(CASE WHEN estado = 'entregado' THEN 1 ELSE 0 END) AS entregados,
       SUM(CASE WHEN estado = 'pendiente' THEN 1 ELSE 0 END) AS pendientes
FROM pedidos;
''',
  quiz=[
    ("¿Con qué palabra termina una expresión `CASE`?",
     ["STOP", "END", "ENDIF", "CLOSE"], 1,
     "`CASE ... END`. Sin el `END` hay error de sintaxis."),
    ("En un `CASE` con dos `WHEN` verdaderos, ¿cuál se usa?",
     ["El último", "El primero que se cumple, de arriba abajo", "Los dos", "Ninguno"], 1,
     "Por eso se ponen primero las condiciones más específicas."),
    ("¿Qué da `CASE WHEN stock < 10 THEN 'poco' WHEN stock = 0 THEN 'agotado' ELSE 'ok' END` con stock 0?",
     ['agotado', 'poco', 'ok', 'NULL'], 1,
     'Se usa el primer `WHEN` que se cumple y 0 < 10 ya es verdadero: el orden importa.'),
  ])

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="INSERT, UPDATE y DELETE", setup=TIENDA,
  ideas=[
    "`INSERT INTO tabla (col1, col2) VALUES (v1, v2);` agrega una fila. Nombra siempre las columnas: así no dependes de su orden.",
    "`UPDATE tabla SET col = valor WHERE condición;` modifica filas. **Sin `WHERE` cambia todas las filas.**",
    "`DELETE FROM tabla WHERE condición;` borra filas. Sin `WHERE` vacía la tabla entera. Antes de borrar, prueba la condición con un `SELECT`.",
    "Aquí cada sentencia imprime cuántas filas afectó. Si dice 0 filas, tu `WHERE` no encontró nada.",
    "Las columnas con `PRIMARY KEY` entera (como `id`) se llenan solas si no las indicas.",
  ],
  code=r'''INSERT INTO productos (nombre, categoria, precio, stock) VALUES ('Alfombrilla', 'Accesorios', 8.0, 50);

UPDATE productos SET precio = 9.5 WHERE nombre = 'Alfombrilla';

SELECT id, nombre, precio FROM productos WHERE nombre = 'Alfombrilla';

DELETE FROM productos WHERE nombre = 'Alfombrilla';
''',
  exercise="Con tres sentencias: (1) inserta en `clientes` a 'Iris', ciudad 'Lima', edad 33 (nombra las columnas `nombre, ciudad, edad`); (2) suma 10 al `stock` del producto con `id` 2; (3) borra de `pedidos` los de `estado` 'cancelado'.",
  solution=r'''INSERT INTO clientes (nombre, ciudad, edad) VALUES ('Iris', 'Lima', 33);

UPDATE productos SET stock = stock + 10 WHERE id = 2;

DELETE FROM pedidos WHERE estado = 'cancelado';
''',
  quiz=[
    ("¿Qué pasa con `UPDATE productos SET precio = 0;`?",
     ["Solo cambia el primer producto", "Cambia el precio de todos los productos", "Da error por falta de WHERE", "No hace nada"], 1,
     "Sin `WHERE`, `UPDATE` afecta todas las filas. Es el error clásico."),
    ("¿Qué borra `DELETE FROM clientes;`?",
     ["Solo la estructura", "Todas las filas de clientes", "Nada", "El último cliente"], 1,
     "Sin condición vacía la tabla (la tabla sigue existiendo)."),
    ("¿Qué hace `INSERT INTO clientes (nombre) VALUES ('Zed');` con las demás columnas?",
     ['Da error: faltan columnas', 'Quedan en NULL (o en su DEFAULT) y el id se asigna solo', 'Copia los valores de la fila anterior', 'Les pone 0'], 1,
     'Las columnas no nombradas toman su valor por defecto o NULL; solo falla si alguna es `NOT NULL` sin valor.'),
  ])

L(week=6, id="6.2", title="CREATE TABLE y restricciones", setup=TIENDA,
  ideas=[
    "`CREATE TABLE nombre (columna tipo restricciones, ...);` crea una tabla. Tipos en SQLite: `INTEGER`, `REAL`, `TEXT` y `BLOB`.",
    "`PRIMARY KEY` identifica cada fila de forma única; `NOT NULL` prohíbe vacíos; `UNIQUE` prohíbe repetidos; `DEFAULT x` da un valor por omisión.",
    "`CHECK (condición)` impone una regla: `CHECK (precio > 0)`. `FOREIGN KEY` o `REFERENCES` obliga a que el valor exista en otra tabla.",
    "Las restricciones protegen tus datos en la base misma, aunque falle la aplicación. Si una fila las viola, el `INSERT` da error y no se guarda.",
    "Aquí las claves foráneas están activadas (`PRAGMA foreign_keys = ON`); en SQLite normal debes activarlas tú en cada conexión.",
  ],
  code=r'''CREATE TABLE etiquetas (
  id INTEGER PRIMARY KEY,
  nombre TEXT NOT NULL UNIQUE,
  prioridad INTEGER NOT NULL DEFAULT 1 CHECK (prioridad BETWEEN 1 AND 3)
);

INSERT INTO etiquetas (nombre) VALUES ('oferta');
INSERT INTO etiquetas (nombre, prioridad) VALUES ('nuevo', 3);

SELECT * FROM etiquetas;
''',
  exercise="Crea la tabla `resenas` con: `id` (entero, clave primaria), `producto_id` (entero, obligatorio, referencia a `productos(id)`), `autor` (texto, obligatorio), `estrellas` (entero, obligatorio, entre 1 y 5 con `CHECK`) y que no pueda repetirse la pareja (`producto_id`, `autor`) con `UNIQUE`.",
  solution=r'''CREATE TABLE resenas (
  id INTEGER PRIMARY KEY,
  producto_id INTEGER NOT NULL REFERENCES productos(id),
  autor TEXT NOT NULL,
  estrellas INTEGER NOT NULL CHECK (estrellas BETWEEN 1 AND 5),
  UNIQUE (producto_id, autor)
);
''',
  quiz=[
    ("¿Para qué sirve `CHECK (precio > 0)`?",
     ["Para ordenar", "Para rechazar filas cuyo precio no sea positivo", "Para crear un índice", "Para borrar precios"], 1,
     "Es una regla que debe cumplir cada fila; si no, el `INSERT` o `UPDATE` falla."),
    ("¿Qué garantiza una clave foránea?",
     ["Que el valor exista en la tabla referenciada", "Que la columna sea única", "Que no haya NULL", "Que sea un número"], 0,
     "Impide, por ejemplo, una reseña de un producto que no existe."),
    ('¿Qué hace `DEFAULT 1` en una columna?',
     ['Impide que haya NULL', 'Usa 1 cuando el INSERT no da valor para esa columna', 'Obliga a que todos los valores sean 1', 'Crea un índice'], 1,
     'Es solo el valor de relleno; no impide dar otro valor explícito.'),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="Índices", setup=TIENDA,
  ideas=[
    "Sin índice, buscar en una tabla grande obliga a leerla entera. Un **índice** es como el índice de un libro: salta directo a las filas.",
    "`CREATE INDEX idx_nombre ON tabla (columna);` lo crea. `CREATE UNIQUE INDEX` además prohíbe valores repetidos.",
    "Conviene indexar las columnas que usas en `WHERE`, `JOIN ... ON` y `ORDER BY`, sobre todo las claves foráneas como `pedidos.cliente_id`.",
    "No es gratis: cada índice ocupa espacio y hace más lentos los `INSERT`, `UPDATE` y `DELETE`. Indexa con criterio.",
    "`EXPLAIN QUERY PLAN` antes de un `SELECT` muestra cómo lo resolverá SQLite (por ejemplo `SEARCH ... USING INDEX`).",
  ],
  code=r'''CREATE INDEX idx_detalle_pedido ON detalle (pedido_id);

EXPLAIN QUERY PLAN
SELECT * FROM detalle WHERE pedido_id = 3;
''',
  exercise="Crea tres índices: `idx_pedidos_cliente` sobre `pedidos(cliente_id)`, `idx_productos_categoria` sobre `productos(categoria)` y un índice **único** llamado `ux_clientes_nombre` sobre `clientes(nombre)`.",
  solution=r'''CREATE INDEX idx_pedidos_cliente ON pedidos (cliente_id);
CREATE INDEX idx_productos_categoria ON productos (categoria);
CREATE UNIQUE INDEX ux_clientes_nombre ON clientes (nombre);
''',
  quiz=[
    ("¿Qué columnas conviene indexar?",
     ["Todas siempre", "Las que usas mucho en WHERE, JOIN y ORDER BY", "Solo las de texto", "Ninguna"], 1,
     "Indexa lo que buscas y unes seguido; demasiados índices frenan las escrituras."),
    ("¿Qué hace de especial un `CREATE UNIQUE INDEX`?",
     ["Es más rápido", "Impide valores repetidos en esa columna", "Ordena la tabla", "Borra duplicados"], 1,
     "Además de acelerar búsquedas, rechaza cualquier valor duplicado."),
    ('¿Qué desventaja tiene indexar todas las columnas de una tabla?',
     ['Ninguna', 'Ocupan espacio y hacen más lentos los INSERT, UPDATE y DELETE', 'Las consultas empiezan a fallar', 'Se pierde el orden de las filas'], 1,
     'Cada índice hay que mantenerlo al día en cada escritura.'),
  ])

L(week=7, id="7.2", title="Transacciones", setup=TIENDA,
  ideas=[
    "Una **transacción** agrupa varias sentencias para que ocurran **todas o ninguna**. Es la 'A' de ACID: atomicidad.",
    "`BEGIN;` la abre, `COMMIT;` confirma los cambios y `ROLLBACK;` los deshace como si nunca hubieran pasado.",
    "Ejemplo clásico: pasar dinero. Restar a una cuenta y sumar a otra deben ocurrir juntas; si falla la segunda, `ROLLBACK`.",
    "Fuera de una transacción explícita, cada sentencia se confirma sola (autocommit).",
    "Las transacciones también hacen más rápidas las cargas masivas: un solo `COMMIT` para muchos `INSERT`.",
  ],
  code=r'''BEGIN;
UPDATE productos SET stock = stock - 1 WHERE id = 1;
SELECT id, stock FROM productos WHERE id = 1;
ROLLBACK;

SELECT id, stock FROM productos WHERE id = 1;
''',
  exercise="(1) Abre una transacción que pase 5 unidades de stock del producto 1 al producto 7 (resta 5 a uno y suma 5 al otro) y confírmala. (2) Abre otra que ponga el `precio` del producto 4 en 1.0 y desháztela con `ROLLBACK`; el precio debe seguir en 750.0.",
  solution=r'''BEGIN;
UPDATE productos SET stock = stock - 5 WHERE id = 1;
UPDATE productos SET stock = stock + 5 WHERE id = 7;
COMMIT;

BEGIN;
UPDATE productos SET precio = 1.0 WHERE id = 4;
ROLLBACK;
''',
  quiz=[
    ("¿Qué hace `ROLLBACK`?",
     ["Confirma los cambios", "Deshace los cambios de la transacción abierta", "Borra la tabla", "Abre otra transacción"], 1,
     "Vuelve al estado de antes del `BEGIN`."),
    ("¿Por qué usar una transacción al transferir stock entre dos productos?",
     ["Para que sea más bonito", "Para que se hagan las dos actualizaciones o ninguna", "Para ordenar", "Para evitar el WHERE"], 1,
     "Sin ella, un fallo a mitad dejaría el inventario descuadrado."),
    ('Abres `BEGIN; DELETE FROM pedidos;` y la conexión se corta antes de un `COMMIT`. ¿Qué pasa con los pedidos?',
     ['Se borraron todos', 'Siguen ahí: lo no confirmado se descarta', 'Se borró la mitad', 'Se guardan en una copia aparte'], 1,
     'Una transacción sin `COMMIT` no deja huella: es la garantía de «todo o nada».'),
  ])

# ---------------------------------------------------------------- SEMANA 8
L(week=8, id="8.1", title="Vistas y CTE", setup=TIENDA,
  ideas=[
    "Una **vista** es una consulta guardada con nombre: `CREATE VIEW v AS SELECT ...;`. Se consulta como una tabla, pero no guarda datos: se calcula al usarla.",
    "Las vistas simplifican consultas repetidas (un JOIN largo) y esconden columnas que no quieres mostrar.",
    "Una **CTE** (`WITH nombre AS (SELECT ...) SELECT ... FROM nombre`) es una vista temporal que vive solo durante esa consulta; aclara consultas largas.",
    "Puedes definir varias CTE separadas por comas y usar una en la siguiente.",
    "Con ellas tu SQL se lee de arriba abajo, como una receta: primero el paso 1, luego el 2.",
  ],
  code=r'''CREATE VIEW v_baratos AS
SELECT nombre, precio FROM productos WHERE precio < 20;

SELECT * FROM v_baratos ORDER BY precio;

WITH por_categoria AS (
  SELECT categoria, COUNT(*) AS n FROM productos GROUP BY categoria
)
SELECT categoria FROM por_categoria WHERE n >= 3;
''',
  exercise="(1) Crea la vista `v_pedidos_total` con las columnas `pedido_id`, `cliente` (el nombre) y `total` (suma de `precio × cantidad` de sus productos, redondeada a 2 decimales); necesitas unir `pedidos`, `clientes`, `detalle` y `productos` y agrupar por pedido. (2) Con una CTE (`WITH gasto AS (...)`) que sume `total` por `cliente` desde la vista, muestra cliente y gastado de quienes gastaron más de 300, del que más al que menos.",
  solution=r'''CREATE VIEW v_pedidos_total AS
SELECT p.id AS pedido_id, c.nombre AS cliente, ROUND(SUM(pr.precio * d.cantidad), 2) AS total
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN detalle d ON d.pedido_id = p.id
JOIN productos pr ON pr.id = d.producto_id
GROUP BY p.id;

WITH gasto AS (
  SELECT cliente, SUM(total) AS gastado FROM v_pedidos_total GROUP BY cliente
)
SELECT cliente, gastado FROM gasto WHERE gastado > 300 ORDER BY gastado DESC;
''',
  quiz=[
    ("¿Una vista guarda copias de los datos?",
     ["Sí, siempre", "No: guarda la consulta y se calcula cada vez", "Solo si tiene índice", "Solo en SQLite"], 1,
     "Es una consulta con nombre; siempre refleja los datos actuales."),
    ("¿Cuánto vive una CTE (`WITH`)?",
     ["Para siempre", "Solo durante la consulta que la usa", "Hasta cerrar el programa", "Hasta el próximo COMMIT"], 1,
     "Es temporal: existe solo dentro de esa sentencia."),
    ('Cambian los precios en `productos` y consultas una vista basada en esa tabla. ¿Qué ves?',
     ['Los precios viejos', 'Los precios nuevos, porque la vista se calcula al consultarla', 'Un error', 'Nada hasta recrear la vista'], 1,
     'La vista guarda la consulta, no los datos.'),
  ])

L(week=8, id="8.2", title="Consultas para un backend", setup=TIENDA,
  ideas=[
    "Un backend casi siempre hace tres cosas con SQL: **listar por páginas**, **buscar** y **contar** el total para mostrar 'página 2 de 4'.",
    "Paginación: `LIMIT tamaño OFFSET (pagina - 1) × tamaño`. Con 3 por página, la página 2 es `LIMIT 3 OFFSET 3`. Siempre con `ORDER BY` estable (por `id`).",
    "Búsqueda: `WHERE nombre LIKE '%texto%'`. Combínala con otros filtros (stock, categoría) y con `ORDER BY`.",
    "Total de páginas: el techo de total ÷ tamaño; en enteros se calcula como `(total + tamaño - 1) / tamaño`.",
    "Cuidado real: nunca armes el SQL pegando texto del usuario (inyección SQL). Las bibliotecas usan **parámetros** (`?`) para pasar los valores de forma segura.",
  ],
  code=r'''SELECT id, nombre FROM productos ORDER BY id LIMIT 4 OFFSET 0;

SELECT COUNT(*) AS total FROM productos WHERE categoria = 'Audio';
''',
  exercise="Escribe tres consultas en este orden: (1) la página 2 de `productos` con 3 por página: `id` y `nombre`, ordenado por `id`; (2) búsqueda: `nombre` y `precio` de los productos con stock mayor que 0 cuyo nombre contenga la letra 'a' (`LIKE '%a%'`), del más barato al más caro, solo los 3 primeros; (3) el número de páginas necesarias para mostrar todos los productos con 3 por página, como `(COUNT(*) + 2) / 3`.",
  solution=r'''SELECT id, nombre FROM productos ORDER BY id LIMIT 3 OFFSET 3;

SELECT nombre, precio
FROM productos
WHERE stock > 0 AND nombre LIKE '%a%'
ORDER BY precio
LIMIT 3;

SELECT (COUNT(*) + 2) / 3 AS paginas FROM productos;
''',
  quiz=[
    ("¿Cuál es la página 3 con 10 elementos por página?",
     ["LIMIT 10 OFFSET 10", "LIMIT 10 OFFSET 20", "LIMIT 3 OFFSET 10", "LIMIT 30"], 1,
     "OFFSET = (página - 1) × tamaño = 20."),
    ("¿Cómo evitas la inyección SQL en un backend?",
     ["Con comillas dobles", "Usando parámetros en lugar de pegar texto en la consulta", "Con ORDER BY", "No se puede"], 1,
     "Los parámetros separan el código SQL de los datos del usuario."),
    ('¿Por qué paginar con `LIMIT`/`OFFSET` sin `ORDER BY` es un error?',
     ['LIMIT deja de funcionar', 'Sin orden definido, las páginas pueden repetir o saltarse filas', 'OFFSET se ignora', 'Solo es más lento'], 1,
     'Sin orden fijo, cada consulta puede devolver las filas en otro orden.'),
  ])

L(week=8, id="8.3", title="Proyecto final: la base de datos de una tienda de libros", setup="",
  ideas=[
    "Ahora diseñas tú: la base está **vacía**. Crearás las tablas, las llenarás y harás un reporte, igual que al arrancar un proyecto real.",
    "Diseño: tres tablas `autores(id, nombre)`, `libros(id, titulo, autor_id, precio)` y `ventas(id, libro_id, cantidad)`, enlazadas por claves foráneas.",
    "Pon restricciones para proteger los datos: `NOT NULL`, `PRIMARY KEY`, `REFERENCES` y `CHECK` (precio y cantidad deben ser mayores que 0).",
    "Después cargas datos con `INSERT` (varias filas con un solo `VALUES`) y los consultas con `JOIN` y `GROUP BY`.",
    "Revisamos tu diseño intentando insertar datos inválidos: tus restricciones deben rechazarlos.",
  ],
  code=r'''CREATE TABLE paises (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
INSERT INTO paises (nombre) VALUES ('Perú'), ('Chile');
SELECT * FROM paises;
''',
  exercise="""(1) Crea `autores(id clave primaria, nombre obligatorio)`, `libros(id clave primaria, titulo obligatorio, autor_id obligatorio que referencia a autores, precio obligatorio con CHECK mayor que 0)` y `ventas(id clave primaria, libro_id obligatorio que referencia a libros, cantidad obligatoria con CHECK mayor que 0)`. (2) Inserta autores: 1 'Ana Ríos', 2 'Luis Mora'. Libros (id, titulo, autor_id, precio): 1 'Mapas del viento' 1 20.0; 2 'La casa de sal' 1 15.5; 3 'Cien rutas' 2 30.0; 4 'Un verano corto' 2 12.0. Ventas (id, libro_id, cantidad): 1,1,2; 2,1,1; 3,2,4; 4,3,1; 5,4,3. (3) Al final, un reporte: nombre del autor y sus ingresos (suma de precio × cantidad), del autor que más ingresó al que menos.""",
  solution=r'''CREATE TABLE autores (
  id INTEGER PRIMARY KEY,
  nombre TEXT NOT NULL
);
CREATE TABLE libros (
  id INTEGER PRIMARY KEY,
  titulo TEXT NOT NULL,
  autor_id INTEGER NOT NULL REFERENCES autores(id),
  precio REAL NOT NULL CHECK (precio > 0)
);
CREATE TABLE ventas (
  id INTEGER PRIMARY KEY,
  libro_id INTEGER NOT NULL REFERENCES libros(id),
  cantidad INTEGER NOT NULL CHECK (cantidad > 0)
);

INSERT INTO autores (id, nombre) VALUES (1, 'Ana Ríos'), (2, 'Luis Mora');
INSERT INTO libros (id, titulo, autor_id, precio) VALUES
  (1, 'Mapas del viento', 1, 20.0), (2, 'La casa de sal', 1, 15.5),
  (3, 'Cien rutas', 2, 30.0), (4, 'Un verano corto', 2, 12.0);
INSERT INTO ventas (id, libro_id, cantidad) VALUES (1, 1, 2), (2, 1, 1), (3, 2, 4), (4, 3, 1), (5, 4, 3);

SELECT a.nombre, SUM(l.precio * v.cantidad) AS ingresos
FROM ventas v
JOIN libros l ON l.id = v.libro_id
JOIN autores a ON a.id = l.autor_id
GROUP BY a.id
ORDER BY ingresos DESC;
''',
  quiz=[
    ("¿Por qué ventas guarda `libro_id` y no el título del libro?",
     ["Ocupa menos y evita repetir/descuadrar datos", "Porque SQL no admite texto", "Por velocidad solamente", "No hay razón"], 0,
     "Guardar el dato una sola vez y enlazarlo con una clave es la base del diseño relacional."),
    ("Si intentas insertar una venta con `libro_id` 99 que no existe, y hay clave foránea...",
     ["Se guarda igual", "La base la rechaza", "Se crea el libro 99", "Se guarda con NULL"], 1,
     "La clave foránea garantiza que cada venta apunte a un libro real."),
    ('¿En qué orden conviene insertar los datos de autores, libros y ventas?',
     ['ventas, libros, autores', 'autores, libros, ventas: primero lo que los demás referencian', 'Da igual siempre', 'libros, autores, ventas'], 1,
     'Las claves foráneas exigen que la fila referenciada ya exista.'),
  ])
