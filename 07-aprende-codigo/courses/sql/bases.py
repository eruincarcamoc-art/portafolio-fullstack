# -*- coding: utf-8 -*-
"""Bases ALTERNATIVAS para las pruebas ocultas 🔒 de SQL (antitrampa).

Misma estructura que TIENDA y ESCUELA (lessons.py) pero con datos distintos. El motor vuelve a ejecutar la consulta del
estudiante sobre cada una y compara con lo que da la solución de referencia: una respuesta con valores escritos a mano
(`SELECT 'Ana', 3 UNION ALL ...`) acierta en los datos del enunciado y falla aquí."""

_T_SCHEMA = r'''CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, ciudad TEXT, edad INTEGER);
CREATE TABLE productos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, categoria TEXT, precio REAL NOT NULL, stock INTEGER NOT NULL);
CREATE TABLE pedidos (id INTEGER PRIMARY KEY, cliente_id INTEGER REFERENCES clientes(id), fecha TEXT, estado TEXT);
CREATE TABLE detalle (pedido_id INTEGER, producto_id INTEGER, cantidad INTEGER);
'''

TIENDA_A = _T_SCHEMA + r'''INSERT INTO clientes VALUES (1,'Zoe','Lima',45),(2,'Iván','Quito',27),(3,'Marta','Lima',NULL),(4,'Pablo','Cusco',33),
  (5,'Rosa','Quito',25),(6,'Tito','Lima',40),(7,'Úrsula',NULL,19),(8,'Kira','Cusco',NULL),(9,'Nora','Lima',31),(10,'Lola','Quito',22);
INSERT INTO productos VALUES (1,'Teclado','Periféricos',22.0,0),(2,'Ratón','Periféricos',9.5,14),(3,'Monitor','Pantallas',210.0,3),
  (4,'Laptop','Computadoras',890.0,9),(5,'Auriculares','Audio',45.0,0),(6,'Parlante','Audio',45.0,22),(7,'Cable USB','Accesorios',4.5,75),
  (8,'Webcam','Periféricos',55.0,6),(9,'Funda','Accesorios',30.0,10),(10,'Tablet','Computadoras',310.0,2),(11,'Micrófono','Audio',72.0,0),
  (12,'Soporte','Accesorios',18.0,28);
INSERT INTO pedidos VALUES (1,1,'2026-01-03','entregado'),(2,1,'2026-01-20','pendiente'),(3,2,'2026-02-02','entregado'),
  (4,4,'2026-02-11','cancelado'),(5,4,'2026-02-28','entregado'),(6,6,'2026-03-09','enviado'),(7,2,'2026-03-15','pendiente'),
  (8,1,'2026-04-01','entregado'),(9,5,'2026-04-12','enviado'),(10,6,'2026-04-30','pendiente'),(11,4,'2026-05-02','entregado');
INSERT INTO detalle VALUES (1,1,2),(1,7,4),(2,3,1),(3,5,1),(3,12,2),(4,4,1),(5,9,3),(5,2,2),(6,10,1),(6,8,1),(7,6,2),(8,3,1),
  (8,7,10),(9,12,1),(10,4,1),(10,9,2),(11,2,1),(11,6,3);
'''

