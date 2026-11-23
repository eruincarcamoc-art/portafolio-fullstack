# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): más difíciles que cualquier misión de su semana, cronometrados y sin
# pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]… (la mayoría ocultas 🔒).

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8,
         title="Jefe final: la cuenta regresiva del cohete",
         statement="""El cohete **Calcetín-1** despega dentro de una cantidad de segundos y el centro de control necesita un reloj legible.

Lee con `gets` un entero `s >= 0` de segundos e imprime **exactamente dos líneas**:

1. `<d> d <h> h <m> m <s> s`: el tiempo descompuesto en días, horas, minutos y segundos, usando el máximo posible de cada unidad (por ejemplo, `3661` es `0 d 1 h 1 m 1 s`).
2. `Minutos totales: <s ÷ 60>`: la misma cantidad en minutos, con decimales si no es exacta (`90` → `1.5`; si es exacta vale `2` o `2.0`).

Te servirán `%` y `/` (entre enteros la división es entera). Se prueba con muchas entradas, incluido el 0.""",
         starter="""total = gets.to_i
# Tu cuenta regresiva aquí
""",
         stdin="3661\n",
         solution=r'''total = gets.to_i
dias = total / 86400
horas = total % 86400 / 3600
minutos = total % 3600 / 60
segundos = total % 60
puts "#{dias} d #{horas} h #{minutos} m #{segundos} s"
puts "Minutos totales: #{total / 60.0}"
'''),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el dragón de Collatz",
         statement="""Un dragón guarda un número `n` y se aburre con este juego: si el número es **par** lo divide entre 2; si es **impar** lo multiplica por 3 y le suma 1; y repite hasta llegar a **1**. Se dice que siempre termina... pero nadie lo ha demostrado.

Lee con `gets` el número `n` e imprime **tres líneas**:

- `Pasos: <k>`: cuántas veces aplicó la regla hasta llegar a 1.
- `Máximo: <m>`: el valor más grande que apareció en el camino (contando `n`).
- `Pares: <p>`: cuántas veces el número era par (cuando se dividió).

Si `n` no es un entero mayor o igual que 1 (puede venir `0`, un negativo, un decimal como `2.5` o un texto), imprime solo `Inválido`. Para `n = 1`: `Pasos: 0`, `Máximo: 1`, `Pares: 0`. Ojo: `"2.5".to_i` da 2 sin quejarse; `Integer(texto, exception: false)` devuelve `nil` si el texto no es un entero.""",
         starter="""texto = gets.to_s.strip
# Tu juego del dragón aquí
""",
         stdin="6\n",
         solution=r'''n = Integer(gets.to_s.strip, exception: false)

if n.nil? || n < 1
  puts "Inválido"
else
  x = n
  pasos = 0
  maximo = n
  pares = 0
  while x != 1
    if x.even?
      pares += 1
      x /= 2
    else
      x = 3 * x + 1
    end
    pasos += 1
    maximo = x if x > maximo
  end
  puts "Pasos: #{pasos}"
  puts "Máximo: #{maximo}"
  puts "Pares: #{pares}"
end
'''),
    dict(id="D3", week=3, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el mago de los pergaminos",
         statement="""El mago Arreglón tiene dos pergaminos con números **ordenados de menor a mayor** y un hechizo para girar listas. Tú escribes sus dos métodos:

- `fusionar(a, b)`: recibe dos arrays ya ordenados ascendentemente y devuelve un array **nuevo**, también ordenado, con todos los elementos de ambos (los repetidos se conservan). Pensado para recorrerlos con dos índices a la vez, sin volver a ordenar todo.
- `rotar(lista, k)`: devuelve un array **nuevo** con los elementos desplazados `k` posiciones a la derecha (`rotar([1, 2, 3, 4, 5], 2)` da `[4, 5, 1, 2, 3]`). Con `k` negativo gira a la izquierda; `k` puede ser mayor que el largo de la lista y la lista puede estar vacía.

Ningún método debe modificar los arrays que recibe.""",
         starter="""def fusionar(a, b)
  # ...
end

def rotar(lista, k)
  # ...
end
""",
         solution=r'''def fusionar(a, b)
  resultado = []
  i = 0
  j = 0
  while i < a.length && j < b.length
    if a[i] <= b[j]
      resultado << a[i]
      i += 1
    else
      resultado << b[j]
      j += 1
    end
  end
  resultado + a[i..] + b[j..]
end

def rotar(lista, k)
  return [] if lista.empty?
  k %= lista.length
  lista.last(k) + lista.first(lista.length - k)
end
'''),
    dict(id="D4", week=4, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el detective y el agente secreto",
         statement="""La agencia necesita dos herramientas para sus mensajes interceptados:

- `analizar(texto)`: devuelve un hash con exactamente tres claves (símbolos): `palabras` (cuántas palabras hay), `mas_larga` (la palabra más larga, en minúsculas; si empatan, la primera; `""` si no hay) y `unicas` (cuántas palabras distintas hay, sin distinguir mayúsculas). Una **palabra** es una secuencia seguida de letras (con tildes y `ñ` incluidas) o dígitos; todo lo demás separa palabras. `"R2D2 y C3PO"` tiene 3 palabras.
- `cifrar_cesar(texto, k)`: desplaza cada letra **a-z / A-Z** `k` posiciones en el abecedario inglés (de la `z` se vuelve a la `a`), conservando mayúsculas y minúsculas. Cualquier otro carácter (espacios, signos, `ñ`, tildes, dígitos) se queda igual. `k` puede ser negativo o mayor que 26: `cifrar_cesar("Hola, Mundo!", 3)` da `"Krod, Pxqgr!"`.""",
         starter="""def analizar(texto)
  # ...
end

def cifrar_cesar(texto, k)
  # ...
end
""",
         solution=r'''def analizar(texto)
  palabras = texto.downcase.scan(/[\p{L}\p{N}]+/)
  {
    palabras: palabras.length,
    mas_larga: palabras.max_by(&:length) || "",
    unicas: palabras.uniq.length
  }
end

def cifrar_cesar(texto, k)
  desplazamiento = k % 26
  texto.gsub(/[a-zA-Z]/) do |letra|
    base = letra =~ /[A-Z]/ ? 65 : 97
    (((letra.ord - base + desplazamiento) % 26) + base).chr
  end
end
'''),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el libro mayor de la tienda de pociones",
         statement="""La tienda de pociones te manda su libro de ventas como **texto JSON**: un arreglo de ventas `{ "vendedor": "Ana", "monto": 100, "fecha": "2024-03-05" }`. Escribe `procesar_ventas(json)` que devuelva un hash con exactamente cuatro claves (símbolos):

- `total_por_vendedor`: hash `{ "nombre" => suma de sus montos }`.
- `mejor_vendedor`: el nombre con mayor total (si empatan, el que apareció primero en la lista; `nil` si no hay ventas válidas).
- `ventas_por_mes`: hash `{ "AAAA-MM" => cuántas ventas válidas hubo ese mes }` (el mes son los primeros 7 caracteres de la fecha).
- `descartadas`: cuántas ventas se ignoraron.

Una venta es **inválida** (se descarta y no cuenta en nada más) si su `monto` no es un **número** mayor que 0: un monto de texto como `"99"`, `0`, negativo o `null`. Un arreglo vacío es válido. Usa `Enumerable` (`each`, `group_by`, `sum`, `max_by`...) como prefieras.""",
         starter="""require "json"

def procesar_ventas(json)
  # ...
end
""",
         solution=r'''require "json"

def procesar_ventas(json)
  ventas = JSON.parse(json)
  validas, malas = ventas.partition { |v| v["monto"].is_a?(Numeric) && v["monto"] > 0 }
  total = {}
  por_mes = {}
  validas.each do |v|
    total[v["vendedor"]] = (total[v["vendedor"]] || 0) + v["monto"]
    mes = v["fecha"][0, 7]
    por_mes[mes] = (por_mes[mes] || 0) + 1
  end
  mejor = total.max_by { |_nombre, suma| suma }&.first
  { total_por_vendedor: total, mejor_vendedor: mejor, ventas_por_mes: por_mes, descartadas: malas.length }
end
'''),
    dict(id="D6", week=6, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la mochila sin fondo del aventurero",
         statement="""Tu aventurero carga objetos y la capacidad manda. Crea:

- `class Inventario` con `initialize(capacidad)` (guárdala en una variable de instancia, **sin** lector público) y:
  - `costo(peso)`: lo que pesa un objeto dentro de este inventario (aquí, el peso tal cual).
  - `agregar(nombre, peso)`: añade el objeto y devuelve `true`; devuelve `false` si el peso no es mayor que 0, si ya hay un objeto con ese nombre o si, sumando su `costo(peso)`, se pasaría de la capacidad (llegar justo a la capacidad es válido). Usa siempre `costo(peso)`.
  - `quitar(nombre)`: lo saca y devuelve `true`, o `false` si no estaba.
  - `peso_total`: suma de los costos de lo que hay dentro.
  - `items`: una **copia** del array de nombres, en orden de llegada (modificarla no altera el inventario).
  - `mas_pesado`: el nombre del objeto de mayor costo (el primero si empatan; `nil` si está vacío).
- `class MochilaMagica < Inventario`: igual, pero cada objeto cuenta **la mitad** de su peso.""",
         starter="""class Inventario
  # ...
end

class MochilaMagica < Inventario
  # ...
end
""",
         solution=r'''class Inventario
  def initialize(capacidad)
    @capacidad = capacidad
    @objetos = {}
  end

  def costo(peso)
    peso
  end

  def agregar(nombre, peso)
    return false unless peso.is_a?(Numeric) && peso > 0
    return false if @objetos.key?(nombre)
    c = costo(peso)
    return false if peso_total + c > @capacidad
    @objetos[nombre] = c
    true
  end

  def quitar(nombre)
    !@objetos.delete(nombre).nil?
  end

  def peso_total
    @objetos.values.sum
  end

  def items
    @objetos.keys
  end

  def mas_pesado
    @objetos.max_by { |_nombre, c| c }&.first
  end
end

class MochilaMagica < Inventario
  def costo(peso)
    peso / 2.0
  end
end
'''),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el mensajero terco y la fila del banco",
         statement="""Dos utilidades a prueba de fallos para un servidor que no se rinde:

- `class ReintentosAgotados < StandardError` y `reintentar(intentos)`: ejecuta el bloque que recibe pasándole el número de intento (1, 2, 3...). Si el bloque lanza un `StandardError`, vuelve a intentarlo, hasta `intentos` ejecuciones **en total**. Devuelve lo que devuelva el bloque en el primer intento exitoso (aunque sea `nil` o `false`: un valor falsy **no** es un fallo). Si todos fallan, lanza `ReintentosAgotados` con el mensaje `"Falló tras N intentos: <mensaje del último error>"` (con `N = intentos`). Si `intentos` es menor que 1, lanza `ArgumentError` con `"Intentos inválidos"`. Los errores que no son `StandardError` no se atrapan.
- `Informe = Struct.new(:exitos, :fallos, keyword_init: true)` con dos métodos propios: `total` (éxitos + fallos) y `ok?` (no hubo fallos); y `procesar_tareas(tareas)`: `tareas` es un array de lambdas sin parámetros. Ejecútalas **todas, en orden**, sin que un error detenga a las demás. Devuelve un `Informe` con `exitos` (lo que devolvió cada tarea exitosa, en orden) y `fallos` (un texto `"Clase: mensaje"` por cada tarea que falló, en orden).""",
         starter="""class ReintentosAgotados < StandardError
end

def reintentar(intentos)
  # ...
end

Informe = Struct.new(:exitos, :fallos, keyword_init: true) do
  # ...
end

def procesar_tareas(tareas)
  # ...
end
""",
         solution=r'''class ReintentosAgotados < StandardError
end

def reintentar(intentos)
  raise ArgumentError, "Intentos inválidos" if intentos < 1
  ultimo = nil
  (1..intentos).each do |n|
    begin
      return yield(n)
    rescue StandardError => e
      ultimo = e
    end
  end
  raise ReintentosAgotados, "Falló tras #{intentos} intentos: #{ultimo.message}"
end

Informe = Struct.new(:exitos, :fallos, keyword_init: true) do
  def total
    exitos.length + fallos.length
  end

  def ok?
    fallos.empty?
  end
end

def procesar_tareas(tareas)
  informe = Informe.new(exitos: [], fallos: [])
  tareas.each do |tarea|
    informe.exitos << tarea.call
  rescue StandardError => e
    informe.fallos << "#{e.class}: #{e.message}"
  end
  informe
end
'''),
    dict(id="D8", week=8, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el mini-banco de la terminal",
         statement="""Construye un **mini-banco** que lee comandos con `gets`, uno por línea, hasta que aparezca `FIN` o la entrada se acabe (`gets` devuelve `nil`). Cada comando imprime su respuesta; al terminar imprime `Fin del programa`.
Los comandos no distinguen mayúsculas (`crear` = `CREAR`), pero los **nombres de cuenta sí**. Las líneas vacías se ignoran. Las partes se separan por uno o más espacios. Los montos son números (decimales permitidos) y **todo saldo se imprime con exactamente 2 decimales** (`format("%.2f", saldo)`).
| Comando | Qué hace | Respuesta |
|---|---|---|
| `CREAR nombre saldo` | crea una cuenta (saldo inicial ≥ 0) | `OK` |
| `DEPOSITAR nombre monto` | suma un monto > 0 | `OK` |
| `RETIRAR nombre monto` | resta un monto > 0 | `OK` |
| `TRANSFERIR origen destino monto` | mueve un monto > 0 | `OK` |
| `SALDO nombre` | consulta | `nombre: saldo` |
| `RESUMEN` | todas las cuentas, de mayor a menor saldo (si empatan, por nombre alfabético), y al final el total | `nombre: saldo` por línea y `Total: suma` |
Errores (imprime la línea y no cambia nada), comprobados **en este orden**: cantidad de partes incorrecta → `ERROR: argumentos`; cuenta que no existe (`CREAR`: la cuenta ya existe → `ERROR: ya existe`) → `ERROR: no existe`; en `TRANSFERIR`, origen igual a destino → `ERROR: misma cuenta`; monto que no es un número válido o no cumple su regla → `ERROR: monto inválido`; saldo menor que el monto al retirar o transferir → `ERROR: fondos insuficientes`. En `CREAR` el orden es: argumentos, monto inválido, ya existe. Un comando desconocido → `ERROR: comando desconocido`. Te servirá `Float(texto, exception: false)`, que devuelve `nil` si el texto no es un número.""",
         starter="""cuentas = {}
# Tu banco aquí
puts "Fin del programa"
""",
         stdin="CREAR Ana 100\nCREAR Luis 50\nDEPOSITAR Ana 25\nRETIRAR Luis 20\nTRANSFERIR Ana Luis 45\nSALDO Ana\nRESUMEN\nFIN\n",
         solution=r'''def dinero(x)
  format("%.2f", x)
end

def ejecutar(cuentas, comando, a)
  case comando
  when "CREAR"
    return ["ERROR: argumentos"] if a.length != 2
    saldo = Float(a[1], exception: false)
    return ["ERROR: monto inválido"] if saldo.nil? || saldo < 0
    return ["ERROR: ya existe"] if cuentas.key?(a[0])
    cuentas[a[0]] = saldo
    ["OK"]
  when "DEPOSITAR", "RETIRAR"
    return ["ERROR: argumentos"] if a.length != 2
    return ["ERROR: no existe"] unless cuentas.key?(a[0])
    monto = Float(a[1], exception: false)
    return ["ERROR: monto inválido"] if monto.nil? || monto <= 0
    if comando == "DEPOSITAR"
      cuentas[a[0]] += monto
    else
      return ["ERROR: fondos insuficientes"] if monto > cuentas[a[0]]
      cuentas[a[0]] -= monto
    end
    ["OK"]
  when "TRANSFERIR"
    return ["ERROR: argumentos"] if a.length != 3
    return ["ERROR: no existe"] unless cuentas.key?(a[0]) && cuentas.key?(a[1])
    return ["ERROR: misma cuenta"] if a[0] == a[1]
    monto = Float(a[2], exception: false)
    return ["ERROR: monto inválido"] if monto.nil? || monto <= 0
    return ["ERROR: fondos insuficientes"] if monto > cuentas[a[0]]
    cuentas[a[0]] -= monto
    cuentas[a[1]] += monto
    ["OK"]
  when "SALDO"
    return ["ERROR: argumentos"] if a.length != 1
    return ["ERROR: no existe"] unless cuentas.key?(a[0])
    ["#{a[0]}: #{dinero(cuentas[a[0]])}"]
  when "RESUMEN"
    return ["ERROR: argumentos"] unless a.empty?
    orden = cuentas.sort_by { |nombre, saldo| [-saldo, nombre] }
    orden.map { |nombre, saldo| "#{nombre}: #{dinero(saldo)}" } + ["Total: #{dinero(cuentas.values.sum)}"]
  else
    ["ERROR: comando desconocido"]
  end
end

cuentas = {}
while (linea = gets)
  partes = linea.split
  next if partes.empty?
  comando = partes.first.upcase
  break if comando == "FIN"
  puts ejecutar(cuentas, comando, partes.drop(1))
end
puts "Fin del programa"
'''),
]
