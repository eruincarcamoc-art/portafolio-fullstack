# -*- coding: utf-8 -*-
# Variedad por lección: predice la salida, caza el bug (solución saboteada) y 3 pistas progresivas.
# Verificar con: python tools/verificar_extras.py javascript

PROJECT = dict(
    name="Backend de una tienda con Node",
    goal="De cero a un backend real con Node: una tienda y su gestor de tareas con capas propias que reciben, validan, calculan, guardan y responden peticiones.",
    layers=['Entrada/Salida', 'Validación y errores', 'Lógica de negocio', 'Modelo de datos', 'Servicios asíncronos', 'API/Rutas'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Entrada/Salida', name='Credencial del agente', why='Pregunta con prompt y arma el texto de salida: el mostrador donde el programa atiende al usuario.'),
        incident=dict(
            story='Soporte: la credencial del agente Ana dice "Letras en tu nombre: undefined" y nadie entiende por qué no explotó.',
            log='Nombre del agente: Ana\nMeta secreta: construir un juego\nHola, Ana\nMeta: construir un juego\nAna -> construir un juego\nLetras en tu nombre: undefined',
            code=r'''const nombre = prompt("Nombre del agente: ");
const meta = prompt("Meta secreta: ");
console.log("Hola, " + nombre);
console.log(`Meta: ${meta}`);
console.log(nombre, "->", meta);
console.log("Letras en tu nombre:", nombre.size);
''',
            options=[
                'prompt devuelve un número en lugar de un texto, y los números no tienen longitud.',
                'La longitud de un texto vive en la propiedad length; size es de Map y Set, y leer una propiedad que no existe da undefined sin lanzar error.',
                'console.log no puede mezclar un texto y un valor calculado en la misma llamada.',
                'Falta convertir el nombre con String() antes de medirlo.',
            ],
            correct=1,
            why='Leer una propiedad inexistente en JavaScript no falla: devuelve undefined. Para contar letras usa nombre.length (sin paréntesis ni size).'),
        decide=dict(
            kind='tradeoff',
            q='Vas a imprimir "Hola, <nombre>" con varios datos más. ¿Qué forma de armar el texto conviene como norma del proyecto?',
            options=[
                'Concatenar con + siempre, porque es más rápido de ejecutar y todo el mundo lo entiende.',
                'Plantillas con comillas invertidas y ${...}: el texto se lee de corrido y no se pierden espacios ni conversiones.',
                'Separar con comas en console.log, que es lo único que acepta números y textos.',
                'Armar el texto en un arreglo y unirlo con join en cada línea.',
            ],
            correct=1,
            why='Las plantillas son más legibles y evitan olvidar espacios o mezclar números con textos. Las comas de console.log siguen siendo buenas para depurar rápido; la diferencia de rendimiento con + es irrelevante aquí.'),
        refactor=dict(
            story='La credencial sale bien, pero está armada con var, nombres de una letra y puro + entre textos.',
            code=r'''var a = prompt("Nombre del agente: ");
var b = prompt("Meta secreta: ");
console.log("Hola, " + a);
console.log("Meta: " + b);
console.log(a + " " + "->" + " " + b);
console.log("Letras en tu nombre: " + a.length);
''',
            smells=[
                'Las variables a y b no dicen qué guardan.',
                'var en lugar de const para datos que nunca cambian.',
                'Cada línea pega textos con + y hay que vigilar los espacios a mano.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin nombres de una letra', r'\b[ab]\b', 0, 0),
                ('Sin pegar textos con +', r'"\s*\+|\+\s*"', 0, 0),
            ],
            solution=r'''const nombre = prompt("Nombre del agente: ");
const meta = prompt("Meta secreta: ");
console.log(`Hola, ${nombre}`);
console.log(`Meta: ${meta}`);
console.log(`${nombre} -> ${meta}`);
console.log(`Letras en tu nombre: ${nombre.length}`);
'''),
        predict=dict(
            code=r'''console.log("A", "B");
console.log("A" + "B");
console.log(1 + 2, "1" + 2);
''',
            options=["A B\nAB\n3 12", "AB\nAB\n3 3", "A B\nA B\n3 12", "A,B\nAB\n12 12"],
            correct=0,
            why="Con comas, `console.log` separa con un espacio; `+` entre textos los pega. `1 + 2` suma, pero `\"1\" + 2` concatena."),
        sabotage=dict(
            code=r'''const nombre = prompt("Nombre del agente: ");
const meta = prompt("Meta secreta: ");
console.log("Hola, " + nombre);
console.log(`Meta: ${meta}`);
console.log(nombre + "->" + meta);
console.log("Letras en tu nombre:", nombre.length());
''',
            story="Un agente doble cambió dos cosas en tu credencial. Por una de ellas el programa ni siquiera termina; la otra falla por un espacio que se perdió.",
            bugs=2),
        hints=[
            "Tu programa necesita dos datos que no conoce de antemano: se piden con `prompt` y se guardan en variables.",
            "Pasos: pide el nombre, pide la meta, y escribe cuatro `console.log`, uno por línea de salida. La tercera usa comas para separar tres valores.",
            "El número de letras no se escribe a mano: lo da la propiedad `length` del texto del nombre.",
        ]),
    "1.2": dict(
        piece=dict(layer='Lógica de negocio', name='Cálculo de IVA', why='Guarda tasas en constantes y calcula subtotal, impuesto y total sin números mágicos.'),
        incident=dict(
            story='Soporte: la caja registradora muestra "Cada unidad cuesta: NaN" cuando alguien factura 0 unidades.',
            log='Precio: 12.5\nUnidades: 0\nSubtotal: 0\nIVA: 0\nTotal: 0\nCada unidad cuesta: NaN',
            code=r'''const IVA = 0.15;
const precio = Number(prompt("Precio: "));
const unidades = Number(prompt("Unidades: "));

const subtotal = precio * unidades;
const impuesto = subtotal * IVA;
const total = subtotal + impuesto;

console.log(`Subtotal: ${subtotal}`);
console.log(`IVA: ${impuesto}`);
console.log(`Total: ${total}`);
console.log(`Cada unidad cuesta: ${total / unidades}`);
''',
            options=[
                'Number no sabe convertir el texto "0" y devuelve NaN en todos los cálculos.',
                'IVA debería ser una variable con let y no una constante, por eso el resultado se corrompe.',
                'Se divide el total entre las unidades sin comprobar que no sean 0: 0 / 0 da NaN en JavaScript y no lanza ningún error.',
                'El subtotal usa multiplicación con decimales y eso siempre acaba en NaN.',
            ],
            correct=2,
            why='En JavaScript dividir entre 0 no lanza excepción: 0 / 0 es NaN (y 5 / 0 es Infinity). Antes de dividir, comprueba unidades > 0 y muestra un aviso si no lo son.'),
        decide=dict(
            kind='edge',
            q='Un cliente escribe el precio como "12,5" (con coma, como en su país). ¿Qué hace tu programa?',
            code=r'''const precio = Number(prompt("Precio: "));
''',
            options=[
                'Nada especial: Number("12,5") da 12 y se factura casi bien.',
                'Usa parseFloat, que entiende las comas decimales.',
                'Cambiar la coma por punto antes de convertir y rechazar con un mensaje si el resultado es NaN, en vez de facturar un valor inventado.',
                'Reemplazar el NaN por 0 para que el programa nunca falle.',
            ],
            correct=2,
            why='Number("12,5") da NaN y parseFloat("12,5") da 12 sin avisar: ambos son trampas. Normaliza la coma, valida con Number.isNaN y pide de nuevo el dato. Si facturas a un solo país con formato fijo, basta rechazar.'),
        refactor=dict(
            story='La factura calcula bien, pero repite el 0.15 y el cálculo del total por todas partes.',
            code=r'''var p = Number(prompt("Precio: "));
var u = Number(prompt("Unidades: "));
var s = p * u;
console.log("Subtotal: " + s);
console.log("IVA: " + s * 0.15);
console.log("Total: " + (s + s * 0.15));
console.log("Cada unidad cuesta: " + (s + s * 0.15) / u);
''',
            smells=[
                'El 0.15 aparece tres veces: un número mágico repetido.',
                'El total se recalcula en dos líneas distintas.',
                'Nombres de una letra y var.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin nombres de una letra', r'\b[pus]\b', 0, 0),
                ('El 0.15 una sola vez', r'0\.15', 0, 1),
            ],
            solution=r'''const IVA = 0.15;
const precio = Number(prompt("Precio: "));
const unidades = Number(prompt("Unidades: "));

const subtotal = precio * unidades;
const impuesto = subtotal * IVA;
const total = subtotal + impuesto;

console.log(`Subtotal: ${subtotal}`);
console.log(`IVA: ${impuesto}`);
console.log(`Total: ${total}`);
console.log(`Cada unidad cuesta: ${total / unidades}`);
'''),
        predict=dict(
            code=r'''let x = 5;
const y = "5";
console.log(x + y);
console.log(x * y);
console.log(typeof (x + y));
''',
            options=["55\n25\nstring", "10\n25\nnumber", "55\n55\nstring", "10\n10\nnumber"],
            correct=0,
            why="Con un texto, `+` concatena y da `\"55\"` (un string). En cambio la multiplicación convierte el texto a número: 25."),
        sabotage=dict(
            code=r'''const IVA = 15;
const precio = Number(prompt("Precio: "));
const unidades = Number(prompt("Unidades: "));

const subtotal = precio * unidades;
const impuesto = subtotal * IVA;
const total = subtotal + impuesto;

console.log(`Subtotal: ${subtotal}`);
console.log(`IVA: ${impuesto}`);
console.log(`Total: ${total}`);
console.log(`Cada unidad cuesta: ${total * unidades}`);
''',
            story="El contador trabajó de noche y la tienda cobró un IVA de 1500 % por una cámara. El cliente pide hablar con el gerente.",
            bugs=2),
        hints=[
            "El IVA es un porcentaje: como número decimal se escribe `0.15`, y los datos de entrada llegan como texto.",
            "Pasos: lee y convierte precio y unidades, calcula subtotal, luego el impuesto sobre el subtotal, luego el total, y al final divide el total entre las unidades.",
            "Cada línea de salida lleva su etiqueta fija (`Subtotal: `, `IVA: `…) seguida del valor calculado; una plantilla con `${...}` lo resuelve.",
        ]),
    "1.3": dict(
        piece=dict(layer='Entrada/Salida', name='Conversor de unidades', why='Convierte el texto recibido en números antes de calcular, como hace un servidor con cada parámetro.'),
        incident=dict(
            story='Soporte: el conversor dice que 100 °C son 100273.15 K, y el laboratorio ya cerró un ojo por seguridad.',
            log='Grados Celsius: 100\n100 °C = 212 °F = 100273.15 K',
            code=r'''const celsius = prompt("Grados Celsius: ");
const fahrenheit = celsius * 9 / 5 + 32;
const kelvin = celsius + 273.15;
console.log(`${celsius} °C = ${fahrenheit} °F = ${kelvin} K`);
''',
            options=[
                'prompt devuelve siempre texto: el operador + concatena textos, mientras que el producto y la división sí convierten a número y por eso Fahrenheit sale bien.',
                'La constante 273.15 está mal escrita; el valor correcto del cero absoluto es 273,15 con coma.',
                'El orden de las operaciones está invertido y debería sumarse antes de multiplicar.',
                'La plantilla de texto no permite insertar números, solo cadenas.',
            ],
            correct=0,
            why='El valor de prompt es un string. Con la resta, el producto y la división JavaScript lo convierte a número, pero con la suma pega textos. Conviértelo al leerlo: Number(prompt(...)).'),
        decide=dict(
            kind='tradeoff',
            q='Convertir 37.2 °C da 98.96000000000001 °F. ¿Dónde conviene redondear?',
            options=[
                'Redondear cada resultado intermedio con Math.round para que nunca arrastre decimales.',
                'No redondear nunca: los decimales largos son la verdad matemática.',
                'Guardar y calcular con el valor completo, y aplicar toFixed(2) solo al mostrarlo.',
                'Multiplicar todo por 100 y trabajar con enteros en cualquier cálculo.',
            ],
            correct=2,
            why='Redondear solo al presentar evita acumular error y mantiene la precisión de los cálculos. Con dinero, en cambio, conviene trabajar en centavos enteros desde el principio.'),
        refactor=dict(
            story='El conversor funciona, pero mete todo en una sola línea con var y números sin nombre.',
            code=r'''var c = Number(prompt("Grados Celsius: "));
console.log(c + " °C = " + (c * 9 / 5 + 32) + " °F = " + (c + 273.15) + " K");
''',
            smells=[
                'Todo el cálculo y el formato están apretados en una línea.',
                'var y el nombre c.',
                'Concatenación larga con +.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin la variable c', r'\bc\b', 0, 0),
                ('Al menos 3 líneas de código', r'(?m)^[ \t]*\S', 3, 99),
            ],
            solution=r'''const celsius = Number(prompt("Grados Celsius: "));
const fahrenheit = celsius * 9 / 5 + 32;
const kelvin = celsius + 273.15;
console.log(`${celsius} °C = ${fahrenheit} °F = ${kelvin} K`);
'''),
        predict=dict(
            code=r'''const a = "10";
const b = 4;
console.log(a - b);
console.log(a + b);
console.log(Number(a) + b);
console.log(a * "2");
''',
            options=["6\n14\n14\n20", "104\n104\n14\n20", "6\n104\n14\n20", "6\n104\n104\n20"],
            correct=2,
            why="`prompt` y los textos viajan como string. El `-` y el `*` convierten a número, pero el `+` con un texto concatena: `\"10\" + 4` es `\"104\"`. Solo `Number(a) + b` suma de verdad."),
        sabotage=dict(
            code=r'''const celsius = Number(prompt("Grados Celsius: "));
const fahrenheit = celsius * 9 / 5 - 32;
const kelvin = celsius - 273.15;
console.log(`${celsius} °C = ${fahrenheit} °F = ${kelvin} K`);
''',
            story="El termómetro marca que en el desierto hace 32 grados menos de lo que sudas. Dos signos están al revés.",
            bugs=2),
        hints=[
            "`prompt` devuelve texto; antes de hacer cuentas con la temperatura hay que convertirla a número.",
            "Calcula primero Fahrenheit y Kelvin en dos variables, y luego imprime todo en una sola línea con una plantilla.",
            "La línea final tiene la forma `${celsius} °C = ${fahrenheit} °F = ${kelvin} K`; el `+ 273.15` va solo en Kelvin.",
        ]),
    "2.1": dict(
        piece=dict(layer='Lógica de negocio', name='Reglas del calendario', why='Decide con condicionales qué regla aplica a cada caso, como las reglas de negocio de un sistema.'),
        incident=dict(
            story='Reporte: febrero de 2023 y de 2024 aparecen con 30 días, y el recibo de alquiler cobra de más.',
            log='Enero 2024: 31\nAbril 2024: 30\nFebrero 2023: 30\nFebrero 2024: 30',
            code=r'''function diasDelMes(mes, anio) {
  const bisiesto = (anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 0;
  let dias = 31;
  switch (mes) {
    case 2:
      dias = bisiesto ? 29 : 28;
    case 4:
    case 6:
    case 9:
    case 11:
      dias = 30;
      break;
  }
  return dias;
}

console.log("Enero 2024:", diasDelMes(1, 2024));
console.log("Abril 2024:", diasDelMes(4, 2024));
console.log("Febrero 2023:", diasDelMes(2, 2023));
console.log("Febrero 2024:", diasDelMes(2, 2024));
''',
            options=[
                'La condición del año bisiesto está mal: debería usar || en vez de &&.',
                'El switch compara con == y por eso el 2 se confunde con el 4.',
                'En el case 2 falta un break: tras asignar 28 o 29 la ejecución se cuela hacia los case siguientes y la última asignación (30) sobrescribe el resultado.',
                'La variable dias debería declararse con const para que no cambie.',
            ],
            correct=2,
            why='Sin break, el switch sigue ejecutando el código de los casos de abajo (fall-through). Añade break al final del case 2, o usa return directo en cada caso.'),
        decide=dict(
            kind='edge',
            q='Alguien llama diasDelMes(13, 2024) o diasDelMes(2.5, 2024). ¿Cómo debería responder la función?',
            options=[
                'Dejar que el switch no entre en ningún caso y que la función devuelva undefined sin más.',
                'Lanzar un error en cada llamada con valores raros para que el programa se detenga.',
                'Devolver 31, que es el valor más frecuente.',
                'Un caso default explícito que devuelve un valor centinela documentado (0), para que quien llama pueda distinguir el mes inválido.',
            ],
            correct=3,
            why='Una rama default clara evita el undefined silencioso. Si tu API prefiere cazar bugs temprano, lanzar un Error con mensaje es igual de válido; lo que no debes hacer es inventar un número de días plausible.'),
        refactor=dict(
            story='diasDelMes cuenta bien los días, pero es una escalera de if/else con 31 escrito siete veces.',
            code=r'''function diasDelMes(mes, anio) {
  if (mes === 1) {
    return 31;
  } else if (mes === 2) {
    if (anio % 4 === 0) {
      if (anio % 100 === 0) {
        if (anio % 400 === 0) {
          return 29;
        } else {
          return 28;
        }
      } else {
        return 29;
      }
    } else {
      return 28;
    }
  } else if (mes === 3) {
    return 31;
  } else if (mes === 4) {
    return 30;
  } else if (mes === 5) {
    return 31;
  } else if (mes === 6) {
    return 30;
  } else if (mes === 7) {
    return 31;
  } else if (mes === 8) {
    return 31;
  } else if (mes === 9) {
    return 30;
  } else if (mes === 10) {
    return 31;
  } else if (mes === 11) {
    return 30;
  } else if (mes === 12) {
    return 31;
  } else {
    return 0;
  }
}

console.log("Febrero 1900:", diasDelMes(2, 1900));
console.log("Febrero 2000:", diasDelMes(2, 2000));
console.log("Febrero 2024:", diasDelMes(2, 2024));
''',
            smells=[
                'Una escalera enorme de else if, un caso por mes.',
                'return 31 repetido siete veces.',
                'El año bisiesto está en cuatro if anidados.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('return 31 a lo sumo una vez', r'return 31', 0, 1),
                ('Sin if anidados para el bisiesto', r'if \(anio % 100', 0, 0),
            ],
            solution=r'''function diasDelMes(mes, anio) {
  switch (mes) {
    case 2: {
      const bisiesto = (anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 0;
      return bisiesto ? 29 : 28;
    }
    case 4:
    case 6:
    case 9:
    case 11:
      return 30;
    case 1:
    case 3:
    case 5:
    case 7:
    case 8:
    case 10:
    case 12:
      return 31;
    default:
      return 0;
  }
}

console.log("Febrero 1900:", diasDelMes(2, 1900));
console.log("Febrero 2000:", diasDelMes(2, 2000));
console.log("Febrero 2024:", diasDelMes(2, 2024));
'''),
        predict=dict(
            code=r'''let n = 7;
if (n > 5) console.log("mayor");
else if (n > 3) console.log("medio");
else console.log("menor");
switch (n % 3) {
  case 1: console.log("uno");
  case 2: console.log("dos"); break;
  default: console.log("cero");
}
''',
            options=["mayor\nuno\ndos", "mayor\nuno", "mayor\nmedio\nuno\ndos", "mayor\ndos"],
            correct=0,
            why="En el `if / else if` solo entra la primera rama verdadera. Y el `case 1` no tiene `break`, así que cae al `case 2`: imprime `uno` y `dos`."),
        sabotage=dict(
            code=r'''function diasDelMes(mes, anio) {
  switch (mes) {
    case 2: {
      const bisiesto = (anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 1;
      return bisiesto ? 29 : 28;
    }
    case 4:
    case 6:
    case 9:
    case 11:
      return 30;
    case 1:
    case 3:
    case 5:
    case 7:
    case 8:
    case 10:
    case 12:
      return 31;
    default:
      return 31;
  }
}

console.log("Febrero 1900:", diasDelMes(2, 1900));
console.log("Febrero 2000:", diasDelMes(2, 2000));
console.log("Febrero 2024:", diasDelMes(2, 2024));
''',
            story="El reino perdió el año 2000 por culpa de un 400 mal escrito, y los meses 13 y 0 ahora tienen 31 días. El rey no entiende por qué lo multaron.",
            bugs=2),
        hints=[
            "La función tiene que decidir según el mes: un `switch` (o varios `if`) agrupa los meses de 30 y de 31 días, y febrero necesita su propia regla.",
            "Pasos: febrero → calcula si el año es bisiesto con `% 4`, `% 100` y `% 400`; abril, junio, septiembre y noviembre → 30; los otros siete meses → 31; cualquier otra cosa → 0.",
            "La regla del bisiesto en una línea: `(anio % 4 === 0 && anio % 100 !== 0) || anio % 400 === 0`.",
        ]),
    "2.2": dict(
        piece=dict(layer='Lógica de negocio', name='Bucle de reportes', why='Recorre un rango y aplica reglas a cada elemento, la base de cualquier reporte por lotes.'),
        incident=dict(
            story='Reporte: en el FizzBuzz del concurso el 15 sale como Fizz y el contador de FizzBuzz se queda en 0.',
            log='1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizz\nFizz: 5, Buzz: 2, FizzBuzz: 0',
            code=r'''const n = Number(prompt());
let fizz = 0;
let buzz = 0;
let fizzbuzz = 0;

for (let i = 1; i <= n; i++) {
  if (i % 3 === 0) {
    console.log("Fizz");
    fizz++;
  } else if (i % 5 === 0) {
    console.log("Buzz");
    buzz++;
  } else if (i % 15 === 0) {
    console.log("FizzBuzz");
    fizzbuzz++;
  } else {
    console.log(i);
  }
}
console.log(`Fizz: ${fizz}, Buzz: ${buzz}, FizzBuzz: ${fizzbuzz}`);
''',
            options=[
                'El bucle debería llegar hasta n + 1, porque el último número se queda sin evaluar.',
                'La cadena if/else if se evalúa en orden y el primer caso verdadero gana: i % 3 atrapa al 15 antes de que se pruebe el caso combinado.',
                'El operador % no funciona con múltiplos de 15 y hay que usar división entera.',
                'Los contadores fizz, buzz y fizzbuzz deberían ser const para sumarse bien.',
            ],
            correct=1,
            why='Pon primero el caso más específico (múltiplo de 3 y de 5, o sea i % 15) y después los generales. En una cadena if/else if solo se ejecuta la primera rama verdadera.'),
        decide=dict(
            kind='edge',
            q='El usuario escribe "abc" (o un número negativo) como valor de n. ¿Qué haces?',
            code=r'''const n = Number(prompt());
''',
            options=[
                'Nada: el for no se ejecuta y se imprime el resumen con ceros, que es inofensivo.',
                'Cambiar el for por un while (true) para que siga pidiendo.',
                'Usar parseInt para que "abc" se convierta en 0.',
                'Comprobar Number.isInteger(n) && n >= 0 antes del bucle y avisar del error, en vez de mostrar un resumen que parece válido.',
            ],
            correct=3,
            why='Number("abc") es NaN y 1 <= NaN es false: el programa responde como si todo fuera bien. Valida la entrada. Si el programa es solo una práctica, dejar que no imprima nada puede bastar.'),
        refactor=dict(
            story='El FizzBuzz imprime bien, pero tiene var, contadores a, b y c y else dentro de else.',
            code=r'''var n = Number(prompt());
var a = 0;
var b = 0;
var c = 0;
for (var i = 1; i <= n; i++) {
  if (i % 3 == 0 && i % 5 == 0) {
    console.log("FizzBuzz");
    c = c + 1;
  } else {
    if (i % 3 == 0) {
      console.log("Fizz");
      a = a + 1;
    } else {
      if (i % 5 == 0) {
        console.log("Buzz");
        b = b + 1;
      } else {
        console.log(i);
      }
    }
  }
}
console.log("Fizz: " + a + ", Buzz: " + b + ", FizzBuzz: " + c);
''',
            smells=[
                'else { if } en cascada en vez de else if.',
                'Contadores llamados a, b y c.',
                'var y c = c + 1 en lugar de c++.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin else { if', r'else\s*\{\s*if', 0, 0),
                ('Sin contadores a, b o c', r'\b[abc]\b', 0, 0),
            ],
            solution=r'''const n = Number(prompt());
let fizz = 0;
let buzz = 0;
let fizzbuzz = 0;

for (let i = 1; i <= n; i++) {
  if (i % 15 === 0) {
    console.log("FizzBuzz");
    fizzbuzz++;
  } else if (i % 3 === 0) {
    console.log("Fizz");
    fizz++;
  } else if (i % 5 === 0) {
    console.log("Buzz");
    buzz++;
  } else {
    console.log(i);
  }
}
console.log(`Fizz: ${fizz}, Buzz: ${buzz}, FizzBuzz: ${fizzbuzz}`);
'''),
        predict=dict(
            code=r'''let i = 0;
let suma = 0;
while (i < 5) {
  i++;
  if (i === 3) continue;
  suma += i;
}
let j = 10;
do { j++; } while (j < 5);
console.log(suma, i, j);
''',
            options=["15 5 10", "12 5 10", "10 5 11", "12 5 11"],
            correct=3,
            why="`continue` salta el 3, así que suma 1+2+4+5 = 12. El `do-while` ejecuta el cuerpo una vez aunque la condición ya sea falsa: j pasa de 10 a 11."),
        sabotage=dict(
            code=r'''const n = Number(prompt());
let fizz = 0;
let buzz = 0;
let fizzbuzz = 0;

for (let i = 1; i < n; i++) {
  if (i % 3 === 0) {
    console.log("FizzBuzz");
    fizzbuzz++;
  } else if (i % 3 === 0) {
    console.log("Fizz");
    fizz++;
  } else if (i % 5 === 0) {
    console.log("Buzz");
    buzz++;
  } else {
    console.log(i);
  }
}
console.log(`Fizz: ${fizz}, Buzz: ${buzz}, FizzBuzz: ${fizzbuzz}`);
''',
            story="El juego se cuelga en la fiesta: nadie vio nunca un FizzBuzz y el último número siempre se queda sin ficha.",
            bugs=2),
        hints=[
            "Un bucle repite desde 1 hasta `n`; los marcadores son variables que viven fuera del bucle y suben en cada Fizz, Buzz o FizzBuzz.",
            "Dentro del bucle, la pregunta más específica va primero: ¿es múltiplo de 3 y de 5 a la vez? Después los casos de 3 y de 5 por separado, y por último el número.",
            "Un múltiplo de 15 lo es de 3 y de 5: pregúntalo primero con `i % 15 === 0`, o el `Fizz` se lo tragará.",
        ]),
    "3.1": dict(
        piece=dict(layer='Modelo de datos', name='Colección de notas', why='Guarda varios datos en un arreglo y los resume con un bucle: el primer modelo de una lista de registros.'),
        incident=dict(
            story='Reporte: el boletín de un curso sin alumnos imprime "Mínimo: undefined" y "Promedio: NaN".',
            log='¿Cuántas notas? 0\nMínimo: undefined\nMáximo: undefined\nPromedio: NaN',
            code=r'''const n = Number(prompt("¿Cuántas notas? "));
const notas = [];
for (let i = 0; i < n; i++) {
  notas.push(Number(prompt(`Nota ${i + 1}: `)));
}

let min = notas[0];
let max = notas[0];
let suma = 0;
for (const nota of notas) {
  if (nota < min) min = nota;
  if (nota > max) max = nota;
  suma += nota;
}

console.log("Mínimo:", min);
console.log("Máximo:", max);
console.log("Promedio:", suma / notas.length);
''',
            options=[
                'Number(prompt()) falla con 0 y devuelve NaN, que contamina el resto.',
                'Los bucles for…of no funcionan con arreglos vacíos.',
                'El arreglo debería llenarse con unshift en vez de push, por eso queda vacío.',
                'Nadie valida que haya al menos una nota: con el arreglo vacío notas[0] es undefined y suma / notas.length es 0 / 0.',
            ],
            correct=3,
            why='Un arreglo vacío no tiene primer elemento, y 0 / 0 es NaN. Antes de calcular, comprueba notas.length === 0 y responde con un mensaje claro.'),
        decide=dict(
            kind='tradeoff',
            q='Para el mínimo y el máximo, ¿bucle manual o Math.min(...notas) y Math.max(...notas)?',
            code=r'''const min = Math.min(...notas);
const max = Math.max(...notas);
''',
            options=[
                'Siempre el bucle manual: nunca se usa spread con arreglos.',
                'Math.min(...notas) es más corto y claro para listas normales; con cientos de miles de datos el spread puede exceder el límite de argumentos, y ahí conviene un bucle o reduce.',
                'Math.min con arreglo vacío devuelve 0, así que es más seguro.',
                'Da igual, los dos recorren el arreglo exactamente igual de rápido en todos los casos.',
            ],
            correct=1,
            why='La claridad gana en listas pequeñas; el spread tiene un tope de argumentos. Además Math.min() sin elementos devuelve Infinity, no 0: valida el arreglo vacío en cualquier caso.'),
        refactor=dict(
            story='El boletín sale bien, pero recorre el arreglo cuatro veces y todo se llama a, m o s.',
            code=r'''var n = Number(prompt("¿Cuántas notas? "));
var a = [];
for (var i = 0; i < n; i++) {
  a.push(Number(prompt("Nota " + (i + 1) + ": ")));
}
var m = a[0];
for (var i = 0; i < a.length; i++) {
  if (a[i] < m) m = a[i];
}
var x = a[0];
for (var i = 0; i < a.length; i++) {
  if (a[i] > x) x = a[i];
}
var s = 0;
for (var i = 0; i < a.length; i++) {
  s += a[i];
}
var p = s / a.length;
var e = 0;
for (var i = 0; i < a.length; i++) {
  if (a[i] > p) e++;
}
console.log("Mínimo:", m);
console.log("Máximo:", x);
console.log("Promedio:", p);
console.log("Por encima del promedio:", e);
''',
            smells=[
                'Un bucle distinto para el mínimo, el máximo y la suma.',
                'Nombres de una letra que obligan a adivinar.',
                'var y nombres repetidos para el contador i.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin nombres de una letra', r'\b[amxspe]\b', 0, 0),
                ('A lo sumo 3 bucles', r'\bfor\b', 0, 3),
            ],
            solution=r'''const n = Number(prompt("¿Cuántas notas? "));
const notas = [];
for (let i = 0; i < n; i++) {
  notas.push(Number(prompt(`Nota ${i + 1}: `)));
}

let min = notas[0];
let max = notas[0];
let suma = 0;
for (let i = 0; i < notas.length; i++) {
  if (notas[i] < min) min = notas[i];
  if (notas[i] > max) max = notas[i];
  suma += notas[i];
}
const promedio = suma / notas.length;

let encima = 0;
for (const nota of notas) {
  if (nota > promedio) encima++;
}

console.log("Mínimo:", min);
console.log("Máximo:", max);
console.log("Promedio:", promedio);
console.log("Por encima del promedio:", encima);
'''),
        predict=dict(
            code=r'''const a = [1, 2, 3];
const b = a;
b.push(4);
const c = [...a];
c.pop();
console.log(a.length, b.length, c.length);
console.log(a[a.length], a.at(-1));
''',
            options=["3 4 3\nundefined 4", "4 4 3\nundefined 4", "4 4 3\n4 4", "4 4 4\nundefined 4"],
            correct=1,
            why="`b` no es una copia: apunta al mismo arreglo que `a`, por eso ambos miden 4. `c` sí es copia (spread) y al hacer `pop` queda en 3. Y `a[a.length]` está fuera de rango."),
        sabotage=dict(
            code=r'''const n = Number(prompt("¿Cuántas notas? "));
const notas = [];
for (let i = 0; i < n; i++) {
  notas.push(Number(prompt(`Nota ${i + 1}: `)));
}

let min = 0;
let max = notas[0];
let suma = 0;
for (let i = 0; i < notas.length; i++) {
  if (notas[i] < min) min = notas[i];
  if (notas[i] > max) max = notas[i];
  suma += notas[i];
}
const promedio = suma / notas.length;

let encima = 0;
for (const nota of notas) {
  if (nota >= promedio) encima++;
}

console.log("Mínimo:", min);
console.log("Máximo:", max);
console.log("Promedio:", promedio);
console.log("Por encima del promedio:", encima);
''',
            story="El profesor jura que el peor alumno sacó 0, aunque nadie bajó de 5. Y el promedio parece tener más fans de lo normal.",
            bugs=2),
        hints=[
            "Los datos llegan uno por uno: un bucle los lee y los va metiendo en un arreglo; después otro recorrido calcula las estadísticas.",
            "Pasos: lee `n`, llena el arreglo; recorre buscando mínimo, máximo y suma; saca el promedio; recorre otra vez contando los que superan al promedio.",
            "Empieza `min` y `max` con el primer elemento del arreglo (`notas[0]`), no con 0: con notas negativas o grandes el 0 daría un resultado falso.",
        ]),
    "3.2": dict(
        piece=dict(layer='Lógica de negocio', name='Utilidades numéricas', why='Funciones puras y reutilizables que otras capas llaman sin repetir lógica.'),
        incident=dict(
            story='Soporte: el generador de claves acepta como "primos" al 0, al 1 y a los negativos, y se cuelan claves inválidas.',
            log='esPrimo(7): true\nesPrimo(9): false\nesPrimo(1): true\nesPrimo(0): true\nesPrimo(-7): true\nfactorizar(12): [ 2, 2, 3 ]',
            code=r'''function esPrimo(n) {
  for (let i = 2; i * i <= n; i++) {
    if (n % i === 0) return false;
  }
  return true;
}

function factorizar(n) {
  const factores = [];
  for (let d = 2; n > 1; d++) {
    while (n % d === 0) {
      factores.push(d);
      n = n / d;
    }
  }
  return factores;
}

console.log("esPrimo(7):", esPrimo(7));
console.log("esPrimo(9):", esPrimo(9));
console.log("esPrimo(1):", esPrimo(1));
console.log("esPrimo(0):", esPrimo(0));
console.log("esPrimo(-7):", esPrimo(-7));
console.log("factorizar(12):", factorizar(12));
''',
            options=[
                'El bucle debería llegar hasta n y no hasta la raíz cuadrada; por eso falla con el 1.',
                'Falta una variable para contar los divisores y comparar el total con 2.',
                'Nadie descarta los números menores que 2: con ellos el bucle no se ejecuta ni una vez y la función cae en el return true.',
                'Number no soporta negativos, así que esPrimo(-7) no puede dar false.',
            ],
            correct=2,
            why='Cuando n es 0, 1 o negativo la condición del for es falsa de entrada, no se encuentra ningún divisor y se devuelve true. Añade al principio: if (n < 2) return false;'),
        decide=dict(
            kind="edge",
            q='factorizar(1) y factorizar(0) no tienen factores primos. ¿Qué debería devolver tu función?',
            code=r'''function factorizar(n) {
  const factores = [];
  for (let d = 2; n > 1; d++) {
    while (n % d === 0) {
      factores.push(d);
      n = n / d;
    }
  }
  return factores;
}
''',
            options=[
                'undefined, para avisar de que el número no se puede factorizar.',
                'Un arreglo vacío: el tipo de retorno no cambia y quien la llame puede recorrerlo sin revisar nada.',
                'El arreglo [1], porque todo número es divisible entre 1.',
                'Lanzar un error siempre que n sea menor que 2.',
            ],
            correct=1,
            why='Devolver siempre un arreglo (aunque esté vacío) evita que quien llama tenga que revisar tipos. Lanzar un error sería mejor solo si tu API considera inválido recibir n menor que 2 y quieres cazar ese bug temprano.'),
        refactor=dict(
            story='Las utilidades numéricas funcionan, pero esPrimo revisa hasta n entero y todo está lleno de banderas y else.',
            code=r'''function esPrimo(n) {
  if (n < 2) {
    return false;
  } else {
    let primo = true;
    for (let i = 2; i < n; i++) {
      if (n % i === 0) {
        primo = false;
      }
    }
    return primo;
  }
}

function factorizar(n) {
  const r = [];
  for (let i = 2; i <= n; i++) {
    if (esPrimo(i)) {
      while (n % i === 0) {
        r.push(i);
        n = n / i;
      }
    }
  }
  return r;
}

for (let k = 1; k <= 30; k++) {
  if (esPrimo(k)) console.log(k);
}
console.log(factorizar(360).join(" x "));
''',
            smells=[
                'esPrimo sigue probando divisores aunque ya encontró uno, y llega hasta n.',
                'Una bandera booleana y un else donde bastaba salir antes con return.',
                'factorizar revisa si cada candidato es primo cuando no hace falta.',
                'La variable r no dice qué guarda.',
            ],
            rules=[
                ('Sin else', r"\belse\b", 0, 0),
                ('Sin recorrer hasta n completo', r"i\s*<\s*n\b", 0, 0),
                ('Sin la variable r', r"\br\b", 0, 0),
                ('Sin llamar a esPrimo dentro de factorizar', r"if\s*\(\s*esPrimo\(i\)", 0, 0),
            ],
            solution=r'''function esPrimo(n) {
  if (n < 2) return false;
  for (let i = 2; i * i <= n; i++) {
    if (n % i === 0) return false;
  }
  return true;
}

function factorizar(n) {
  const factores = [];
  for (let divisor = 2; n > 1; divisor++) {
    while (n % divisor === 0) {
      factores.push(divisor);
      n = n / divisor;
    }
  }
  return factores;
}

for (let k = 1; k <= 30; k++) {
  if (esPrimo(k)) console.log(k);
}
console.log(factorizar(360).join(" x "));
'''),
        predict=dict(
            code=r'''function sumar(a, b = 10) {
  a + b;
}
function doble(x) {
  return x * 2;
}
console.log(sumar(1, 2));
console.log(doble("4"));
console.log(doble());
console.log(typeof doble);
''',
            options=["3\n8\nNaN\nfunction", "undefined\n44\nNaN\nfunction", "undefined\n8\nNaN\nfunction", "undefined\n8\n0\nfunction"],
            correct=2,
            why="`sumar` calcula pero no hace `return`: devuelve `undefined`. `doble(\"4\")` convierte a número (8) y `doble()` multiplica `undefined * 2`, que da `NaN`."),
        sabotage=dict(
            code=r'''function esPrimo(n) {
  if (n < 2) return false;
  for (let d = 2; d * d < n; d++) {
    if (n % d === 0) return false;
  }
  return true;
}

function factorizar(n) {
  const factores = [];
  let resto = n;
  for (let d = 2; d * d <= resto; d++) {
    while (resto % d === 0) {
      factores.push(d);
      resto = resto / d;
    }
  }
  // (nada)
  return factores;
}

const primos = [];
for (let i = 1; i <= 30; i++) {
  if (esPrimo(i)) primos.push(i);
}
console.log("Primos hasta 30:", primos.join(", "));
console.log("360 =", factorizar(360).join(" x "));
''',
            story="El laboratorio declaró primo al 4 y olvidó al factor más grande de 14. Los números están ofendidos.",
            bugs=2),
        hints=[
            "Una función recibe `n`, hace su trabajo con bucles y devuelve el resultado con `return`; `factorizar` puede apoyarse en la misma idea que `esPrimo`.",
            "Para factorizar: prueba divisores desde 2; mientras `n` se divida exacto entre el divisor, guárdalo en el arreglo y divide; al final, si queda algo mayor que 1, ese resto también es un factor.",
            "Cuando el divisor al cuadrado supera el resto, lo que quede ya es primo: no hace falta probar más (`d * d <= resto`).",
        ]),
    "4.1": dict(
        piece=dict(layer='Validación y errores', name='Normalizador de textos', why='Limpia y estandariza el texto de entrada para que la validación no dependa de mayúsculas ni espacios.'),
        incident=dict(
            story='Reporte: "¡Acaso hubo búhos acá!" sale como no palíndromo, aunque la frase se lee igual al revés.',
            log='true\nfalse\ntrue',
            code=r'''function esPalindromo(texto) {
  const limpio = texto.toLowerCase().replace(/[^a-z0-9]/g, "");
  const alReves = limpio.split("").reverse().join("");
  return limpio === alReves;
}

console.log(esPalindromo("Anita lava la tina"));
console.log(esPalindromo("¡Acaso hubo búhos acá!"));
console.log(esPalindromo("Ana"));
''',
            options=[
                'La expresión regular quita todo lo que no sea a-z, así que las vocales con tilde desaparecen del texto limpio en vez de convertirse en su letra base; falta normalizar (NFD) antes.',
                'toLowerCase no funciona con signos de exclamación y los deja mezclados.',
                'reverse ordena el arreglo alfabéticamente en lugar de invertirlo.',
                'La comparación debería usar == porque === distingue mayúsculas de minúsculas.',
            ],
            correct=0,
            why='Las letras con tilde no están en [a-z]: se borran y rompen la simetría. Aplica texto.normalize("NFD") para separar la tilde de la letra y luego elimina lo que no sea a-z0-9.'),
        decide=dict(
            kind='edge',
            q='esPalindromo("¿?!") deja un texto limpio vacío. ¿Qué debería responder?',
            options=[
                'true: un texto vacío se lee igual al derecho y al revés, y la regla es coherente; si tu app necesita contenido real, valida eso por separado.',
                'false: sin letras no puede ser palíndromo.',
                'Lanzar un TypeError, porque la entrada no es válida.',
                'undefined, para que el llamador vea que no hubo respuesta.',
            ],
            correct=0,
            why='Mantener la función pura y coherente (vacío es simétrico) evita casos especiales escondidos. Si el palíndromo se usa en un formulario, la validación de que haya texto va antes, en otra capa.'),
        refactor=dict(
            story='Las dos funciones andan, pero invierten el texto con un bucle a mano y devuelven true/false con if y else.',
            code=r'''function esPalindromo(t) {
  var x = t.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");
  var y = "";
  for (var i = x.length - 1; i >= 0; i--) {
    y = y + x[i];
  }
  if (x === y) {
    return true;
  } else {
    return false;
  }
}

function capitalizar(f) {
  var p = f.trim().split(/\s+/);
  var r = [];
  for (var i = 0; i < p.length; i++) {
    r.push(p[i].charAt(0).toUpperCase() + p[i].slice(1).toLowerCase());
  }
  return r.join(" ");
}

console.log(esPalindromo("Anita lava la tina"));
console.log(esPalindromo("JavaScript"));
console.log(capitalizar("  hOLA   mundo "));
''',
            smells=[
                'if/else para devolver un booleano que ya es la comparación.',
                'Bucle manual para invertir y para transformar cada palabra.',
                'Parámetros y variables de una letra.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin return true ni return false', r'return (true|false)', 0, 0),
                ('Sin nombres de una letra', r'\b[txyfpri]\b', 0, 0),
            ],
            solution=r'''function esPalindromo(texto) {
  const limpio = texto.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");
  const alReves = limpio.split("").reverse().join("");
  return limpio === alReves;
}

function capitalizar(frase) {
  return frase
    .trim()
    .split(/\s+/)
    .map((palabra) => palabra.charAt(0).toUpperCase() + palabra.slice(1).toLowerCase())
    .join(" ");
}

console.log(esPalindromo("Anita lava la tina"));
console.log(esPalindromo("JavaScript"));
console.log(capitalizar("  hOLA   mundo "));
'''),
        predict=dict(
            code=r'''const t = "  Hola Mundo ";
console.log(t.trim().length);
console.log(t.toUpperCase().trim());
console.log("a-b-c".split("-").length);
console.log("hola".slice(1, 3), "hola".at(-1));
''',
            options=["10\nHOLA MUNDO\n3\nol a", "14\nHOLA MUNDO\n3\nol a", "10\nHola Mundo\n3\nol a", "10\nHOLA MUNDO\n2\nola a"],
            correct=0,
            why="`trim` quita los espacios de los bordes (quedan 10 caracteres). `slice(1, 3)` va del índice 1 al 2 (el 3 no entra), así que da `ol`, y `at(-1)` toma la última letra."),
        sabotage=dict(
            code=r'''function esPalindromo(texto) {
  const limpio = texto.toLowerCase().replace(/[^a-z0-9]/g, "");
  const alReves = limpio.split("").reverse().join("");
  return limpio === alReves;
}

function capitalizar(frase) {
  return frase
    .trim()
    .split(/\s+/)
    .map((palabra) => palabra.charAt(0).toUpperCase() + palabra.slice(1))
    .join(" ");
}

console.log(esPalindromo("Anita lava la tina"));
console.log(esPalindromo("JavaScript"));
console.log(capitalizar("  hOLA   mundo "));
''',
            story="El bibliotecario ya no reconoce «Átale, demoníaco Caín…» y el cartel dice «HOLA Mundo». Alguien se llevó las tildes y las minúsculas.",
            bugs=2),
        hints=[
            "Un palíndromo se compara contra sí mismo al revés, pero antes hay que dejar solo las letras y dígitos, todo en minúscula y sin tildes.",
            "Para limpiar: pasa a minúscula, separa las tildes con `normalize(\"NFD\")` y borra con `replace` lo que no sea `a-z` ni `0-9`. Para capitalizar: recorta, separa por espacios, transforma cada palabra y vuelve a unir.",
            "Cada palabra queda bien con la primera letra en mayúscula (`charAt(0).toUpperCase()`) más el resto en minúscula (`slice(1).toLowerCase()`).",
        ]),
    "4.2": dict(
        piece=dict(layer='Lógica de negocio', name='Cálculos del carrito', why='Filtra, transforma y suma productos: el motor que calcula cuánto cuesta un pedido.'),
        incident=dict(
            story='Contabilidad: el promedio de los números pares de un reporte sale más bajo de lo que debería.',
            log='Pares de [1..7]: 1.7142857142857142\nPares de [2, 4]: 3\nPares de [2, 4, 1, 1]: 1.5\nSin pares: 0',
            code=r'''function promedioPares(numeros) {
  const pares = numeros.filter((n) => n % 2 === 0);
  if (pares.length === 0) return 0;
  const suma = pares.reduce((acc, n) => acc + n, 0);
  return suma / numeros.length;
}

console.log("Pares de [1..7]:", promedioPares([1, 2, 3, 4, 5, 6, 7]));
console.log("Pares de [2, 4]:", promedioPares([2, 4]));
console.log("Pares de [2, 4, 1, 1]:", promedioPares([2, 4, 1, 1]));
console.log("Sin pares:", promedioPares([1, 3, 5]));
''',
            options=[
                'filter no devuelve los pares sino todos los números, y por eso la suma sale rara.',
                'reduce arranca con 0 y eso reduce el resultado final.',
                'La suma es correcta, pero se divide entre numeros.length (todos los números) en vez de pares.length (solo los pares).',
                'El caso sin pares debería devolver NaN, no 0, y eso contamina el resto.',
            ],
            correct=2,
            why='Se suma solo lo par pero se divide entre la cantidad total, así que cada impar baja el promedio. Divide entre pares.length: return suma / pares.length;'),
        decide=dict(
            kind="tradeoff",
            q='Para totalCarrito, ¿qué prefieres cuando el equipo lo va a mantener durante años?',
            options=[
                'Un for con variables acumuladoras: siempre es más rápido que reduce.',
                'Un forEach que modifica una variable externa: es lo más flexible.',
                'Una función recursiva: demuestra que dominas el lenguaje.',
                'reduce con un callback corto: expresa "acumula precio por cantidad" sin estado mutable a la vista, y en un carrito la diferencia de velocidad es invisible.',
            ],
            correct=3,
            why='Para listas de carrito (decenas de elementos) la claridad pesa más que los microsegundos. Cambiarías a un for si midieras que ese bucle es un cuello de botella con millones de elementos.'),
        refactor=dict(
            story='promedioPares da bien los resultados, pero está escrita como si reduce y filter no existieran.',
            code=r'''function nombresCaros(productos, minimo) {
  return productos.filter((p) => p.precio >= minimo).map((p) => p.nombre);
}

function totalCarrito(productos) {
  return productos.reduce((suma, p) => suma + p.precio * p.cantidad, 0);
}

function promedioPares(numeros) {
  let s = 0;
  let c = 0;
  for (let i = 0; i < numeros.length; i++) {
    if (numeros[i] % 2 === 0) {
      s = s + numeros[i];
      c = c + 1;
    }
  }
  if (c === 0) {
    return 0;
  } else {
    return s / c;
  }
}
''',
            smells=[
                'Un bucle manual con dos acumuladores donde hay herramientas del lenguaje para filtrar y sumar.',
                'Un if/else al final que se resuelve con una salida temprana.',
                'Nombres de una letra que obligan a adivinar qué guarda cada variable.',
            ],
            rules=[
                ('Sin bucle for en promedioPares', r"\bfor\s*\(", 0, 0),
                ('Sin else', r"\belse\b", 0, 0),
                ('Sin variables s ni c', r"\b[sc]\b", 0, 0),
                ('Usa filter al menos dos veces en el archivo', r"\.filter\(", 2, 9),
            ],
            solution=r'''function nombresCaros(productos, minimo) {
  return productos.filter((p) => p.precio >= minimo).map((p) => p.nombre);
}

function totalCarrito(productos) {
  return productos.reduce((suma, p) => suma + p.precio * p.cantidad, 0);
}

function promedioPares(numeros) {
  const pares = numeros.filter((n) => n % 2 === 0);
  if (pares.length === 0) return 0;
  return pares.reduce((suma, n) => suma + n, 0) / pares.length;
}
'''),
        predict=dict(
            code=r'''const n = [3, 1, 2];
const r = n.map((x) => x * 2).filter((x) => x > 2);
console.log(r);
console.log(n.reduce((a, x) => a * x));
console.log([10, 9, 1].sort());
''',
            options=["[ 6, 4 ]\n6\n[ 1, 9, 10 ]", "[ 6, 2, 4 ]\n6\n[ 1, 10, 9 ]", "[ 6, 4 ]\n5\n[ 1, 9, 10 ]", "[ 6, 4 ]\n6\n[ 1, 10, 9 ]"],
            correct=3,
            why="`map` da [6, 2, 4] y `filter` deja [6, 4]. El `reduce` multiplica 3*1*2 = 6. Y `sort()` sin comparador ordena como texto: \"10\" va antes que \"9\"."),
        sabotage=dict(
            code=r'''function nombresCaros(productos, minimo) {
  return productos.filter((p) => p.precio > minimo).map((p) => p.nombre);
}

function totalCarrito(productos) {
  return productos.reduce((suma, p) => suma + p.precio * p.cantidad);
}

function promedioPares(numeros) {
  const pares = numeros.filter((n) => n % 2 === 0);
  if (pares.length === 0) return 0;
  return pares.reduce((suma, n) => suma + n, 0) / pares.length;
}

const tienda = [
  { nombre: "Teclado", precio: 25, cantidad: 1 },
  { nombre: "Mouse", precio: 12, cantidad: 2 },
  { nombre: "Monitor", precio: 150, cantidad: 1 },
];
console.log("Caros:", nombresCaros(tienda, 20));
console.log("Total:", totalCarrito(tienda));
console.log("Promedio de pares:", promedioPares([1, 2, 3, 4, 5, 6, 7]));
''',
            story="La caja registradora dice que el Monitor cuesta `[object Object]150`. Un cero inicial se perdió y un «mayor o igual» se quedó corto.",
            bugs=2),
        hints=[
            "Cada función es una tubería sobre el arreglo: `filter` para quedarte con algunos elementos, `map` para transformarlos y `reduce` para juntarlos en un valor.",
            "Para `nombresCaros`: primero filtra por precio, luego transforma cada producto en su nombre. Para el promedio: filtra los pares, protege el caso sin pares, y divide la suma entre cuántos son.",
            "`reduce` con un valor inicial: `arreglo.reduce((acumulado, elemento) => ..., 0)`; sin el `0`, un arreglo vacío o de objetos da resultados raros.",
        ]),
    "5.1": dict(
        piece=dict(layer='Modelo de datos', name='Entidades con métodos', why='Modela cosas reales como objetos con datos y comportamiento, y los copia sin alterar el original.'),
        incident=dict(
            story='Soporte: tras actualizar la edad de Ana en la copia, el registro original también cambió y el historial quedó corrupto.',
            log="Antes: 26 | Después: 26\n{ nombre: 'Ana', edad: 26, ciudad: 'Quito' }",
            code=r'''function actualizar(objeto, cambios) {
  Object.assign(objeto, cambios);
  return objeto;
}

const ana = { nombre: "Ana", edad: 25 };
const anaMayor = actualizar(ana, { edad: 26, ciudad: "Quito" });

console.log("Antes:", ana.edad, "| Después:", anaMayor.edad);
console.log(ana);
''',
            options=[
                'Object.assign no acepta objetos con propiedades nuevas y las mezcla de forma incorrecta.',
                'console.log imprime los objetos por referencia, por eso se ve el valor nuevo en las dos líneas.',
                'Object.assign copia sobre su primer argumento, que aquí es el objeto original: se muta y se devuelve la misma referencia en lugar de una copia nueva.',
                'El parámetro cambios debería ser un arreglo y no un objeto.',
            ],
            correct=2,
            why='Object.assign(objeto, cambios) modifica objeto. Crea un objeto nuevo: { ...objeto, ...cambios } o Object.assign({}, objeto, cambios).'),
        decide=dict(
            kind='tradeoff',
            q='actualizar copia con spread, pero ahora los objetos traen una dirección anidada que luego se modifica. ¿Qué haces?',
            code=r'''const copia = { ...objeto, ...cambios };
''',
            options=[
                'Seguir con spread: copia todo, también los objetos anidados.',
                'Usar Object.assign, que sí copia en profundidad.',
                'Usar structuredClone cuando haya objetos anidados que se vayan a modificar; el spread basta para objetos planos y es más barato.',
                'Congelar el original con Object.freeze y olvidarte de copiar.',
            ],
            correct=2,
            why='El spread es una copia superficial: el objeto anidado queda compartido. structuredClone copia en profundidad pero cuesta más y no copia funciones; elige según la forma de tus datos.'),
        refactor=dict(
            story='Las tres funciones andan, pero están hechas con var, for in y un if para la coma del primer elemento.',
            code=r'''function crearPersona(n, e) {
  var o = {};
  o.nombre = n;
  o.edad = e;
  o.saludar = function () {
    return "Hola, soy " + this.nombre;
  };
  return o;
}

function actualizar(o, c) {
  var r = {};
  for (var k in o) {
    r[k] = o[k];
  }
  for (var k in c) {
    r[k] = c[k];
  }
  return r;
}

function describir(o) {
  var s = "";
  var primero = true;
  for (var k in o) {
    if (primero) {
      s = s + k + "=" + o[k];
      primero = false;
    } else {
      s = s + ", " + k + "=" + o[k];
    }
  }
  return s;
}

var ana = crearPersona("Ana", 25);
var anaMayor = actualizar(ana, { edad: 26, ciudad: "Quito" });
console.log(ana.saludar());
console.log("Antes:", ana.edad, "| Después:", anaMayor.edad);
console.log(describir({ nombre: "Ana", edad: 25 }));
''',
            smells=[
                'Copiar propiedades una por una con for in, cuando existe el spread.',
                'Una bandera primero para decidir dónde va la coma.',
                'var y nombres de una letra.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin for in', r'\bfor\s*\(\s*\w+\s+\w+\s+in\b', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin nombres de una letra', r'\b[noecrks]\b', 0, 0),
            ],
            solution=r'''function crearPersona(nombre, edad) {
  return {
    nombre,
    edad,
    saludar() {
      return `Hola, soy ${this.nombre}`;
    },
  };
}

function actualizar(objeto, cambios) {
  return { ...objeto, ...cambios };
}

function describir(objeto) {
  return Object.entries(objeto)
    .map(([clave, valor]) => `${clave}=${valor}`)
    .join(", ");
}

const ana = crearPersona("Ana", 25);
const anaMayor = actualizar(ana, { edad: 26, ciudad: "Quito" });
console.log(ana.saludar());
console.log("Antes:", ana.edad, "| Después:", anaMayor.edad);
console.log(describir({ nombre: "Ana", edad: 25 }));
'''),
        predict=dict(
            code=r'''const a = { x: 1, y: { z: 2 } };
const b = { ...a };
b.x = 10;
b.y.z = 20;
console.log(a.x, a.y.z);
console.log("x" in a, a.w, Object.keys(a).length);
''',
            options=["1 2\ntrue undefined 2", "1 20\ntrue undefined 2", "10 20\ntrue undefined 2", "1 20\ntrue null 2"],
            correct=1,
            why="El spread es una copia superficial: `b.x` es independiente, pero `b.y` apunta al mismo objeto interno que `a.y`, así que `a.y.z` cambia a 20. Una propiedad que no existe da `undefined`."),
        sabotage=dict(
            code=r'''function crearPersona(nombre, edad) {
  return {
    nombre,
    edad,
    saludar() {
      return `Hola, soy ${this.nombre}`;
    },
  };
}

function actualizar(objeto, cambios) {
  return Object.assign(objeto, cambios);
}

function describir(objeto) {
  return Object.entries(objeto)
    .map(([clave, valor]) => `${clave}=${valor}`)
    .join(",");
}

const ana = crearPersona("Ana", 25);
const anaMayor = actualizar(ana, { edad: 26, ciudad: "Quito" });
console.log(ana.saludar());
console.log("Antes:", ana.edad, "| Después:", anaMayor.edad);
console.log(describir({ nombre: "Ana", edad: 25 }));
''',
            story="Actualizas la ficha de un jugador y, sorpresa, también cambió el original: el clon era el mismo jugador con otro disfraz.",
            bugs=2),
        hints=[
            "Un objeto es un conjunto de pares clave-valor; para copiar y cambiar sin tocar el original se crea otro objeto en vez de modificar el que llega.",
            "`actualizar` es un objeto nuevo que reparte (`...`) primero las propiedades de uno y después las de otro. `describir` convierte el objeto en una lista de pares, la transforma y la une.",
            "`Object.entries(objeto)` te da una lista de pares `[clave, valor]`; con `map` conviertes cada par en texto y con `join(\", \")` los unes.",
        ]),
    "5.2": dict(
        piece=dict(layer='Entrada/Salida', name='Lector de pedidos JSON', why='Interpreta el JSON que llega por la red y lo convierte en un resumen listo para el negocio.'),
        incident=dict(
            story='Soporte: el pedido de Ana sale con total NaN apenas incluye un producto sin descuento.',
            log="{ cliente: 'Ana', unidades: 3, total: NaN }",
            code=r'''function resumenPedido(json) {
  const pedido = JSON.parse(json);
  let unidades = 0;
  let total = 0;

  for (const item of pedido.items) {
    unidades += item.cantidad;
    total += item.precio * item.cantidad * (1 - item.descuento / 100);
  }
  return { cliente: pedido.cliente, unidades, total };
}

const json = '{"cliente":"Ana","items":[{"producto":"Teclado","precio":25,"cantidad":1},{"producto":"Mouse","precio":12,"cantidad":2,"descuento":50}]}';
console.log(resumenPedido(json));
''',
            options=[
                'JSON.parse convierte los números a texto, por eso el producto da NaN.',
                'El bucle for…of recorre las claves del arreglo y no los items.',
                'La propiedad pedido.items debería leerse con corchetes para que funcione.',
                'El campo descuento es opcional: en los items que no lo traen vale undefined y 1 - undefined / 100 es NaN, que contagia todo el total.',
            ],
            correct=3,
            why='Los campos opcionales de un JSON pueden faltar. Dales un valor por defecto con ??: (item.descuento ?? 0). Así undefined deja de contagiar el cálculo con NaN.'),
        decide=dict(
            kind='edge',
            q='Un pedido llega con la lista items vacía. ¿Qué debería ser masCaro?',
            options=[
                'Una cadena vacía, para que siempre sea un texto.',
                'El texto "ninguno", que se ve bien en pantalla.',
                'null: representa explícitamente que no hay producto, sin chocar con un nombre real.',
                '0, porque el total también es 0.',
            ],
            correct=2,
            why='null dice "no hay valor" sin confundirse con un producto llamado "ninguno" o "". Quien muestre el dato decide el texto amable. Si tu API siempre devuelve strings, documenta un valor centinela.'),
        refactor=dict(
            story='El resumen da bien, pero repite pedido.items[i] veinte veces y trata el descuento con un if/else enorme.',
            code=r'''function resumenPedido(j) {
  var p = JSON.parse(j);
  var u = 0;
  var t = 0;
  var m = null;
  var may = -1;
  for (var i = 0; i < p.items.length; i++) {
    var l;
    if (p.items[i].descuento === undefined) {
      l = p.items[i].precio * p.items[i].cantidad;
    } else {
      l = p.items[i].precio * p.items[i].cantidad * (1 - p.items[i].descuento / 100);
    }
    u = u + p.items[i].cantidad;
    t = t + l;
    if (l > may) {
      may = l;
      m = p.items[i].producto;
    }
  }
  return { cliente: p.cliente, unidades: u, total: t, masCaro: m };
}

var json = '{"cliente":"Ana","items":[{"producto":"Teclado","precio":25,"cantidad":1},{"producto":"Mouse","precio":12,"cantidad":2,"descuento":50}]}';
console.log(resumenPedido(json));
''',
            smells=[
                'p.items[i] repetido una y otra vez en vez de una variable por item.',
                'if/else para decidir si hay descuento en lugar de un valor por defecto.',
                'Nombres de una letra y var.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin repetir items[i]', r'items\[i\]', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin nombres de una letra', r'\b[jputmlI]\b', 0, 0),
            ],
            solution=r'''function resumenPedido(json) {
  const pedido = JSON.parse(json);
  let unidades = 0;
  let total = 0;
  let masCaro = null;
  let mayor = -1;

  for (const item of pedido.items) {
    const linea = item.precio * item.cantidad * (1 - (item.descuento ?? 0) / 100);
    unidades += item.cantidad;
    total += linea;
    if (linea > mayor) {
      mayor = linea;
      masCaro = item.producto;
    }
  }
  return { cliente: pedido.cliente, unidades, total, masCaro };
}

const json = '{"cliente":"Ana","items":[{"producto":"Teclado","precio":25,"cantidad":1},{"producto":"Mouse","precio":12,"cantidad":2,"descuento":50}]}';
console.log(resumenPedido(json));
'''),
        predict=dict(
            code=r'''const t = '{"a":1,"b":[1,2,3]}';
const o = JSON.parse(t);
console.log(o.b.length, typeof o.a);
console.log(JSON.stringify({ n: 1, u: undefined, s: "x" }));
console.log(JSON.stringify([undefined]));
''',
            options=["3 string\n{\"n\":1,\"s\":\"x\"}\n[null]", "3 number\n{\"n\":1,\"u\":null,\"s\":\"x\"}\n[null]", "3 number\n{\"n\":1,\"s\":\"x\"}\n[null]", "3 number\n{\"n\":1,\"s\":\"x\"}\n[]"],
            correct=2,
            why="`JSON.parse` devuelve datos reales (número y arreglo). `JSON.stringify` omite las propiedades con `undefined` en objetos, pero en un arreglo las convierte en `null`."),
        sabotage=dict(
            code=r'''function resumenPedido(json) {
  const pedido = JSON.parse(json);
  let unidades = 0;
  let total = 0;
  let masCaro = null;
  let mayor = -1;

  for (const item of pedido.items) {
    const linea = item.precio * item.cantidad * (1 - (item.descuento ?? 0));
    unidades += item.cantidad;
    total += linea;
    if (linea >= mayor) {
      mayor = linea;
      masCaro = item.producto;
    }
  }
  return { cliente: pedido.cliente, unidades, total, masCaro };
}

const json = '{"cliente":"Ana","items":[{"producto":"Teclado","precio":25,"cantidad":1},{"producto":"Mouse","precio":12,"cantidad":2,"descuento":50}]}';
console.log(resumenPedido(json));
''',
            story="La tienda regaló un 5000 % de descuento (de ahí que el Mouse salga con total negativo) y en los empates siempre gana el último. Los clientes están encantados; el dueño, no.",
            bugs=2),
        hints=[
            "Primero hay que convertir el texto JSON en un objeto; después, recorrer los items acumulando varias cosas a la vez.",
            "Pasos: `JSON.parse`; un recorrido con variables acumuladoras (unidades, total y el mejor hasta ahora); el descuento es opcional, así que debe tener un valor por defecto.",
            "Para el descuento ausente usa `item.descuento ?? 0`, y para quedarte con el primero en un empate compara con `>` estricto.",
        ]),
    "6.1": dict(
        piece=dict(layer='Modelo de datos', name='Cuenta protegida', why='Encapsula el saldo en un campo privado para que solo se cambie con reglas claras.'),
        incident=dict(
            story='Reporte: tras transferir 500 desde una cuenta con 150, Ana quedó con -350 y Luis estrenó 500 que no existían.',
            log='Transferir 500: true\nAna tiene -350; Luis tiene 500',
            code=r'''class CuentaBancaria {
  #saldo;

  constructor(titular, saldoInicial) {
    this.titular = titular;
    this.#saldo = saldoInicial;
  }

  retirar(monto) {
    if (!(monto > 0) || monto > this.#saldo) return false;
    this.#saldo -= monto;
    return true;
  }

  depositar(monto) {
    if (!(monto > 0)) return false;
    this.#saldo += monto;
    return true;
  }

  transferir(destino, monto) {
    this.#saldo -= monto;
    destino.depositar(monto);
    return true;
  }

  get saldo() {
    return this.#saldo;
  }
}

const ana = new CuentaBancaria("Ana", 150);
const luis = new CuentaBancaria("Luis", 0);
console.log("Transferir 500:", ana.transferir(luis, 500));
console.log(`${ana.titular} tiene ${ana.saldo}; Luis tiene ${luis.saldo}`);
''',
            options=[
                'El saldo debería ser una propiedad pública para poder compararse antes de transferir.',
                'transferir no reutiliza retirar: se salta las validaciones (monto positivo y saldo suficiente), resta directamente al saldo y siempre devuelve true.',
                'depositar debería lanzar una excepción cuando el monto es mayor que el saldo del destino.',
                'El campo privado #saldo no se puede modificar desde dentro de la clase.',
            ],
            correct=1,
            why='Cada regla del negocio debe vivir en un solo lugar. Haz que transferir llame a this.retirar(monto) y solo deposite si devolvió true.'),
        decide=dict(
            kind='tradeoff',
            q='Para proteger el saldo, ¿campo privado con # o la convención _saldo?',
            options=[
                'La convención _saldo: es simple y funciona igual de bien en todos los casos.',
                'El campo privado #saldo: el lenguaje impide leerlo o escribirlo desde fuera; la convención _ solo es una petición educada.',
                'Hacer público saldo y confiar en que nadie lo toque.',
                'Guardarlo en una variable global y exponer solo funciones.',
            ],
            correct=1,
            why='#saldo garantiza el encapsulamiento en tiempo de ejecución. La convención _ es aceptable si necesitas acceder en pruebas o soportar entornos viejos sin campos privados.'),
        refactor=dict(
            story='La cuenta funciona, pero retirar y transferir repiten las mismas validaciones con else y nombres de una letra.',
            code=r'''class CuentaBancaria {
  #saldo;
  #movimientos = [];

  constructor(t, s) {
    this.titular = t;
    this.#saldo = s;
  }

  depositar(m) {
    if (m > 0) {
      this.#saldo = this.#saldo + m;
      this.#movimientos.push("depósito " + m);
      return true;
    } else {
      return false;
    }
  }

  retirar(m) {
    if (m > 0) {
      if (m <= this.#saldo) {
        this.#saldo = this.#saldo - m;
        this.#movimientos.push("retiro " + m);
        return true;
      } else {
        return false;
      }
    } else {
      return false;
    }
  }

  transferir(d, m) {
    if (m > 0) {
      if (m <= this.#saldo) {
        this.#saldo = this.#saldo - m;
        this.#movimientos.push("retiro " + m);
        d.depositar(m);
        return true;
      } else {
        return false;
      }
    } else {
      return false;
    }
  }

  get saldo() {
    return this.#saldo;
  }

  get movimientos() {
    return [...this.#movimientos];
  }
}

const ana = new CuentaBancaria("Ana", 100);
const luis = new CuentaBancaria("Luis", 0);
ana.depositar(50);
console.log("Retiro de 500:", ana.retirar(500));
console.log("Transferir 40 a Luis:", ana.transferir(luis, 40));
console.log(ana.titular + " tiene " + ana.saldo + "; Luis tiene " + luis.saldo);
console.log(ana.movimientos);
''',
            smells=[
                'transferir copia las validaciones y el retiro de retirar.',
                'if dentro de if con else que solo devuelve false.',
                'Parámetros t, s, m y d.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Un solo lugar donde se registra el retiro', r'#movimientos\.push', 0, 2),
                ('Sin parámetros de una letra', r'\b[tsmd]\b', 0, 0),
            ],
            solution=r'''class CuentaBancaria {
  #saldo;
  #movimientos = [];

  constructor(titular, saldoInicial) {
    this.titular = titular;
    this.#saldo = saldoInicial;
  }

  depositar(monto) {
    if (!(monto > 0)) return false;
    this.#saldo += monto;
    this.#movimientos.push(`depósito ${monto}`);
    return true;
  }

  retirar(monto) {
    if (!(monto > 0) || monto > this.#saldo) return false;
    this.#saldo -= monto;
    this.#movimientos.push(`retiro ${monto}`);
    return true;
  }

  transferir(destino, monto) {
    if (!this.retirar(monto)) return false;
    destino.depositar(monto);
    return true;
  }

  get saldo() {
    return this.#saldo;
  }

  get movimientos() {
    return [...this.#movimientos];
  }
}

const ana = new CuentaBancaria("Ana", 100);
const luis = new CuentaBancaria("Luis", 0);
ana.depositar(50);
console.log("Retiro de 500:", ana.retirar(500));
console.log("Transferir 40 a Luis:", ana.transferir(luis, 40));
console.log(`${ana.titular} tiene ${ana.saldo}; Luis tiene ${luis.saldo}`);
console.log(ana.movimientos);
'''),
        predict=dict(
            code=r'''class Contador {
  #n = 0;
  static creados = 0;
  constructor() { Contador.creados++; }
  subir() { this.#n++; return this; }
  get valor() { return this.#n; }
}
const a = new Contador();
a.subir().subir();
const b = new Contador();
console.log(a.valor, b.valor, Contador.creados, a.n);
''',
            options=["2 0 2 undefined", "2 2 2 undefined", "2 0 1 undefined", "2 0 2 0"],
            correct=0,
            why="Cada instancia tiene su propio `#n`, mientras `creados` es estático y vive en la clase. `a.n` no existe porque el campo privado `#n` es otra cosa: da `undefined`."),
        sabotage=dict(
            code=r'''class CuentaBancaria {
  #saldo;
  #movimientos = [];

  constructor(titular, saldoInicial) {
    this.titular = titular;
    this.#saldo = saldoInicial;
  }

  depositar(monto) {
    if (!(monto > 0)) return false;
    this.#saldo += monto;
    this.#movimientos.push(`depósito ${monto}`);
    return true;
  }

  retirar(monto) {
    if (!(monto > 0) || monto >= this.#saldo) return false;
    this.#saldo -= monto;
    this.#movimientos.push(`retiro ${monto}`);
    return true;
  }

  transferir(destino, monto) {
    this.retirar(monto);
    destino.depositar(monto);
    return true;
  }

  get saldo() {
    return this.#saldo;
  }

  get movimientos() {
    return [...this.#movimientos];
  }
}

const ana = new CuentaBancaria("Ana", 100);
const luis = new CuentaBancaria("Luis", 0);
ana.depositar(50);
console.log("Retiro de 500:", ana.retirar(500));
console.log("Transferir 40 a Luis:", ana.transferir(luis, 40));
console.log(`${ana.titular} tiene ${ana.saldo}; Luis tiene ${luis.saldo}`);
console.log(ana.movimientos);
''',
            story="Tu banco regala dinero: transferir más de lo que hay no da error, y retirar el saldo exacto se considera un robo.",
            bugs=2),
        hints=[
            "Una clase guarda sus datos en campos privados y los demás código solo los toca a través de métodos, para que nadie salte las reglas.",
            "Estrategia: cada operación valida primero (monto positivo, saldo suficiente), luego cambia el saldo y registra el movimiento; `transferir` se apoya en `retirar` y `depositar` en vez de repetir las reglas.",
            "El getter `movimientos` no debe devolver el arreglo privado mismo, sino una copia (`[...algo]`), o desde afuera podrían reescribir el historial.",
        ]),
    "6.2": dict(
        piece=dict(layer='Modelo de datos', name='Jerarquía de entidades', why='Reutiliza comportamiento con herencia y deja que cada tipo responda a su manera.'),
        incident=dict(
            story='Equipo: al crear un Círculo la app se cae con un ReferenceError que menciona super y this.',
            log="main.js:13\n    this.radio = radio;\n    ^\n\nReferenceError: Must call super constructor in derived class before accessing 'this' or returning from derived constructor\n    at new Circulo (main.js:13:5)\n    at Object.<anonymous> (main.js:22:11)",
            code=r'''class Figura {
  constructor(nombre) {
    this.nombre = nombre;
  }

  area() {
    return 0;
  }
}

class Circulo extends Figura {
  constructor(radio) {
    this.radio = radio;
    super("Círculo");
  }

  area() {
    return Math.PI * this.radio ** 2;
  }
}

const c = new Circulo(1);
console.log(c.nombre, c.area().toFixed(2));
''',
            options=[
                'En un constructor de clase hija hay que llamar a super(...) antes de tocar this: aquí se asigna this.radio primero y la clase padre todavía no inicializó el objeto.',
                'El método area de la clase hija debería llamarse igual que la clase: Circulo.',
                'Math.PI no existe dentro de una clase que hereda; hay que importarlo.',
                'La clase Figura debería declararse después de Circulo para que la herencia funcione.',
            ],
            correct=0,
            why='En una clase derivada, this no existe hasta que super() se ejecuta. Pon super("Círculo") como primera línea del constructor y luego asigna this.radio.'),
        decide=dict(
            kind='tradeoff',
            q='Tu Figura nunca se va a instanciar directamente y un compañero olvidó sobrescribir area() en Triangulo. ¿Qué debería hacer area() de la clase base?',
            options=[
                'Devolver 0, para que el programa siga funcionando aunque el área esté mal.',
                'Devolver NaN, que ya avisa solo.',
                'Devolver undefined, para dejar la decisión al llamador.',
                'Lanzar un Error("area() debe implementarse"): el olvido se detecta en la primera ejecución en vez de falsear totales.',
            ],
            correct=3,
            why='Un 0 silencioso es un bug que nadie ve. Fallar rápido cuesta menos que un total mal calculado. Si la base sí es instanciable (figura vacía válida), devolver 0 puede ser razonable.'),
        refactor=dict(
            story='Las figuras andan, pero totalizan con un bucle y var, y los nombres de una letra esconden qué es cada cosa.',
            code=r'''class Figura {
  constructor(nombre) {
    this.nombre = nombre;
  }

  area() {
    return 0;
  }

  describir() {
    return this.nombre + ": área " + this.area().toFixed(2);
  }
}

class Circulo extends Figura {
  constructor(r) {
    super("Círculo");
    this.radio = r;
  }

  area() {
    return Math.PI * this.radio * this.radio;
  }
}

class Cuadrado extends Figura {
  constructor(l) {
    super("Cuadrado");
    this.lado = l;
  }

  area() {
    return this.lado * this.lado;
  }
}

class Triangulo extends Figura {
  constructor(b, h) {
    super("Triángulo");
    this.base = b;
    this.altura = h;
  }

  area() {
    return this.base * this.altura / 2;
  }
}

function areaTotal(figuras) {
  var total = 0;
  for (var i = 0; i < figuras.length; i++) {
    total = total + figuras[i].area();
  }
  return total;
}

function mayor(figuras) {
  var elegida = null;
  for (var i = 0; i < figuras.length; i++) {
    if (elegida === null) {
      elegida = figuras[i];
    } else {
      if (figuras[i].area() > elegida.area()) {
        elegida = figuras[i];
      }
    }
  }
  return elegida;
}

var lista = [new Circulo(1), new Cuadrado(2), new Triangulo(4, 3)];
for (var i = 0; i < lista.length; i++) {
  console.log(lista[i].describir());
}
console.log("Área total:", areaTotal(lista).toFixed(2));
console.log("La mayor es:", mayor(lista).nombre);
''',
            smells=[
                'areaTotal acumula con un bucle y var en vez de reduce.',
                'mayor anida un else dentro de otro if.',
                'Parámetros r, l, b y h que no dicen qué miden.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('Suma con reduce', r'\.reduce\(', 1, 99),
                ('Sin parámetros de una letra', r'\b[rlbh]\b', 0, 0),
            ],
            solution=r'''class Figura {
  constructor(nombre) {
    this.nombre = nombre;
  }

  area() {
    return 0;
  }

  describir() {
    return `${this.nombre}: área ${this.area().toFixed(2)}`;
  }
}

class Circulo extends Figura {
  constructor(radio) {
    super("Círculo");
    this.radio = radio;
  }

  area() {
    return Math.PI * this.radio ** 2;
  }
}

class Cuadrado extends Figura {
  constructor(lado) {
    super("Cuadrado");
    this.lado = lado;
  }

  area() {
    return this.lado * this.lado;
  }
}

class Triangulo extends Figura {
  constructor(base, altura) {
    super("Triángulo");
    this.base = base;
    this.altura = altura;
  }

  area() {
    return (this.base * this.altura) / 2;
  }
}

function areaTotal(figuras) {
  return figuras.reduce((suma, f) => suma + f.area(), 0);
}

function mayor(figuras) {
  let elegida = null;
  for (const f of figuras) {
    if (elegida === null || f.area() > elegida.area()) elegida = f;
  }
  return elegida;
}

const figuras = [new Circulo(1), new Cuadrado(2), new Triangulo(4, 3)];
for (const f of figuras) console.log(f.describir());
console.log("Área total:", areaTotal(figuras).toFixed(2));
console.log("La mayor es:", mayor(figuras).nombre);
'''),
        predict=dict(
            code=r'''class A {
  hablar() { return "A"; }
  saludo() { return "Soy " + this.hablar(); }
}
class B extends A {
  hablar() { return "B" + super.hablar(); }
}
console.log(new B().saludo());
console.log(new A().saludo());
console.log(new B() instanceof A);
''',
            options=["Soy A\nSoy A\ntrue", "Soy B\nSoy A\ntrue", "Soy BA\nSoy A\nfalse", "Soy BA\nSoy A\ntrue"],
            correct=3,
            why="`this.hablar()` busca el método en la clase real del objeto: en `B` es el sobrescrito, que además llama a `super.hablar()` y da `BA`. Un `B` es también un `A`, así que `instanceof` da `true`."),
        sabotage=dict(
            code=r'''class Figura {
  constructor(nombre) {
    this.nombre = nombre;
  }

  area() {
    return 0;
  }

  describir() {
    return `${this.nombre}: área ${this.area().toFixed(2)}`;
  }
}

class Circulo extends Figura {
  constructor(radio) {
    super("Círculo");
    this.radio = radio;
  }

  area() {
    return Math.PI * this.radio ** 2;
  }
}

class Cuadrado extends Figura {
  constructor(lado) {
    super("Cuadrado");
    this.lado = lado;
  }

  area() {
    return this.lado * this.lado;
  }
}

class Triangulo extends Figura {
  constructor(base, altura) {
    super("Triángulo");
    this.base = base;
    this.altura = altura;
  }

  area() {
    return this.base * this.altura;
  }
}

function areaTotal(figuras) {
  return figuras.reduce((suma, f) => suma + f.area(), 0);
}

function mayor(figuras) {
  let elegida = null;
  for (const f of figuras) {
    if (elegida === null || f.area() >= elegida.area()) elegida = f;
  }
  return elegida;
}

const figuras = [new Circulo(1), new Cuadrado(2), new Triangulo(4, 3)];
for (const f of figuras) console.log(f.describir());
console.log("Área total:", areaTotal(figuras).toFixed(2));
console.log("La mayor es:", mayor(figuras).nombre);
''',
            story="Los triángulos salieron el doble de grandes que el planeta y, en los empates, siempre gana la última figura. La fábrica pide una auditoría.",
            bugs=2),
        hints=[
            "La clase padre guarda lo común (el nombre, `describir`) y cada hija solo aporta lo propio (su forma de calcular el área).",
            "Estrategia: `describir` vive solo en `Figura` y llama a `this.area()`; como `this` es la figura real, cada una responde con su fórmula. Para `mayor`, recorre guardando la mejor hasta ahora.",
            "En cada hija el constructor empieza con `super(\"su nombre\")` antes de tocar `this`; el área del triángulo es base × altura / 2.",
        ]),
    "7.1": dict(
        piece=dict(layer='Validación y errores', name='Manejo de errores', why='Si llega basura, la ruta responde con un motivo claro y el servidor sigue de pie.'),
        incident=dict(
            story='Soporte: el formulario de registro acepta una edad vacía y la guarda como 0 años.',
            log='"25" -> 25\n"abc" -> Edad inválida\n"" -> 0\n"   " -> 0\n"200" -> Edad fuera de rango',
            code=r'''function leerEdad(texto) {
  const edad = Number(texto.trim());
  if (!Number.isInteger(edad)) throw new Error("Edad inválida");
  if (edad < 0 || edad > 130) throw new Error("Edad fuera de rango");
  return edad;
}

for (const entrada of ["25", "abc", "", "   ", "200"]) {
  try {
    console.log(JSON.stringify(entrada), "->", leerEdad(entrada));
  } catch (e) {
    console.log(JSON.stringify(entrada), "->", e.message);
  }
}
''',
            options=[
                'El try/catch del bucle se traga el error de las entradas vacías.',
                'El rango de 0 a 130 incluye al cero y por eso lo deja pasar.',
                'Number.isInteger acepta cualquier texto que contenga espacios.',
                'Number convierte el texto vacío en 0, que es un entero válido: la validación nunca ve que no había nada escrito.',
            ],
            correct=3,
            why='Number("") vale 0, así que pasa todos los filtros. Revisa el texto antes de convertir: if (texto.trim() === "") throw new Error("Edad inválida");'),
        decide=dict(
            kind="tradeoff",
            q='En edadSegura necesitas atrapar el error de leerEdad. ¿Qué haces en el catch?',
            code=r'''function edadSegura(texto, porDefecto = null) {
  try {
    return leerEdad(texto);
  } catch (e) {
    // ¿qué va aquí?
  }
}
''',
            options=[
                'Devolver porDefecto: este catch existe justo para eso. Si hubiera errores que no esperas, los volverías a lanzar.',
                'No poner nada: un catch vacío es lo más limpio.',
                'Devolver siempre 0, para que el resto del programa nunca se entere.',
                'Imprimir el error con console.log y no devolver nada.',
            ],
            correct=0,
            why='El catch debe decidir una respuesta clara y conocida. Con un catch vacío o que no devuelve nada, el error desaparece y aparecen undefined más adelante. En un servidor real además registrarías el error antes de seguir.'),
        refactor=dict(
            story='La validación funciona, pero parece una escalera de else y el mismo mensaje aparece repetido.',
            code=r'''function leerEdad(texto) {
  const t = texto.trim();
  if (t === "") {
    throw new Error("Edad inválida");
  }
  const x = Number(t);
  if (!Number.isInteger(x)) {
    throw new Error("Edad inválida");
  }
  if (x >= 0) {
    if (x <= 130) {
      return x;
    } else {
      throw new Error("Edad fuera de rango");
    }
  } else {
    throw new Error("Edad fuera de rango");
  }
}

function edadSegura(texto, porDefecto = null) {
  try {
    const r = leerEdad(texto);
    return r;
  } catch (e) {
    return porDefecto;
  }
}

function promedioEdades(textos) {
  let suma = 0;
  let c = 0;
  for (let i = 0; i < textos.length; i++) {
    try {
      suma += leerEdad(textos[i]);
      c++;
    } catch (e) {}
  }
  if (c === 0) {
    return null;
  } else {
    return suma / c;
  }
}
''',
            smells=[
                'Los mismos mensajes de error están escritos dos veces cada uno.',
                'Ifs anidados y else para decidir una sola cosa: si la edad está en un rango.',
                'Variables de una letra y un número 130 escondido en medio del código.',
            ],
            rules=[
                ('Sin else', r"\belse\b", 0, 0),
                ('Cada mensaje de error una sola vez', r"Edad inválida", 0, 1),
                ('Sin nombres de una letra (t, x, r, c)', r"\b[txrc]\b", 0, 0),
                ('Sin if anidados', r"\bif\s*\([^\n]*\{\s*\n\s*if\b", 0, 0),
            ],
            solution=r'''const EDAD_MAXIMA = 130;

function leerEdad(texto) {
  const edad = texto.trim() === "" ? NaN : Number(texto);
  if (!Number.isInteger(edad)) throw new Error("Edad inválida");
  if (edad < 0 || edad > EDAD_MAXIMA) throw new Error("Edad fuera de rango");
  return edad;
}

function edadSegura(texto, porDefecto = null) {
  try {
    return leerEdad(texto);
  } catch (error) {
    return porDefecto;
  }
}

function promedioEdades(textos) {
  const edades = [];
  for (const texto of textos) {
    const edad = edadSegura(texto);
    if (edad !== null) edades.push(edad);
  }
  if (edades.length === 0) return null;
  return edades.reduce((suma, edad) => suma + edad, 0) / edades.length;
}
'''),
        predict=dict(
            code=r'''function f() {
  try {
    return "try";
  } finally {
    console.log("finally");
  }
}
console.log(f());
try {
  null.x;
} catch (e) {
  console.log(e.name);
}
console.log(Number("x") || "NaN es falsy");
''',
            options=["try\nfinally\nTypeError\nNaN es falsy", "finally\ntry\nTypeError\nNaN es falsy", "finally\ntry\nReferenceError\nNaN es falsy", "finally\ntry\nTypeError\nNaN"],
            correct=1,
            why="El bloque `finally` siempre corre, incluso después de un `return`, y por eso imprime antes de que `console.log(f())` muestre `try`. Leer una propiedad de `null` lanza un `TypeError`."),
        sabotage=dict(
            code=r'''function leerEdad(texto) {
  const edad = Number(texto);
  if (!Number.isInteger(edad)) {
    throw new Error("Edad inválida");
  }
  if (edad < 0 || edad > 130) {
    throw new Error("Edad fuera de rango");
  }
  return edad;
}

function edadSegura(texto, porDefecto = null) {
  try {
    return leerEdad(texto);
  } catch (error) {
    return null;
  }
}

function promedioEdades(textos) {
  const edades = [];
  for (const texto of textos) {
    try {
      edades.push(leerEdad(texto));
    } catch (error) {
      // se ignora la edad inválida
    }
  }
  if (edades.length === 0) return null;
  return edades.reduce((suma, e) => suma + e, 0) / edades.length;
}

console.log(edadSegura("25"));
console.log(edadSegura("abc", -1));
console.log(promedioEdades(["20", "abc", "40", ""]));
try {
  leerEdad("200");
} catch (e) {
  console.log("Error:", e.message);
}
''',
            story="El registro civil acaba de inscribir a un ciudadano de 0 años sin nombre ni edad, y la lista de espera usa siempre `null` aunque pidas otro valor.",
            bugs=2),
        hints=[
            "Una función lanza un error cuando recibe algo que no puede aceptar; otra lo atrapa con `try/catch` y decide qué hacer.",
            "Estrategia: `leerEdad` valida en orden (vacío, no entero, fuera de rango) y lanza el mensaje exacto; `edadSegura` y `promedioEdades` envuelven la llamada en `try/catch`.",
            "Ojo con el texto vacío: `Number(\"\")` da `0`, que parece una edad válida. Compruébalo antes de convertir, con `texto.trim() === \"\"`.",
        ]),
    "7.2": dict(
        piece=dict(layer='Servicios asíncronos', name='Consulta asíncrona', why='Espera datos que tardan con promesas y async/await sin bloquear al resto de peticiones.'),
        incident=dict(
            story='Equipo: el programa imprime al usuario 1 y después muere con "Usuario no encontrado" sin llegar a lo demás.',
            log='Usuario 1: Ana\nmain.js:10\n  if (!usuario) throw new Error("Usuario no encontrado");\n                      ^\n\nError: Usuario no encontrado\n    at obtenerUsuario (main.js:10:23)\n    at async principal (main.js:17:20)',
            code=r'''const usuarios = [{ id: 1, nombre: "Ana" }];

function esperar(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function obtenerUsuario(id) {
  await esperar(100);
  const usuario = usuarios.find((u) => u.id === id);
  if (!usuario) throw new Error("Usuario no encontrado");
  return usuario;
}

async function principal() {
  const ana = await obtenerUsuario(1);
  console.log("Usuario 1:", ana.nombre);
  const fantasma = await obtenerUsuario(9);
  console.log("Usuario 9:", fantasma.nombre);
}

principal();
''',
            options=[
                'esperar(100) debería ser síncrono y no devolver una promesa, así que la espera se pierde.',
                'obtenerUsuario no debería ser async: las funciones async no pueden lanzar errores.',
                'El error está en usuarios.find, que lanza la excepción cuando no encuentra al usuario.',
                'La llamada await obtenerUsuario(9) rechaza la promesa y nadie la atrapa: falta try/catch (o .catch) alrededor, así que el rechazo termina el programa.',
            ],
            correct=3,
            why='Un await sobre una promesa rechazada lanza la excepción en esa línea. Envuélvelo en try/catch y decide qué hacer (valor por defecto, mensaje) en lugar de dejar que tumbe el programa.'),
        decide=dict(
            kind='tradeoff',
            q='Debes consultar 20 usuarios independientes y cada consulta tarda 100 ms. ¿Cómo las lanzas?',
            options=[
                'Con un bucle for y await dentro: así el orden es seguro (2 segundos en total).',
                'Con Promise.all sobre todas a la vez: tardan cerca de 100 ms en total; pasa a lotes o a un bucle si el servidor limita las peticiones simultáneas.',
                'Lanzándolas sin await ni Promise.all y esperando que acaben solas.',
                'Con setTimeout encadenados de 100 ms.',
            ],
            correct=1,
            why='Las consultas independientes deben ir en paralelo. Promise.all mantiene el orden de los resultados. Secuencial sí conviene cuando cada paso depende del anterior o hay un límite de peticiones.'),
        refactor=dict(
            story='Las funciones asíncronas cumplen, pero están hechas con then anidados, new Promise de más y var.',
            code=r'''var usuarios = [{ id: 1, nombre: "Ana" }, { id: 2, nombre: "Luis" }];

function esperar(ms) {
  return new Promise(function (resolve) {
    setTimeout(function () {
      resolve();
    }, ms);
  });
}

async function obtenerUsuario(id) {
  return new Promise(function (resolve, reject) {
    esperar(100).then(function () {
      var u = usuarios.find(function (x) {
        return x.id === id;
      });
      if (u) {
        resolve(u);
      } else {
        reject(new Error("Usuario no encontrado"));
      }
    });
  });
}

async function nombreDe(id) {
  return obtenerUsuario(id)
    .then(function (u) {
      return u.nombre;
    })
    .catch(function () {
      return "desconocido";
    });
}

async function nombresDeVarios(ids) {
  return Promise.all(ids.map(function (id) {
    return nombreDe(id);
  }));
}

async function principal() {
  console.log("Usuario 2:", await nombreDe(2));
  console.log("Usuario 9:", await nombreDe(9));
  console.log("Varios:", await nombresDeVarios([1, 2, 9]));
}

principal();
''',
            smells=[
                'Cadenas .then().catch() donde await con try/catch se lee de arriba abajo.',
                'new Promise envolviendo algo que ya es una promesa.',
                'Funciones anónimas con function y var.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin .then', r'\.then\(', 0, 0),
                ('Sin function anónima', r'function\s*\(', 0, 0),
                ('Usa try/catch', r'\btry\b', 1, 99),
            ],
            solution=r'''const usuarios = [{ id: 1, nombre: "Ana" }, { id: 2, nombre: "Luis" }];

function esperar(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function obtenerUsuario(id) {
  await esperar(100);
  const usuario = usuarios.find((u) => u.id === id);
  if (!usuario) throw new Error("Usuario no encontrado");
  return usuario;
}

async function nombreDe(id) {
  try {
    const usuario = await obtenerUsuario(id);
    return usuario.nombre;
  } catch (error) {
    return "desconocido";
  }
}

async function nombresDeVarios(ids) {
  return Promise.all(ids.map((id) => nombreDe(id)));
}

async function principal() {
  console.log("Usuario 2:", await nombreDe(2));
  console.log("Usuario 9:", await nombreDe(9));
  console.log("Varios:", await nombresDeVarios([1, 2, 9]));
}

principal();
'''),
        predict=dict(
            code=r'''console.log("A");
setTimeout(() => console.log("B"), 0);
Promise.resolve().then(() => console.log("C"));
(async () => {
  console.log("D");
  await null;
  console.log("E");
})();
console.log("F");
''',
            options=["A\nB\nC\nD\nE\nF", "A\nD\nF\nB\nC\nE", "A\nD\nF\nC\nE\nB", "A\nF\nD\nC\nE\nB"],
            correct=2,
            why="Primero corre todo el código síncrono (A, D, F). Después las microtareas de las promesas (C, E) y, al final, los temporizadores (B), aunque tengan 0 ms."),
        sabotage=dict(
            code=r'''const usuarios = [{ id: 1, nombre: "Ana" }, { id: 2, nombre: "Luis" }];

function esperar(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function obtenerUsuario(id) {
  const usuario = usuarios.find((u) => u.id === id);
  if (!usuario) throw new Error("Usuario no encontrado");
  return usuario;
}

async function nombreDe(id) {
  try {
    const usuario = await obtenerUsuario(id);
    return usuario.nombre;
  } catch (error) {
    return "desconocido";
  }
}

async function nombresDeVarios(ids) {
  const r = [];
  for (const id of ids) r.push(await nombreDe(id));
  return r;
}

async function principal() {
  console.log("Usuario 2:", await nombreDe(2));
  console.log("Usuario 9:", await nombreDe(9));
  console.log("Varios:", await nombresDeVarios([1, 2, 9]));
}

principal();
''',
            story="El directorio devuelve los usuarios sin esperar y, cuando son varios, los hace hacer fila uno por uno como en el banco. Tarda una eternidad.",
            bugs=2),
        hints=[
            "Una promesa representa un resultado futuro; `async/await` te deja esperarlo escribiendo código en orden, y varias promesas pueden esperarse juntas.",
            "Estrategia: `esperar` envuelve `setTimeout` en una promesa; `obtenerUsuario` espera y valida; `nombreDe` atrapa el error; `nombresDeVarios` lanza todas las consultas antes de esperar a ninguna.",
            "Para consultar todo a la vez: `Promise.all(ids.map(...))` espera el conjunto y conserva el orden; un `await` dentro de un `for` las haría una por una.",
        ]),
    "8.1": dict(
        piece=dict(layer='Lógica de negocio', name='Índices con Map y Set', why='Cuenta y deduplica con estructuras rápidas, como los índices de una base de datos.'),
        incident=dict(
            story='Soporte: el cruce de listas de invitados devuelve nombres repetidos en el resultado.',
            log="[ 2, 2, 3 ]\n[ 'a', 'a' ]",
            code=r'''function interseccion(a, b) {
  return a.filter((x) => b.includes(x));
}

console.log(interseccion([1, 2, 2, 3, 4], [2, 3, 3, 5]));
console.log(interseccion(["a", "a"], ["a"]));
''',
            options=[
                'includes solo funciona con números y en los textos compara por referencia.',
                'El filtro conserva cada elemento de a que esté en b, y a ya traía repetidos: nada elimina los duplicados, falta pasar por un Set.',
                'El orden de los parámetros está invertido: debería filtrarse b.',
                'filter modifica el arreglo original y por eso se acumulan elementos.',
            ],
            correct=1,
            why='filter solo decide qué elementos se quedan; no quita repetidos. Usa [...new Set(a)].filter(...) y, para búsquedas rápidas, un Set de b en vez de includes.'),
        decide=dict(
            kind='edge',
            q='En ciudadDe, un usuario tiene direccion.ciudad === "" (vacía). ¿Usas ?? o || para el valor por defecto?',
            code=r'''return usuario?.direccion?.ciudad ?? "Sin ciudad";
''',
            options=[
                '|| siempre: cualquier valor falso debe reemplazarse.',
                '?? solo reemplaza null y undefined; si la cadena vacía es un dato válido, se conserva. Usa || si en tu negocio vacío equivale a no informado.',
                '?? reemplaza también la cadena vacía, igual que ||.',
                'Ninguno: hay que comparar con === "" y lanzar un error.',
            ],
            correct=1,
            why='?? distingue ausencia (null o undefined) de valores falsos legítimos como 0 o "". La decisión depende de si el vacío cuenta como dato; elígela a propósito.'),
        refactor=dict(
            story='Las utilidades responden bien, pero ignoran ?? y ?. y llenan todo de if, else y var.',
            code=r'''function contarPalabras(t) {
  var m = new Map();
  var p = t.toLowerCase().split(" ");
  for (var i = 0; i < p.length; i++) {
    if (p[i] !== "") {
      if (m.has(p[i])) {
        m.set(p[i], m.get(p[i]) + 1);
      } else {
        m.set(p[i], 1);
      }
    }
  }
  return m;
}

function masRepetida(t) {
  var mejor = null;
  var max = 0;
  var c = contarPalabras(t);
  c.forEach(function (veces, palabra) {
    if (veces > max) {
      mejor = palabra;
      max = veces;
    }
  });
  return mejor;
}

function interseccion(a, b) {
  var r = [];
  for (var i = 0; i < a.length; i++) {
    if (b.indexOf(a[i]) !== -1 && r.indexOf(a[i]) === -1) {
      r.push(a[i]);
    }
  }
  return r;
}

function ciudadDe(u) {
  if (u && u.direccion && u.direccion.ciudad !== null && u.direccion.ciudad !== undefined) {
    return u.direccion.ciudad;
  } else {
    return "Sin ciudad";
  }
}

console.log(contarPalabras("hola mundo hola"));
console.log(masRepetida("a b b c"));
console.log(interseccion([1, 2, 2, 3, 4], [2, 3, 3, 5]));
console.log(ciudadDe({ direccion: { ciudad: "Quito" } }), "|", ciudadDe({}));
''',
            smells=[
                'ciudadDe comprueba a mano cada nivel con && y comparaciones.',
                'if/else para sumar al conteo en vez de usar ??.',
                'Duplicados quitados con indexOf en lugar de un Set.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('Usa ??', r'\?\?', 1, 99),
                ('Usa ?.', r'\?\.', 1, 99),
                ('Sin indexOf', r'indexOf', 0, 0),
            ],
            solution=r'''function contarPalabras(texto) {
  const conteo = new Map();
  for (const palabra of texto.toLowerCase().split(" ")) {
    if (palabra === "") continue;
    conteo.set(palabra, (conteo.get(palabra) ?? 0) + 1);
  }
  return conteo;
}

function masRepetida(texto) {
  let mejor = null;
  let max = 0;
  for (const [palabra, veces] of contarPalabras(texto)) {
    if (veces > max) {
      mejor = palabra;
      max = veces;
    }
  }
  return mejor;
}

function interseccion(a, b) {
  const enB = new Set(b);
  return [...new Set(a)].filter((x) => enB.has(x));
}

function ciudadDe(usuario) {
  return usuario?.direccion?.ciudad ?? "Sin ciudad";
}

console.log(contarPalabras("hola mundo hola"));
console.log(masRepetida("a b b c"));
console.log(interseccion([1, 2, 2, 3, 4], [2, 3, 3, 5]));
console.log(ciudadDe({ direccion: { ciudad: "Quito" } }), "|", ciudadDe({}));
'''),
        predict=dict(
            code=r'''const m = new Map([["a", 1]]);
m.set("b", 2).set("a", 3);
console.log(m.size, m.get("a"));
console.log([...new Set([1, "1", 1, 2])].length);
const o = { n: 0 };
console.log(o.n || 5, o.n ?? 5, o.x?.y);
''',
            options=["2 3\n3\n5 0 undefined", "3 3\n3\n5 0 undefined", "2 3\n2\n5 0 undefined", "2 3\n3\n0 0 undefined"],
            correct=0,
            why="`set` sobre una clave existente la reemplaza: el Map sigue con 2 entradas. En el Set, `1` y `\"1\"` son distintos. `||` trata el 0 como falso, `??` solo reacciona a `null` o `undefined`."),
        sabotage=dict(
            code=r'''function contarPalabras(texto) {
  const conteo = new Map();
  for (const palabra of texto.toLowerCase().split(" ")) {
    if (palabra === "") continue;
    conteo.set(palabra, (conteo.get(palabra) ?? 0) + 1);
  }
  return conteo;
}

function masRepetida(texto) {
  let mejor = null;
  let max = 0;
  for (const [palabra, veces] of contarPalabras(texto)) {
    if (veces >= max) {
      mejor = palabra;
      max = veces;
    }
  }
  return mejor;
}

function interseccion(a, b) {
  const enB = new Set(b);
  return [...new Set(a)].filter((x) => enB.has(x));
}

function ciudadDe(usuario) {
  return usuario?.direccion?.ciudad || "Sin ciudad";
}

console.log(contarPalabras("hola mundo hola"));
console.log(masRepetida("a b b c"));
console.log(interseccion([1, 2, 2, 3, 4], [2, 3, 3, 5]));
console.log(ciudadDe({ direccion: { ciudad: "Quito" } }), "|", ciudadDe({}));
''',
            story="El chat dice que la palabra del día es siempre la última que se dijo, y que una ciudad con nombre vacío no existe. Los vacíos protestan.",
            bugs=2),
        hints=[
            "`Map` asocia claves con valores y recuerda el orden en que las insertaste; `Set` guarda valores únicos y responde rápido si algo está dentro.",
            "Estrategia: `masRepetida` reutiliza `contarPalabras` y recorre el `Map` guardando la mejor hasta ahora; `interseccion` convierte `b` en un `Set` para consultar y quita los repetidos de `a`.",
            "Para el valor por defecto de la ciudad usa `??` (solo reemplaza `null` y `undefined`), no `||`, que también descartaría el texto vacío.",
        ]),
    "8.2": dict(
        piece=dict(layer='API/Rutas', name='Router de peticiones', why='Recibe método y ruta, decide qué hacer y responde con códigos de estado.'),
        incident=dict(
            story='Reporte: un POST sin cuerpo tumba todo el servidor con un TypeError en lugar de responder 400.',
            log='201\nmain.js:7\n      if (typeof cuerpo.nombre !== "string" || !(cuerpo.precio > 0)) {\n                        ^\n\nTypeError: Cannot read properties of undefined (reading \'nombre\')\n    at manejar (main.js:7:25)\n    at Object.<anonymous> (main.js:20:13)',
            code=r'''function crearServidor() {
  const productos = [{ id: 1, nombre: "Teclado", precio: 25 }];
  let siguienteId = 2;

  return function manejar({ metodo, ruta, cuerpo }) {
    if (metodo === "POST" && ruta === "/productos") {
      if (typeof cuerpo.nombre !== "string" || !(cuerpo.precio > 0)) {
        return { status: 400, body: { error: "Datos inválidos" } };
      }
      const nuevo = { id: siguienteId++, nombre: cuerpo.nombre, precio: cuerpo.precio };
      productos.push(nuevo);
      return { status: 201, body: nuevo };
    }
    return { status: 404, body: { error: "No encontrado" } };
  };
}

const api = crearServidor();
console.log(api({ metodo: "POST", ruta: "/productos", cuerpo: { nombre: "Monitor", precio: 150 } }).status);
console.log(api({ metodo: "POST", ruta: "/productos" }).status);
''',
            options=[
                'El operador typeof no funciona sobre propiedades de objetos y lanza el error.',
                'Faltan los paréntesis alrededor de la condición del if y el motor la interpreta mal.',
                'El servidor debería devolver 404 cuando el cuerpo no existe, no 400.',
                'Se lee cuerpo.nombre sin comprobar que cuerpo exista: en una petición sin cuerpo vale undefined y acceder a una propiedad suya lanza TypeError.',
            ],
            correct=3,
            why='Los datos que llegan de fuera pueden faltar. Usa encadenamiento opcional (cuerpo?.nombre) o valida primero que cuerpo exista, y responde 400 en lugar de dejar que el servidor se caiga.'),
        decide=dict(
            kind='tradeoff',
            q='Tu servidor guarda productos en un arreglo y busca con findIndex por id. Ahora serán 200 000 productos con consultas constantes. ¿Qué haces?',
            options=[
                'Dejar el arreglo: findIndex es rápido en cualquier tamaño.',
                'Ordenar el arreglo en cada petición para buscar más rápido.',
                'Cambiar a un Map indexado por id: búsqueda directa; con pocos productos el arreglo es más simple y suficiente.',
                'Guardar los productos como texto JSON y buscar con includes.',
            ],
            correct=2,
            why='findIndex recorre en el peor caso todo el arreglo. Un Map da acceso casi directo por id pero añade código. Con decenas de productos, la simplicidad del arreglo gana.'),
        refactor=dict(
            story='El servidor responde bien, pero repite el 404 en tres sitios, encadena else if y usa var.',
            code=r'''function crearServidor() {
  var productos = [
    { id: 1, nombre: "Teclado", precio: 25 },
    { id: 2, nombre: "Mouse", precio: 12 },
  ];
  var sig = 3;

  return function (req) {
    var metodo = req.metodo;
    var ruta = req.ruta;
    var cuerpo = req.cuerpo;
    if (metodo === "GET" && ruta === "/productos") {
      return { status: 200, body: productos };
    } else if (metodo === "GET" && /^\/productos\/\d+$/.test(ruta)) {
      var id = Number(ruta.split("/")[2]);
      var p = productos.find(function (x) {
        return x.id === id;
      });
      if (p) {
        return { status: 200, body: p };
      } else {
        return { status: 404, body: { error: "No encontrado" } };
      }
    } else if (metodo === "DELETE" && /^\/productos\/\d+$/.test(ruta)) {
      var id2 = Number(ruta.split("/")[2]);
      var pos = productos.findIndex(function (x) {
        return x.id === id2;
      });
      if (pos === -1) {
        return { status: 404, body: { error: "No encontrado" } };
      } else {
        return { status: 200, body: productos.splice(pos, 1)[0] };
      }
    } else if (metodo === "POST" && ruta === "/productos") {
      if (!cuerpo || typeof cuerpo.nombre !== "string" || cuerpo.nombre.trim() === "" || typeof cuerpo.precio !== "number" || !(cuerpo.precio > 0)) {
        return { status: 400, body: { error: "Datos inválidos" } };
      } else {
        var nuevo = { id: sig++, nombre: cuerpo.nombre, precio: cuerpo.precio };
        productos.push(nuevo);
        return { status: 201, body: nuevo };
      }
    } else {
      return { status: 404, body: { error: "No encontrado" } };
    }
  };
}

var api = crearServidor();
console.log(api({ metodo: "GET", ruta: "/productos/2" }));
console.log(api({ metodo: "POST", ruta: "/productos", cuerpo: { nombre: "Monitor", precio: 150 } }));
console.log(api({ metodo: "DELETE", ruta: "/productos/1" }).status);
console.log(api({ metodo: "POST", ruta: "/productos", cuerpo: { precio: 5 } }).status);
console.log(api({ metodo: "GET", ruta: "/productos" }).body.length, "productos");
''',
            smells=[
                'La respuesta 404 está copiada tres veces.',
                'Cadena larga de else if donde varias salidas tempranas bastan.',
                'var y nombres como sig, p, x.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('El 404 definido una sola vez', r'status:\s*404', 0, 1),
            ],
            solution=r'''function crearServidor() {
  const productos = [
    { id: 1, nombre: "Teclado", precio: 25 },
    { id: 2, nombre: "Mouse", precio: 12 },
  ];
  let siguienteId = 3;
  const noEncontrado = () => ({ status: 404, body: { error: "No encontrado" } });

  return function manejar({ metodo, ruta, cuerpo }) {
    if (metodo === "GET" && ruta === "/productos") {
      return { status: 200, body: productos };
    }

    const coincide = ruta.match(/^\/productos\/(\d+)$/);
    if (coincide && (metodo === "GET" || metodo === "DELETE")) {
      const id = Number(coincide[1]);
      const posicion = productos.findIndex((p) => p.id === id);
      if (posicion === -1) return noEncontrado();
      if (metodo === "GET") return { status: 200, body: productos[posicion] };
      const [eliminado] = productos.splice(posicion, 1);
      return { status: 200, body: eliminado };
    }

    if (metodo === "POST" && ruta === "/productos") {
      const nombreMalo = typeof cuerpo?.nombre !== "string" || cuerpo.nombre.trim() === "";
      const precioMalo = typeof cuerpo?.precio !== "number" || !(cuerpo.precio > 0);
      if (nombreMalo || precioMalo) {
        return { status: 400, body: { error: "Datos inválidos" } };
      }
      const nuevo = { id: siguienteId++, nombre: cuerpo.nombre, precio: cuerpo.precio };
      productos.push(nuevo);
      return { status: 201, body: nuevo };
    }
    return noEncontrado();
  };
}

const api = crearServidor();
console.log(api({ metodo: "GET", ruta: "/productos/2" }));
console.log(api({ metodo: "POST", ruta: "/productos", cuerpo: { nombre: "Monitor", precio: 150 } }));
console.log(api({ metodo: "DELETE", ruta: "/productos/1" }).status);
console.log(api({ metodo: "POST", ruta: "/productos", cuerpo: { precio: 5 } }).status);
console.log(api({ metodo: "GET", ruta: "/productos" }).body.length, "productos");
'''),
        predict=dict(
            code=r'''const rutas = { "/a": 1 };
function get(r) {
  return rutas[r] ?? "404";
}
console.log(get("/a"), get("/b"));
console.log(typeof Number("12"), Number(""), +"3px");
const cuerpo = { precio: -5 };
console.log(!(cuerpo.precio > 0), !(undefined > 0));
''',
            options=["1 404\nnumber NaN NaN\ntrue true", "1 404\nnumber 0 3\ntrue true", "1 404\nnumber 0 NaN\ntrue false", "1 404\nnumber 0 NaN\ntrue true"],
            correct=3,
            why="`Number(\"\")` da 0, pero `+\"3px\"` da `NaN`. Comparar `undefined > 0` es `false`, así que `!(...)` es `true`: validar con `!(precio > 0)` rechaza también los datos que faltan."),
        sabotage=dict(
            code=r'''function crearServidor() {
  const productos = [
    { id: 1, nombre: "Teclado", precio: 25 },
    { id: 2, nombre: "Mouse", precio: 12 },
  ];
  let siguienteId = 3;
  const noEncontrado = () => ({ status: 404, body: { error: "No encontrado" } });

  return function manejar({ metodo, ruta, cuerpo }) {
    if (metodo === "GET" && ruta === "/productos") {
      return { status: 200, body: productos };
    }

    const coincide = ruta.match(/^\/productos\/(\d+)$/);
    if (coincide && (metodo === "GET" || metodo === "DELETE")) {
      const id = Number(coincide[1]);
      const posicion = productos.findIndex((p) => p.id === id);
      if (posicion === -1) return noEncontrado();
      if (metodo === "GET") return { status: 200, body: productos[posicion] };
      const [eliminado] = productos.splice(posicion, 1);
      return { status: 200, body: eliminado };
    }

    if (metodo === "POST" && ruta === "/productos") {
      const nombreMalo = typeof cuerpo?.nombre !== "string";
      const precioMalo = typeof cuerpo?.precio !== "number" || !(cuerpo.precio > 0);
      if (nombreMalo || precioMalo) {
        return { status: 400, body: { error: "Datos inválidos" } };
      }
      const nuevo = { id: productos.length + 1, nombre: cuerpo.nombre, precio: cuerpo.precio };
      productos.push(nuevo);
      return { status: 201, body: nuevo };
    }
    return noEncontrado();
  };
}

const api = crearServidor();
console.log(api({ metodo: "GET", ruta: "/productos/2" }));
console.log(api({ metodo: "POST", ruta: "/productos", cuerpo: { nombre: "Monitor", precio: 150 } }));
console.log(api({ metodo: "DELETE", ruta: "/productos/1" }).status);
console.log(api({ metodo: "POST", ruta: "/productos", cuerpo: { precio: 5 } }).status);
console.log(api({ metodo: "GET", ruta: "/productos" }).body.length, "productos");
''',
            story="Tras borrar un producto, el siguiente en llegar hereda su id y pisa una venta ajena, y ya se aceptan productos llamados «   ». Caos en el almacén.",
            bugs=2),
        hints=[
            "Un servidor es una función que mira el método y la ruta de cada petición y decide qué responder; sus datos viven dentro de la función que lo crea.",
            "Estrategia: primero la ruta de la lista, luego las rutas con id (GET y DELETE comparten la búsqueda), luego el POST con sus validaciones, y al final el 404 para todo lo demás.",
            "Para que `/productos/2/extra` no cuente como `/productos/2`, compara la ruta completa con una expresión regular como `/^\\/productos\\/(\\d+)$/`.",
        ]),
    "8.3": dict(
        piece=dict(layer='API/Rutas', name='Gestor de tareas', why='Junta entrada, reglas y datos en una clase con menú: el backend completo funcionando.'),
        incident=dict(
            story='Soporte: al intentar eliminar la tarea número 0, desaparece la última tarea de la lista y nadie la borró.',
            log="Eliminar la 0: true\n[ 'Comprar pan', 'Estudiar JavaScript' ]",
            code=r'''class GestorTareas {
  #tareas = [];

  agregar(titulo) {
    this.#tareas.push({ titulo, hecha: false });
  }

  eliminar(numero) {
    if (numero > this.#tareas.length) return false;
    this.#tareas.splice(numero - 1, 1);
    return true;
  }

  listar() {
    return this.#tareas.map((t) => t.titulo);
  }
}

const gestor = new GestorTareas();
gestor.agregar("Comprar pan");
gestor.agregar("Estudiar JavaScript");
gestor.agregar("Tirar la basura");
console.log("Eliminar la 0:", gestor.eliminar(0));
console.log(gestor.listar());
''',
            options=[
                'splice no acepta posiciones y debería usarse filter.',
                'listar debería devolver el arreglo interno tal cual para ver los cambios.',
                'El método solo se protege contra números demasiado grandes: con 0 la posición pasa a ser -1, y splice interpreta los índices negativos como contados desde el final.',
                'El arreglo privado #tareas no se puede modificar desde un método.',
            ],
            correct=2,
            why='Valida los dos extremos: Number.isInteger(numero) && numero >= 1 && numero <= this.#tareas.length. splice(-1, 1) borra el último elemento, no falla.'),
        decide=dict(
            kind='edge',
            q='El usuario marca como completada una tarea que ya estaba completada. ¿Qué hace completar(numero)?',
            options=[
                'Alternar: si estaba hecha la deja pendiente.',
                'Lanzar un error, porque la acción no tiene sentido.',
                'Dejarla hecha y devolver true: la operación es idempotente y repetirla (un reintento o doble clic) no cambia el resultado.',
                'Duplicar la tarea para registrar el segundo intento.',
            ],
            correct=2,
            why='Una operación idempotente tolera reintentos sin sorpresas. Alternar solo tiene sentido si ofreces un botón explícito de marcar o desmarcar.'),
        refactor=dict(
            story='El gestor funciona, pero el menú es una escalera de if/else y la clase recorre con bucles de var.',
            code=r'''class GestorTareas {
  #t = [];

  agregar(x) {
    this.#t.push({ titulo: x, hecha: false });
    return this.#t.length;
  }

  completar(n) {
    if (Number.isInteger(n) && n >= 1 && n <= this.#t.length) {
      this.#t[n - 1].hecha = true;
      return true;
    } else {
      return false;
    }
  }

  eliminar(n) {
    if (Number.isInteger(n) && n >= 1 && n <= this.#t.length) {
      this.#t.splice(n - 1, 1);
      return true;
    } else {
      return false;
    }
  }

  pendientes() {
    var c = 0;
    for (var i = 0; i < this.#t.length; i++) {
      if (!this.#t[i].hecha) c++;
    }
    return c;
  }

  listar() {
    var r = [];
    for (var i = 0; i < this.#t.length; i++) {
      if (this.#t[i].hecha) {
        r.push("[x] " + this.#t[i].titulo);
      } else {
        r.push("[ ] " + this.#t[i].titulo);
      }
    }
    return r;
  }
}

var gestor = new GestorTareas();
var activo = true;

while (activo) {
  var opcion = prompt("1) Agregar 2) Listar 3) Completar 4) Eliminar 0) Salir: ");
  if (opcion === "1") {
    gestor.agregar(prompt("Título: "));
  } else if (opcion === "2") {
    var l = gestor.listar();
    for (var i = 0; i < l.length; i++) {
      console.log((i + 1) + ". " + l[i]);
    }
    console.log("Pendientes: " + gestor.pendientes());
  } else if (opcion === "3") {
    if (!gestor.completar(Number(prompt("Número: ")))) console.log("No existe esa tarea");
  } else if (opcion === "4") {
    if (!gestor.eliminar(Number(prompt("Número: ")))) console.log("No existe esa tarea");
  } else if (opcion === "0" || opcion === null) {
    activo = false;
  } else {
    console.log("Opción no válida");
  }
}
console.log("¡Hasta pronto!");
''',
            smells=[
                'Un else if por opción del menú en lugar de un switch.',
                'Bucles con var y else para marcar [x] o [ ].',
                'Nombres como #t, n, c y r.',
            ],
            rules=[
                ('Sin var', r'\bvar\b', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('Menú con switch', r'\bswitch\b', 1, 99),
            ],
            solution=r'''class GestorTareas {
  #tareas = [];

  agregar(titulo) {
    this.#tareas.push({ titulo, hecha: false });
    return this.#tareas.length;
  }

  completar(numero) {
    const tarea = this.#tareas[numero - 1];
    if (!tarea) return false;
    tarea.hecha = true;
    return true;
  }

  eliminar(numero) {
    if (!Number.isInteger(numero) || numero < 1 || numero > this.#tareas.length) return false;
    this.#tareas.splice(numero - 1, 1);
    return true;
  }

  pendientes() {
    return this.#tareas.filter((t) => !t.hecha).length;
  }

  listar() {
    return this.#tareas.map((t) => `${t.hecha ? "[x]" : "[ ]"} ${t.titulo}`);
  }
}

const gestor = new GestorTareas();
let activo = true;

while (activo) {
  const opcion = prompt("1) Agregar 2) Listar 3) Completar 4) Eliminar 0) Salir: ");
  switch (opcion) {
    case "1":
      gestor.agregar(prompt("Título: "));
      break;
    case "2":
      gestor.listar().forEach((linea, i) => console.log(`${i + 1}. ${linea}`));
      console.log(`Pendientes: ${gestor.pendientes()}`);
      break;
    case "3":
      if (!gestor.completar(Number(prompt("Número: ")))) console.log("No existe esa tarea");
      break;
    case "4":
      if (!gestor.eliminar(Number(prompt("Número: ")))) console.log("No existe esa tarea");
      break;
    case "0":
    case null:
      activo = false;
      break;
    default:
      console.log("Opción no válida");
  }
}
console.log("¡Hasta pronto!");
'''),
        predict=dict(
            code=r'''const tareas = [];
tareas.push({ t: "a", ok: false });
tareas.push({ t: "b", ok: true });
const pend = tareas.filter((x) => !x.ok).length;
const ls = tareas.map((x, i) => `${i + 1}. ${x.ok ? "[x]" : "[ ]"} ${x.t}`);
console.log(ls.join("\n"));
console.log("Pendientes:", pend);
console.log(tareas[2]?.t ?? "no existe");
''',
            options=["1. [x] a\n2. [ ] b\nPendientes: 1\nno existe", "1. [ ] a\n2. [x] b\nPendientes: 1\nno existe", "1. [ ] a\n2. [x] b\nPendientes: 2\nno existe", "1. [ ] a\n2. [x] b\nPendientes: 1\nundefined"],
            correct=1,
            why="`filter` con `!x.ok` cuenta las tareas sin completar (solo `a`). Y `tareas[2]?.t` no explota aunque el índice no exista: el `?.` da `undefined` y `??` pone el texto alternativo."),
        sabotage=dict(
            code=r'''class GestorTareas {
  #tareas = [];

  agregar(titulo) {
    this.#tareas.push({ titulo, hecha: false });
    return this.#tareas.length;
  }

  completar(numero) {
    const tarea = this.#tareas[numero - 1];
    if (!tarea) return false;
    tarea.hecha = true;
    return true;
  }

  eliminar(numero) {
    if (!Number.isInteger(numero) || numero < 1) return false;
    this.#tareas.splice(numero, 1);
    return true;
  }

  pendientes() {
    return this.#tareas.filter((t) => !t.hecha).length;
  }

  listar() {
    return this.#tareas.map((t) => `${t.hecha ? "[x]" : "[ ]"} ${t.titulo}`);
  }
}

const gestor = new GestorTareas();
let activo = true;

while (activo) {
  const opcion = prompt("1) Agregar 2) Listar 3) Completar 4) Eliminar 0) Salir: ");
  switch (opcion) {
    case "1":
      gestor.agregar(prompt("Título: "));
      break;
    case "2":
      gestor.listar().forEach((linea, i) => console.log(`${i + 1}. ${linea}`));
      console.log(`Pendientes: ${gestor.pendientes()}`);
      break;
    case "3":
      if (!gestor.completar(Number(prompt("Número: ")))) console.log("No existe esa tarea");
      break;
    case "4":
      if (!gestor.eliminar(Number(prompt("Número: ")))) console.log("No existe esa tarea");
      break;
    case "0":
    case null:
      activo = false;
      break;
    default:
      console.log("Opción no válida");
  }
}
console.log("¡Hasta pronto!");
''',
            story="La papelera del gestor borra la tarea equivocada y acepta eliminar la tarea 99 con una sonrisa. Tus tareas desaparecen como calcetines en la lavadora.",
            bugs=2),
        hints=[
            "La clase guarda los datos y sus reglas; el menú solo conversa con la persona: lee una opción, llama a la clase e imprime.",
            "Estrategia: `eliminar` valida el número antes de tocar la lista; el menú es un `while` con un `switch` sobre la opción, y `null` también hace salir.",
            "Los números del menú empiezan en 1 pero los índices del arreglo en 0: `splice(numero - 1, 1)` quita una tarea, y solo después de validar que existe.",
        ]),
}
