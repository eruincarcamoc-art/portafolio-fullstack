# -*- coding: utf-8 -*-
# Semana 8 del curso de Python: biblioteca estándar, backend simulado y proyecto final.
from .lessons import L

L(week=8, id="8.1", title="Biblioteca estándar, decoradores y generadores",
  ideas=[
    "Python trae \"las pilas incluidas\": `import datetime`, `import collections`, `import math`, `import json`... sin instalar nada. Con `from datetime import date` importas solo lo que necesitas.",
    "`date(2024, 3, 15)` crea una fecha fija y `date.fromisoformat(\"2024-03-15\")` convierte un texto `AAAA-MM-DD`. Restar dos fechas da un `timedelta`, cuyo `.days` son los días. `.weekday()` da 0 para lunes y 6 para domingo.",
    "`collections.Counter(lista)` cuenta repeticiones y `.most_common(n)` devuelve las n más frecuentes como lista de tuplas. `defaultdict(list)` crea valores por defecto solos.",
    "Un **decorador** es una función que envuelve a otra para añadirle comportamiento sin tocarla: se aplica con `@nombre` justo encima del `def`. Es la base de rutas en frameworks como Flask o FastAPI.",
    "Un **generador** usa `yield` para producir valores uno a uno, sin guardar toda la lista en memoria: `for x in mi_generador():` o `list(mi_generador())`.",
  ],
  code=r'''from datetime import date
from collections import Counter
import functools

# Fechas fijas
inicio = date(2024, 1, 1)
fin = date.fromisoformat("2024-03-01")
print("Días entre fechas:", (fin - inicio).days)
print("Día de la semana (0 = lunes):", inicio.weekday())

# Counter
print(Counter("abracadabra").most_common(2))


# Decorador: cuenta cuántas veces se llama a una función
def contar_llamadas(funcion):
    @functools.wraps(funcion)
    def envoltura(*args, **kwargs):
        envoltura.llamadas += 1
        return funcion(*args, **kwargs)
    envoltura.llamadas = 0
    return envoltura


@contar_llamadas
def sumar(a, b):
    return a + b


sumar(1, 2)
sumar(3, 4)
print("sumar se llamó", sumar.llamadas, "veces")


# Generador
def cuenta_regresiva(n):
    while n > 0:
        yield n
        n -= 1


print(list(cuenta_regresiva(3)))
''',
  exercise="Escribe `dias_entre(fecha1, fecha2)` (textos `AAAA-MM-DD`; devuelve los días que pasan de la primera a la segunda, negativo si la segunda es anterior), `dia_semana(fecha)` (devuelve `\"lunes\"`, `\"martes\"`, ... `\"domingo\"`) y `mas_comunes(palabras, n)` que devuelva con `Counter` una lista de tuplas `(palabra, veces)` con las `n` palabras más repetidas.",
  solution=r'''from datetime import date
from collections import Counter

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def dias_entre(fecha1, fecha2):
    return (date.fromisoformat(fecha2) - date.fromisoformat(fecha1)).days


def dia_semana(fecha):
    return DIAS[date.fromisoformat(fecha).weekday()]


def mas_comunes(palabras, n):
    return Counter(palabras).most_common(n)


if __name__ == "__main__":
    print(dias_entre("2024-01-01", "2024-03-01"))
    print(dia_semana("2024-01-01"))
    print(mas_comunes(["a", "b", "a", "c", "a", "b"], 2))
''',
  quiz=[
    ("¿Qué devuelve `(date(2024, 3, 1) - date(2024, 2, 1)).days`?",
     ["28", "29", "30", "31"], 1,
     "2024 es bisiesto, así que febrero tiene 29 días."),
    ("¿Qué palabra convierte una función en un generador?",
     ["return", "yield", "generate", "async"], 1,
     "`yield` entrega un valor y pausa la función; la siguiente vuelta del bucle continúa desde ahí."),
    ("¿Qué devuelve `Counter(\"aab\").most_common(1)`?",
     ["[('a', 2)]", "[('b', 1)]", "{'a': 2}", "('a', 2)"], 0,
     "`most_common` devuelve una lista de tuplas `(elemento, veces)`, de la más a la menos frecuente."),
  ])

