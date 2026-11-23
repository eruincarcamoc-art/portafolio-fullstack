# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): más difíciles que cualquier misión de su semana, cronometrados y sin
# pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]… (la mayoría ocultas 🔒).

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8,
         title="Jefe final: la cuenta regresiva del cohete",
         statement="""El cohete **Calcetín-1** despega dentro de una cantidad de segundos y el centro de control necesita un reloj legible.

Lee con `input()` (sin texto) un entero `s >= 0` de segundos e imprime **exactamente dos líneas**:

1. `<d> d <h> h <m> m <s> s`: el tiempo descompuesto en días, horas, minutos y segundos, usando el máximo posible de cada unidad (por ejemplo, `3661` es `0 d 1 h 1 m 1 s`).
2. `Minutos totales: <s ÷ 60>`: la misma cantidad en minutos, tal como la imprime Python (`90` → `1.5`, `120` → `2.0`).

Te servirán `%`, `//` y `/`. Se prueba con muchas entradas, incluido el 0.""",
         starter="""total = int(input())
# Tu cuenta regresiva aquí
""",
         stdin="3661\n",
         solution=r'''total = int(input())
dias = total // 86400
horas = total % 86400 // 3600
minutos = total % 3600 // 60
segundos = total % 60
print(f"{dias} d {horas} h {minutos} m {segundos} s")
print(f"Minutos totales: {total / 60}")
'''),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el dragón de Collatz",
         statement="""Un dragón guarda un número `n` y se aburre con este juego: si el número es **par** lo divide entre 2; si es **impar** lo multiplica por 3 y le suma 1; y repite hasta llegar a **1**. Se dice que siempre termina... pero nadie lo ha demostrado.

Lee con `input()` (sin texto) el entero `n` e imprime **tres líneas**:

- `Pasos: <k>`: cuántas veces aplicó la regla hasta llegar a 1.
- `Máximo: <m>`: el valor más grande que apareció en el camino (contando `n`).
- `Pares: <p>`: cuántas veces el número era par (cuando se dividió).

Si `n` es menor que 1, imprime solo `Inválido`. Para `n = 1`: `Pasos: 0`, `Máximo: 1`, `Pares: 0`.""",
         starter="""n = int(input())
# Tu juego del dragón aquí
""",
         stdin="6\n",
         solution=r'''n = int(input())

if n < 1:
    print("Inválido")
else:
    x = n
    pasos = 0
    maximo = n
    pares = 0
    while x != 1:
        if x % 2 == 0:
            pares += 1
            x //= 2
        else:
            x = 3 * x + 1
        pasos += 1
        maximo = max(maximo, x)
    print(f"Pasos: {pasos}")
    print(f"Máximo: {maximo}")
    print(f"Pares: {pares}")
'''),
    dict(id="D3", week=3, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el mago de los pergaminos",
         statement="""El mago Arreglón tiene dos pergaminos con números **ordenados de menor a mayor** y un hechizo para girar listas. Tú escribes sus dos funciones, **sin usar `sort` ni `sorted`** (el mago es purista):

- `fusionar(a, b)`: recibe dos listas ya ordenadas y devuelve una **lista nueva**, también ordenada, con todos los elementos de ambas (los repetidos se conservan). No debe modificar `a` ni `b`.
- `rotar(lista, k)`: devuelve una **lista nueva** con los elementos girados `k` posiciones **hacia la derecha** (`rotar([1, 2, 3, 4, 5], 2)` es `[4, 5, 1, 2, 3]`). Si `k` es negativo gira hacia la izquierda; `k` puede ser mayor que el largo de la lista, y una lista vacía devuelve `[]`. No debe modificar la original.""",
         starter="""def fusionar(a, b):
    ...


def rotar(lista, k):
    ...
""",
         solution=r'''def fusionar(a, b):
    i = j = 0
    resultado = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            resultado.append(a[i])
            i += 1
        else:
            resultado.append(b[j])
            j += 1
    return resultado + a[i:] + b[j:]


def rotar(lista, k):
    if not lista:
        return []
    k %= len(lista)
    if k == 0:
        return lista[:]
    return lista[-k:] + lista[:-k]


if __name__ == "__main__":
    print(fusionar([1, 3, 5], [2, 4, 6]))
    print(rotar([1, 2, 3, 4, 5], 2))
'''),
    dict(id="D4", week=4, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el detective y el agente secreto",
         statement="""La agencia necesita dos herramientas para sus mensajes interceptados:

- `analizar(texto)`: devuelve un diccionario `{"palabras": n, "mas_larga": p, "unicas": u}`. Una **palabra** es una secuencia seguida de letras (con tildes y `ñ`) o dígitos; todo lo demás (espacios, signos, el guion bajo) las separa. Se comparan en **minúsculas**: `mas_larga` va en minúsculas (si empatan, la primera) y `unicas` cuenta las palabras distintas. Sin palabras: `{"palabras": 0, "mas_larga": "", "unicas": 0}`.
- `cifrar_cesar(texto, k)`: desplaza cada letra del abecedario inglés (`a-z`, `A-Z`) `k` posiciones, conservando mayúsculas y minúsculas y dando la vuelta al llegar a la `z`. `k` puede ser negativo (descifra) o mayor que 26. Todo lo demás (espacios, signos, números, `ñ`, tildes) se deja igual.""",
         starter="""def analizar(texto):
    ...


def cifrar_cesar(texto, k):
    ...
""",
         solution=r'''import re


def analizar(texto):
    palabras = re.findall(r"[^\W_]+", texto.lower())
    mas_larga = ""
    for p in palabras:
        if len(p) > len(mas_larga):
            mas_larga = p
    return {"palabras": len(palabras), "mas_larga": mas_larga, "unicas": len(set(palabras))}


def cifrar_cesar(texto, k):
    salida = []
    for c in texto:
        if "a" <= c <= "z":
            base = ord("a")
        elif "A" <= c <= "Z":
            base = ord("A")
        else:
            salida.append(c)
            continue
        salida.append(chr((ord(c) - base + k) % 26 + base))
    return "".join(salida)


if __name__ == "__main__":
    print(analizar("Hola, mundo! Hola."))
    print(cifrar_cesar("Hola, Mundo!", 3))
'''),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el libro mayor de la tienda de pociones",
         statement="""La tienda de pociones te manda su libro de ventas como **texto JSON**: una lista de ventas `{"vendedor": "Ana", "monto": 100, "fecha": "2024-03-05"}`. Escribe `procesar_ventas(texto_json)` que devuelva un diccionario con exactamente cuatro claves:

- `total_por_vendedor`: diccionario `{nombre: suma de sus montos}`.
- `mejor_vendedor`: el nombre con mayor total (si empatan, el que apareció primero en la lista; `None` si no hay ventas válidas).
- `ventas_por_mes`: diccionario `{"AAAA-MM": cuántas ventas válidas hubo ese mes}` (el mes son los primeros 7 caracteres de la fecha).
- `descartadas`: cuántas ventas se ignoraron.

Una venta es **inválida** (se descarta y no cuenta en nada más) si su `monto` no es un **número** mayor que 0: un monto de texto como `"99"`, `0`, negativo, `null` o `true`. Una lista vacía es válida.""",
         starter="""import json


def procesar_ventas(texto_json):
    ...
""",
         solution=r'''import json


def procesar_ventas(texto_json):
    ventas = json.loads(texto_json)
    total_por_vendedor = {}
    ventas_por_mes = {}
    descartadas = 0
    for v in ventas:
        monto = v.get("monto")
        if isinstance(monto, bool) or not isinstance(monto, (int, float)) or monto <= 0:
            descartadas += 1
            continue
        total_por_vendedor[v["vendedor"]] = total_por_vendedor.get(v["vendedor"], 0) + monto
        mes = v["fecha"][:7]
        ventas_por_mes[mes] = ventas_por_mes.get(mes, 0) + 1
    mejor_vendedor = None
    mayor = -1
    for nombre, total in total_por_vendedor.items():
        if total > mayor:
            mayor = total
            mejor_vendedor = nombre
    return {"total_por_vendedor": total_por_vendedor, "mejor_vendedor": mejor_vendedor,
            "ventas_por_mes": ventas_por_mes, "descartadas": descartadas}


if __name__ == "__main__":
    datos = '[{"vendedor": "Ana", "monto": 100, "fecha": "2024-03-05"}, {"vendedor": "Luis", "monto": 0, "fecha": "2024-03-06"}]'
    print(procesar_ventas(datos))
'''),
    dict(id="D6", week=6, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la mochila sin fondo del aventurero",
         statement="""Tu aventurero carga objetos y la capacidad manda. Crea:

- `class Inventario` con `__init__(self, capacidad)` (guárdala en un atributo privado `_capacidad`) y:
  - `costo(peso)`: lo que pesa un objeto dentro de este inventario (aquí, el peso tal cual).
  - `agregar(nombre, peso)`: añade el objeto y devuelve `True`; devuelve `False` si el peso no es mayor que 0, si ya hay un objeto con ese nombre o si, sumando su `costo(peso)`, se pasaría de la capacidad (llegar justo a la capacidad es válido). Usa siempre `self.costo(...)`.
  - `quitar(nombre)`: lo saca y devuelve `True`, o `False` si no estaba.
  - propiedad `peso_total`: suma de los costos de lo que hay dentro.
  - propiedad `items`: una **copia** de la lista de nombres, en orden de llegada.
  - `mas_pesado()`: el nombre del objeto de mayor costo (el primero si empatan; `None` si está vacío).
- `class MochilaMagica(Inventario)`: igual, pero cada objeto cuenta **la mitad** de su peso.""",
         starter="""class Inventario:
    ...


class MochilaMagica(Inventario):
    ...
""",
         solution=r'''class Inventario:
    def __init__(self, capacidad):
        self._capacidad = capacidad
        self._objetos = {}

    def costo(self, peso):
        return peso

    def agregar(self, nombre, peso):
        if not peso > 0 or nombre in self._objetos:
            return False
        costo = self.costo(peso)
        if self.peso_total + costo > self._capacidad:
            return False
        self._objetos[nombre] = costo
        return True

    def quitar(self, nombre):
        if nombre in self._objetos:
            del self._objetos[nombre]
            return True
        return False

    @property
    def peso_total(self):
        return sum(self._objetos.values())

    @property
    def items(self):
        return list(self._objetos)

    def mas_pesado(self):
        elegido = None
        mayor = -1
        for nombre, costo in self._objetos.items():
            if costo > mayor:
                mayor = costo
                elegido = nombre
        return elegido


class MochilaMagica(Inventario):
    def costo(self, peso):
        return peso / 2


if __name__ == "__main__":
    mochila = MochilaMagica(10)
    print(mochila.agregar("yunque", 16), mochila.peso_total)
'''),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el mensajero terco y el detective de registros",
         statement="""Dos utilidades para un servidor que no se rinde:

- `reintentar(tarea, intentos)`: `tarea` es una función sin parámetros. Llámala; si lanza una excepción (`Exception`), vuelve a intentarlo, hasta `intentos` llamadas **en total**. Devuelve lo que devuelva el primer intento que funcione (aunque sea `None`) y **no** vuelve a llamar a la tarea después de un éxito. Si todos fallan lanza `RuntimeError(f"Falló tras {intentos} intentos: {mensaje del último error}")`. Si `intentos` es menor que 1 lanza `ValueError("Intentos inválidos")` sin llamar a la tarea.
- `contar_niveles(ruta)`: lee un archivo de registro de texto (UTF-8) donde cada línea válida tiene exactamente este formato: `AAAA-MM-DD HH:MM NIVEL mensaje`, con **un solo espacio** entre las partes, `NIVEL` en mayúsculas igual a `INFO`, `WARN` o `ERROR` y un mensaje no vacío. Devuelve un diccionario `{"INFO": a, "WARN": b, "ERROR": c, "invalidas": d}` con cuántas líneas hubo de cada nivel y cuántas líneas **no vacías** tenían otro formato. Las líneas vacías se ignoran. Si el archivo no existe lanza `FileNotFoundError("No existe el log: " + ruta)`.""",
         starter="""def reintentar(tarea, intentos):
    ...


def contar_niveles(ruta):
    ...
""",
         solution=r'''import re

PATRON = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2} (INFO|WARN|ERROR) \S.*$")


def reintentar(tarea, intentos):
    if intentos < 1:
        raise ValueError("Intentos inválidos")
    ultimo = None
    for _ in range(intentos):
        try:
            return tarea()
        except Exception as error:
            ultimo = error
    raise RuntimeError(f"Falló tras {intentos} intentos: {ultimo}")


def contar_niveles(ruta):
    try:
        archivo = open(ruta, encoding="utf-8")
    except FileNotFoundError:
        raise FileNotFoundError("No existe el log: " + ruta)
    conteo = {"INFO": 0, "WARN": 0, "ERROR": 0, "invalidas": 0}
    with archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            m = PATRON.match(linea)
            if m:
                conteo[m.group(1)] += 1
            else:
                conteo["invalidas"] += 1
    return conteo


if __name__ == "__main__":
    print(reintentar(lambda: "ok", 3))
'''),
    dict(id="D8", week=8, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el mini-banco de la terminal",
         statement="""Construye un **mini-banco** que lee comandos con `input()` (sin texto), uno por línea, hasta que aparezca `FIN` o la entrada se acabe (`EOFError`). Cada comando imprime su respuesta; al terminar imprime `Fin del programa`.

Los comandos no distinguen mayúsculas (`crear` = `CREAR`), pero los **nombres de cuenta sí**. Las líneas vacías se ignoran. Las partes se separan por uno o más espacios. Los montos son números (decimales permitidos) y todo saldo se imprime con **dos decimales** (`80.00`).

| Comando | Qué hace | Respuesta |
|---|---|---|
| `CREAR nombre saldo` | crea una cuenta (saldo inicial >= 0) | `OK` |
| `DEPOSITAR nombre monto` | suma un monto > 0 | `OK` |
| `RETIRAR nombre monto` | resta un monto > 0 | `OK` |
| `TRANSFERIR origen destino monto` | mueve un monto > 0 | `OK` |
| `SALDO nombre` | consulta | `nombre: 80.00` |
| `RESUMEN` | todas las cuentas de mayor a menor saldo (si empatan, por nombre alfabético) y al final el total | `nombre: saldo` por línea y `Total: suma` |

Errores (imprime la línea y no cambia nada), comprobados **en este orden**: comando que no existe → `ERROR: comando desconocido`; cantidad de partes incorrecta (`RESUMEN` no lleva argumentos) → `ERROR: argumentos`; en `CREAR`, cuenta repetida → `ERROR: ya existe`; en los demás, cuenta que no existe (en `TRANSFERIR` primero el origen, luego el destino) → `ERROR: no existe`; en `TRANSFERIR`, origen igual al destino → `ERROR: misma cuenta`; monto que no es un número finito o que no cumple la regla del comando → `ERROR: monto inválido`; `RETIRAR` o `TRANSFERIR` sin saldo suficiente → `ERROR: saldo insuficiente`. Sin cuentas, `RESUMEN` imprime solo `Total: 0.00`.""",
         starter="""cuentas = {}
# Tu banco aquí
print("Fin del programa")
""",
         stdin="CREAR Ana 100\nCREAR Luis 50\nDEPOSITAR Ana 25\nRETIRAR Luis 20\nTRANSFERIR Ana Luis 45\nSALDO Ana\nRESUMEN\nFIN\n",
         solution=r'''import math

cuentas = {}


def monto_de(texto):
    try:
        valor = float(texto)
    except ValueError:
        return None
    return valor if math.isfinite(valor) else None


def ejecutar(partes):
    comando = partes[0].upper()
    a = partes[1:]
    if comando == "CREAR":
        if len(a) != 2:
            return ["ERROR: argumentos"]
        if a[0] in cuentas:
            return ["ERROR: ya existe"]
        saldo = monto_de(a[1])
        if saldo is None or saldo < 0:
            return ["ERROR: monto inválido"]
        cuentas[a[0]] = saldo
        return ["OK"]
    if comando in ("DEPOSITAR", "RETIRAR"):
        if len(a) != 2:
            return ["ERROR: argumentos"]
        if a[0] not in cuentas:
            return ["ERROR: no existe"]
        monto = monto_de(a[1])
        if monto is None or monto <= 0:
            return ["ERROR: monto inválido"]
        if comando == "DEPOSITAR":
            cuentas[a[0]] += monto
        elif monto > cuentas[a[0]]:
            return ["ERROR: saldo insuficiente"]
        else:
            cuentas[a[0]] -= monto
        return ["OK"]
    if comando == "TRANSFERIR":
        if len(a) != 3:
            return ["ERROR: argumentos"]
        if a[0] not in cuentas or a[1] not in cuentas:
            return ["ERROR: no existe"]
        if a[0] == a[1]:
            return ["ERROR: misma cuenta"]
        monto = monto_de(a[2])
        if monto is None or monto <= 0:
            return ["ERROR: monto inválido"]
        if monto > cuentas[a[0]]:
            return ["ERROR: saldo insuficiente"]
        cuentas[a[0]] -= monto
        cuentas[a[1]] += monto
        return ["OK"]
    if comando == "SALDO":
        if len(a) != 1:
            return ["ERROR: argumentos"]
        if a[0] not in cuentas:
            return ["ERROR: no existe"]
        return [f"{a[0]}: {cuentas[a[0]]:.2f}"]
    if comando == "RESUMEN":
        if a:
            return ["ERROR: argumentos"]
        orden = sorted(cuentas.items(), key=lambda par: (-par[1], par[0]))
        salida = [f"{nombre}: {saldo:.2f}" for nombre, saldo in orden]
        salida.append(f"Total: {sum(cuentas.values()):.2f}")
        return salida
    return ["ERROR: comando desconocido"]


while True:
    try:
        linea = input()
    except EOFError:
        break
    partes = linea.split()
    if not partes:
        continue
    if partes[0].upper() == "FIN":
        break
    for texto in ejecutar(partes):
        print(texto)
print("Fin del programa")
'''),
]
