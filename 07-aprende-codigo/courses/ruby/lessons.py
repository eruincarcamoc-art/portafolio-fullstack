# -*- coding: utf-8 -*-
# Fuente única del curso de Ruby. Cada lección: teoría, código de ejemplo, ejercicio, solución y quiz.
# `stdin` alimenta a gets (solo para generar la salida de ejemplo). Las salidas se generan con
#   python tools/generar_salidas.py ruby

WEEKS = [
    (1, "Primeros pasos", "Tu primer programa, variables, tipos y entrada con gets."),
    (2, "Control de flujo", "Tomar decisiones y repetir tareas con if, case y bucles."),
    (3, "Arrays y hashes", "Guardar listas de datos y diccionarios de clave y valor."),
    (4, "Métodos y strings", "Dividir el código en métodos y dominar el texto."),
    (5, "Bloques y Enumerable", "Bloques, procs, lambdas y las herramientas estrella: map, select y reduce."),
    (6, "Clases y módulos", "Clases, attr_accessor, herencia y mixins."),
    (7, "Excepciones y datos", "Manejar errores con rescue y modelar datos con símbolos y Struct."),
    (8, "Backend y proyecto", "JSON, un backend simulado estilo Sinatra y un proyecto final."),
]

LESSONS = []


def L(**kw):
    LESSONS.append(kw)


# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Hola, mundo",
  ideas=[
    "Ruby lo creó Yukihiro \"Matz\" Matsumoto pensando en la felicidad del programador: el código se lee casi como inglés. Hoy mueve backends enteros, por ejemplo con Rails y Sinatra.",
    "`puts` imprime y agrega un salto de línea. `print` imprime sin salto. `p` muestra el valor tal como se escribiría en código (útil para depurar).",
    "Los textos (strings) van entre comillas dobles `\"...\"` o simples `'...'`. Los números se escriben tal cual.",
    "No hace falta `;` ni paréntesis: `puts \"hola\"` basta. Los comentarios empiezan con `#`.",
    "Ruby es **interpretado**: no hay paso de compilación; el intérprete lee y ejecuta tu archivo `.rb` directamente.",
    "Para pedir un dato usarás `gets`: lee una línea de la entrada y la devuelve con su salto de línea; `gets.chomp` lo quita. Lo estudiarás a fondo en la lección 1.3, pero ya sirve para esta misión.",
  ],
  code=r'''# Mi primer programa en Ruby
puts "¡Hola, mundo!"
puts "Estoy aprendiendo", "Ruby."
print "Esto no salta de línea"
print " (sigue aquí)\n"
puts 2 + 3
puts "2 + 3 = #{2 + 3}"
p "con p se ven las comillas"
''',
  exercise="Credencial de agente secreto. Lee con `gets` el nombre del agente y su meta (el nombre primero, cada uno en su línea; quita el salto de línea con `chomp`). Imprime exactamente cuatro líneas: `Hola, <nombre>`, `Meta: <meta>`, `<nombre> -> <meta>` y `Letras en tu nombre: <cantidad>` (usa `length`). Con `Ana` y `construir un juego` la primera línea es `Hola, Ana`. Ojo: tu programa se prueba con otros agentes, no solo con Ana.",
  solution=r'''nombre = gets.chomp
meta = gets.chomp
puts "Hola, #{nombre}"
puts "Meta: #{meta}"
puts "#{nombre} -> #{meta}"
puts "Letras en tu nombre: #{nombre.length}"
''',
  solution_stdin="Ana\nconstruir un juego\n",
  quiz=[
    ("¿Qué diferencia hay entre `puts` y `print`?",
     ["Ninguna", "`puts` agrega un salto de línea al final y `print` no", "`print` agrega salto de línea y `puts` no", "`puts` solo imprime números"], 1,
     "`puts \"a\"` escribe `a` y baja de línea; `print \"a\"` deja el cursor al lado. Por eso varios `print` seguidos salen pegados."),
    ("¿Cómo se escribe un comentario en Ruby?",
     ["// comentario", "# comentario", "-- comentario", "/* comentario */"], 1,
     "En Ruby el comentario de una línea empieza con `#`."),
    ("¿Qué muestra `print \"Hola\"; puts \"Ruby\"`?",
     ["`Hola` y `Ruby` en dos líneas", "`Hola Ruby` con un espacio en medio", "Un error de sintaxis", "`HolaRuby` en una sola línea"], 3,
     "`print` no agrega salto de línea, así que `Ruby` queda pegado a `Hola`; el salto lo pone el `puts` al final."),
  ])

L(week=1, id="1.2", title="Variables y tipos de datos",
  ideas=[
    "Una variable se crea al asignarla: `edad = 25`. No se declara ningún tipo. Por convención los nombres van en `snake_case` (minúsculas con guion bajo).",
    "Tipos básicos: `Integer` (enteros), `Float` (decimales), `String` (texto), `true`/`false`, `nil` (nada) y `Symbol` (como `:activo`, un nombre liviano e inmutable).",
    "En Ruby todo es un objeto: `edad.class` te dice el tipo, por ejemplo `Integer`. Incluso `nil.class` responde `NilClass`.",
    "La **interpolación** mete valores dentro de un texto con comillas dobles: `\"Hola #{nombre}\"`. Con comillas simples NO funciona.",
    "Ojo con la división: `7 / 2` da `3` (entre enteros el resultado es entero). Para decimales usa `7 / 2.0`. Además tienes el residuo `%` y la potencia con dos asteriscos (mira el ejemplo).",
  ],
  code=r'''nombre = "Ana"
edad = 25
altura = 1.75
estudiante = true
mascota = nil
estado = :activo

puts "#{nombre} tiene #{edad} años y mide #{altura} m"
edad = edad + 1
puts "El próximo año tendrá #{edad}"
puts nombre.class, edad.class, altura.class, estudiante.class, mascota.class, estado.class
puts "7 / 2 = #{7 / 2}"
puts "7 / 2.0 = #{7 / 2.0}"
puts "7 % 2 = #{7 % 2}"
puts "2 ** 10 = #{2 ** 10}"
puts "0.1 + 0.2 = #{0.1 + 0.2}"
''',
  exercise="Tienda de gadgets. Lee con `gets` el precio de un producto y las unidades que compras (primero el precio; conviértelos con `to_f` y `to_i`). El IVA es del 15 %: guárdalo en una constante `IVA`. Imprime exactamente cuatro líneas: `Subtotal: <precio × unidades>`, `IVA: <subtotal × IVA>`, `Total: <subtotal + IVA>` y `Cada unidad cuesta: <total ÷ unidades>` (con IVA incluido). Con `12.5` y `4` el total es `57.5`. Se prueba con otras compras.",
  solution=r'''IVA = 0.15

precio = gets.to_f
unidades = gets.to_i

subtotal = precio * unidades
impuesto = subtotal * IVA
total = subtotal + impuesto

puts "Subtotal: #{subtotal}"
puts "IVA: #{impuesto}"
puts "Total: #{total}"
puts "Cada unidad cuesta: #{total / unidades}"
''',
  solution_stdin="12.5\n4\n",
  quiz=[
    ("¿Qué devuelve `7 / 2` en Ruby?",
     ["3.5", "3", "4", "Un error"], 1,
     "Entre dos enteros la división es entera: `7 / 2` da `3`. Con `7 / 2.0` o `7.0 / 2` obtienes `3.5`."),
    ("¿Qué muestra `puts \"Hola #{1 + 1}\"`?",
     ["Hola #{1 + 1}", "Hola 2", "Hola 11", "Un error"], 1,
     "Dentro de `#{...}` va código Ruby que se evalúa y se inserta en el texto."),
    ("¿Qué da `10 % 3 + 2 ** 3`?",
     ["9", "27", "11", "13"], 0,
     "Primero `**` (8) y `%` (1), luego la suma: 1 + 8 = 9. La potencia y el residuo se resuelven antes que el `+`."),
  ])