L(week=8, id="8.2", title="Tu primer backend simulado",
  ideas=[
    "Un backend recibe **peticiones** (método + ruta + datos) y devuelve **respuestas** (código de estado + cuerpo). Aquí lo simulamos con funciones y diccionarios, sin red.",
    "Códigos de estado clave: `200` OK, `201` creado, `400` petición inválida, `404` no encontrado. Un buen backend siempre responde con el código correcto.",
    "Un diccionario de rutas `{(\"GET\", \"/hola\"): funcion}` hace de enrutador. Con un **decorador** puedes registrar las rutas de forma elegante, como Flask: `@ruta(\"GET\", \"/hola\")`.",
    "Valida lo que llega antes de guardarlo: un cuerpo sin nombre o con precio negativo debe responder `400`, no romper el servidor.",
    "Si guardas el estado dentro de una función `crear_api()`, cada llamada crea un servidor con sus propios datos: así se hacen pruebas sin mezclar nada.",
  ],
  code=r'''RUTAS = {}


def ruta(metodo, camino):
    def registrar(funcion):
        RUTAS[(metodo, camino)] = funcion
        return funcion
    return registrar


@ruta("GET", "/hola")
def hola():
    return {"status": 200, "body": {"mensaje": "¡Hola desde el backend!"}}


@ruta("GET", "/salud")
def salud():
    return {"status": 200, "body": {"ok": True}}


def manejar(metodo, camino):
    funcion = RUTAS.get((metodo, camino))
    if funcion is None:
        return {"status": 404, "body": {"error": "no encontrado"}}
    return funcion()


if __name__ == "__main__":
    for m, c in [("GET", "/hola"), ("GET", "/salud"), ("GET", "/nada")]:
        print(m, c, "->", manejar(m, c))
''',
  exercise="Escribe `crear_api()` que devuelva una función `manejar(metodo, ruta, cuerpo=None)`. Empieza con dos productos: `{\"id\": 1, \"nombre\": \"Teclado\", \"precio\": 30}` y `{\"id\": 2, \"nombre\": \"Mouse\", \"precio\": 12}`. Responde con diccionarios `{\"status\": ..., \"body\": ...}`: `GET /productos` (200, la lista), `GET /productos/<id>` (200 con el producto, o 404 si no existe), `POST /productos` (201 con el producto nuevo y su id siguiente; 400 si falta `nombre` o si `precio` no es un número mayor que 0) y 404 para cualquier otra ruta.",
  solution=r'''def crear_api():
    productos = [
        {"id": 1, "nombre": "Teclado", "precio": 30},
        {"id": 2, "nombre": "Mouse", "precio": 12},
    ]

    def manejar(metodo, ruta, cuerpo=None):
        if metodo == "GET" and ruta == "/productos":
            return {"status": 200, "body": productos}
        if metodo == "GET" and ruta.startswith("/productos/"):
            pid = ruta.split("/")[-1]
            for p in productos:
                if str(p["id"]) == pid:
                    return {"status": 200, "body": p}
            return {"status": 404, "body": {"error": "producto no encontrado"}}
        if metodo == "POST" and ruta == "/productos":
            cuerpo = cuerpo or {}
            nombre = cuerpo.get("nombre")
            precio = cuerpo.get("precio")
            if not nombre or not isinstance(precio, (int, float)) or precio <= 0:
                return {"status": 400, "body": {"error": "datos inválidos"}}
            nuevo = {"id": len(productos) + 1, "nombre": nombre, "precio": precio}
            productos.append(nuevo)
            return {"status": 201, "body": nuevo}
        return {"status": 404, "body": {"error": "ruta no encontrada"}}

    return manejar


if __name__ == "__main__":
    api = crear_api()
    print(api("GET", "/productos"))
    print(api("POST", "/productos", {"nombre": "Monitor", "precio": 150}))
''',
  quiz=[
    ("¿Qué código de estado se usa cuando se crea un recurso nuevo?",
     ["200", "201", "400", "404"], 1,
     "`201 Created` es la respuesta estándar tras un POST exitoso que crea algo."),
    ("¿Qué hace un decorador como `@ruta(\"GET\", \"/hola\")` en este diseño?",
     ["Ejecuta la función de inmediato", "Registra la función en el enrutador", "Cambia el método HTTP", "Cierra el servidor"], 1,
     "El decorador guarda la función en el diccionario de rutas; después `manejar` la busca por método y ruta."),
    ("Un cliente envía un POST con datos inválidos. ¿Qué estado responde la API?",
     ["200", "404", "500", "400"], 3,
     "`400 Bad Request` indica que el error es del cliente. `404` es recurso inexistente y `500` un fallo del servidor."),
  ])

