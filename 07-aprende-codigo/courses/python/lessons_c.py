# -*- coding: utf-8 -*-
# Semanas 6 y 7 del curso de Python.
from .lessons import L

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="Clases y objetos",
  ideas=[
    "Una **clase** es un molde y un **objeto** es una pieza hecha con ese molde. Se define con `class Nombre:` (por convención en `PascalCase`).",
    "`__init__(self, ...)` es el constructor: se ejecuta al crear el objeto, `Cuenta(\"Ana\", 100)`. `self` es el propio objeto y siempre es el primer parámetro de los métodos.",
    "Los atributos se guardan en `self.nombre = valor`. Por convención, los que empiezan con guion bajo (`self._saldo`) son internos: no se tocan desde fuera.",
    "`@property` convierte un método en un atributo de solo lectura: `cuenta.saldo` sin paréntesis. Así controlas cómo se lee y cómo se cambia un dato.",
    "`__str__` define cómo se ve el objeto con `print` o `str(objeto)`. Los métodos con dobles guiones bajos se llaman métodos mágicos.",
  ],
  code=r'''class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self._edad = edad

    @property
    def edad(self):
        return self._edad

    def cumplir_anios(self):
        self._edad += 1

    def ladrar(self):
        return f"{self.nombre} dice: ¡guau!"

    def __str__(self):
        return f"Perro({self.nombre}, {self._edad} años)"


if __name__ == "__main__":
    rex = Perro("Rex", 3)
    print(rex.ladrar())
    rex.cumplir_anios()
    print(rex, rex.edad)
''',
  exercise="Crea la clase `CuentaBancaria` con `__init__(self, titular, saldo_inicial=0)`, una propiedad de solo lectura `saldo`, `depositar(monto)` (suma si el monto es mayor que 0 y devuelve `True`; si no, `False`), `retirar(monto)` (resta si el monto es mayor que 0 y hay saldo suficiente y devuelve `True`; si no, `False`) y `__str__` que devuelva por ejemplo `Ana: $150.00`.",
  solution=r'''class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self._saldo = saldo_inicial

    @property
    def saldo(self):
        return self._saldo

    def depositar(self, monto):
        if monto > 0:
            self._saldo += monto
            return True
        return False

    def retirar(self, monto):
        if 0 < monto <= self._saldo:
            self._saldo -= monto
            return True
        return False

    def __str__(self):
        return f"{self.titular}: ${self._saldo:.2f}"


if __name__ == "__main__":
    cuenta = CuentaBancaria("Ana", 100)
    cuenta.depositar(50)
    cuenta.retirar(30)
    print(cuenta)
''',
  quiz=[
    ("¿Para qué sirve `self` en un método?",
     ["Es una palabra reservada que crea objetos", "Es una referencia al objeto sobre el que se llama el método", "Indica que el método es privado", "Es el nombre de la clase"], 1,
     "`self` es el objeto actual: con él accedes a sus atributos y a sus otros métodos."),
    ("¿Qué método se ejecuta al crear un objeto con `Perro(\"Rex\", 3)`?",
     ["__str__", "__new_obj__", "__init__", "constructor"], 2,
     "`__init__` es el inicializador: recibe los argumentos que pasas al crear el objeto."),
    ("Con `class A: pass`, ¿qué da `A() == A()`?",
     ["Un error", "True", "None", "False"], 3,
     "Sin un `__eq__`, dos objetos distintos no son iguales aunque sean de la misma clase."),
  ])

