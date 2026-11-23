# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Interrogando a las tablas", "Primer SELECT", "Aprendes a pedirle datos a una base de datos y a filtrar solo lo que importa."),
    2: ("Orden en la sala", "Domador de ORDER BY", "Ordenas, recortas y resumes miles de filas con un puñado de palabras."),
    3: ("Montones y estadísticas", "Mago de Agrupaciones", "Divide los datos en grupos y saca promedios y totales por categoría."),
    4: ("Tablas que se dan la mano", "Arquitecto de JOINs", "Une tablas separadas para responder preguntas que una sola no puede."),
    5: ("Consultas con cerebro", "Ninja de Subconsultas", "Haces preguntas dentro de preguntas y dejas que la consulta decida con CASE."),
    6: ("Construir y cambiar", "Guardián de los Datos", "Insertas, modificas y borras con cuidado, y diseñas tablas con reglas que las protegen."),
    7: ("Rápido y seguro", "Piloto de Transacciones", "Índices para que todo vuele y transacciones para que nada se rompa a medias."),
    8: ("Modo backend", "Maestro SQL", "Vistas, CTE, paginación y el diseño completo de la base de una tienda."),
}

FUN = {
    "1.1": dict(
        hook="Cada app que usas, de tu banco a tu red social, guarda sus datos en tablas. Hoy aprendes a preguntarles lo que quieras.",
        dato="SQL nació en IBM a principios de los años 70 y su primer nombre fue SEQUEL; por eso mucha gente lo pronuncia \"sícuel\".",
        bug="Olvidar el `;` al final o poner una coma de más antes de FROM: `SELECT nombre, FROM clientes` falla con un *syntax error*."),
    "1.2": dict(
        hook="Una tabla puede tener millones de filas. WHERE es el colador que deja pasar solo las que te interesan.",
        dato="En SQL estándar la igualdad se escribe con un solo `=`, a diferencia de casi todos los lenguajes de programación, que usan `==`.",
        bug="Escribir `WHERE ciudad = Lima` sin comillas: SQL cree que `Lima` es el nombre de una columna y responde *no such column*."),
    "1.3": dict(
        hook="NULL es el fantasma de las bases de datos: está en la fila pero nadie sabe qué hay ahí.",
        dato="En SQL `NULL = NULL` no es verdadero: da NULL (desconocido), porque no se sabe si dos desconocidos son iguales. Por eso existe `IS NULL`.",
        bug="Filtrar con `WHERE edad = NULL`: nunca devuelve ninguna fila. Lo correcto es `WHERE edad IS NULL`."),
    "2.1": dict(
        hook="Los rankings mandan: los más vendidos, los más baratos, los últimos en llegar. ORDER BY más LIMIT y listo.",
        dato="SQLite trata a NULL como el valor más pequeño: con ASC salen primero y con DESC, al final.",
        bug="Confiar en que las filas salen \"en el orden en que las insertaste\". Sin ORDER BY no hay garantía de ningún orden."),
    "2.2": dict(
        hook="Mil filas no caben en tu cabeza, pero un promedio sí. Los agregados convierten montañas de datos en un número.",
        dato="`COUNT(*)` cuenta filas, pero `COUNT(columna)` se salta las filas donde esa columna es NULL.",
        bug="Mezclar una columna normal con un agregado sin GROUP BY, por ejemplo `SELECT nombre, MAX(precio) FROM productos`: el nombre que verás no es confiable."),
    "3.1": dict(
        hook="GROUP BY es hacer montoncitos: todo lo que se parece, junto. Luego cuentas, sumas o promedias cada montón.",
        dato="SQLite deja escribir columnas sueltas junto a un GROUP BY; muchos otros motores lo rechazan con un error, y con razón.",
        bug="Poner en el SELECT una columna que no está en el GROUP BY ni dentro de un agregado: el resultado puede ser un valor al azar de cada grupo."),
    "3.2": dict(
        hook="WHERE filtra filas; HAVING filtra grupos. Parecen primos, pero trabajan en momentos distintos.",
        dato="El orden en que SQL piensa la consulta no es el de escritura: primero FROM, luego WHERE, GROUP BY, HAVING y por último SELECT.",
        bug="Escribir `WHERE AVG(nota) >= 7`: da el error *misuse of aggregate*. Los agregados se filtran con HAVING."),
    "4.1": dict(
        hook="Guardar el nombre del cliente en cada pedido sería repetirlo mil veces. Mejor guardar su id y unir las tablas cuando haga falta.",
        dato="SQLite incorporó RIGHT JOIN y FULL JOIN en la versión 3.39 (2022); antes solo existía LEFT JOIN, y bastaba con invertir el orden de las tablas.",
        bug="Olvidar la condición ON: sin ella cada fila se empareja con todas las demás y obtienes un producto cartesiano gigantesco."),
    "4.2": dict(
        hook="El INNER JOIN solo muestra a los que tienen pareja. El LEFT JOIN también recuerda a los que se quedaron sin ella.",
        dato="Buscar filas sin pareja con LEFT JOIN y `IS NULL` es un patrón tan común que tiene nombre: *anti-join*.",
        bug="Contar con `COUNT(` y un asterisco tras un LEFT JOIN: un cliente sin pedidos da 1 (la fila vacía) en lugar de 0. Cuenta una columna de la tabla derecha."),
    "5.1": dict(
        hook="A veces la pregunta tiene dos pasos: primero averiguar el promedio y luego comparar. Una subconsulta lo hace en una sola frase.",
        dato="Una subconsulta que devuelve una sola fila y una sola columna se llama escalar y se puede usar como si fuera un número cualquiera.",
        bug="Usar `=` con una subconsulta que devuelve varias filas: solo se toma la primera. Si esperas varias, usa IN."),
    "5.2": dict(
        hook="CASE le da a tu consulta la capacidad de decidir: la etiqueta correcta para cada fila sin salir de SQL.",
        dato="CASE forma parte del estándar SQL desde SQL-92, así que funciona casi igual en todos los motores.",
        bug="Olvidar el ELSE: las filas que no cumplen ningún WHEN quedan con NULL y parecen datos que faltan."),
    "6.1": dict(
        hook="Hasta ahora solo mirabas. Ahora puedes cambiar la realidad de la tabla... y también romperla.",
        dato="DELETE o UPDATE sin WHERE afectan todas las filas. Es tan común que muchos equipos ensayan primero con un SELECT con el mismo WHERE.",
        bug="Un UPDATE sin WHERE: todos los productos quedan con el mismo precio. Siempre prueba la condición con un SELECT antes."),
    "6.2": dict(
        hook="Una tabla bien diseñada se defiende sola: rechaza precios negativos, duplicados y referencias a la nada.",
        dato="SQLite no obliga a respetar las claves foráneas a menos que actives `PRAGMA foreign_keys = ON` en cada conexión.",
        bug="Declarar `estrellas INTEGER` sin CHECK: nada impide guardar un 99. La regla debe vivir en la base, no solo en la aplicación."),
    "7.1": dict(
        hook="Buscar sin índice es leer un libro entero para encontrar una palabra. Con índice, vas directo a la página.",
        dato="Los índices de SQLite son árboles B (B-tree): encuentran una fila entre millones con unos pocos saltos.",
        bug="Crear índices en todas las columnas \"por si acaso\": cada INSERT tiene que actualizarlos todos y la base se vuelve más lenta al escribir."),
    "7.2": dict(
        hook="Piensa en transferir dinero: si se cae la luz entre restar y sumar, alguien pierde plata. Las transacciones lo evitan.",
        dato="SQLite se estima como el motor de bases de datos más desplegado del mundo: está dentro de teléfonos, navegadores y muchísimas aplicaciones.",
        bug="Abrir un BEGIN y olvidar el COMMIT: tus cambios parecen estar, pero si la conexión se cierra se pierden."),
    "8.1": dict(
        hook="Cuando una consulta se vuelve un monstruo de cuarenta líneas, ponle nombre: una vista, o una CTE para dividirla en pasos.",
        dato="Las CTE (WITH) llegaron a SQLite en la versión 3.8.3, en 2014.",
        bug="Pensar que una vista guarda datos: no, guarda la consulta. Si cambia la tabla, la vista cambia con ella."),
    "8.2": dict(
        hook="Cada vez que deslizas hacia abajo en una app y aparecen más resultados, detrás hay un LIMIT y un OFFSET.",
        dato="La paginación con OFFSET grande es lenta: la base debe recorrer y descartar todas las filas anteriores antes de devolverte las de la página.",
        bug="Armar la consulta pegando el texto que escribió el usuario: eso es una inyección SQL. Usa siempre parámetros."),
    "8.3": dict(
        hook="Último nivel: de una base vacía a un reporte de ingresos. Diseñas, proteges, cargas y consultas.",
        dato="Una base de datos SQLite completa vive en un solo archivo, así que se puede copiar o enviar como cualquier documento.",
        bug="Cargar los datos antes de crear las restricciones: ya no hay quien rechace las filas malas. Primero las reglas, luego los datos."),
}