L(week=1, id="1.3", title="Entrada con gets y conversión",
  ideas=[
    "`gets` lee una línea de la entrada y la devuelve como **texto**, incluido el salto de línea final. Si ya no hay datos devuelve `nil`.",
    "`chomp` quita ese salto de línea: `nombre = gets.chomp`. Aquí `gets` lee cada línea del cuadro *Entrada del programa*.",
    "Para hacer cuentas convierte el texto: `\"42\".to_i` da `42` y `\"3.5\".to_f` da `3.5`. Con `to_i` un texto que no es número da `0` en silencio.",
    "Cuidado: `\"5\" + 3` lanza `TypeError` (no implicit conversion), y `\"5\" * 3` da `\"555\"` (repite el texto). Convierte antes de operar.",
    "Si quieres ser estricto, `Integer(\"abc\")` lanza `ArgumentError` en vez de devolver `0`.",
  ],
  stdin="Ana\n20\n",
  code=r'''nombre = gets.chomp
edad_texto = gets.chomp
edad = edad_texto.to_i

puts "Hola, #{nombre}."
puts "Texto por 3: #{edad_texto * 3}"
puts "Número más 5: #{edad + 5}"
puts "¿Sabías que 'abc'.to_i es #{'abc'.to_i}?"
''',
  exercise="Estación meteorológica. Lee con `gets` una temperatura en grados Celsius (puede ser negativa o con decimales) y muéstrala en una sola línea como `<C> °C = <F> °F = <K> K`. Fórmulas: `F = C × 9 / 5 + 32` y `K = C + 273.15`. Con `100` imprime `100.0 °C = 212.0 °F = 373.15 K` (también valen `100` y `212`, sin decimal).",
  solution=r'''celsius = gets.chomp.to_f
fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
puts "#{celsius} °C = #{fahrenheit} °F = #{kelvin} K"
''',
  solution_stdin="100\n",
  quiz=[
    ("¿Qué devuelve `gets` cuando ya no queda entrada?",
     ["Un texto vacío", "0", "nil", "Lanza un error"], 2,
     "Al llegar al final de la entrada `gets` devuelve `nil`. Por eso `gets.chomp` falla si no hay datos: `nil` no tiene `chomp`."),
    ("¿Qué da `\"5\" * 3`?",
     ["15", "\"555\"", "\"53\"", "TypeError"], 1,
     "Multiplicar un texto repite el texto: `\"5\" * 3` es `\"555\"`."),
    ("¿Qué da `\"12\".to_i + \"3.9\".to_f.to_i`?",
     ["15.9", "123", "15", "Un TypeError"], 2,
     "`\"12\".to_i` es 12; `\"3.9\".to_f` es 3.9 y `to_i` lo trunca a 3 (no redondea). 12 + 3 = 15."),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="Condicionales y case",
  ideas=[
    "`if condición ... elsif otra ... else ... end`. Cada bloque se cierra con `end`; no hay llaves ni paréntesis obligatorios.",
    "Comparas con `==`, `!=`, `<`, `>`, `<=`, `>=` y combinas con `&&` (y), `||` (o) y `!` (no). También existen `and`, `or`, `not`.",
    "En Ruby solo `nil` y `false` cuentan como falso. Ojo: `0` y `\"\"` (texto vacío) son **verdaderos**.",
    "`unless` es el `if` al revés, y puedes escribir la condición al final: `puts \"ok\" if edad >= 18`. El ternario es `cond ? a : b`.",
    "`case` compara un valor con varios `when`, y acepta rangos: `when 90..100`. Devuelve el valor del bloque que coincide.",
  ],
  stdin="85\n",
  code=r'''nota = gets.to_i

if nota >= 90
  puts "Sobresaliente"
elsif nota >= 60
  puts "Aprobado"
else
  puts "Reprobado"
end

letra = case nota
        when 90..100 then "A"
        when 80...90 then "B"
        when 60...80 then "C"
        else "F"
        end
puts "Letra: #{letra}"
puts "¡Casi perfecto!" if nota > 80
puts(nota.even? ? "Nota par" : "Nota impar")
puts "El cero es verdadero" if 0
''',
  exercise="Calendario del reino. Lee con `gets` el mes (1 = enero … 12 = diciembre) y luego el año (ambos enteros, con `to_i`) e imprime una sola línea con cuántos días tiene ese mes. Febrero tiene 29 días en años bisiestos (divisibles entre 4 y no entre 100, **o** divisibles entre 400) y 28 en los demás; abril, junio, septiembre y noviembre tienen 30; los demás, 31. Si el mes no está entre 1 y 12, imprime `0`. Con `2` y `2024` imprime `29`.",
  solution=r'''mes = gets.to_i
anio = gets.to_i

bisiesto = (anio % 4 == 0 && anio % 100 != 0) || anio % 400 == 0

dias = case mes
       when 2 then bisiesto ? 29 : 28
       when 4, 6, 9, 11 then 30
       when 1, 3, 5, 7, 8, 10, 12 then 31
       else 0
       end

puts dias
''',
  solution_stdin="2\n2024\n",
  quiz=[
    ("¿Cuáles son los únicos valores falsos en Ruby?",
     ["false y 0", "false y nil", "false, nil y \"\"", "false, 0 y nil"], 1,
     "Solo `false` y `nil` son falsos. `0` y el texto vacío cuentan como verdaderos."),
    ("¿Qué hace `puts \"hola\" unless false`?",
     ["Nada", "Imprime hola", "Un error", "Imprime false"], 1,
     "`unless false` se cumple porque la condición es falsa, así que imprime `hola`."),
    ("¿Qué ocurre con `if nota = 90` (un solo `=`)?",
     ["Compara `nota` con 90", "Es un SyntaxError", "Siempre es falsa", "Asigna 90 y es verdadera"], 3,
     "Un solo `=` asigna: `nota` pasa a valer 90 y la asignación devuelve 90, que es verdadero. Para comparar se usa `==`."),
  ])

L(week=2, id="2.2", title="Bucles e iteradores",
  ideas=[
    "`while condición ... end` repite mientras sea verdadera; `until` mientras sea falsa. Cuida que algo cambie dentro o será infinito.",
    "En Ruby se prefieren los **iteradores**: `5.times { |i| ... }` repite 5 veces con `i` de 0 a 4; `1.upto(3)`, `10.downto(8)` y `0.step(10, 5)` cuentan de otras formas.",
    "Un rango `1..5` incluye el final y `1...5` no. `(1..5).each { |n| ... }` lo recorre.",
    "`break` sale del bucle y `next` salta a la siguiente vuelta. `loop do ... end` es un bucle infinito que cortas con `break`.",
    "Un bloque se escribe con llaves `{ |x| ... }` en una línea o con `do |x| ... end` en varias. Entre las barras `| |` va el parámetro.",
  ],
  code=r'''contador = 3
while contador > 0
  puts "Cuenta regresiva: #{contador}"
  contador -= 1
end

3.times { |i| puts "Vuelta #{i}" }
1.upto(3) { |n| print n, " " }
puts
(1..10).each do |n|
  next if n.odd?
  break if n > 6
  puts "Par: #{n}"
end
0.step(10, 5) { |n| puts "Paso #{n}" }
''',
  exercise="FizzBuzz con marcador. Lee con `gets` un número `n` e imprime del 1 al `n`, cada uno en su línea: múltiplo de 3 → `Fizz`, de 5 → `Buzz`, de ambos → `FizzBuzz`, y si no, el número. Al final imprime una línea con el marcador: `Fizz: <a>, Buzz: <b>, FizzBuzz: <c>`, contando cuántas veces imprimiste cada palabra. Si `n` es 0, solo se imprime el marcador (`Fizz: 0, Buzz: 0, FizzBuzz: 0`).",
  solution=r'''n = gets.to_i
fizz = 0
buzz = 0
fizzbuzz = 0

(1..n).each do |i|
  if i % 15 == 0
    puts "FizzBuzz"
    fizzbuzz += 1
  elsif i % 3 == 0
    puts "Fizz"
    fizz += 1
  elsif i % 5 == 0
    puts "Buzz"
    buzz += 1
  else
    puts i
  end
end

puts "Fizz: #{fizz}, Buzz: #{buzz}, FizzBuzz: #{fizzbuzz}"
''',
  solution_stdin="15\n",
  quiz=[
    ("¿Qué valores toma `i` en `3.times { |i| ... }`?",
     ["1, 2, 3", "0, 1, 2", "0, 1, 2, 3", "3, 2, 1"], 1,
     "`times` cuenta desde 0: con 3 vueltas, `i` vale 0, 1 y 2."),
    ("¿Qué diferencia hay entre `1..5` y `1...5`?",
     ["Ninguna", "`1...5` no incluye el 5", "`1..5` no incluye el 5", "`1...5` va al revés"], 1,
     "Con dos puntos el final se incluye; con tres, se excluye."),
    ("¿Qué imprime `(1..10).each { |n| next if n.odd?; break if n > 6; print n }`?",
     ["2468", "135", "246", "246810"], 2,
     "`next` salta los impares; al llegar al 8 se cumple `n > 6` y `break` sale antes de imprimir. Quedan 2, 4 y 6."),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="Arrays",
  ideas=[
    "Un array es una lista ordenada: `numeros = [4, 8, 15]`. Puede mezclar tipos. Se accede por posición desde 0: `numeros[0]`; `numeros[-1]` es el último.",
    "Agregar y quitar: `<<` o `push` al final, `unshift` al inicio, `pop` quita el último y `shift` el primero. `length` (o `size`) cuenta los elementos.",
    "Consultas útiles: `include?(x)`, `first`, `last`, `min`, `max`, `sum`, `sort`, `reverse`, `join(\", \")` y `index(x)`.",
    "Recorre con `each` o con `each_with_index { |valor, i| ... }`. Un rango de posiciones corta: `lista[1..2]`.",
    "Pedir una posición que no existe devuelve `nil`, no un error: `[1, 2][5]` es `nil`.",
  ],
  code=r'''frutas = ["manzana", "pera", "uva"]
frutas << "kiwi"
frutas.push("mango")
puts "Tengo #{frutas.length} frutas"
puts "La primera: #{frutas.first}, la última: #{frutas[-1]}"
puts frutas.include?("uva")
puts frutas.sort.join(", ")
frutas.each_with_index { |f, i| puts "#{i + 1}. #{f}" }
p frutas[1..2]
p frutas[10]

numeros = [4, 8, 15, 16, 23, 42]
puts "Suma: #{numeros.sum}, mayor: #{numeros.max}, menor: #{numeros.min}"
''',
  exercise="Escribe tres métodos: `resumen(lista)` que devuelva `[menor, mayor, suma]`; `pares(lista)` que devuelva un array nuevo solo con los números pares (usa `each` y `<<`); y `con_inicio(lista, x)` que devuelva un array nuevo con `x` al principio sin modificar la lista original.",
  solution=r'''def resumen(lista)
  [lista.min, lista.max, lista.sum]
end

def pares(lista)
  resultado = []
  lista.each do |n|
    resultado << n if n.even?
  end
  resultado
end

def con_inicio(lista, x)
  [x] + lista
end
''',
  quiz=[
    ("¿Qué devuelve `[1, 2, 3][-1]`?",
     ["1", "3", "nil", "Un error"], 1,
     "Los índices negativos cuentan desde el final: `-1` es el último elemento."),
    ("¿Qué devuelve `[1, 2][5]`?",
     ["Un error", "0", "nil", "[]"], 2,
     "Pedir una posición inexistente devuelve `nil`; no lanza error."),
    ("Tras `a = [1, 2, 3]; b = a; b << 4`, ¿cuánto vale `a`?",
     ["`[1, 2, 3]`", "`[4]`", "Un error", "`[1, 2, 3, 4]`"], 3,
     "`b = a` no copia: ambas variables apuntan al mismo array. Para tener uno distinto hay que usar `a.dup` o `+`."),
  ])

L(week=3, id="3.2", title="Hashes",
  ideas=[
    "Un hash guarda pares clave-valor. Lo habitual es usar símbolos como claves: `persona = { nombre: \"Ana\", edad: 30 }`. Con claves de texto se escribe `{ \"nombre\" => \"Ana\" }`.",
    "Lees con `persona[:nombre]`; si la clave no existe da `nil`. `fetch(:clave)` en cambio lanza `KeyError`, y `fetch(:clave, valor)` permite un valor por defecto.",
    "Agregas o cambias con `persona[:ciudad] = \"Quito\"`. `key?(:x)`, `keys`, `values`, `delete(:x)` y `size` son tus herramientas.",
    "Recorre con `each { |clave, valor| ... }`. Un hash recuerda el orden en que insertaste las claves.",
    "`Hash.new(0)` crea un hash donde las claves nuevas valen 0: perfecto para contar sin comprobar si existe.",
  ],
  code=r'''persona = { nombre: "Ana", edad: 30 }
persona[:ciudad] = "Quito"
puts "#{persona[:nombre]} vive en #{persona[:ciudad]}"
p persona
p persona[:telefono]
puts persona.fetch(:telefono, "sin teléfono")
puts persona.key?(:edad)
persona.each { |clave, valor| puts "#{clave}: #{valor}" }

conteo = Hash.new(0)
%w[rojo azul rojo verde rojo].each { |color| conteo[color] += 1 }
p conteo

anidado = { usuario: { nombre: "Luis", roles: [:admin, :editor] } }
puts anidado[:usuario][:roles].first
''',
  exercise="Escribe `contar_palabras(texto)`: devuelve un hash con cuántas veces aparece cada palabra. Ignora mayúsculas, espacios repetidos y los signos `. , ; : ! ? ¡ ¿` (quítalos antes de contar); por ejemplo `\"¡Hola,  HOLA mundo!\"` da `{\"hola\" => 2, \"mundo\" => 1}`. Escribe también `mas_frecuente(texto)` que devuelva la palabra que más se repite (si empatan, la que apareció primero; con un texto sin palabras devuelve `nil`).",
  solution=r'''def contar_palabras(texto)
  conteo = Hash.new(0)
  texto.downcase.gsub(/[.,;:!?¡¿]/, "").split.each do |palabra|
    conteo[palabra] += 1
  end
  conteo
end

def mas_frecuente(texto)
  contar_palabras(texto).max_by { |_palabra, veces| veces }&.first
end
''',
  quiz=[
    ("¿Qué devuelve `{ a: 1 }[:b]`?",
     ["0", "Un error", "nil", "false"], 2,
     "Una clave inexistente da `nil`. Si quieres que falle, usa `fetch`."),
    ("¿Qué hace `Hash.new(0)`?",
     ["Crea un hash con la clave 0", "Crea un hash donde las claves nuevas valen 0", "Crea un hash vacío de tamaño 0", "Un error"], 1,
     "Es el valor por defecto de las claves ausentes, ideal para contadores con `+= 1`."),
    ("¿Qué devuelve `{ a: 1, b: 2 }.map { |clave, valor| valor * 2 }`?",
     ["`[2, 4]`", "`{ a: 2, b: 4 }`", "`[:a, :b]`", "`6`"], 0,
     "`map` sobre un hash entrega el par (clave, valor) y devuelve siempre un **array** con lo que calcula el bloque. Para obtener otro hash existe `transform_values`."),
  ])

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="Métodos",
  ideas=[
    "Un método se define con `def nombre(parametros) ... end` y se llama con `nombre(valores)`. Los nombres van en `snake_case`.",
    "Ruby devuelve **el valor de la última expresión** del método; `return` solo hace falta para salir antes.",
    "Parámetros con valor por defecto: `def saludar(nombre, saludo = \"Hola\")`. Con **argumentos con nombre**: `def saludar(nombre, saludo: \"Hola\")` se llama `saludar(\"Ana\", saludo: \"Buenas\")`.",
    "Por convención un método que responde sí/no termina en `?` (`vacio?`) y uno que modifica el objeto avisa con `!` (`sort!`).",
    "Un método puede llamarse a sí mismo (recursión), siempre que tenga un caso base que lo detenga.",
  ],
  code=r'''def saludar(nombre, saludo: "Hola")
  "#{saludo}, #{nombre}!"
end

def area_rectangulo(base, altura = 1)
  base * altura
end

def factorial(n)
  return 1 if n <= 1
  n * factorial(n - 1)
end

def par?(n)
  n % 2 == 0
end

puts saludar("Ana")
puts saludar("Luis", saludo: "Buenas")
puts area_rectangulo(3, 4)
puts area_rectangulo(5)
puts factorial(5)
puts par?(7)
''',
  exercise="Escribe `saludar(nombre, saludo: \"Hola\")` que devuelva `\"Hola, Ana!\"`; `factorial(n)` (el factorial de 0 es 1); y `primo?(n)` que diga si un número es primo (los menores que 2 no lo son).",
  solution=r'''def saludar(nombre, saludo: "Hola")
  "#{saludo}, #{nombre}!"
end

def factorial(n)
  return 1 if n <= 1
  n * factorial(n - 1)
end

def primo?(n)
  return false if n < 2
  (2..Math.sqrt(n)).none? { |d| n % d == 0 }
end
''',
  quiz=[
    ("¿Qué devuelve un método sin `return`?",
     ["nil siempre", "El valor de la última expresión", "El primer parámetro", "Un error"], 1,
     "Ruby devuelve lo que valga la última línea ejecutada."),
    ("¿Qué indica un `?` al final del nombre de un método?",
     ["Que es opcional", "Que responde verdadero o falso (por convención)", "Que puede fallar", "Que es privado"], 1,
     "Es una convención: `empty?`, `even?`, `include?` devuelven `true` o `false`."),
    ("Con `def sumar(a, b = 10)`, ¿qué pasa al llamar `sumar()`?",
     ["ArgumentError: faltan argumentos", "Devuelve 10", "Devuelve nil", "Devuelve 0"], 0,
     "`a` es obligatorio (solo `b` tiene valor por defecto), así que llamar sin argumentos lanza `ArgumentError`. `sumar(5)` sí funciona y da 15."),
  ])

L(week=4, id="4.2", title="Strings en profundidad",
  ideas=[
    "Los strings de Ruby son objetos con muchísimos métodos: `upcase`, `downcase`, `capitalize`, `reverse`, `length`, `strip` (quita espacios de los bordes).",
    "`split` parte un texto en un array (`\"a b c\".split`), y `join` hace lo contrario. `include?`, `start_with?`, `end_with?` responden sí/no.",
    "`sub` reemplaza la primera coincidencia y `gsub` todas: `\"banana\".gsub(\"a\", \"o\")`. También aceptan expresiones regulares como `/\\d+/`.",
    "Se cortan con índices: `\"hola\"[0]` es `\"h\"` y `\"hola\"[1..2]` es `\"ol\"`. Multiplicar repite: `\"-\" * 10`.",
    "Para dar formato: `format(\"%.2f\", 3.14159)` da `\"3.14\"`, y `ljust`/`rjust` rellenan para alinear columnas. Un texto largo se escribe con *heredoc* `<<~TEXTO`.",
  ],
  code=r'''texto = "  Ruby es divertido  "
puts texto.strip.upcase
puts texto.strip.length
palabras = texto.split
p palabras
puts palabras.map(&:capitalize).join(" ")
puts "banana".gsub("a", "o")
puts "hola"[1..2]
puts "-" * 20
puts format("Total: %.2f", 3.14159)
puts "Ana".ljust(8, ".") + "25"
puts "ruby".start_with?("ru")

mensaje = <<~TEXTO
  Línea uno
  Línea dos
TEXTO
puts mensaje
''',
  exercise="Escribe `palindromo?(texto)` (ignora mayúsculas, espacios y signos: `\"Anita lava la tina\"` es palíndromo), `titulo(texto)` que ponga en mayúscula la primera letra de cada palabra y `contar_vocales(texto)` que cuente a, e, i, o, u (también con mayúsculas).",
  solution=r'''def palindromo?(texto)
  limpio = texto.downcase.gsub(/[^a-z0-9]/, "")
  limpio == limpio.reverse
end

def titulo(texto)
  texto.split.map(&:capitalize).join(" ")
end

def contar_vocales(texto)
  texto.downcase.count("aeiou")
end
''',
  quiz=[
    ("¿Qué devuelve `\"a-b-c\".split(\"-\")`?",
     ["\"abc\"", "[\"a\", \"b\", \"c\"]", "[\"a-b-c\"]", "3"], 1,
     "`split` parte el texto en cada separador y devuelve un array."),
    ("¿Qué hace `\"banana\".gsub(\"a\", \"o\")`?",
     ["Cambia solo la primera a", "Cambia todas las a por o", "Borra las a", "Cuenta las a"], 1,
     "`gsub` reemplaza todas las coincidencias; `sub` solo la primera."),
    ("¿Qué da `\"Ruby\"[1..2]`?",
     ["`\"Ru\"`", "`\"uby\"`", "`\"R\"`", "`\"ub\"`"], 3,
     "Los índices empiezan en 0: la posición 1 es `u` y la 2 es `b`. El rango `1..2` incluye ambos extremos."),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="Bloques, procs y lambdas",
  ideas=[
    "Un **bloque** es un trozo de código que le pasas a un método: `3.times { |i| ... }`. El método lo ejecuta con `yield`: `yield valor`.",
    "`block_given?` dice si el método recibió un bloque. Con `&bloque` en los parámetros lo capturas como objeto y lo llamas con `bloque.call(x)`.",
    "Un **proc** (`proc { |x| ... }`) y una **lambda** (`->(x) { ... }`) son bloques guardados en una variable. Se ejecutan con `.call(x)` o `.(x)`.",
    "La lambda es estricta con el número de argumentos y su `return` solo sale de ella; el proc es relajado. Si dudas, usa lambda.",
    "Un bloque recuerda las variables del lugar donde nació (**closure**): una lambda creada dentro de un método sigue viendo sus variables locales.",
  ],
  code=r'''def repetir(veces)
  veces.times { |i| yield i + 1 }
end

repetir(3) { |n| puts "Vuelta #{n}" }

def con_aviso
  puts "Antes"
  resultado = yield if block_given?
  puts "Después (el bloque devolvió #{resultado.inspect})"
end

con_aviso { 42 }
con_aviso

doble = ->(x) { x * 2 }
puts doble.call(5)
puts doble.(6)
puts [1, 2, 3].map(&doble).inspect

def contador
  cuenta = 0
  -> { cuenta += 1 }
end

c = contador
c.call
c.call
puts c.call
''',
  exercise="Escribe `repetir(n)` que ejecute el bloque que recibe con los números `1` a `n`; `crear_multiplicador(factor)` que devuelva una lambda que multiplique su argumento por `factor`; y `aplicar(valor, &bloque)` que devuelva el resultado de llamar al bloque con `valor`.",
  solution=r'''def repetir(n)
  (1..n).each { |i| yield i }
end

def crear_multiplicador(factor)
  ->(x) { x * factor }
end

def aplicar(valor, &bloque)
  bloque.call(valor)
end
''',
  quiz=[
    ("¿Qué hace `yield` dentro de un método?",
     ["Termina el método", "Ejecuta el bloque que recibió el método", "Crea un bloque nuevo", "Imprime un valor"], 1,
     "`yield` cede el control al bloque del llamador, pasándole los valores indicados."),
    ("¿Cómo se ejecuta una lambda guardada en `f`?",
     ["f()", "f.call(...)", "run f", "f.yield"], 1,
     "Se llama con `f.call(args)` o con la forma corta `f.(args)`."),
    ("¿Qué pasa si un método con `yield` se llama sin bloque?",
     ["Devuelve `nil`", "Usa un bloque vacío", "Lanza LocalJumpError", "Ignora el `yield`"], 2,
     "Sin bloque no hay nada que ejecutar y Ruby lanza `LocalJumpError (no block given (yield))`. Se evita con `block_given?`."),
  ])

L(week=5, id="5.2", title="Enumerable: map, select, reduce",
  ideas=[
    "Arrays, hashes y rangos comparten el módulo **Enumerable**: un conjunto de métodos que solo necesitan que el objeto sepa hacer `each`.",
    "`map` transforma cada elemento, `select` se queda con los que cumplen y `reject` con los que no. `find` devuelve el primero que cumple.",
    "`reduce(0) { |acumulado, x| ... }` combina todo en un solo valor; `sum`, `min_by`, `max_by` y `sort_by` cubren los casos comunes.",
    "`group_by` agrupa en un hash, `tally` cuenta repeticiones, `partition` separa en dos listas y `any?`, `all?`, `none?`, `count` responden preguntas.",
    "Las cadenas de métodos se leen de izquierda a derecha: `lista.select { ... }.map { ... }.sum`. El atajo `map(&:upcase)` llama al método de cada elemento.",
  ],
  code=r'''numeros = [1, 2, 3, 4, 5, 6]
p numeros.map { |n| n * n }
p numeros.select(&:even?)
p numeros.reject(&:even?)
puts numeros.reduce(0) { |acc, n| acc + n }
puts numeros.find { |n| n > 3 }
p numeros.partition { |n| n < 4 }
puts numeros.any? { |n| n > 5 }

palabras = %w[sol luna estrella sol mar luna sol]
p palabras.tally
p palabras.group_by(&:length)
p palabras.uniq.sort_by { |w| [-w.length, w] }
p palabras.each_with_object({}) { |w, h| h[w] = w.length }
''',
  exercise="Dada una lista de productos (hashes como `{ nombre: \"Teclado\", precio: 30, categoria: :oficina }`) escribe: `nombres_baratos(productos, tope)` (nombres de los de precio menor o igual a `tope`, ordenados alfabéticamente), `total(productos)` (suma de precios), `por_categoria(productos)` (hash categoría → lista de nombres) y `mas_caro(productos)` (nombre del más caro; con una lista vacía devuelve `nil`). Ninguno modifica la lista original.",
  solution=r'''def nombres_baratos(productos, tope)
  productos.select { |p| p[:precio] <= tope }.map { |p| p[:nombre] }.sort
end

def total(productos)
  productos.sum { |p| p[:precio] }
end

def por_categoria(productos)
  productos.group_by { |p| p[:categoria] }
           .transform_values { |lista| lista.map { |p| p[:nombre] } }
end

def mas_caro(productos)
  producto = productos.max_by { |p| p[:precio] }
  producto && producto[:nombre]
end
''',
  quiz=[
    ("¿Qué devuelve `[1, 2, 3].map { |n| n * 2 }`?",
     ["6", "[2, 4, 6]", "[1, 2, 3]", "[2, 3, 4]"], 1,
     "`map` devuelve un array nuevo con el resultado del bloque para cada elemento."),
    ("¿Qué hace `[1, 2, 3].reduce(0) { |acc, n| acc + n }`?",
     ["Devuelve [1, 3, 6]", "Devuelve 6", "Devuelve 0", "Devuelve [1, 2, 3]"], 1,
     "`reduce` va acumulando: empieza en 0 y suma cada elemento, dando 6."),
    ("¿Qué devuelve `[1, 2, 3, 4].reduce(0) { |acc, n| acc + n * n }`?",
     ["30", "10", "100", "20"], 0,
     "Suma los cuadrados: 1 + 4 + 9 + 16 = 30. El 10 sería la suma simple y el 100 el cuadrado de la suma."),
  ])

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="Clases y objetos",
  ideas=[
    "Una clase es un molde: `class Perro ... end` (nombre con mayúscula). `Perro.new(\"Rex\")` crea un objeto y ejecuta `initialize`.",
    "Las variables de instancia empiezan con `@` y viven dentro de cada objeto: `@nombre = nombre`.",
    "`attr_reader :nombre` crea el método para leer, `attr_writer` para escribir y `attr_accessor` ambos. Así controlas qué se puede tocar desde fuera.",
    "`private` esconde métodos: solo se pueden usar dentro de la clase. Los métodos que lo siguen en el archivo quedan privados.",
    "`to_s` define cómo se ve el objeto con `puts` y la interpolación. `self` es el objeto actual; `def self.algo` define un método de clase.",
  ],
  code=r'''class Perro
  attr_reader :nombre
  attr_accessor :edad

  @@total = 0

  def initialize(nombre, edad = 1)
    @nombre = nombre
    @edad = edad
    @@total += 1
  end

  def self.total
    @@total
  end

  def cumplir_anios
    @edad += 1
  end

  def to_s
    "#{nombre} (#{edad} años)#{aviso}"
  end

  private

  def aviso
    edad > 10 ? " - ¡ya es veterano!" : ""
  end
end

rex = Perro.new("Rex", 3)
luna = Perro.new("Luna")
rex.cumplir_anios
luna.edad = 12
puts rex
puts luna
puts "Perros creados: #{Perro.total}"
puts rex.respond_to?(:aviso)
''',
  exercise="Crea la clase `CuentaBancaria` con `initialize(titular, saldo = 0)`, lectores `titular` y `saldo` (sin poder asignarlos desde fuera), `depositar(monto)` y `retirar(monto)` que devuelvan `true` si se pudo y `false` si el monto es 0 o negativo (o si en el retiro no alcanza el saldo), y `to_s` que muestre `Cuenta de Ana: $120`.",
  solution=r'''class CuentaBancaria
  attr_reader :titular, :saldo

  def initialize(titular, saldo = 0)
    @titular = titular
    @saldo = saldo
  end

  def depositar(monto)
    return false if monto <= 0
    @saldo += monto
    true
  end

  def retirar(monto)
    return false if monto <= 0 || monto > @saldo
    @saldo -= monto
    true
  end

  def to_s
    "Cuenta de #{@titular}: $#{@saldo}"
  end
end
''',
  quiz=[
    ("¿Qué crea `attr_accessor :edad`?",
     ["Solo un lector", "Solo un escritor", "Un lector y un escritor", "Una constante"], 2,
     "`attr_accessor` define `edad` (leer) y `edad=` (escribir) sobre la variable `@edad`."),
    ("¿Cómo se llama el método que se ejecuta con `Clase.new(...)`?",
     ["new", "constructor", "initialize", "create"], 2,
     "`new` crea el objeto y le pasa sus argumentos a `initialize`."),
    ("Si la clase solo declara `attr_reader :saldo`, ¿qué pasa con `cuenta.saldo = 5`?",
     ["Cambia el saldo", "Crea una variable nueva `saldo`", "Lo ignora en silencio", "NoMethodError"], 3,
     "`attr_reader` solo crea el lector; no existe el método `saldo=`, así que Ruby lanza `NoMethodError`. Para poder asignar haría falta `attr_writer` o `attr_accessor`."),
  ])

L(week=6, id="6.2", title="Herencia y módulos",
  ideas=[
    "Una clase hija hereda de otra con `<`: `class Perro < Animal`. Hereda sus métodos y puede **sobrescribirlos**; `super` llama a la versión del padre.",
    "Ruby tiene herencia simple (un solo padre). Para compartir comportamiento entre clases sin parentesco usas **módulos** con `include`: son los *mixins*.",
    "`Perro.ancestors` muestra la cadena: la clase, sus módulos y sus padres. `objeto.is_a?(Animal)` pregunta si pertenece a esa familia.",
    "Si tu clase define `<=>` e incluye `Comparable`, gana gratis `<`, `>`, `==`, `between?` y `clamp`. Si define `each` e incluye `Enumerable`, gana `map`, `select`...",
    "*Duck typing*: a Ruby no le importa la clase, sino que el objeto responda al método que llamas (`respond_to?`).",
  ],
  code=r'''module Presentable
  def presentar
    "Soy #{nombre} y digo #{hablar}"
  end
end

class Animal
  include Presentable
  attr_reader :nombre

  def initialize(nombre)
    @nombre = nombre
  end

  def hablar
    "..."
  end
end

class Perro < Animal
  def hablar
    "Guau"
  end
end

class Gato < Animal
  def initialize(nombre, color)
    super(nombre)
    @color = color
  end

  def hablar
    "Miau (soy #{@color})"
  end
end

[Perro.new("Rex"), Gato.new("Misi", "gris"), Animal.new("Bicho")].each do |a|
  puts a.presentar
end
puts Perro.ancestors.first(3).inspect
puts Gato.new("Tom", "negro").is_a?(Animal)
''',
  exercise="Crea el módulo `Presentable` con `presentar` que devuelva `\"Rex dice Guau\"` (usando `nombre` y `hablar`); la clase `Animal` (con `nombre`, `hablar` que devuelve `\"...\"` e incluye `Presentable`); y las hijas `Perro` (`\"Guau\"`) y `Gato` (`\"Miau\"`).",
  solution=r'''module Presentable
  def presentar
    "#{nombre} dice #{hablar}"
  end
end

class Animal
  include Presentable
  attr_reader :nombre

  def initialize(nombre)
    @nombre = nombre
  end

  def hablar
    "..."
  end
end

class Perro < Animal
  def hablar
    "Guau"
  end
end

class Gato < Animal
  def hablar
    "Miau"
  end
end
''',
  quiz=[
    ("¿Para qué sirve `super` en un método de la clase hija?",
     ["Para borrar el método del padre", "Para llamar al método del mismo nombre del padre", "Para crear un método privado", "Para heredar de dos clases"], 1,
     "`super` ejecuta la versión del padre, útil para ampliar su comportamiento en vez de reemplazarlo."),
    ("¿Cómo comparten código dos clases sin parentesco?",
     ["Con herencia múltiple", "Con un módulo y `include`", "Copiando el archivo", "No se puede"], 1,
     "Los módulos incluidos (mixins) añaden métodos a cualquier clase."),
    ("Si `Animal` y `Perro < Animal` definen `hablar`, ¿cuál se ejecuta en `Perro.new(\"Rex\").hablar`?",
     ["El de `Perro`", "El de `Animal`", "Los dos, uno tras otro", "Ninguno: es un error por duplicado"], 0,
     "Ruby busca primero en la clase del objeto: la hija **sobrescribe** al padre. Solo llega al de `Animal` si usas `super`."),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="Excepciones",
  ideas=[
    "Cuando algo falla Ruby lanza una excepción (`ZeroDivisionError`, `NoMethodError`, `ArgumentError`...). Si nadie la atrapa, el programa termina.",
    "`begin ... rescue TipoDeError => e ... end` atrapa el error: `e.message` es el texto y `e.class` el tipo. Dentro de un `def` puedes escribir `rescue` sin `begin`.",
    "`else` corre si no hubo error y `ensure` corre siempre (para cerrar recursos). `retry` repite el bloque `begin`.",
    "Tú lanzas errores con `raise ArgumentError, \"mensaje\"`. Atrapa tipos concretos; un `rescue` sin tipo atrapa `StandardError`.",
    "Define tus propios errores heredando de `StandardError`: `class SaldoInsuficiente < StandardError; end`.",
  ],
  code=r'''class SaldoInsuficiente < StandardError; end

def dividir(a, b)
  raise ArgumentError, "No se puede dividir entre cero" if b == 0
  a / b
end

begin
  puts dividir(10, 2)
  puts dividir(1, 0)
rescue ArgumentError => e
  puts "Error: #{e.message}"
else
  puts "Sin errores"
ensure
  puts "Esto se ejecuta siempre"
end

begin
  Integer("abc")
rescue ArgumentError => e
  puts "No es un número (#{e.class})"
end

def retirar(saldo, monto)
  raise SaldoInsuficiente, "Faltan #{monto - saldo}" if monto > saldo
  saldo - monto
end

begin
  retirar(50, 80)
rescue SaldoInsuficiente => e
  puts "Rechazado: #{e.message}"
end

puts (10 / 0 rescue "división inválida")
''',
  exercise="Escribe `dividir(a, b)` que lance `ArgumentError` con el mensaje `\"No se puede dividir entre cero\"` si `b` es 0; `a_entero(texto)` que devuelva el entero o `nil` si el texto no es un número válido (usa `Integer()` y `rescue`); y la clase de error `SaldoInsuficiente` con `retirar(saldo, monto)` que la lance (mensaje `\"Saldo insuficiente\"`) si `monto` supera el saldo, o devuelva el saldo restante.",
  solution=r'''class SaldoInsuficiente < StandardError; end

def dividir(a, b)
  raise ArgumentError, "No se puede dividir entre cero" if b == 0
  a / b
end

def a_entero(texto)
  Integer(texto)
rescue ArgumentError, TypeError
  nil
end

def retirar(saldo, monto)
  raise SaldoInsuficiente, "Saldo insuficiente" if monto > saldo
  saldo - monto
end
''',
  quiz=[
    ("¿Cuándo se ejecuta el bloque `ensure`?",
     ["Solo si hay error", "Solo si no hay error", "Siempre", "Nunca"], 2,
     "`ensure` corre haya error o no: ideal para cerrar archivos o conexiones."),
    ("¿Cómo creas tu propio tipo de error?",
     ["class MiError < StandardError; end", "error MiError", "def MiError", "raise MiError.new sin clase"], 0,
     "Se hereda de `StandardError` (o de otro error) y ya puedes usarlo con `raise` y `rescue`."),
    ("¿Qué imprime `begin; raise \"x\"; rescue => e; puts e.class; ensure; puts \"fin\"; end`?",
     ["`fin` y luego `RuntimeError`", "Solo `RuntimeError`", "`RuntimeError` y luego `fin`", "Solo `fin`"], 2,
     "`raise \"x\"` lanza `RuntimeError`; el `rescue` imprime su clase y el `ensure` corre siempre al final."),
  ])

L(week=7, id="7.2", title="Símbolos y Struct",
  ideas=[
    "Un **símbolo** (`:nombre`) es un identificador liviano e inmutable. Dos símbolos iguales son el mismo objeto, por eso son ideales como claves de hash y etiquetas.",
    "`&:nombre` convierte un símbolo en un bloque que llama a ese método: `usuarios.map(&:nombre)` equivale a `map { |u| u.nombre }`.",
    "`Struct.new(:x, :y)` crea una clase pequeña con lectores, escritores, `==`, `to_a` e `inspect` ya hechos. Con `keyword_init: true` se crea con nombres: `Usuario.new(nombre: \"Ana\")`.",
    "A un `Struct` le añades métodos con un bloque: `Punto = Struct.new(:x, :y) do ... end`. Para datos que no cambian, desde Ruby 3.2 existe `Data.define`.",
    "`freeze` vuelve un objeto inmutable: intentar cambiarlo lanza `FrozenError`. Útil para constantes.",
  ],
  code=r'''puts :hola.object_id == :hola.object_id
puts "hola".object_id == "hola".object_id
p %w[ana luis].map(&:upcase)

Punto = Struct.new(:x, :y) do
  def a_texto
    "(#{x}, #{y})"
  end
end

a = Punto.new(1, 2)
b = Punto.new(1, 2)
puts a == b
puts a.a_texto
a.x = 10
p a
p a.to_a
p Punto.members

Usuario = Struct.new(:nombre, :rol, keyword_init: true)
u = Usuario.new(nombre: "Ana", rol: :admin)
puts "#{u.nombre} es #{u.rol}"

Coordenada = Data.define(:lat, :lng)
c = Coordenada.new(lat: 1.5, lng: 2.5)
p c
p c.with(lat: 9)
''',
  exercise="Crea `Punto = Struct.new(:x, :y)` con el método `distancia_a(otro)` (distancia entre dos puntos, usa `Math.sqrt`); `Usuario = Struct.new(:nombre, :rol, keyword_init: true)`; y los métodos `nombres(lista)` (usa `map(&:nombre)`) y `admins(lista)` (usuarios cuyo rol sea `:admin`).",
  solution=r'''Punto = Struct.new(:x, :y) do
  def distancia_a(otro)
    Math.sqrt((x - otro.x)**2 + (y - otro.y)**2)
  end
end

Usuario = Struct.new(:nombre, :rol, keyword_init: true)

def nombres(lista)
  lista.map(&:nombre)
end

def admins(lista)
  lista.select { |u| u.rol == :admin }
end
''',
  quiz=[
    ("¿Qué devuelve `:a.object_id == :a.object_id`?",
     ["false", "true", "nil", "Un error"], 1,
     "Un símbolo es único en memoria: siempre es el mismo objeto."),
    ("¿Qué hace `usuarios.map(&:nombre)`?",
     ["Cambia los nombres", "Devuelve el nombre de cada usuario", "Ordena por nombre", "Un error"], 1,
     "`&:nombre` llama al método `nombre` de cada elemento y `map` junta los resultados."),
    ("¿Qué da `Punto.new(1, 2) == Punto.new(1, 2)` si `Punto` es un `Struct`?",
     ["`false`: son dos objetos distintos", "`true`: un Struct se compara por sus valores", "Un error", "`nil`"], 1,
     "A diferencia de una clase normal, el `Struct` define `==` comparando campo por campo, así que da `true`."),
  ])

# ---------------------------------------------------------------- SEMANA 8
L(week=8, id="8.1", title="JSON",
  ideas=[
    "JSON es el formato de texto con el que hablan los servicios web. En Ruby viene incluido: solo escribe `require \"json\"` al inicio.",
    "`JSON.generate(hash)` o `hash.to_json` convierten datos a texto JSON. `JSON.pretty_generate(hash)` lo deja con sangrías.",
    "`JSON.parse(texto)` hace lo contrario. Por defecto las claves salen como **texto** (`\"nombre\"`); con `symbolize_names: true` salen como símbolos (`:nombre`).",
    "Si el texto no es JSON válido lanza `JSON::ParserError`: atrápalo con `rescue`, nunca confíes en datos de afuera.",
    "Los símbolos viajan como texto y vuelven como texto: JSON solo conoce objetos, arrays, textos, números, `true`, `false` y `null` (que en Ruby es `nil`).",
  ],
  code=r'''require "json"

usuario = { nombre: "Ana", edad: 30, roles: ["admin", "editor"], activo: true, jefe: nil }
texto = JSON.generate(usuario)
puts texto
puts JSON.pretty_generate(usuario)

dato = JSON.parse(texto)
p dato
puts dato["nombre"]

con_simbolos = JSON.parse(texto, symbolize_names: true)
puts con_simbolos[:roles].join(" y ")

begin
  JSON.parse("esto no es json")
rescue JSON::ParserError
  puts "JSON inválido"
end
''',
  exercise="Con `require \"json\"` escribe: `a_json(hash)` (devuelve el JSON en una sola línea), `nombre_de(texto)` (lee un JSON como `{\"nombre\":\"Luis\"}` y devuelve el nombre; si no trae `nombre` devuelve `nil` y si el JSON es inválido devuelve `\"JSON inválido\"`) y `total_carrito(texto)` (recibe un arreglo JSON de productos con `precio` y `cantidad` y devuelve la suma de precio × cantidad; si es inválido devuelve `nil`).",
  solution=r'''require "json"

def a_json(hash)
  JSON.generate(hash)
end

def nombre_de(texto)
  JSON.parse(texto)["nombre"]
rescue JSON::ParserError
  "JSON inválido"
end

def total_carrito(texto)
  items = JSON.parse(texto, symbolize_names: true)
  items.sum { |item| item[:precio] * item[:cantidad] }
rescue JSON::ParserError
  nil
end
''',
  quiz=[
    ("¿Qué comando carga la librería JSON?",
     ["import json", "require \"json\"", "include json", "use JSON"], 1,
     "Las librerías se cargan con `require`."),
    ("¿Cómo salen las claves de `JSON.parse(texto)` por defecto?",
     ["Como símbolos", "Como texto", "Como números", "No salen"], 1,
     "Son strings. Pasa `symbolize_names: true` para obtener símbolos."),
    ("¿Qué devuelve `JSON.generate({ a: nil })`?",
     ["`{\"a\":nil}`", "`{\"a\":null}`", "`{\"a\":\"\"}`", "`{\"a\"}`"], 1,
     "JSON no conoce `nil`: Ruby lo escribe como `null`. Al leerlo con `JSON.parse` vuelve a ser `nil`."),
  ])

L(week=8, id="8.2", title="Un backend simulado",
  ideas=[
    "Un backend recibe peticiones (método HTTP + ruta + datos) y devuelve respuestas (código de estado + cuerpo). Frameworks como **Sinatra** o Rails lo hacen con rutas; aquí lo simulamos en memoria, sin red.",
    "Códigos habituales: `200` OK, `201` creado, `400` petición inválida y `404` no encontrado.",
    "Sinatra se ve así: `get \"/productos\" do ... end`. Nuestra versión decide con `if` o `case` según el método y la ruta.",
    "Para rutas con parámetro como `/productos/2` usa una expresión regular: `ruta.match(%r{\\A/productos/(\\d+)\\z})` y el número queda en `m[1]`.",
    "Los datos viven en variables locales del método que crea el servidor, y la lambda que devuelve los recuerda (closure). Cada servidor tiene sus propios datos.",
  ],
  code=r'''def crear_servidor
  usuarios = [{ id: 1, nombre: "Ana" }, { id: 2, nombre: "Luis" }]

  lambda do |metodo, ruta|
    if metodo == "GET" && ruta == "/usuarios"
      { status: 200, body: usuarios }
    elsif metodo == "GET" && (m = ruta.match(%r{\A/usuarios/(\d+)\z}))
      usuario = usuarios.find { |u| u[:id] == m[1].to_i }
      usuario ? { status: 200, body: usuario } : { status: 404, body: { error: "No existe" } }
    else
      { status: 404, body: { error: "Ruta desconocida" } }
    end
  end
end

api = crear_servidor
p api.call("GET", "/usuarios")
p api.call("GET", "/usuarios/2")
p api.call("GET", "/usuarios/9")
p api.call("DELETE", "/nada")
''',
  exercise="Escribe `crear_servidor` que devuelva una lambda `(metodo, ruta, cuerpo = nil)` que responda con hashes `{ status:, body: }`: `GET /productos` (200 y la lista de 2 productos iniciales: `{id: 1, nombre: \"Teclado\", precio: 30}` y `{id: 2, nombre: \"Mouse\", precio: 12}`), `GET /productos/:id` (200 con el producto o 404), `POST /productos` con `cuerpo` `{nombre:, precio:}` (201 y el producto con el siguiente id; 400 si falta el nombre o el precio no es un número mayor que 0) y 404 para cualquier otra ruta.",
  solution=r'''def crear_servidor
  productos = [{ id: 1, nombre: "Teclado", precio: 30 }, { id: 2, nombre: "Mouse", precio: 12 }]
  siguiente = 3

  lambda do |metodo, ruta, cuerpo = nil|
    if metodo == "GET" && ruta == "/productos"
      { status: 200, body: productos }
    elsif metodo == "GET" && (m = ruta.match(%r{\A/productos/(\d+)\z}))
      producto = productos.find { |p| p[:id] == m[1].to_i }
      producto ? { status: 200, body: producto } : { status: 404, body: { error: "Producto no encontrado" } }
    elsif metodo == "POST" && ruta == "/productos"
      nombre = cuerpo && cuerpo[:nombre]
      precio = cuerpo && cuerpo[:precio]
      if nombre.to_s.strip.empty? || !precio.is_a?(Numeric) || precio <= 0
        { status: 400, body: { error: "Datos inválidos" } }
      else
        producto = { id: siguiente, nombre: nombre, precio: precio }
        siguiente += 1
        productos << producto
        { status: 201, body: producto }
      end
    else
      { status: 404, body: { error: "Ruta desconocida" } }
    end
  end
end
''',
  quiz=[
    ("¿Qué código HTTP indica que un recurso se creó?",
     ["200", "201", "404", "500"], 1,
     "`201 Created` es la respuesta típica de un POST que creó algo."),
    ("¿Por qué cada llamada a `crear_servidor` tiene sus propios datos?",
     ["Porque Ruby copia los archivos", "Porque las variables locales viven en la lambda (closure) de cada llamada", "Porque son constantes", "No los tiene"], 1,
     "Cada ejecución del método crea sus variables locales, y la lambda devuelta las recuerda."),
    ("¿Qué da `\"/productos/7\".match(%r{\\A/productos/(\\d+)\\z})[1]`?",
     ["`\"7\"`, un texto", "`7`, un entero", "`\"/productos/7\"`", "`nil`"], 0,
     "Los grupos de captura devuelven **texto**; por eso hay que pasarlo por `to_i` antes de compararlo con el `id` numérico."),
  ])

L(week=8, id="8.3", title="Proyecto final: gestor de tareas",
  ideas=[
    "Vas a reunir todo: una **clase** con estado, **métodos**, **arrays**, **bloques** y un menú interactivo con `gets`.",
    "Separa la lógica (la clase `GestorTareas`) de la interacción (el menú). Así la lógica se puede probar sin escribir nada.",
    "El truco `if __FILE__ == $PROGRAM_NAME` ejecuta el menú solo cuando corres el archivo directamente, no cuando otro programa lo carga.",
    "El menú debe terminar cuando el usuario elige `0` **o** cuando `gets` devuelve `nil` (se acabó la entrada): `while (opcion = gets)`.",
    "Representa cada tarea con un hash `{ id:, titulo:, hecha: }` y reutiliza `find`, `count` y `map` para todo lo demás.",
  ],
  stdin="1\nComprar pan\n1\nEstudiar Ruby\n3\n1\n2\n0\n",
  code=r'''class Contador
  attr_reader :valor

  def initialize
    @valor = 0
  end

  def sumar
    @valor += 1
  end
end

if __FILE__ == $PROGRAM_NAME
  c = Contador.new
  while (linea = gets)
    c.sumar
    puts "Línea #{c.valor}: #{linea.chomp}"
  end
end
''',
  exercise="Crea la clase `GestorTareas` con `agregar(titulo)` (devuelve el id, empezando en 1), `completar(id)` (`true` si existe, `false` si no), `pendientes` (cuántas faltan) y `listar` (array de textos como `\"[x] Comprar pan\"` o `\"[ ] Estudiar Ruby\"`). Después, bajo `if __FILE__ == $PROGRAM_NAME`, un menú con `gets`: `1` agregar (la línea siguiente es el título), `2` listar, `3` completar (la línea siguiente es el id) y `0` salir. Debe terminar también cuando `gets` devuelva `nil`.",
  solution=r'''class GestorTareas
  def initialize
    @tareas = []
  end

  def agregar(titulo)
    id = @tareas.length + 1
    @tareas << { id: id, titulo: titulo, hecha: false }
    id
  end

  def completar(id)
    tarea = @tareas.find { |t| t[:id] == id }
    return false unless tarea
    tarea[:hecha] = true
    true
  end

  def pendientes
    @tareas.count { |t| !t[:hecha] }
  end

  def listar
    @tareas.map { |t| "#{t[:hecha] ? '[x]' : '[ ]'} #{t[:titulo]}" }
  end
end

if __FILE__ == $PROGRAM_NAME
  gestor = GestorTareas.new
  while (opcion = gets)
    case opcion.chomp
    when "1"
      titulo = gets
      break unless titulo
      puts "Tarea #{gestor.agregar(titulo.chomp)} agregada"
    when "2"
      puts gestor.listar
    when "3"
      id = gets
      break unless id
      puts gestor.completar(id.to_i) ? "Completada" : "No existe esa tarea"
    when "0"
      puts "¡Hasta luego!"
      break
    end
  end
end
''',
  solution_stdin="1\nComprar pan\n1\nEstudiar Ruby\n3\n1\n2\n0\n",
  quiz=[
    ("¿Para qué sirve `if __FILE__ == $PROGRAM_NAME`?",
     ["Para borrar el archivo", "Para correr el menú solo cuando el archivo se ejecuta directamente", "Para importar otro archivo", "Para ocultar errores"], 1,
     "Permite que el mismo archivo sirva como programa y como librería que otro archivo carga."),
    ("¿Por qué el menú comprueba si `gets` devuelve `nil`?",
     ["Para ir más rápido", "Para terminar sin fallar cuando se acaba la entrada", "Para borrar tareas", "No hace falta"], 1,
     "Sin esa comprobación, `nil.chomp` lanzaría un error al acabarse los datos."),
    ("¿Por qué `case opcion when \"1\"` falla si `opcion` viene de `gets` sin `chomp`?",
     ["`case` no admite textos", "`gets` devuelve `nil`", "`gets` conserva el salto: `\"1\\n\"` no es `\"1\"`", "Hay que usar `to_s`"], 2,
     "`gets` incluye el `\\n` final; `\"1\\n\" == \"1\"` es falso. `chomp` quita ese salto antes de comparar."),
  ])