TIENDA_B = _T_SCHEMA + r'''INSERT INTO clientes VALUES (1,'Olga','Lima',52),(2,'Raúl','Bogotá',18),(3,'Sara','Quito',NULL),(4,'Tomás','Lima',29),
  (5,'Vera','Bogotá',36),(6,'Alma','Quito',24),(7,'Beto',NULL,NULL),(8,'Cleo','Lima',21),(9,'Dani','Quito',44),(10,'Eva','Lima',38);
INSERT INTO productos VALUES (1,'Teclado','Periféricos',31.0,12),(2,'Ratón','Periféricos',15.0,0),(3,'Monitor','Pantallas',150.0,0),
  (4,'Laptop','Computadoras',620.0,4),(5,'Auriculares','Audio',38.0,16),(6,'Parlante','Audio',85.0,7),(7,'Cable HDMI','Accesorios',7.5,0),
  (8,'Webcam','Periféricos',30.0,9),(9,'Mochila','Accesorios',29.9,18),(10,'Tablet','Computadoras',280.0,11),(11,'Alfombrilla','Accesorios',8.0,40);
INSERT INTO pedidos VALUES (1,2,'2026-01-08','pendiente'),(2,2,'2026-01-30','entregado'),(3,5,'2026-02-12','entregado'),
  (4,1,'2026-02-18','cancelado'),(5,1,'2026-03-03','pendiente'),(6,4,'2026-03-22','enviado'),(7,5,'2026-04-04','entregado'),
  (8,4,'2026-04-19','pendiente'),(9,9,'2026-05-06','entregado'),(10,2,'2026-05-20','cancelado');
INSERT INTO detalle VALUES (1,4,1),(1,7,3),(2,1,2),(3,6,2),(3,9,1),(3,11,2),(4,3,1),(5,10,1),(5,5,2),(6,2,4),(7,8,1),(7,11,5),
  (8,1,1),(9,4,1),(9,6,1),(10,9,2);
'''

TIENDA_C = _T_SCHEMA + r'''INSERT INTO clientes VALUES (1,'Ana','Lima',60),(2,'Zed','Lima',17),(3,'Oli',NULL,NULL);
INSERT INTO productos VALUES (1,'Teclado','Periféricos',55.0,0),(2,'Webcam','Periféricos',50.0,3),(3,'Monitor','Pantallas',300.0,1),
  (4,'Papel','Oficina',2.0,500);
INSERT INTO pedidos VALUES (1,1,'2026-06-01','pendiente'),(2,1,'2026-06-02','entregado'),(3,2,'2026-06-03','pendiente');
INSERT INTO detalle VALUES (1,3,1),(2,4,10),(2,2,1),(3,1,1),(3,2,2);
'''

TIENDAS = [TIENDA_A, TIENDA_B, TIENDA_C]

_E_SCHEMA = r'''CREATE TABLE estudiantes (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, grado INTEGER);
CREATE TABLE materias (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
CREATE TABLE notas (estudiante_id INTEGER, materia_id INTEGER, nota REAL);
'''

ESCUELA_A = _E_SCHEMA + r'''INSERT INTO estudiantes VALUES (1,'Pía',9),(2,'Raúl',9),(3,'Inés',10),(4,'Omar',10),(5,'Tamara',9),(6,'Vicente',10),(7,'Willy',9);
INSERT INTO materias VALUES (1,'Física'),(2,'Lengua'),(3,'Arte');
INSERT INTO notas VALUES (1,1,9.5),(1,2,8.0),(1,3,9.0),(2,1,6.0),(2,2,5.0),(2,3,6.5),(3,1,7.0),(3,2,7.0),(3,3,7.0),(4,1,3.5),
  (4,2,6.0),(4,3,4.0),(5,1,8.5),(5,2,9.5),(5,3,6.0),(6,1,6.0),(6,2,6.5),(7,1,10.0),(7,2,6.0),(7,3,6.0);
'''

ESCUELA_B = _E_SCHEMA + r'''INSERT INTO estudiantes VALUES (1,'Gala',11),(2,'Hugo',11),(3,'Iris',10),(4,'Joel',10);
INSERT INTO materias VALUES (1,'Biología'),(2,'Ética'),(3,'Música');
INSERT INTO notas VALUES (1,1,7.0),(1,2,7.5),(2,1,4.0),(2,2,4.5),(2,3,5.0),(3,1,6.0),(3,3,6.0),(3,2,8.0),(4,1,9.0),(4,2,9.0),(4,3,9.0);
'''

ESCUELAS = [ESCUELA_A, ESCUELA_B]
