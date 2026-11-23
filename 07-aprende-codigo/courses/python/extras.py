# -*- coding: utf-8 -*-
"""Extras por lección: predice la salida, caza el bug y pistas."""

PROJECT = dict(
    name="Backend de una tienda",
    goal="De cero a tu primer backend: una tienda con gestor de pedidos y tareas que recibe, valida, calcula, guarda y responde.",
    layers=['Entrada/Salida', 'Validación', 'Lógica de negocio', 'Modelo de datos', 'Persistencia', 'API/Endpoints'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Entrada/Salida', name='Credencial del agente', why='Lee datos del usuario y los muestra con formato: la puerta de entrada y salida de cualquier programa.'),
        incident=dict(
            story='Soporte: la credencial del agente se imprime a medias y de pronto escupe un error rojo en pantalla.',
            log=r'''Hola, Ana
Meta: construir un juego
Ana -> construir un juego
Traceback (most recent call last):
  File "main.py", line 6, in <module>
    print("Letras en tu nombre: " + len(nombre))
TypeError: can only concatenate str (not "int") to str
''',
            code=r'''nombre = "Ana"
meta = "construir un juego"
print("Hola, " + nombre)
print(f"Meta: {meta}")
print(nombre, "->", meta)
print("Letras en tu nombre: " + len(nombre))
''',
            options=[
                'print no sabe mostrar números; hay que usar siempre f-strings para cualquier valor.',
                'El operador + no puede unir un texto con un número: len(nombre) es un entero y hay que convertirlo con str() o pasarlo como otro valor del print, separado por coma.',
                'len() solo funciona con listas, no con textos, así que hay que contar las letras con un bucle.',
                'La variable nombre quedó vacía porque se creó antes de usarse.',
            ],
            correct=1,
            why='Sumar texto con un entero es un TypeError: Python no adivina cómo mezclarlos. Arréglalo con print("Letras en tu nombre:", len(nombre)) o con un f-string.'),
        decide=dict(
            kind='edge',
            q='El agente escribe su nombre con espacios de sobra, por ejemplo " Ana ", y tu credencial dice que tiene 5 letras. ¿Qué haces?',
            options=[
                'Nada: el usuario escribió eso y el programa debe repetirlo tal cual.',
                'Restar 2 al resultado de len() para compensar.',
                'Limpiar la entrada al leerla, con input().strip(), antes de usarla en cualquier cálculo.',
                'Pedir el nombre otra vez hasta que no tenga espacios, sin decir por qué.',
            ],
            correct=2,
            why='Los espacios de los extremos casi nunca son parte del dato: strip() los quita en un solo lugar y todo lo demás ya trabaja con datos limpios. Cambiaría si necesitaras guardar el texto exacto, por ejemplo al registrar lo que escribió la persona para auditoría.'),
        refactor=dict(
            story='El becario entregó la credencial: imprime lo correcto, pero hasta contar letras lo hizo a mano.',
            code=r'''a = input()
b = input()
print("Hola, " + a)
print("Meta: " + b)
print(a, "->", b)
x = 0
for c in a:
    x = x + 1
print("Letras en tu nombre:", x)
''',
            smells=[
                'Los nombres a, b, c y x no dicen qué guardan.',
                'Cuenta las letras con un bucle, como si Python no trajera nada para eso.',
            ],
            rules=[
                ('Sin nombres de una letra', r'(?m)^[ \t]*[a-z]\s*=|\bfor\s+[a-z]\b', 0, 0),
                ('Sin bucle for', r'\bfor\b', 0, 0),
                ('Cuenta con len', r'\blen\(', 1, 99),
            ],
            solution=r'''nombre = input()
meta = input()
print("Hola, " + nombre)
print("Meta: " + meta)
print(nombre, "->", meta)
print("Letras en tu nombre:", len(nombre))
'''),
        predict=dict(
            code=r'''print("a", "b")
print("a" + "b")
print("x", end="-")
print("y")
''',
            options=['a b\nab\nx\ny', 'ab\nab\nx-y', 'a b\nab\nx-y', 'a, b\nab\nx-y'],
            correct=2,
            why='Con una coma, `print` separa con un espacio; con `+` pega sin separar. Y `end="-"` cambia el salto de línea final por un guion.'),
        sabotage=dict(
            code=r'''nombre = input()
meta = input()
print("Hola, " + nombre)
print(f"Meta: {nombre}")
print(nombre, "->", meta)
print("Letras en tu nombre:", len(meta))
''',
            story='El agente secreto mezcló sus archivos: en la credencial su meta salió con su propio nombre y las letras se contaron sobre la meta.',
            bugs=2),
        hints=[
            'Necesitas leer dos datos con `input()` y mostrar cuatro líneas con `print`.',
            'Guarda cada respuesta en una variable; `print` acepta varios valores separados por comas y `len(texto)` cuenta caracteres.',
            'El tercer `print` lleva tres valores: tu nombre, la flecha `"->"` y la meta.',
        ]),
    "1.2": dict(
        piece=dict(layer='Lógica de negocio', name='Calculadora de factura', why='Calcula subtotal, IVA y total: la aritmética de dinero que toda tienda necesita.'),
        incident=dict(
            story='Soporte: un cliente pidió 0 unidades por error y la factura se cae a mitad de camino con un error.',
            log=r'''Subtotal: 0.0
IVA: 0.0
Total: 0.0
Traceback (most recent call last):
  File "main.py", line 9, in <module>
    print("Cada unidad cuesta:", total / cantidad)
ZeroDivisionError: float division by zero
''',
            code=r'''precio = 12.5
cantidad = 0
subtotal = precio * cantidad
iva = subtotal * 0.15
total = subtotal + iva
print("Subtotal:", subtotal)
print("IVA:", iva)
print("Total:", total)
print("Cada unidad cuesta:", total / cantidad)
''',
            options=[
                'float no puede multiplicarse por un entero, y por eso la cuenta falla.',
                'El IVA debería calcularse al final, después de dividir entre la cantidad.',
                'print no admite dos valores cuando uno de ellos es un número decimal.',
                'La última línea divide entre cantidad sin comprobar antes que sea mayor que cero; con 0 unidades dividir es imposible.',
            ],
            correct=3,
            why='Dividir entre cero lanza ZeroDivisionError, y ocurre justo en la línea que usa cantidad como divisor. Arréglalo comprobando antes: si cantidad es 0, muestra un aviso o imprime el costo por unidad como 0, en vez de dividir.'),
        decide=dict(
            kind='tradeoff',
            q='Tu factura sumará miles de importes con decimales al día. ¿Cómo guardas el dinero?',
            options=[
                'Como float y redondear solo al mostrar: es lo más simple y suficiente para las prácticas del curso.',
                'Como float, pero redondeando con round después de cada suma.',
                'Como texto, como "12.50", y convertir cada vez que haya que operar.',
                'Como enteros en centavos, o con Decimal, convirtiendo a dólares solo al mostrar.',
            ],
            correct=3,
            why='Los float acumulan pequeños errores (0.1 + 0.2 no es 0.3) y en dinero real esos centavos se cuentan. Centavos enteros o Decimal los evitan a costa de algo más de código. Para un ejercicio o un total que se muestra una vez, el float basta.'),
        refactor=dict(
            story='Esta factura funciona, pero repite la misma cuenta cuatro veces y el 0.15 anda suelto por todos lados.',
            code=r'''p = float(input())
c = int(input())
print("Subtotal:", p * c)
print("IVA:", p * c * 0.15)
print("Total:", p * c + p * c * 0.15)
print("Cada unidad cuesta:", (p * c + p * c * 0.15) / c)
''',
            smells=[
                'La multiplicación p * c se repite en cada línea.',
                'El 0.15 aparece varias veces sin nombre.',
                'Variables p y c: ¿precio?, ¿cantidad?, ¿cuota?',
            ],
            rules=[
                ('Sin nombres de una letra', r'(?m)^[ \t]*[a-z]\s*=', 0, 0),
                ('El 0.15 aparece una sola vez', r'0\.15', 1, 1),
                ('Al menos 5 variables con nombre', r'(?m)^[ \t]*[a-z_]\w*\s*=(?!=)', 5, 99),
            ],
            solution=r'''precio = float(input())
cantidad = int(input())
tasa_iva = 0.15
subtotal = precio * cantidad
iva = subtotal * tasa_iva
total = subtotal + iva
print("Subtotal:", subtotal)
print("IVA:", iva)
print("Total:", total)
print("Cada unidad cuesta:", total / cantidad)
'''),
        predict=dict(
            code=r'''a = 7
b = 2
print(a / b)
print(a // b)
print(a % b)
print(a ** b)
''',
            options=['3\n3.5\n1\n14', '3.5\n3\n1\n49', '3\n3\n1\n49', '3.5\n3.5\n1\n49'],
            correct=1,
            why='En Python `/` siempre da decimal (3.5), mientras que `//` descarta la parte decimal. El `%` da el resto y `**` es la potencia.'),
        sabotage=dict(
            code=r'''precio = float(input())
cantidad = int(input())
tasa_iva = 0.15

subtotal = precio * cantidad
iva = precio * tasa_iva
total = subtotal + iva

print("Subtotal:", subtotal)
print("IVA:", iva)
print("Total:", total)
print("Cada unidad cuesta:", subtotal / cantidad)
''',
            story='El cajero calculó el IVA sobre un solo producto y al final repartió el subtotal en vez del total. El cliente se fue feliz, el dueño no.',
            bugs=2),
        hints=[
            'Convierte lo que lees: el precio es decimal y la cantidad es entera.',
            'Calcula en orden: subtotal, luego el IVA sobre el subtotal, luego el total y por último el costo por unidad.',
            'El costo por unidad divide el total (no el subtotal) entre la cantidad.',
        ]),
    "1.3": dict(
        piece=dict(layer='Entrada/Salida', name='Conversor de unidades', why='Convierte el texto que llega por la entrada en números y da formato a la respuesta.'),
        incident=dict(
            story='Soporte: el conversor dice que un paciente con 36.6 grados está a 97.0 Fahrenheit, y el termómetro de la clínica marca 97.88.',
            log='36.6°C = 97.0°F = 309.75 K',
            code=r'''celsius = 36.6
fahrenheit = celsius * 9 // 5 + 32
kelvin = celsius + 273.15
print(f"{celsius}°C = {fahrenheit}°F = {kelvin} K")
''',
            options=[
                'La fórmula del Kelvin está mal, porque debería restar 273.15.',
                'El operador // hace división entera y se queda con la parte baja del resultado: se pierden los decimales. Hay que dividir con /.',
                'celsius debería ser un entero con int(), para que las cuentas sean exactas.',
                'El 32 debería sumarse antes de multiplicar, así que falta un paréntesis.',
            ],
            correct=1,
            why='329.4 // 5 da 65.0 y no 65.88: // descarta la parte fraccionaria sin avisar. No hay error, solo un número equivocado, que es lo peor. Usa celsius * 9 / 5 + 32.'),
        decide=dict(
            kind='edge',
            q='Alguien escribe -300 como temperatura en Celsius, que está por debajo del cero absoluto (-273.15). Tu conversor la pasa a Kelvin y muestra un número negativo. ¿Qué haces?',
            options=[
                'Mostrar el resultado igual: el programa solo hace la cuenta.',
                'Cambiar el valor por 0 en silencio para que el Kelvin no salga negativo.',
                'Pedir un número positivo y volver a empezar.',
                'Rechazar la entrada con un mensaje claro, porque esa temperatura no puede existir físicamente.',
            ],
            correct=3,
            why='Un dato imposible no debe convertirse en un resultado de apariencia normal: mejor avisar con claridad. Si el programa fuera una calculadora puramente matemática, sin relación con el mundo físico, podría aceptar cualquier número.'),
        refactor=dict(
            story='El conversor da bien las temperaturas, pero parece un código secreto.',
            code=r'''c = float(input())
f = c * 9 / 5 + 32
k = c + 273.15
print(str(c) + "°C = " + str(f) + "°F = " + str(k) + " K")
''',
            smells=[
                'Las variables c, f y k son letras sueltas.',
                'Arma la línea final pegando textos con + y str() una y otra vez.',
            ],
            rules=[
                ('Sin nombres de una letra', r'(?m)^[ \t]*[a-z]\s*=', 0, 0),
                ('Sin str()', r'\bstr\(', 0, 0),
                ('Usa un f-string', r'\bf"', 1, 99),
            ],
            solution=r'''celsius = float(input())
fahrenheit = celsius * 9 / 5 + 32
kelvin = celsius + 273.15
print(f"{celsius}°C = {fahrenheit}°F = {kelvin} K")
'''),
        predict=dict(
            code=r'''a = input()
b = input()
print(a + b)
print(int(a) + int(b))
''',
            stdin='12\n30\n',
            options=['42\n42', '1230\n1230', '42\n1230', '1230\n42'],
            correct=3,
            why='`input()` siempre devuelve texto, así que `+` pega las cadenas: 1230. Solo al convertir con `int` se suman como números.'),
        sabotage=dict(
            code=r'''celsius = float(input())
fahrenheit = celsius * 5 / 9 + 32
kelvin = celsius - 273.15
print(f"{celsius}°C = {fahrenheit}°F = {kelvin} K")
''',
            story='El termómetro del laboratorio usó la fórmula de Fahrenheit al revés y restó en vez de sumar para llegar a Kelvin.',
            bugs=2),
        hints=[
            'Lee con `input()` y convierte con `float`.',
            'Calcula Fahrenheit y Kelvin en dos variables distintas y luego arma una sola línea con un f-string.',
            'Fíjate en el orden de la fórmula: primero se multiplica y divide, y al final se suma 32.',
        ]),
    "2.1": dict(
        piece=dict(layer='Validación', name='Reglas de calendario', why='Decide cuántos días tiene un mes y si el año es bisiesto: validación basada en reglas.'),
        incident=dict(
            story='Soporte: el calendario de la tienda dice que febrero del año 2000 tuvo 28 días y la contabilidad no cuadra.',
            log=r'''2023 -> 28
2024 -> 29
1900 -> 28
2000 -> 28
''',
            code=r'''def dias_febrero(anio):
    if anio % 4 == 0 and anio % 100 != 0:
        return 29
    return 28

for anio in (2023, 2024, 1900, 2000):
    print(anio, "->", dias_febrero(anio))
''',
            options=[
                'Febrero siempre tiene 28 días; el 29 se agrega solo en los años que terminan en 0.',
                'Falta el return 29 dentro del if, porque ahora solo devuelve 28.',
                'La regla olvida la excepción de la excepción: los años divisibles entre 400 sí son bisiestos, aunque lo sean entre 100.',
                'El operador % debería ser //, porque se divide el año entre 4.',
            ],
            correct=2,
            why='La regla completa es: divisible entre 4, salvo los múltiplos de 100, que no lo son, salvo los múltiplos de 400, que sí. Añade anio % 400 == 0 con un or: anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0).'),
        decide=dict(
            kind='edge',
            q='Tu programa lee el mes con int(input()) y alguien escribe "abril" en vez de 4. ¿Qué haces?',
            options=[
                'Dejar que el programa se caiga: es culpa de quien escribió mal.',
                'Capturar el ValueError y tratarlo como entrada inválida, con un mensaje claro.',
                'Convertir cualquier texto a 0 y seguir adelante.',
                'Usar eval() para que Python adivine qué quiso decir la persona.',
            ],
            correct=1,
            why='Una entrada de una persona fallará tarde o temprano; capturar el ValueError en el punto de lectura da un mensaje útil y no rompe el resto. En un script interno, donde los datos vienen de otro programa tuyo, dejar que falle fuerte también es válido. Nunca eval con texto ajeno.'),
        refactor=dict(
            story='El calendario del becario funciona, pero tiene una rama por cada mes y casi no se puede leer.',
            code=r'''m = int(input())
a = int(input())
if m < 1:
    print("Mes inválido")
elif m > 12:
    print("Mes inválido")
elif m == 1:
    print("Días: 31")
elif m == 2:
    if a % 400 == 0:
        print("Días: 29")
    elif a % 100 == 0:
        print("Días: 28")
    elif a % 4 == 0:
        print("Días: 29")
    else:
        print("Días: 28")
elif m == 3:
    print("Días: 31")
elif m == 4:
    print("Días: 30")
elif m == 5:
    print("Días: 31")
elif m == 6:
    print("Días: 30")
elif m == 7:
    print("Días: 31")
elif m == 8:
    print("Días: 31")
elif m == 9:
    print("Días: 30")
elif m == 10:
    print("Días: 31")
elif m == 11:
    print("Días: 30")
else:
    print("Días: 31")
''',
            smells=[
                'Hay una rama por cada mes y casi todas hacen lo mismo.',
                'El mensaje de mes inválido se repite en dos ramas.',
                'Los nombres m y a no dicen nada.',
            ],
            rules=[
                ('Como mucho 3 elif', r'(?m)^[ \t]*elif\b', 0, 3),
                ('Sin nombres de una letra', r'(?m)^[ \t]*[a-z]\s*=', 0, 0),
                ('Como mucho 14 líneas con código', r'(?m)^[ \t]*\S', 0, 14),
            ],
            solution=r'''mes = int(input())
anio = int(input())

if mes < 1 or mes > 12:
    print("Mes inválido")
elif mes == 2:
    if anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0):
        print("Días: 29")
    else:
        print("Días: 28")
elif mes in (4, 6, 9, 11):
    print("Días: 30")
else:
    print("Días: 31")
'''),
        predict=dict(
            code=r'''x = 15
if x > 10:
    print("A")
elif x > 5:
    print("B")
if x > 12:
    print("C")
else:
    print("D")
''',
            options=['A\nB\nC', 'A\nD', 'B\nD', 'A\nC'],
            correct=3,
            why='El `elif` solo se evalúa si el `if` anterior falló, así que no sale B. Pero el segundo `if` es independiente y también se cumple: sale C.'),
        sabotage=dict(
            code=r'''mes = int(input())
anio = int(input())

if mes < 1 or mes > 12:
    print("Mes inválido")
elif mes == 2:
    if anio % 4 == 0:
        print("Días: 29")
    else:
        print("Días: 28")
elif mes in (4, 6, 9):
    print("Días: 30")
else:
    print("Días: 31")
''',
            story='El calendario del pueblo olvidó noviembre entre los meses cortos y creyó que todos los años divisibles entre 4 son bisiestos, también los de siglo.',
            bugs=2),
        hints=[
            'Febrero es el único mes que depende del año; los demás tienen una cantidad fija.',
            'Primero descarta los meses fuera de 1 a 12, luego separa febrero, luego los de 30 días y deja el resto como 31.',
            'El bisiesto combina `%` con `and` y `or`: divisible entre 400, o entre 4 pero no entre 100.',
        ]),
    "2.2": dict(
        piece=dict(layer='Lógica de negocio', name='Reglas por condición', why='Aplica reglas distintas según el valor recibido, como los descuentos de una tienda.'),
        incident=dict(
            story='Soporte: en la fiesta de la oficina nadie dijo FizzBuzz al llegar al 15 y se rieron del programa.',
            log=r'''1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
Fizz
''',
            code=r'''for i in range(1, 16):
    if i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    elif i % 15 == 0:
        print("FizzBuzz")
    else:
        print(i)
''',
            options=[
                'El range termina en 15 sin incluirlo, así que el 15 nunca llega a evaluarse.',
                'La rama de FizzBuzz debería usar and en vez de %.',
                'Las condiciones se evalúan en orden: el 15 es múltiplo de 3 y entra en la primera rama, así que la de 15 nunca se alcanza. Hay que preguntar primero por el caso más específico.',
                'Falta un contador, porque el programa necesita saber cuántas veces salió cada palabra.',
            ],
            correct=2,
            why='Con if/elif gana la primera condición verdadera. El caso más específico (múltiplo de 15) debe ir primero y los generales después. No hay error de Python, solo una salida equivocada.'),
        decide=dict(
            kind='tradeoff',
            q='Mañana el jefe quiere agregar reglas: el 7 dice "Bazz", el 11 dice "Fuzz", y así. ¿Cómo estructuras FizzBuzz?',
            options=[
                'Seguir con la cadena de if/elif: agregar un caso más cada vez, sin pensar.',
                'Escribir una cadena de if/elif para cada combinación posible de divisores.',
                'Una lista de reglas (divisor, palabra): recorrer la lista, juntar las palabras que apliquen y, si ninguna, imprimir el número.',
                'Un archivo de configuración con las reglas, cargado desde disco con un parser propio.',
            ],
            correct=2,
            why='Con una lista de reglas, agregar una palabra es agregar una fila y las combinaciones salen solas. Para solo dos palabras fijas, el if/elif es más claro y no hace falta nada más. Un archivo de configuración solo vale la pena si quienes cambian las reglas no programan.'),
        refactor=dict(
            story='Este FizzBuzz cuenta bien, pero se hunde en else anidados y los contadores no tienen nombre.',
            code=r'''n = int(input())
a = 0
b = 0
c = 0
for i in range(1, n + 1):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
        c = c + 1
    else:
        if i % 3 == 0:
            print("Fizz")
            a = a + 1
        else:
            if i % 5 == 0:
                print("Buzz")
                b = b + 1
            else:
                print(i)
print("Fizz: " + str(a) + ", Buzz: " + str(b) + ", FizzBuzz: " + str(c))
''',
            smells=[
                'Los else dentro de else forman una escalera hacia la derecha.',
                'Los contadores a, b y c no dicen cuál es cuál.',
                'Suma 1 a mano y arma el resumen pegando textos con str().',
            ],
            rules=[
                ('Como mucho un else', r'(?m)^[ \t]*else\b', 0, 1),
                ('Sin contadores a, b, c', r'(?m)^[ \t]*[abc]\s*=', 0, 0),
                ('Suma con +=', r'(\w+)\s*=\s*\1\s*\+\s*1', 0, 0),
                ('Resumen con f-string', r'\bf"', 1, 99),
            ],
            solution=r'''n = int(input())
fizz = buzz = fizzbuzz = 0

for i in range(1, n + 1):
    if i % 15 == 0:
        print("FizzBuzz")
        fizzbuzz += 1
    elif i % 3 == 0:
        print("Fizz")
        fizz += 1
    elif i % 5 == 0:
        print("Buzz")
        buzz += 1
    else:
        print(i)

print(f"Fizz: {fizz}, Buzz: {buzz}, FizzBuzz: {fizzbuzz}")
'''),
        predict=dict(
            code=r'''total = 0
for i in range(1, 6):
    if i == 4:
        break
    total += i
else:
    total = -1
print(total)
print(i)
''',
            options=['6\n4', '10\n5', '-1\n5', '6\n3'],
            correct=0,
            why='El `break` corta el bucle en 4, así que el `else` del `for` no se ejecuta. La variable `i` conserva el 4 y el total es 1+2+3 = 6.'),
        sabotage=dict(
            code=r'''n = int(input())
fizz = buzz = fizzbuzz = 0

for i in range(1, n):
    if i % 3 == 0:
        print("Fizz")
        fizz += 1
    elif i % 5 == 0:
        print("Buzz")
        buzz += 1
    elif i % 15 == 0:
        print("FizzBuzz")
        fizzbuzz += 1
    else:
        print(i)

print(f"Fizz: {fizz}, Buzz: {buzz}, FizzBuzz: {fizzbuzz}")
''',
            story='El duende de las pruebas se saltó el último número y puso el 15 donde nunca se llega: el FizzBuzz jamás aparece.',
            bugs=2),
        hints=[
            'Necesitas un `for` con `range`, tres contadores y la prueba de múltiplos con `%`.',
            'Pregunta primero por el múltiplo de 15; si no, el de 3; si no, el de 5. Suma al contador cada vez que imprimas una palabra.',
            '`range(1, n)` se detiene antes de `n`: ¿cómo haces para incluirlo?',
        ]),
    "3.1": dict(
        piece=dict(layer='Validación', name='Comprobador de números', why='Responde sí o no a una pregunta sobre un valor: la base de cualquier validación.'),
        incident=dict(
            story='Soporte: el verificador de números primos de la tienda de claves dice que el 4 es primo y el cliente ya lo canta en redes.',
            log="2\n3\n4\n5\n7\n11\n13\n17\n19\n23\n29",
            code=r'''def es_primo(n):
    if n < 2:
        return False
    for i in range(2, n // 2):
        if n % i == 0:
            return False
    return True

if __name__ == "__main__":
    for n in range(1, 31):
        if es_primo(n):
            print(n)
''',
            options=[
                'El caso n < 2 devuelve False, pero el 4 es mayor que 2 y debería entrar por otro camino.',
                'El operador % está al revés: debería usarse // para saber si i divide a n.',
                'range(2, n // 2) no incluye a n // 2; en el 4 el rango queda vacío, el bucle no corre y devuelve True.',
                'El return True debería ir dentro del bucle, para responder en la primera vuelta.',
            ],
            correct=2,
            why='El límite superior de range no se incluye. Para n = 4, range(2, 2) está vacío y nadie prueba el divisor 2. Arréglalo con range(2, n // 2 + 1) (o mejor, hasta la raíz cuadrada de n más 1).'),
        decide=dict(
            kind="tradeoff",
            q='Tu tienda debe saber si un número de hasta 10 millones es primo, miles de veces por segundo. ¿Hasta dónde pruebas los divisores?',
            options=[
                'Hasta n - 1: es lo más simple y siempre correcto, así que da igual el costo.',
                'Hasta la raíz cuadrada de n: si n tiene un divisor mayor, también tiene uno menor que esa raíz, así que el resto sobra.',
                'Hasta n // 2 + 3, que es un número que me suena bien.',
                'Solo con los divisores 2, 3 y 5; con eso basta para cualquier número.',
            ],
            correct=1,
            why='Los divisores vienen en pares: si n = a por b, uno de los dos es menor o igual que la raíz cuadrada. Probar hasta n - 1 es correcto pero lento. Si solo comprobaras unos pocos números pequeños, la versión simple sería más clara y la diferencia no se notaría.'),
        refactor=dict(
            story='Tu compañero escribió es_primo en una tarde de mucho café: funciona, pero nadie quiere tocarlo.',
            code=r'''def es_primo(n):
    if n == 0:
        return False
    elif n == 1:
        return False
    elif n < 0:
        return False
    else:
        if n == 2:
            return True
        else:
            for i in range(2, n):
                if n % i == 0:
                    return False
            return True

if __name__ == "__main__":
    for n in range(1, 31):
        if es_primo(n):
            print(n)
''',
            smells=[
                'Tres casos distintos devuelven exactamente lo mismo.',
                'Hay una escalera de elif y else que se hunde cada vez más a la derecha.',
                'Para ver si 7919 es primo prueba miles de divisores; la mitad de ellos nunca podría dividirlo.',
            ],
            rules=[
                ('Sin elif', r"(?m)^[ \t]*elif\b", 0, 0),
                ('Sin else', r"(?m)^[ \t]*else\b", 0, 0),
                ('No recorre hasta n', r"range\(2,\s*n\)", 0, 0),
                ('Como mucho 12 líneas con código', r"(?m)^[ \t]*\S", 0, 12),
            ],
            solution=r'''def es_primo(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

if __name__ == "__main__":
    for n in range(1, 31):
        if es_primo(n):
            print(n)
'''),
        predict=dict(
            code=r'''def f(x, acc=[]):
    acc.append(x)
    return acc

print(f(1))
print(f(2))
print(f(3, []))
''',
            options=['[1]\n[2]\n[3]', '[1]\n[1, 2]\n[1, 2, 3]', '[1]\n[1, 2]\n[3]', '[1]\n[2]\n[1, 2, 3]'],
            correct=2,
            why='El valor por defecto `[]` se crea una sola vez, al definir la función, y se comparte entre llamadas. Por eso la segunda llamada ve el 1 anterior; la tercera pasa su propia lista.'),
        sabotage=dict(
            code=r'''def es_primo(n):
    if n < 1:
        return False
    for d in range(2, int(n ** 0.5)):
        if n % d == 0:
            return False
    return True


if __name__ == "__main__":
    for numero in range(1, 31):
        if es_primo(numero):
            print(numero)
''',
            story='El detector de primos jura que 1 y 4 son números primos. Los matemáticos le han quitado la licencia.',
            bugs=2),
        hints=[
            'Un primo solo se divide exactamente entre 1 y él mismo.',
            'Descarta los menores que 2; luego prueba divisores desde 2 y, en cuanto uno divida exacto, ya sabes la respuesta.',
            'No hace falta probar hasta `n`: basta con llegar a su raíz cuadrada (`n ** 0.5`).',
        ]),
    "3.2": dict(
        piece=dict(layer='Lógica de negocio', name='Estadísticas de ventas', why='Resume listas de datos (mayor, menor, promedio) sin alterar los originales.'),
        incident=dict(
            story='Soporte: el reporte de ventas muestra la lista original al revés y luego se cae con un error al leer el primer elemento del resultado.',
            log=r'''Original: [7, 2, 9, 4]
Traceback (most recent call last):
  File "main.py", line 7, in <module>
    print("Al revés:", al_reves[0])
TypeError: 'NoneType' object is not subscriptable
''',
            code=r'''def invertir(lista):
    return lista.reverse()

datos = [4, 9, 2, 7]
al_reves = invertir(datos)
print("Original:", datos)
print("Al revés:", al_reves[0])
''',
            options=[
                'Las listas no se pueden indexar con [0] después de invertirlas.',
                'La función invertir necesita un parámetro más para saber en qué orden devolver los datos.',
                'datos debería ser una tupla, porque las listas no se pueden invertir.',
                'reverse() da vuelta la lista original en el sitio y devuelve None: se pierde el orden original y el resultado no es una lista. Hay que devolver lista[::-1].',
            ],
            correct=3,
            why='Los métodos que modifican en el sitio, como reverse() o sort(), devuelven None. El TypeError aparece al indexar None y, de paso, la lista original quedó alterada. Con return lista[::-1] (o list(reversed(lista))) obtienes una lista nueva y no tocas la original.'),
        decide=dict(
            kind='edge',
            q='promedio(lista) recibe una lista vacía de ventas (aún no hay datos) y sum(lista) / len(lista) lanza ZeroDivisionError. ¿Qué haces?',
            options=[
                'Lanzar un ValueError con un mensaje claro, o decidir explícitamente qué significa "sin datos" en tu sistema; no inventar un 0.',
                'Devolver 0: así el programa nunca se cae.',
                'Devolver siempre -1, que nadie confundirá con un promedio real.',
                'Capturar cualquier excepción con try/except y no hacer nada.',
            ],
            correct=0,
            why='El promedio de nada no existe: un 0 puede confundirse con un promedio real y esconder el problema. Un error claro (o un None que el llamador está obligado a revisar) hace visible el caso. Si el negocio define que sin ventas el promedio es 0, entonces devolver 0 es una decisión consciente y está bien.'),
        refactor=dict(
            story='Las tres funciones de estadísticas funcionan, pero reinventan lo que Python ya trae y suman líneas sin necesidad.',
            code=r'''def mayor_menor(lista):
    mayor = lista[0]
    menor = lista[0]
    for x in lista:
        if x > mayor:
            mayor = x
        if x < menor:
            menor = x
    return (mayor, menor)


def promedio(lista):
    t = 0
    for x in lista:
        t = t + x
    return t / len(lista)


def invertir(lista):
    r = []
    i = len(lista) - 1
    while i >= 0:
        r.append(lista[i])
        i = i - 1
    return r
''',
            smells=[
                'Busca el mayor y el menor a mano, con un bucle y dos if.',
                'Suma con un acumulador, y t y r son nombres misteriosos.',
                'Invierte la lista con un while y un índice que va a la baja.',
            ],
            rules=[
                ('Usa max y min', r'\bmax\(.*\bmin\(', 1, 99),
                ('Usa sum', r'\bsum\(', 1, 99),
                ('Sin while', r'\bwhile\b', 0, 0),
                ('Como mucho 8 líneas con código', r'(?m)^[ \t]*\S', 0, 8),
            ],
            solution=r'''def mayor_menor(lista):
    return max(lista), min(lista)


def promedio(lista):
    return sum(lista) / len(lista)


def invertir(lista):
    return lista[::-1]
'''),
        predict=dict(
            code=r'''a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
t = (1, [2, 3])
t[1].append(9)
print(a, c)
print(t)
''',
            options=['[1, 2, 3, 4] [1, 2, 3]\n(1, [2, 3, 9])', '[1, 2, 3] [1, 2, 3]\n(1, [2, 3, 9])', '[1, 2, 3, 4] [1, 2, 3, 4]\n(1, [2, 3, 9])', '[1, 2, 3, 4] [1, 2, 3]\n(1, [2, 3])'],
            correct=0,
            why='`b = a` no copia: ambos nombres apuntan a la misma lista. `a[:]` sí hace una copia. Y la tupla es inmutable, pero la lista que contiene sigue siendo modificable.'),
        sabotage=dict(
            code=r'''def mayor_menor(lista):
    return min(lista), max(lista)


def promedio(lista):
    return sum(lista) // len(lista)


def invertir(lista):
    lista.reverse()
    return lista


if __name__ == "__main__":
    datos = [4, 9, 2, 7]
    print(mayor_menor(datos))
    print(promedio(datos))
    print(invertir(datos), datos)
''',
            story='Tres saboteadores en una oficina: uno cambió el mayor por el menor, otro redondeó el promedio hacia abajo y el tercero dio vuelta la lista original.',
            bugs=3),
        hints=[
            '`max`, `min` y `sum` ya hacen casi todo; para devolver dos valores sepáralos con una coma.',
            'Para invertir sin tocar la original necesitas una copia: un slice con paso negativo o `reversed`.',
            'El promedio es la suma dividida entre la cantidad de elementos.',
        ]),
    "4.1": dict(
        piece=dict(layer='Validación', name='Normalizador de texto', why='Limpia y compara textos ignorando mayúsculas y signos, para que los datos sean consistentes.'),
        incident=dict(
            story='Soporte: el verificador de palíndromos rechaza la frase "Anita, lava la tina!" aunque la gente jura que se lee igual al revés.',
            log=r'''True
False
''',
            code=r'''def es_palindromo(texto):
    limpio = texto.lower().replace(" ", "")
    return limpio == limpio[::-1]

print(es_palindromo("Anita lava la tina"))
print(es_palindromo("Anita, lava la tina!"))
''',
            options=[
                'lower() y replace() no pueden usarse juntos en la misma línea.',
                'La rebanada [::-1] da la vuelta al texto y también a los espacios, por eso falla.',
                'Solo se quitan los espacios: la coma y el signo de cierre siguen en el texto, así que la comparación falla. Hay que quedarse solo con letras y números, por ejemplo con isalnum().',
                'La función debería comparar con == y también con is, para estar segura.',
            ],
            correct=2,
            why='Quitar espacios no basta cuando hay signos de puntuación: "anita,lavalatina!" no es igual a su reverso. Filtra con "".join(c for c in texto.lower() if c.isalnum()) y el caso límite queda cubierto.'),
        decide=dict(
            kind='tradeoff',
            q='Para saber si un texto es palíndromo comparas limpio == limpio[::-1], que crea una copia al revés. ¿Cuándo cambiarías esa decisión?',
            options=[
                'Nunca: las copias siempre son más rápidas que cualquier otra forma.',
                'Siempre: crear copias es un error de principiante.',
                'Si hubiera que evitar la copia, usarías el método reverse() sobre el texto.',
                'Para textos normales la copia es clara y barata; con textos enormes o memoria justa, usarías dos índices que avanzan desde los extremos y comparan sin copiar.',
            ],
            correct=3,
            why='La rebanada es corta y legible, y para frases o nombres el costo es insignificante. Los dos índices ahorran memoria y cortan al primer fallo, pero cuestan más líneas y más lugares donde equivocarse. Elige por el tamaño real de los datos.'),
        refactor=dict(
            story='El verificador de palíndromos hace su trabajo, pero se enreda con acumuladores y un if que solo devuelve lo que ya sabe.',
            code=r'''def es_palindromo(texto):
    s = ""
    for c in texto:
        if c.isalnum():
            s = s + c.lower()
    r = ""
    for c in s:
        r = c + r
    if s == r:
        return True
    else:
        return False


def iniciales(nombre):
    partes = nombre.split()
    res = ""
    for p in partes:
        res = res + p[0].upper() + "."
    return res
''',
            smells=[
                'Arma el texto limpio y el invertido letra por letra.',
                'Un if que devuelve True o False para decir lo que ya dice la comparación.',
                'Variables como s, r, c y p que no explican nada.',
            ],
            rules=[
                ('Sin return True ni False', r'\breturn\s+(True|False)\b', 0, 0),
                ('Invierte con rebanada', r'\[::-1\]', 1, 99),
                ('Sin else', r'(?m)^[ \t]*else\b', 0, 0),
                ('Como mucho 6 líneas con código', r'(?m)^[ \t]*\S', 0, 6),
            ],
            solution=r'''def es_palindromo(texto):
    limpio = "".join(c.lower() for c in texto if c.isalnum())
    return limpio == limpio[::-1]


def iniciales(nombre):
    return "".join(p[0].upper() + "." for p in nombre.split())
'''),
        predict=dict(
            code=r'''s = "Python"
print(s[1:4])
print(s[-2:])
print(s[::-2])
print(f"{3.14159:.2f}|{'ab':>4}")
''',
            options=['yt\non\nnhy\n3.14|  ab', 'yth\nho\nPtn\n3.14|  ab', 'yth\non\nnhy\n3.14|  ab', 'yth\non\nPtn\n3.14|ab  '],
            correct=2,
            why='El slice `[1:4]` incluye el índice 1 y excluye el 4: "yth". `[::-2]` recorre al revés de dos en dos: "nhy". En el f-string, `.2f` fija dos decimales y `>4` alinea a la derecha en 4 espacios.'),
        sabotage=dict(
            code=r'''def es_palindromo(texto):
    limpio = "".join(c.lower() for c in texto if c != " ")
    return limpio == limpio[::-1]


def iniciales(nombre):
    return "".join(p[0] + "." for p in nombre.split())


if __name__ == "__main__":
    print(es_palindromo("Anita lava la tina"))
    print(iniciales("ana maria lopez"))
''',
            story='El corrector de iniciales dejó las letras en minúscula y el palíndromo se tropezó con una coma. Ana ya no se lee igual de ida y vuelta.',
            bugs=2),
        hints=[
            'Limpia primero el texto: quédate solo con letras y números, todo en minúsculas.',
            'Un palíndromo es igual a su reverso: compara el texto limpio con su versión invertida (un slice).',
            'Para las iniciales, `split()` separa las palabras aunque haya espacios de más.',
        ]),
    "4.2": dict(
        piece=dict(layer='Lógica de negocio', name='Filtros y transformaciones', why='Filtra y transforma listas completas de datos con comprensiones.'),
        incident=dict(
            story='Soporte: el panel de la tienda muestra los números impares dentro de la columna "pares" y nadie entiende por qué.',
            log='pares: [1, 3, 5]',
            code=r'''def pares(numeros):
    return [n for n in numeros if n % 2]

datos = [1, 2, 3, 4, 5]
print("pares:", pares(datos))
''',
            options=[
                'La comprensión debería usar un bucle for tradicional, porque los filtros no funcionan en comprensiones.',
                'La lista datos tiene números impares, y la función no debe cambiar los datos.',
                'n % 2 vale 1 con los impares, y 1 cuenta como verdadero: el filtro se queda con los impares. Hay que comparar con n % 2 == 0.',
                'Falta convertir cada n a float antes de operar con %.',
            ],
            correct=2,
            why='Un número distinto de cero es verdadero, así que "if n % 2" deja pasar justo los impares. No da error y la forma parece correcta, que es lo traicionero. Escribe la condición completa: if n % 2 == 0.'),
        decide=dict(
            kind='edge',
            q='Llega la lista [2, None, 4] porque un sensor falló y cuadrados(numeros) hace n * n para cada elemento. ¿Qué haces?',
            options=[
                'Envolver la comprensión en try/except y devolver [] si algo falla.',
                'Decidir en el borde: validar o filtrar los None al leer los datos, o fallar con un mensaje claro, en vez de tragar el error dentro de la función.',
                'Sustituir None por 0 sin decirle a nadie.',
                'Convertir todo a texto con str() para que nada falle.',
            ],
            correct=1,
            why='Un try/except que devuelve lista vacía esconde el dato dañado y el error aparece lejos de su origen. Limpiar o rechazar al entrar, donde sabes de dónde viene el dato, es más honesto. Si los None son normales y significan "sin dato", filtrarlos explícitamente es válido.'),
        refactor=dict(
            story='Estas funciones hacen lo correcto, pero repiten la misma plantilla de lista, bucle y append tres veces.',
            code=r'''def pares(numeros):
    resultado = []
    for n in numeros:
        if n % 2 == 0:
            resultado.append(n)
    return resultado


def cuadrados(numeros):
    resultado = []
    for n in numeros:
        resultado.append(n * n)
    return resultado


def sumar(numeros):
    total = 0
    for n in numeros:
        total = total + n
    return total
''',
            smells=[
                'Las tres funciones repiten la misma plantilla: lista vacía, bucle, resultado.',
                'Un bucle con append para algo que una comprensión dice en una línea.',
                'Suma a mano algo que Python ya sabe sumar.',
            ],
            rules=[
                ('Sin append', r'\.append\(', 0, 0),
                ('Sin bucles for sueltos', r'(?m)^[ \t]*for\b', 0, 0),
                ('Usa sum', r'\bsum\(', 1, 99),
                ('Como mucho 6 líneas con código', r'(?m)^[ \t]*\S', 0, 6),
            ],
            solution=r'''def pares(numeros):
    return [n for n in numeros if n % 2 == 0]


def cuadrados(numeros):
    return [n * n for n in numeros]


def sumar(numeros):
    return sum(numeros)
'''),
        predict=dict(
            code=r'''n = [1, 2, 3, 4]
x = [i * 2 for i in n if i % 2]
y = {i: i * i for i in n if i > 2}
z = [i for i in range(10)][2:5]
print(x, y, z)
''',
            options=['[4, 8] {3: 9, 4: 16} [2, 3, 4]', '[2, 6] {3: 9, 4: 16} [2, 3, 4, 5]', '[2, 6] {1: 1, 2: 4} [2, 3, 4]', '[2, 6] {3: 9, 4: 16} [2, 3, 4]'],
            correct=3,
            why='En `if i % 2` el resto 1 cuenta como verdadero, así que filtra los impares (1 y 3). El slice `[2:5]` toma los índices 2, 3 y 4.'),
        sabotage=dict(
            code=r'''def pares(numeros):
    return [n for n in numeros if n % 2 == 1]


def cuadrados(numeros):
    return [n * 2 for n in numeros]


def sumar(numeros):
    return sum(n for n in numeros)


if __name__ == "__main__":
    datos = [1, 2, 3, 4, 5]
    print(pares(datos), cuadrados(datos), sumar(datos))
''',
            story='La fábrica de cuadrados empezó a producir dobles, y la sección de pares despidió a todos los números pares.',
            bugs=2),
        hints=[
            'Una comprensión tiene la forma `[expresión for x in lista]` y puede llevar un `if` al final.',
            '`pares` necesita el `if`; `cuadrados` solo transforma cada elemento; `sumar` puede apoyarse en `sum`.',
            'El filtro de pares pregunta por el resto al dividir entre 2.',
        ]),
    "5.1": dict(
        piece=dict(layer='Modelo de datos', name='Estructuras de datos', why='Organiza la información en diccionarios y listas, y la consulta sin romperse si falta algo.'),
        incident=dict(
            story='Soporte: la pantalla de perfiles se cae al llegar al segundo usuario, Luis, que todavía no cargó su dirección.',
            log='Ana vive en Quito\nTraceback (most recent call last):\n  File "main.py", line 9, in <module>\n    print(u["nombre"], "vive en", ciudad_de(u))\n  File "main.py", line 2, in ciudad_de\n    return usuario["direccion"]["ciudad"]\nKeyError: \'direccion\'',
            code=r'''def ciudad_de(usuario):
    return usuario["direccion"]["ciudad"]

usuarios = [
    {"nombre": "Ana", "direccion": {"ciudad": "Quito"}},
    {"nombre": "Luis"},
]
for u in usuarios:
    print(u["nombre"], "vive en", ciudad_de(u))
''',
            options=[
                'Los diccionarios no admiten otros diccionarios adentro; hay que usar listas.',
                'La lista usuarios tiene un error de sintaxis en la coma final.',
                'El bucle for debería recorrer usuarios.keys() en lugar de usuarios.',
                'La función da por hecho que las claves siempre existen; con datos incompletos, el acceso directo con corchetes lanza KeyError.',
            ],
            correct=3,
            why='Con corchetes, una clave ausente es un error. Los datos reales vienen incompletos, así que usa usuario.get("direccion", {}).get("ciudad", "Desconocida") para que cada nivel tenga un valor por defecto.'),
        decide=dict(
            kind="edge",
            q='Tu función contar_palabras recibe un texto vacío (""), porque alguien envió un formulario sin llenar. ¿Qué debería devolver?',
            options=[
                'Lanzar una excepción: un texto vacío es siempre un error del usuario.',
                'None, para avisar de que no se pudo contar nada.',
                'Un diccionario vacío: no hay palabras, así que no hay nada que contar, y quien llama puede seguir usando el resultado.',
                '{"": 1}, porque el texto vacío cuenta como una palabra.',
            ],
            correct=2,
            why='Devolver el mismo tipo de resultado (un diccionario) evita que quien llama tenga que revisar casos especiales. Cambiarías de opinión si "texto vacío" fuera un dato inválido para tu negocio: ahí sí convendría avisar con un error.'),
        refactor=dict(
            story='El servicio de perfiles lo escribió un practicante con prisa: hace lo correcto, pero cuesta leerlo.',
            code=r'''def contar_palabras(texto):
    d = {}
    lista = texto.lower().split()
    for i in range(len(lista)):
        if lista[i] in d.keys():
            d[lista[i]] = d[lista[i]] + 1
        else:
            d[lista[i]] = 1
    return d

def unicos(lista):
    r = []
    for i in range(len(lista)):
        if lista[i] not in r:
            r.append(lista[i])
    return r

def ciudad_de(usuario):
    if "direccion" in usuario:
        if "ciudad" in usuario["direccion"]:
            return usuario["direccion"]["ciudad"]
        else:
            return "Desconocida"
    else:
        return "Desconocida"
''',
            smells=[
                'Se recorre por posición con índices, y el mismo lista[i] se repite por todas partes.',
                'Hay variables de una sola letra que no dicen qué guardan.',
                'ciudad_de pregunta nivel por nivel y repite el mismo valor por defecto en dos sitios.',
            ],
            rules=[
                ('Sin range(len(...))', r"range\(len\(", 0, 0),
                ('Sin .keys() innecesario', r"\.keys\(\)", 0, 0),
                ('Sin else', r"(?m)^[ \t]*else\b", 0, 0),
                ('Sin nombres de una letra (d, r)', r"\b[dr]\b", 0, 0),
            ],
            solution=r'''def contar_palabras(texto):
    conteo = {}
    for palabra in texto.lower().split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo

def unicos(lista):
    vistos = []
    for elemento in lista:
        if elemento not in vistos:
            vistos.append(elemento)
    return vistos

def ciudad_de(usuario):
    return usuario.get("direccion", {}).get("ciudad", "Desconocida")
'''),
        predict=dict(
            code=r'''d = {"a": 1}
d["b"] = d.get("c", 0) + 1
s = {1, 2, 2, 3}
print(d)
print(len(s))
print("a" in d, 1 in d)
''',
            options=["{'a': 1, 'b': 1}\n4\nTrue False", "{'a': 1}\n3\nTrue False", "{'a': 1, 'b': 1}\n3\nTrue False", "{'a': 1, 'b': 1}\n3\nTrue True"],
            correct=2,
            why='`d.get("c", 0)` devuelve 0 sin romper ni crear la clave. El set elimina el 2 repetido (quedan 3 elementos) y el operador `in` en un diccionario mira las claves, no los valores.'),
        sabotage=dict(
            code=r'''def contar_palabras(texto):
    conteo = {}
    for palabra in texto.split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def unicos(lista):
    vistos = set()
    resultado = []
    for x in lista:
        if x not in vistos:
            vistos.add(x)
            resultado.append(x)
    return resultado


def ciudad_de(usuario):
    return usuario["direccion"]["ciudad"]


if __name__ == "__main__":
    print(contar_palabras("el gato y el perro"))
    print(unicos([3, 1, 3, 2, 1]))
    print(ciudad_de({"nombre": "Ana"}))
''',
            story='El conserje contó "El" y "el" como dos palabras distintas, y cuando un usuario no tenía dirección, el sistema entró en pánico.',
            bugs=2),
        hints=[
            '`dict.get(clave, valor_por_defecto)` evita el `KeyError`; un `set` te dice qué elementos ya viste.',
            'Para contar, recorre las palabras en minúscula y suma uno a su entrada; para `unicos`, agrega a la lista solo lo que no esté en el set.',
            'Para `ciudad_de`, encadena dos `get`: ¿qué debe devolver el primero si no hay dirección?',
        ]),
    "5.2": dict(
        piece=dict(layer='Modelo de datos', name='Lector de pedidos JSON', why='Convierte un pedido en JSON a datos que el sistema entiende y resume.'),
        incident=dict(
            story='Soporte: el servicio de pedidos rechaza todos los pedidos de Ana con un error de JSON que nadie entiende.',
            log=r'''Traceback (most recent call last):
  File "main.py", line 5, in <module>
    datos = json.loads(texto)
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
''',
            code=r'''import json

pedido = {"cliente": "Ana", "items": [{"nombre": "Lápiz", "precio": 2.5, "cantidad": 4}]}
texto = str(pedido)
datos = json.loads(texto)
print(datos["cliente"])
''',
            options=[
                'json.loads no acepta diccionarios con listas dentro.',
                'str(pedido) produce la representación de Python, con comillas simples, que no es JSON válido; para generar JSON hay que usar json.dumps(pedido).',
                'El nombre "Lápiz" lleva tilde y JSON no admite tildes.',
                'Falta importar el módulo sys antes de usar json.',
            ],
            correct=1,
            why='str() de un diccionario da el formato de Python (comillas simples), y JSON exige comillas dobles: por eso json.loads lanza JSONDecodeError. Para escribir JSON usa json.dumps(pedido) (con ensure_ascii=False si quieres conservar las tildes).'),
        decide=dict(
            kind='tradeoff',
            q='Al sumar el total de un pedido, un item llega sin el campo "precio". ¿Lees item["precio"] o item.get("precio", 0)?',
            options=[
                'item.get("precio", 0): así nunca se cae, y un precio faltante simplemente vale cero.',
                'try/except Exception con pass para ignorar el item dañado.',
                'item["precio"]: si falta, falla con KeyError en el punto exacto, y capturas ese error donde reportas pedidos inválidos.',
                'Añadir el campo a mano en el código con un precio inventado.',
            ],
            correct=2,
            why='Fallar fuerte y pronto evita facturar un pedido con un precio que se perdió en silencio, y el KeyError dice qué falta. Un valor por defecto vale cuando "sin precio" realmente significa cero, por ejemplo regalos de cortesía, y está documentado.'),
        refactor=dict(
            story='Estas funciones leen y arman pedidos bien, pero con nombres de una letra y diccionarios armados casilla por casilla.',
            code=r'''import json


def resumen_pedido(texto_json):
    d = json.loads(texto_json)
    u = 0
    t = 0
    for i in d["items"]:
        u = u + i["cantidad"]
        t = t + i["precio"] * i["cantidad"]
    res = {}
    res["cliente"] = d["cliente"]
    res["unidades"] = u
    res["total"] = t
    return res


def pedido_a_json(cliente, total):
    r = {}
    r["cliente"] = cliente
    r["total"] = total
    return json.dumps(r, ensure_ascii=False)
''',
            smells=[
                'Nombres como d, u, t, i y r que no dicen qué guardan.',
                'Los diccionarios se arman clave por clave en vez de escribirse de una vez.',
                'Dos bucles manuales de suma donde una comprensión basta.',
            ],
            rules=[
                ('Sin nombres de una letra', r'\b[a-z]\b', 0, 0),
                ('Sin asignar claves una por una', r'\w+\["\w+"\]\s*=', 0, 0),
                ('Usa sum', r'\bsum\(', 1, 99),
                ('Como mucho 10 líneas con código', r'(?m)^[ \t]*\S', 0, 10),
            ],
            solution=r'''import json


def resumen_pedido(texto_json):
    pedido = json.loads(texto_json)
    unidades = sum(item["cantidad"] for item in pedido["items"])
    total = sum(item["precio"] * item["cantidad"] for item in pedido["items"])
    return {"cliente": pedido["cliente"], "unidades": unidades, "total": total}


def pedido_a_json(cliente, total):
    return json.dumps({"cliente": cliente, "total": total}, ensure_ascii=False)
'''),
        predict=dict(
            code=r'''import json
t = '{"a": [1, 2], "b": null, "c": true}'
d = json.loads(t)
print(d["b"], d["c"])
print(json.dumps({"x": None, "y": False}))
print(type(d["a"]).__name__)
''',
            options=['None True\n{"x": null, "y": false}\nlist', 'null true\n{"x": None, "y": False}\nlist', "None True\n{'x': None, 'y': False}\nlist", 'None True\n{"x": null, "y": false}\ndict'],
            correct=0,
            why='Al leer JSON, `null`, `true` y `false` se vuelven `None`, `True` y `False`; al escribirlo vuelven a su forma JSON, con comillas dobles. Un arreglo JSON se convierte en una `list`.'),
        sabotage=dict(
            code=r'''import json


def resumen_pedido(texto_json):
    pedido = json.loads(texto_json)
    unidades = sum(item["cantidad"] for item in pedido["items"])
    total = sum(item["precio"] + item["cantidad"] for item in pedido["items"])
    return {"cliente": pedido["cliente"], "unidades": unidades, "total": total}


def pedido_a_json(cliente, total):
    return str({"cliente": cliente, "total": total})


if __name__ == "__main__":
    ejemplo = '{"cliente": "Ana", "items": [{"nombre": "Lápiz", "precio": 2.5, "cantidad": 4}]}'
    print(resumen_pedido(ejemplo))
    print(pedido_a_json("Ana", 10.0))
''',
            story='El pedido de Ana salió con comillas simples y precios sumados a las cantidades. El servidor lo leyó, suspiró y respondió con un error.',
            bugs=2),
        hints=[
            '`json.loads` convierte texto en estructuras de Python; `json.dumps` hace lo contrario.',
            'Recorre `items` acumulando unidades y precio por cantidad; devuelve un diccionario nuevo con tres claves.',
            'Para conservar las tildes, `json.dumps` tiene un parámetro llamado `ensure_ascii`.',
        ]),
    "6.1": dict(
        piece=dict(layer='Modelo de datos', name='Cuenta bancaria', why='Modela una entidad con sus datos y las reglas que la protegen (clase con saldo).'),
        incident=dict(
            story='Soporte: una clienta "depositó" -500 y su saldo bajó, sin ninguna comprobación de si tenía fondos.',
            log='Ana: $-400.00',
            code=r'''class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self._saldo = saldo_inicial

    def depositar(self, monto):
        self._saldo += monto
        return True

cuenta = CuentaBancaria("Ana", 100)
cuenta.depositar(-500)
print(f"{cuenta.titular}: ${cuenta._saldo:.2f}")
''',
            options=[
                '__init__ debería inicializar _saldo en 0 y no usar el saldo inicial.',
                'La propiedad saldo no está definida, y por eso el saldo se calcula mal.',
                'El formato :.2f convierte los números negativos al revés.',
                'depositar no valida que el monto sea mayor que 0: un depósito negativo funciona como un retiro sin comprobar saldo, y devuelve True como si todo fuera bien.',
            ],
            correct=3,
            why='El método acepta cualquier número, y un monto negativo resta saldo saltándose las reglas de retirar. No hay error, solo dinero que desaparece. Arréglalo con if monto > 0: ... return True, y return False en caso contrario.'),
        decide=dict(
            kind='edge',
            q='Una cuenta tiene exactamente 100 de saldo y piden retirar(100). ¿Debe permitirse?',
            options=[
                'No: una cuenta nunca puede quedar en cero.',
                'Sí: el límite es el saldo, así que la condición es 0 < monto <= saldo (menor o igual, no solo menor).',
                'Solo si el cliente escribe la palabra "todo".',
                'Da igual: nadie retira justo todo el saldo en la vida real.',
            ],
            correct=1,
            why='Retirar todo el saldo es completamente válido; usar < en vez de <= bloquearía justo ese caso límite, y es un error clásico. Si el banco exigiera un saldo mínimo, la regla cambiaría a monto <= saldo - minimo.'),
        refactor=dict(
            story='La cuenta funciona al pie de la letra, pero la lógica de retirar se esconde en tres niveles de if/else.',
            code=r'''class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self._saldo = saldo_inicial

    @property
    def saldo(self):
        return self._saldo

    def depositar(self, monto):
        if monto > 0:
            self._saldo = self._saldo + monto
            return True
        else:
            return False

    def retirar(self, monto):
        if monto > 0:
            if monto <= self._saldo:
                self._saldo = self._saldo - monto
                return True
            else:
                return False
        else:
            return False

    def __str__(self):
        return self.titular + ": $" + "%.2f" % self._saldo
''',
            smells=[
                'Los else solo existen para devolver False, y los if anidados esconden la regla.',
                'Reasigna self._saldo = self._saldo + algo en lugar de usar el operador corto.',
                'Arma el texto pegando con + y el formato antiguo de %.',
            ],
            rules=[
                ('Sin else', r'(?m)^[ \t]*else\b', 0, 0),
                ('Sin reasignar el saldo a sí mismo', r'self\._saldo\s*=\s*self\._saldo', 0, 0),
                ('Condición encadenada', r'0\s*<\s*monto\s*<=', 1, 99),
                ('Usa un f-string', r'\bf"', 1, 99),
            ],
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
'''),
        predict=dict(
            code=r'''class A:
    n = 0
    def __init__(self):
        self.n += 1
a = A()
b = A()
A.n = 10
print(a.n, b.n, A.n)
c = A()
print(c.n)
''',
            options=['10 10 10\n11', '1 1 10\n11', '2 2 10\n11', '1 1 10\n1'],
            correct=1,
            why='`self.n += 1` lee el atributo de la clase pero guarda uno nuevo en la instancia, así que a y b quedan con 1. `A.n = 10` solo cambia la clase; por eso c parte de 10 y termina en 11.'),
        sabotage=dict(
            code=r'''class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self._saldo = saldo_inicial

    @property
    def saldo(self):
        return self._saldo

    def depositar(self, monto):
        if monto >= 0:
            self._saldo += monto
            return True
        return False

    def retirar(self, monto):
        if 0 < monto < self._saldo:
            self._saldo -= monto
            return True
        return False

    def __str__(self):
        return f"{self.titular}: ${self._saldo:.1f}"


if __name__ == "__main__":
    cuenta = CuentaBancaria("Ana", 100)
    cuenta.depositar(50)
    cuenta.retirar(30)
    print(cuenta)
''',
            story='El banco aceptó depósitos de cero pesos con aplausos, rechazó a un cliente que quería retirar todo su saldo y mostró los centavos a medias.',
            bugs=3),
        hints=[
            'Guarda el saldo en un atributo con guion bajo y expónlo con `@property`, sin setter.',
            'Cada método valida el monto antes de modificar el saldo y devuelve `True` o `False`.',
            'Retirar exige a la vez monto mayor que 0 y no mayor que el saldo: se puede encadenar `0 < monto <= saldo`.',
        ]),
    "6.2": dict(
        piece=dict(layer='Lógica de negocio', name='Figuras y polimorfismo', why='Trata objetos distintos con la misma interfaz, para sumar o calcular sin importar el tipo.'),
        incident=dict(
            story='Soporte: al añadir los triángulos al catálogo, el cálculo del área total se cae con un error que dice que "cada figura calcula su área".',
            log=r'''Traceback (most recent call last):
  File "main.py", line 14, in <module>
    print(sum(f.area() for f in figuras))
  File "main.py", line 14, in <genexpr>
    print(sum(f.area() for f in figuras))
  File "main.py", line 3, in area
    raise NotImplementedError("cada figura calcula su área")
NotImplementedError: cada figura calcula su área
''',
            code=r'''class Figura:
    def area(self):
        raise NotImplementedError("cada figura calcula su área")

class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura / 2

figuras = [Triangulo(3, 4)]
print(sum(f.area() for f in figuras))
''',
            options=[
                'El método de Triangulo se llama calcular_area y no area: no sobrescribe el de Figura, así que se ejecuta el de la clase base, que lanza el error. Hay que nombrarlo area.',
                'Triangulo no puede heredar de Figura porque Figura lanza un error.',
                'sum no funciona con objetos, solo con números.',
                'Falta el método __init__ en la clase Figura.',
            ],
            correct=0,
            why='Para que una subclase reemplace un método, debe llamarse exactamente igual. Con otro nombre, Python usa el de la clase base, que aquí hace justo lo que debe: avisar que falta implementar area(). Renombra calcular_area a area.'),
        decide=dict(
            kind='tradeoff',
            q='Mañana agregan Triángulo, Rombo y Elipse. Tu función de área total puede mirar el tipo de cada figura con isinstance, o llamar siempre a figura.area(). ¿Qué eliges?',
            options=[
                'isinstance con una cadena de if: el código queda en un solo lugar y es fácil de seguir.',
                'Un diccionario global con los nombres de las clases y fórmulas copiadas.',
                'Guardar el tipo de figura en un texto y comparar con ==.',
                'Llamar figura.area() y que cada clase sepa calcular la suya: agregar una figura nueva no obliga a tocar la función de área total.',
            ],
            correct=3,
            why='El polimorfismo reparte la responsabilidad: cada figura conoce su fórmula y el código que las usa no cambia. La cadena de isinstance es más simple con dos tipos fijos y que nunca crecerán, pero se vuelve una trampa cuando aparecen más.'),
        refactor=dict(
            story='El cálculo de área total funciona, pero revisa el tipo de cada figura a mano y el valor de pi está escrito a mano.',
            code=r'''class Figura:
    def area(self):
        raise NotImplementedError("cada figura calcula su área")


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.14159265358979 * self.radio * self.radio


class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado * self.lado


def area_total(figuras):
    total = 0
    for f in figuras:
        if isinstance(f, Circulo):
            total = total + 3.14159265358979 * f.radio * f.radio
        elif isinstance(f, Cuadrado):
            total = total + f.lado * f.lado
    return total
''',
            smells=[
                'area_total copia las fórmulas que ya viven dentro de cada clase.',
                'Pregunta el tipo de cada figura: una figura nueva obligaría a editarla.',
                'El valor de pi está escrito a mano, con decimales cortados, en dos sitios.',
            ],
            rules=[
                ('Sin isinstance', r'isinstance', 0, 0),
                ('Usa math.pi', r'math\.pi', 1, 99),
                ('Sin número mágico para pi', r'3\.14', 0, 0),
                ('Sin bucle for suelto', r'(?m)^[ \t]*for\b', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''class A:
    def hola(self):
        return "A"
    def saluda(self):
        return "hola " + self.hola()
class B(A):
    def hola(self):
        return "B"
class C(B):
    def saluda(self):
        return super().saluda() + "!"
print(C().saluda())
print(isinstance(C(), A), issubclass(A, B))
''',
            options=['hola A!\nTrue False', 'hola B!\nTrue True', 'hola B!\nTrue False', 'hola B\nTrue False'],
            correct=2,
            why='`super().saluda()` ejecuta el de A, pero `self.hola()` busca desde el objeto real (de clase C) y encuentra el de B. Además C es una A, pero A no es subclase de B.'),
        sabotage=dict(
            code=r'''import math


class Figura:
    def area(self):
        return 0


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio * 2


class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado * 2


def area_total(figuras):
    return sum(f.area() for f in figuras)


if __name__ == "__main__":
    print(round(area_total([Circulo(1), Cuadrado(2)]), 2))
''',
            story='El arquitecto confundió el área con el perímetro, y la figura base prometió calcular algo sin saber qué es. Los círculos están ofendidos.',
            bugs=3),
        hints=[
            'Una clase base cuyo método obliga a las hijas a reemplazarlo.',
            'Cada hija guarda sus medidas en el constructor y calcula su área con su fórmula; `math.pi` te da π.',
            '`area_total` no necesita saber qué figura es cada una: solo llama a `area()` en cada elemento.',
        ]),
    "7.1": dict(
        piece=dict(layer='Validación', name='Manejo de errores', why='Atrapa las entradas inválidas y responde con un error claro en lugar de caerse.'),
        incident=dict(
            story='Soporte: el formulario de registro se cierra con un error rojo cuando alguien escribe "abc" como edad.',
            log='Edad: 25\nTraceback (most recent call last):\n  File "main.py", line 11, in <module>\n    print("Edad:", edad_segura(entrada))\n  File "main.py", line 8, in edad_segura\n    return leer_edad(texto)\n  File "main.py", line 2, in leer_edad\n    edad = int(texto)\nValueError: invalid literal for int() with base 10: \'abc\'',
            code=r'''def leer_edad(texto):
    edad = int(texto)
    if edad < 0 or edad > 120:
        raise ValueError("La edad debe estar entre 0 y 120")
    return edad

def edad_segura(texto):
    return leer_edad(texto)

for entrada in ["25", "abc", "300"]:
    print("Edad:", edad_segura(entrada))
''',
            options=[
                'int() no sirve para edades; hay que usar float() para que acepte letras.',
                'Nadie atrapa el ValueError: edad_segura promete devolver -1 pero no tiene try/except, así que el error sube hasta el programa.',
                'El rango de 0 a 120 está mal escrito y por eso rechaza "abc".',
                'La lista de entradas tiene un valor de más; basta con quitar "abc".',
            ],
            correct=1,
            why='La conversión falla con texto que no es un número y nadie captura la excepción. Envuelve la llamada en edad_segura con try y except ValueError, y devuelve -1 en el except.'),
        decide=dict(
            kind="tradeoff",
            q='En edad_segura necesitas atrapar errores. ¿Qué escribes después del except?',
            code=r'''try:
    return leer_edad(texto)
except ???:
    return -1
''',
            options=[
                'ValueError: atrapas justo el error que esperas; si ocurre otro, no lo escondes.',
                'Nada (except a secas): atrapa todo y así nunca más se cae el programa.',
                'Exception, y dentro del except un print que diga "algo salió mal".',
                'No usar try: es mejor que el programa se caiga siempre para enterarse.',
            ],
            correct=0,
            why='Atrapar solo lo que sabes manejar evita esconder bugs reales (un nombre mal escrito, un Ctrl+C). Atrapar todo sería razonable solo en la frontera del programa, donde registras el error antes de seguir.'),
        refactor=dict(
            story='La validación de edades funciona, pero tiene más pisos que un edificio de oficinas.',
            code=r'''def leer_edad(texto):
    try:
        x = int(texto)
    except ValueError:
        raise ValueError("La edad debe ser un número")
    if x >= 0:
        if x <= 120:
            return x
        else:
            raise ValueError("La edad debe estar entre 0 y 120")
    else:
        raise ValueError("La edad debe estar entre 0 y 120")

def edad_segura(texto):
    try:
        r = leer_edad(texto)
        return r
    except:
        return -1
''',
            smells=[
                'El mismo mensaje de error aparece escrito dos veces.',
                'Los if anidados y los else esconden una sola condición: estar dentro de un rango.',
                'Un except sin tipo atrapa hasta errores que no esperabas.',
            ],
            rules=[
                ('Sin except desnudo', r"except\s*:", 0, 0),
                ('Sin else', r"(?m)^[ \t]*else\b", 0, 0),
                ('Sin if anidados', r"(?m)^ {8,}if\b", 0, 0),
                ('Sin nombres de una letra (x, r)', r"\b[xr]\b", 0, 0),
            ],
            solution=r'''def leer_edad(texto):
    try:
        edad = int(texto)
    except ValueError:
        raise ValueError("La edad debe ser un número")
    if not 0 <= edad <= 120:
        raise ValueError("La edad debe estar entre 0 y 120")
    return edad

def edad_segura(texto):
    try:
        return leer_edad(texto)
    except ValueError:
        return -1
'''),
        predict=dict(
            code=r'''def f():
    try:
        return "try"
    finally:
        print("finally")

def g(x):
    try:
        return 10 / x
    except ZeroDivisionError:
        return "cero"
    else:
        return "ok"

print(f())
print(g(0), g(2))
''',
            options=['finally\ntry\ncero 5.0', 'try\nfinally\ncero 5.0', 'finally\ntry\ncero ok', 'finally\ntry\ncero 5'],
            correct=0,
            why='El `finally` siempre corre, incluso con un `return` en el `try`, antes de entregar el valor. Y como `try` ya hizo `return` con 5.0, el bloque `else` nunca se alcanza.'),
        sabotage=dict(
            code=r'''def leer_edad(texto):
    try:
        edad = int(texto)
    except TypeError:
        raise ValueError("La edad debe ser un número")
    if edad < 0 or edad > 120:
        raise ValueError("La edad debe estar entre 0 y 120")
    return edad


def edad_segura(texto):
    try:
        return leer_edad(texto)
    except ValueError:
        return 0


if __name__ == "__main__":
    print(edad_segura("25"), edad_segura("abc"), edad_segura("200"))
''',
            story='El validador atrapó la excepción equivocada y el programa se cayó con un traceback. Los que sobrevivieron recibieron la edad 0 como premio de consolación.',
            bugs=2),
        hints=[
            'Convierte con `int` dentro de un `try` y atrapa `ValueError`.',
            'Después de convertir, revisa el rango y lanza tu propio `ValueError` con `raise`; `edad_segura` reutiliza `leer_edad`.',
            'Dentro de `edad_segura`, otro `try/except ValueError` que devuelva `-1`.',
        ]),
    "7.2": dict(
        piece=dict(layer='Persistencia', name='Archivo de notas', why='Guarda y lee datos en archivos para que sobrevivan cuando el programa se cierra.'),
        incident=dict(
            story='Soporte: el profesor agregó las notas 9 y luego 8 y en el archivo apareció una sola nota de 98 que lo dejó sin recreo.',
            log='[98.0]',
            code=r'''def agregar_nota(ruta, nota):
    with open(ruta, "a", encoding="utf-8") as f:
        f.write(str(nota))

def leer_notas(ruta):
    with open(ruta, encoding="utf-8") as f:
        return [float(linea) for linea in f if linea.strip()]

agregar_nota("notas_demo.txt", 9)
agregar_nota("notas_demo.txt", 8)
print(leer_notas("notas_demo.txt"))
''',
            options=[
                'float() no puede convertir líneas que terminan en salto de línea.',
                'Abrir con "a" borra el contenido anterior, así que las notas se pierden.',
                'agregar_nota escribe cada nota sin "\\n" al final, por eso 9 y 8 quedan pegadas como 98 en la misma línea. Hay que escribir f"{nota}\\n".',
                'La comprensión debería usar readlines() en lugar de iterar el archivo.',
            ],
            correct=2,
            why='write no añade el salto de línea por ti: lo que escribes es lo que queda. Sin "\\n" al final, la siguiente nota se pega a la anterior y float() lee 98 sin quejarse. Escribe f.write(f"{nota}\\n").'),
        decide=dict(
            kind='tradeoff',
            q='El archivo de notas podría llegar a millones de líneas. Para leerlo, ¿haces texto = f.read() y lo partes, o iteras línea por línea con for linea in f?',
            options=[
                'Iterar línea por línea: la memoria se mantiene constante; leer todo de golpe solo conviene cuando el archivo es pequeño y quieres simplicidad.',
                'Leer todo de golpe, porque es siempre más rápido que iterar.',
                'Leer un carácter a la vez con f.read(1) para controlar la memoria al máximo.',
                'Da igual: Python siempre carga el archivo completo al abrirlo.',
            ],
            correct=0,
            why='Iterar un archivo lo lee por trozos, así que un archivo de 10 GB no te revienta la memoria. Con 20 notas, leer todo con read() es igual de válido y quizá más claro. Medir con datos reales manda más que la teoría.'),
        refactor=dict(
            story='Las funciones de archivos funcionan, pero abren y cierran a mano y arman la lista con un bucle largo.',
            code=r'''def guardar_notas(ruta, notas):
    f = open(ruta, "w", encoding="utf-8")
    for nota in notas:
        f.write(str(nota) + "\n")
    f.close()


def leer_notas(ruta):
    try:
        f = open(ruta, encoding="utf-8")
        lineas = f.readlines()
        f.close()
    except FileNotFoundError:
        return []
    resultado = []
    for linea in lineas:
        if linea.strip() != "":
            resultado.append(float(linea))
    return resultado


def agregar_nota(ruta, nota):
    f = open(ruta, "a", encoding="utf-8")
    f.write(str(nota) + "\n")
    f.close()
''',
            smells=[
                'Abre y cierra los archivos a mano: si algo falla antes del close, el archivo queda abierto.',
                'Arma la lista de notas con un bucle y un append, cuando cabe en una comprensión.',
                'Repite el mismo patrón de abrir, escribir y cerrar en dos funciones.',
            ],
            rules=[
                ('Usa with al abrir', r'\bwith\s+open\(', 3, 99),
                ('Sin close manual', r'\.close\(\)', 0, 0),
                ('Sin append', r'\.append\(', 0, 0),
                ('Como mucho 14 líneas con código', r'(?m)^[ \t]*\S', 0, 14),
            ],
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
'''),
        predict=dict(
            code=r'''with open("t.txt", "w") as f:
    f.write("a\nb\n")
with open("t.txt", "a") as f:
    f.write("c")
with open("t.txt") as f:
    print(f.readline().strip(), f.read().split())
print(f.closed)
''',
            options=["a ['a', 'b', 'c']\nTrue", "a ['b', 'c']\nFalse", 'a b c\nTrue', "a ['b', 'c']\nTrue"],
            correct=3,
            why='`readline` ya consumió la primera línea, así que `read` entrega el resto: `b` y `c`. Al salir del bloque `with`, el archivo queda cerrado automáticamente.'),
        sabotage=dict(
            code=r'''def guardar_notas(ruta, notas):
    with open(ruta, "w", encoding="utf-8") as f:
        for nota in notas:
            f.write(f"{nota} ")


def leer_notas(ruta):
    try:
        with open(ruta, encoding="utf-8") as f:
            return [int(linea) for linea in f if linea.strip()]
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
            story='Las notas quedaron todas en una sola línea gigante, y cuando por fin se leyeron, el 8.5 reventó el programa. El profe prefirió no mirar.',
            bugs=2),
        hints=[
            'Abre el archivo con `with open(...)` para que se cierre solo.',
            'Guardar usa el modo "w", agregar usa el modo "a"; para leer, maneja `FileNotFoundError`.',
            'Al leer, cada línea llega con su salto de línea final y puede venir vacía: `strip()` te ayuda a descartarla.',
        ]),
    "8.1": dict(
        piece=dict(layer='Lógica de negocio', name='Reloj del negocio', why='Calcula plazos y días entre fechas: vencimientos, entregas y recordatorios.'),
        incident=dict(
            story='Soporte: la agenda dice que el 1 de enero de 2024, un lunes, cae en martes, y toda la semana de reuniones salió corrida.',
            log=r'''martes
lunes
''',
            code=r'''from datetime import date

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]

def dia_semana(fecha):
    return DIAS[date.fromisoformat(fecha).isoweekday() % 7]

print(dia_semana("2024-01-01"))
print(dia_semana("2024-01-07"))
''',
            options=[
                'date.fromisoformat no puede leer fechas del año 2024.',
                'isoweekday() cuenta de 1 (lunes) a 7 (domingo), mientras que la lista DIAS se indexa desde 0: todo sale corrido un día. Se arregla usando weekday(), que va de 0 a 6.',
                'La lista DIAS está mal ordenada y debería empezar en domingo.',
                'Falta convertir la fecha a número con int() antes de pasarla a date.',
            ],
            correct=1,
            why='weekday() devuelve 0 para el lunes, que es la posición del lunes en la lista; isoweekday() devuelve 1. El % 7 solo ocultó el problema con el domingo (7 % 7 = 0, y salió "lunes"). Usa DIAS[date.fromisoformat(fecha).weekday()].'),
        decide=dict(
            kind='edge',
            q='dias_entre("2023-02-29", "2024-03-01") recibe una fecha que no existe, porque 2023 no fue bisiesto. date.fromisoformat lanza ValueError. ¿Qué haces?',
            options=[
                'Capturarlo dentro de dias_entre y devolver 0 para que el programa siga.',
                'Corregir la fecha sumando uno al mes para que exista.',
                'Dejar que el ValueError suba con su mensaje claro y manejarlo donde se lee la entrada, para decirle a la persona qué fecha falló.',
                'Reemplazar la fecha inválida por la de hoy.',
            ],
            correct=2,
            why='Una fecha imposible es un dato malo y no merece una respuesta inventada: el error ya dice qué pasó. Quien lee la entrada es quien sabe si pedir otra fecha o rechazar el archivo. Si procesaras miles de filas, lo razonable sería registrar las filas inválidas y seguir con las demás.'),
        refactor=dict(
            story='Las tres funciones funcionan, pero la clase de fecha se arma a mano, los días de la semana salen de un if gigante y el conteo es manual.',
            code=r'''from datetime import date
from collections import Counter


def dias_entre(fecha1, fecha2):
    a = fecha1.split("-")
    b = fecha2.split("-")
    d1 = date(int(a[0]), int(a[1]), int(a[2]))
    d2 = date(int(b[0]), int(b[1]), int(b[2]))
    return (d2 - d1).days


def dia_semana(fecha):
    p = fecha.split("-")
    n = date(int(p[0]), int(p[1]), int(p[2])).weekday()
    if n == 0:
        return "lunes"
    elif n == 1:
        return "martes"
    elif n == 2:
        return "miércoles"
    elif n == 3:
        return "jueves"
    elif n == 4:
        return "viernes"
    elif n == 5:
        return "sábado"
    else:
        return "domingo"


def mas_comunes(palabras, n):
    cuenta = {}
    for p in palabras:
        if p in cuenta:
            cuenta[p] = cuenta[p] + 1
        else:
            cuenta[p] = 1
    pares = list(cuenta.items())
    pares.sort(key=lambda x: -x[1])
    return pares[:n]
''',
            smells=[
                'Parte la fecha con split y convierte cada pedazo, cuando el texto ya viene en formato ISO.',
                'Una escalera de elif para traducir un número a un nombre.',
                'Cuenta las palabras a mano, aunque existe una herramienta para eso en la biblioteca estándar.',
            ],
            rules=[
                ('Usa fromisoformat', r'fromisoformat', 1, 99),
                ('Sin elif', r'(?m)^[ \t]*elif\b', 0, 0),
                ('Usa Counter', r'Counter\(', 1, 99),
                ('Como mucho 12 líneas con código', r'(?m)^[ \t]*\S', 0, 12),
            ],
            solution=r'''from datetime import date
from collections import Counter

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def dias_entre(fecha1, fecha2):
    return (date.fromisoformat(fecha2) - date.fromisoformat(fecha1)).days


def dia_semana(fecha):
    return DIAS[date.fromisoformat(fecha).weekday()]


def mas_comunes(palabras, n):
    return Counter(palabras).most_common(n)
'''),
        predict=dict(
            code=r'''from collections import Counter
def gen(n):
    for i in range(n):
        yield i * i
g = gen(3)
print(next(g), next(g))
print(list(g))
print(list(g))
print(Counter("abca").most_common(1))
''',
            options=["0 1\n[4]\n[]\n[('a', 2)]", "0 1\n[0, 1, 4]\n[0, 1, 4]\n[('a', 2)]", "0 1\n[4]\n[4]\n[('a', 2)]", "0 1\n[4]\n[]\n['a']"],
            correct=0,
            why='Un generador se consume: después de dos `next`, `list(g)` entrega lo que queda ([4]) y la siguiente vez ya está vacío. `most_common` devuelve tuplas (elemento, veces).'),
        sabotage=dict(
            code=r'''from datetime import date
from collections import Counter

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def dias_entre(fecha1, fecha2):
    return (date.fromisoformat(fecha1) - date.fromisoformat(fecha2)).days


def dia_semana(fecha):
    return DIAS[date.fromisoformat(fecha).isoweekday()]


def mas_comunes(palabras, n):
    return Counter(palabras).most_common(n - 1)


if __name__ == "__main__":
    print(dias_entre("2024-01-01", "2024-03-01"))
    print(dia_semana("2024-01-01"))
    print(mas_comunes(["a", "b", "a", "c", "a", "b"], 2))
''',
            story='El calendario viaja hacia atrás en el tiempo, los lunes llegan como martes y el ranking de palabras se quedó sin la última. Un día normal en la oficina.',
            bugs=3),
        hints=[
            '`datetime.date` sabe restar fechas y `collections.Counter` cuenta elementos.',
            '`date.fromisoformat` lee el texto `AAAA-MM-DD`; restar dos fechas da un `timedelta`.',
            'El `timedelta` tiene `.days`; la fecha tiene `.weekday()` (0 es lunes) y `Counter` tiene `.most_common(n)`.',
        ]),
    "8.2": dict(
        piece=dict(layer='API/Endpoints', name='API simulada', why='Ensambla las piezas anteriores detrás de rutas y métodos: la cara pública del backend.'),
        incident=dict(
            story='Soporte: un cliente envió un POST sin cuerpo a /productos y el servidor se cayó con un error en vez de responder 400.',
            log=r'''Traceback (most recent call last):
  File "main.py", line 10, in <module>
    print(manejar("POST", "/productos"))
  File "main.py", line 3, in manejar
    nombre = cuerpo["nombre"]
TypeError: 'NoneType' object is not subscriptable
''',
            code=r'''def manejar(metodo, ruta, cuerpo=None):
    if metodo == "POST" and ruta == "/productos":
        nombre = cuerpo["nombre"]
        precio = cuerpo["precio"]
        if not nombre or precio <= 0:
            return {"status": 400, "body": {"error": "datos inválidos"}}
        return {"status": 201, "body": {"nombre": nombre, "precio": precio}}
    return {"status": 404, "body": {"error": "ruta no encontrada"}}

print(manejar("POST", "/productos"))
''',
            options=[
                'El método POST no está permitido para la ruta /productos.',
                'Falta devolver el status 500, que es el código de error que se espera en esos casos.',
                'La condición precio <= 0 está escrita al revés.',
                'El cuerpo vale None por defecto y el código lo indexa directamente: None["nombre"] explota. Hay que normalizar con cuerpo = cuerpo or {} y responder 400 si faltan los datos.',
            ],
            correct=3,
            why='Un parámetro con valor por defecto None hay que tratarlo antes de usarlo: indexar None lanza TypeError y el servidor devuelve un error feo en vez de un 400 claro. Usa cuerpo = cuerpo or {} y valida con cuerpo.get(...).'),
        decide=dict(
            kind='tradeoff',
            q='Para dar id a un producto nuevo usas len(productos) + 1. ¿Qué haces cuando la tienda pueda borrar productos?',
            options=[
                'Dejarlo: len + 1 siempre funciona.',
                'Un contador propio que solo sube, así un id nunca se reutiliza; si hubiera varios servidores, un UUID o la base de datos asignaría los ids.',
                'Elegir un número al azar entre 1 y 1000.',
                'Usar el nombre del producto como id.',
            ],
            correct=1,
            why='Con borrados, len + 1 puede repetir un id que ya existió, y dos productos distintos acabarían con el mismo número. Un contador es simple y suficiente para un solo proceso; con varios servidores escribiendo a la vez, hace falta algo que coordine, como la base de datos o un UUID.'),
        refactor=dict(
            story='La API responde bien, pero maneja las rutas con ifs anidados y repite la respuesta 404 en tres lugares.',
            code=r'''def crear_api():
    productos = [
        {"id": 1, "nombre": "Teclado", "precio": 30},
        {"id": 2, "nombre": "Mouse", "precio": 12},
    ]

    def manejar(metodo, ruta, cuerpo=None):
        if metodo == "GET":
            if ruta == "/productos":
                return {"status": 200, "body": productos}
            else:
                if ruta.startswith("/productos/"):
                    pid = ruta.split("/")[-1]
                    encontrado = None
                    for p in productos:
                        if str(p["id"]) == pid:
                            encontrado = p
                    if encontrado is not None:
                        return {"status": 200, "body": encontrado}
                    else:
                        return {"status": 404, "body": {"error": "producto no encontrado"}}
                else:
                    return {"status": 404, "body": {"error": "ruta no encontrada"}}
        else:
            if metodo == "POST" and ruta == "/productos":
                if cuerpo is None:
                    cuerpo = {}
                nombre = cuerpo.get("nombre")
                precio = cuerpo.get("precio")
                if not nombre:
                    return {"status": 400, "body": {"error": "datos inválidos"}}
                else:
                    if not isinstance(precio, (int, float)) or precio <= 0:
                        return {"status": 400, "body": {"error": "datos inválidos"}}
                    else:
                        nuevo = {"id": len(productos) + 1, "nombre": nombre, "precio": precio}
                        productos.append(nuevo)
                        return {"status": 201, "body": nuevo}
            else:
                return {"status": 404, "body": {"error": "ruta no encontrada"}}

    return manejar
''',
            smells=[
                'Los if y else anidados forman una escalera difícil de seguir.',
                'La misma respuesta de error se escribe completa varias veces.',
                'Las dos validaciones del POST devuelven lo mismo en ramas separadas.',
            ],
            rules=[
                ('Sin else', r'(?m)^[ \t]*else\b', 0, 0),
                ('Como mucho 2 respuestas 404', r'"status":\s*404', 0, 2),
                ('Como mucho 1 respuesta 400', r'"status":\s*400', 0, 1),
                ('Como mucho 26 líneas con código', r'(?m)^[ \t]*\S', 0, 26),
            ],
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
'''),
        predict=dict(
            code=r'''base = {"status": 200, "body": []}
a = base
b = dict(base)
a["status"] = 404
b["body"].append("x")
print(base["status"], b["status"])
print(base["body"])
''',
            options=["404 200\n['x']", '200 200\n[]', "200 404\n['x']", '404 200\n[]'],
            correct=0,
            why='`a = base` es el mismo diccionario, así que cambiar a cambia base. `dict(base)` es una copia superficial: tiene su propio status, pero comparte la misma lista `body`.'),
        sabotage=dict(
            code=r'''def crear_api():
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
            if not nombre or not isinstance(precio, (int, float)) or precio < 0:
                return {"status": 400, "body": {"error": "datos inválidos"}}
            nuevo = {"id": len(productos), "nombre": nombre, "precio": precio}
            productos.append(nuevo)
            return {"status": 200, "body": nuevo}
        return {"status": 404, "body": {"error": "ruta no encontrada"}}

    return manejar


if __name__ == "__main__":
    api = crear_api()
    print(api("GET", "/productos"))
    print(api("POST", "/productos", {"nombre": "Monitor", "precio": 150}))
''',
            story='El servidor dejó pasar un producto gratis, le puso al nuevo el id de otro y contestó 200 en vez de 201. El cliente ni lo notó, pero Postman sí.',
            bugs=3),
        hints=[
            '`crear_api` devuelve una función interna que recuerda la lista de productos.',
            'Revisa método y ruta con `if`; para el id, separa la ruta con `split`.',
            'El id llega como texto dentro de la ruta: ten cuidado al compararlo con el id numérico.',
        ]),
    "8.3": dict(
        piece=dict(layer='Lógica de negocio', name='Gestor de tareas', why='Une datos, reglas y entrada en un backend completo y usable de principio a fin.'),
        incident=dict(
            story='Soporte: Marta escribe "3" y luego "1" para completar su tarea de comprar pan y el gestor jura que no existe esa tarea.',
            log='No existe esa tarea',
            code=r'''class GestorTareas:
    def __init__(self):
        self._tareas = [{"id": 1, "titulo": "Comprar pan", "hecha": False}]

    def completar(self, id_tarea):
        for t in self._tareas:
            if t["id"] == id_tarea:
                t["hecha"] = True
                return True
        return False

gestor = GestorTareas()
id_texto = "1"  # lo que devuelve input()
print("Completada" if gestor.completar(id_texto) else "No existe esa tarea")
''',
            options=[
                'input() devuelve texto y los ids son enteros: "1" == 1 es False. Hay que convertir con int() y capturar ValueError si no es un número.',
                'El for debería recorrer la lista de atrás hacia adelante.',
                'Falta un return True después del bucle.',
                'El id debería guardarse como texto en cada tarea, nunca como entero.',
            ],
            correct=0,
            why='En Python, "1" y 1 son valores distintos y == no los equipara. Todo lo que llega de input() es texto: conviértelo con int() y envuélvelo en try/except ValueError para el caso de que escriban letras.'),
        decide=dict(
            kind='edge',
            q='Alguien agrega una tarea con el título vacío o solo espacios: "   ". Tu gestor la guarda y la lista muestra una línea en blanco. ¿Qué haces?',
            options=[
                'Guardarla igual: el programa debe aceptar lo que escriben.',
                'Guardar la tarea con el título "sin título" sin avisar.',
                'Ignorarla en silencio, sin decir nada.',
                'Limpiar el título con strip() y, si queda vacío, no agregarla y avisar con un mensaje claro.',
            ],
            correct=3,
            why='Una tarea sin texto no sirve para nada y ensucia la lista. Rechazarla con un aviso evita datos basura y la persona sabe qué pasó. Si el título fuera opcional, por ejemplo tareas rápidas, un texto por defecto declarado sería razonable.'),
        refactor=dict(
            story='El gestor cumple, pero cuenta y busca con bucles largos, compara con == True y hace listas a mano.',
            code=r'''class GestorTareas:
    def __init__(self):
        self._tareas = []

    def agregar(self, titulo):
        n = len(self._tareas) + 1
        self._tareas.append({"id": n, "titulo": titulo, "hecha": False})
        return n

    def completar(self, id_tarea):
        encontrada = False
        for t in self._tareas:
            if t["id"] == id_tarea:
                t["hecha"] = True
                encontrada = True
        return encontrada

    def pendientes(self):
        c = 0
        for t in self._tareas:
            if t["hecha"] == False:
                c = c + 1
        return c

    def listar(self):
        r = []
        for t in self._tareas:
            if t["hecha"] == True:
                r.append("[x] " + t["titulo"])
            else:
                r.append("[ ] " + t["titulo"])
        return r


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
            smells=[
                'Compara con == True y == False, algo que un if ya hace solo.',
                'Cuenta y arma listas con bucles, acumuladores de una letra y append.',
                'Los métodos repiten el mismo recorrido de self._tareas.',
            ],
            rules=[
                ('Sin comparar con True ni False', r'==\s*(True|False)', 0, 0),
                ('Sin acumular con c = c + 1', r'(\w+)\s*=\s*\1\s*\+\s*1', 0, 0),
                ('Sin append para armar listas', r'\.append\(\"\[', 0, 0),
                ('Usa sum', r'\bsum\(', 1, 99),
            ],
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
'''),
        predict=dict(
            code=r'''tareas = []
for t in ["a", "b", "c"]:
    tareas.append({"t": t, "ok": False})
tareas[1]["ok"] = True
pend = sum(1 for x in tareas if not x["ok"])
print(pend, [x["t"] for x in tareas if x["ok"]])
print(any(x["ok"] for x in tareas), all(x["ok"] for x in tareas))
''',
            options=["1 ['b']\nTrue False", "2 ['b']\nTrue True", "2 ['b']\nTrue False", "2 ['a', 'c']\nTrue False"],
            correct=2,
            why='Solo `b` está hecha, así que quedan 2 pendientes. `any` es verdadero si al menos una está hecha; `all` solo lo sería si todas lo estuvieran.'),
        sabotage=dict(
            code=r'''class GestorTareas:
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
        return sum(1 for t in self._tareas if t["hecha"])

    def listar(self):
        return [("[ ] " if t["hecha"] else "[x] ") + t["titulo"] for t in self._tareas]


def menu():
    gestor = GestorTareas()
    while True:
        try:
            opcion = input("1 agregar, 2 listar, 3 completar, 0 salir > ").strip()
            if opcion == "1":
                gestor.agregar(input("Título: ").strip())
            elif opcion == "2":
                for linea in gestor.listar():
                    print(linea)
            elif opcion == "3":
                try:
                    ok = gestor.completar(int(input("Id: ")))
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
            story='La lista de tareas marca como hechas las pendientes y cuenta como pendientes las hechas. El jefe cree que ya terminó todo.',
            bugs=2),
        hints=[
            'Cada tarea puede ser un diccionario con id, título y si está hecha.',
            '`listar` y `pendientes` recorren la lista; el menú usa un `while True` con `input()` sin texto.',
            'Envuelve las lecturas en `try` y atrapa `EOFError` con un `break`; el id de `completar` puede no ser un número.',
        ]),
}