L(week=6, id="6.2", title="Herencia y polimorfismo",
  ideas=[
    "Una clase hija hereda todo lo de la clase padre: `class Circulo(Figura):`. Así reutilizas código sin copiarlo.",
    "`super().__init__(...)` llama al constructor del padre desde la hija. Si la hija define un método con el mismo nombre, lo **sobrescribe**.",
    "**Polimorfismo**: distintos objetos responden al mismo método de forma distinta. Un bucle puede llamar `figura.area()` sin saber si es círculo o cuadrado.",
    "Una clase base puede dejar un método sin implementar con `raise NotImplementedError`: obliga a las hijas a escribirlo.",
    "`isinstance(obj, Clase)` pregunta si un objeto es de esa clase o de una hija suya. `math.pi` (del módulo `math`) trae el valor de π.",
  ],
  code=r'''import math


class Figura:
    def __init__(self, nombre):
        self.nombre = nombre

    def area(self):
        raise NotImplementedError("cada figura calcula su área")

    def describir(self):
        return f"{self.nombre} con área {self.area():.2f}"


class Circulo(Figura):
    def __init__(self, radio):
        super().__init__("Círculo")
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2


class Cuadrado(Figura):
    def __init__(self, lado):
        super().__init__("Cuadrado")
        self.lado = lado

    def area(self):
        return self.lado ** 2


if __name__ == "__main__":
    for f in [Circulo(1), Cuadrado(3)]:
        print(f.describir())
''',
  exercise="Crea la clase base `Figura` (su método `area()` debe lanzar `NotImplementedError`), las clases `Circulo(radio)` y `Cuadrado(lado)` que heredan de ella y calculan su `area()`, y la función `area_total(figuras)` que sume las áreas de una lista de figuras.",
  solution=r'''import math


class Figura:
    def area(self):
        raise NotImplementedError("cada figura calcula su área")


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2


class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2


def area_total(figuras):
    return sum(f.area() for f in figuras)


if __name__ == "__main__":
    print(round(area_total([Circulo(1), Cuadrado(2)]), 2))
''',
  quiz=[
    ("¿Qué hace `super().__init__(...)` en una clase hija?",
     ["Borra el constructor del padre", "Llama al constructor de la clase padre", "Crea una copia del objeto", "Convierte la clase en abstracta"], 1,
     "Permite que el padre inicialice su parte del objeto antes de que la hija agregue la suya."),
    ("¿Qué es el polimorfismo?",
     ["Tener muchas variables", "Que objetos distintos respondan al mismo método a su manera", "Copiar una clase", "Usar muchas listas"], 1,
     "Llamas `figura.area()` y cada clase hace su propio cálculo."),
    ("Si `Hija` hereda de `Padre` y ambas definen `hablar()`, ¿cuál corre con `Hija().hablar()`?",
     ["Las dos, primero la del padre", "La del padre", "Un error por duplicado", "La de la hija"], 3,
     "La hija **sobrescribe** el método: Python busca primero en la clase del objeto y luego en sus padres."),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="Excepciones",
  ideas=[
    "Cuando algo falla, Python lanza una **excepción** y, si nadie la atrapa, el programa se detiene con un traceback. Con `try` / `except` tú decides qué hacer.",
    "Atrapa excepciones concretas: `except ValueError:` o `except (KeyError, IndexError):`. Evita el `except:` vacío: esconde errores que no esperabas.",
    "`except ValueError as e:` te da el objeto del error; `str(e)` es su mensaje. `else` corre si no hubo error y `finally` corre siempre (útil para cerrar recursos).",
    "Tú también puedes lanzar errores con `raise ValueError(\"mensaje\")` para avisar que algo no es válido. Es la forma estándar de validar datos en una función.",
    "Puedes crear tus propios errores heredando de `Exception`: `class SaldoInsuficiente(Exception): pass`.",
  ],
  code=r'''class SaldoInsuficiente(Exception):
    pass


def retirar(saldo, monto):
    if monto > saldo:
        raise SaldoInsuficiente(f"faltan {monto - saldo} para retirar")
    return saldo - monto


for texto in ["10", "abc", "0"]:
    try:
        numero = int(texto)
        resultado = 100 / numero
    except ValueError:
        print(texto, "-> no es un número")
    except ZeroDivisionError:
        print(texto, "-> no se puede dividir entre cero")
    else:
        print(texto, "->", resultado)
    finally:
        print("(revisado", texto + ")")

try:
    retirar(50, 80)
except SaldoInsuficiente as e:
    print("Error:", e)
''',
  exercise="Escribe `leer_edad(texto)`: convierte el texto a entero y lo devuelve; si no es un número lanza `ValueError(\"La edad debe ser un número\")` y si no está entre 0 y 120 lanza `ValueError(\"La edad debe estar entre 0 y 120\")`. Escribe también `edad_segura(texto)` que use `leer_edad` y devuelva `-1` si hay error.",
  solution=r'''def leer_edad(texto):
    try:
        edad = int(texto)
    except ValueError:
        raise ValueError("La edad debe ser un número")
    if edad < 0 or edad > 120:
        raise ValueError("La edad debe estar entre 0 y 120")
    return edad


def edad_segura(texto):
    try:
        return leer_edad(texto)
    except ValueError:
        return -1


if __name__ == "__main__":
    print(edad_segura("25"), edad_segura("abc"), edad_segura("200"))
''',
  quiz=[
    ("¿Cuándo se ejecuta el bloque `finally`?",
     ["Solo si hubo error", "Solo si no hubo error", "Siempre", "Nunca"], 2,
     "`finally` corre pase lo que pase: es ideal para limpiar o cerrar cosas."),
    ("¿Qué instrucción lanza tu propio error?",
     ["throw", "raise", "error", "except"], 1,
     "En Python se usa `raise`, por ejemplo `raise ValueError(\"mensaje\")`."),
    ("Un `try` divide entre cero con `except ZeroDivisionError: print(\"A\")` y `finally: print(\"B\")`. ¿Qué imprime?",
     ["Solo A", "Solo B", "A y luego B", "B y luego A"], 2,
     "Primero entra el `except` (A) y al final corre el `finally` (B), siempre."),
  ])

L(week=7, id="7.2", title="Archivos y with",
  ideas=[
    "`open(ruta, modo, encoding=\"utf-8\")` abre un archivo. Modos: `\"r\"` leer, `\"w\"` escribir (borra lo anterior), `\"a\"` añadir al final.",
    "Usa siempre `with open(...) as f:`: cierra el archivo solo, incluso si ocurre un error. Es el **gestor de contexto** de Python.",
    "Lees con `f.read()` (todo el texto), `f.readlines()` (lista de líneas) o recorriendo `for linea in f:`. Escribes con `f.write(texto)`; no agrega saltos de línea solos.",
    "Si el archivo no existe, `open(..., \"r\")` lanza `FileNotFoundError`. Atrápala con `try`/`except`.",
    "El módulo `pathlib` ofrece una forma moderna: `Path(\"datos.txt\").read_text(encoding=\"utf-8\")`. Aquí cada ejecución trabaja en una carpeta temporal, así que tus archivos se borran al terminar.",
  ],
  code=r'''with open("saludo.txt", "w", encoding="utf-8") as f:
    f.write("Hola\n")
    f.write("desde un archivo\n")

with open("saludo.txt", "a", encoding="utf-8") as f:
    f.write("línea añadida\n")

with open("saludo.txt", encoding="utf-8") as f:
    for numero, linea in enumerate(f, start=1):
        print(numero, linea.strip())

try:
    open("no_existe.txt", encoding="utf-8")
except FileNotFoundError:
    print("Ese archivo no existe")
''',
  exercise="Escribe `guardar_notas(ruta, notas)` (una nota por línea), `leer_notas(ruta)` (devuelve la lista de notas como `float`, ignorando líneas vacías; si el archivo no existe devuelve `[]`) y `agregar_nota(ruta, nota)` que añada una nota al final del archivo.",
  solution=r'''def guardar_notas(ruta, notas):
    with open(ruta, "w", encoding="utf-8") as f:
        for nota in notas:
            f.write(f"{nota}\n")


def leer_notas(ruta):
    try:
        with open(ruta, encoding="utf-8") as f:
            return [float(linea) for linea in f if linea.strip()]
    except FileNotFoundError:
        return []


def agregar_nota(ruta, nota):
    with open(ruta, "a", encoding="utf-8") as f:
        f.write(f"{nota}\n")


if __name__ == "__main__":
    guardar_notas("notas.txt", [7, 8.5, 10])
    agregar_nota("notas.txt", 9)
    print(leer_notas("notas.txt"))
''',
  quiz=[
    ("¿Qué ventaja tiene `with open(...) as f:`?",
     ["Es más rápido", "Cierra el archivo automáticamente", "Permite leer sin permisos", "Crea el archivo en la nube"], 1,
     "Al salir del bloque, Python cierra el archivo aunque haya habido un error."),
    ("¿Qué hace el modo `\"w\"` si el archivo ya existe?",
     ["Añade al final", "Lanza un error", "Lo borra y empieza de cero", "Solo lo lee"], 2,
     "`\"w\"` trunca el archivo. Para conservar lo anterior usa `\"a\"`."),
    ("¿Qué pasa con `open(\"no_existe.txt\")` en modo lectura?",
     ["Devuelve None", "Crea el archivo vacío", "EOFError", "FileNotFoundError"], 3,
     "Leer un archivo que no existe lanza `FileNotFoundError`. Solo los modos `\"w\"` y `\"a\"` lo crean."),
  ])
