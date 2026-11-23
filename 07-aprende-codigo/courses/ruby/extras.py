# -*- coding: utf-8 -*-
"""Extras por lección: predice la salida, caza el bug y pistas."""

PROJECT = dict(
    name="Backend de una biblioteca de pedidos",
    goal="De cero a tu primer backend en Ruby: capas propias que reciben, validan, calculan, modelan, guardan y responden peticiones.",
    layers=['Entrada/Salida', 'Validación', 'Lógica de negocio', 'Modelo de datos', 'Persistencia', 'API/Endpoints'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Entrada/Salida', name='Credencial del agente', why='Con gets y puts el programa escucha y contesta: la ventanilla de atención de todo el backend.'),
        incident=dict(
            story='Soporte: en la credencial, el agente Ana aparece con 4 letras en vez de 3.',
            log='Hola, Ana\nMeta: construir un juego\nLetras en tu nombre: 4',
            code=r'''nombre = gets
meta = gets.chomp
puts "Hola, #{nombre}"
puts "Meta: #{meta}"
puts "Letras en tu nombre: #{nombre.length}"
''',
            options=[
                'length cuenta también los espacios internos del texto, por eso suma una letra de más.',
                'gets deja el salto de línea al final de lo leído; sin chomp ese "\\n" forma parte del nombre, se imprime y se cuenta.',
                'puts agrega siempre una línea vacía cuando el texto contiene interpolación.',
                'gets devuelve la entrada como arreglo de caracteres y length suma el índice.',
            ],
            correct=1,
            why='El texto que devuelve `gets` incluye el "\\n" final. Sin `chomp` ese salto sigue dentro del texto y `length` lo cuenta como una letra. Escribe `nombre = gets.chomp`.'),
        decide=dict(
            kind='edge',
            q='Tu programa lee con gets.chomp, pero alguien lo ejecuta sin escribir nada y la entrada se cierra: gets devuelve nil y chomp revienta. ¿Qué haces?',
            options=[
                'Dejarlo caer: es un programa de práctica y nadie lo usará así.',
                'Envolver todo en rescue NoMethodError y no mostrar nada.',
                'Leer con gets.to_s.chomp, que da una cadena vacía, y decidir qué hacer si el dato falta (avisar o usar un valor por defecto).',
                'Poner "Anónimo" como nombre siempre, así nunca falta nada.',
            ],
            correct=2,
            why='`nil.to_s` es "" y `chomp` ya no falla; así el programa ve el dato faltante y puede reaccionar de forma explícita. Si fuera un script desechable, dejar que falle sería aceptable; en uno que otros ejecutan, no.'),
        refactor=dict(
            story='La credencial funciona, pero cada dato pasa por dos pasos, las variables tienen una letra y todo se arma sumando textos.',
            code=r'''n = gets
n = n.chomp
m = gets
m = m.chomp
puts "Hola, " + n
puts "Meta: " + m
puts n + " -> " + m
l = n.length
puts "Letras en tu nombre: " + l.to_s
''',
            smells=[
                'Variables de una letra que no dicen qué guardan.',
                'Leer y limpiar en dos líneas separadas por cada dato.',
                'Textos armados con + y conversiones manuales a texto.',
            ],
            rules=[
                ('Sin nombres de una letra', r"\b[a-z]\b", 0, 0),
                ('Sin concatenar con +', r"\+", 0, 0),
                ('Sin to_s manual', r"\.to_s\b", 0, 0),
                ('A lo sumo 6 líneas con código', r"(?m)^[ \t]*\S", 0, 6),
            ],
            solution=r'''nombre = gets.chomp
meta = gets.chomp
puts "Hola, #{nombre}"
puts "Meta: #{meta}"
puts "#{nombre} -> #{meta}"
puts "Letras en tu nombre: #{nombre.length}"
'''),
        predict=dict(
            code=r'''puts "a", "b"
print "c"
print "d\n"
p "e"
puts [1, [2]]
''',
            options=['a b\ncd\n"e"\n1\n2', 'a\nb\ncd\ne\n1\n2', 'a\nb\ncd\n"e"\n1\n2', 'a\nb\nc\nd\n"e"\n1\n2'],
            correct=2,
            why='`puts` pone un salto de línea por argumento y aplana los arreglos; `print` no añade nada. `p` muestra el valor como lo vería el programador, o sea con comillas.'),
        sabotage=dict(
            code=r'''nombre = gets.chomp
meta = gets.chomp
put "Hola, #{nombre}"
puts "Meta: #{meta}"
puts "#{nombre} -> #{meta}"
puts "Letras en tu nombre: #{nombre.length + 1}"
''',
            story='Alguien escribió put en vez de puts y el intérprete le contestó con un NoMethodError muy educado. Para colmo, contó las letras del agente con un espacio imaginario.',
            bugs=2),
        hints=[
            '`gets` lee una línea de la entrada y `chomp` le quita el salto de línea final.',
            'Guarda el nombre y la meta en dos variables; cada una de las cuatro líneas es un `puts` con interpolación `#{}`.',
            'El número de letras se lo pides a la propia variable con el método `length`.',
        ]),
    "1.2": dict(
        piece=dict(layer='Lógica de negocio', name='Calculadora de IVA', why='Convierte texto en números y calcula el total con impuestos, como en el carrito de cualquier tienda.'),
        incident=dict(
            story='Soporte: la tienda de gadgets se cae con un error de tipos justo al mostrar el subtotal.',
            log='main.rb:5:in \'String#+\': no implicit conversion of Float into String (TypeError)\nputs "Subtotal: " + subtotal\n                    ^^^^^^^^\n\tfrom main.rb:5:in \'<main>\'',
            code=r'''IVA = 0.15
precio = gets.to_f
unidades = gets.to_i
subtotal = precio * unidades
puts "Subtotal: " + subtotal
puts "IVA: #{subtotal * IVA}"
''',
            options=[
                'to_f no convierte bien los precios con decimales, así que subtotal queda como nil.',
                'La constante IVA no se puede usar dentro de una interpolación.',
                'subtotal * IVA da un resultado inexacto que rompe la suma de la línea anterior.',
                'El operador + de String no convierte números solos: sumar un Float a un texto lanza TypeError; hay que interpolar con #{} o usar to_s.',
            ],
            correct=3,
            why='`"texto" + 50.0` mezcla un String con un Float y Ruby no adivina la conversión. Interpola: `"Subtotal: #{subtotal}"`.'),
        decide=dict(
            kind='edge',
            q='La tienda calcula el precio por unidad como total / unidades. Un cliente escribe 0 unidades. ¿Qué haces?',
            options=[
                'Nada: con Float da Infinity y el programa sigue.',
                'Redondear unidades a 1 cuando sea 0, para que la división funcione.',
                'Mostrar 0 como precio por unidad, es lo más cercano.',
                'Validar antes: si unidades es 0 o menos, avisar y no dividir.',
            ],
            correct=3,
            why='Con unidades en 0 la división de un Float da Infinity (y con enteros lanza ZeroDivisionError): un resultado absurdo o un fallo. Validar antes deja claro el error. Cambiaría si 0 unidades fuera un caso legítimo con una regla de negocio propia.'),
        refactor=dict(
            story='La factura da los números correctos, pero el 0.15 está pegado en tres cálculos y hay cuentas dentro de las cadenas.',
            code=r'''p = gets.to_f
u = gets.to_i
s = p * u
puts "Subtotal: #{s}"
puts "IVA: #{s * 0.15}"
puts "Total: #{s + s * 0.15}"
puts "Cada unidad cuesta: #{(s + s * 0.15) / u}"
''',
            smells=[
                'El 15 % aparece repetido como número mágico.',
                'Cuentas hechas dentro de la interpolación, y la del total se calcula dos veces.',
                'Nombres de una letra.',
            ],
            rules=[
                ('Sin nombres de una letra', r"\b[a-z]\b", 0, 0),
                ('El 0.15 aparece una sola vez', r"0\.15", 1, 1),
                ('Sin cuentas dentro de #{}', r"#\{[^}]*[*+/][^}]*\}", 0, 0),
            ],
            solution=r'''IVA = 0.15

precio = gets.to_f
unidades = gets.to_i

subtotal = precio * unidades
impuesto = subtotal * IVA
total = subtotal + impuesto
por_unidad = total / unidades

puts "Subtotal: #{subtotal}"
puts "IVA: #{impuesto}"
puts "Total: #{total}"
puts "Cada unidad cuesta: #{por_unidad}"
'''),
        predict=dict(
            code=r'''a = 7
b = 2
puts a / b
puts a % b
puts a / b.to_f
puts 7.fdiv(2).round
puts "5" * 3
''',
            options=['3.5\n1\n3.5\n4\n555', '3\n1\n3.5\n4\n15', '3\n1\n3.5\n3\n555', '3\n1\n3.5\n4\n555'],
            correct=3,
            why='Entre dos enteros, `/` divide como enteros (3). Con un `Float` sí sale 3.5, y `round` sube el 3.5 a 4. Multiplicar un texto lo repite: "5" tres veces da 555.'),
        sabotage=dict(
            code=r'''IVA = 0.15

precio = gets.to_f
unidades = gets.to_i

subtotal = precio * unidades
impuesto = precio * IVA
total = subtotal + IVA

puts "Subtotal: #{subtotal}"
puts "IVA: #{impuesto}"
puts "Total: #{total}"
puts "Cada unidad cuesta: #{total / unidades}"
''',
            story='La contadora calculó el impuesto sobre una sola unidad y luego sumó la tasa como si fueran dólares. Ahora el total parece un número de lotería.',
            bugs=2),
        hints=[
            'Lo que lees con `gets` es texto: conviértelo con `to_f` (decimales) o `to_i` (enteros) antes de calcular.',
            'Orden de cálculo: subtotal, luego el IVA sobre ese subtotal, luego el total y, al final, el total entre las unidades.',
            'Una constante se escribe en mayúsculas: `IVA = 0.15`.',
        ]),
    "1.3": dict(
        piece=dict(layer='Lógica de negocio', name='Conversor de unidades', why='Aplica fórmulas sobre los datos recibidos: la lógica pura que transforma una entrada en un resultado.'),
        incident=dict(
            story='Soporte: la estación meteorológica marca 36 grados cuando el termómetro dice 36.6, y la fiebre sale subestimada.',
            log='36 C = 96 F = 309.15 K',
            code=r'''celsius = gets.chomp.to_i
fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
puts "#{celsius} C = #{fahrenheit} F = #{kelvin} K"
''',
            options=[
                'to_i corta los decimales al leer la temperatura: 36.6 se vuelve 36 y todo lo demás se calcula con el valor truncado (y con división entera).',
                'La fórmula de Fahrenheit está invertida: se multiplica por 5 y se divide entre 9.',
                'chomp quita también el punto decimal de lo que escribió el usuario.',
                'kelvin se calcula antes de que celsius tenga valor.',
            ],
            correct=0,
            why='`"36.6".to_i` da 36: se pierde la parte decimal sin avisar y el resto de las cuentas hereda el error. Lee con `to_f` para conservar los decimales.'),
        decide=dict(
            kind='tradeoff',
            q='Para mostrar la temperatura, ¿cómo manejas los decimales de las conversiones (por ejemplo 97.88000000000001)?',
            options=[
                'Mostrar el Float tal cual: es el valor real que calculó Ruby.',
                'Convertir todo a entero con to_i para que se vea limpio.',
                'Usar BigDecimal para cada temperatura.',
                'Redondear solo al mostrar, por ejemplo con round(2), y guardar el valor completo para cálculos.',
            ],
            correct=3,
            why='Redondear al mostrar mantiene la precisión para seguir calculando y da una salida legible. Si el valor alimenta dinero o comparaciones exactas, cambiaría a BigDecimal o enteros en centavos.'),
        refactor=dict(
            story='Las conversiones funcionan, pero la fórmula de Kelvin usa un número suelto y los nombres no dicen nada.',
            code=r'''c = gets.chomp.to_f
f = c * 9 / 5 + 32
k = c + 273.15
puts "#{c} °C = #{f} °F = #{k} K"
''',
            smells=[
                'Variables de una letra.',
                'El 273.15 es un número mágico sin nombre.',
            ],
            rules=[
                ('Sin nombres de una letra', r"\b[a-z]\b", 0, 0),
                ('Constante con nombre', r"(?m)^[A-Z][A-Z_]+\s*=", 1, 3),
            ],
            solution=r'''CERO_ABSOLUTO = 273.15

celsius = gets.chomp.to_f
fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + CERO_ABSOLUTO
puts "#{celsius} °C = #{fahrenheit} °F = #{kelvin} K"
'''),
        predict=dict(
            code=r'''x = "12"
puts x + "3"
puts x.to_i + 3
puts "7abc".to_i
puts "abc".to_i
puts "3.9".to_f.to_i
''',
            options=['123\n15\n0\n0\n3', '123\n15\n7\n0\n3', '123\n15\n7\n0\n4', '15\n15\n7\n0\n3'],
            correct=1,
            why='`to_i` lee los dígitos del inicio y se detiene en lo demás: "7abc" da 7 y "abc" da 0, sin error. Y pasar de decimal a entero trunca: 3.9 se vuelve 3.'),
        sabotage=dict(
            code=r'''celsius = gets.chomp.to_f
fahrenheit = celsius * 5 / 9 + 32
kelvin = celsius - 273.15
puts "#{celsius} °C = #{fahrenheit} °F = #{kelvin} K"
''',
            story='Alguien volteó la fracción 9/5 y encima restó los kelvin. Según el reporte, el helado ya hierve.',
            bugs=2),
        hints=[
            '`gets` entrega texto; conviértelo a número antes de operar y no olvides el salto de línea.',
            'Calcula Fahrenheit y kelvin en variables aparte y luego arma la línea con interpolación.',
            'La línea clave es `fahrenheit = celsius * 9 / 5 + 32`.',
        ]),
    "2.1": dict(
        piece=dict(layer='Lógica de negocio', name='Reglas del calendario', why='Elige el camino correcto según los datos, como lo haría el reglamento de una biblioteca.'),
        incident=dict(
            story='Soporte: los cronistas del reino reclaman un 29 de febrero de 1900 que, según ellos, nunca existió.',
            log='29',
            code=r'''mes = gets.to_i
anio = gets.to_i
bisiesto = anio % 4 == 0
dias = case mes
       when 2 then bisiesto ? 29 : 28
       when 4, 6, 9, 11 then 30
       else 31
       end
puts dias
''',
            options=[
                'El case evalúa when 2 después de when 4, así que toma el valor equivocado.',
                'El operador % no sirve con años de cuatro cifras.',
                'La regla del bisiesto está incompleta: faltan las excepciones de los siglos (divisible entre 100 no es bisiesto salvo que lo sea entre 400).',
                'gets.to_i lee 1900 como 19 y 00 por separado.',
            ],
            correct=2,
            why='Dividir entre 4 no basta: 1900 es divisible entre 4 y entre 100, pero no entre 400. Usa `(anio % 4 == 0 && anio % 100 != 0) || anio % 400 == 0`.'),
        decide=dict(
            kind='edge',
            q='El usuario escribe el mes 13 (o 0, o -3). ¿Qué debe hacer el programa de días del mes?',
            options=[
                'Devolver 31, que es el valor por defecto del case.',
                'Devolver 0 para señalar que ese mes no existe, y que quien llama lo trate como inválido.',
                'Usar mes % 12 para dar la vuelta al año.',
                'Lanzar una excepción que cierre el programa.',
            ],
            correct=1,
            why='Un valor centinela explícito como 0 evita inventar días para un mes que no existe y deja la decisión a quien llama. Si el programa fuera una librería para otros, lanzar ArgumentError sería más claro.'),
        refactor=dict(
            story='El calendario acierta, pero son ifs metidos dentro de ifs y los nombres son de una letra.',
            code=r'''m = gets.to_i
a = gets.to_i
if m == 2
  if a % 4 == 0
    if a % 100 == 0
      if a % 400 == 0
        puts 29
      else
        puts 28
      end
    else
      puts 29
    end
  else
    puts 28
  end
elsif m == 4 || m == 6 || m == 9 || m == 11
  puts 30
elsif m >= 1 && m <= 12
  puts 31
else
  puts 0
end
''',
            smells=[
                'Cuatro niveles de if anidados solo para febrero.',
                'Una cadena de || para listar los meses de 30 días.',
                'Nombres de una letra.',
            ],
            rules=[
                ('Sin if al inicio de línea', r"(?m)^[ \t]*if\b", 0, 0),
                ('Sin nombres de una letra', r"\b[a-z]\b", 0, 0),
                ('A lo sumo 14 líneas con código', r"(?m)^[ \t]*\S", 0, 14),
            ],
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
'''),
        predict=dict(
            code=r'''x = 0
puts "A" if x
puts "B" unless x.nil?
y = nil
puts y ? "C" : "D"
puts(5 <=> 3)
puts 0.zero? && "".empty?
''',
            options=['B\nD\n1\ntrue', 'A\nB\nC\n1\ntrue', 'A\nB\nD\n1\ntrue', 'A\nB\nD\n-1\ntrue'],
            correct=2,
            why='En Ruby solo `nil` y `false` son falsos: el 0 es verdadero (a diferencia de otros lenguajes). El operador `<=>` devuelve 1, 0 o -1 según compare.'),
        sabotage=dict(
            code=r'''mes = gets.to_i
anio = gets.to_i

bisiesto = anio % 4 == 0 || anio % 400 == 0

dias = case mes
       when 2 then bisiesto ? 29 : 28
       when 4, 6, 9 then 30
       when 1, 3, 5, 7, 8, 10, 12 then 31
       else 0
       end

puts dias
''',
            story='El calendario real olvidó que 1900 no fue bisiesto y dejó a noviembre sin su día 31... perdón, con 0 días. Dos regalos del mismo desorden.',
            bugs=2),
        hints=[
            'Son dos decisiones: primero si el año es bisiesto, luego cuántos días tiene el mes.',
            'Un año es bisiesto si es múltiplo de 4 y no de 100, o si es múltiplo de 400; guarda ese resultado en una variable.',
            '`case mes` con `when 4, 6, 9, 11` agrupa los meses de 30 días y el `else` atrapa los meses inválidos.',
        ]),
    "2.2": dict(
        piece=dict(layer='Lógica de negocio', name='Bucle de procesamiento', why='Recorre una secuencia aplicando reglas a cada elemento, la base de procesar lotes de pedidos.'),
        incident=dict(
            story='Soporte: el FizzBuzz del marcador se cae apenas arranca, antes de imprimir un solo número.',
            log="main.rb:3:in '<main>': bad value for range (ArgumentError)",
            code=r'''n = gets
fizz = 0
(1..n).each do |i|
  if i % 3 == 0
    fizz += 1
  end
end
puts "Fizz: #{fizz}"
''',
            options=[
                'each no acepta rangos que empiecen en 1.',
                'La variable fizz está fuera del bloque y no se puede modificar desde dentro.',
                'El operador % no está definido para números dentro de un bloque.',
                'gets devuelve un String, y un rango 1..n con un texto como límite es inválido; hace falta n = gets.to_i.',
            ],
            correct=3,
            why='Un rango necesita extremos comparables: `1.."15\\n"` mezcla Integer y String y lanza ArgumentError. Convierte con `gets.to_i`.'),
        decide=dict(
            kind='edge',
            q='Si n es 0 o un número negativo, ¿cómo debe comportarse el FizzBuzz con marcador?',
            options=[
                'Que imprima del n al 1 hacia atrás para ser útil.',
                'Que lance un error: n debe ser positivo.',
                'No imprime números y muestra solo el marcador con todo en cero; el rango 1..n vacío ya lo da gratis.',
                'Que trate n como 1 para imprimir al menos algo.',
            ],
            correct=2,
            why='El rango 1..0 está vacío, así que el bucle no corre y el marcador sale en ceros: es el comportamiento más natural y no necesita código extra. Si la entrada viniera de un formulario, convendría rechazar los negativos con un mensaje.'),
        refactor=dict(
            story='El marcador cuenta bien, pero usa un while manual, ifs anidados y contadores de una letra.',
            code=r'''n = gets.to_i
a = 0
b = 0
c = 0
i = 1
while i <= n
  if i % 3 == 0 && i % 5 == 0
    puts "FizzBuzz"
    c = c + 1
  else
    if i % 3 == 0
      puts "Fizz"
      a = a + 1
    else
      if i % 5 == 0
        puts "Buzz"
        b = b + 1
      else
        puts i
      end
    end
  end
  i = i + 1
end
puts "Fizz: " + a.to_s + ", Buzz: " + b.to_s + ", FizzBuzz: " + c.to_s
''',
            smells=[
                'Un while con contador manual donde un rango basta.',
                'Tres niveles de else anidado.',
                'Variables de una letra y textos armados con to_s.',
            ],
            rules=[
                ('Sin while', r"\bwhile\b", 0, 0),
                ('Sin nombres de una letra', r"\b[a-z]\b", 0, 0),
                ('Sin to_s manual', r"\.to_s\b", 0, 0),
                ('Sin x = x + 1', r"\b(\w+) = \1 [+-] ", 0, 0),
            ],
            solution=r'''limite = gets.to_i
fizz = 0
buzz = 0
fizzbuzz = 0

(1..limite).each do |numero|
  if numero % 15 == 0
    puts "FizzBuzz"
    fizzbuzz += 1
  elsif numero % 3 == 0
    puts "Fizz"
    fizz += 1
  elsif numero % 5 == 0
    puts "Buzz"
    buzz += 1
  else
    puts numero
  end
end

puts "Fizz: #{fizz}, Buzz: #{buzz}, FizzBuzz: #{fizzbuzz}"
'''),
        predict=dict(
            code=r'''r = []
(1..10).step(3) { |i| r << i }
puts r.inspect
puts((1...5).to_a.inspect)
3.times { |i| print i }
puts
puts 10.downto(8).to_a.inspect
''',
            options=['[1, 4, 7, 10]\n[1, 2, 3, 4, 5]\n012\n[10, 9, 8]', '[1, 4, 7, 10]\n[1, 2, 3, 4]\n123\n[10, 9, 8]', '[1, 4, 7, 10]\n[1, 2, 3, 4]\n012\n[8, 9, 10]', '[1, 4, 7, 10]\n[1, 2, 3, 4]\n012\n[10, 9, 8]'],
            correct=3,
            why='El rango con dos puntos incluye el final y con tres puntos lo excluye. `times` cuenta desde 0, y `downto` baja de un número a otro.'),
        sabotage=dict(
            code=r'''n = gets.to_i
fizz = 0
buzz = 0
fizzbuzz = 0

(1..n).each do |i|
  if i % 3 == 0
    puts "Fizz"
    fizz += 1
  elsif i % 5 == 0
    puts "Buzz"
    buzz += 1
  elsif i % 15 == 0
    puts "FizzBuzz"
    fizzbuzz += 1
  else
    puts i
  end
end

puts "Fizz: #{fizz}, Buzz: #{buzz}, FizzBuzz: #{fizzbuzz}"
''',
            story='El 15 nunca llega a ser FizzBuzz porque el 3 se lo come antes. Un bucle con el orden de los if al revés es un clásico.',
            bugs=1),
        hints=[
            'Un iterador sobre el rango `1..n` te entrega cada número; los contadores se crean antes del bucle.',
            'Pregunta primero por el múltiplo de 15, después por 3 y después por 5 con `if`/`elsif`, y suma uno al contador que corresponda.',
            'El residuo `i % 3 == 0` te dice si `i` es múltiplo de 3.',
        ]),
    "3.1": dict(
        piece=dict(layer='Modelo de datos', name='Colecciones de pedidos', why='Guarda y filtra listas de valores: el primer modelo para representar varios elementos a la vez.'),
        incident=dict(
            story='Soporte: al sumar un elemento a la lista nueva, el catálogo original amaneció con ese elemento también.',
            log='[1, 2, 3]\n[1, 2, 3]',
            code=r'''def con_inicio(lista, x)
  lista.unshift(x)
  lista
end

original = [2, 3]
nueva = con_inicio(original, 1)
p nueva
p original
''',
            options=[
                'unshift modifica el arreglo recibido en el mismo lugar, y nueva y original apuntan al mismo objeto; hay que construir un arreglo nuevo con [x] + lista.',
                'Los arreglos se copian al pasarlos a un método, pero la copia se sincroniza con el original.',
                'p imprime siempre el último valor asignado, sin importar la variable.',
                'unshift agrega el elemento al final, y por eso el orden queda raro.',
            ],
            correct=0,
            why='En Ruby los arreglos se pasan por referencia: `unshift` altera el objeto original. Devuelve uno nuevo con `[x] + lista` y la lista del llamador queda intacta.'),
        decide=dict(
            kind='edge',
            q='resumen(lista) devuelve [menor, mayor, suma]. Con una lista vacía, min y max dan nil y sum da 0. ¿Qué haces?',
            options=[
                'Devolver [0, 0, 0] para que siempre haya números.',
                'Dejar que devuelva [nil, nil, 0]: es lo que Ruby da y todos entienden que nil significa "sin dato".',
                'Lanzar un error porque una lista vacía no tiene resumen.',
                'Devolver [nil, nil, 0] y documentarlo, o lanzar ArgumentError si quien llama nunca debería pasar una lista vacía.',
            ],
            correct=3,
            why='Inventar 0 como menor o mayor miente: 0 podría ser un dato real. Un nil documentado es honesto; si en tu sistema una lista vacía es siempre un error de programación, falla rápido con ArgumentError.'),
        refactor=dict(
            story='Los tres métodos funcionan, pero recorren a mano lo que min, max y sum ya resuelven, y hay return y ifs por todos lados.',
            code=r'''def resumen(l)
  menor = l[0]
  mayor = l[0]
  suma = 0
  l.each do |n|
    if n < menor
      menor = n
    end
    if n > mayor
      mayor = n
    end
    suma = suma + n
  end
  return [menor, mayor, suma]
end

def pares(l)
  r = []
  l.each do |n|
    if n % 2 == 0
      r << n
    end
  end
  return r
end

def con_inicio(l, x)
  r = [x]
  l.each do |e|
    r << e
  end
  return r
end
''',
            smells=[
                'Buscar el menor y el mayor a mano con ifs.',
                'Un return en cada método y un if que rodea una sola línea.',
                'Copiar elemento por elemento un arreglo que se puede sumar.',
            ],
            rules=[
                ('Sin return', r"\breturn\b", 0, 0),
                ('Sin if al inicio de línea', r"(?m)^[ \t]*if\b", 0, 0),
                ('Usa min, max y sum', r"\.(?:min|max|sum)\b", 3, 3),
            ],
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
'''),
        predict=dict(
            code=r'''a = [1, 2, 3]
b = a
b << 4
c = a + [5]
puts a.inspect, c.inspect
puts a.first(2).inspect
puts a[-1], a[10].inspect
''',
            options=['[1, 2, 3, 4]\n[1, 2, 3, 4, 5]\n[1, 2]\n4\nnil', '[1, 2, 3]\n[1, 2, 3, 5]\n[1, 2]\n4\nnil', '[1, 2, 3, 4]\n[1, 2, 3, 4, 5]\n[1, 2]\n1\nnil', '[1, 2, 3, 4]\n[1, 2, 3, 4, 5]\n[1, 2]\n4\n0'],
            correct=0,
            why='`b = a` no copia el arreglo: `<<` lo modifica y `a` lo ve. En cambio `+` crea uno nuevo. Fuera de rango, un índice da `nil`, no un error.'),
        sabotage=dict(
            code=r'''def resumen(lista)
  [lista.max, lista.min, lista.sum]
end

def pares(lista)
  resultado = []
  lista.each do |n|
    resultado << n if n.odd?
  end
  resultado
end

def con_inicio(lista, x)
  lista + [x]
end
''',
            story='Tres duendes entraron al arreglo: uno intercambió mayor y menor, otro se quedó con los impares y el último puso el elemento al final.',
            bugs=3),
        hints=[
            'Los arrays ya traen `min`, `max` y `sum`; `even?` dice si un entero es par.',
            'Para no tocar la lista original, construye un array nuevo en vez de modificarla con `<<`.',
            '`[x] + lista` crea un array nuevo con `x` al principio.',
        ]),
    "3.2": dict(
        piece=dict(layer='Modelo de datos', name='Índice por clave', why='Usa hashes para contar y buscar por nombre, la estructura de casi cualquier registro del backend.'),
        incident=dict(
            story='Soporte: el conteo de préstamos explota con NoMethodError apenas aparece un título que nunca se había contado.',
            log="main.rb:4:in 'block in Object#contar_palabras': undefined method '+' for nil (NoMethodError)\n    conteo[palabra] += 1\n                    ^\n\tfrom main.rb:3:in 'Array#each'\n\tfrom main.rb:3:in 'Object#contar_palabras'\n\tfrom main.rb:9:in '<main>'",
            code=r'''def contar_palabras(texto)
  conteo = {}
  texto.downcase.split.each do |palabra|
    conteo[palabra] += 1
  end
  conteo
end

p contar_palabras("hola mundo hola")
''',
            options=[
                'each no puede modificar un hash mientras se recorre el arreglo de palabras.',
                'split devuelve nil cuando el texto tiene espacios repetidos.',
                'El hash nace vacío sin valor por defecto: para una clave nueva conteo[palabra] es nil, y nil + 1 no existe.',
                'El operador += no funciona con hashes; solo con variables sueltas.',
            ],
            correct=2,
            why='Un hash vacío devuelve nil para las claves que no existen. Créalo con `Hash.new(0)` para que toda clave nueva empiece en 0, o usa `tally`.'),
        decide=dict(
            kind="tradeoff",
            q='Para mas_frecuente, ¿qué haces cuando dos palabras empatan en número de apariciones?',
            options=[
                'Devolver la que apareció primero en el texto, siempre: es predecible y fácil de probar.',
                'Devolver una al azar, total ambas son igual de frecuentes.',
                'Devolver la que va primero en orden alfabético, aunque aparezca después en el texto.',
                'Devolver las dos en un arreglo, aunque el método prometa una sola palabra.',
            ],
            correct=0,
            why='Un desempate fijo vuelve el resultado predecible y las pruebas estables; los hashes de Ruby recuerdan el orden de inserción, así que sale gratis. Si el consumidor necesitara todas las empatadas, cambiaría el contrato y devolverías un arreglo.'),
        refactor=dict(
            story='El contador de palabras cuenta bien, pero cada signo de puntuación tiene su propio gsub y las ramas se multiplican.',
            code=r'''def contar_palabras(texto)
  t = texto.downcase
  t = t.gsub(".", "")
  t = t.gsub(",", "")
  t = t.gsub(";", "")
  t = t.gsub(":", "")
  t = t.gsub("!", "")
  t = t.gsub("?", "")
  t = t.gsub("¡", "")
  t = t.gsub("¿", "")
  lista = t.split(" ")
  res = {}
  lista.each do |p|
    if res.key?(p)
      res[p] = res[p] + 1
    else
      res[p] = 1
    end
  end
  return res
end

def mas_frecuente(texto)
  c = contar_palabras(texto)
  if c.empty?
    return nil
  else
    mejor = nil
    max = 0
    c.each do |k, v|
      if v > max
        max = v
        mejor = k
      end
    end
    return mejor
  end
end
''',
            smells=[
                'Nueve gsub casi idénticos para quitar signos uno a uno.',
                'Contar a mano con key? y un if/else, algo que Ruby ya trae resuelto.',
                'Nombres de una letra y return por todas partes.',
                'Un if con else que envuelve el cuerpo entero del método.',
            ],
            rules=[
                ('Sin else', r"(?m)^[ \t]*else\b", 0, 0),
                ('Sin each manual', r"\.each\b", 0, 0),
                ('Sin nombres de una letra', r"\b[a-z]\b", 0, 0),
                ('A lo sumo 8 líneas con código', r"(?m)^[ \t]*\S", 0, 8),
            ],
            solution=r'''SIGNOS = /[.,;:!?¡¿]/

def contar_palabras(texto)
  texto.downcase.gsub(SIGNOS, "").split.tally
end

def mas_frecuente(texto)
  contar_palabras(texto).max_by { |_, veces| veces }&.first
end
'''),
        predict=dict(
            code=r'''h = Hash.new(0)
h[:a] += 1
h[:b]
puts h.size
puts h[:z]
puts h.fetch(:z, "nada")
g = Hash.new { |hash, k| hash[k] = [] }
g[:x] << 1
puts g.keys.inspect
''',
            options=['2\n0\nnada\n[:x]', '1\nnil\nnada\n[:x]', '1\n0\nnada\n[:x]', '1\n0\nnil\n[:x]'],
            correct=2,
            why='Con `Hash.new(0)`, leer una clave ausente devuelve 0 pero no la guarda, así que el tamaño sigue en 1. `fetch` con valor por defecto no falla; el bloque de `Hash.new` sí guarda lo que crea.'),
        sabotage=dict(
            code=r'''def contar_palabras(texto)
  conteo = Hash.new
  texto.split.each do |palabra|
    conteo[palabra] += 1
  end
  conteo
end

def mas_frecuente(texto)
  contar_palabras(texto).min_by { |_palabra, veces| veces }.first
end
''',
            story='El hash perdió su valor inicial y tropezó con nil en la primera palabra. Los pocos que sobrevivieron dieron como ganador a la palabra más rara.',
            bugs=3),
        hints=[
            'Un hash con valor inicial 0 es ideal para contar.',
            'Limpia el texto antes de separarlo: minúsculas, quitar los signos y solo entonces `split`.',
            '`max_by` devuelve `nil` en una colección vacía: el operador `&.` evita el error al pedir `first`.',
        ]),
    "4.1": dict(
        piece=dict(layer='Lógica de negocio', name='Funciones de negocio', why='Empaqueta reglas en métodos con parámetros con nombre, para reutilizarlas desde cualquier parte.'),
        incident=dict(
            story='Soporte: el saludo de bienvenida sale con un hash pegado cuando el cliente elige otro saludo.',
            log='Hola, Ana!\n{saludo: "Buenas"}, Ana!',
            code=r'''def saludar(nombre, saludo = "Hola")
  "#{saludo}, #{nombre}!"
end

puts saludar("Ana")
puts saludar("Ana", saludo: "Buenas")
''',
            options=[
                'La interpolación #{} no admite dos variables en la misma cadena.',
                'saludo es un parámetro posicional opcional: Ruby mete `saludo: "Buenas"` entero, como un hash, en esa variable.',
                'puts imprime los hashes mal; hay que usar print para saludos.',
                'Falta convertir el saludo a cadena con to_s antes de interpolarlo.',
            ],
            correct=1,
            why='Sin los dos puntos en la definición, `saludo` no es un parámetro con nombre y recibe el hash completo. Defínelo como `saludo: "Hola"` para que `saludo: "Buenas"` funcione.'),
        decide=dict(
            kind="edge",
            q='primo?(n) recibe un número que viene de un formulario: puede ser 0, 1 o negativo. ¿Qué haces con esos casos?',
            code=r'''def primo?(n)
  # ¿qué pasa con n < 2?
end
''',
            options=[
                'Devolver false para todo n menor que 2: por definición no son primos y el método no se rompe.',
                'Lanzar una excepción con cualquier n menor que 2, para que el cliente se entere.',
                'Devolver true para el 1, que al fin y al cabo solo se divide por sí mismo.',
                'No tratarlos: el bucle ya se encarga de que salga lo correcto.',
            ],
            correct=0,
            why='Un predicado (método con ?) debe responder siempre true o false; los menores que 2 simplemente no son primos. Lanzar un error tendría sentido si primo? se usara para validar entradas que nunca deberían llegar así.'),
        refactor=dict(
            story='Los tres métodos funcionan, pero parecen escritos por alguien que cobra por línea.',
            code=r'''def saludar(nombre, saludo: "Hola")
  mensaje = ""
  mensaje = mensaje + saludo
  mensaje = mensaje + ", "
  mensaje = mensaje + nombre
  mensaje = mensaje + "!"
  return mensaje
end

def factorial(n)
  if n == 0
    return 1
  else
    r = 1
    i = 1
    while i <= n
      r = r * i
      i = i + 1
    end
    return r
  end
end

def primo?(n)
  if n < 2
    return false
  else
    i = 2
    while i < n
      if n % i == 0
        return false
      end
      i = i + 1
    end
    return true
  end
end
''',
            smells=[
                'El mensaje se arma pegando trozos uno por uno en lugar de interpolar.',
                'Contadores manuales con while donde Ruby ofrece rangos y métodos de colección.',
                'return por todas partes, incluso donde la última expresión ya es el resultado.',
                'if con else que envuelve todo el cuerpo en lugar de resolver el caso especial primero.',
            ],
            rules=[
                ('Sin else', r"(?m)^[ \t]*else\b", 0, 0),
                ('Sin while', r"\bwhile\b", 0, 0),
                ('Sin return explícito', r"\breturn\b", 0, 0),
                ('A lo sumo 10 líneas con código', r"(?m)^[ \t]*\S", 0, 10),
            ],
            solution=r'''def saludar(nombre, saludo: "Hola")
  "#{saludo}, #{nombre}!"
end

def factorial(n)
  (1..n).reduce(1, :*)
end

def primo?(n)
  n >= 2 && (2..Integer.sqrt(n)).none? { |d| (n % d).zero? }
end
'''),
        predict=dict(
            code=r'''def f(a, b = a * 2, *rest, k: 1)
  [a, b, rest, k]
end
p f(1)
p f(1, 2, 3, 4, k: 9)
def g(x)
  x << "!"
end
s = "hola"
g(s)
puts s
''',
            options=['[1, 2, [], 1]\n[1, 2, [3, 4], 9]\nhola!', '[1, 2, [], 1]\n[1, 2, [3, 4], 9]\nhola', '[1, nil, [], 1]\n[1, 2, [3, 4], 9]\nhola!', '[1, 2, [], 1]\n[1, 2, 3, 4, 9]\nhola!'],
            correct=0,
            why='Un parámetro opcional puede usar valores anteriores (b vale el doble de a). El resto se junta en un arreglo y `k:` se pasa por nombre. Además `<<` modifica el string original: Ruby pasa referencias.'),
        sabotage=dict(
            code=r'''def saludar(nombre, saludo: "Hola")
  "#{saludo} #{nombre}!"
end

def factorial(n)
  return 0 if n <= 1
  n * factorial(n - 1)
end

def primo?(n)
  return false if n < 1
  (2..Math.sqrt(n)).none? { |d| n % d == 0 }
end
''',
            story='El factorial de 5 ahora siempre da cero, el 1 resultó ser primo y a Ana le gritan Hola sin coma. Un trío de errores dignos de una comedia.',
            bugs=3),
        hints=[
            'Los argumentos con nombre se declaran como `saludo: "Hola"`.',
            'factorial se llama a sí mismo con un número menor; primo? descarta los menores que 2 y prueba divisores.',
            'Para `primo?` basta probar divisores hasta la raíz cuadrada del número.',
        ]),
    "4.2": dict(
        piece=dict(layer='Validación', name='Normalizador de texto', why='Limpia y compara textos antes de aceptarlos, como hace un formulario con nombres y correos.'),
        incident=dict(
            story='Soporte: el verificador dice que "Anita lava la tina" no es un palíndromo, y la tina está ofendida.',
            log='false',
            code=r'''def palindromo?(texto)
  limpio = texto.gsub(/[^A-Za-z0-9]/, "")
  limpio == limpio.reverse
end

p palindromo?("Anita lava la tina")
''',
            options=[
                'reverse no funciona con textos que contienen espacios.',
                'gsub elimina las vocales además de los signos.',
                'El método devuelve nil porque falta un return explícito.',
                'La comparación distingue mayúsculas: "Anitalavalatina" invertida es "anitalavalatinA", y A no es igual a a; falta pasar a minúsculas.',
            ],
            correct=3,
            why='`==` entre textos distingue mayúsculas de minúsculas, así que la A inicial no coincide con la a final. Aplica `texto.downcase` antes de limpiar.'),
        decide=dict(
            kind='tradeoff',
            q='Para contar_vocales, ¿cómo tratas las letras con tilde como á o é?',
            options=[
                'Contarlas como vocales normalizando antes el texto (por ejemplo con unicode_normalize) y quitando las marcas, y documentarlo.',
                'Ignorarlas: el enunciado dice a, e, i, o, u y punto.',
                'Contarlas dos veces, porque ocupan más bytes.',
                'Rechazar cualquier texto que tenga tildes con un error.',
            ],
            correct=0,
            why='En español "murciélago" tiene cinco vocales y un usuario esperaría ese resultado; normalizar es poco código. Si el contrato fuera estrictamente las cinco letras sin acento (por ejemplo, para un juego de palabras en inglés), ignorarlas sería válido.'),
        refactor=dict(
            story='Los tres métodos aprueban, pero recorren letra por letra, tienen cadenas de || y devuelven booleanos con if/else.',
            code=r'''def palindromo?(t)
  l = t.downcase
  r = ""
  l.each_char do |c|
    if (c >= "a" && c <= "z") || (c >= "0" && c <= "9")
      r = r + c
    end
  end
  if r == r.reverse
    return true
  else
    return false
  end
end

def titulo(t)
  p = t.split(" ")
  r = []
  p.each do |w|
    r << w[0].upcase + w[1..-1].downcase
  end
  return r.join(" ")
end

def contar_vocales(t)
  n = 0
  t.downcase.each_char do |c|
    if c == "a" || c == "e" || c == "i" || c == "o" || c == "u"
      n = n + 1
    end
  end
  return n
end
''',
            smells=[
                'Recorrer letra por letra lo que gsub, capitalize y count resuelven en una línea.',
                'if/else que devuelve true o false en vez de la comparación misma.',
                'Una cadena de || para listar las vocales.',
            ],
            rules=[
                ('Sin return', r"\breturn\b", 0, 0),
                ('Sin each_char', r"\beach_char\b", 0, 0),
                ('Sin else', r"(?m)^[ \t]*else\b", 0, 0),
                ('A lo sumo 10 líneas con código', r"(?m)^[ \t]*\S", 0, 10),
            ],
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
'''),
        predict=dict(
            code=r'''s = "Hola Mundo"
puts s.sub("o", "0")
puts s.gsub("o", "0")
puts s[1..3]
puts s.index("M")
puts s.tr("a-y", "b-z")
puts "a-b-c".split("-", 2).inspect
''',
            options=['H0la Mund0\nH0la Mund0\nola\n5\nHpmb Mvoep\n["a", "b-c"]', 'H0la Mundo\nH0la Mund0\nola\n5\nHpmb Mvoep\n["a", "b-c"]', 'H0la Mundo\nH0la Mund0\nol\n4\nHpmb Mvoep\n["a", "b-c"]', 'H0la Mundo\nH0la Mund0\nola\n5\nHpmb Mvoep\n["a", "b", "c"]'],
            correct=1,
            why='`sub` cambia solo la primera coincidencia y `gsub` todas. El rango `1..3` incluye ambos extremos ("ola"). Con `split("-", 2)` se corta como máximo en dos partes.'),
        sabotage=dict(
            code=r'''def palindromo?(texto)
  limpio = texto.downcase.gsub(/[^a-z0-9]/, " ")
  limpio == limpio.reverse
end

def titulo(texto)
  texto.split.map(&:upcase).join(" ")
end

def contar_vocales(texto)
  texto.downcase.count("aeio")
end
''',
            story='La limpieza dejó espacios por todas partes, los títulos salieron gritando en mayúsculas y la letra u fue expulsada de las vocales.',
            bugs=3),
        hints=[
            '`downcase` y `gsub` con una expresión regular ayudan a limpiar el texto.',
            'Palíndromo: deja solo letras y dígitos y compáralo con su reverso. Título: separa en palabras, transforma cada una y vuelve a unir.',
            '`capitalize` pone la primera letra en mayúscula y el resto en minúscula.',
        ]),
    "5.1": dict(
        piece=dict(layer='Lógica de negocio', name='Bloques y lambdas', why='Pasa comportamiento como argumento, para que cada regla de negocio se pueda enchufar y cambiar.'),
        incident=dict(
            story='Soporte: aplicar con una lambda ya hecha lanza un error de argumentos, aunque la lambda recibe uno solo.',
            log="main.rb:1:in 'aplicar': wrong number of arguments (given 2, expected 1) (ArgumentError)\n\tfrom main.rb:6:in '<main>'",
            code=r'''def aplicar(valor, &bloque)
  bloque.call(valor)
end

doble = ->(x) { x * 2 }
puts aplicar(5, doble)
''',
            options=[
                'Las lambdas no se pueden llamar con call dentro de un método.',
                'El parámetro &bloque solo acepta procs, nunca lambdas.',
                'La lambda se pasó como segundo argumento normal, pero aplicar espera un bloque: hay que pasarla con &doble.',
                'x * 2 no está definido para enteros dentro de una lambda.',
            ],
            correct=2,
            why='Un bloque se pasa fuera de los paréntesis o con `&`. Escrito así, `doble` cuenta como un argumento más y el método recibe dos. Llama `aplicar(5, &doble)`.'),
        decide=dict(
            kind='tradeoff',
            q='Necesitas una función que se pasa de un lado a otro y se guarda para después. ¿Qué usas, lambda o bloque?',
            options=[
                'Siempre bloque: es más corto y cubre cualquier caso.',
                'Una lambda: es un objeto que puedes guardar en una variable, pasar y llamar después; el bloque vive solo durante la llamada al método.',
                'Un método con def global, porque los demás se olvidan.',
                'Un proc sin parámetros para no tener que revisar la cantidad de argumentos.',
            ],
            correct=1,
            why='Una lambda es un valor que viaja y se reutiliza (y exige el número exacto de argumentos). Para un uso inmediato dentro de un solo método, el bloque es más simple y legible; cambiaría la decisión.'),
        refactor=dict(
            story='Los tres métodos pasan, pero repetir usa un while con contador, el multiplicador tiene un return extra y aplicar guarda un resultado para devolverlo.',
            code=r'''def repetir(n)
  i = 1
  while i <= n
    yield(i)
    i = i + 1
  end
end

def crear_multiplicador(f)
  m = lambda do |x|
    return x * f
  end
  return m
end

def aplicar(v, &b)
  r = b.call(v)
  return r
end
''',
            smells=[
                'Un while con contador manual para recorrer un rango.',
                'return explícito en todas partes, incluso dentro de la lambda.',
                'Variables temporales que solo se devuelven.',
            ],
            rules=[
                ('Sin while', r"\bwhile\b", 0, 0),
                ('Sin return', r"\breturn\b", 0, 0),
                ('A lo sumo 9 líneas con código', r"(?m)^[ \t]*\S", 0, 9),
            ],
            solution=r'''def repetir(n)
  (1..n).each { |i| yield i }
end

def crear_multiplicador(factor)
  ->(x) { x * factor }
end

def aplicar(valor, &bloque)
  bloque.call(valor)
end
'''),
        predict=dict(
            code=r'''l = ->(x) { return x * 2 }
pr = Proc.new { |x, y| "#{x}-#{y}" }
puts pr.call(1)
puts pr.call(1, 2, 3)
puts l.call(4)
puts l.arity, pr.arity
''',
            options=['1-nil\n1-2\n8\n1\n2', '1-\n1-2-3\n8\n1\n2', '1-\n1-2\n8\n2\n2', '1-\n1-2\n8\n1\n2'],
            correct=3,
            why='Un `Proc` es flexible con los argumentos: lo que falta es `nil` (que en el texto queda vacío) y lo que sobra se ignora. Una lambda, en cambio, exige la cantidad exacta.'),
        sabotage=dict(
            code=r'''def repetir(n)
  (1...n).each { |i| yield i }
end

def crear_multiplicador(factor)
  ->(x) { x + factor }
end

def aplicar(valor, &bloque)
  bloque.call(valor)
end
''',
            story='El bloque se saltó la última vuelta y el multiplicador, decepcionado con su nombre, empezó a sumar. Los clientes pidieron un reembolso en 4 + 4.',
            bugs=2),
        hints=[
            'Un método con `yield` ejecuta el bloque que le pasan.',
            'Una lambda recuerda el `factor` del método donde nació; eso se llama clausura.',
            'Recibir el bloque con `&bloque` lo convierte en un objeto al que le puedes hacer `call`.',
        ]),
    "5.2": dict(
        piece=dict(layer='Modelo de datos', name='Consultas sobre datos', why='Filtra, ordena y agrupa colecciones de hashes: las consultas que responde el backend.'),
        incident=dict(
            story='Soporte: el reporte de la tienda se cae el primer día del mes, cuando todavía no hay productos cargados.',
            log="Teclado\nmain.rb:2:in 'Object#mas_caro': undefined method '[]' for nil (NoMethodError)\n  productos.max_by { |p| p[:precio] }[:nombre]\n                                     ^^^^^^^^^\n\tfrom main.rb:6:in '<main>'",
            code=r'''def mas_caro(productos)
  productos.max_by { |p| p[:precio] }[:nombre]
end

puts mas_caro([{ nombre: "Teclado", precio: 30 }])
puts mas_caro([])
''',
            options=[
                'max_by pasa el hash completo al bloque y no el producto.',
                'max_by sobre una lista vacía devuelve nil y luego se le pide [:nombre] a nil; falta cubrir el caso sin productos.',
                'Las claves de un hash no pueden ser símbolos dentro de un bloque.',
                'El método debería usar sort_by y luego last, porque max_by está obsoleto.',
            ],
            correct=1,
            why='`[].max_by { ... }` devuelve nil, y `nil[:nombre]` lanza NoMethodError. Protege con `producto && producto[:nombre]` o con `&.`.'),
        decide=dict(
            kind='edge',
            q='por_categoria recibe productos sin la clave :categoria. ¿Qué haces con ellos?',
            options=[
                'Descartarlos en silencio: sin categoría no hay dónde ponerlos.',
                'Lanzar un error y no mostrar ninguna categoría hasta que se arregle el dato.',
                'Agruparlos bajo una categoría explícita como :sin_categoria, para que se vean y no se pierdan.',
                'Agruparlos bajo nil, que es lo que group_by hace sin que escribas nada.',
            ],
            correct=2,
            why='Perder datos en silencio esconde el problema, y una clave nil es confusa de consumir. Una categoría explícita los hace visibles. Si el dato debe ser obligatorio, mejor validarlo al cargar el producto.'),
        refactor=dict(
            story='Las cuatro funciones devuelven lo correcto, pero recorren listas a mano, acumulan en variables de una letra y usan return en cada una.',
            code=r'''def nombres_baratos(ps, tope)
  r = []
  ps.each do |p|
    if p[:precio] <= tope
      r << p[:nombre]
    end
  end
  return r.sort
end

def total(ps)
  t = 0
  ps.each do |p|
    t = t + p[:precio]
  end
  return t
end

def por_categoria(ps)
  h = {}
  ps.each do |p|
    if h[p[:categoria]] == nil
      h[p[:categoria]] = []
    end
    h[p[:categoria]] << p[:nombre]
  end
  return h
end

def mas_caro(ps)
  if ps.empty?
    return nil
  end
  m = ps[0]
  ps.each do |p|
    if p[:precio] > m[:precio]
      m = p
    end
  end
  return m[:nombre]
end
''',
            smells=[
                'Bucles each manuales que acumulan lo que select, sum, group_by y max_by ya hacen.',
                'return y variables de una letra en todas partes.',
                'Un if para crear la lista de cada categoría.',
            ],
            rules=[
                ('Sin each manual', r"\.each\b", 0, 0),
                ('Sin return', r"\breturn\b", 0, 0),
                ('A lo sumo 14 líneas con código', r"(?m)^[ \t]*\S", 0, 14),
            ],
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
'''),
        predict=dict(
            code=r'''n = [3, 1, 2]
puts n.map { |x| x * 2 }.inspect
puts n.select(&:odd?).inspect
puts n.reduce(:+)
puts n.sort.reverse.first
puts n.each_with_index.map { |x, i| x * i }.inspect
puts n.partition { |x| x > 1 }.inspect
''',
            options=['[6, 2, 4]\n[3, 1]\n6\n3\n[0, 1, 4]\n[[3, 2], [1]]', '[6, 2, 4]\n[3, 1]\n6\n3\n[0, 1, 4]\n[[3], [1, 2]]', '[2, 6, 4]\n[3, 1]\n6\n3\n[0, 1, 4]\n[[3, 2], [1]]', '[6, 2, 4]\n[3, 1]\n6\n3\n[3, 2, 6]\n[[3, 2], [1]]'],
            correct=0,
            why='`map` y `select` conservan el orden original del arreglo. `reduce(:+)` suma, `each_with_index` da el índice (0, 1, 2) y `partition` separa en dos listas: los que cumplen y los que no.'),
        sabotage=dict(
            code=r'''def nombres_baratos(productos, tope)
  productos.select { |p| p[:precio] < tope }.map { |p| p[:nombre] }
end

def total(productos)
  productos.sum { |p| p[:precio] }
end

def por_categoria(productos)
  productos.group_by { |p| p[:categoria] }
           .transform_values { |lista| lista.map { |p| p[:nombre] } }
end

def mas_caro(productos)
  productos.min_by { |p| p[:precio] }[:nombre]
end
''',
            story='El catálogo dejó fuera al producto que cuesta justo el tope, perdió el orden alfabético y coronó como más caro al más barato.',
            bugs=3),
        hints=[
            'Enumerable: `select` filtra, `map` transforma y `sum` acumula.',
            'Para agrupar usa `group_by` y después transforma los valores; con una lista vacía `max_by` devuelve `nil`.',
            '`transform_values` cambia los valores de un hash sin tocar las claves.',
        ]),
    "6.1": dict(
        piece=dict(layer='Modelo de datos', name='Entidad Cuenta', why='Modela una cuenta como objeto con estado protegido y operaciones que validan sus propias reglas.'),
        incident=dict(
            story='Soporte: el cliente Ana retiró 150 de una cuenta con 100 y ahora su saldo muestra números rojos que nadie autorizó.',
            log='true\nCuenta de Ana: $-50',
            code=r'''class CuentaBancaria
  attr_reader :titular, :saldo

  def initialize(titular, saldo = 0)
    @titular = titular
    @saldo = saldo
  end

  def retirar(monto)
    return false if monto <= 0
    @saldo -= monto
    true
  end

  def to_s
    "Cuenta de #{@titular}: $#{@saldo}"
  end
end

cuenta = CuentaBancaria.new("Ana", 100)
p cuenta.retirar(150)
puts cuenta
''',
            options=[
                'attr_reader permite modificar el saldo desde fuera y por eso baja de cero.',
                'El método retirar resta sin comprobar si alcanza el saldo, solo valida que el monto sea positivo.',
                'to_s calcula el saldo otra vez y se equivoca de signo.',
                'initialize guarda el saldo como texto, y por eso la resta se comporta distinto.',
            ],
            correct=1,
            why='`retirar` valida que el monto sea positivo, pero nunca compara con el saldo: devuelve true y deja la cuenta en negativo. Agrega `monto > @saldo` a la condición de rechazo.'),
        decide=dict(
            kind='tradeoff',
            q='retirar recibe un monto inválido o mayor al saldo. ¿Cómo lo comunicas: devuelves false o lanzas una excepción?',
            options=[
                'Devolver true o false, como pide el enunciado: es simple y quien llama decide qué hacer con el resultado.',
                'Siempre lanzar una excepción: devolver false se puede ignorar por descuido.',
                'Devolver nil, que también es falso y no hace ruido.',
                'Imprimir un mensaje dentro del método y devolver true igual.',
            ],
            correct=0,
            why='Un false es un resultado esperable y barato de manejar en un caso común como "no alcanza". Una excepción conviene cuando ignorar el error sería peligroso (dinero real) o cuando falla en muchas capas; ahí cambiaría la decisión.'),
        refactor=dict(
            story='La cuenta bancaria pasa todas las pruebas, pero los lectores y la validación están escritos a la larga, con ifs anidados y return por todos lados.',
            code=r'''class CuentaBancaria
  def initialize(titular, saldo = 0)
    @titular = titular
    @saldo = saldo
  end

  def titular
    return @titular
  end

  def saldo
    return @saldo
  end

  def depositar(monto)
    if monto > 0
      @saldo = @saldo + monto
      return true
    else
      return false
    end
  end

  def retirar(monto)
    if monto > 0
      if monto <= @saldo
        @saldo = @saldo - monto
        return true
      else
        return false
      end
    else
      return false
    end
  end

  def to_s
    return "Cuenta de " + @titular.to_s + ": $" + @saldo.to_s
  end
end
''',
            smells=[
                'Lectores escritos a mano que attr_reader genera solos.',
                'if/else anidados que devuelven true o false.',
                'Textos armados con + y to_s.',
            ],
            rules=[
                ('Usa attr_reader', r"\battr_reader\b", 1, 1),
                ('Sin else', r"(?m)^[ \t]*else\b", 0, 0),
                ('Sin return al final', r"(?m)^[ \t]*return (?:true|false)\b[ \t]*$", 0, 0),
                ('Sin to_s manual', r"\.to_s\b", 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''class C
  attr_accessor :v
  def initialize
    @v = 1
  end
  def dup_v
    v = 5
    self.v = v + @v
    @v
  end
end
c = C.new
puts c.dup_v
puts c.v
puts c.instance_variables.inspect
puts c.respond_to?(:v=)
''',
            options=['1\n6\n[:@v]\ntrue', '6\n1\n[:v]\ntrue', '6\n6\n[:@v]\nfalse', '6\n6\n[:@v]\ntrue'],
            correct=3,
            why='Dentro de un método, `v = 5` crea una variable local y no toca el atributo. Para usar el setter hay que escribir `self.v =`. Por eso `@v` pasa a valer 6 con `self.v = 5 + 1`.'),
        sabotage=dict(
            code=r'''class CuentaBancaria
  attr_reader :titular, :saldo

  def initialize(titular, saldo = 0)
    @titular = titular
    @saldo = saldo
  end

  def depositar(monto)
    return false if monto < 0
    @saldo += monto
    true
  end

  def retirar(monto)
    return false if monto <= 0 || monto >= @saldo
    @saldo -= monto
    true
  end

  def to_s
    "Cuenta de #{@titular}: #{@saldo}$"
  end
end
''',
            story='El banco aceptó depósitos de cero y le negó a una clienta retirar todo lo suyo, porque faltaba un igual, o sobraba otro. Y el signo de dinero se mudó al final.',
            bugs=3),
        hints=[
            'Las variables de instancia empiezan con `@` y `attr_reader` crea solo el lector.',
            'Cada método valida el monto antes de cambiar el saldo y devuelve `true` o `false`.',
            'Un retiro es válido solo si el monto es positivo y no supera el saldo.',
        ]),
    "6.2": dict(
        piece=dict(layer='Modelo de datos', name='Herencia y módulos', why='Comparte comportamiento entre entidades con módulos y herencia, sin copiar y pegar código.'),
        incident=dict(
            story='Soporte: Rex se presenta sin nombre: la línea sale como " dice Guau" y el perro queda anónimo.',
            log=' dice Guau',
            code=r'''class Animal
  attr_reader :nombre

  def initialize(nombre)
    @nombre = nombre
  end
end

class Perro < Animal
  def initialize(nombre, raza)
    @raza = raza
  end

  def presentar
    "#{nombre} dice Guau"
  end
end

puts Perro.new("Rex", "Labrador").presentar
''',
            options=[
                'attr_reader no funciona en clases que tienen subclases.',
                'presentar necesita self.nombre con self explícito para leer el atributo.',
                'La herencia solo copia los métodos, no las variables de instancia, así que Perro nunca las recibe.',
                'El initialize de Perro reemplaza al de Animal y no llama a super, así que @nombre nunca se asigna.',
            ],
            correct=3,
            why='Al redefinir `initialize` en la subclase, el del padre ya no corre. Llama `super(nombre)` dentro del de Perro para que Animal guarde el nombre.'),
        decide=dict(
            kind='tradeoff',
            q='Perro y Gato comparten el método presentar. ¿Dónde lo defines: en Animal, en un módulo (Presentable) o duplicado?',
            options=[
                'Duplicado en cada clase: así cada animal es independiente y nadie rompe a los demás.',
                'Siempre en Animal: la herencia lo resuelve todo y los módulos complican.',
                'En una clase Util con un método de clase que reciba el animal.',
                'En un módulo incluido: si la capacidad de presentarse la necesitan clases que no son animales, el módulo se comparte sin forzar herencia.',
            ],
            correct=3,
            why='Un módulo expresa "sabe presentarse" y se puede mezclar en cualquier clase. Si solo los animales lo usaran y siempre fueran una familia, ponerlo en Animal sería igual de válido y más sencillo.'),
        refactor=dict(
            story='Los animales hablan bien, pero presentar está copiado en tres sitios y cada método lleva return y concatenaciones.',
            code=r'''module Presentable
  def presentar
    return nombre + " dice " + hablar
  end
end

class Animal
  include Presentable

  def initialize(nombre)
    @nombre = nombre
  end

  def nombre
    return @nombre
  end

  def hablar
    return "..."
  end
end

class Perro < Animal
  def hablar
    return "Guau"
  end

  def presentar
    return nombre + " dice " + hablar
  end
end

class Gato < Animal
  def hablar
    return "Miau"
  end

  def presentar
    return nombre + " dice " + hablar
  end
end
''',
            smells=[
                'El mismo método presentar escrito tres veces.',
                'Un lector a mano que attr_reader genera solo.',
                'return y concatenaciones con + en todas partes.',
            ],
            rules=[
                ('Un solo presentar', r"\bdef presentar\b", 1, 1),
                ('Usa attr_reader', r"\battr_reader\b", 1, 1),
                ('Sin return', r"\breturn\b", 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''module M
  def hi
    "M" + (defined?(super) ? super : "")
  end
end
class A
  def hi
    "A"
  end
end
class B < A
  include M
  def hi
    "B" + super
  end
end
puts B.new.hi
puts B.ancestors.first(3).inspect
''',
            options=['BAM\n[B, M, A]', 'BMA\n[B, A, M]', 'BMA\n[B, M, A]', 'BA\n[B, M, A]'],
            correct=2,
            why='Al incluir un módulo, Ruby lo coloca entre la clase y su padre: la cadena es B, M, A. Cada `super` sube un escalón y el resultado se va armando: B, M y A.'),
        sabotage=dict(
            code=r'''module Presentable
  def presentar
    "#{nombre} dice #{nombre}"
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
    "Guau"
  end
end
''',
            story='El gato empezó a ladrar y todos los animales repiten su propio nombre en lugar de su sonido. El veterinario renunció.',
            bugs=2),
        hints=[
            'Un módulo se mezcla en una clase con `include`.',
            'Las hijas redefinen `hablar`; el módulo usa `nombre` y `hablar` sin saber de quién son.',
            'Solo `Animal` incluye el módulo; `Perro` y `Gato` lo reciben por herencia.',
        ]),
    "7.1": dict(
        piece=dict(layer='Validación', name='Manejo de errores', why='Frena los datos raros en la puerta y explica qué estuvo mal, sin que el servicio se desplome.'),
        incident=dict(
            story='Soporte: si alguien teclea letras en el campo de edad, el registro se corta con una pantalla roja de error.',
            log='42\n<internal:kernel>:288:in \'Kernel#Integer\': invalid value for Integer(): "abc" (ArgumentError)\n\tfrom main.rb:2:in \'Object#a_entero\'\n\tfrom main.rb:8:in \'<main>\'',
            code=r'''def a_entero(texto)
  Integer(texto)
rescue TypeError
  nil
end

puts a_entero("42").inspect
puts a_entero("abc").inspect
''',
            options=[
                'Integer() no sirve para convertir textos; hay que usar to_i siempre.',
                'Un método no puede tener rescue sin un begin explícito.',
                'El rescue atrapa TypeError, pero un texto que no es número lanza ArgumentError: nadie lo captura y el error sube.',
                'Falta un ensure para que el nil se devuelva de todos modos.',
            ],
            correct=2,
            why='Rescatar la clase equivocada es como poner una red para pájaros y pescar peces. Integer("abc") lanza ArgumentError: cambia el rescue a `rescue ArgumentError` para devolver nil.'),
        decide=dict(
            kind="tradeoff",
            q='retirar(saldo, monto) recibe un monto mayor que el saldo. ¿Cómo avisas del problema?',
            options=[
                'Lanzar SaldoInsuficiente, un error propio: quien llama decide qué hacer y no puede ignorarlo por descuido.',
                'Devolver false y esperar que quien llama revise el valor de retorno.',
                'Imprimir "saldo insuficiente" con puts y seguir como si nada.',
                'Devolver el saldo sin cambios en silencio, para no asustar al cliente.',
            ],
            correct=0,
            why='Un error propio es explícito, se puede atrapar por su clase y no se pierde si alguien olvida revisar el retorno. Un false o un nil serían razonables si la operación fallida fuera algo normal y esperado, no una excepción.'),
        refactor=dict(
            story='Las tres validaciones funcionan, pero cada una tiene más ceremonia que una boda.',
            code=r'''class SaldoInsuficiente < StandardError
end

def dividir(a, b)
  if b == 0
    raise ArgumentError, "No se puede dividir entre cero"
  else
    resultado = a / b
    return resultado
  end
end

def a_entero(texto)
  begin
    x = Integer(texto)
    return x
  rescue ArgumentError
    return nil
  end
end

def retirar(saldo, monto)
  if monto > saldo
    raise SaldoInsuficiente, "Saldo insuficiente"
  else
    nuevo = saldo - monto
    return nuevo
  end
end
''',
            smells=[
                'if con else donde bastaría una cláusula de guarda al inicio.',
                'Variables intermedias que solo existen para hacer return.',
                'begin/end dentro de un método que ya puede tener su propio rescue.',
            ],
            rules=[
                ('Sin else', r"(?m)^[ \t]*else\b", 0, 0),
                ('Sin return explícito', r"\breturn\b", 0, 0),
                ('Sin begin', r"\bbegin\b", 0, 0),
                ('A lo sumo 14 líneas con código', r"(?m)^[ \t]*\S", 0, 14),
            ],
            solution=r'''class SaldoInsuficiente < StandardError; end

def dividir(a, b)
  raise ArgumentError, "No se puede dividir entre cero" if b.zero?
  a / b
end

def a_entero(texto)
  Integer(texto)
rescue ArgumentError
  nil
end

def retirar(saldo, monto)
  raise SaldoInsuficiente, "Saldo insuficiente" if monto > saldo
  saldo - monto
end
'''),
        predict=dict(
            code=r'''def f
  yield
rescue ZeroDivisionError => e
  puts "rescued #{e.message}"
  :rescued
else
  :ok
ensure
  puts "ensure"
end
p f { 1 / 0 }
p f { 1 }
puts Integer("12") + 1
puts((Integer("x") rescue "bad"))
''',
            options=['ensure\nrescued divided by 0\n:rescued\nensure\n:ok\n13\nbad', 'rescued divided by 0\nensure\n:rescued\nensure\n:ok\n13\nbad', 'rescued divided by 0\nensure\n:rescued\n:ok\n13\nbad', 'rescued divided by 0\nensure\n:rescued\nensure\n:ok\n13\nx'],
            correct=1,
            why='El `ensure` siempre corre antes de entregar el valor del método, así que se imprime antes que el resultado de `p`. En el segundo caso no hubo error: se ejecuta `else` y devuelve `:ok`.'),
        sabotage=dict(
            code=r'''class SaldoInsuficiente < StandardError; end

def dividir(a, b)
  raise ArgumentError, "No se puede dividir entre cero" if b == 1
  a / b
end

def a_entero(texto)
  Integer(texto)
rescue TypeError
  nil
end

def retirar(saldo, monto)
  raise SaldoInsuficiente, "Saldo insuficiente" if monto >= saldo
  saldo - monto
end
''',
            story='El validador revisó si dividías entre uno, no entre cero. Cuando por fin cayó el ZeroDivisionError, nadie lo estaba esperando.',
            bugs=3),
        hints=[
            '`raise` lanza el error y `rescue` lo atrapa.',
            '`Integer(texto)` lanza `ArgumentError` si el texto no es un número: atrápalo y devuelve `nil`.',
            'Un error propio se define como una clase que hereda de `StandardError`.',
        ]),
    "7.2": dict(
        piece=dict(layer='Modelo de datos', name='Estructuras ligeras', why='Define registros con Struct y los consulta, un modelo de datos compacto para el backend.'),
        incident=dict(
            story='Soporte: crear usuarios desde el formulario de registro lanza un error de argumentos, aunque se pasan nombre y rol.',
            log='main.rb:3:in \'Struct#initialize\': wrong number of arguments (given 2, expected 0) (ArgumentError)\nana = Usuario.new("Ana", :admin)\n                  ^^^^^^^^^^^^^\n\tfrom main.rb:3:in \'Usuario.new\'\n\tfrom main.rb:3:in \'<main>\'',
            code=r'''Usuario = Struct.new(:nombre, :rol, keyword_init: true)

ana = Usuario.new("Ana", :admin)
puts ana.nombre
''',
            options=[
                'Struct no permite campos llamados nombre ni rol por ser palabras reservadas.',
                'Los símbolos como :admin no se pueden pasar como argumentos de un Struct.',
                'Falta definir initialize dentro del Struct antes de usar new.',
                'Con keyword_init: true el Struct solo acepta argumentos con nombre, así que new("Ana", :admin) lanza ArgumentError; hay que escribir Usuario.new(nombre: "Ana", rol: :admin).',
            ],
            correct=3,
            why='`keyword_init: true` obliga a nombrar cada campo en la llamada. Escribe `Usuario.new(nombre: "Ana", rol: :admin)`.'),
        decide=dict(
            kind='tradeoff',
            q='¿Struct o una clase normal con attr_accessor y initialize para un Punto o un Usuario?',
            options=[
                'Siempre clase normal: es la forma "seria" de hacer objetos.',
                'Struct mientras sea un contenedor de datos con poca lógica: trae ==, to_a e inspect gratis; una clase normal cuando haya reglas, estado privado o mucha conducta.',
                'Siempre Struct, hasta para clases con mucha lógica y estado interno.',
                'Un hash, que es más flexible y no necesita declarar nada.',
            ],
            correct=1,
            why='Struct ahorra código repetitivo en datos simples. Cuando el objeto tiene invariantes, campos privados o comportamiento importante, una clase da más control. Para datos inmutables también existe Data.define.'),
        refactor=dict(
            story='Punto, Usuario y los dos filtros funcionan, pero distancia_a hace la cuenta paso a paso y las listas se filtran a mano.',
            code=r'''Punto = Struct.new(:x, :y) do
  def distancia_a(otro)
    dx = x - otro.x
    dy = y - otro.y
    cuadrado_dx = dx * dx
    cuadrado_dy = dy * dy
    suma = cuadrado_dx + cuadrado_dy
    return Math.sqrt(suma)
  end
end

Usuario = Struct.new(:nombre, :rol, keyword_init: true)

def nombres(lista)
  r = []
  lista.each do |u|
    r << u.nombre
  end
  return r
end

def admins(lista)
  r = []
  lista.each do |u|
    if u.rol == :admin
      r << u
    end
  end
  return r
end
''',
            smells=[
                'Una cuenta de distancia partida en seis variables temporales.',
                'Recorridos each que acumulan lo que map y select ya hacen.',
                'return y variables de una letra.',
            ],
            rules=[
                ('Sin each manual', r"\.each\b", 0, 0),
                ('Sin return', r"\breturn\b", 0, 0),
                ('A lo sumo 14 líneas con código', r"(?m)^[ \t]*\S", 0, 14),
            ],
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
'''),
        predict=dict(
            code=r'''P = Struct.new(:x, :y)
a = P.new(1, 2)
b = P.new(1, 2)
puts a == b
puts a.equal?(b)
puts :a.object_id == :a.object_id
puts "a".object_id == "a".object_id
x, y = *a
puts x + y
puts a.to_a.inspect
''',
            options=['true\ntrue\ntrue\nfalse\n3\n[1, 2]', 'false\nfalse\ntrue\nfalse\n3\n[1, 2]', 'true\nfalse\ntrue\ntrue\n3\n[1, 2]', 'true\nfalse\ntrue\nfalse\n3\n[1, 2]'],
            correct=3,
            why='Un `Struct` compara por valor (`==` da true) pero son dos objetos distintos (`equal?` da false). Un símbolo es siempre el mismo objeto; en cambio cada texto literal crea uno nuevo.'),
        sabotage=dict(
            code=r'''Punto = Struct.new(:x, :y) do
  def distancia_a(otro)
    Math.sqrt((x - otro.x) + (y - otro.y))
  end
end

Usuario = Struct.new(:nombre, :rol, keyword_init: true)

def nombres(lista)
  lista.map(&:rol)
end

def admins(lista)
  lista.select { |u| u.rol != :admin }
end
''',
            story='La distancia perdió los cuadrados, los admins quedaron fuera y la lista de nombres se llenó de roles. El organigrama es ahora un misterio.',
            bugs=3),
        hints=[
            '`Struct.new(:x, :y)` genera una clase con lectores; el bloque agrega métodos.',
            'La distancia es la raíz cuadrada de la suma de los cuadrados de las diferencias en x y en y.',
            'Los roles son símbolos: compara con `:admin`, no con el texto `"admin"`.',
        ]),
    "8.1": dict(
        piece=dict(layer='Persistencia', name='Serialización JSON', why='Convierte datos a JSON y de vuelta, el formato en que se guardan y se envían los registros.'),
        incident=dict(
            story='Soporte: el carrito de compras se cae al calcular el total aunque el JSON del cliente es válido.',
            log="main.rb:5:in 'block in Object#total_carrito': undefined method '*' for nil (NoMethodError)\n  items.sum { |item| item[:precio] * item[:cantidad] }\n                                   ^\n\tfrom main.rb:5:in 'Array#sum'\n\tfrom main.rb:5:in 'Object#total_carrito'\n\tfrom main.rb:8:in '<main>'",
            code=r'''require "json"

def total_carrito(texto)
  items = JSON.parse(texto)
  items.sum { |item| item[:precio] * item[:cantidad] }
end

puts total_carrito('[{"precio":10,"cantidad":2}]')
''',
            options=[
                'JSON.parse devuelve las claves como texto ("precio") y no como símbolos, así que item[:precio] es nil; hace falta symbolize_names: true o usar item["precio"].',
                'sum no acepta un bloque cuando los elementos son hashes.',
                'El JSON de entrada es inválido porque lleva comillas dentro de comillas simples.',
                'require "json" debería ir dentro del método, no fuera.',
            ],
            correct=0,
            why='Por defecto `JSON.parse` entrega claves String. Pedir `item[:precio]` da nil, y `nil * nil` lanza NoMethodError. Usa `JSON.parse(texto, symbolize_names: true)`.'),
        decide=dict(
            kind='edge',
            q='La API recibe un JSON con un campo que debería ser número pero llega como texto ("10" en vez de 10). ¿Qué haces?',
            options=[
                'Convertirlo con to_i sin preguntar: casi siempre es lo que quiso decir.',
                'Dejar que Ruby intente multiplicar y ver qué pasa.',
                'Validar el tipo al recibirlo y responder con un error claro (400) en lugar de adivinar o fallar más adentro.',
                'Ignorar el producto con ese campo y seguir con los demás.',
            ],
            correct=2,
            why='Los datos de fuera no son de fiar: validar en la entrada falla pronto y con un mensaje útil, en vez de un fallo raro tres capas más adentro. Una API muy permisiva con clientes antiguos podría convertir con una regla documentada.'),
        refactor=dict(
            story='Las tres funciones de JSON andan, pero cada una lleva begin/rescue, acumulador manual y return.',
            code=r'''require "json"

def a_json(h)
  s = JSON.generate(h)
  return s
end

def nombre_de(t)
  begin
    d = JSON.parse(t)
    return d["nombre"]
  rescue JSON::ParserError
    return "JSON inválido"
  end
end

def total_carrito(t)
  begin
    items = JSON.parse(t, symbolize_names: true)
    total = 0
    items.each do |i|
      total = total + i[:precio] * i[:cantidad]
    end
    return total
  rescue JSON::ParserError
    return nil
  end
end
''',
            smells=[
                'begin/end innecesario: el cuerpo del método ya puede llevar rescue.',
                'Un acumulador manual en vez de sum.',
                'return en todos los caminos.',
            ],
            rules=[
                ('Sin begin', r"\bbegin\b", 0, 0),
                ('Sin return', r"\breturn\b", 0, 0),
                ('Sin each manual', r"\.each\b", 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''require "json"
d = JSON.parse('{"a": [1, null], "b": true}')
puts d["b"]
puts d["a"].inspect
puts JSON.generate({ x: nil, y: :z })
puts JSON.parse('{"a":7}', symbolize_names: true)[:a]
puts JSON.parse('{"a":7}')[:a].inspect
''',
            options=['true\n[1, null]\n{"x":null,"y":"z"}\n7\nnil', 'true\n[1, nil]\n{"x":nil,"y":"z"}\n7\nnil', 'true\n[1, nil]\n{"x":null,"y":"z"}\n7\nnil', 'true\n[1, nil]\n{"x":null,"y":"z"}\n7\n7'],
            correct=2,
            why='Al leer JSON, `null` pasa a ser `nil`; al generarlo, `nil` vuelve a `null` y los símbolos se vuelven texto. Las claves llegan como strings: sin `symbolize_names`, buscar con un símbolo da `nil`.'),
        sabotage=dict(
            code=r'''require "json"

def a_json(hash)
  hash.to_s
end

def nombre_de(texto)
  JSON.parse(texto)["nombre"]
rescue JSON::ParserError
  nil
end

def total_carrito(texto)
  items = JSON.parse(texto, symbolize_names: true)
  items.sum { |item| item[:precio] + item[:cantidad] }
rescue JSON::ParserError
  nil
end
''',
            story='El carrito se convirtió en texto con flechas, el JSON roto no avisó a nadie y los precios se sumaron a las cantidades. Un pedido de tres lápices costó cuatro pesos.',
            bugs=3),
        hints=[
            '`require "json"` te da `JSON.generate` y `JSON.parse`.',
            'Un JSON inválido lanza `JSON::ParserError`: atrápalo con `rescue`.',
            'Con la opción `symbolize_names: true` las claves salen como símbolos.',
        ]),
    "8.2": dict(
        piece=dict(layer='API/Endpoints', name='Servidor de rutas', why='Responde peticiones GET y POST con estado y cuerpo, el corazón de una API.'),
        incident=dict(
            story='Soporte: alguien creó un producto con precio -5 y otro con precio "gratis" y la API respondió 201 a los dos.',
            log='{status: 201, body: {id: 1, nombre: "Cable", precio: -5}}',
            code=r'''def crear_servidor
  productos = []
  lambda do |metodo, ruta, cuerpo = nil|
    if metodo == "POST" && ruta == "/productos"
      if cuerpo[:nombre].to_s.strip.empty?
        { status: 400, body: { error: "Datos invalidos" } }
      else
        producto = { id: productos.length + 1, nombre: cuerpo[:nombre], precio: cuerpo[:precio] }
        productos << producto
        { status: 201, body: producto }
      end
    else
      { status: 404, body: { error: "Ruta desconocida" } }
    end
  end
end

servidor = crear_servidor
p servidor.call("POST", "/productos", { nombre: "Cable", precio: -5 })
''',
            options=[
                'La lambda recibe cuerpo con valor por defecto nil, y por eso acepta cualquier dato.',
                'El id se calcula con length + 1 y repite números cuando se borran productos.',
                'El método HTTP debería ser PUT y no POST para crear recursos.',
                'La validación solo mira el nombre: nunca comprueba que el precio sea un número mayor que 0.',
            ],
            correct=3,
            why='La validación es incompleta: acepta precios negativos o de texto y responde 201. Comprueba también `precio.is_a?(Numeric) && precio > 0` antes de guardar.'),
        decide=dict(
            kind='tradeoff',
            q='Cuando el POST trae datos inválidos, ¿cómo devuelves el error?',
            options=[
                'Un 400 con un mensaje que diga qué campo falló: el cliente sabe qué corregir y puede mostrarlo.',
                'Un 500 genérico: así no revelas detalles internos.',
                'Un 200 con body { error: ... }: el servidor sí respondió bien.',
                'Un 404, porque el producto no existe todavía.',
            ],
            correct=0,
            why='El código 400 dice "tu petición está mal" y el mensaje explica por qué; el 500 se reserva para fallos del servidor. Si el mensaje revelara datos sensibles, lo generalizarías sin cambiar el código de estado.'),
        refactor=dict(
            story='El servidor responde bien, pero las respuestas se arman a mano en cada rama y la validación vive pegada dentro del lambda.',
            code=r'''def crear_servidor
  prods = [{ id: 1, nombre: "Teclado", precio: 30 }, { id: 2, nombre: "Mouse", precio: 12 }]
  sig = 3
  lambda do |m, r, c = nil|
    if m == "GET" && r == "/productos"
      return { status: 200, body: prods }
    else
      if m == "GET" && r =~ %r{\A/productos/(\d+)\z}
        id = $1.to_i
        x = nil
        prods.each do |p|
          if p[:id] == id
            x = p
          end
        end
        if x
          return { status: 200, body: x }
        else
          return { status: 404, body: { error: "Producto no encontrado" } }
        end
      else
        if m == "POST" && r == "/productos"
          nombre = c && c[:nombre]
          precio = c && c[:precio]
          if nombre.to_s.strip.empty? || !precio.is_a?(Numeric) || precio <= 0
            return { status: 400, body: { error: "Datos inválidos" } }
          else
            p2 = { id: sig, nombre: nombre, precio: precio }
            sig = sig + 1
            prods << p2
            return { status: 201, body: p2 }
          end
        else
          return { status: 404, body: { error: "Ruta desconocida" } }
        end
      end
    end
  end
end
''',
            smells=[
                'else dentro de else hasta cuatro niveles de profundidad.',
                'El hash de respuesta armado a mano en seis lugares.',
                'La validación del POST mezclada con el enrutamiento.',
            ],
            rules=[
                ('Sin return', r"\breturn\b", 0, 0),
                ('Respuesta armada en un solo lugar', r"\{\s*status:", 1, 1),
                ('Validación en su propio método', r"(?m)^def \w+\?", 1, 1),
                ('Sin else anidado', r"(?m)^[ \t]{6,}else\b", 0, 0),
            ],
            solution=r'''def respuesta(status, body)
  { status: status, body: body }
end

def datos_validos?(cuerpo)
  nombre = cuerpo && cuerpo[:nombre]
  precio = cuerpo && cuerpo[:precio]
  !nombre.to_s.strip.empty? && precio.is_a?(Numeric) && precio > 0
end

def crear_servidor
  productos = [{ id: 1, nombre: "Teclado", precio: 30 }, { id: 2, nombre: "Mouse", precio: 12 }]
  siguiente = 3

  lambda do |metodo, ruta, cuerpo = nil|
    if metodo == "GET" && ruta == "/productos"
      respuesta(200, productos)
    elsif metodo == "GET" && (m = ruta.match(%r{\A/productos/(\d+)\z}))
      producto = productos.find { |p| p[:id] == m[1].to_i }
      producto ? respuesta(200, producto) : respuesta(404, { error: "Producto no encontrado" })
    elsif metodo == "POST" && ruta == "/productos"
      next respuesta(400, { error: "Datos inválidos" }) unless datos_validos?(cuerpo)
      producto = { id: siguiente, nombre: cuerpo[:nombre], precio: cuerpo[:precio] }
      siguiente += 1
      productos << producto
      respuesta(201, producto)
    else
      respuesta(404, { error: "Ruta desconocida" })
    end
  end
end
'''),
        predict=dict(
            code=r'''r = { status: 200, body: [] }
s = r
s[:status] = 404
t = r.merge(status: 201)
t[:body] << "x"
puts r[:status], t[:status]
puts r[:body].inspect
puts r.frozen?
''',
            options=['200\n201\n["x"]\nfalse', '404\n201\n["x"]\nfalse', '404\n201\n[]\nfalse', '404\n201\n["x"]\ntrue'],
            correct=1,
            why='`s = r` es el mismo hash, así que cambiar uno cambia el otro. `merge` crea un hash nuevo, pero la lista `body` sigue siendo la misma: es una copia superficial.'),
        sabotage=dict(
            code=r'''def crear_servidor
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
      if nombre.to_s.strip.empty? || !precio.is_a?(Numeric) || precio < 0
        { status: 400, body: { error: "Datos inválidos" } }
      else
        producto = { id: siguiente, nombre: nombre, precio: precio }
        productos << producto
        { status: 201, body: producto }
      end
    else
      { status: 404, body: { error: "Ruta desconocida" } }
    end
  end
end
''',
            story='El servidor aceptó un producto gratis y le dio a todos los productos nuevos el mismo número de id. Postman ya no sabe a quién creerle.',
            bugs=2),
        hints=[
            '`crear_servidor` devuelve una lambda que recuerda los productos y el siguiente id.',
            'Compara método y ruta con `if`; para el id de la ruta usa una expresión regular con `match`.',
            'Lo que captura la expresión regular es texto: conviértelo con `to_i` antes de comparar.',
        ]),
    "8.3": dict(
        piece=dict(layer='Persistencia', name='Gestor de tareas', why='Une modelo, reglas y almacenamiento en un gestor completo: la pieza final del backend.'),
        incident=dict(
            story='Soporte: en el gestor de tareas, al completar la tarea 1 desde el menú siempre sale "No existe esa tarea", aunque existe.',
            log='No existe esa tarea',
            code=r'''class GestorTareas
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
end

gestor = GestorTareas.new
gestor.agregar("Comprar pan")
puts gestor.completar("1") ? "Completada" : "No existe esa tarea"
''',
            options=[
                'find solo busca en la mitad del arreglo y no llega a la primera tarea.',
                'El id llega como texto ("1", tal cual lo devuelve gets) y se compara con == contra un entero: nunca coinciden; falta convertir con to_i.',
                'agregar numera desde 1 pero completar busca desde 0.',
                'El operador ternario no permite llamar métodos que devuelven true o false.',
            ],
            correct=1,
            why='`"1" == 1` es false en Ruby: son tipos distintos. Convierte la entrada del usuario con `gets.to_i` (o `Integer(...)`) antes de buscar.'),
        decide=dict(
            kind='tradeoff',
            q='Los ids de las tareas se calculan como longitud + 1. ¿Qué pasa si más adelante permites borrar tareas?',
            options=[
                'Nada: length + 1 sigue funcionando igual al borrar.',
                'Usar el título como id, que es único y legible para el usuario.',
                'Mantener un contador propio que solo crece (siguiente_id): los ids no se repiten aunque se borre, a costa de una variable más.',
                'Usar un número aleatorio grande como id, y listo.',
            ],
            correct=2,
            why='Con length + 1, borrar la tarea 2 de tres hace que la siguiente reciba el id 3 otra vez, y se duplica. Un contador que nunca baja evita colisiones. Con una base de datos usarías su clave autoincremental.'),
        refactor=dict(
            story='El gestor y su menú funcionan, pero la clase recorre a mano, tiene else y return por todos lados.',
            code=r'''class GestorTareas
  def initialize
    @tareas = []
  end

  def agregar(titulo)
    id = @tareas.length + 1
    @tareas << { id: id, titulo: titulo, hecha: false }
    return id
  end

  def completar(id)
    @tareas.each do |t|
      if t[:id] == id
        t[:hecha] = true
        return true
      end
    end
    return false
  end

  def pendientes
    n = 0
    @tareas.each do |t|
      if t[:hecha] == false
        n = n + 1
      end
    end
    return n
  end

  def listar
    r = []
    @tareas.each do |t|
      if t[:hecha]
        r << "[x] " + t[:titulo]
      else
        r << "[ ] " + t[:titulo]
      end
    end
    return r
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
            smells=[
                'Recorridos each con acumulador donde find, count y map bastan.',
                'if/else para escoger la marca de cada tarea.',
                'return en todas partes y variables de una letra.',
            ],
            rules=[
                ('Sin each manual', r"\.each\b", 0, 0),
                ('Sin else', r"(?m)^[ \t]*else\b", 0, 0),
                ('Usa count', r"\.count\b", 1, 1),
                ('Sin concatenar con +', r'''"\s*\+ ''', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''t = [["a", true], ["b", false], ["c", false]]
puts t.count { |_, h| !h }
puts t.map { |n, h| "#{h ? '[x]' : '[ ]'} #{n}" }.inspect
puts t.find { |n, _| n == "z" }.inspect
puts(t.sum { |_, h| h ? 1 : 0 })
''',
            options=['1\n["[x] a", "[ ] b", "[ ] c"]\nnil\n1', '2\n["[ ] a", "[x] b", "[x] c"]\nnil\n1', '2\n["[x] a", "[ ] b", "[ ] c"]\nnil\n1', '2\n["[x] a", "[ ] b", "[ ] c"]\nnil\n2'],
            correct=2,
            why='`count` con un bloque cuenta los que cumplen la condición (los no hechos: 2). `find` devuelve `nil` cuando nada coincide, y `sum` con bloque suma el valor que le des.'),
        sabotage=dict(
            code=r'''class GestorTareas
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
    @tareas.count { |t| t[:hecha] }
  end

  def listar
    @tareas.map { |t| "#{t[:hecha] ? '[ ]' : '[x]'} #{t[:titulo]}" }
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
            story='Alguien volteó los estados: lo hecho aparece pendiente y lo pendiente, hecho. El jefe ya mandó a todos de vacaciones.',
            bugs=2),
        hints=[
            'Una tarea puede ser un hash con id, título y si está hecha.',
            'El menú usa `while (opcion = gets)` y un `case` para elegir la acción.',
            'Cada línea leída con `gets` necesita `chomp` antes de compararla.',
        ]),
}