L(week=8, id="8.3", title="Proyecto final: gestor de tareas",
  ideas=[
    "Vas a juntar todo: una **clase** `GestorTareas` con la lógica, **listas y diccionarios** para guardar las tareas y un **menú interactivo** con `input()`.",
    "Separa lógica y pantalla: la clase solo guarda y calcula; el menú vive dentro de `if __name__ == \"__main__\":` para que las pruebas puedan cargar tu archivo sin que se quede esperando datos.",
    "Cada tarea puede ser un diccionario `{\"id\": 1, \"titulo\": \"Comprar pan\", \"hecha\": False}`. `listar()` devuelve textos como `[x] Comprar pan` o `[ ] Estudiar Python`.",
    "El menú debe terminar bien cuando se acaban los datos de entrada: atrapa `EOFError` con `try`/`except`.",
    "Ideas para llevarlo más lejos: guardar las tareas en un archivo JSON con `json.dump`, añadir fechas con `datetime`, o convertirlo en una API como la de la lección anterior.",
  ],
  code=r'''class GestorTareas:
    def __init__(self):
        self._tareas = []

    def agregar(self, titulo):
        tarea = {"id": len(self._tareas) + 1, "titulo": titulo, "hecha": False}
        self._tareas.append(tarea)
        return tarea["id"]

    def listar(self):
        return [("[x] " if t["hecha"] else "[ ] ") + t["titulo"] for t in self._tareas]


def menu():
    gestor = GestorTareas()
    while True:
        try:
            opcion = input("1 agregar, 2 listar, 0 salir > ").strip()
            if opcion == "1":
                gestor.agregar(input("Título: "))
            elif opcion == "2":
                for linea in gestor.listar():
                    print(linea)
            elif opcion == "0":
                break
        except EOFError:
            break
    print("¡Hasta luego!")


if __name__ == "__main__":
    menu()
''',
  stdin="1\nLeche\n1\nPan\n2\n0\n",
  exercise="Termina el gestor: la clase `GestorTareas` con `agregar(titulo)` (devuelve el id, empezando en 1), `completar(id)` (marca la tarea y devuelve `True`, o `False` si no existe), `pendientes()` (cuántas faltan) y `listar()` (lista de textos `[x] titulo` o `[ ] titulo`). Dentro de `if __name__ == \"__main__\":` agrega un menú que lea opciones: `1` agregar (lee el título en la siguiente línea), `2` listar (imprime cada tarea), `3` completar (lee el id en la siguiente línea; imprime `Completada` o `No existe esa tarea`, también si el id no es un número) y `0` salir. Al terminar, imprime `Pendientes: <n>`. Lee con `input()` sin texto. Si la entrada se acaba, el programa debe terminar sin error.",
  solution=r'''class GestorTareas:
    def __init__(self):
        self._tareas = []

    def agregar(self, titulo):
        tarea = {"id": len(self._tareas) + 1, "titulo": titulo, "hecha": False}
        self._tareas.append(tarea)
        return tarea["id"]

    def completar(self, id_tarea):
        for t in self._tareas:
            if t["id"] == id_tarea:
                t["hecha"] = True
                return True
        return False

    def pendientes(self):
        return sum(1 for t in self._tareas if not t["hecha"])

    def listar(self):
        return [("[x] " if t["hecha"] else "[ ] ") + t["titulo"] for t in self._tareas]


def menu():
    gestor = GestorTareas()
    while True:
        try:
            opcion = input().strip()
            if opcion == "1":
                gestor.agregar(input().strip())
            elif opcion == "2":
                for linea in gestor.listar():
                    print(linea)
            elif opcion == "3":
                try:
                    ok = gestor.completar(int(input()))
                except ValueError:
                    ok = False
                print("Completada" if ok else "No existe esa tarea")
            elif opcion == "0":
                break
        except EOFError:
            break
    print("Pendientes:", gestor.pendientes())


if __name__ == "__main__":
    menu()
''',
  solution_stdin="1\nComprar pan\n1\nEstudiar Python\n3\n1\n2\n0\n",
  quiz=[
    ("¿Por qué conviene poner el menú dentro de `if __name__ == \"__main__\":`?",
     ["Porque Python lo exige", "Para poder importar la clase sin que el programa se quede pidiendo datos", "Para que corra más rápido", "Para ocultar el código"], 1,
     "Así el archivo sirve a la vez como programa y como módulo reutilizable (y calificable con pruebas)."),
    ("¿Qué excepción lanza `input()` cuando ya no quedan datos de entrada?",
     ["ValueError", "KeyError", "EOFError", "StopIteration"], 2,
     "`EOFError` (fin de archivo). Atraparla permite cerrar el programa con elegancia."),
    ("Con 3 tareas y una hecha, ¿qué da `sum(1 for t in tareas if not t[\"hecha\"])`?",
     ["1", "2", "3", "True"], 1,
     "Cuenta una vez por cada tarea no hecha: quedan 2 pendientes."),
  ])
