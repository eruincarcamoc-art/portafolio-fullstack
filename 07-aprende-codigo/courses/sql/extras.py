# -*- coding: utf-8 -*-
# Variedad por lección: predice la salida, caza el bug (solución saboteada) y 3 pistas progresivas.
# Verificar con: python tools/verificar_extras.py sql

PROJECT = dict(
    name="Base de datos de una tienda",
    goal="De cero a la base de datos real de una tienda en línea: esquema, consultas, reportes y cambios seguros, listos para que un backend los use.",
    layers=['Esquema', 'Consultas', 'Filtros', 'Relaciones/JOIN', 'Agregados/Reportes', 'Integridad'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Consultas', name='Catálogo de clientes', why='Muestra los datos de los clientes con nombres claros, la consulta más básica de cualquier pantalla.'),
        incident=dict(
            story='Soporte: el listado de próximas edades muestra 7 clientes y debería mostrar 8; falta Gina.',
            log='cliente | ciudad | proxima_edad\n--------+--------+-------------\nAna     | Lima   |           29\nBruno   | Quito  |           36\nCarla   | Lima   |           23\nDiego   | Bogotá |           42\nElena   | Quito  |           31\nFabio   | Lima   |           20\nHugo    | NULL   |           53\n(7 filas)',
            code=r'''SELECT nombre AS cliente, ciudad, edad + 1 AS proxima_edad
FROM clientes
WHERE edad > 0;
''',
            options=[
                'SQL no permite sumar a una columna que tiene alias; la edad hay que calcularla aparte.',
                'El WHERE edad > 0 descarta a Gina: su edad es NULL, la comparación no da verdadero y la fila no pasa el filtro.',
                'El alias proxima_edad choca con la columna edad y el motor oculta una de las dos filas.',
                'La columna edad es INTEGER y no admite filas sin dato, así que el motor se salta a Gina.',
            ],
            correct=1,
            why='Con NULL, cualquier comparación (incluso edad > 0) da desconocido, y WHERE solo deja pasar lo verdadero. Quita el filtro, que no hacía falta, o usa OR edad IS NULL si de verdad lo necesitas.'),
        decide=dict(
            kind='tradeoff',
            q='Tu consulta devuelve edad + 1 y el backend lee las columnas por nombre. ¿La dejas sin alias o le pones uno?',
            code=r'''SELECT nombre, edad + 1 FROM clientes;
''',
            options=[
                'Sin alias: es más corto y el motor siempre le pone el mismo nombre a la columna.',
                'Sin alias: los alias son solo decoración y no cambian nada de lo que recibe el backend.',
                'Con alias (AS proxima_edad): sin él, el nombre de la columna sale del texto de la expresión y cualquier cambio de formato rompe al backend que la busca.',
                'Con alias, pero solo en desarrollo; en producción se quita para ahorrar memoria.',
            ],
            correct=2,
            why='Un alias fija el contrato entre la consulta y quien la lee. Cambiaría solo en una consulta de un vistazo (una consola, un experimento) donde nadie depende del nombre.'),
        refactor=dict(
            story='La consulta funciona, pero hace un desfile de prefijos y un filtro que no filtra nada.',
            code=r'''SELECT clientes.nombre AS cliente, clientes.ciudad AS ciudad, clientes.edad + 1 AS proxima_edad
FROM clientes
WHERE clientes.id IN (SELECT id FROM clientes);
''',
            smells=[
                'Filtra con una subconsulta que deja pasar a todos: no filtra nada.',
                'Repite el nombre de la tabla delante de cada columna, aunque hay una sola.',
                'Le pone a una columna un alias igual a su propio nombre.',
            ],
            rules=[
                ('Sin subconsulta', r"(?i)\(\s*SELECT", 0, 0),
                ('Sin prefijo de tabla de más', r"\bclientes\.", 0, 0),
                ('Sin alias repetido', r"(?i)\b(\w+)\s+AS\s+\1\b", 0, 0),
            ],
            solution=r'''SELECT nombre AS cliente, ciudad, edad + 1 AS proxima_edad FROM clientes;
'''),
        predict=dict(
            code=r'''SELECT nombre, edad FROM clientes WHERE id IN (6, 7, 8);
''',
            options=["nombre | edad\n-------+-----\nFabio  |   19\nGina   |    0\nHugo   |   52\n(3 filas)",
                     "nombre | edad\n-------+-----\nFabio  |   19\nGina   | NULL\nHugo   |   52\n(3 filas)",
                     "nombre | edad\n-------+-----\nFabio  |   19\nHugo   |   52\n(2 filas)",
                     "nombre | edad\n-------+-----\nHugo   |   52\nGina   | NULL\nFabio  |   19\n(3 filas)"],
            correct=1,
            why="NULL significa dato desconocido y SQL lo muestra tal cual como NULL, no como 0 ni como una celda omitida. Y `IN` no cambia el orden de la tabla."),
        sabotage=dict(
            code=r'''SELECT nombre AS cliente, ciudad, edad AS proxima_edad FROM clientes;
''',
            story="Un becario dijo que el cumpleaños es «un detalle»: mostró la edad de hoy como si fuera la del próximo año.",
            bugs=1),
        hints=[
            '`SELECT` elige columnas y `FROM` la tabla. `AS` le pone otro nombre a una columna en el resultado.',
            'Son tres columnas: el nombre con su alias, la ciudad tal cual y una cuenta con la edad. Los alias van justo después de la expresión.',
            'La tercera columna es una expresión: `edad + 1` seguido de `AS` y el alias pedido.',
        ]),
    "1.2": dict(
        piece=dict(layer='Filtros', name='Filtro de stock y precio', why='Deja solo los productos que se pueden vender y que cuestan lo que el cliente busca.'),
        incident=dict(
            story='Tienda: la página de ofertas muestra el Ratón (agotado) y la Laptop de 750, y solo debía mostrar lo disponible hasta 30.',
            log='nombre      | precio\n------------+-------\nTeclado     |   25.0\nRatón       |   12.5\nMonitor     |  180.0\nLaptop      |  750.0\nAuriculares |   45.0\nParlante    |   60.0\nCable HDMI  |    6.0\nWebcam      |   38.5\nMochila     |   29.9\n(9 filas)',
            code=r'''SELECT nombre, precio
FROM productos
WHERE stock > 0 OR precio <= 30;
''',
            options=[
                'Faltan paréntesis: sin ellos SQL lee la condición de derecha a izquierda.',
                'stock > 0 se evalúa mal con números enteros y deja pasar los ceros.',
                'precio <= 30 compara texto contra número, por eso se cuelan precios altos.',
                'OR deja pasar la fila si cumple una sola condición: entra todo lo que tenga stock, aunque sea caro, y lo barato, aunque esté agotado.',
            ],
            correct=3,
            why='Pedías las dos condiciones a la vez, y eso es AND. Con OR se cuelan los productos caros con stock y los baratos agotados. Cambia OR por AND.'),
        decide=dict(
            kind='edge',
            q='El cliente pide «productos de hasta 30 de precio». Un día se carga un producto que cuesta exactamente 30.0. ¿Qué operador usas?',
            code=r'''WHERE stock > 0 AND precio <= 30
''',
            options=[
                '<= 30: «hasta 30» incluye el 30, y con < quedaría fuera justo el producto del borde.',
                '< 30: los límites siempre se excluyen para evitar errores.',
                'BETWEEN 0 AND 30 entre comillas, para que compare como texto.',
                '= 30: es el único valor que importa en el borde.',
            ],
            correct=0,
            why='Los casos límite se deciden leyendo la frase: «hasta» incluye, «menos de» excluye. Cambiaría con «menos de 30». Lo importante es que la decisión quede escrita en la consulta y no al azar.'),
        refactor=dict(
            story='El filtro devuelve lo correcto, pero repite las mismas condiciones con otras palabras.',
            code=r'''SELECT nombre, precio
FROM productos
WHERE (stock > 0 AND precio <= 30) AND (precio < 30 OR precio = 30) AND stock >= 1;
''',
            smells=[
                'Compara el precio dos veces para decir lo mismo.',
                'Pregunta por el stock dos veces con operadores distintos.',
                'Un OR entre dos comparaciones que un solo operador resuelve.',
            ],
            rules=[
                ('Sin OR', r"(?i)\bOR\b", 0, 0),
                ('El stock se mira una sola vez', r"\bstock\s*[<>=]", 0, 1),
                ('El precio se compara una sola vez', r"\bprecio\s*[<>=]", 0, 1),
            ],
            solution=r'''SELECT nombre, precio
FROM productos
WHERE stock > 0 AND precio <= 30;
'''),
        predict=dict(
            code=r'''SELECT nombre FROM clientes
WHERE ciudad = 'Quito' OR ciudad = 'Lima' AND edad < 25;
''',
            options=["nombre\n------\nCarla\nFabio\n(2 filas)",
                     "nombre\n------\nBruno\nElena\n(2 filas)",
                     "nombre\n------\nAna\nBruno\nCarla\nElena\nFabio\n(5 filas)",
                     "nombre\n------\nBruno\nCarla\nElena\nFabio\n(4 filas)"],
            correct=3,
            why="`AND` se evalúa antes que `OR`: es Quito, o bien (Lima y menor de 25). Entran Bruno y Elena (Quito) más Carla y Fabio (Lima, menores de 25)."),
        sabotage=dict(
            code=r'''SELECT nombre, stock
FROM productos
WHERE stock >= 0 AND precio <= 30;
''',
            story="La bodega aseguró que había Ratones para todos. Los clientes llegaron y el estante estaba más vacío que un lunes.",
            bugs=2),
        hints=[
            'Necesitas `WHERE` con dos condiciones unidas por un operador lógico.',
            'Una condición habla del stock (que haya) y la otra del precio (que no pase de 30). Ambas deben cumplirse a la vez.',
            'Piensa en qué operador exige las dos cosas: `AND`. Y recuerda que «30 o menos» incluye el 30.',
        ]),
    "1.3": dict(
        piece=dict(layer='Filtros', name='Buscador de clientes', why='Encuentra clientes por ciudad, rango de edad y datos que faltan sin que el NULL se escape.'),
        incident=dict(
            story='Soporte: la consulta de clientes con datos incompletos devuelve la tabla vacía, pero Gina y Hugo tienen huecos.',
            log='nombre\n------\n(0 filas)',
            code=r'''SELECT nombre
FROM clientes
WHERE edad = NULL OR ciudad = NULL;
''',
            options=[
                'Los NULL solo se pueden buscar con LIKE, nunca con comparaciones.',
                'El OR exige que las dos columnas sean NULL a la vez, y ninguna fila cumple las dos.',
                'Comparar con = NULL nunca es verdadero (ni siquiera NULL = NULL): para preguntar por un hueco hace falta IS NULL.',
                'La tabla clientes guarda los huecos como texto vacío, no como NULL.',
            ],
            correct=2,
            why='NULL significa desconocido, y desconocido no es igual a nada, ni a sí mismo. Escribe edad IS NULL OR ciudad IS NULL.'),
        decide=dict(
            kind='edge',
            q="Quieres los clientes que NO viven en Lima con WHERE ciudad <> 'Lima'. Hugo no tiene ciudad (NULL). ¿Aparece en el resultado?",
            options=[
                'Sí: NULL es distinto de Lima, así que pasa el filtro.',
                "No: NULL <> 'Lima' da desconocido, no verdadero; si lo quieres incluir hay que añadir OR ciudad IS NULL.",
                'Sí, pero solo si ordenas el resultado con ORDER BY.',
                'Da error: SQL no permite comparar una columna con NULL dentro de un WHERE.',
            ],
            correct=1,
            why='Una comparación con NULL nunca es verdadera, ni con = ni con <>, y WHERE solo deja pasar lo verdadero. Decide según el negocio: si «no vive en Lima» incluye a quien no sabemos dónde vive, añade el OR; si no, déjalo así.'),
        refactor=dict(
            story='Las tres consultas aciertan, pero dan mil vueltas para decir cosas que SQL ya sabe abreviar.',
            code=r'''SELECT nombre FROM clientes
WHERE (ciudad = 'Lima' OR ciudad = 'Quito') AND (edad >= 25 AND edad <= 40);

SELECT nombre FROM clientes WHERE NOT (edad IS NOT NULL AND ciudad IS NOT NULL);

SELECT nombre FROM clientes WHERE nombre LIKE '%a' OR nombre LIKE '%A';
''',
            smells=[
                'Una lista de ciudades escrita como una cadena de OR.',
                'Un rango escrito con dos comparaciones.',
                'Una negación doble para preguntar por los huecos.',
                'Un LIKE repetido para cubrir mayúsculas que LIKE ya ignora.',
            ],
            rules=[
                ('Sin comparar la ciudad con =', r"\bciudad\s*=", 0, 0),
                ('Sin rango con >=', r"\bedad\s*>=", 0, 0),
                ('Sin NOT con paréntesis', r"(?i)\bNOT\s*\(", 0, 0),
                ('Un solo LIKE', r"(?i)\bLIKE\b", 0, 1),
            ],
            solution=r'''SELECT nombre FROM clientes
WHERE ciudad IN ('Lima', 'Quito') AND edad BETWEEN 25 AND 40;

SELECT nombre FROM clientes WHERE edad IS NULL OR ciudad IS NULL;

SELECT nombre FROM clientes WHERE nombre LIKE '%a';
'''),
        predict=dict(
            code=r'''SELECT nombre, edad FROM clientes
WHERE edad NOT IN (19, 22);
''',
            options=["nombre | edad\n-------+-----\nAna    |   28\nBruno  |   35\nDiego  |   41\nElena  |   30\nHugo   |   52\n(5 filas)",
                     "nombre | edad\n-------+-----\nAna    |   28\nBruno  |   35\nDiego  |   41\nElena  |   30\nGina   | NULL\nHugo   |   52\n(6 filas)",
                     "nombre | edad\n-------+-----\nCarla  |   22\nFabio  |   19\n(2 filas)",
                     "nombre | edad\n-------+-----\nAna    |   28\nBruno  |   35\nDiego  |   41\nElena  |   30\n(4 filas)"],
            correct=0,
            why="Con NULL, `edad NOT IN (19, 22)` da desconocido, no verdadero, así que Gina no pasa el filtro. Para incluirla habría que añadir `OR edad IS NULL`."),
        sabotage=dict(
            code=r'''SELECT nombre FROM clientes
WHERE ciudad IN ('Lima', 'Quito') AND edad BETWEEN 30 AND 40;

SELECT nombre FROM clientes WHERE edad IS NULL AND ciudad IS NULL;

SELECT nombre FROM clientes WHERE nombre LIKE 'a%';
''',
            story="El detective de datos buscó a los sospechosos con tres pistas falsas y concluyó, muy serio, que no había nadie.",
            bugs=3),
        hints=[
            'Cada pedido usa un operador distinto: `IN` con `BETWEEN`, luego `IS NULL`, luego `LIKE`.',
            'Son tres consultas separadas por `;`, todas sobre `clientes` y mostrando solo `nombre`. Para NULL no sirve `=`.',
            'En la tercera, el `%` representa cualquier cantidad de letras: pon la `a` fija en el lado correcto.',
        ]),
    "2.1": dict(
        piece=dict(layer='Consultas', name='Ranking de precios', why='Ordena y recorta resultados para mostrar los más caros o una lista en orden alfabético.'),
        incident=dict(
            story='Portada: debía mostrar los 3 productos más caros y está mostrando los más baratos.',
            log='nombre     | precio\n-----------+-------\nCable HDMI |    6.0\nRatón      |   12.5\nTeclado    |   25.0\n(3 filas)',
            code=r'''SELECT nombre, precio
FROM productos
ORDER BY precio
LIMIT 3;
''',
            options=[
                'ORDER BY ordena de menor a mayor por defecto; sin DESC, el LIMIT 3 se queda con los tres más baratos.',
                'LIMIT elige las filas antes de ordenar, así que corta tres al azar.',
                'precio es REAL y ORDER BY solo ordena bien las columnas de texto.',
                'Falta un GROUP BY precio para que el ranking tenga posiciones.',
            ],
            correct=0,
            why='ASC es el orden por defecto. Escribe ORDER BY precio DESC y LIMIT 3 se queda con el podio correcto.'),
        decide=dict(
            kind='edge',
            q='Tu top 3 de precios tiene un empate: dos productos comparten el tercer precio más alto. Con ORDER BY precio DESC LIMIT 3, ¿qué haces?',
            options=[
                'Nada: el motor siempre devuelve a los dos empatados.',
                'Quitar el LIMIT y mostrar todo, aunque sean diez mil filas.',
                'Subir el LIMIT a 4 y que alguien lo note.',
                'Añadir un desempate (ORDER BY precio DESC, nombre) para que el corte sea siempre el mismo y no dependa del azar.',
            ],
            correct=3,
            why='Con empates, LIMIT corta en un punto arbitrario y el resultado puede cambiar de una ejecución a otra. Un desempate explícito lo vuelve estable. Si el negocio quiere «todos los que igualen al tercero», LIMIT no basta y hace falta otra consulta.'),
        refactor=dict(
            story='Los dos rankings salen bien, pero envuelven todo en subconsultas con alias que no dicen nada.',
            code=r'''SELECT nombre, precio FROM (SELECT * FROM productos ORDER BY precio DESC) AS t LIMIT 3;

SELECT nombre, ciudad FROM (SELECT * FROM clientes ORDER BY ciudad ASC, nombre DESC) AS t LIMIT 4;
''',
            smells=[
                'Una subconsulta que no aporta nada: ORDER BY y LIMIT pueden ir juntos.',
                'Pide todas las columnas para luego usar solo dos.',
                'Escribe ASC, que ya es el orden por defecto.',
            ],
            rules=[
                ('Sin subconsulta', r"(?i)\(\s*SELECT", 0, 0),
                ('Sin pedir todas las columnas', r"\*", 0, 0),
                ('Sin ASC redundante', r"(?i)\bASC\b", 0, 0),
            ],
            solution=r'''SELECT nombre, precio FROM productos ORDER BY precio DESC LIMIT 3;

SELECT nombre, ciudad FROM clientes ORDER BY ciudad, nombre DESC LIMIT 4;
'''),
        predict=dict(
            code=r'''SELECT nombre, ciudad FROM clientes
ORDER BY ciudad, nombre
LIMIT 3;
''',
            options=["nombre | ciudad\n-------+-------\nDiego  | Bogotá\nGina   | Bogotá\nAna    | Lima\n(3 filas)",
                     "nombre | ciudad\n-------+-------\nHugo   | NULL\nGina   | Bogotá\nDiego  | Bogotá\n(3 filas)",
                     "nombre | ciudad\n-------+-------\nHugo   | NULL\nDiego  | Bogotá\nGina   | Bogotá\n(3 filas)",
                     "nombre | ciudad\n-------+-------\nAna    | Lima\nBruno  | Quito\nCarla  | Lima\n(3 filas)"],
            correct=2,
            why="SQLite considera NULL el valor más pequeño, así que con orden ascendente Hugo (sin ciudad) va primero. Dentro de Bogotá, Diego precede a Gina por nombre."),
        sabotage=dict(
            code=r'''SELECT nombre, precio FROM productos ORDER BY precio LIMIT 3;

SELECT nombre, ciudad FROM clientes ORDER BY ciudad, nombre DESC LIMIT 5;
''',
            story="La tienda anunció 'los más caros' y mostró el cable de 6 dólares. Marketing aún se esconde.",
            bugs=2),
        hints=[
            '`ORDER BY` ordena y `LIMIT` recorta la cantidad de filas.',
            'Para el más caro primero, ordena por precio en orden descendente. En la segunda hay dos criterios, separados por coma.',
            'El `DESC` solo afecta a la columna que está justo antes: decide cuál de los dos criterios va de Z a A.',
        ]),
    "2.2": dict(
        piece=dict(layer='Agregados/Reportes', name='Resumen del inventario', why='Cuenta, suma y promedia el inventario en una sola fila para el panel de control.'),
        incident=dict(
            story='El panel de métricas se cae con un error al calcular el precio promedio.',
            log='Error en la línea 1: wrong number of arguments to function AVG()\n    SELECT COUNT(*), SUM(stock), ROUND(AVG(precio, 2), 2), MIN(precio), MAX(precio)',
            code=r'''SELECT COUNT(*), SUM(stock), ROUND(AVG(precio, 2), 2), MIN(precio), MAX(precio)
FROM productos;
''',
            options=[
                'AVG no existe en SQLite: hay que calcular SUM(precio) dividido entre COUNT.',
                'El 2 de los decimales quedó dentro de AVG en vez de dentro de ROUND: AVG recibe dos argumentos y solo acepta uno.',
                'No se pueden mezclar tantos agregados en un mismo SELECT.',
                'ROUND solo acepta enteros, no el resultado de un promedio.',
            ],
            correct=1,
            why='Cada paréntesis cierra una función: en ROUND(AVG(precio), 2), AVG recibe solo el precio y ROUND recibe el promedio y el 2. Cuando el motor dice «wrong number of arguments», cuenta las comas de esa función.'),
        decide=dict(
            kind='edge',
            q='Quieres la edad promedio de los clientes. Gina no tiene edad (NULL) y AVG(edad) la ignora. ¿Qué haces?',
            options=[
                'AVG(COALESCE(edad, 0)): así Gina cuenta y nadie queda fuera.',
                'Borrar a Gina de la tabla para que el promedio sea limpio.',
                'Dejar AVG(edad), que promedia solo a quienes tienen dato, y reportar cuántos faltan para no tapar el hueco.',
                'Cambiar AVG por SUM(edad) / COUNT(*), que es lo mismo.',
            ],
            correct=2,
            why='COALESCE(edad, 0) inventa una clienta de 0 años y hunde el promedio, y dividir entre todas las filas cuenta a Gina sin edad. AVG ya ignora los NULL, que es lo honesto. Cambiaría si el negocio define un valor por defecto razonable.'),
        refactor=dict(
            story='Las dos consultas aciertan, pero una usa seis lecturas de la tabla donde bastaba una.',
            code=r'''SELECT (SELECT COUNT(*) FROM productos), (SELECT SUM(stock) FROM productos), (SELECT ROUND(AVG(precio), 2) FROM productos),
       (SELECT MIN(precio) FROM productos), (SELECT MAX(precio) FROM productos);

SELECT UPPER(nombre), LENGTH(UPPER(nombre)) FROM clientes WHERE id = 4;
''',
            smells=[
                'Una subconsulta por cada dato, cada una leyendo la tabla de nuevo.',
                'Pasa a mayúsculas dos veces para medir la longitud, que no cambia.',
                'Una consulta de cinco líneas para algo que un solo SELECT resuelve.',
            ],
            rules=[
                ('La tabla productos se lee una sola vez', r"(?i)\bFROM\s+productos\b", 0, 1),
                ('Sin subconsultas', r"(?i)\(\s*SELECT", 0, 0),
                ('UPPER una sola vez', r"(?i)\bUPPER\b", 0, 1),
            ],
            solution=r'''SELECT COUNT(*), SUM(stock), ROUND(AVG(precio), 2), MIN(precio), MAX(precio)
FROM productos;

SELECT UPPER(nombre), LENGTH(nombre) FROM clientes WHERE id = 4;
'''),
        predict=dict(
            code=r'''SELECT COUNT(*), COUNT(ciudad), COUNT(edad), ROUND(AVG(edad), 1)
FROM clientes;
''',
            options=["COUNT(*) | COUNT(ciudad) | COUNT(edad) | ROUND(AVG(edad), 1)\n---------+---------------+-------------+--------------------\n       8 |             8 |           8 |                32.4\n(1 fila)",
                     "COUNT(*) | COUNT(ciudad) | COUNT(edad) | ROUND(AVG(edad), 1)\n---------+---------------+-------------+--------------------\n       8 |             7 |           7 |                32.4\n(1 fila)",
                     "COUNT(*) | COUNT(ciudad) | COUNT(edad) | ROUND(AVG(edad), 1)\n---------+---------------+-------------+--------------------\n       8 |             7 |           7 |                28.4\n(1 fila)",
                     "COUNT(*) | COUNT(ciudad) | COUNT(edad) | ROUND(AVG(edad), 1)\n---------+---------------+-------------+--------------------\n       7 |             7 |           7 |                32.4\n(1 fila)"],
            correct=1,
            why="`COUNT(*)` cuenta filas y `COUNT(columna)` salta los NULL: 8 filas, 7 ciudades y 7 edades. `AVG` también ignora los NULL: 227 entre 7 es 32.4, no entre 8."),
        sabotage=dict(
            code=r'''SELECT COUNT(*), SUM(precio), ROUND(AVG(precio), 2), MIN(precio), MAX(precio)
FROM productos;

SELECT UPPER(nombre), LENGTH(ciudad) FROM clientes WHERE id = 4;
''',
            story="El contable sumó precios en lugar de unidades y declaró que la bodega guardaba 1467 'cosas'. Ojalá.",
            bugs=2),
        hints=[
            '`COUNT`, `SUM`, `AVG`, `MIN` y `MAX` resumen muchas filas en una sola.',
            'Mete el promedio dentro de `ROUND(..., 2)`. Para la segunda consulta usa las funciones de texto sobre `nombre` y filtra por el id.',
            'Cuidado con qué columna sumas: es el stock, no el precio. Y `LENGTH` va sobre el nombre.',
        ]),
    "3.1": dict(
        piece=dict(layer='Agregados/Reportes', name='Informe por categoría', why='Agrupa los productos y pedidos para ver cuántos hay en cada categoría y estado.'),
        incident=dict(
            story='Informe: la fila de clientes sin ciudad dice 0 clientes, pero ahí está Hugo.',
            log='ciudad | clientes\n-------+---------\nNULL   |        0\nBogotá |        2\nLima   |        3\nQuito  |        2\n(4 filas)',
            code=r'''SELECT ciudad, COUNT(ciudad) AS clientes
FROM clientes
GROUP BY ciudad
ORDER BY ciudad;
''',
            options=[
                'GROUP BY descarta los grupos con NULL, así que esa fila ni debería aparecer.',
                'COUNT necesita DISTINCT para contar bien los grupos.',
                'COUNT(ciudad) cuenta solo las filas donde ciudad no es NULL: en el grupo sin ciudad todas lo son y da 0. Hay que contar filas con COUNT(*).',
                'ORDER BY ciudad vuelve a calcular el conteo y borra los NULL.',
            ],
            correct=2,
            why='GROUP BY sí crea un grupo para los NULL, pero COUNT(columna) los ignora. COUNT(*) cuenta filas, tengan o no ciudad, y el grupo sin ciudad dirá 1.'),
        decide=dict(
            kind='tradeoff',
            q='Necesitas las ventas por categoría para un panel. ¿Agrupas en SQL con GROUP BY o traes todas las filas al backend y agrupas en el código?',
            options=[
                'Traer todo al backend: el código es más flexible y la red es gratis.',
                'GROUP BY en SQL: la base agrupa donde viven los datos (y con índices) y solo viaja el resumen; el código se queda para lo que SQL no puede hacer.',
                'Da igual: el costo es el mismo porque los datos se leen una vez en ambos casos.',
                'Siempre en el backend: SQL no está pensado para sumar.',
            ],
            correct=1,
            why='Mover millones de filas por la red para sumarlas es el camino caro. Cambiaría si necesitas muchos cortes distintos de los mismos datos y la tabla es pequeña: traerla una vez y agrupar en memoria puede ser más simple.'),
        refactor=dict(
            story='Los resúmenes salen bien, pero cada uno cuenta con una subconsulta por fila en vez de agrupar.',
            code=r'''SELECT DISTINCT categoria,
       (SELECT COUNT(*) FROM productos p2 WHERE p2.categoria = p1.categoria) AS n,
       (SELECT ROUND(AVG(precio), 2) FROM productos p2 WHERE p2.categoria = p1.categoria) AS promedio
FROM productos p1
ORDER BY categoria;

SELECT DISTINCT estado, (SELECT COUNT(*) FROM pedidos x WHERE x.estado = pedidos.estado) AS pedidos
FROM pedidos
ORDER BY estado;
''',
            smells=[
                'Recalcula el resumen con una subconsulta por cada fila de la tabla.',
                'Usa DISTINCT para tapar las filas repetidas que esa técnica produce.',
                'Alias como p1, p2 y x que obligan a adivinar quién es quién.',
            ],
            rules=[
                ('Agrupa con GROUP BY en las dos consultas', r"(?i)\bGROUP\s+BY\b", 2, 2),
                ('Sin subconsultas', r"(?i)\(\s*SELECT", 0, 0),
                ('Sin DISTINCT', r"(?i)\bDISTINCT\b", 0, 0),
            ],
            solution=r'''SELECT categoria, COUNT(*) AS n, ROUND(AVG(precio), 2) AS promedio
FROM productos
GROUP BY categoria
ORDER BY categoria;

SELECT estado, COUNT(*) AS pedidos
FROM pedidos
GROUP BY estado
ORDER BY estado;
'''),
        predict=dict(
            code=r'''SELECT ciudad, COUNT(*) AS n
FROM clientes
GROUP BY ciudad
ORDER BY ciudad;
''',
            options=["ciudad | n\n-------+--\nNULL   | 1\nBogotá | 2\nLima   | 3\nQuito  | 2\n(4 filas)",
                     "ciudad | n\n-------+--\nBogotá | 2\nLima   | 3\nQuito  | 2\n(3 filas)",
                     "ciudad | n\n-------+--\nBogotá | 2\nLima   | 3\nQuito  | 2\nNULL   | 1\n(4 filas)",
                     "ciudad | n\n-------+--\nNULL   | 0\nBogotá | 2\nLima   | 3\nQuito  | 2\n(4 filas)"],
            correct=0,
            why="`GROUP BY` no descarta los NULL: los agrupa en un grupo propio. Y como `ORDER BY` pone NULL primero, Hugo (sin ciudad) abre la lista con 1."),
        sabotage=dict(
            code=r'''SELECT categoria, COUNT(*) AS n, ROUND(AVG(precio), 0) AS promedio
FROM productos
GROUP BY categoria
ORDER BY categoria;

SELECT estado, COUNT(*) AS pedidos
FROM pedidos
WHERE estado <> 'cancelado'
GROUP BY estado
ORDER BY estado;
''',
            story="Un redondeo glotón se comió los centavos y un filtro travieso hizo desaparecer el único pedido cancelado.",
            bugs=2),
        hints=[
            '`GROUP BY` crea un grupo por cada valor distinto; las funciones agregadas se calculan por grupo.',
            'Elige la columna de agrupación, añade el conteo y el promedio, y cierra con `ORDER BY` por esa misma columna.',
            'La columna por la que agrupas debe aparecer también en el `SELECT`; el promedio lleva `ROUND(..., 2)`.',
        ]),
    "3.2": dict(
        piece=dict(layer='Agregados/Reportes', name='Alertas con HAVING', why='Filtra los grupos ya calculados, como los promedios que merecen atención.'),
        incident=dict(
            story='El reporte de promedios por estudiante muere con un error y no entrega nada.',
            log='Error en la línea 1: misuse of aggregate: AVG()\n    SELECT estudiante_id, AVG(nota) AS promedio',
            code=r'''SELECT estudiante_id, AVG(nota) AS promedio
FROM notas
WHERE AVG(nota) >= 7
GROUP BY estudiante_id;
''',
            options=[
                'WHERE filtra filas antes de agrupar y todavía no existe ningún promedio: un filtro sobre un agregado va en HAVING, después del GROUP BY.',
                'AVG solo funciona sobre columnas enteras, y nota es decimal.',
                'Falta ORDER BY estudiante_id: un GROUP BY sin orden lanza un error.',
                'La función AVG debe ir en mayúsculas dentro de un WHERE o falla.',
            ],
            correct=0,
            why='El orden lógico es FROM, WHERE, GROUP BY, HAVING. Mueve la condición: GROUP BY estudiante_id HAVING AVG(nota) >= 7.'),
        decide=dict(
            kind='edge',
            q='Quieres el ranking de mejores promedios por estudiante. Un alumno nuevo tiene una sola nota: 10. ¿Qué haces?',
            options=[
                'Dejarlo: un 10 es un 10 y merece el primer lugar.',
                'Borrarle esa nota para que no distorsione el ranking.',
                'Filtrar con WHERE COUNT(*) >= 3, que es más rápido.',
                'Añadir HAVING COUNT(*) >= 3 para exigir una muestra mínima antes de comparar promedios.',
            ],
            correct=3,
            why='Un promedio de una sola nota es ruido, no mérito. Y como COUNT es un agregado, su filtro va en HAVING: en WHERE da error. El mínimo (3) lo fija el negocio; con pocas notas por materia, bájalo.'),
        refactor=dict(
            story='Las dos consultas filtran bien, pero una se complica con condiciones que sobran y la otra no usa WHERE.',
            code=r'''SELECT estudiante_id, ROUND(AVG(nota), 2) AS promedio
FROM notas
GROUP BY estudiante_id
HAVING AVG(nota) >= 7 AND COUNT(*) > 0
ORDER BY estudiante_id;

SELECT materia_id, SUM(CASE WHEN nota >= 6 THEN 1 ELSE 0 END) AS aprobadas
FROM notas
GROUP BY materia_id
HAVING SUM(CASE WHEN nota >= 6 THEN 1 ELSE 0 END) >= 5
ORDER BY materia_id;
''',
            smells=[
                'Una condición del HAVING que siempre se cumple.',
                'Un CASE para contar notas aprobadas, repetido en el SELECT y en el HAVING.',
                'Filtra filas dentro del grupo cuando podría descartarlas antes de agrupar.',
            ],
            rules=[
                ('Sin CASE', r"(?i)\bCASE\b", 0, 0),
                ('Las notas se filtran con WHERE', r"(?i)\bWHERE\b", 1, 1),
                ('Sin condiciones de relleno', r"(?i)COUNT\(\*\)\s*>\s*0", 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''SELECT estudiante_id, COUNT(*) AS altas
FROM notas
WHERE nota >= 7
GROUP BY estudiante_id
HAVING COUNT(*) >= 2
ORDER BY estudiante_id;
''',
            options=["estudiante_id | altas\n--------------+------\n            1 |     3\n            2 |     3\n            3 |     3\n            4 |     3\n            5 |     3\n            6 |     2\n(6 filas)",
                     "estudiante_id | altas\n--------------+------\n            1 |     3\n            2 |     1\n            3 |     3\n            5 |     3\n            6 |     1\n(5 filas)",
                     "estudiante_id | altas\n--------------+------\n            1 |     3\n            3 |     3\n            5 |     3\n(3 filas)",
                     "estudiante_id | altas\n--------------+------\n            1 |     2\n            3 |     2\n            5 |     2\n(3 filas)"],
            correct=2,
            why="`WHERE` filtra filas antes de agrupar: solo cuentan las notas de 7 o más. Luego `HAVING` se queda con los grupos de 2 o más; Lucía, Sofía y Valeria tienen 3."),
        sabotage=dict(
            code=r'''SELECT estudiante_id, ROUND(AVG(nota), 2) AS promedio
FROM notas
GROUP BY estudiante_id
HAVING AVG(nota) >= 8
ORDER BY estudiante_id;

SELECT materia_id, COUNT(*) AS aprobadas
FROM notas
WHERE nota > 6
GROUP BY materia_id
HAVING COUNT(*) >= 5
ORDER BY materia_id;
''',
            story="La directora subió el listón del cuadro de honor y a un 6.0 pelado le negaron el aprobado por un solo símbolo.",
            bugs=2),
        hints=[
            '`WHERE` filtra filas antes de agrupar y `HAVING` filtra grupos después.',
            'En la primera, agrupa por estudiante y filtra el promedio con `HAVING`. En la segunda, primero filtra las notas y después agrupa y filtra por conteo.',
            'Decide en cada consulta qué filtro es de fila (antes de agrupar) y cuál es de grupo (después).',
        ]),
    "4.1": dict(
        piece=dict(layer='Relaciones/JOIN', name='Pedidos con su cliente', why='Une pedidos, clientes y productos para responder quién compró qué.'),
        incident=dict(
            story='Dashboard: Ana aparece con 5 pedidos y solo tiene 3.',
            log='nombre | pedidos\n-------+--------\nAna    |       5\nBruno  |       3\nCarla  |       2\nDiego  |       3\nElena  |       4\n(5 filas)',
            code=r'''SELECT c.nombre, COUNT(*) AS pedidos
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
JOIN detalle d ON d.pedido_id = p.id
GROUP BY c.id
ORDER BY c.nombre;
''',
            options=[
                'COUNT cuenta también los pedidos cancelados; hay que filtrarlos.',
                'El JOIN con detalle repite cada pedido una vez por línea de producto, y COUNT cuenta esas filas repetidas en vez de pedidos; hace falta COUNT(DISTINCT p.id).',
                'GROUP BY c.id agrupa por cliente y por pedido a la vez.',
                'El INNER JOIN duplica a los clientes que tienen más de un pedido.',
            ],
            correct=1,
            why='Cada JOIN con una tabla «de muchos» multiplica las filas. Si lo que cuentas es el pedido, cuenta pedidos distintos; y si no necesitas las líneas, no unas detalle.'),
        decide=dict(
            kind='edge',
            q='El informe de ventas debe cuadrar con el total de pedidos. Un cliente fue borrado y su pedido quedó con un cliente_id que ya no existe. Con JOIN clientes, ¿qué pasa con ese pedido?',
            options=[
                'Sale con el nombre en NULL, como cualquier pedido.',
                'El motor lo rechaza con un error de clave foránea al consultar.',
                'Desaparece del informe, porque un JOIN normal solo conserva filas con pareja; si el total debe cuadrar, parte de pedidos con LEFT JOIN y muestra «cliente desconocido».',
                'Se une con el primer cliente de la tabla.',
            ],
            correct=2,
            why='Un INNER JOIN pierde en silencio lo que no tiene pareja, y el informe deja de cuadrar sin ningún error. Cambiaría si el informe es de clientes y no de ventas. Mejor aún: evitar huérfanos con claves foráneas activas.'),
        refactor=dict(
            story='Los dos JOIN devuelven lo correcto, pero están escritos al estilo de 1992, con alias de una letra.',
            code=r'''SELECT p.id, c.nombre, p.estado
FROM pedidos p, clientes c
WHERE c.id = p.cliente_id
ORDER BY p.id;

SELECT pr.nombre, d.cantidad, pr.precio * d.cantidad AS subtotal
FROM detalle d, productos pr
WHERE pr.id = d.producto_id AND d.pedido_id = 3
ORDER BY pr.nombre;
''',
            smells=[
                'Une las tablas con comas y mete la condición de unión en el WHERE.',
                'La condición de unión y el filtro del pedido están mezclados en un solo WHERE.',
                'Alias de una letra (p, c, d, pr) que obligan a buscar quién es quién.',
            ],
            rules=[
                ('Une con JOIN, no con comas', r"(?i)\bFROM\s+\w+(\s+\w+)?\s*,", 0, 0),
                ('Usa JOIN ... ON en las dos consultas', r"(?i)\bJOIN\b[^;]*?\bON\b", 2, 2),
                ('Sin alias de una letra', r"\b[a-z]\.\w", 0, 0),
            ],
            solution=r'''SELECT pedidos.id, clientes.nombre, pedidos.estado
FROM pedidos
JOIN clientes ON clientes.id = pedidos.cliente_id
ORDER BY pedidos.id;

SELECT productos.nombre, detalle.cantidad, productos.precio * detalle.cantidad AS subtotal
FROM detalle
JOIN productos ON productos.id = detalle.producto_id
WHERE detalle.pedido_id = 3
ORDER BY productos.nombre;
'''),
        predict=dict(
            code=r'''SELECT c.nombre, COUNT(*) AS pedidos
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.id
ORDER BY c.nombre;
''',
            options=["nombre | pedidos\n-------+--------\nAna    |       3\nBruno  |       2\nCarla  |       1\nDiego  |       2\nElena  |       2\n(5 filas)",
                     "nombre | pedidos\n-------+--------\nAna    |       3\nBruno  |       2\nCarla  |       1\nDiego  |       2\nElena  |       2\nFabio  |       1\nGina   |       1\nHugo   |       1\n(8 filas)",
                     "nombre | pedidos\n-------+--------\nAna    |       3\nBruno  |       2\nCarla  |       1\nDiego  |       2\nElena  |       2\nFabio  |       0\nGina   |       0\nHugo   |       0\n(8 filas)",
                     "nombre | pedidos\n-------+--------\nAna    |      10\n(1 fila)"],
            correct=0,
            why="Un `JOIN` normal solo conserva clientes que encuentran pareja en `pedidos`: Fabio, Gina y Hugo no tienen pedidos y desaparecen. Para verlos con 0 hace falta `LEFT JOIN`."),
        sabotage=dict(
            code=r'''SELECT p.id, c.nombre, p.estado
FROM pedidos p
JOIN clientes c ON c.id = p.id
ORDER BY p.id;

SELECT pr.nombre, d.cantidad, pr.precio + d.cantidad AS subtotal
FROM detalle d
JOIN productos pr ON pr.id = d.producto_id
WHERE d.pedido_id = 4
ORDER BY pr.nombre;
''',
            story="El pedido 5 le llegó al cliente 5 y el 8 a nadie: el repartidor emparejó paquetes con vecinos por número de casa.",
            bugs=2),
        hints=[
            '`JOIN ... ON` une dos tablas comparando una columna de cada una.',
            'Une `pedidos` con `clientes` por el id del cliente. Para la segunda, une `detalle` con `productos` y filtra el pedido 3.',
            'El subtotal sale de multiplicar una columna de `productos` por una de `detalle`; ponle alias.',
        ]),
    "4.2": dict(
        piece=dict(layer='Relaciones/JOIN', name='Clientes sin pedidos', why='Conserva a todos los clientes aunque no hayan comprado, y detecta a los que nunca lo hicieron.'),
        decide=dict(
            kind='tradeoff',
            q='Para el informe de pedidos por cliente (incluidos los de 0), ¿usas LEFT JOIN con GROUP BY o una subconsulta que cuente los pedidos en cada fila de clientes?',
            code=r'''SELECT nombre,
       (SELECT COUNT(*) FROM pedidos WHERE cliente_id = clientes.id) AS pedidos
FROM clientes;
''',
            options=[
                'La subconsulta: es más fácil de leer, así que siempre gana.',
                'LEFT JOIN con GROUP BY: recorre pedidos una sola vez y escala mejor; la subconsulta se repite por cada cliente y solo rinde bien con un índice en pedidos.cliente_id.',
                'La subconsulta: los JOIN son lentos por naturaleza.',
                'Ninguna: hay que hacer dos consultas separadas y unirlas en el backend.',
            ],
            correct=1,
            why='Las dos dan el mismo resultado; cambia el costo. Con pocas filas o un informe puntual, la subconsulta legible basta. Con tablas grandes, el JOIN (o la subconsulta con índice) es lo que aguanta.'),
        refactor=dict(
            story='Los dos informes salen bien, pero cuentan pedidos con una subconsulta por cliente en lugar de usar el LEFT JOIN de la lección.',
            code=r'''SELECT nombre, (SELECT COUNT(*) FROM pedidos WHERE cliente_id = clientes.id) AS pedidos
FROM clientes
ORDER BY nombre;

SELECT nombre
FROM clientes
WHERE (SELECT COUNT(*) FROM pedidos WHERE cliente_id = clientes.id) = 0
ORDER BY nombre;
''',
            smells=[
                'La misma subconsulta correlacionada escrita dos veces.',
                'Cada subconsulta se ejecuta una vez por cada cliente.',
                'Pregunta por clientes sin pedidos contando hasta cero en vez de buscar la pareja que falta.',
            ],
            rules=[
                ('Usa LEFT JOIN en las dos consultas', r"(?i)\bLEFT\s+JOIN\b", 2, 2),
                ('Sin subconsultas', r"(?i)\(\s*SELECT", 0, 0),
            ],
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
'''),
        incident=dict(
            story='Soporte: el informe de pedidos por cliente no muestra a Fabio, Gina ni Hugo, y debería mostrarlos con 0.',
            log='nombre | pedidos\n-------+--------\nAna    |       3\nBruno  |       2\nCarla  |       1\nDiego  |       1\nElena  |       2\n(5 filas)',
            code=r'''SELECT c.nombre, COUNT(p.id) AS pedidos
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
WHERE p.estado <> 'cancelado'
GROUP BY c.id
ORDER BY c.nombre;
''',
            options=[
                'LEFT JOIN no sirve para contar; hay que cambiarlo por INNER JOIN.',
                'COUNT(p.id) ignora los NULL, así que nunca podrá devolver 0 para nadie.',
                'El WHERE se evalúa después del JOIN: en los clientes sin pedidos p.estado es NULL, la comparación no es verdadera y la fila se descarta.',
                'GROUP BY c.id agrupa mal y se come las filas de los clientes nuevos.',
            ],
            correct=2,
            why='Un WHERE sobre la tabla de la derecha convierte el LEFT JOIN en un INNER JOIN disfrazado. Mueve la condición al ON (AND p.estado <> \'cancelado\') y los clientes sin pedidos vuelven con 0.'),
        predict=dict(
            code=r'''SELECT c.nombre, COUNT(p.id), COUNT(*)
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
WHERE c.id IN (3, 6)
GROUP BY c.id
ORDER BY c.id;
''',
            options=["nombre | COUNT(p.id) | COUNT(*)\n-------+-------------+---------\nCarla  |           1 |        1\nFabio  |           0 |        0\n(2 filas)",
                     "nombre | COUNT(p.id) | COUNT(*)\n-------+-------------+---------\nCarla  |           1 |        1\nFabio  |           1 |        1\n(2 filas)",
                     "nombre | COUNT(p.id) | COUNT(*)\n-------+-------------+---------\nCarla  |           1 |        1\n(1 fila)",
                     "nombre | COUNT(p.id) | COUNT(*)\n-------+-------------+---------\nCarla  |           1 |        1\nFabio  |           0 |        1\n(2 filas)"],
            correct=3,
            why="En un `LEFT JOIN`, Fabio aparece con una fila de relleno (todo NULL). `COUNT(*)` la cuenta (1), pero `COUNT(p.id)` ignora el NULL y da 0."),
        sabotage=dict(
            code=r'''SELECT c.nombre, COUNT(p.id) AS pedidos
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.id
ORDER BY c.nombre;

SELECT c.nombre
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
WHERE p.id IS NOT NULL
ORDER BY c.nombre;
''',
            story="El informe de clientes sin compras salió lleno de compradores. La lista de los que no vinieron quedó vacía de ausentes.",
            bugs=2),
        hints=[
            '`LEFT JOIN` conserva todas las filas de la tabla izquierda, tengan o no pareja.',
            'Cuenta con `COUNT(p.id)` (no `COUNT(*)`) y agrupa por el id del cliente. Para los que no tienen pedidos, busca las filas donde el pedido salió vacío.',
            'En la segunda, tras el `LEFT JOIN`, el filtro se hace sobre la columna del pedido con `IS NULL`.',
        ]),
    "5.1": dict(
        piece=dict(layer='Relaciones/JOIN', name='Consultas anidadas', why='Usa el resultado de una consulta para decidir qué filas devuelve otra.'),
        incident=dict(
            story='Marketing: la lista de clientes que nunca compraron salió vacía, y hay tres que nunca han comprado.',
            log='1 fila(s) afectada(s)\n\nnombre\n------\n(0 filas)',
            code=r'''INSERT INTO pedidos VALUES (11, NULL, '2026-05-20', 'pendiente');

SELECT nombre
FROM clientes
WHERE id NOT IN (SELECT cliente_id FROM pedidos)
ORDER BY nombre;
''',
            options=[
                'NOT IN no funciona con subconsultas, solo con listas escritas a mano.',
                'El INSERT borró los pedidos anteriores y por eso ya no hay compradores.',
                'Falta DISTINCT en la subconsulta; sin él la lista se llena de repetidos y se anula.',
                'La subconsulta ahora devuelve un NULL (el pedido sin cliente): id NOT IN (..., NULL) nunca es verdadero, así que no pasa ninguna fila. Filtra los NULL dentro de la subconsulta o usa NOT EXISTS.',
            ],
            correct=3,
            why='x NOT IN (lista con un NULL) da desconocido para cualquier x. Arréglalo con WHERE cliente_id IS NOT NULL dentro de la subconsulta, o con NOT EXISTS, que no tropieza con los NULL.'),
        decide=dict(
            kind='edge',
            q='Quieres los productos más baratos que los de Audio con una subconsulta que devuelve un solo valor. Hay dos productos de Audio. ¿Qué hace SQLite con esta consulta?',
            code=r'''SELECT nombre FROM productos
WHERE precio < (SELECT precio FROM productos WHERE categoria = 'Audio');
''',
            options=[
                'Toma el valor de la primera fila sin avisar. Conviene ser explícito: MIN(precio) o MAX(precio), según lo que pida el negocio.',
                'Lanza un error porque la subconsulta devolvió dos filas.',
                'Compara con los dos precios a la vez y deja pasar solo lo que cumpla ambos.',
                'Devuelve NULL y la consulta externa sale vacía.',
            ],
            correct=0,
            why='Una subconsulta de un solo valor con varias filas no falla en SQLite: usa la primera, y cuál es la primera no está garantizado. Con cero filas devuelve NULL y no sale nada. Escribe el agregado para que la intención quede a la vista.'),
        refactor=dict(
            story='Las dos consultas de subconsultas funcionan, pero repiten medio programa y tienen alias que parecen contraseñas.',
            code=r'''SELECT a.nombre, a.precio
FROM productos a
WHERE a.precio < (SELECT precio FROM productos WHERE nombre = 'Webcam')
  AND a.id NOT IN (SELECT id FROM productos WHERE precio >= (SELECT precio FROM productos WHERE nombre = 'Webcam'))
ORDER BY a.nombre;

SELECT b.nombre
FROM clientes b
WHERE b.id IN (SELECT c.cliente_id FROM pedidos c WHERE c.estado = 'pendiente')
ORDER BY b.nombre;
''',
            smells=[
                'La subconsulta que busca el precio de la Webcam está escrita dos veces.',
                'Una condición entera está de más: ya se sabe por la otra.',
                'Los alias de una letra no dicen nada sobre la tabla que nombran.',
            ],
            rules=[
                ('La Webcam se busca una sola vez', r"Webcam", 0, 1),
                ('Sin NOT IN', r"NOT\s+IN", 0, 0),
                ('Sin alias de una letra', r"\b[a-z]\.\w", 0, 0),
            ],
            solution=r'''SELECT nombre, precio
FROM productos
WHERE precio < (SELECT precio FROM productos WHERE nombre = 'Webcam')
ORDER BY nombre;

SELECT nombre
FROM clientes
WHERE id IN (SELECT cliente_id FROM pedidos WHERE estado = 'pendiente')
ORDER BY nombre;
'''),
        predict=dict(
            code=r'''SELECT nombre FROM productos
WHERE precio > (SELECT AVG(precio) FROM productos)
ORDER BY nombre;
''',
            options=["nombre\n------\nLaptop\nTablet\n(2 filas)",
                     "nombre\n-------\nLaptop\nMonitor\nTablet\n(3 filas)",
                     "nombre\n------\nLaptop\n(1 fila)",
                     "nombre\n-----------\nAuriculares\nCable HDMI\nMochila\nParlante\nRatón\nTeclado\nWebcam\n(7 filas)"],
            correct=1,
            why="La subconsulta calcula el promedio (146.69) y la consulta externa se queda con los más caros que eso: Laptop, Monitor y Tablet. Los siete restantes están por debajo."),
        sabotage=dict(
            code=r'''SELECT nombre, precio
FROM productos
WHERE precio > (SELECT precio FROM productos WHERE nombre = 'Webcam')
ORDER BY nombre;

SELECT nombre
FROM clientes
WHERE id IN (SELECT cliente_id FROM pedidos WHERE estado = 'enviado')
ORDER BY nombre;
''',
            story="Pedimos lo más barato que la Webcam y llegó la Laptop con cara de orgullo. Los pendientes fueron ascendidos a 'enviados' sin mérito.",
            bugs=2),
        hints=[
            'Una subconsulta es un `SELECT` entre paréntesis dentro de otro.',
            'La primera devuelve un solo valor (el precio de la Webcam) y se compara con `<`. La segunda devuelve una lista de ids para usar con `IN`.',
            'La subconsulta de la segunda busca en `pedidos` los `cliente_id` con ese estado.',
        ]),
    "5.2": dict(
        piece=dict(layer='Agregados/Reportes', name='Semáforo de stock', why='Convierte cifras en etiquetas legibles (agotado, poco, disponible) con CASE.'),
        incident=dict(
            story='En el catálogo, el Ratón (stock 0) aparece como poco y nunca como agotado.',
            log='nombre      | disponibilidad\n------------+---------------\nAuriculares | disponible\nCable HDMI  | disponible\nLaptop      | poco\nMochila     | disponible\nMonitor     | poco\nParlante    | disponible\nRatón       | poco\nTablet      | poco\nTeclado     | disponible\nWebcam      | disponible\n(10 filas)',
            code=r'''SELECT nombre,
       CASE
         WHEN stock < 10 THEN 'poco'
         WHEN stock = 0 THEN 'agotado'
         ELSE 'disponible'
       END AS disponibilidad
FROM productos
ORDER BY nombre;
''',
            options=[
                'stock = 0 no se puede comparar dentro de un CASE; hay que usar IS 0.',
                'El ELSE se ejecuta primero y pisa a los otros casos.',
                'CASE evalúa los WHEN en orden y se queda con el primero que se cumple: el 0 ya es menor que 10 y nunca llega a la rama de agotado.',
                'Falta un WHEN stock > 10 para que el CASE sepa qué es disponible.',
            ],
            correct=2,
            why='Ordena los WHEN de lo más específico a lo más general: agotado primero, poco después y el ELSE al final.'),
        decide=dict(
            kind='edge',
            q="Llega un producto nuevo con stock NULL (todavía sin inventario cargado). Tu CASE tiene WHEN stock = 0, WHEN stock < 10 y ELSE 'disponible'. ¿Qué dirá el catálogo?",
            options=[
                'agotado, porque NULL se parece a cero.',
                "disponible: ninguna comparación con NULL es verdadera y cae en el ELSE. Conviene un WHEN stock IS NULL THEN 'sin dato' al principio.",
                'Un error, porque CASE no admite valores NULL.',
                'poco, porque NULL es menor que 10 en SQLite.',
            ],
            correct=1,
            why='El ELSE recoge todo lo que no cumplió ningún WHEN, y eso incluye al desconocido. Anunciar disponible algo que quizá no existe es peor que decir sin dato. Cambiaría si el stock nunca puede ser NULL (NOT NULL en la tabla).'),
        refactor=dict(
            story='El catálogo clasifica bien, pero con CASE metidos dentro de CASE, y los pedidos se cuentan con otras dos consultas.',
            code=r'''SELECT nombre,
       CASE WHEN stock = 0 THEN 'agotado'
            ELSE CASE WHEN stock < 10 THEN 'poco'
                      ELSE CASE WHEN stock >= 10 THEN 'disponible' ELSE 'disponible' END
                 END
       END AS disponibilidad
FROM productos
ORDER BY nombre;

SELECT (SELECT COUNT(*) FROM pedidos WHERE estado = 'entregado') AS entregados,
       (SELECT COUNT(*) FROM pedidos WHERE estado = 'pendiente') AS pendientes;
''',
            smells=[
                'Tres CASE anidados donde uno con varios WHEN basta.',
                'Una rama final que devuelve lo mismo que la anterior.',
                'Dos subconsultas que leen la misma tabla para algo que una sola pasada resuelve.',
            ],
            rules=[
                ('Sin CASE anidados', r"(?i)\bELSE\s+CASE\b", 0, 0),
                ('Sin subconsultas', r"(?i)\(\s*SELECT", 0, 0),
                ('El texto disponible aparece una sola vez', r"'disponible'", 0, 1),
            ],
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
'''),
        predict=dict(
            code=r'''SELECT nombre,
       CASE WHEN stock < 10 THEN 'poco'
            WHEN stock = 0 THEN 'agotado'
            ELSE 'ok' END AS estado
FROM productos
WHERE id IN (2, 3, 7)
ORDER BY id;
''',
            options=["nombre     | estado\n-----------+--------\nRatón      | agotado\nMonitor    | poco\nCable HDMI | ok\n(3 filas)",
                     "nombre     | estado\n-----------+-------\nRatón      | poco\nMonitor    | ok\nCable HDMI | ok\n(3 filas)",
                     "nombre     | estado\n-----------+-------\nRatón      | poco\nMonitor    | poco\nCable HDMI | ok\n(3 filas)",
                     "nombre     | estado\n-----------+--------\nRatón      | agotado\nMonitor    | agotado\nCable HDMI | ok\n(3 filas)"],
            correct=2,
            why="`CASE` se detiene en el primer `WHEN` verdadero. Ratón tiene stock 0, que ya es menor que 10, así que cae en 'poco' y el `WHEN stock = 0` nunca llega a evaluarse."),
        sabotage=dict(
            code=r'''SELECT nombre,
       CASE
         WHEN stock = 0 THEN 'agotado'
         WHEN stock < 5 THEN 'poco'
         ELSE 'disponible'
       END AS disponibilidad
FROM productos
ORDER BY nombre;

SELECT SUM(CASE WHEN estado = 'cancelado' THEN 1 ELSE 0 END) AS entregados,
       SUM(CASE WHEN estado = 'pendiente' THEN 1 ELSE 0 END) AS pendientes
FROM pedidos;
''',
            story="El semáforo del inventario marcó verde un Monitor con 8 unidades, y los pedidos cancelados se hicieron pasar por entregados.",
            bugs=2),
        hints=[
            '`CASE WHEN ... THEN ... ELSE ... END` decide un valor por cada fila.',
            'Ordena las condiciones de la más específica (agotado) a la más general (poco). Para contar, suma un `CASE` que da 1 o 0.',
            'El conteo de la segunda es una suma de unos: un `SUM(CASE ...)` por cada estado.',
        ]),
    "6.1": dict(
        piece=dict(layer='Integridad', name='Altas, cambios y bajas', why='Inserta, actualiza y borra filas sin tocar las que no debes.'),
        incident=dict(
            story='Operaciones: después de reponer el Ratón, todos los productos aparecen con 10 unidades más.',
            log='10 fila(s) afectada(s)\n\nid | nombre  | stock\n---+---------+------\n 1 | Teclado |    50\n 2 | Ratón   |    10\n 3 | Monitor |    18\n(3 filas)',
            code=r'''UPDATE productos SET stock = stock + 10;

SELECT id, nombre, stock FROM productos ORDER BY id LIMIT 3;
''',
            options=[
                'El UPDATE no tiene WHERE: sin filtro se aplica a todas las filas de la tabla, no solo al Ratón.',
                'stock + 10 suma a todas las columnas numéricas, no solo a stock.',
                'UPDATE solo cambia una fila si va acompañado de LIMIT 1.',
                'El motor repite el UPDATE una vez por cada índice de la tabla.',
            ],
            correct=0,
            why='Un UPDATE o un DELETE sin WHERE es un cambio masivo. Haz primero un SELECT con el mismo WHERE para ver qué filas vas a tocar, y escribe WHERE id = 2.'),
        decide=dict(
            kind='tradeoff',
            q='Vas a borrar los pedidos cancelados, pero la tabla detalle guarda las líneas de esos pedidos y no tiene clave foránea. ¿Qué haces?',
            code=r'''DELETE FROM pedidos WHERE estado = 'cancelado';
''',
            options=[
                'Nada: SQLite borra el detalle asociado de forma automática.',
                'Borrar primero las líneas de detalle de esos pedidos y luego los pedidos, en una transacción para que sea todo o nada; o declarar ON DELETE CASCADE al diseñar la tabla.',
                'Borrar solo los pedidos: las líneas huérfanas no molestan a nadie.',
                'Desactivar las claves foráneas para que el DELETE sea más rápido.',
            ],
            correct=1,
            why='Dejar líneas huérfanas rompe los informes que unen las dos tablas. Cambiaría si necesitas historial para auditoría: entonces no se borra, solo se deja el estado cancelado y se filtra al consultar.'),
        refactor=dict(
            story='Las tres sentencias dejan los datos bien, pero el INSERT va a ciegas y las otras dos preguntan lo que ya saben.',
            code=r'''INSERT INTO clientes VALUES (NULL, 'Iris', 'Lima', 33);

UPDATE productos SET stock = (SELECT stock FROM productos WHERE id = 2) + 10 WHERE id = 2;

DELETE FROM pedidos WHERE id IN (SELECT id FROM pedidos WHERE estado = 'cancelado');
''',
            smells=[
                'Un INSERT sin nombrar las columnas: si la tabla cambia, inserta lo que no debe.',
                'El UPDATE consulta el stock que ya tiene a mano.',
                'El DELETE se pregunta a sí mismo qué filas borrar.',
            ],
            rules=[
                ('El INSERT nombra sus columnas', r"(?i)INSERT\s+INTO\s+\w+\s+VALUES", 0, 0),
                ('Sin subconsultas', r"(?i)\(\s*SELECT", 0, 0),
            ],
            solution=r'''INSERT INTO clientes (nombre, ciudad, edad) VALUES ('Iris', 'Lima', 33);

UPDATE productos SET stock = stock + 10 WHERE id = 2;

DELETE FROM pedidos WHERE estado = 'cancelado';
'''),
        predict=dict(
            code=r'''INSERT INTO clientes (nombre) VALUES ('Iris');
UPDATE productos SET stock = stock - 1 WHERE categoria = 'Audio';
SELECT id, nombre, ciudad FROM clientes WHERE id >= 8 ORDER BY id;
''',
            options=["1 fila(s) afectada(s)\n\n2 fila(s) afectada(s)\n\nid | nombre | ciudad\n---+--------+-------\n 8 | Hugo   | NULL\n 9 | Iris   | Lima\n(2 filas)",
                     "1 fila(s) afectada(s)\n\n2 fila(s) afectada(s)\n\nid | nombre | ciudad\n---+--------+-------\n 8 | Hugo   |   NULL\n(1 fila)",
                     "1 fila(s) afectada(s)\n\n2 fila(s) afectada(s)\n\nid | nombre | ciudad\n---+--------+-------\n 9 | Iris   |   NULL\n(1 fila)",
                     "1 fila(s) afectada(s)\n\n2 fila(s) afectada(s)\n\nid | nombre | ciudad\n---+--------+-------\n 8 | Hugo   |   NULL\n 9 | Iris   |   NULL\n(2 filas)"],
            correct=3,
            why="Al insertar solo `nombre`, las demás columnas quedan en NULL, y el id nuevo es 9, el siguiente al máximo. El `UPDATE` toca las 2 filas de Audio."),
        sabotage=dict(
            code=r'''INSERT INTO clientes (nombre, ciudad, edad) VALUES ('Iris', 'Quito', 33);

UPDATE productos SET stock = stock + 10 WHERE id = 3;

DELETE FROM pedidos WHERE estado = 'pendiente';
''',
            story="Iris se mudó a Quito sin avisar, el stock equivocado se llenó de Monitores y los pedidos pendientes pagaron los platos rotos.",
            bugs=3),
        hints=[
            'Son tres sentencias distintas: `INSERT`, `UPDATE` y `DELETE`.',
            'El `UPDATE` suma a la propia columna y lleva `WHERE`. El `DELETE` también lleva `WHERE`, o borrarías todo.',
            'Para sumar 10: la columna se iguala a sí misma más 10.',
        ]),
    "6.2": dict(
        piece=dict(layer='Esquema', name='Tabla de reseñas', why='Crea una tabla nueva con claves y restricciones que impiden datos absurdos.'),
        incident=dict(
            story='La app de reseñas responde «error interno» cuando Ana corrige su valoración del Teclado.',
            log="Error en la línea 9: UNIQUE constraint failed: resenas.producto_id, resenas.autor\n    INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, 'Ana', 5);",
            code=r'''CREATE TABLE resenas (
  id INTEGER PRIMARY KEY,
  producto_id INTEGER NOT NULL REFERENCES productos(id),
  autor TEXT NOT NULL,
  estrellas INTEGER NOT NULL CHECK (estrellas BETWEEN 1 AND 5),
  UNIQUE (producto_id, autor)
);
INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, 'Ana', 4);
INSERT INTO resenas (producto_id, autor, estrellas) VALUES (1, 'Ana', 5);
''',
            options=[
                'La clave foránea rechaza el segundo INSERT porque el producto ya fue usado.',
                'La app hace un INSERT nuevo en vez de actualizar: la pareja (producto, autor) es UNIQUE, y el motor rechaza la segunda reseña de Ana al mismo producto.',
                'El CHECK se activa en el segundo INSERT porque 5 es el máximo permitido y no se puede repetir.',
                'id INTEGER PRIMARY KEY no se autonumera y el segundo INSERT choca con el id 1.',
            ],
            correct=1,
            why='La restricción hace su trabajo; el bug está en la app. Para corregir se usa UPDATE, o INSERT con ON CONFLICT (producto_id, autor) DO UPDATE SET estrellas = ... si quieres una sola operación.'),
        decide=dict(
            kind='edge',
            q='autor TEXT NOT NULL impide los NULL. ¿Qué pasa si el formulario manda una cadena vacía?',
            options=[
                'El motor la rechaza: vacío cuenta como NULL.',
                'El motor la rechaza solo si la columna es UNIQUE.',
                'Pasa: la cadena vacía es un texto válido y NOT NULL no la ve. Para impedirla hace falta un CHECK (length(trim(autor)) > 0).',
                'Se guarda como NULL automáticamente.',
            ],
            correct=2,
            why='NOT NULL y vacío son cosas distintas. Valida también en el backend, pero deja la restricción en la tabla como última barrera. Cambiaría si permites reseñas anónimas: ahí el valor por defecto sería un texto como anónimo.'),
        refactor=dict(
            story='La tabla rechaza lo que debe, pero repite restricciones y las reparte por todos lados.',
            code=r'''CREATE TABLE resenas (
  id INTEGER PRIMARY KEY,
  producto_id INTEGER NOT NULL,
  autor TEXT NOT NULL,
  estrellas INTEGER NOT NULL,
  FOREIGN KEY (producto_id) REFERENCES productos(id),
  CHECK (estrellas >= 1),
  CHECK (estrellas <= 5),
  UNIQUE (producto_id, autor)
);
''',
            smells=[
                'El rango de estrellas está partido en dos CHECK.',
                'La clave foránea vive lejos de la columna que protege.',
                'Una regla por cada línea cuando una sola expresión la resume.',
            ],
            rules=[
                ('Un solo CHECK', r"(?i)\bCHECK\b", 1, 1),
                ('El rango usa BETWEEN', r"(?i)\bBETWEEN\b", 1, 1),
                ('La clave foránea va en la columna', r"(?i)\bFOREIGN\s+KEY\b", 0, 0),
            ],
            solution=r'''CREATE TABLE resenas (
  id INTEGER PRIMARY KEY,
  producto_id INTEGER NOT NULL REFERENCES productos(id),
  autor TEXT NOT NULL,
  estrellas INTEGER NOT NULL CHECK (estrellas BETWEEN 1 AND 5),
  UNIQUE (producto_id, autor)
);
'''),
        predict=dict(
            code=r'''CREATE TABLE t (a INTEGER PRIMARY KEY, b TEXT NOT NULL DEFAULT 'x');
INSERT INTO t (a) VALUES (1);
INSERT OR IGNORE INTO t (a, b) VALUES (1, 'otro');
INSERT INTO t (a, b) VALUES (2, 'y');
SELECT * FROM t;
''',
            options=["Listo (CREATE).\n\n1 fila(s) afectada(s)\n\n0 fila(s) afectada(s)\n\n1 fila(s) afectada(s)\n\na | b\n--+--\n1 | x\n2 | y\n(2 filas)",
                     "Listo (CREATE).\n\n1 fila(s) afectada(s)\n\n0 fila(s) afectada(s)\n\n1 fila(s) afectada(s)\n\na | b\n--+-----\n1 | otro\n2 | y\n(2 filas)",
                     "Listo (CREATE).\n\n1 fila(s) afectada(s)\n\n0 fila(s) afectada(s)\n\n1 fila(s) afectada(s)\n\na | b\n--+-----\n1 | x\n1 | otro\n2 | y\n(3 filas)",
                     "Listo (CREATE).\n\n1 fila(s) afectada(s)\n\n0 fila(s) afectada(s)\n\n1 fila(s) afectada(s)\n\na | b\n--+-----\n1 | NULL\n2 | y\n(2 filas)"],
            correct=0,
            why="El `DEFAULT` rellena `b` con 'x' cuando no se indica. Y `INSERT OR IGNORE` descarta en silencio la fila que choca con la clave primaria: 0 filas afectadas."),
        sabotage=dict(
            code=r'''CREATE TABLE resenas (
  id INTEGER PRIMARY KEY,
  producto_id INTEGER NOT NULL REFERENCES productos(id),
  autor TEXT,
  estrellas INTEGER NOT NULL CHECK (estrellas BETWEEN 1 AND 10),
  UNIQUE (producto_id, autor)
);
''',
            story="Una reseña anónima con 10 estrellas le dio un premio a un Ratón que ni siquiera tiene stock.",
            bugs=2),
        hints=[
            '`CREATE TABLE` define columnas; cada una puede tener restricciones como `NOT NULL`, `CHECK` o `REFERENCES`.',
            'La pareja única va como una línea aparte al final, igual que una columna más.',
            '`BETWEEN` también sirve dentro de un `CHECK` para el rango de estrellas.',
        ]),
    "7.1": dict(
        piece=dict(layer='Esquema', name='Índices de la tienda', why='Acelera las búsquedas frecuentes y garantiza que ciertos valores no se repitan.'),
        incident=dict(
            story='Al desplegar, la migración se cae al crear un índice único sobre la ciudad de los clientes.',
            log='Error en la línea 1: UNIQUE constraint failed: clientes.ciudad\n    CREATE UNIQUE INDEX ux_clientes_ciudad ON clientes (ciudad);',
            code=r'''CREATE UNIQUE INDEX ux_clientes_ciudad ON clientes (ciudad);
''',
            options=[
                'CREATE UNIQUE INDEX solo se puede usar sobre la clave primaria.',
                'El índice necesita un nombre que empiece por idx_, no por ux_.',
                'Ya hay ciudades repetidas (Lima aparece tres veces): un índice único exige valores que no se repitan, así que no se puede crear sobre una columna con repetidos.',
                'SQLite no permite crear índices sobre columnas de texto.',
            ],
            correct=2,
            why='UNIQUE expresa una regla del negocio, no un truco de velocidad. La ciudad se repite por naturaleza; si solo quieres acelerar las búsquedas, usa CREATE INDEX sin UNIQUE.'),
        refactor=dict(
            story='Los índices existen y cumplen, pero hay de más: duplicados que hacen cada escritura más lenta.',
            code=r'''CREATE INDEX idx_pedidos_cliente ON pedidos (cliente_id);
CREATE INDEX idx_pedidos_cliente_fecha ON pedidos (cliente_id, fecha);
CREATE INDEX idx_pedidos_cliente_otra_vez ON pedidos (cliente_id);
CREATE INDEX idx_productos_categoria ON productos (categoria);
CREATE UNIQUE INDEX ux_clientes_nombre ON clientes (nombre);
CREATE INDEX idx_clientes_nombre ON clientes (nombre);
''',
            smells=[
                'Dos índices idénticos sobre la misma columna.',
                'Un índice compuesto que ya cubre al simple de al lado.',
                'Un índice normal sobre una columna que ya tiene uno único.',
            ],
            rules=[
                ('Un solo índice sobre pedidos', r"(?i)\bON\s+pedidos\b", 0, 1),
                ('Un solo índice sobre clientes', r"(?i)\bON\s+clientes\b", 0, 1),
                ('Un solo índice sobre productos', r"(?i)\bON\s+productos\b", 0, 1),
            ],
            solution=r'''CREATE INDEX idx_pedidos_cliente ON pedidos (cliente_id);
CREATE INDEX idx_productos_categoria ON productos (categoria);
CREATE UNIQUE INDEX ux_clientes_nombre ON clientes (nombre);
'''),
        decide=dict(
            kind="tradeoff",
            q='La tabla pedidos tiene 10 millones de filas y el 90 % está en estado entregado. Una consulta frecuente hace WHERE estado = \'entregado\'. ¿Creas un índice sobre estado?',
            code=r'''CREATE INDEX idx_pedidos_estado ON pedidos (estado);
''',
            options=[
                'Sí: todo lo que aparece en un WHERE debe tener índice.',
                'Sí, y también uno por cada columna de la tabla, por si acaso.',
                'No: con solo unos pocos valores y el 90 % de las filas iguales, el índice casi no filtra y solo encarece cada INSERT y UPDATE.',
                'No: SQLite nunca usa índices sobre texto.',
            ],
            correct=2,
            why='Un índice rinde cuando descarta casi todas las filas (alta selectividad). Con baja selectividad leer la tabla entera sale igual de barato. Cambiaría si la consulta buscara el estado raro (por ejemplo pendiente, el 1 %): ahí sí compensa.'),
        predict=dict(
            code=r'''CREATE UNIQUE INDEX ux ON clientes (nombre);
INSERT OR IGNORE INTO clientes (nombre) VALUES ('Ana');
INSERT OR IGNORE INTO clientes (nombre) VALUES ('Zoe');
SELECT COUNT(*) FROM clientes;
''',
            options=["Listo (CREATE).\n\n0 fila(s) afectada(s)\n\n1 fila(s) afectada(s)\n\nCOUNT(*)\n--------\n      10\n(1 fila)",
                     "Listo (CREATE).\n\n0 fila(s) afectada(s)\n\n1 fila(s) afectada(s)\n\nCOUNT(*)\n--------\n       8\n(1 fila)",
                     "Listo (CREATE).\n\n0 fila(s) afectada(s)\n\n1 fila(s) afectada(s)\n\nCOUNT(*)\n--------\n       9\n(1 fila)",
                     "Error: UNIQUE constraint failed: clientes.nombre"],
            correct=2,
            why="Con el índice único, 'Ana' ya existe y `OR IGNORE` la descarta sin error (0 filas afectadas); 'Zoe' sí entra. De 8 clientes se pasa a 9, no a 10."),
        sabotage=dict(
            code=r'''CREATE INDEX idx_pedidos_cliente ON pedidos (fecha);
CREATE INDEX idx_productos_categoria ON productos (categoria);
CREATE INDEX ux_clientes_nombre ON clientes (nombre);
''',
            story="El bibliotecario ordenó el índice por fecha de impresión, y el índice 'único' dejó pasar dos Anas idénticas.",
            bugs=2),
        hints=[
            'Un índice se crea con `CREATE INDEX nombre ON tabla (columna);`.',
            'Para impedir repetidos, añade una palabra justo después de `CREATE`. Son tres sentencias, una por índice.',
            'Revisa bien cuál es la columna de cada índice: la tabla y la columna del enunciado.',
        ]),
    "7.2": dict(
        piece=dict(layer='Integridad', name='Traspasos seguros', why='Agrupa cambios en una transacción para que se apliquen completos o ninguno.'),
        incident=dict(
            story='El endpoint de traspaso de stock falla con «cannot start a transaction within a transaction».',
            log='Error en la línea 3: cannot start a transaction within a transaction\n    BEGIN;',
            code=r'''BEGIN;
UPDATE productos SET stock = stock - 5 WHERE id = 1;
BEGIN;
UPDATE productos SET stock = stock + 5 WHERE id = 7;
COMMIT;
COMMIT;
''',
            options=[
                'UPDATE no puede ir dentro de una transacción si modifica dos filas distintas.',
                'El COMMIT debe ir antes del segundo UPDATE, no al final.',
                'SQLite solo admite una transacción por tabla.',
                'Hay un BEGIN dentro de otro: SQLite no anida transacciones. El segundo BEGIN sobra (o debe ser un SAVEPOINT) y un solo COMMIT cierra todo.',
            ],
            correct=3,
            why='Quien llama abre la transacción, y las funciones auxiliares no deberían abrir otra. Para pasos internos que se puedan deshacer por separado usa SAVEPOINT nombre y RELEASE nombre.'),
        decide=dict(
            kind='tradeoff',
            q='Vas a cargar un millón de filas con INSERT. ¿Una transacción por fila, una gigante para todo, o por lotes?',
            options=[
                'Por lotes (por ejemplo, cada 10 000 filas): una por fila paga la escritura a disco un millón de veces, y una gigante bloquea a los demás y, si falla, lo pierdes todo.',
                'Una por fila: es la más segura y rápida porque cada fila queda guardada al instante.',
                'Una sola para todo, siempre: es lo más rápido y nunca da problemas.',
                'Sin transacción: es lo más rápido porque no hay nada que confirmar.',
            ],
            correct=0,
            why='Sin BEGIN, cada INSERT es su propia transacción y confirma en disco por separado: lo más lento. El lote equilibra velocidad, bloqueo y reintentos. Cambiaría si la carga es pequeña (todo en una) o si exiges todo o nada estricto.'),
        refactor=dict(
            story='El traspaso y el ROLLBACK dejan los datos bien, pero el traspaso se partió en dos transacciones y la prueba se llena de UPDATE inútiles.',
            code=r'''BEGIN;
UPDATE productos SET stock = stock - 5 WHERE id = 1;
COMMIT;
BEGIN;
UPDATE productos SET stock = stock + 5 WHERE id = 7;
COMMIT;

BEGIN;
UPDATE productos SET precio = 1.0 WHERE id = 4;
UPDATE productos SET precio = 2.0 WHERE id = 4;
UPDATE productos SET precio = 1.0 WHERE id = 4;
ROLLBACK;
''',
            smells=[
                'El traspaso son dos transacciones: si falla entre ellas, el stock se pierde.',
                'Tres UPDATE al mismo precio, dos de ellos sin efecto.',
                'Tantos COMMIT como pasos, en vez de uno por cada operación completa.',
            ],
            rules=[
                ('Dos transacciones en total', r"(?i)\bBEGIN\b", 0, 2),
                ('Un solo COMMIT', r"(?i)\bCOMMIT\b", 0, 1),
                ('Solo tres UPDATE', r"(?i)\bUPDATE\b", 0, 3),
            ],
            solution=r'''BEGIN;
UPDATE productos SET stock = stock - 5 WHERE id = 1;
UPDATE productos SET stock = stock + 5 WHERE id = 7;
COMMIT;

BEGIN;
UPDATE productos SET precio = 1.0 WHERE id = 4;
ROLLBACK;
'''),
        predict=dict(
            code=r'''BEGIN;
UPDATE productos SET stock = 0 WHERE id = 1;
ROLLBACK;
BEGIN;
UPDATE productos SET stock = stock + 1 WHERE id = 1;
COMMIT;
SELECT stock FROM productos WHERE id = 1;
''',
            options=["Listo (BEGIN).\n\n1 fila(s) afectada(s)\n\nListo (ROLLBACK).\n\nListo (BEGIN).\n\n1 fila(s) afectada(s)\n\nListo (COMMIT).\n\nstock\n-----\n    1\n(1 fila)",
                     "Listo (BEGIN).\n\n1 fila(s) afectada(s)\n\nListo (ROLLBACK).\n\nListo (BEGIN).\n\n1 fila(s) afectada(s)\n\nListo (COMMIT).\n\nstock\n-----\n   41\n(1 fila)",
                     "Listo (BEGIN).\n\n1 fila(s) afectada(s)\n\nListo (ROLLBACK).\n\nListo (BEGIN).\n\n1 fila(s) afectada(s)\n\nListo (COMMIT).\n\nstock\n-----\n   40\n(1 fila)",
                     "Listo (BEGIN).\n\n1 fila(s) afectada(s)\n\nListo (ROLLBACK).\n\nListo (BEGIN).\n\n1 fila(s) afectada(s)\n\nListo (COMMIT).\n\nstock\n-----\n    0\n(1 fila)"],
            correct=1,
            why="`ROLLBACK` deshace el `UPDATE` que ponía stock en 0, así que el stock sigue en 40. Después el `COMMIT` confirma el +1 y queda 41."),
        sabotage=dict(
            code=r'''BEGIN;
UPDATE productos SET stock = stock - 5 WHERE id = 1;
UPDATE productos SET stock = stock + 50 WHERE id = 7;
COMMIT;

BEGIN;
UPDATE productos SET precio = 1.0 WHERE id = 4;
COMMIT;
''',
            story="La Laptop se vendió a 1 dólar para siempre y el cable HDMI se multiplicó como conejos. Nadie apretó ROLLBACK a tiempo.",
            bugs=2),
        hints=[
            'Una transacción agrupa cambios entre `BEGIN` y `COMMIT` o `ROLLBACK`.',
            'La primera resta y suma stock y se confirma. La segunda cambia el precio y se deshace.',
            'Cada `BEGIN` necesita su propio cierre; no mezcles los dos bloques.',
        ]),
    "8.1": dict(
        piece=dict(layer='Agregados/Reportes', name='Vista de totales', why='Guarda una consulta compleja con nombre para reutilizarla como si fuera una tabla.'),
        incident=dict(
            story='Reporte: la vista dice que Ana hizo 5 pedidos, pero hizo 3.',
            log='Listo (CREATE).\n\ncliente | pedidos | gastado\n--------+---------+--------\nAna     |       5 |   201.7\nBruno   |       3 |   838.5\nCarla   |       2 |    43.0\nDiego   |       3 |   590.0\nElena   |       4 |   374.9\n(5 filas)',
            code=r'''CREATE VIEW v_lineas AS
SELECT p.id AS pedido_id, c.nombre AS cliente, pr.precio * d.cantidad AS subtotal
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN detalle d ON d.pedido_id = p.id
JOIN productos pr ON pr.id = d.producto_id;

WITH resumen AS (
  SELECT cliente, COUNT(*) AS pedidos, SUM(subtotal) AS gastado
  FROM v_lineas
  GROUP BY cliente
)
SELECT cliente, pedidos, gastado FROM resumen ORDER BY cliente;
''',
            options=[
                'COUNT(*) no funciona sobre vistas; hay que contar en la tabla original.',
                'La vista tiene una fila por línea de detalle, no por pedido, y COUNT(*) cuenta líneas. Hay que usar COUNT(DISTINCT pedido_id).',
                'La CTE ejecuta la vista dos veces y duplica cada fila.',
                'GROUP BY cliente mezcla a los clientes que tienen el mismo nombre.',
            ],
            correct=1,
            why='Una vista es una consulta guardada con el mismo nivel de detalle que tenía: si sale una fila por línea, así llega a quien la use. Cuenta pedidos con COUNT(DISTINCT pedido_id), o crea la vista a nivel de pedido.'),
        decide=dict(
            kind='tradeoff',
            q='La consulta de totales por pedido se usa en seis reportes. ¿La repites como CTE en cada uno o creas la vista v_pedidos_total?',
            options=[
                'Repetirla: cada reporte queda autónomo y no hay riesgo de que alguien la rompa.',
                'Una vista guarda los resultados, así que se calcula una sola vez para siempre.',
                'Da igual: una vista y una CTE son el mismo objeto con otro nombre.',
                'La vista: la lógica vive en un solo lugar y se corrige una vez; pero recalcula la consulta cada vez que se usa, y si es pesada conviene guardar el resultado en una tabla resumen.',
            ],
            correct=3,
            why='Una vista no guarda datos, guarda la receta. Gana en mantenimiento y pierde si es costosa y se consulta mucho. Una CTE vive solo dentro de su consulta; sirve para ordenar una consulta, no para compartir lógica.'),
        refactor=dict(
            story='La vista y la CTE dan los datos correctos, pero la CTE repite todos los JOIN que la vista ya resuelve.',
            code=r'''CREATE VIEW v_pedidos_total AS
SELECT p.id AS pedido_id, c.nombre AS cliente, ROUND(SUM(pr.precio * d.cantidad), 2) AS total
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN detalle d ON d.pedido_id = p.id
JOIN productos pr ON pr.id = d.producto_id
GROUP BY p.id;

WITH gasto AS (
  SELECT c.nombre AS cliente, SUM(pr.precio * d.cantidad) AS gastado
  FROM pedidos p
  JOIN clientes c ON c.id = p.cliente_id
  JOIN detalle d ON d.pedido_id = p.id
  JOIN productos pr ON pr.id = d.producto_id
  GROUP BY c.nombre
)
SELECT cliente, gastado FROM gasto WHERE gastado > 300 ORDER BY gastado DESC;
''',
            smells=[
                'La CTE vuelve a unir cuatro tablas en vez de apoyarse en la vista.',
                'La lógica de los totales está escrita dos veces: si cambia, hay que acordarse de las dos.',
                'Alias de una letra que obligan a recordar quién es quién.',
            ],
            rules=[
                ('La CTE se apoya en la vista', r"(?i)\bFROM\s+v_pedidos_total\b", 1, 1),
                ('Los JOIN solo viven en la vista', r"(?i)\bJOIN\b", 0, 3),
            ],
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
'''),
        predict=dict(
            code=r'''WITH caros AS (
  SELECT * FROM productos WHERE precio > 100
)
SELECT categoria, COUNT(*) FROM caros
GROUP BY categoria ORDER BY categoria;
''',
            options=["categoria    | COUNT(*)\n-------------+---------\nComputadoras |        2\nPantallas    |        1\n(2 filas)",
                     "categoria    | COUNT(*)\n-------------+---------\nAccesorios   |        2\nAudio        |        2\nComputadoras |        2\nPantallas    |        1\nPeriféricos  |        3\n(5 filas)",
                     "categoria    | COUNT(*)\n-------------+---------\nComputadoras |        1\nPantallas    |        1\n(2 filas)",
                     "categoria    | COUNT(*)\n-------------+---------\nPantallas    |        1\nComputadoras |        2\n(2 filas)"],
            correct=0,
            why="La CTE `caros` es una tabla temporal con solo los productos de más de 100 (Monitor, Laptop y Tablet). La consulta final agrupa esa tabla, no la original."),
        sabotage=dict(
            code=r'''CREATE VIEW v_pedidos_total AS
SELECT p.id AS pedido_id, c.nombre AS cliente, ROUND(SUM(pr.precio + d.cantidad), 2) AS total
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN detalle d ON d.pedido_id = p.id
JOIN productos pr ON pr.id = d.producto_id
GROUP BY p.id;

WITH gasto AS (
  SELECT cliente, SUM(total) AS gastado FROM v_pedidos_total GROUP BY cliente
)
SELECT cliente, gastado FROM gasto WHERE gastado < 300 ORDER BY gastado DESC;
''',
            story="La vista sumó precio más cantidad, así que 2 cables HDMI valían lo mismo que 8 dólares. Los grandes compradores no salieron en el informe.",
            bugs=2),
        hints=[
            'Una vista guarda una consulta con nombre y una CTE es una vista temporal con `WITH`.',
            'Para el total, multiplica precio por cantidad, suma por pedido y redondea. La CTE suma `total` por `cliente` desde la vista.',
            'Para la vista necesitas cuatro tablas unidas y `GROUP BY` por pedido; la CTE solo lee la vista.',
        ]),
    "8.2": dict(
        piece=dict(layer='Consultas', name='Catálogo paginado', why='Entrega resultados por páginas y con búsqueda, como los necesita un backend.'),
        incident=dict(
            story='La paginación del catálogo dice que hay 3 páginas, pero el producto 10 nunca se alcanza.',
            log='paginas\n-------\n      3\n(1 fila)',
            code=r'''SELECT COUNT(*) / 3 AS paginas FROM productos;
''',
            options=[
                'COUNT(*) cuenta mal cuando hay productos agotados.',
                'AS paginas no puede nombrar una división.',
                'Falta un GROUP BY para que COUNT divida por página.',
                'La división entre enteros trunca (10 / 3 da 3) y la última página queda fuera; hay que redondear hacia arriba con (COUNT(*) + 2) / 3.',
            ],
            correct=3,
            why='Entre dos enteros, SQLite divide sin decimales y tira el resto. Para redondear hacia arriba con páginas de tamaño n suma n - 1 antes de dividir: (total + n - 1) / n.'),
        decide=dict(
            kind='tradeoff',
            q='Tienes un listado enorme y quieres paginarlo. ¿Usas LIMIT con OFFSET o paginación por clave (WHERE id > último visto)?',
            code=r'''SELECT id, nombre FROM productos ORDER BY id LIMIT 20 OFFSET 100000;
''',
            options=[
                'OFFSET siempre: es simple y el costo no depende de la página.',
                'Paginación por clave siempre: nunca tiene desventajas frente a OFFSET.',
                'OFFSET para tablas chicas y páginas con número; paginación por clave (WHERE id > último_visto ORDER BY id LIMIT 20) para listas largas o infinitas, porque OFFSET recorre y descarta todas las filas anteriores y, si insertan filas mientras lees, repite o salta registros.',
                'Cargar toda la tabla y paginar en el navegador.',
            ],
            correct=2,
            why='OFFSET es cómodo para saltar a la página 7, pero su costo crece con la profundidad. La paginación por clave es rápida y estable, pero no permite saltar a una página cualquiera. Elige según quien consume la lista.'),
        refactor=dict(
            story='Las tres consultas del backend funcionan, pero hay condiciones de relleno, un CASE para redondear y un OFFSET calculado a mano.',
            code=r'''SELECT id, nombre FROM productos ORDER BY id LIMIT 3 OFFSET (2 - 1) * 3;

SELECT nombre, precio FROM productos
WHERE NOT stock <= 0 AND (nombre LIKE '%a%' OR nombre LIKE '%A%')
ORDER BY precio
LIMIT 3;

SELECT CASE WHEN COUNT(*) % 3 = 0 THEN COUNT(*) / 3 ELSE COUNT(*) / 3 + 1 END AS paginas
FROM productos;
''',
            smells=[
                'Un LIKE repetido para mayúsculas que LIKE ya ignora.',
                'Una doble negación para decir que hay stock.',
                'Un CASE para redondear hacia arriba que una suma resuelve.',
            ],
            rules=[
                ('Sin CASE', r"(?i)\bCASE\b", 0, 0),
                ('Un solo LIKE', r"(?i)\bLIKE\b", 0, 1),
                ('Sin OR', r"(?i)\bOR\b", 0, 0),
            ],
            solution=r'''SELECT id, nombre FROM productos ORDER BY id LIMIT 3 OFFSET 3;

SELECT nombre, precio
FROM productos
WHERE stock > 0 AND nombre LIKE '%a%'
ORDER BY precio
LIMIT 3;

SELECT (COUNT(*) + 2) / 3 AS paginas FROM productos;
'''),
        predict=dict(
            code=r'''SELECT id, nombre FROM productos
ORDER BY id
LIMIT 3 OFFSET 2;
''',
            options=["id | nombre\n---+------------\n 4 | Laptop\n 5 | Auriculares\n 6 | Parlante\n(3 filas)",
                     "id | nombre\n---+--------\n 2 | Ratón\n 3 | Monitor\n 4 | Laptop\n(3 filas)",
                     "id | nombre\n---+--------\n 1 | Teclado\n 2 | Ratón\n 3 | Monitor\n(3 filas)",
                     "id | nombre\n---+------------\n 3 | Monitor\n 4 | Laptop\n 5 | Auriculares\n(3 filas)"],
            correct=3,
            why="`OFFSET 2` se salta las dos primeras filas (ids 1 y 2) y `LIMIT 3` toma las tres siguientes: 3, 4 y 5. El offset cuenta filas saltadas, no la fila donde empiezas."),
        sabotage=dict(
            code=r'''SELECT id, nombre FROM productos ORDER BY id LIMIT 3 OFFSET 6;

SELECT nombre, precio
FROM productos
WHERE stock > 0 AND nombre LIKE '%a%'
ORDER BY precio DESC
LIMIT 3;

SELECT COUNT(*) / 3 AS paginas FROM productos;
''',
            story="El paginador se saltó la página 2 entera y calculó 3 páginas para 10 productos. El último producto quedó huérfano en una página fantasma.",
            bugs=3),
        hints=[
            'La paginación se hace con `LIMIT` (cuántas filas) y `OFFSET` (cuántas saltar).',
            'Página 2 con 3 por página: salta las 3 de la página 1. El número de páginas es una división entera sobre el conteo.',
            '`(COUNT(*) + 2) / 3` redondea hacia arriba la división entre 3; el OFFSET es (página - 1) × tamaño.',
        ]),
    "8.3": dict(
        piece=dict(layer='Esquema', name='Base de la librería', why='Diseña desde cero las tablas, relaciones y restricciones de un negocio completo.'),
        incident=dict(
            story='El script de carga de la tienda de libros se detiene con «FOREIGN KEY constraint failed» en el primer libro.',
            log="Error en la línea 6: FOREIGN KEY constraint failed\n    INSERT INTO libros (id, titulo, autor_id, precio) VALUES (1, 'Mapas del viento', 1, 20.0);",
            code=r'''CREATE TABLE autores (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE libros (
  id INTEGER PRIMARY KEY, titulo TEXT NOT NULL,
  autor_id INTEGER NOT NULL REFERENCES autores(id), precio REAL NOT NULL CHECK (precio > 0));

INSERT INTO libros (id, titulo, autor_id, precio) VALUES (1, 'Mapas del viento', 1, 20.0);
INSERT INTO autores (id, nombre) VALUES (1, 'Ana Ríos');
''',
            options=[
                'El libro se inserta antes que su autor: la clave foránea exige que el autor 1 ya exista, así que hay que cargar primero la tabla padre (autores) y después libros.',
                'REFERENCES autores(id) debe quitarse de la tabla libros para poder cargar datos.',
                'precio REAL no acepta 20.0 con decimales y la restricción lo rechaza.',
                'El id 1 está reservado por SQLite y no puede usarse como autor.',
            ],
            correct=0,
            why='El orden de carga sigue las referencias: primero los padres (autores), luego los hijos (libros) y al final los nietos (ventas). Para borrar, el orden inverso.'),
        decide=dict(
            kind='tradeoff',
            q='En libros.precio guardas dinero. ¿Usas REAL (20.0) o INTEGER en centavos (2000)?',
            options=[
                'REAL: es un número con decimales, que es justo lo que necesita el dinero, sin ninguna pega.',
                'INTEGER en centavos: los decimales binarios no son exactos (0.1 + 0.2 no da 0.3) y al sumar miles de ventas los errores se acumulan; el costo es convertir al mostrar.',
                'TEXT: así se muestra tal cual y nunca se pierde un decimal.',
                'REAL siempre, y redondear en el backend cuando algo no cuadre.',
            ],
            correct=1,
            why='Con dinero real, los céntimos exactos importan. En esta práctica REAL basta por simplicidad; en un sistema de cobros usa centavos enteros o un tipo decimal exacto. Cambiaría si solo muestras precios de lista sin sumarlos.'),
        refactor=dict(
            story='La base de libros funciona, pero la carga son once INSERT sueltos y el reporte usa alias de una letra.',
            code=r'''CREATE TABLE autores (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE libros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor_id INTEGER NOT NULL REFERENCES autores(id), precio REAL NOT NULL CHECK (precio > 0));
CREATE TABLE ventas (id INTEGER PRIMARY KEY, libro_id INTEGER NOT NULL REFERENCES libros(id), cantidad INTEGER NOT NULL CHECK (cantidad > 0));

INSERT INTO autores (id, nombre) VALUES (1, 'Ana Ríos');
INSERT INTO autores (id, nombre) VALUES (2, 'Luis Mora');
INSERT INTO libros (id, titulo, autor_id, precio) VALUES (1, 'Mapas del viento', 1, 20.0);
INSERT INTO libros (id, titulo, autor_id, precio) VALUES (2, 'La casa de sal', 1, 15.5);
INSERT INTO libros (id, titulo, autor_id, precio) VALUES (3, 'Cien rutas', 2, 30.0);
INSERT INTO libros (id, titulo, autor_id, precio) VALUES (4, 'Un verano corto', 2, 12.0);
INSERT INTO ventas (id, libro_id, cantidad) VALUES (1, 1, 2);
INSERT INTO ventas (id, libro_id, cantidad) VALUES (2, 1, 1);
INSERT INTO ventas (id, libro_id, cantidad) VALUES (3, 2, 4);
INSERT INTO ventas (id, libro_id, cantidad) VALUES (4, 3, 1);
INSERT INTO ventas (id, libro_id, cantidad) VALUES (5, 4, 3);

SELECT a.nombre, SUM(l.precio * v.cantidad) AS ingresos
FROM ventas v
JOIN libros l ON l.id = v.libro_id
JOIN autores a ON a.id = l.autor_id
GROUP BY a.id
ORDER BY ingresos DESC;
''',
            smells=[
                'Un INSERT por cada fila cuando uno solo puede cargar varias.',
                'Alias de una letra (a, l, v) en el reporte.',
                'Las tres tablas están en una sola línea larga cada una, difíciles de leer.',
            ],
            rules=[
                ('Los libros se cargan con un solo INSERT', r"(?i)INSERT\s+INTO\s+libros", 0, 1),
                ('Las ventas se cargan con un solo INSERT', r"(?i)INSERT\s+INTO\s+ventas", 0, 1),
                ('Sin alias de una letra', r"\b[a-z]\.\w", 0, 0),
            ],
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

SELECT autores.nombre, SUM(libros.precio * ventas.cantidad) AS ingresos
FROM ventas
JOIN libros ON libros.id = ventas.libro_id
JOIN autores ON autores.id = libros.autor_id
GROUP BY autores.id
ORDER BY ingresos DESC;
'''),
        predict=dict(
            code=r'''CREATE TABLE autores (id INTEGER PRIMARY KEY, nombre TEXT);
CREATE TABLE libros (id INTEGER PRIMARY KEY, autor_id INTEGER REFERENCES autores(id), precio REAL);
INSERT INTO autores VALUES (1, 'Ana'), (2, 'Luis');
INSERT INTO libros VALUES (1, 1, 20.0), (2, 1, 10.0);
SELECT a.nombre, SUM(l.precio) AS total
FROM autores a
LEFT JOIN libros l ON l.autor_id = a.id
GROUP BY a.id
ORDER BY a.id;
''',
            options=["Listo (CREATE).\n\nListo (CREATE).\n\n2 fila(s) afectada(s)\n\n2 fila(s) afectada(s)\n\nnombre | total\n-------+------\nAna    |  30.0\nLuis   |     0\n(2 filas)",
                     "Listo (CREATE).\n\nListo (CREATE).\n\n2 fila(s) afectada(s)\n\n2 fila(s) afectada(s)\n\nnombre | total\n-------+------\nAna    |  30.0\nLuis   |  NULL\n(2 filas)",
                     "Listo (CREATE).\n\nListo (CREATE).\n\n2 fila(s) afectada(s)\n\n2 fila(s) afectada(s)\n\nnombre | total\n-------+------\nAna    |  30.0\n(1 fila)",
                     "Listo (CREATE).\n\nListo (CREATE).\n\n2 fila(s) afectada(s)\n\n2 fila(s) afectada(s)\n\nnombre | total\n-------+------\nAna    |  15.0\nLuis   |  NULL\n(2 filas)"],
            correct=1,
            why="`LEFT JOIN` conserva a Luis aunque no tenga libros, y `SUM` de nada da NULL, no 0. Para mostrar 0 hay que usar `COALESCE(SUM(...), 0)`."),
        sabotage=dict(
            code=r'''CREATE TABLE autores (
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

SELECT a.nombre, SUM(l.precio) AS ingresos
FROM ventas v
JOIN libros l ON l.id = v.libro_id
JOIN autores a ON a.id = l.autor_id
GROUP BY a.id
ORDER BY ingresos ASC;
''',
            story="La librería olvidó multiplicar por las copias vendidas y coronó como autor estrella al que menos ganó.",
            bugs=2),
        hints=[
            'Primero las tablas (`CREATE TABLE`), luego los datos (`INSERT`) y al final el reporte (`SELECT`), en ese orden.',
            'Crea las tablas en orden y recuerda que las claves foráneas apuntan hacia atrás. El reporte une las tres tablas.',
            'Los ingresos se calculan en el reporte con una suma de producto precio × cantidad, agrupada por autor; no los escribas a mano.',
        ]),
}
