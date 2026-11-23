# -*- coding: utf-8 -*-
# Variedad por lección: predice la salida, caza el bug (solución saboteada) y 3 pistas progresivas.
# Verificar con: python tools/verificar_extras.py csharp

PROJECT = dict(
    name="Backend .NET de una tienda",
    goal="De cero a un backend real en .NET con capas propias: recibe datos, aplica reglas, modela el dominio, valida, atiende en paralelo y responde como una API.",
    layers=['Entrada/Salida', 'Lógica de negocio', 'Colecciones y consultas', 'Modelo de dominio', 'Validación y errores', 'Servicios asíncronos', 'API/Endpoints'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Entrada/Salida', name='Credencial del agente', why='Conversa con la consola: recibe lo que escribe el usuario y le devuelve un resumen ordenado.'),
        incident=dict(
            story='Soporte: el registro de agentes se cae con un error raro cuando alguien cierra la consola sin escribir su nombre.',
            log='Hola, \nUnhandled exception. System.NullReferenceException: Object reference not set to an instance of an object.\n   at Program.<Main>$(String[] args) in main.cs:line 3',
            code=r'''string nombre = Console.ReadLine();
Console.WriteLine("Hola, " + nombre);
Console.WriteLine("Letras en tu nombre: " + nombre.Length);
''',
            options=[
                'Console.WriteLine no admite texto que mezcle letras y números en la misma línea.',
                'La variable nombre debería ser de tipo char, porque Length solo funciona con caracteres.',
                'ReadLine devuelve null cuando no hay más entrada, y el programa usa nombre.Length sin comprobarlo. Basta con leer con Console.ReadLine() ?? "" para tener siempre un texto.',
                'Length es un método y falta escribir los paréntesis: nombre.Length().',
            ],
            correct=2,
            why='Sin entrada, ReadLine() devuelve null y pedirle la longitud a null lanza NullReferenceException. Lee con Console.ReadLine() ?? "" y el peor caso es un nombre vacío en vez de un programa caído.'),
        decide=dict(
            kind='edge',
            q='El agente escribe su nombre con espacios sobrantes: "   Ana  ". Antes de saludar, ¿qué haces?',
            options=[
                'Nada: lo que la persona escribe es sagrado y se imprime tal cual.',
                'Aplicas Trim() al leerlo: así el saludo y el conteo de letras reflejan el nombre real.',
                'Rechazas todo nombre que tenga algún espacio, incluso entre dos palabras.',
                'Conviertes el nombre a mayúsculas para que no se note el problema.',
            ],
            correct=1,
            why='Trim() quita los espacios de los extremos sin tocar los del medio, así "Ana María" sigue intacto. Cambiaría a validar y pedir de nuevo si el nombre quedara vacío después de recortarlo.'),
        refactor=dict(
            story='La credencial funciona, pero está armada con variables de una letra y pedazos de texto pegados uno por uno.',
            code=r'''string a = Console.ReadLine() ?? "";
string b = Console.ReadLine() ?? "";
string x = "Hola, ";
x = x + a;
Console.WriteLine(x);
string y = "Meta: ";
y = y + b;
Console.WriteLine(y);
Console.WriteLine(a + " -> " + b);
int n = a.Length;
string z = "Letras en tu nombre: ";
Console.WriteLine(z + n);
''',
            smells=[
                'Las variables a, b, x, y, z y n no dicen qué guardan.',
                'Los textos se arman pegando pedazos y reasignando la misma variable.',
                'Hay variables intermedias que se usan una sola vez.',
            ],
            rules=[
                ('Sin nombres de una letra', r"\b(?:string|int)\s+[a-z]\b", 0, 0),
                ('Sin reasignar texto (x = x + ...)', r"\b(\w+)\s*=\s*\1\s*\+", 0, 0),
                ('A lo sumo 6 líneas con código', r"(?m)^[ \t]*\S", 0, 6),
            ],
            solution=r'''string nombre = Console.ReadLine() ?? "";
string meta = Console.ReadLine() ?? "";
Console.WriteLine($"Hola, {nombre}");
Console.WriteLine($"Meta: {meta}");
Console.WriteLine($"{nombre} -> {meta}");
Console.WriteLine($"Letras en tu nombre: {nombre.Length}");
'''),
        predict=dict(
            code=r'''Console.WriteLine("Hola\nMundo");
Console.Write("A");
Console.Write("B");
Console.WriteLine();
Console.WriteLine(@"C:\temp");
Console.WriteLine("C:\\temp");
''',
            options=["Hola\\nMundo\nAB\nC:\\temp\nC:\\temp", "Hola\nMundo\nAB\nC:\\temp\nC:\\temp", "Hola\nMundo\nA\nB\nC:\\temp\nC:\\temp", "Hola\nMundo\nAB\nC:\\temp\nC:\\\\temp"],
            correct=1,
            why="`\\n` dentro de un texto normal es un salto de línea, y `\\\\` es una sola barra. Con `@` (texto literal) las barras se imprimen tal cual, así que ambas rutas salen igual."),
        sabotage=dict(
            code=r'''string nombre = Console.ReadLine() ?? "";
string meta = Console.ReadLine() ?? "";
Console.WriteLine("Hola, " + nombre);
Console.WriteLine($"Meta: {meta}");
Console.WriteLine(meta + " -> " + nombre);
Console.WriteLine("Letras en tu nombre: " + meta.Length);
''',
            story="Dos agentes intercambiaron sus credenciales en la fila del cuartel: ahora la meta aparece donde va el nombre y las letras se cuentan sobre la meta.",
            bugs=2),
        hints=[
            "`Console.ReadLine()` devuelve lo que la persona escribe como texto (`string?`); con `?? \"\"` evitas el `null`. Lee primero el nombre y luego la meta.",
            "Guarda cada lectura en su propia variable. Luego imprime cuatro líneas: dos con interpolación, una que une las dos variables con ` -> ` en medio y una con la longitud del nombre.",
            "Un texto sabe su cantidad de caracteres: `nombre.Length`.",
        ]),
    "1.2": dict(
        piece=dict(layer='Lógica de negocio', name='Cálculo de precios', why='Aplica el IVA con tipos de dato correctos para que el total de una compra sea exacto.'),
        incident=dict(
            story='Soporte: la tienda cobra el IVA en cero a todos los clientes y el total siempre sale igual al subtotal.',
            log='Subtotal: 60.00\nIVA: 0.00\nTotal: 60.00',
            code=r'''decimal precio = 20m;
int unidades = 3;
decimal subtotal = precio * unidades;
decimal iva = subtotal * (15 / 100);
decimal total = subtotal + iva;
Console.WriteLine($"Subtotal: {subtotal:F2}");
Console.WriteLine($"IVA: {iva:F2}");
Console.WriteLine($"Total: {total:F2}");
''',
            options=[
                'decimal no puede multiplicarse por un entero, así que el resultado se anula.',
                '15 / 100 es una división entre dos enteros y da 0 (se descarta la parte decimal) antes de multiplicar. Hay que escribir 0.15m o 15m / 100m.',
                'El formato F2 redondea siempre hacia abajo y por eso el IVA aparece en cero.',
                'subtotal debería ser int, porque un decimal pierde precisión al multiplicarlo.',
            ],
            correct=1,
            why='Entre dos enteros, / es división entera: 15 / 100 vale 0 y todo lo que multiplique se vuelve 0, sin avisar. Usa un literal decimal: const decimal Iva = 0.15m;.'),
        decide=dict(
            kind='tradeoff',
            q='Vas a guardar precios de una tienda y hacer sumas y descuentos con ellos. ¿Qué tipo usas?',
            options=[
                'double: es el tipo por defecto y es más rápido.',
                'float, para ahorrar memoria en el catálogo.',
                'int con los precios en dólares enteros, ignorando los centavos.',
                'decimal: es exacto para dinero (base 10), a cambio de ser algo más lento que double.',
            ],
            correct=3,
            why='double representa 0.1 de forma aproximada y los errores se acumulan en dinero; decimal evita eso. Cambiaría a double si hicieras cálculos científicos o gráficos donde importa más la velocidad que el último decimal.'),
        refactor=dict(
            story='La caja cobra bien, pero repite la fórmula del subtotal, mete el 0.15 a mano dos veces y usa variables de una letra.',
            code=r'''decimal p = decimal.Parse(Console.ReadLine() ?? "0");
int u = int.Parse(Console.ReadLine() ?? "1");
decimal s = p * u;
decimal i = p * u * 0.15m;
decimal t = p * u + p * u * 0.15m;
Console.WriteLine("Subtotal: " + s.ToString("F2"));
Console.WriteLine("IVA: " + i.ToString("F2"));
Console.WriteLine("Total: " + t.ToString("F2"));
Console.WriteLine("Cada unidad cuesta: " + (t / u).ToString("F2"));
''',
            smells=[
                'El 0.15 aparece escrito dos veces como número suelto.',
                'El subtotal p * u se calcula varias veces en vez de reutilizarse.',
                'Los nombres p, u, s, i y t no se entienden.',
            ],
            rules=[
                ('El 0.15m se escribe una sola vez', r"0\.15m", 0, 1),
                ('Sin nombres de una letra', r"\b(?:decimal|int)\s+[a-z]\b", 0, 0),
                ('Usa una constante (const)', r"\bconst\b", 1, 3),
            ],
            solution=r'''const decimal Iva = 0.15m;

decimal precio = decimal.Parse(Console.ReadLine() ?? "0");
int unidades = int.Parse(Console.ReadLine() ?? "1");

decimal subtotal = precio * unidades;
decimal iva = subtotal * Iva;
decimal total = subtotal + iva;

Console.WriteLine($"Subtotal: {subtotal:F2}");
Console.WriteLine($"IVA: {iva:F2}");
Console.WriteLine($"Total: {total:F2}");
Console.WriteLine($"Cada unidad cuesta: {total / unidades:F2}");
'''),
        predict=dict(
            code=r'''Console.WriteLine(0.1 + 0.2 == 0.3);
Console.WriteLine(0.1m + 0.2m == 0.3m);
Console.WriteLine(7 / 2);
Console.WriteLine(7 / 2.0);
Console.WriteLine(7 % 2);
''',
            options=["True\nTrue\n3.5\n3.5\n1", "False\nTrue\n3.5\n3.5\n1", "True\nFalse\n3\n3.5\n1", "False\nTrue\n3\n3.5\n1"],
            correct=3,
            why="`double` no representa 0.1 y 0.2 con exactitud, y por eso la suma no es 0.3; `decimal` sí. Entre dos enteros, `/` da la parte entera (3); con un `double` da 3.5."),
        sabotage=dict(
            code=r'''const decimal Iva = 0.15m;

decimal precio = decimal.Parse(Console.ReadLine() ?? "0");
int unidades = int.Parse(Console.ReadLine() ?? "1");

decimal subtotal = precio * unidades;
decimal iva = subtotal + Iva;
decimal total = subtotal + iva;

Console.WriteLine($"Subtotal: {subtotal:F2}");
Console.WriteLine($"IVA: {iva:F2}");
Console.WriteLine($"Total: {total:F2}");
Console.WriteLine($"Cada unidad cuesta: {total * unidades:F2}");
''',
            story="El tendero tenía prisa: sumó el IVA en lugar de multiplicarlo y multiplicó donde debía repartir. Los clientes ya no saben qué cuesta cada gadget.",
            bugs=2),
        hints=[
            "Lee el precio y las unidades con `ReadLine` y conviértelos: `decimal.Parse` para el precio e `int.Parse` para las unidades. Para dinero usa `decimal`.",
            "Calcula en orden: subtotal (precio × unidades), IVA (subtotal × la constante) y total (subtotal + IVA). La última línea reparte el total entre las unidades.",
            "Para imprimir con dos decimales: `{valor:F2}` dentro de un texto con `$`.",
        ]),
    "1.3": dict(
        piece=dict(layer='Entrada/Salida', name='Conversor de unidades', why='Convierte el texto que llega en números y devuelve el resultado en otras unidades.'),
        incident=dict(
            story='Soporte: el conversor dice que el agua hierve a 132 grados Fahrenheit. La cocina está preocupada.',
            log='100.00 °C = 132.00 °F = 373.15 K',
            code=r'''double celsius = 100;
double fahrenheit = celsius * (9 / 5) + 32;
double kelvin = celsius + 273.15;
Console.WriteLine($"{celsius:F2} °C = {fahrenheit:F2} °F = {kelvin:F2} K");
''',
            options=[
                'La fórmula de Fahrenheit está al revés: se debe restar 32, no sumarlo.',
                'double no puede guardar el valor 100 sin perder precisión.',
                'El formato F2 cambia el valor de la variable fahrenheit al imprimirla.',
                'La división 9 / 5 se hace entre enteros y vale 1, así que el factor de conversión se pierde. Basta con 9.0 / 5 o con multiplicar primero: celsius * 9 / 5.',
            ],
            correct=3,
            why='Con dos enteros, 9 / 5 vale 1 y la fórmula se vuelve celsius + 32 (132). Escribe celsius * 9 / 5 + 32: al multiplicar primero, el double arrastra todo el cálculo a decimales.'),
        decide=dict(
            kind='edge',
            q='El programa lee los grados con double.Parse(...) y la persona escribe "hace calor". ¿Cómo lo manejas?',
            options=[
                'Usas double.TryParse y, si falla, muestras un mensaje y pides el dato de nuevo.',
                'Dejas double.Parse tal cual: si se cae, la persona aprende a escribir bien.',
                'Conviertes el texto a 0 con un try/catch vacío y sigues como si nada.',
                'Cambias el tipo de la variable a string para que acepte cualquier cosa.',
            ],
            correct=0,
            why='TryParse trata la entrada inválida como algo normal (devuelve false) en lugar de una excepción. Cambiaría a Parse con excepción si el dato viniera de un archivo interno que nunca debería estar mal: ahí un fallo sí es un bug.'),
        refactor=dict(
            story='El conversor funciona, pero tiene tres variables de texto de una letra y usa ToString en vez de interpolación.',
            code=r'''double c = double.Parse(Console.ReadLine() ?? "0");
double f = c * 9 / 5 + 32;
double k = c + 273.15;
string s1 = c.ToString("F2");
string s2 = f.ToString("F2");
string s3 = k.ToString("F2");
Console.WriteLine(s1 + " °C = " + s2 + " °F = " + s3 + " K");
''',
            smells=[
                'Los nombres c, f, k y s1, s2, s3 no dicen nada.',
                'Se crean tres textos intermedios solo para pegarlos después.',
                'Se mezclan ToString y concatenación en lugar de una interpolación.',
            ],
            rules=[
                ('Sin nombres de una letra', r"\b(?:double|string)\s+[a-z]\b", 0, 0),
                ('Sin ToString(...)', r"\.ToString\(", 0, 0),
                ('A lo sumo 4 líneas con código', r"(?m)^[ \t]*\S", 0, 4),
            ],
            solution=r'''double celsius = double.Parse(Console.ReadLine() ?? "0");
double fahrenheit = celsius * 9 / 5 + 32;
double kelvin = celsius + 273.15;
Console.WriteLine($"{celsius:F2} °C = {fahrenheit:F2} °F = {kelvin:F2} K");
'''),
        predict=dict(
            code=r'''string a = Console.ReadLine() ?? "";
string b = Console.ReadLine() ?? "";
Console.WriteLine(a + b);
Console.WriteLine(int.Parse(a) + int.Parse(b));
Console.WriteLine(a + b == "205");
''',
            stdin="20\n5\n",
            options=["25\n25\nFalse", "205\n205\nTrue", "205\n25\nTrue", "25\n205\nTrue"],
            correct=2,
            why="`ReadLine()` siempre devuelve texto, así que `+` pega \"20\" y \"5\" y da \"205\". Para sumar de verdad hay que convertir antes con `int.Parse`."),
        sabotage=dict(
            code=r'''double celsius = double.Parse(Console.ReadLine() ?? "0");
double fahrenheit = celsius * 5 / 9 + 32;
double kelvin = celsius + 273;
Console.WriteLine($"{celsius:F2} °C = {fahrenheit:F2} °F = {kelvin:F2} K");
''',
            story="El meteorólogo invirtió la fracción de la fórmula y redondeó el Kelvin a la baja. Ahora el helado se derrite a -18 grados.",
            bugs=2),
        hints=[
            "Convierte el texto leído a `double` antes de calcular; así acepta decimales y números negativos.",
            "Calcula Fahrenheit y Kelvin en variables separadas con las fórmulas del enunciado y arma una sola línea con interpolación.",
            "Cada número con dos decimales: `{fahrenheit:F2}`; el símbolo `°` es un carácter más del texto.",
        ]),
    "2.1": dict(
        piece=dict(layer='Lógica de negocio', name='Reglas de calendario', why='Decide con condicionales qué fechas son válidas, como hará el sistema al agendar entregas.'),
        incident=dict(
            story='Soporte: el calendario dice que febrero de 1900 tuvo 29 días y los contratos de ese año salieron con un día de más.',
            log='Febrero de 1900: 29 días\nFebrero de 2000: 29 días\nFebrero de 2024: 29 días',
            code=r'''foreach (int anio in new[] { 1900, 2000, 2024 })
{
    Console.WriteLine($"Febrero de {anio}: {Utilidades.DiasDelMes(2, anio)} días");
}

public static class Utilidades
{
    public static bool EsBisiesto(int anio)
    {
        return anio % 4 == 0;
    }

    public static int DiasDelMes(int mes, int anio)
    {
        if (mes == 2) return EsBisiesto(anio) ? 29 : 28;
        return mes is 4 or 6 or 9 or 11 ? 30 : 31;
    }
}
''',
            options=[
                'Un año es bisiesto cuando es divisible entre 4, salvo los divisibles entre 100 que no lo sean entre 400. La regla actual olvida esa excepción, así que 1900 sale bisiesto. Se corrige con (anio % 4 == 0 && anio % 100 != 0) || anio % 400 == 0.',
                'DiasDelMes debería usar un switch en vez de if, porque con if los años se confunden.',
                'El operador % no funciona con años de cuatro cifras.',
                'El orden de los años en el foreach altera el resultado de DiasDelMes.',
            ],
            correct=0,
            why='La regla incompleta acierta en casi todos los años (por eso nadie lo notó) y falla en los de siglo. Añade la excepción de 100 y de 400 en EsBisiesto, y agrega 1900 y 2000 a tus pruebas.'),
        decide=dict(
            kind='tradeoff',
            q='DiasDelMes(mes, anio) recibe un mes 13 o 0. ¿Qué haces?',
            code=r'''public static int DiasDelMes(int mes, int anio)
{
    // ¿y si mes no está entre 1 y 12?
}
''',
            options=[
                'Devolver 31 por defecto: es el valor más común.',
                'Devolver 0 en silencio: quien llama ya se dará cuenta.',
                'Lanzar ArgumentOutOfRangeException: un mes inválido es un error de quien llama y es mejor que falle ahí y no más adelante.',
                'Normalizar el mes con mes % 12 y seguir calculando.',
            ],
            correct=2,
            why='Una respuesta inventada (31 o 0) se cuela en otros cálculos y es mucho más difícil de rastrear. Cambiaría a devolver 0 o un valor centinela solo si el contrato del método lo documentara y quien llama lo comprobara siempre.'),
        refactor=dict(
            story='El calendario funciona, pero está lleno de else anidados y de un if por cada mes del año.',
            code=r'''foreach (int a in new[] { 1900, 2000, 2024 })
{
    Console.WriteLine("Febrero de " + a + ": " + Utilidades.DiasDelMes(2, a) + " días");
}

public static class Utilidades
{
    public static bool EsBisiesto(int anio)
    {
        if (anio % 400 == 0)
        {
            return true;
        }
        else
        {
            if (anio % 100 == 0)
            {
                return false;
            }
            else
            {
                if (anio % 4 == 0)
                {
                    return true;
                }
                else
                {
                    return false;
                }
            }
        }
    }

    public static int DiasDelMes(int mes, int anio)
    {
        if (mes == 2)
        {
            if (EsBisiesto(anio)) { return 29; } else { return 28; }
        }
        else if (mes == 4) { return 30; }
        else if (mes == 6) { return 30; }
        else if (mes == 9) { return 30; }
        else if (mes == 11) { return 30; }
        else if (mes >= 1 && mes <= 12) { return 31; }
        else { return 0; }
    }
}
''',
            smells=[
                'EsBisiesto anida cuatro niveles de if/else para algo que cabe en una condición.',
                'DiasDelMes repite el mismo return 30 en cuatro ramas.',
                'Hay else después de cada return.',
            ],
            rules=[
                ('Sin else', r"\belse\b", 0, 0),
                ('Usa switch', r"\bswitch\b", 1, 3),
                ('A lo sumo 26 líneas con código', r"(?m)^[ \t]*\S", 0, 26),
            ],
            solution=r'''foreach (int anio in new[] { 1900, 2000, 2024 })
{
    Console.WriteLine($"Febrero de {anio}: {Utilidades.DiasDelMes(2, anio)} días");
}

public static class Utilidades
{
    public static bool EsBisiesto(int anio)
    {
        return (anio % 4 == 0 && anio % 100 != 0) || anio % 400 == 0;
    }

    public static int DiasDelMes(int mes, int anio)
    {
        return mes switch
        {
            2 => EsBisiesto(anio) ? 29 : 28,
            4 or 6 or 9 or 11 => 30,
            1 or 3 or 5 or 7 or 8 or 10 or 12 => 31,
            _ => 0,
        };
    }
}
'''),
        predict=dict(
            code=r'''int n = 15;
string r = n switch { < 10 => "bajo", < 20 => "medio", _ => "alto" };
Console.WriteLine(r);
bool b = n > 10 && n < 20 || n == 0;
Console.WriteLine(b);
int x = 5;
if (x > 3) Console.WriteLine("a");
else if (x > 1) Console.WriteLine("b");
Console.WriteLine("c");
''',
            options=["alto\nTrue\na\nc", "medio\nFalse\na\nc", "medio\nTrue\na\nb\nc", "medio\nTrue\na\nc"],
            correct=3,
            why="El `switch` evalúa los patrones de arriba abajo y se queda con el primero que cumple (15 < 20). En un `if / else if`, cuando entra una rama las demás se saltan; el `c` sale siempre."),
        sabotage=dict(
            code=r'''foreach (int anio in new[] { 1900, 2000, 2024 })
{
    Console.WriteLine($"Febrero de {anio}: {Utilidades.DiasDelMes(2, anio)} días");
}

public static class Utilidades
{
    public static bool EsBisiesto(int anio)
    {
        return anio % 4 == 0 && anio % 100 != 0;
    }

    public static int DiasDelMes(int mes, int anio)
    {
        return mes switch
        {
            2 => EsBisiesto(anio) ? 29 : 28,
            4 or 6 or 9 => 30,
            1 or 3 or 5 or 7 or 8 or 10 or 12 => 31,
            _ => 0,
        };
    }
}
''',
            story="El reino olvidó la regla de los siglos y expulsó a noviembre del grupo de los meses de 30 días. Los campesinos cobran un día de menos.",
            bugs=2),
        hints=[
            "Primero resuelve `EsBisiesto` (reglas de divisibilidad); `DiasDelMes` lo reutiliza solo para febrero.",
            "En `DiasDelMes` agrupa los meses por cantidad de días con un `switch`: uno para febrero, otro para los de 30, otro para los de 31 y un caso final para cualquier mes inválido.",
            "El `switch` de expresión permite agrupar valores con `or`: `4 or 6 or 9 or 11 => 30`.",
        ]),
    "2.2": dict(
        piece=dict(layer='Lógica de negocio', name='Bucle de procesamiento', why='Pasa por cada número y decide qué hacer con él: así trabaja un proceso nocturno.'),
        incident=dict(
            story='Soporte: el FizzBuzz de la entrevista imprime "Fizz" en el 15 y el contador de FizzBuzz marca siempre cero.',
            log='1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizz\nFizz: 5, Buzz: 2, FizzBuzz: 0',
            code=r'''int n = 15;
int fizz = 0, buzz = 0, ambos = 0;
for (int i = 1; i <= n; i++)
{
    if (i % 3 == 0)
    {
        Console.WriteLine("Fizz");
        fizz++;
    }
    else if (i % 5 == 0)
    {
        Console.WriteLine("Buzz");
        buzz++;
    }
    else if (i % 15 == 0)
    {
        Console.WriteLine("FizzBuzz");
        ambos++;
    }
    else
    {
        Console.WriteLine(i);
    }
}
Console.WriteLine($"Fizz: {fizz}, Buzz: {buzz}, FizzBuzz: {ambos}");
''',
            options=[
                'El bucle debería empezar en 0 y no en 1; por eso se pierde el último número.',
                'La variable ambos debe declararse en una línea aparte para que cuente bien.',
                'La condición más específica (i % 15) va después de las generales: en un if / else if, el 15 ya entró por i % 3 y nunca llega a su rama. Hay que evaluar primero i % 15.',
                'El operador % no sirve para comprobar divisibilidad con números mayores que 10.',
            ],
            correct=2,
            why='En una cadena if / else if gana la primera condición que se cumple. 15 es múltiplo de 3, así que entra ahí y la rama del 15 queda inalcanzable. Pon siempre primero la condición más específica.'),
        decide=dict(
            kind='edge',
            q='Tu FizzBuzz recibe n = 0 o un n negativo. ¿Qué es lo correcto?',
            options=[
                'Imprimir los números del 1 al valor absoluto de n.',
                'No imprimir ningún número y mostrar los contadores en cero: el bucle for (i = 1; i <= n) simplemente no entra.',
                'Lanzar una excepción, porque n debe ser siempre positivo.',
                'Convertir n a 1 para que al menos imprima algo.',
            ],
            correct=1,
            why='Un rango vacío es un resultado válido y el bucle lo maneja sin código extra. Cambiaría a rechazar la entrada (mensaje o excepción) si n viniera de una persona y quisieras avisarle del error en lugar de mostrar un resultado vacío.'),
        refactor=dict(
            story='El FizzBuzz funciona, pero recorre el rango cuatro veces para contar y tiene variables a, b y c.',
            code=r'''int n = int.Parse(Console.ReadLine() ?? "0");
for (int i = 1; i <= n; i++)
{
    if (i % 15 == 0) Console.WriteLine("FizzBuzz");
    else if (i % 3 == 0) Console.WriteLine("Fizz");
    else if (i % 5 == 0) Console.WriteLine("Buzz");
    else Console.WriteLine(i);
}
int a = 0;
for (int i = 1; i <= n; i++)
{
    if (i % 3 == 0 && i % 15 != 0) a++;
}
int b = 0;
for (int i = 1; i <= n; i++)
{
    if (i % 5 == 0 && i % 15 != 0) b++;
}
int c = 0;
for (int i = 1; i <= n; i++)
{
    if (i % 15 == 0) c++;
}
Console.WriteLine("Fizz: " + a + ", Buzz: " + b + ", FizzBuzz: " + c);
''',
            smells=[
                'Se recorre el mismo rango cuatro veces: una para imprimir y tres para contar.',
                'La regla de divisibilidad entre 15 está repetida en cada bucle.',
                'Los contadores a, b y c no dicen qué cuentan.',
            ],
            rules=[
                ('Un solo bucle for', r"\bfor\b", 1, 1),
                ('Sin contadores a, b, c', r"\bint\s+[abc]\b", 0, 0),
                ('Contadores con nombre (fizz, buzz, ambos)', r"\bfizz\b[^\n]*\bbuzz\b|\bbuzz\b[^\n]*\bambos\b", 1, 3),
            ],
            solution=r'''int n = int.Parse(Console.ReadLine() ?? "0");
int fizz = 0, buzz = 0, ambos = 0;

for (int i = 1; i <= n; i++)
{
    if (i % 15 == 0)
    {
        Console.WriteLine("FizzBuzz");
        ambos++;
    }
    else if (i % 3 == 0)
    {
        Console.WriteLine("Fizz");
        fizz++;
    }
    else if (i % 5 == 0)
    {
        Console.WriteLine("Buzz");
        buzz++;
    }
    else
    {
        Console.WriteLine(i);
    }
}
Console.WriteLine($"Fizz: {fizz}, Buzz: {buzz}, FizzBuzz: {ambos}");
'''),
        predict=dict(
            code=r'''int i = 0;
while (i < 3) { i++; }
Console.WriteLine(i);
int j = 10;
do { j++; } while (j < 5);
Console.WriteLine(j);
for (int k = 0; k < 10; k += 4) Console.Write(k + ",");
''',
            options=["3\n11\n0,4,8,", "3\n10\n0,4,8,", "3\n11\n0,4,8,12,", "4\n11\n0,4,8,"],
            correct=0,
            why="`do-while` ejecuta el cuerpo al menos una vez antes de mirar la condición: j pasa de 10 a 11. El `for` suma de 4 en 4 y para en cuanto k llega a 12."),
        sabotage=dict(
            code=r'''int n = int.Parse(Console.ReadLine() ?? "0");
int fizz = 0, buzz = 0, ambos = 0;

for (int i = 1; i < n; i++)
{
    if (i % 15 == 0)
    {
        Console.WriteLine("FizzBuzz");
        fizz++;
    }
    else if (i % 3 == 0)
    {
        Console.WriteLine("Fizz");
        fizz++;
    }
    else if (i % 5 == 0)
    {
        Console.WriteLine("Buzz");
        buzz++;
    }
    else
    {
        Console.WriteLine(i);
    }
}
Console.WriteLine($"Fizz: {fizz}, Buzz: {buzz}, FizzBuzz: {ambos}");
''',
            story="El juego se saltó el último número y el marcador anota los FizzBuzz como simples Fizz. Los jugadores exigen una revancha.",
            bugs=2),
        hints=[
            "Un bucle `for` recorre del 1 al `n`; dentro, decide qué imprimir con `if / else if / else`.",
            "Comprueba primero el caso de ambos (múltiplo de 15, o de 3 y de 5) y después los otros dos. Lleva tres contadores que subes al imprimir cada palabra y, al terminar el bucle, imprime el marcador.",
            "Si no revisas el caso de ambos primero, un 15 saldría como `Fizz`: `i % 15 == 0` va antes que los demás.",
        ]),
    "3.1": dict(
        piece=dict(layer='Colecciones y consultas', name='Estadísticas de notas', why='Recorre arreglos y listas para sacar mínimos, máximos y promedios, la base de los reportes.'),
        incident=dict(
            story='Soporte: después de calcular la mediana, la lista de notas que se muestra al estudiante aparece ordenada y ya nadie sabe cuál fue el orden en que entregó.',
            log='Mediana: 7.5\nNotas en orden de entrega: 2, 5, 10, 12',
            code=r'''int[] notas = { 10, 2, 12, 5 };
Console.WriteLine("Mediana: " + Estadisticas.Mediana(notas));
Console.WriteLine("Notas en orden de entrega: " + string.Join(", ", notas));

public static class Estadisticas
{
    public static double Mediana(int[] datos)
    {
        Array.Sort(datos);
        int mitad = datos.Length / 2;
        if (datos.Length % 2 == 1) return datos[mitad];
        return (datos[mitad - 1] + datos[mitad]) / 2.0;
    }
}
''',
            options=[
                'Array.Sort no funciona con int y deja el arreglo a medio ordenar.',
                'string.Join reordena los elementos antes de imprimirlos.',
                'La mediana debería calcularse con un bucle, porque Array.Sort solo sirve para texto.',
                'Los arreglos se pasan por referencia: Array.Sort ordena el arreglo original del que llama, no una copia. Hay que ordenar una copia, por ejemplo con (int[])datos.Clone().',
            ],
            correct=3,
            why='El método recibe la referencia al mismo arreglo, así que ordenarlo cambia los datos de quien llamó (un efecto secundario silencioso). Ordena una copia: int[] copia = (int[])datos.Clone(); Array.Sort(copia);.'),
        decide=dict(
            kind='edge',
            q='Minimo(datos) recibe un arreglo vacío. ¿Qué haces?',
            code=r'''public static int Minimo(int[] datos)
{
    int min = datos[0];
    // ...
}
''',
            options=[
                'Devolver 0 en un arreglo vacío: un mínimo "neutro" y el programa sigue.',
                'Lanzar una excepción clara (ArgumentException) o devolver int? null y documentarlo, porque un arreglo vacío no tiene mínimo y 0 podría confundirse con un dato real.',
                'Devolver int.MaxValue y esperar que nadie lo imprima.',
                'Dejar datos[0] como está: el error de índice ya avisa lo que pasa.',
            ],
            correct=1,
            why='Inventar un 0 mezcla "no hay datos" con "el mínimo es cero". Una excepción con mensaje claro (o un int? que valga null) lo hace explícito. Elegiría null si quien llama espera listas vacías con frecuencia, y la excepción si vaciarlas es siempre un bug.'),
        refactor=dict(
            story='Las estadísticas dan bien, pero el código está copiado y pegado cinco veces, con nombres de una letra y una ordenación hecha a mano.',
            code=r'''int[] notas = { 10, 2, 12, 5, 8, 3, 7, 5 };
Console.WriteLine("Mínimo: " + Estadisticas.Minimo(notas));
Console.WriteLine("Máximo: " + Estadisticas.Maximo(notas));
Console.WriteLine("Promedio: " + Estadisticas.Promedio(notas));
Console.WriteLine("Sobre el promedio: " + Estadisticas.SobrePromedio(notas));
Console.WriteLine("Mediana: " + Estadisticas.Mediana(notas));

public static class Estadisticas
{
    public static int Minimo(int[] d)
    {
        int m = d[0];
        for (int i = 1; i < d.Length; i++)
        {
            if (d[i] < m)
            {
                m = d[i];
            }
        }
        return m;
    }

    public static int Maximo(int[] d)
    {
        int m = d[0];
        for (int i = 1; i < d.Length; i++)
        {
            if (d[i] > m)
            {
                m = d[i];
            }
        }
        return m;
    }

    public static double Promedio(int[] d)
    {
        int s = 0;
        for (int i = 0; i < d.Length; i++)
        {
            s = s + d[i];
        }
        return (double)s / d.Length;
    }

    public static int SobrePromedio(int[] d)
    {
        int s = 0;
        for (int i = 0; i < d.Length; i++)
        {
            s = s + d[i];
        }
        double p = (double)s / d.Length;
        int c = 0;
        for (int i = 0; i < d.Length; i++)
        {
            if (d[i] > p)
            {
                c++;
            }
        }
        return c;
    }

    public static double Mediana(int[] d)
    {
        int[] x = (int[])d.Clone();
        for (int i = 0; i < x.Length; i++)
        {
            for (int j = 0; j < x.Length - 1; j++)
            {
                if (x[j] > x[j + 1])
                {
                    int t = x[j];
                    x[j] = x[j + 1];
                    x[j + 1] = t;
                }
            }
        }
        if (x.Length % 2 == 1)
        {
            return x[x.Length / 2];
        }
        else
        {
            return (x[x.Length / 2 - 1] + x[x.Length / 2]) / 2.0;
        }
    }
}
''',
            smells=[
                'Promedio se vuelve a calcular a mano dentro de SobrePromedio.',
                'La mediana ordena con una burbuja escrita a mano, con dos bucles anidados.',
                'Los nombres d, m, s, p, c, x y t no se entienden.',
            ],
            rules=[
                ('Sin nombres de una letra (salvo i y j)', r"\b(?:int|double)(?:\[\])?\s+[a-ce-hk-z]\b", 0, 0),
                ('Ordena con Array.Sort', r"Array\.Sort", 1, 1),
                ('SobrePromedio reutiliza Promedio', r"Promedio\(\w+\)", 2, 4),
            ],
            solution=r'''int[] notas = { 10, 2, 12, 5, 8, 3, 7, 5 };
Console.WriteLine("Mínimo: " + Estadisticas.Minimo(notas));
Console.WriteLine("Máximo: " + Estadisticas.Maximo(notas));
Console.WriteLine("Promedio: " + Estadisticas.Promedio(notas));
Console.WriteLine("Sobre el promedio: " + Estadisticas.SobrePromedio(notas));
Console.WriteLine("Mediana: " + Estadisticas.Mediana(notas));

public static class Estadisticas
{
    public static int Minimo(int[] datos)
    {
        int min = datos[0];
        for (int i = 1; i < datos.Length; i++)
            if (datos[i] < min) min = datos[i];
        return min;
    }

    public static int Maximo(int[] datos)
    {
        int max = datos[0];
        foreach (int d in datos)
            if (d > max) max = d;
        return max;
    }

    public static double Promedio(int[] datos)
    {
        int suma = 0;
        foreach (int d in datos) suma += d;
        return (double)suma / datos.Length;
    }

    public static int SobrePromedio(int[] datos)
    {
        double prom = Promedio(datos);
        int cuenta = 0;
        foreach (int d in datos)
            if (d > prom) cuenta++;
        return cuenta;
    }

    public static double Mediana(int[] datos)
    {
        int[] copia = (int[])datos.Clone();
        Array.Sort(copia);
        int mitad = copia.Length / 2;
        if (copia.Length % 2 == 1) return copia[mitad];
        return (copia[mitad - 1] + copia[mitad]) / 2.0;
    }
}
'''),
        predict=dict(
            code=r'''int[] a = { 1, 2, 3 };
int[] b = a;
b[0] = 99;
int[] c = (int[])a.Clone();
c[1] = 50;
Console.WriteLine(a[0] + " " + a[1]);
Console.WriteLine(string.Join(",", c));
Console.WriteLine(a[^1]);
''',
            options=["99 2\n99,50,3\n3", "1 2\n99,50,3\n3", "99 50\n99,50,3\n3", "99 2\n1,50,3\n99"],
            correct=0,
            why="`b = a` no copia: ambas variables señalan el mismo arreglo, así que `a[0]` vale 99. `Clone()` sí crea otro, y `a[^1]` es el último elemento."),
        sabotage=dict(
            code=r'''int[] notas = { 10, 2, 12, 5, 8, 3, 7, 5 };
Console.WriteLine("Mínimo: " + Estadisticas.Minimo(notas));
Console.WriteLine("Máximo: " + Estadisticas.Maximo(notas));
Console.WriteLine("Promedio: " + Estadisticas.Promedio(notas));
Console.WriteLine("Sobre el promedio: " + Estadisticas.SobrePromedio(notas));
Console.WriteLine("Mediana: " + Estadisticas.Mediana(notas));

public static class Estadisticas
{
    public static int Minimo(int[] datos)
    {
        int min = datos[0];
        for (int i = 1; i < datos.Length; i++)
            if (datos[i] < min) min = datos[i];
        return min;
    }

    public static int Maximo(int[] datos)
    {
        int max = datos[0];
        foreach (int d in datos)
            if (d > max) max = d;
        return max;
    }

    public static double Promedio(int[] datos)
    {
        int suma = 0;
        foreach (int d in datos) suma += d;
        return (double)suma / datos.Length;
    }

    public static int SobrePromedio(int[] datos)
    {
        double prom = Promedio(datos);
        int cuenta = 0;
        foreach (int d in datos)
            if (d >= prom) cuenta++;
        return cuenta;
    }

    public static double Mediana(int[] datos)
    {
        int[] copia = (int[])datos.Clone();
        int mitad = copia.Length / 2;
        if (copia.Length % 2 == 1) return copia[mitad];
        return (copia[mitad - 1] + copia[mitad]) / 2.0;
    }
}
''',
            story="La profesora contó como 'sobre el promedio' a los que están justo en el promedio y entregó la mediana con las notas sin ordenar. Hubo revuelta en el aula.",
            bugs=2),
        hints=[
            "Para mínimo y máximo parte del primer elemento y compáralo con los demás en un bucle. El promedio es la suma entre la cantidad, pero cuidado con la división entre enteros.",
            "`SobrePromedio` necesita el promedio ya calculado y un contador. Para `Mediana` ordena una **copia** del arreglo (no el original) y toma el elemento central, o el promedio de los dos centrales si la cantidad es par.",
            "`(int[])datos.Clone()` te da una copia sobre la que puedes usar `Array.Sort`.",
        ]),
    "3.2": dict(
        piece=dict(layer='Lógica de negocio', name='Caja de utilidades', why='Agrupa funciones pequeñas y reutilizables en métodos, para no repetir lógica por todo el sistema.'),
        incident=dict(
            story='Soporte: el módulo de estadísticas muestra números negativos al calcular el factorial de 15 y de 20.',
            log='120\n2004310016\n-2102132736',
            code=r'''Console.WriteLine(Utilidades.Factorial(5));
Console.WriteLine(Utilidades.Factorial(15));
Console.WriteLine(Utilidades.Factorial(20));

public static class Utilidades
{
    public static long Factorial(int n)
    {
        int resultado = 1;
        for (int i = 2; i <= n; i++)
        {
            resultado *= i;
        }
        return resultado;
    }
}
''',
            options=[
                'El acumulador resultado es un int y se desborda en silencio al multiplicar; que el método devuelva long no ayuda, porque la conversión llega tarde.',
                'El bucle empieza en 2 y por eso se pierde un factor cuando n es grande.',
                'Console.WriteLine no sabe mostrar números de más de nueve cifras y los corta.',
                'Factorial debería devolver double, porque un long no alcanza para el factorial de 15.',
            ],
            correct=0,
            why='La multiplicación se hace en 32 bits y se desborda sin lanzar ningún error. Declara el acumulador como long resultado = 1 para que todo el cálculo sea de 64 bits.'),
        decide=dict(
            kind='edge',
            q='Factorizar(n) recibe 0, 1 o un número negativo, que no tienen factores primos. ¿Qué devuelve?',
            code=r'''public static List<int> Factorizar(int n)
{
    // ¿y si n es 0, 1 o negativo?
}
''',
            options=[
                'Una lista con un solo elemento, [1], para no devolver nunca una lista vacía.',
                'null, para avisar de que no hay nada que factorizar.',
                'Una lista vacía: es un resultado válido (cero factores) y quien llama puede recorrerla sin comprobar nada.',
                'Entrar al bucle igual y dejar que se cuelgue con los negativos.',
            ],
            correct=2,
            why='Una lista vacía respeta el contrato (cero factores) y evita comprobaciones de null en todos los que llaman. Cambiaría a lanzar una excepción si, en tu sistema, recibir un número menor que 2 fuese siempre un bug de quien llama.'),
        refactor=dict(
            story='La caja de utilidades funciona, pero tiene más llaves que lógica y variables que parecen contraseñas.',
            code=r'''Console.WriteLine(Utilidades.EsPrimo(17));
Console.WriteLine(Utilidades.Factorial(5));
Console.WriteLine(Utilidades.Saludar("Ana"));
Console.WriteLine(string.Join(", ", Utilidades.Factorizar(360)));

public static class Utilidades
{
    public static bool EsPrimo(int n)
    {
        if (n >= 2)
        {
            bool p = true;
            for (int i = 2; i <= n / 2; i++)
            {
                if (n % i == 0)
                {
                    p = false;
                }
            }
            return p;
        }
        else
        {
            return false;
        }
    }

    public static long Factorial(int n)
    {
        long r = 1;
        for (int i = 1; i <= n; i++)
        {
            r = r * i;
        }
        return r;
    }

    public static string Saludar(string nombre, string saludo = "Hola")
    {
        string r = "";
        r = r + saludo;
        r = r + ", ";
        r = r + nombre;
        return r;
    }

    public static List<int> Factorizar(int n)
    {
        var r = new List<int>();
        if (n < 2)
        {
            return r;
        }
        else
        {
            for (int d = 2; d * d <= n; d++)
            {
                while (n % d == 0)
                {
                    r.Add(d);
                    n = n / d;
                }
            }
            if (n > 1)
            {
                r.Add(n);
            }
            return r;
        }
    }
}
''',
            smells=[
                'Hay else después de un return, y bloques anidados que solo añaden ruido.',
                'Las variables p, r y d no dicen qué guardan.',
                'Saludar arma el texto pegando pedazos uno por uno.',
                'EsPrimo prueba hasta n / 2 cuando bastaría mucho menos.',
            ],
            rules=[
                ('Sin else', r"\belse\b", 0, 0),
                ('Sin nombres de una letra (p, r, d)', r"\b[prd]\b", 0, 0),
                ('Sin concatenar con r = r + ...', r"=\s*\w+\s*\+\s*", 0, 0),
                ('A lo sumo 42 líneas con código', r"(?m)^[ \t]*\S", 0, 42),
            ],
            solution=r'''Console.WriteLine(Utilidades.EsPrimo(17));
Console.WriteLine(Utilidades.Factorial(5));
Console.WriteLine(Utilidades.Saludar("Ana"));
Console.WriteLine(string.Join(", ", Utilidades.Factorizar(360)));

public static class Utilidades
{
    public static bool EsPrimo(int n)
    {
        if (n < 2) return false;
        for (int divisor = 2; divisor * divisor <= n; divisor++)
        {
            if (n % divisor == 0) return false;
        }
        return true;
    }

    public static long Factorial(int n)
    {
        long resultado = 1;
        for (int i = 2; i <= n; i++) resultado *= i;
        return resultado;
    }

    public static string Saludar(string nombre, string saludo = "Hola") => $"{saludo}, {nombre}";

    public static List<int> Factorizar(int n)
    {
        var factores = new List<int>();
        for (int divisor = 2; divisor * divisor <= n; divisor++)
        {
            while (n % divisor == 0)
            {
                factores.Add(divisor);
                n /= divisor;
            }
        }
        if (n > 1) factores.Add(n);
        return factores;
    }
}
'''),
        predict=dict(
            code=r'''int Duplica(int x) { x *= 2; return x; }
void Agrega(List<int> l) { l.Add(9); l = new List<int>(); }
int n = 4;
var lista = new List<int> { 1 };
Console.WriteLine(Duplica(n) + " " + n);
Agrega(lista);
Console.WriteLine(lista.Count);
''',
            options=["8 8\n2", "8 4\n1", "8 4\n2", "4 4\n2"],
            correct=2,
            why="Los argumentos se pasan por valor: `n` no cambia. De la lista se copia la referencia, así que `Add` sí afecta a `lista`, pero reasignar `l` solo cambia la copia local."),
        sabotage=dict(
            code=r'''Console.WriteLine(Utilidades.EsPrimo(17));
Console.WriteLine(Utilidades.Factorial(5));
Console.WriteLine(Utilidades.Saludar("Ana"));
Console.WriteLine(Utilidades.Saludar("Luis", "Buenas"));
Console.WriteLine(string.Join(" x ", Utilidades.Factorizar(360)));

public static class Utilidades
{
    public static bool EsPrimo(int n)
    {
        if (n < 2) return false;
        for (int i = 2; i * i < n; i++)
        {
            if (n % i == 0) return false;
        }
        return true;
    }

    public static long Factorial(int n)
    {
        long resultado = 1;
        for (int i = 2; i <= n; i++) resultado *= i;
        return resultado;
    }

    public static string Saludar(string nombre, string saludo = "Hola")
    {
        return $"{saludo}, {nombre}";
    }

    public static List<int> Factorizar(int n)
    {
        var factores = new List<int>();
        for (int d = 2; d * d <= n; d++)
        {
            while (n % d == 0)
            {
                factores.Add(d);
                n /= d;
            }
        }
        return factores;
    }
}
''',
            story="El laboratorio apagó el bucle un paso antes: ahora 4 y 9 son primos de pura fiesta y los factores grandes se pierden en el camino.",
            bugs=2),
        hints=[
            "`EsPrimo`: un número es primo si ningún entero entre 2 y su raíz lo divide. `Factorial`: multiplica acumulando en un `long`. `Factorizar` se parece a `EsPrimo`, pero al encontrar un divisor lo guardas y divides.",
            "En `Factorizar` prueba divisores `d` desde 2 mientras `d * d <= n`; con un `while` interno saca todas las veces que `d` divide a `n`. Al terminar, si `n` sigue siendo mayor que 1, ese resto también es un factor primo.",
            "No olvides los casos pequeños: con `n < 2` el bucle no entra y el resultado debe quedar vacío.",
        ]),
    "4.1": dict(
        piece=dict(layer='Entrada/Salida', name='Limpieza de textos', why='Normaliza y compara el texto que escribe la gente antes de que toque la lógica del negocio.'),
        incident=dict(
            story='Soporte: el generador de títulos revienta con un error de índice cuando el usuario escribe dos espacios seguidos entre palabras.',
            log='Hola Mundo\nUnhandled exception. System.IndexOutOfRangeException: Index was outside the bounds of the array.\n   at System.String.get_Chars(Int32 index)\n   at Textos.Titulo(String s) in main.cs:line 11\n   at Program.<Main>$(String[] args) in main.cs:line 2',
            code=r'''Console.WriteLine(Textos.Titulo("hola mundo"));
Console.WriteLine(Textos.Titulo("hola  mundo"));

public static class Textos
{
    public static string Titulo(string s)
    {
        string[] palabras = s.Split(' ');
        for (int i = 0; i < palabras.Length; i++)
        {
            palabras[i] = char.ToUpper(palabras[i][0]) + palabras[i].Substring(1).ToLower();
        }
        return string.Join(" ", palabras);
    }
}
''',
            options=[
                'Substring(1) no puede usarse sobre textos de más de una palabra.',
                "Split(' ') devuelve un texto vacío entre los dos espacios, y palabras[i][0] pide la primera letra de un texto que no tiene ninguna. Hay que dividir con StringSplitOptions.RemoveEmptyEntries.",
                'char.ToUpper solo funciona con letras sin tilde y por eso se cae.',
                'El bucle debería empezar en 1, porque la primera palabra no necesita mayúscula.',
            ],
            correct=1,
            why="Dos espacios seguidos producen un elemento vacío al dividir, y un texto vacío no tiene posición [0]. Usa s.Split(' ', StringSplitOptions.RemoveEmptyEntries) para descartar los vacíos antes de recorrer."),
        decide=dict(
            kind='tradeoff',
            q='Vas a armar un texto pegando miles de pedazos dentro de un bucle (por ejemplo, comprimir un texto largo). ¿Qué usas?',
            options=[
                'Concatenar con += sobre un string: se lee más corto y siempre funciona igual.',
                'string.Concat dentro del bucle, que es más rápido que +=.',
                'Guardar cada pedazo en un arreglo de object y convertirlo al final.',
                'StringBuilder: un string es inmutable y cada += crea una copia nueva; StringBuilder agrega sobre el mismo búfer.',
            ],
            correct=3,
            why='Con miles de iteraciones, cada += copia todo lo acumulado y el costo crece mucho. Con pocos pedazos (5 o 10) += es perfectamente válido y más claro: cambiaría a StringBuilder cuando el bucle sea grande o impredecible.'),
        refactor=dict(
            story='Las utilidades de texto funcionan, pero concatenan con += en bucles, usan variables sueltas y llenan todo de else.',
            code=r'''Console.WriteLine(Textos.EsPalindromo("Anita lava la tina"));
Console.WriteLine(Textos.ContarVocales("Murciélago"));
Console.WriteLine(Textos.Titulo("hola MUNDO"));
Console.WriteLine(Textos.Comprimir("aaabcc"));

public static class Textos
{
    public static bool EsPalindromo(string s)
    {
        string r = "";
        foreach (char c in s)
        {
            if (char.IsLetterOrDigit(c))
            {
                r += char.ToLower(c);
            }
        }
        string t = "";
        for (int i = r.Length - 1; i >= 0; i--)
        {
            t += r[i];
        }
        if (r == t)
        {
            return true;
        }
        else
        {
            return false;
        }
    }

    public static int ContarVocales(string s)
    {
        int k = 0;
        foreach (char c in s.ToLower())
        {
            if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u')
            {
                k++;
            }
        }
        return k;
    }

    public static string Titulo(string s)
    {
        string[] w = s.Split(' ', StringSplitOptions.RemoveEmptyEntries);
        string r = "";
        for (int i = 0; i < w.Length; i++)
        {
            if (i == 0)
            {
                r += char.ToUpper(w[i][0]) + w[i].Substring(1).ToLower();
            }
            else
            {
                r += " " + char.ToUpper(w[i][0]) + w[i].Substring(1).ToLower();
            }
        }
        return r;
    }

    public static string Comprimir(string s)
    {
        string r = "";
        int i = 0;
        while (i < s.Length)
        {
            int j = i;
            while (j < s.Length && s[j] == s[i]) j++;
            r += s[i].ToString() + (j - i);
            i = j;
        }
        return r;
    }
}
''',
            smells=[
                'Se pega texto con += dentro de bucles, copiando todo lo acumulado en cada vuelta.',
                'Hay else y if (cond) return true; else return false; que se resumen en una línea.',
                'Las variables r, t, k y w no dicen qué guardan.',
            ],
            rules=[
                ('Sin += para armar texto', r"\+=", 0, 0),
                ('Sin else', r"\belse\b", 0, 0),
                ('Sin variables r, t, k, w', r"\b(?:string(?:\[\])?|int)\s+[rtkw]\b", 0, 0),
            ],
            solution=r'''Console.WriteLine(Textos.EsPalindromo("Anita lava la tina"));
Console.WriteLine(Textos.ContarVocales("Murciélago"));
Console.WriteLine(Textos.Titulo("hola MUNDO"));
Console.WriteLine(Textos.Comprimir("aaabcc"));

public static class Textos
{
    public static bool EsPalindromo(string s)
    {
        var sb = new StringBuilder();
        foreach (char c in s)
        {
            if (char.IsLetterOrDigit(c)) sb.Append(char.ToLower(c));
        }
        string limpio = sb.ToString();
        for (int i = 0; i < limpio.Length / 2; i++)
        {
            if (limpio[i] != limpio[limpio.Length - 1 - i]) return false;
        }
        return true;
    }

    public static int ContarVocales(string s)
    {
        int cuenta = 0;
        foreach (char c in s.ToLower())
        {
            if ("aeiou".Contains(c)) cuenta++;
        }
        return cuenta;
    }

    public static string Titulo(string s)
    {
        string[] palabras = s.Split(' ', StringSplitOptions.RemoveEmptyEntries);
        for (int i = 0; i < palabras.Length; i++)
        {
            palabras[i] = char.ToUpper(palabras[i][0]) + palabras[i].Substring(1).ToLower();
        }
        return string.Join(" ", palabras);
    }

    public static string Comprimir(string s)
    {
        var sb = new StringBuilder();
        int i = 0;
        while (i < s.Length)
        {
            int j = i;
            while (j < s.Length && s[j] == s[i]) j++;
            sb.Append(s[i]).Append(j - i);
            i = j;
        }
        return sb.ToString();
    }
}
'''),
        predict=dict(
            code=r'''string s = "hola";
s.ToUpper();
string t = s.Replace("o", "0");
Console.WriteLine(s + " " + t);
Console.WriteLine("Ana" == "ana");
Console.WriteLine(string.Equals("Ana", "ana", StringComparison.OrdinalIgnoreCase));
Console.WriteLine("a,b,,c".Split(',').Length);
''',
            options=["HOLA h0la\nFalse\nTrue\n3", "hola h0la\nFalse\nTrue\n4", "hola h0la\nTrue\nTrue\n4", "hola hola\nFalse\nTrue\n4"],
            correct=1,
            why="Los `string` son inmutables: `ToUpper()` devuelve otro texto que aquí se tira, y `Replace` lo mismo, pero `t` lo guarda. `==` distingue mayúsculas, y `Split` conserva el trozo vacío entre las comas."),
        sabotage=dict(
            code=r'''Console.WriteLine(Textos.EsPalindromo("Anita lava la tina"));
Console.WriteLine(Textos.ContarVocales("Murciélago"));
Console.WriteLine(Textos.Titulo("hola MUNDO"));
Console.WriteLine(Textos.Comprimir("aaabcc"));

public static class Textos
{
    public static bool EsPalindromo(string s)
    {
        var sb = new StringBuilder();
        foreach (char c in s)
        {
            if (c != ' ') sb.Append(char.ToLower(c));
        }
        string limpio = sb.ToString();
        for (int i = 0; i < limpio.Length / 2; i++)
        {
            if (limpio[i] != limpio[limpio.Length - 1 - i]) return false;
        }
        return true;
    }

    public static int ContarVocales(string s)
    {
        int cuenta = 0;
        foreach (char c in s.ToLower())
        {
            if ("aeiou".Contains(c)) cuenta++;
        }
        return cuenta;
    }

    public static string Titulo(string s)
    {
        string[] palabras = s.Split(' ', StringSplitOptions.RemoveEmptyEntries);
        for (int i = 0; i < palabras.Length; i++)
        {
            palabras[i] = char.ToUpper(palabras[i][0]) + palabras[i].Substring(1).ToLower();
        }
        return string.Join(" ", palabras);
    }

    public static string Comprimir(string s)
    {
        var sb = new StringBuilder();
        int i = 0;
        while (i < s.Length)
        {
            int j = i;
            while (j < s.Length && s[j] == s[i]) j++;
            sb.Append(s[i]).Append(j - i - 1);
            i = j;
        }
        return sb.ToString();
    }
}
''',
            story="El laboratorio dejó que las comas y los dos puntos arruinaran los palíndromos, y el compresor anota una vuelta de menos en cada racha.",
            bugs=2),
        hints=[
            "Piensa cada método por separado. Para `EsPalindromo` construye primero una versión 'limpia' del texto (solo letras y dígitos, en minúscula) y luego compara de afuera hacia adentro.",
            "`Titulo`: separa con `Split` quitando las entradas vacías, arregla cada palabra y vuelve a unir con `string.Join`. `Comprimir`: recorre con dos índices; el segundo avanza mientras la letra se repita.",
            "`char.IsLetterOrDigit(c)` te dice si un carácter cuenta para el palíndromo.",
        ]),
    "4.2": dict(
        piece=dict(layer='Colecciones y consultas', name='Analizador de chats', why='Cuenta y busca en datos con Dictionary y HashSet, como un índice de pedidos o usuarios.'),
        incident=dict(
            story='Soporte: el contador de palabras se cae con una excepción en cuanto el texto trae una palabra por primera vez.',
            log="Unhandled exception. System.Collections.Generic.KeyNotFoundException: The given key 'hola' was not present in the dictionary.\n   at System.Collections.Generic.Dictionary`2.get_Item(TKey key)\n   at Program.<<Main>$>g__ContarPalabras|0_0(String texto) in main.cs:line 10\n   at Program.<Main>$(String[] args) in main.cs:line 1",
            code=r'''var conteo = ContarPalabras("hola mundo hola");
foreach (var par in conteo)
    Console.WriteLine($"{par.Key}: {par.Value}");

static Dictionary<string, int> ContarPalabras(string texto)
{
    var resultado = new Dictionary<string, int>();
    foreach (string p in texto.Split(' '))
    {
        resultado[p]++;
    }
    return resultado;
}
''',
            options=[
                'resultado[p]++ lee la clave p antes de que exista y el diccionario lanza KeyNotFoundException. Hay que comprobar con ContainsKey (o TryGetValue) y empezar en 1 cuando la palabra es nueva.',
                "Split(' ') no devuelve una lista que se pueda recorrer con foreach.",
                'Un Dictionary no puede tener valores de tipo int; debería ser un List<int>.',
                'El operador ++ no está permitido sobre elementos de un diccionario.',
            ],
            correct=0,
            why='Un diccionario no crea la clave por sí solo al leerla: resultado[p] falla si p no existe. Usa if (resultado.ContainsKey(p)) resultado[p]++; else resultado[p] = 1; o TryGetValue.'),
        decide=dict(
            kind='edge',
            q='MasRepetida("sol luna sol luna") tiene un empate: sol y luna aparecen dos veces. ¿Qué devuelves?',
            options=[
                'Lanzar una excepción, porque un empate es un error del texto.',
                'Devolver siempre la primera que alcanzó el máximo (por orden de aparición) y documentarlo: el resultado es predecible y repetible.',
                'Devolver una al azar para ser justos con las dos.',
                'Devolver las dos separadas por coma sin cambiar el tipo de retorno.',
            ],
            correct=2,
            why='Hay que elegir una regla y escribirla en la documentación del método; la más barata y repetible es quedarse con la primera en aparecer (comparar con > y no con >=). Cambiaría a devolver una lista de ganadoras si quien llama necesita conocer todos los empates.'),
        refactor=dict(
            story='Las colecciones funcionan, pero buscan en listas a mano y comparan todo contra todo con bucles anidados.',
            code=r'''var conteo = Colecciones.ContarPalabras("Hola mundo hola");
foreach (var par in conteo)
    Console.WriteLine($"{par.Key}: {par.Value}");
Console.WriteLine(string.Join(", ", Colecciones.Unicos(new[] { 3, 1, 3, 2, 1 })));
Console.WriteLine(Colecciones.MasRepetida("sol luna sol mar") ?? "ninguna");
Console.WriteLine(string.Join(", ", Colecciones.Interseccion(new[] { 1, 2, 3, 4 }, new[] { 3, 4, 5 })));

public static class Colecciones
{
    public static Dictionary<string, int> ContarPalabras(string texto)
    {
        var resultado = new Dictionary<string, int>();
        string[] palabras = texto.ToLower().Split(' ', StringSplitOptions.RemoveEmptyEntries);
        foreach (string p in palabras)
        {
            if (resultado.ContainsKey(p)) resultado[p]++;
            else resultado[p] = 1;
        }
        return resultado;
    }

    public static List<int> Unicos(int[] numeros)
    {
        var resultado = new List<int>();
        foreach (int n in numeros)
        {
            if (!resultado.Contains(n)) resultado.Add(n);
        }
        return resultado;
    }

    public static string? MasRepetida(string texto)
    {
        string? mejor = null;
        int max = 0;
        foreach (var par in ContarPalabras(texto))
        {
            if (par.Value > max)
            {
                mejor = par.Key;
                max = par.Value;
            }
        }
        return mejor;
    }

    public static List<int> Interseccion(int[] a, int[] b)
    {
        var resultado = new List<int>();
        foreach (int x in a)
        {
            foreach (int y in b)
            {
                if (x == y && !resultado.Contains(x))
                {
                    resultado.Add(x);
                }
            }
        }
        return resultado;
    }
}
''',
            smells=[
                'Unicos busca cada elemento recorriendo la lista que va armando.',
                'Interseccion compara cada elemento de a contra todos los de b con bucles anidados.',
                'Hay que mirar en una lista para saber si algo ya está: el costo crece al cuadrado.',
            ],
            rules=[
                ('Usa HashSet para buscar rápido', r"\bHashSet\b", 3, 9),
                ('Sin bucles foreach anidados', r"foreach\s*\([^)]*\)\s*\{?\s*foreach", 0, 0),
                ('Sin resultado.Contains(...)', r"resultado\.Contains\(", 0, 0),
            ],
            solution=r'''var conteo = Colecciones.ContarPalabras("Hola mundo hola");
foreach (var par in conteo)
    Console.WriteLine($"{par.Key}: {par.Value}");
Console.WriteLine(string.Join(", ", Colecciones.Unicos(new[] { 3, 1, 3, 2, 1 })));
Console.WriteLine(Colecciones.MasRepetida("sol luna sol mar") ?? "ninguna");
Console.WriteLine(string.Join(", ", Colecciones.Interseccion(new[] { 1, 2, 3, 4 }, new[] { 3, 4, 5 })));

public static class Colecciones
{
    public static Dictionary<string, int> ContarPalabras(string texto)
    {
        var resultado = new Dictionary<string, int>();
        string[] palabras = texto.ToLower().Split(' ', StringSplitOptions.RemoveEmptyEntries);
        foreach (string p in palabras)
        {
            if (resultado.ContainsKey(p)) resultado[p]++;
            else resultado[p] = 1;
        }
        return resultado;
    }

    public static List<int> Unicos(int[] numeros)
    {
        var vistos = new HashSet<int>();
        var resultado = new List<int>();
        foreach (int n in numeros)
        {
            if (vistos.Add(n)) resultado.Add(n);
        }
        return resultado;
    }

    public static string? MasRepetida(string texto)
    {
        string? mejor = null;
        int max = 0;
        foreach (var par in ContarPalabras(texto))
        {
            if (par.Value > max)
            {
                mejor = par.Key;
                max = par.Value;
            }
        }
        return mejor;
    }

    public static List<int> Interseccion(int[] a, int[] b)
    {
        var enB = new HashSet<int>(b);
        var vistos = new HashSet<int>();
        var resultado = new List<int>();
        foreach (int n in a)
        {
            if (enB.Contains(n) && vistos.Add(n)) resultado.Add(n);
        }
        return resultado;
    }
}
'''),
        predict=dict(
            code=r'''var d = new Dictionary<string, int> { ["a"] = 1 };
d["b"] = 2;
d["a"] = 5;
Console.WriteLine(d.Count + " " + d["a"]);
Console.WriteLine(d.TryGetValue("z", out int v) + " " + v);
Console.WriteLine(d.ContainsKey("b"));
''',
            options=["3 5\nFalse 0\nTrue", "2 5\nFalse 0\nTrue", "2 1\nFalse 0\nTrue", "2 5\nFalse\nTrue"],
            correct=1,
            why="Asignar con `d[clave]` sobrescribe si ya existe, así que hay 2 entradas y `a` vale 5. `TryGetValue` devuelve `false` y deja `v` en su valor por defecto: 0."),
        sabotage=dict(
            code=r'''var conteo = Colecciones.ContarPalabras("Hola mundo hola");
foreach (var par in conteo)
    Console.WriteLine($"{par.Key}: {par.Value}");
Console.WriteLine(string.Join(", ", Colecciones.Unicos(new[] { 3, 1, 3, 2, 1 })));
Console.WriteLine(Colecciones.MasRepetida("sol luna sol mar") ?? "ninguna");
Console.WriteLine(string.Join(", ", Colecciones.Interseccion(new[] { 1, 2, 3, 4 }, new[] { 3, 4, 5 })));

public static class Colecciones
{
    public static Dictionary<string, int> ContarPalabras(string texto)
    {
        var resultado = new Dictionary<string, int>();
        string[] palabras = texto.ToLower().Split(' ', StringSplitOptions.RemoveEmptyEntries);
        foreach (string p in palabras)
        {
            if (resultado.ContainsKey(p)) resultado[p]++;
            else resultado[p] = 1;
        }
        return resultado;
    }

    public static List<int> Unicos(int[] numeros)
    {
        var vistos = new HashSet<int>();
        var resultado = new List<int>();
        foreach (int n in numeros)
        {
            if (vistos.Add(n)) resultado.Add(n);
        }
        return resultado;
    }

    public static string? MasRepetida(string texto)
    {
        string? mejor = null;
        int max = 0;
        foreach (var par in ContarPalabras(texto))
        {
            if (par.Value >= max)
            {
                mejor = par.Key;
                max = par.Value;
            }
        }
        return mejor;
    }

    public static List<int> Interseccion(int[] a, int[] b)
    {
        var enB = new HashSet<int>(b);
        var vistos = new HashSet<int>();
        var resultado = new List<int>();
        foreach (int n in a)
        {
            if (enB.Contains(n)) resultado.Add(n);
        }
        return resultado;
    }
}
''',
            story="El analista premia siempre a la última palabra empatada y la intersección repite los invitados que ya pasaron por la puerta.",
            bugs=2),
        hints=[
            "Un `Dictionary` guarda pares clave → valor y un `HashSet` solo recuerda qué ya vio. Reutiliza `ContarPalabras` para resolver `MasRepetida`.",
            "`MasRepetida`: recorre el diccionario guardando la palabra con la cuenta más alta (empieza con `null`). `Interseccion`: convierte `b` en un `HashSet` para preguntar rápido y usa otro para no repetir elementos.",
            "`HashSet.Add` devuelve `false` si el elemento ya estaba: sirve como filtro de repetidos.",
        ]),
    "5.1": dict(
        piece=dict(layer='Modelo de dominio', name='Cuenta bancaria', why='Encapsula datos y reglas en una clase para que nadie deje un saldo en estado imposible.'),
        incident=dict(
            story='Soporte: un cliente vació el historial de su cuenta desde la pantalla de "movimientos" y el saldo dejó de coincidir con lo registrado.',
            log='Saldo: 150, movimientos: 1\nSaldo: 150, movimientos: 0',
            code=r'''var cuenta = new CuentaBancaria("Ana", 100m);
cuenta.Depositar(50m);
Console.WriteLine($"Saldo: {cuenta.Saldo}, movimientos: {cuenta.Movimientos.Count}");
cuenta.Movimientos.Clear();
Console.WriteLine($"Saldo: {cuenta.Saldo}, movimientos: {cuenta.Movimientos.Count}");

public class CuentaBancaria
{
    private readonly List<string> _movimientos = new();
    public decimal Saldo { get; private set; }
    public List<string> Movimientos => _movimientos;

    public CuentaBancaria(string titular, decimal saldoInicial)
    {
        Saldo = saldoInicial;
    }

    public void Depositar(decimal monto)
    {
        Saldo += monto;
        _movimientos.Add($"depósito {monto}");
    }
}
''',
            options=[
                'La propiedad Saldo debería ser pública en escritura para poder sincronizarse con el historial.',
                'List<string> no tiene el método Clear cuando es readonly, así que el compilador lo deja pasar por error.',
                'Movimientos entrega la lista interna: quien la recibe puede modificarla desde afuera. Hay que devolver una copia o una vista de solo lectura, como new List<string>(_movimientos).',
                'El constructor debería registrar el saldo inicial como un movimiento y así se podría restaurar.',
            ],
            correct=2,
            why='La palabra readonly protege la variable, no el contenido de la lista. Con la lista expuesta, cualquiera la vacía y rompe el invariante saldo = historial. Devuelve una copia (new List<string>(_movimientos)) o un IReadOnlyList.'),
        decide=dict(
            kind='edge',
            q='Retirar(monto) recibe un monto negativo o cero. ¿Qué haces?',
            options=[
                'Aceptarlo: un retiro negativo equivale a un depósito.',
                'Aceptarlo solo si es cero y registrarlo como movimiento vacío.',
                'Rechazarlo (devolver false) y no tocar el saldo ni el historial: un monto no positivo no es una operación válida.',
                'Convertirlo con Math.Abs y retirar ese valor, para ayudar a quien se equivocó.',
            ],
            correct=2,
            why='Un retiro negativo suma dinero por la puerta de atrás, y Math.Abs adivina una intención que nadie expresó. Rechaza antes de cambiar nada. Cambiaría a lanzar una excepción si montos inválidos solo pudieran venir de un bug del programa y no de personas.'),
        refactor=dict(
            story='La cuenta funciona, pero tiene validaciones repetidas, nombres crípticos y else detrás de cada return.',
            code=r'''var cuenta = new CuentaBancaria("Ana", 100m);
var amigo = new CuentaBancaria("Luis", 0m);
cuenta.Depositar(50m);
Console.WriteLine($"{cuenta.Titular}: {cuenta.Saldo}");
Console.WriteLine("Retiro de 500: " + cuenta.Retirar(500m));
Console.WriteLine("Transferencia de 30: " + cuenta.Transferir(amigo, 30m));
Console.WriteLine($"Saldos: {cuenta.Saldo} y {amigo.Saldo}");
Console.WriteLine(string.Join(", ", cuenta.Movimientos));

public class CuentaBancaria
{
    private readonly List<string> _m = new();

    public string Titular { get; }
    public decimal Saldo { get; private set; }
    public List<string> Movimientos
    {
        get
        {
            var c = new List<string>();
            foreach (string x in _m)
            {
                c.Add(x);
            }
            return c;
        }
    }

    public CuentaBancaria(string titular, decimal saldoInicial)
    {
        Titular = titular;
        Saldo = saldoInicial;
    }

    public void Depositar(decimal m)
    {
        if (m <= 0)
        {
            throw new ArgumentException("Monto inválido");
        }
        else
        {
            Saldo = Saldo + m;
            _m.Add("depósito " + m);
        }
    }

    public bool Retirar(decimal m)
    {
        if (m <= 0)
        {
            return false;
        }
        else
        {
            if (m > Saldo)
            {
                return false;
            }
            else
            {
                Saldo = Saldo - m;
                _m.Add("retiro " + m);
                return true;
            }
        }
    }

    public bool Transferir(CuentaBancaria destino, decimal m)
    {
        if (Retirar(m))
        {
            destino.Depositar(m);
            return true;
        }
        else
        {
            return false;
        }
    }
}
''',
            smells=[
                'Hay else después de cada return o throw y bloques anidados que se pueden aplanar.',
                'Los nombres _m, m, c y x no dicen qué guardan.',
                'Movimientos copia la lista con un bucle a mano.',
            ],
            rules=[
                ('Sin else', r"\belse\b", 0, 0),
                ('Sin nombres de una letra ni _m', r"\b(?:decimal|string|var|List<string>)\s+_?[a-z]\b", 0, 0),
                ('Copia con new List<string>(...)', r"new\s+List<string>\(\s*_\w+\s*\)", 1, 2),
            ],
            solution=r'''var cuenta = new CuentaBancaria("Ana", 100m);
var amigo = new CuentaBancaria("Luis", 0m);
cuenta.Depositar(50m);
Console.WriteLine($"{cuenta.Titular}: {cuenta.Saldo}");
Console.WriteLine("Retiro de 500: " + cuenta.Retirar(500m));
Console.WriteLine("Transferencia de 30: " + cuenta.Transferir(amigo, 30m));
Console.WriteLine($"Saldos: {cuenta.Saldo} y {amigo.Saldo}");
Console.WriteLine(string.Join(", ", cuenta.Movimientos));

public class CuentaBancaria
{
    private readonly List<string> _movimientos = new();

    public string Titular { get; }
    public decimal Saldo { get; private set; }
    public List<string> Movimientos => new List<string>(_movimientos);

    public CuentaBancaria(string titular, decimal saldoInicial)
    {
        Titular = titular;
        Saldo = saldoInicial;
    }

    public void Depositar(decimal monto)
    {
        if (monto <= 0) throw new ArgumentException("Monto inválido");
        Saldo += monto;
        _movimientos.Add($"depósito {monto}");
    }

    public bool Retirar(decimal monto)
    {
        if (monto <= 0 || monto > Saldo) return false;
        Saldo -= monto;
        _movimientos.Add($"retiro {monto}");
        return true;
    }

    public bool Transferir(CuentaBancaria destino, decimal monto)
    {
        if (!Retirar(monto)) return false;
        destino.Depositar(monto);
        return true;
    }
}
'''),
        predict=dict(
            code=r'''var a = new Punto { X = 1 };
var b = a;
b.X = 5;
var c = new Punto { X = 5 };
Console.WriteLine(a.X + " " + (a == c) + " " + ReferenceEquals(a, b));
Console.WriteLine(new P(1, 2) == new P(1, 2));

class Punto { public int X; }
record P(int X, int Y);
''',
            options=["1 False True\nTrue", "5 True True\nTrue", "5 False True\nFalse", "5 False True\nTrue"],
            correct=3,
            why="`b` y `a` son el mismo objeto, y `a == c` compara referencias en una clase normal: distintos objetos, falso. Un `record`, en cambio, compara por valor."),
        sabotage=dict(
            code=r'''var cuenta = new CuentaBancaria("Ana", 100m);
var amigo = new CuentaBancaria("Luis", 0m);
cuenta.Depositar(50m);
Console.WriteLine($"{cuenta.Titular}: {cuenta.Saldo}");
Console.WriteLine("Retiro de 500: " + cuenta.Retirar(500m));
Console.WriteLine("Transferencia de 30: " + cuenta.Transferir(amigo, 30m));
Console.WriteLine($"Saldos: {cuenta.Saldo} y {amigo.Saldo}");
Console.WriteLine(string.Join(", ", cuenta.Movimientos));

public class CuentaBancaria
{
    private readonly List<string> _movimientos = new();

    public string Titular { get; }
    public decimal Saldo { get; private set; }
    public List<string> Movimientos => _movimientos;

    public CuentaBancaria(string titular, decimal saldoInicial)
    {
        Titular = titular;
        Saldo = saldoInicial;
    }

    public void Depositar(decimal monto)
    {
        if (monto <= 0) throw new ArgumentException("Monto inválido");
        Saldo += monto;
        _movimientos.Add($"depósito {monto}");
    }

    public bool Retirar(decimal monto)
    {
        if (monto <= 0 || monto > Saldo) return false;
        Saldo -= monto;
        _movimientos.Add($"retiro {monto}");
        return true;
    }

    public bool Transferir(CuentaBancaria destino, decimal monto)
    {
        if (monto <= 0) return false;
        destino.Depositar(monto);
        return true;
    }
}
''',
            story="El banco imprimió dinero: las transferencias depositan sin retirar y cualquiera puede reescribir el historial desde afuera.",
            bugs=2),
        hints=[
            "Guarda el historial en un campo privado `List<string>` y escribe en él cada vez que una operación **tenga éxito**. Las validaciones van antes de cambiar el saldo.",
            "`Transferir` puede apoyarse en `Retirar` (que ya valida y registra) y, solo si funcionó, llamar a `Depositar` del destino. `Movimientos` no debe exponer tu lista original.",
            "Devolver `new List<string>(_movimientos)` entrega una copia.",
        ]),
    "5.2": dict(
        piece=dict(layer='Modelo de dominio', name='Figuras y polimorfismo', why='Trata distintos tipos de objeto por una interfaz común, de modo que añadir uno nuevo no rompa el resto.'),
        incident=dict(
            story='Soporte: el reporte de áreas muestra "Total: 0.00" aunque la lista tiene un cuadrado de lado 2 y un círculo.',
            log='Total: 0.00',
            code=r'''var figuras = new List<Figura> { new Cuadrado(2), new Circulo(1) };
double total = 0;
foreach (Figura f in figuras) total += f.Area();
Console.WriteLine($"Total: {total:F2}");

public class Figura
{
    public double Area() => 0;
}

public class Cuadrado : Figura
{
    private readonly double _lado;
    public Cuadrado(double lado) { _lado = lado; }
    public new double Area() => _lado * _lado;
}

public class Circulo : Figura
{
    private readonly double _radio;
    public Circulo(double radio) { _radio = radio; }
    public new double Area() => Math.PI * _radio * _radio;
}
''',
            options=[
                'El tipo double no sirve para áreas y devuelve siempre 0 al sumarlas.',
                'La lista debería ser de tipo object, para que cada elemento use su propia versión de Area.',
                'El bucle foreach llama siempre al método de la clase base y descarta el de las hijas.',
                'Area no es virtual: con new la clase hija solo oculta el método, y al llamarlo por una variable de tipo Figura se ejecuta el de la base (que vale 0). Debe declararse virtual o abstract en Figura y override en cada hija.',
            ],
            correct=3,
            why='new oculta el método y se resuelve por el tipo de la variable, no por el objeto real. Para polimorfismo, la base declara abstract (o virtual) double Area() y cada hija usa override.'),
        decide=dict(
            kind='tradeoff',
            q='Necesitas que Figura defina Area() para todas sus hijas, y no tiene sentido crear una Figura genérica. ¿Qué declaras?',
            options=[
                'Figura como abstract con Area() abstracta: obliga a cada hija a implementarla y evita instancias sin sentido.',
                'Figura normal con Area() que devuelve 0 por defecto, para no obligar a nadie.',
                'Una interface IFigura y una clase Figura vacía por si acaso.',
                'Un método estático Area(Figura f) con un switch por tipo.',
            ],
            correct=0,
            why='Una clase abstracta con método abstracto convierte el olvido en un error de compilación. Cambiaría a una interface si las figuras no compartieran estado ni código (solo el contrato) o si una clase necesitara heredar de otra base.'),
        refactor=dict(
            story='Las figuras calculan bien, pero cada clase formatea su propia descripción y los nombres de una letra reinan.',
            code=r'''var figuras = new List<Figura> { new Circulo(1), new Cuadrado(2), new Triangulo(4, 3) };
foreach (Figura f in figuras)
    Console.WriteLine(f.Describir());
Console.WriteLine($"Total: {Geometria.AreaTotal(figuras):F2}");
Console.WriteLine("Mayor: " + Geometria.Mayor(figuras)?.Nombre);

public abstract class Figura
{
    public string Nombre { get; }

    protected Figura(string nombre)
    {
        Nombre = nombre;
    }

    public abstract double Area();
    public string Describir() => Nombre + ": área " + Area().ToString("F2");
}

public class Circulo : Figura
{
    private readonly double _r;
    public Circulo(double r) : base("Círculo") { _r = r; }
    public override double Area() => Math.PI * _r * _r;
}

public class Cuadrado : Figura
{
    private readonly double _l;
    public Cuadrado(double l) : base("Cuadrado") { _l = l; }
    public override double Area() => _l * _l;
}

public class Triangulo : Figura
{
    private readonly double _b;
    private readonly double _a;
    public Triangulo(double b, double a) : base("Triángulo")
    {
        _b = b;
        _a = a;
    }
    public override double Area() => _b * _a / 2;
}

public static class Geometria
{
    public static double AreaTotal(IEnumerable<Figura> figuras)
    {
        double t = 0;
        foreach (Figura f in figuras) t += f.Area();
        return t;
    }

    public static Figura? Mayor(IEnumerable<Figura> figuras)
    {
        Figura? m = null;
        foreach (Figura f in figuras)
        {
            if (m == null) { m = f; }
            else if (f.Area() > m.Area()) { m = f; }
        }
        return m;
    }
}
''',
            smells=[
                'Describir está copiado y pegado en las tres clases hijas.',
                'Los campos _r, _l, _b y _a y las variables t y m no dicen qué son.',
                'Mayor usa else if para algo que se resume en una sola condición.',
            ],
            rules=[
                ('Sin ToString(...): usa interpolación', r"\.ToString\(", 0, 0),
                ('Sin nombres de una letra', r"\b(?:double)\s+_?[a-z]\b", 0, 0),
                ('Sin else', r"\belse\b", 0, 0),
            ],
            solution=r'''var figuras = new List<Figura> { new Circulo(1), new Cuadrado(2), new Triangulo(4, 3) };
foreach (Figura f in figuras)
    Console.WriteLine(f.Describir());
Console.WriteLine($"Total: {Geometria.AreaTotal(figuras):F2}");
Console.WriteLine("Mayor: " + Geometria.Mayor(figuras)?.Nombre);

public abstract class Figura
{
    public string Nombre { get; }

    protected Figura(string nombre)
    {
        Nombre = nombre;
    }

    public abstract double Area();

    public string Describir() => $"{Nombre}: área {Area():F2}";
}

public class Circulo : Figura
{
    private readonly double _radio;
    public Circulo(double radio) : base("Círculo") { _radio = radio; }
    public override double Area() => Math.PI * _radio * _radio;
}

public class Cuadrado : Figura
{
    private readonly double _lado;
    public Cuadrado(double lado) : base("Cuadrado") { _lado = lado; }
    public override double Area() => _lado * _lado;
}

public class Triangulo : Figura
{
    private readonly double _base;
    private readonly double _altura;
    public Triangulo(double baseT, double altura) : base("Triángulo")
    {
        _base = baseT;
        _altura = altura;
    }
    public override double Area() => _base * _altura / 2;
}

public static class Geometria
{
    public static double AreaTotal(IEnumerable<Figura> figuras)
    {
        double total = 0;
        foreach (Figura f in figuras) total += f.Area();
        return total;
    }

    public static Figura? Mayor(IEnumerable<Figura> figuras)
    {
        Figura? mayor = null;
        foreach (Figura f in figuras)
        {
            if (mayor == null || f.Area() > mayor.Area()) mayor = f;
        }
        return mayor;
    }
}
'''),
        predict=dict(
            code=r'''Animal a = new Perro();
Console.WriteLine(a.Habla());
Console.WriteLine(a.Come());
Console.WriteLine(((Perro)a).Come());

class Animal { public virtual string Habla() => "..."; public string Come() => "nam"; }
class Perro : Animal { public override string Habla() => "guau"; public new string Come() => "crunch"; }
''',
            options=["guau\ncrunch\ncrunch", "...\nnam\ncrunch", "guau\nnam\nnam", "guau\nnam\ncrunch"],
            correct=3,
            why="`override` hace que se use el método del objeto real (guau). `new` solo esconde el del padre: con una variable de tipo `Animal` se llama el del padre; tras convertir a `Perro`, el del hijo."),
        sabotage=dict(
            code=r'''var figuras = new List<Figura> { new Circulo(1), new Cuadrado(2), new Triangulo(4, 3) };
foreach (Figura f in figuras)
    Console.WriteLine(f.Describir());
Console.WriteLine($"Total: {Geometria.AreaTotal(figuras):F2}");
Console.WriteLine("Mayor: " + Geometria.Mayor(figuras)?.Nombre);

public abstract class Figura
{
    public string Nombre { get; }

    protected Figura(string nombre)
    {
        Nombre = nombre;
    }

    public abstract double Area();

    public string Describir() => $"{Nombre}: área {Area():F2}";
}

public class Circulo : Figura
{
    private readonly double _radio;
    public Circulo(double radio) : base("Círculo") { _radio = radio; }
    public override double Area() => Math.PI * _radio * _radio;
}

public class Cuadrado : Figura
{
    private readonly double _lado;
    public Cuadrado(double lado) : base("Cuadrado") { _lado = lado; }
    public override double Area() => _lado * _lado;
}

public class Triangulo : Figura
{
    private readonly double _base;
    private readonly double _altura;
    public Triangulo(double baseT, double altura) : base("Triángulo")
    {
        _base = baseT;
        _altura = altura;
    }
    public override double Area() => _base * _altura;
}

public static class Geometria
{
    public static double AreaTotal(IEnumerable<Figura> figuras)
    {
        double total = 0;
        foreach (Figura f in figuras) total += f.Area();
        return total;
    }

    public static Figura? Mayor(IEnumerable<Figura> figuras)
    {
        Figura? mayor = null;
        foreach (Figura f in figuras)
        {
            if (mayor == null || f.Area() >= mayor.Area()) mayor = f;
        }
        return mayor;
    }
}
''',
            story="El triángulo olvidó dividir entre 2 y la fábrica premia siempre a la última figura empatada. Los círculos protestan con razón.",
            bugs=2),
        hints=[
            "`Figura` guarda el nombre en su constructor `protected`; cada hija lo llama con `: base(\"...\")`. `Describir()` se escribe una sola vez en `Figura` y llama a `Area()`.",
            "`Area()` es abstracto: cada hija lo implementa con `override`. `Mayor` recorre las figuras recordando la mejor hasta el momento; empieza en `null`.",
            "Para dos decimales dentro de una interpolación: `{Area():F2}`.",
        ]),
    "6.1": dict(
        piece=dict(layer='Validación y errores', name='Registro civil', why='Rechaza entradas inválidas con excepciones claras en vez de dejar que se cuele basura.'),
        incident=dict(
            story='Soporte: el promedio de edades del reporte sale en 20 cuando debería ser 30. Nadie recibió ningún error, y ese es justo el problema.',
            log='Promedio: 20',
            code=r'''Console.WriteLine("Promedio: " + Validador.PromedioEdades(new[] { "20", "x", "40" }));

public static class Validador
{
    public static int EdadSegura(string texto)
    {
        try
        {
            return int.Parse(texto);
        }
        catch (Exception)
        {
            return 0;
        }
    }

    public static double PromedioEdades(IEnumerable<string> textos)
    {
        int suma = 0;
        int cuenta = 0;
        foreach (string t in textos)
        {
            suma += EdadSegura(t);
            cuenta++;
        }
        return (double)suma / cuenta;
    }
}
''',
            options=[
                'int.Parse no soporta texto que empiece con una letra y por eso devuelve 0 en todos los casos.',
                'La variable cuenta debería declararse antes que suma para que el promedio salga bien.',
                'El foreach recorre la lista dos veces y duplica los valores.',
                'El catch convierte el dato inválido en un 0 real, y ese 0 entra al promedio como si fuese una edad. Hay que devolver null (int?) o descartar el dato en vez de inventar un valor.',
            ],
            correct=3,
            why='Un valor centinela como 0 es indistinguible de un dato válido y contamina el cálculo en silencio. Devuelve int? (null si no se pudo leer) y suma solo las edades que existan: aquí daría (20 + 40) / 2 = 30.'),
        decide=dict(
            kind='tradeoff',
            q='Vas a leer un número que escribió una persona en un formulario. ¿Parse con try/catch o TryParse?',
            options=[
                'Parse dentro de try/catch: es el estilo oficial de C#.',
                'Parse sin try: si el dato es malo, que se caiga y se arregle.',
                'Convertir con Convert.ToInt32 dentro de un catch vacío para que nunca moleste.',
                'TryParse: un dato mal escrito es lo esperado en formularios, no una situación excepcional, y evitas el costo y el ruido de una excepción.',
            ],
            correct=3,
            why='Las excepciones se reservan para lo inesperado; la entrada inválida de una persona es lo más esperado del mundo, y TryParse devuelve false sin lanzar nada. Cambiaría a Parse con excepción cuando el dato venga de un sistema interno y un fallo signifique un bug.'),
        refactor=dict(
            story='El validador funciona, pero anida condiciones, atrapa Exception a ciegas y repite los límites de edad por todos lados.',
            code=r'''foreach (string t in new[] { "25", "abc", "200" })
{
    try
    {
        Console.WriteLine("Edad: " + Validador.LeerEdad(t));
    }
    catch (ArgumentException e)
    {
        Console.WriteLine($"\"{t}\" -> {e.Message}");
    }
}
Console.WriteLine("EdadSegura(\"xyz\") = " + (Validador.EdadSegura("xyz")?.ToString() ?? "null"));
Console.WriteLine("Promedio: " + Validador.PromedioEdades(new[] { "20", "x", "40" }));

public static class Validador
{
    public static int LeerEdad(string texto)
    {
        int edad;
        if (int.TryParse(texto, out edad))
        {
            if (edad >= 0)
            {
                if (edad <= 120)
                {
                    return edad;
                }
                else
                {
                    throw new ArgumentException("Edad fuera de rango");
                }
            }
            else
            {
                throw new ArgumentException("Edad fuera de rango");
            }
        }
        else
        {
            throw new ArgumentException("Edad inválida");
        }
    }

    public static int? EdadSegura(string texto)
    {
        try
        {
            int edad;
            if (!int.TryParse(texto, out edad)) return null;
            if (edad < 0 || edad > 120) return null;
            return edad;
        }
        catch (Exception)
        {
            return null;
        }
    }

    public static double? PromedioEdades(IEnumerable<string> textos)
    {
        int s = 0;
        int c = 0;
        foreach (string t in textos)
        {
            int? e = EdadSegura(t);
            if (e != null)
            {
                s = s + e.Value;
                c = c + 1;
            }
        }
        if (c == 0) return null;
        return (double)s / c;
    }
}
''',
            smells=[
                'LeerEdad anida tres if/else y repite el mismo mensaje de rango.',
                'EdadSegura duplica la validación y atrapa Exception en general.',
                'Los nombres s, c y e no dicen qué guardan.',
            ],
            rules=[
                ('Sin catch (Exception)', r"catch\s*\(\s*Exception", 0, 0),
                ('Sin else', r"\belse\b", 0, 0),
                ('El límite 120 aparece una sola vez', r"\b120\b", 0, 1),
            ],
            solution=r'''foreach (string t in new[] { "25", "abc", "200" })
{
    try
    {
        Console.WriteLine("Edad: " + Validador.LeerEdad(t));
    }
    catch (ArgumentException e)
    {
        Console.WriteLine($"\"{t}\" -> {e.Message}");
    }
}
Console.WriteLine("EdadSegura(\"xyz\") = " + (Validador.EdadSegura("xyz")?.ToString() ?? "null"));
Console.WriteLine("Promedio: " + Validador.PromedioEdades(new[] { "20", "x", "40" }));

public static class Validador
{
    public static int LeerEdad(string texto)
    {
        if (!int.TryParse(texto, out int edad)) throw new ArgumentException("Edad inválida");
        if (edad < 0 || edad > 120) throw new ArgumentException("Edad fuera de rango");
        return edad;
    }

    public static int? EdadSegura(string texto)
    {
        try
        {
            return LeerEdad(texto);
        }
        catch (ArgumentException)
        {
            return null;
        }
    }

    public static double? PromedioEdades(IEnumerable<string> textos)
    {
        int suma = 0;
        int cuenta = 0;
        foreach (string t in textos)
        {
            int? edad = EdadSegura(t);
            if (edad != null)
            {
                suma += edad.Value;
                cuenta++;
            }
        }
        if (cuenta == 0) return null;
        return (double)suma / cuenta;
    }
}
'''),
        predict=dict(
            code=r'''Console.WriteLine(F());

int F()
{
    try { return int.Parse("x"); }
    catch (FormatException) { Console.WriteLine("catch"); return -1; }
    finally { Console.WriteLine("finally"); }
}
''',
            options=["catch\n-1\nfinally", "finally\ncatch\n-1", "catch\nfinally\n-1", "catch\nfinally"],
            correct=2,
            why="El `finally` siempre se ejecuta, incluso si el `catch` ya va a hacer `return`. El orden es: `catch`, `finally` y por último `main` imprime el -1."),
        sabotage=dict(
            code=r'''foreach (string t in new[] { "25", "abc", "200" })
{
    try
    {
        Console.WriteLine("Edad: " + Validador.LeerEdad(t));
    }
    catch (ArgumentException e)
    {
        Console.WriteLine($"\"{t}\" -> {e.Message}");
    }
}
Console.WriteLine("EdadSegura(\"xyz\") = " + (Validador.EdadSegura("xyz")?.ToString() ?? "null"));
Console.WriteLine("Promedio: " + Validador.PromedioEdades(new[] { "20", "x", "40" }));

public static class Validador
{
    public static int LeerEdad(string texto)
    {
        if (!int.TryParse(texto, out int edad)) throw new ArgumentException("Edad inválida");
        if (edad < 0 || edad >= 120) throw new ArgumentException("Edad fuera de rango");
        return edad;
    }

    public static int? EdadSegura(string texto)
    {
        try
        {
            return LeerEdad(texto);
        }
        catch (ArgumentException)
        {
            return null;
        }
    }

    public static double? PromedioEdades(IEnumerable<string> textos)
    {
        int suma = 0;
        int cuenta = 0;
        foreach (string t in textos)
        {
            int? edad = EdadSegura(t);
            if (edad != null)
            {
                suma += edad.Value;
                cuenta++;
            }
        }
        return (double)suma / cuenta;
    }
}
''',
            story="El registro civil declaró a los de 120 años como 'fuera de rango' y, cuando nadie era válido, dividió entre cero con toda la confianza.",
            bugs=2),
        hints=[
            "`int.TryParse` convierte sin explotar y ya ignora los espacios de los extremos. Lanza el error con `throw new ArgumentException(\"mensaje\")`.",
            "`EdadSegura` envuelve a `LeerEdad` en un `try/catch` y devuelve `null` en el `catch`. `PromedioEdades` recorre la lista, usa `EdadSegura` y acumula solo las válidas.",
            "Cuidado: una edad de 0 es válida; compara con `!= null`, no con `> 0`.",
        ]),
    "6.2": dict(
        piece=dict(layer='Colecciones y consultas', name='Consultas LINQ', why='Filtra, transforma y agrupa colecciones con LINQ: el lenguaje de los reportes y los listados.'),
        incident=dict(
            story='Soporte: el reporte de palabras por longitud se cae apenas la lista trae dos palabras del mismo tamaño.',
            log='Unhandled exception. System.ArgumentException: An item with the same key has already been added. Key: 3\n   at System.Collections.Generic.Dictionary`2.TryInsert(TKey key, TValue value, InsertionBehavior behavior)\n   at System.Linq.Enumerable.ToDictionary[TSource,TKey,TElement](IEnumerable`1 source, Func`2 keySelector, Func`2 elementSelector)\n   at Consultas.ContarPorLongitud(IEnumerable`1 palabras) in main.cs:line 10\n   at Program.<Main>$(String[] args) in main.cs:line 2',
            code=r'''var palabras = new[] { "sol", "mar", "luna" };
var conteo = Consultas.ContarPorLongitud(palabras);
foreach (var par in conteo)
    Console.WriteLine($"{par.Key} letras: {par.Value}");

public static class Consultas
{
    public static Dictionary<int, int> ContarPorLongitud(IEnumerable<string> palabras)
    {
        return palabras.ToDictionary(p => p.Length, p => 1);
    }
}
''',
            options=[
                'ToDictionary no sirve con listas de texto; hay que armar el diccionario con un foreach y Add.',
                'La lista palabras es de solo lectura y no admite que se cree un diccionario a partir de ella.',
                'p.Length no es una clave válida: las claves de un diccionario deben ser de tipo string.',
                'ToDictionary exige claves únicas, y "sol" y "mar" miden lo mismo (3). Falta agrupar antes con GroupBy(p => p.Length) y contar cada grupo.',
            ],
            correct=3,
            why='Cada palabra intenta crear su propia entrada con la clave de su longitud y la segunda de tamaño 3 choca con la primera. Agrupa primero: palabras.GroupBy(p => p.Length).ToDictionary(g => g.Key, g => g.Count()).'),
        decide=dict(
            kind='tradeoff',
            q='Tienes que filtrar y ordenar una lista de unas 20 palabras para mostrarla en pantalla. ¿Cadena de LINQ o bucles foreach?',
            options=[
                'foreach siempre: LINQ es lento y nadie lo entiende.',
                'LINQ: con tan pocos datos el costo es insignificante y Where/Select/OrderBy se lee como la intención.',
                'Ordenar a mano con bucles anidados, para controlar cada comparación.',
                'Pasar todo a un arreglo de object y trabajar sin tipos, que es más rápido.',
            ],
            correct=1,
            why='Con volúmenes pequeños manda la claridad. Cambiaría a bucles solo si un perfilador mostrara que esa consulta es un camino caliente con millones de elementos.'),
        refactor=dict(
            story='Las consultas funcionan, pero parecen escritas en 2005: bucles, diccionarios a mano y variables de una letra.',
            code=r'''Console.WriteLine(string.Join(", ", Consultas.CuadradosDePares(new[] { 1, 2, 3, 4 })));
Console.WriteLine(string.Join(", ", Consultas.PalabrasLargas(new[] { "sol", "cielo", "luna" }, 4)));
Console.WriteLine(Consultas.ContarPorLongitud(new[] { "sol", "mar", "luna" }).Count);
Console.WriteLine(Consultas.PorInicial(new[] { "sol", "mar", "sal" }).Count);

public static class Consultas
{
    public static List<int> CuadradosDePares(IEnumerable<int> numeros)
    {
        var l = new List<int>();
        foreach (int n in numeros)
        {
            if (n % 2 == 0)
            {
                l.Add(n * n);
            }
        }
        return l;
    }

    public static List<string> PalabrasLargas(string[] palabras, int minimo)
    {
        var l = new List<string>();
        foreach (string p in palabras)
        {
            if (p.Length >= minimo)
            {
                l.Add(p.ToUpper());
            }
        }
        l.Sort();
        return l;
    }

    public static Dictionary<int, int> ContarPorLongitud(IEnumerable<string> palabras)
    {
        var d = new Dictionary<int, int>();
        foreach (string p in palabras)
        {
            if (d.ContainsKey(p.Length))
            {
                d[p.Length] = d[p.Length] + 1;
            }
            else
            {
                d[p.Length] = 1;
            }
        }
        return d;
    }

    public static Dictionary<char, List<string>> PorInicial(IEnumerable<string> palabras)
    {
        var d = new Dictionary<char, List<string>>();
        foreach (string p in palabras)
        {
            if (p.Length > 0)
            {
                char c = char.ToLower(p[0]);
                if (!d.ContainsKey(c))
                {
                    d[c] = new List<string>();
                }
                d[c].Add(p);
            }
        }
        foreach (char k in d.Keys)
        {
            d[k].Sort();
        }
        return d;
    }
}
''',
            smells=[
                'Cada consulta es un foreach con if anidados que solo filtra o transforma.',
                'Las variables l, d, c y k no explican qué guardan.',
                'Contar y agrupar se hace a mano con ContainsKey, cuando el lenguaje trae herramientas para eso.',
            ],
            rules=[
                ('Sin foreach', r"\bforeach\b", 0, 0),
                ('Sin nombres de una letra (l, d, c, k)', r"\b[ldck]\b", 0, 0),
                ('Usa LINQ (Where, Select, GroupBy, OrderBy)', r"\.(Where|Select|GroupBy|OrderBy)\(", 6, 99),
            ],
            solution=r'''Console.WriteLine(string.Join(", ", Consultas.CuadradosDePares(new[] { 1, 2, 3, 4 })));
Console.WriteLine(string.Join(", ", Consultas.PalabrasLargas(new[] { "sol", "cielo", "luna" }, 4)));
Console.WriteLine(Consultas.ContarPorLongitud(new[] { "sol", "mar", "luna" }).Count);
Console.WriteLine(Consultas.PorInicial(new[] { "sol", "mar", "sal" }).Count);

public static class Consultas
{
    public static List<int> CuadradosDePares(IEnumerable<int> numeros)
    {
        return numeros.Where(n => n % 2 == 0).Select(n => n * n).ToList();
    }

    public static List<string> PalabrasLargas(string[] palabras, int minimo)
    {
        return palabras
            .Where(p => p.Length >= minimo)
            .Select(p => p.ToUpper())
            .OrderBy(p => p)
            .ToList();
    }

    public static Dictionary<int, int> ContarPorLongitud(IEnumerable<string> palabras)
    {
        return palabras.GroupBy(p => p.Length).ToDictionary(g => g.Key, g => g.Count());
    }

    public static Dictionary<char, List<string>> PorInicial(IEnumerable<string> palabras)
    {
        return palabras
            .Where(p => p.Length > 0)
            .GroupBy(p => char.ToLower(p[0]))
            .ToDictionary(g => g.Key, g => g.OrderBy(p => p).ToList());
    }
}
'''),
        predict=dict(
            code=r'''var nums = new List<int> { 1, 2, 3 };
var q = nums.Where(n => n > 1);
nums.Add(4);
Console.WriteLine(q.Count());
var r = nums.Where(n => n > 1).ToList();
nums.Add(5);
Console.WriteLine(r.Count);
''',
            options=["2\n3", "3\n4", "2\n4", "3\n3"],
            correct=3,
            why="LINQ es perezoso: `q` no se evalúa hasta `Count()`, y para entonces ya incluye el 4 (3 elementos). `ToList()` en cambio toma una foto en ese momento, y el 5 llega tarde."),
        sabotage=dict(
            code=r'''Console.WriteLine(string.Join(", ", Consultas.CuadradosDePares(new[] { 1, 2, 3, 4 })));
Console.WriteLine(string.Join(", ", Consultas.PalabrasLargas(new[] { "sol", "cielo", "luna" }, 4)));
foreach (var par in Consultas.ContarPorLongitud(new[] { "sol", "mar", "luna" }))
    Console.WriteLine($"{par.Key} letras: {par.Value}");
foreach (var par in Consultas.PorInicial(new[] { "sol", "mar", "sal", "mono" }))
    Console.WriteLine($"{par.Key}: {string.Join(", ", par.Value)}");

public static class Consultas
{
    public static List<int> CuadradosDePares(IEnumerable<int> numeros)
    {
        return numeros.Where(n => n % 2 == 1).Select(n => n * n).ToList();
    }

    public static List<string> PalabrasLargas(string[] palabras, int minimo)
    {
        return palabras
            .Where(p => p.Length >= minimo)
            .Select(p => p.ToUpper())
            .OrderBy(p => p)
            .ToList();
    }

    public static Dictionary<int, int> ContarPorLongitud(IEnumerable<string> palabras)
    {
        return palabras.GroupBy(p => p.Length).ToDictionary(g => g.Key, g => g.Count());
    }

    public static Dictionary<char, List<string>> PorInicial(IEnumerable<string> palabras)
    {
        return palabras
            .Where(p => p.Length > 0)
            .GroupBy(p => p[0])
            .ToDictionary(g => g.Key, g => g.OrderBy(p => p).ToList());
    }
}
''',
            story="El filtro se quedó con los números impares y las mayúsculas fundaron su propio barrio aparte. Las consultas devuelven lo contrario de lo pedido.",
            bugs=2),
        hints=[
            "Piensa cada consulta como una tubería: `Where` filtra, `Select` transforma, `OrderBy` ordena y `ToList()` materializa el resultado.",
            "`ContarPorLongitud` y `PorInicial` usan `GroupBy` y luego `ToDictionary(g => g.Key, g => ...)`. En `PorInicial`, filtra primero las palabras vacías para no fallar con `p[0]`.",
            "El grupo `g` es una colección: `g.Count()` para contar o `g.OrderBy(p => p).ToList()` para ordenar sus palabras.",
        ]),
    "7.1": dict(
        piece=dict(layer='Modelo de dominio', name='Productos y niveles', why='Modela datos inmutables con records y enums, y maneja el null sin sorpresas.'),
        incident=dict(
            story='Soporte: la página del producto más caro se cae con un error cuando el inventario trae un hueco sin producto.',
            log='Unhandled exception. System.NullReferenceException: Object reference not set to an instance of an object.\n   at Inventario.<>c.<MasCaro>b__0_0(Producto p) in main.cs:line 10\n   at System.Linq.Enumerable.OrderedIterator`2.TryGetFirst(Boolean& found)\n   at System.Linq.Enumerable.FirstOrDefault[TSource](IEnumerable`1 source)\n   at Inventario.MasCaro(IEnumerable`1 productos) in main.cs:line 10\n   at Program.<Main>$(String[] args) in main.cs:line 2',
            code=r'''var lista = new Producto?[] { new Producto("Mouse", 100m), null, new Producto("Cable", 5m) };
Console.WriteLine(Inventario.MasCaro(lista));

public record Producto(string Nombre, decimal Precio);

public static class Inventario
{
    public static Producto? MasCaro(IEnumerable<Producto?> productos)
    {
        return productos.OrderByDescending(p => p!.Precio).FirstOrDefault();
    }
}
''',
            options=[
                'Producto debería ser una clase y no un record, porque los records no admiten elementos null en una lista.',
                'OrderByDescending no sabe ordenar decimales; habría que convertir el precio a int.',
                'La lambda p => p!.Precio asume que ningún elemento es null, y el signo ! solo calla al compilador, no al programa en marcha. Hay que descartar los null con Where(p => p != null) antes de ordenar.',
                'FirstOrDefault devuelve null cuando la lista no estaba ordenada, y eso rompe el programa.',
            ],
            correct=2,
            why='La lista trae un null y la lambda intenta leer su Precio. El operador ! no protege nada en ejecución. Filtra antes: productos.Where(p => p != null).OrderByDescending(p => p!.Precio).FirstOrDefault().'),
        decide=dict(
            kind='edge',
            q='MasCaro recibe una lista vacía o con solo null. ¿Qué devuelve?',
            options=[
                'Un Producto? null: la firma ya avisa que puede no haber resultado y quien llama lo maneja con ?. o ??.',
                'Un Producto con nombre vacío y precio 0, para que nunca sea null.',
                'Lanza una excepción siempre: sin productos el programa no tiene sentido.',
                'Devuelve el primer elemento de la lista tal cual, aunque sea null, y que cada quien se las arregle.',
            ],
            correct=0,
            why='El tipo Producto? documenta que el resultado puede faltar y el compilador obliga a quien llama a decidir qué hacer. Cambiaría a lanzar una excepción si el sistema garantizara que siempre hay productos y su ausencia fuera un bug.'),
        refactor=dict(
            story='El inventario funciona, pero esconde cuatro condiciones dentro de else y nombres que no dicen nada.',
            code=r'''Console.WriteLine(Inventario.Clasificar(7));
Console.WriteLine(Inventario.NombreSeguro(null));
Console.WriteLine(Inventario.ConDescuento(new Producto("Mouse", 100m), 10m));
Console.WriteLine(Inventario.MasCaro(new Producto?[] { null, new Producto("Cable", 5m) }));

public record Producto(string Nombre, decimal Precio);

public enum Nivel { Bajo, Medio, Alto }

public static class Inventario
{
    public static Nivel Clasificar(int cantidad)
    {
        if (cantidad < 10)
        {
            return Nivel.Bajo;
        }
        else
        {
            if (cantidad < 50)
            {
                return Nivel.Medio;
            }
            else
            {
                return Nivel.Alto;
            }
        }
    }

    public static string NombreSeguro(Producto? p)
    {
        if (p == null)
        {
            return "Sin producto";
        }
        else
        {
            return p.Nombre;
        }
    }

    public static Producto ConDescuento(Producto p, decimal x)
    {
        if (x < 0 || x > 100)
        {
            throw new ArgumentException("Porcentaje inválido");
        }
        else
        {
            decimal nuevo = p.Precio - p.Precio * x / 100m;
            return new Producto(p.Nombre, nuevo);
        }
    }

    public static Producto? MasCaro(IEnumerable<Producto?> lista)
    {
        Producto? m = null;
        foreach (var e in lista)
        {
            if (e != null)
            {
                if (m == null)
                {
                    m = e;
                }
                else
                {
                    if (e.Precio > m.Precio)
                    {
                        m = e;
                    }
                }
            }
        }
        return m;
    }
}
''',
            smells=[
                'Los else y los bloques anidados esconden decisiones que son de una sola línea.',
                'Las variables x, m y e no dicen qué representan.',
                'Preguntar por null con un if completo, cuando el lenguaje trae operadores para eso.',
            ],
            rules=[
                ('Sin else', r"\belse\b", 0, 0),
                ('Sin nombres de una letra (x, m, e)', r"\b[xme]\b", 0, 0),
                ('Usa ?. o ?? para el null', r"\?\.|\?\?", 1, 99),
            ],
            solution=r'''Console.WriteLine(Inventario.Clasificar(7));
Console.WriteLine(Inventario.NombreSeguro(null));
Console.WriteLine(Inventario.ConDescuento(new Producto("Mouse", 100m), 10m));
Console.WriteLine(Inventario.MasCaro(new Producto?[] { null, new Producto("Cable", 5m) }));

public record Producto(string Nombre, decimal Precio);

public enum Nivel { Bajo, Medio, Alto }

public static class Inventario
{
    public static Nivel Clasificar(int cantidad) => cantidad switch
    {
        < 10 => Nivel.Bajo,
        < 50 => Nivel.Medio,
        _ => Nivel.Alto,
    };

    public static string NombreSeguro(Producto? p) => p?.Nombre ?? "Sin producto";

    public static Producto ConDescuento(Producto p, decimal porcentaje)
    {
        if (porcentaje < 0 || porcentaje > 100) throw new ArgumentException("Porcentaje inválido");
        return p with { Precio = p.Precio - p.Precio * porcentaje / 100m };
    }

    public static Producto? MasCaro(IEnumerable<Producto?> productos)
    {
        Producto? mejor = null;
        foreach (Producto? p in productos)
        {
            if (p != null && (mejor == null || p.Precio > mejor.Precio)) mejor = p;
        }
        return mejor;
    }
}
'''),
        predict=dict(
            code=r'''var a = new Prod("x", 5m);
var b = a with { Precio = 9m };
Console.WriteLine(a);
Console.WriteLine(b == a);
string? s = null;
Console.WriteLine(s?.Length ?? -1);

record Prod(string Nombre, decimal Precio);
''',
            options=["Prod { Nombre = x, Precio = 5 }\nFalse\n-1", "Prod { Nombre = x, Precio = 9 }\nFalse\n-1", "Prod { Nombre = x, Precio = 5 }\nTrue\n-1", "Prod { Nombre = x, Precio = 5 }\nFalse\n0"],
            correct=0,
            why="`with` crea una copia y deja el original intacto, por eso `a` sigue valiendo 5. Los records se comparan por valor (9 es distinto de 5) y `s?.Length` sobre `null` da `null`, que `??` convierte en -1."),
        sabotage=dict(
            code=r'''var mouse = new Producto("Mouse", 100m);
Console.WriteLine(Inventario.ConDescuento(mouse, 10m));
Console.WriteLine(Inventario.NombreSeguro(null));
Console.WriteLine(Inventario.Clasificar(7));
Console.WriteLine(Inventario.MasCaro(new Producto?[] { null, mouse, new Producto("Cable", 5m) }));

public record Producto(string Nombre, decimal Precio);

public enum Nivel { Bajo, Medio, Alto }

public static class Inventario
{
    public static Nivel Clasificar(int cantidad) => cantidad switch
    {
        < 10 => Nivel.Bajo,
        <= 50 => Nivel.Medio,
        _ => Nivel.Alto,
    };

    public static string NombreSeguro(Producto? p) => p?.Nombre ?? "Sin producto";

    public static Producto ConDescuento(Producto p, decimal porcentaje)
    {
        if (porcentaje < 0) throw new ArgumentException("Porcentaje inválido");
        return p with { Precio = p.Precio - p.Precio * porcentaje / 100m };
    }

    public static Producto? MasCaro(IEnumerable<Producto?> productos)
    {
        Producto? mejor = null;
        foreach (Producto? p in productos)
        {
            if (p != null && (mejor == null || p.Precio > mejor.Precio)) mejor = p;
        }
        return mejor;
    }
}
''',
            story="El inventario acepta descuentos del 500 % y manda al nivel Medio a las bodegas que tienen exactamente 50 unidades.",
            bugs=2),
        hints=[
            "El `switch` de expresión con patrones relacionales (`< 10 => ...`) encaja con `Clasificar`. Con `?.` y `??` resuelves `NombreSeguro` en una línea.",
            "`ConDescuento` valida el rango del porcentaje y devuelve una copia con `p with { Precio = ... }`: el original no cambia. `MasCaro` recorre la lista ignorando los `null` y recordando el mejor.",
            "El precio rebajado es `precio - precio * porcentaje / 100m`.",
        ]),
    "7.2": dict(
        piece=dict(layer='Servicios asíncronos', name='Directorio de usuarios', why='Atiende varias consultas a la vez con async/await sin bloquear el servidor.'),
        incident=dict(
            story='Soporte: la pantalla de perfil muestra un texto técnico incomprensible (AsyncStateMachineBox...) en lugar del nombre del usuario.',
            log='System.Runtime.CompilerServices.AsyncTaskMethodBuilder`1+AsyncStateMachineBox`1[System.String,Servicio+<NombreDeAsync>d__0]',
            code=r'''Console.WriteLine(Servicio.NombreDeAsync(1));

public static class Servicio
{
    public static async Task<string> NombreDeAsync(int id)
    {
        await Task.Delay(100);
        return id == 1 ? "Ana" : "desconocido";
    }
}
''',
            options=[
                'Falta un await al llamar al método: sin él, WriteLine recibe el objeto Task (la promesa del resultado) y no el texto que contendrá. Hay que escribir Console.WriteLine(await Servicio.NombreDeAsync(1)).',
                'El método debería devolver string en vez de Task<string>, porque Task solo sirve para void.',
                'Task.Delay(100) cambia el tipo del valor de retorno a Task.',
                'WriteLine no sabe imprimir un string cuando viene de un método async.',
            ],
            correct=0,
            why='Un método async devuelve un Task: es la promesa del resultado, no el resultado. Sin await, imprimes el Task mismo (y ni siquiera esperas a que termine). Con await obtienes el valor y propagas los errores.'),
        decide=dict(
            kind='edge',
            q='Necesitas el nombre de 20 usuarios y cada consulta tarda 100 ms. Si fallan algunos ids, ¿cómo las lanzas?',
            options=[
                'Una por una con await dentro de un foreach: simple y siempre ordenado, aunque tarde unos 2 segundos.',
                'Todas a la vez con Task.WhenAll, y atrapas la falla de cada una dentro de su propia tarea (como NombreDeAsync, que devuelve "desconocido") para que una id mala no tire a las demás.',
                'Con Task.Run y .Result para esperar a cada una, así no necesitas async.',
                'Con async void para que corran en segundo plano sin que nadie las espere.',
            ],
            correct=1,
            why='Las consultas son independientes, así que en paralelo tardan cerca de 100 ms. Atrapar el error dentro de cada tarea evita que WhenAll lance una excepción por una sola id mala. Cambiaría a secuencial si el servicio limitara las peticiones simultáneas o si importara el orden de los efectos.'),
        refactor=dict(
            story='Los servicios asíncronos funcionan, pero consultan los ids uno por uno, atrapan Exception a ciegas y se llenan de else.',
            code=r'''Console.WriteLine(await Servicio.NombreDeAsync(1));
Console.WriteLine(await Servicio.NombreDeAsync(9));
Console.WriteLine(string.Join(", ", await Servicio.NombresDeVariosAsync(new[] { 2, 9, 1 })));

public static class Servicio
{
    public static async Task EsperarAsync(int ms)
    {
        await Task.Delay(ms);
    }

    public static async Task<string> ObtenerUsuarioAsync(int id)
    {
        await Task.Delay(100);
        if (id == 1)
        {
            return "Ana";
        }
        else if (id == 2)
        {
            return "Luis";
        }
        else
        {
            throw new KeyNotFoundException("Usuario no encontrado");
        }
    }

    public static async Task<string> NombreDeAsync(int id)
    {
        try
        {
            return await ObtenerUsuarioAsync(id);
        }
        catch (Exception)
        {
            return "desconocido";
        }
    }

    public static async Task<string[]> NombresDeVariosAsync(int[] ids)
    {
        var tareas = new List<Task<string>>();
        foreach (int id in ids)
        {
            Task<string> t = NombreDeAsync(id);
            tareas.Add(t);
        }
        string[] r = await Task.WhenAll(tareas);
        return r;
    }
}
''',
            smells=[
                'NombresDeVariosAsync arma la lista de tareas a mano, con variables t y r que no dicen nada.',
                'NombreDeAsync atrapa Exception, que esconde errores que no son de usuario inexistente.',
                'ObtenerUsuarioAsync encadena if / else if / else en lugar de una expresión switch.',
            ],
            rules=[
                ('Usa switch en lugar de if / else if', r"\bswitch\b", 1, 2),
                ('Sin catch (Exception)', r"catch\s*\(\s*Exception", 0, 0),
                ('Sin else', r"\belse\b", 0, 0),
            ],
            solution=r'''Console.WriteLine(await Servicio.NombreDeAsync(1));
Console.WriteLine(await Servicio.NombreDeAsync(9));
Console.WriteLine(string.Join(", ", await Servicio.NombresDeVariosAsync(new[] { 2, 9, 1 })));

public static class Servicio
{
    public static async Task EsperarAsync(int ms)
    {
        await Task.Delay(ms);
    }

    public static async Task<string> ObtenerUsuarioAsync(int id)
    {
        await Task.Delay(100);
        return id switch
        {
            1 => "Ana",
            2 => "Luis",
            _ => throw new KeyNotFoundException("Usuario no encontrado"),
        };
    }

    public static async Task<string> NombreDeAsync(int id)
    {
        try
        {
            return await ObtenerUsuarioAsync(id);
        }
        catch (KeyNotFoundException)
        {
            return "desconocido";
        }
    }

    public static async Task<string[]> NombresDeVariosAsync(int[] ids)
    {
        var tareas = ids.Select(id => NombreDeAsync(id)).ToList();
        return await Task.WhenAll(tareas);
    }
}
'''),
        predict=dict(
            code=r'''var t = Tarea();
Console.WriteLine("1");
Console.WriteLine(await t);
Console.WriteLine("3");

async Task<string> Tarea()
{
    Console.WriteLine("0");
    await Task.Delay(50);
    return "2";
}
''',
            options=["1\n0\n2\n3", "0\n2\n1\n3", "0\n1\n2\n3", "1\n2\n0\n3"],
            correct=2,
            why="Un método `async` corre de forma normal hasta su primer `await`, así que imprime 0 apenas lo llamas. Mientras espera, `main` sigue con el 1, y recién después `await t` entrega el 2."),
        sabotage=dict(
            code=r'''Console.WriteLine(await Servicio.NombreDeAsync(1));
Console.WriteLine(await Servicio.NombreDeAsync(9));
Console.WriteLine(string.Join(", ", await Servicio.NombresDeVariosAsync(new[] { 2, 9, 1 })));

public static class Servicio
{
    public static async Task EsperarAsync(int ms)
    {
        await Task.Delay(ms);
    }

    public static async Task<string> ObtenerUsuarioAsync(int id)
    {
        await Task.Delay(10);
        return id switch
        {
            1 => "Ana",
            2 => "Luis",
            _ => throw new KeyNotFoundException("Usuario no encontrado"),
        };
    }

    public static async Task<string> NombreDeAsync(int id)
    {
        try
        {
            return await ObtenerUsuarioAsync(id);
        }
        catch (KeyNotFoundException)
        {
            return "desconocido";
        }
    }

    public static async Task<string[]> NombresDeVariosAsync(int[] ids)
    {
        var nombres = new List<string>();
        foreach (int id in ids) nombres.Add(await NombreDeAsync(id));
        return nombres.ToArray();
    }
}
''',
            story="El servicio atiende de uno en uno y con prisa de más: la cola da la vuelta a la manzana y la espera de 100 ms se encogió a 10.",
            bugs=2),
        hints=[
            "`async Task<string>` permite usar `await` dentro; `Task.Delay(ms)` es la espera que no bloquea.",
            "Para consultar a todos a la vez no pongas `await` dentro de un `foreach`: crea primero todas las tareas (con `Select`) y luego espéralas juntas.",
            "`await Task.WhenAll(tareas)` espera a todas y entrega los resultados en el orden de las tareas.",
        ]),
    "8.1": dict(
        piece=dict(layer='Colecciones y consultas', name='Pila genérica', why='Un contenedor reutilizable para cualquier tipo de dato, sin copiar y pegar código.'),
        incident=dict(
            story='Soporte: el botón "deshacer" tira un error con un mensaje de índice cuando el historial ya está vacío.',
            log="escribir\nUnhandled exception. System.ArgumentOutOfRangeException: Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')\n   at System.Collections.Generic.List`1.get_Item(Int32 index)\n   at Pila`1.Pop() in main.cs:line 14\n   at Program.<Main>$(String[] args) in main.cs:line 4",
            code=r'''var historial = new Pila<string>();
historial.Push("escribir");
Console.WriteLine(historial.Pop());
Console.WriteLine(historial.Pop());

public class Pila<T>
{
    private readonly List<T> _items = new();

    public void Push(T item) => _items.Add(item);

    public T Pop()
    {
        T cima = _items[_items.Count - 1];
        _items.RemoveAt(_items.Count - 1);
        return cima;
    }
}
''',
            options=[
                'Push debería insertar al inicio de la lista y no al final.',
                'La lista _items está marcada readonly y por eso no se puede vaciar.',
                'Pop no comprueba si la pila está vacía: con Count = 0 el índice -1 no existe y se lanza ArgumentOutOfRangeException con un mensaje que no habla de pilas. Hay que validar y lanzar InvalidOperationException("La pila está vacía") o devolver un resultado seguro.',
                'T cima necesita ser nullable para poder sacar el último elemento de una lista.',
            ],
            correct=2,
            why='El caso límite (pila vacía) no está contemplado, y el error que sale es de una lista interna, no de la pila. Comprueba _items.Count == 0 y lanza una excepción con mensaje propio, o añade un TryPop que devuelva false.'),
        decide=dict(
            kind='tradeoff',
            q='Necesitas una función que filtre colecciones de cualquier tipo con una condición cualquiera. ¿Cómo la declaras?',
            options=[
                'Una versión por cada tipo (FiltrarInt, FiltrarString, ...): más explícito y fácil de buscar.',
                'Un método genérico Filtrar<T>(IEnumerable<T>, Func<T, bool>): una sola implementación que sirve para todos los tipos y la condición viaja como lambda.',
                'Un método que recibe y devuelve object, y que cada quien convierta el resultado.',
                'Un método con un parámetro string que nombra la condición ("par", "impar", ...) y un switch por dentro.',
            ],
            correct=1,
            why='Un método genérico evita copiar y pegar la misma lógica y conserva el tipo (sin conversiones). Cambiaría a la versión por tipo solo si cada tipo necesitara comportamiento distinto, o a LINQ Where si no necesitas una función propia.'),
        refactor=dict(
            story='Los genéricos funcionan, pero cada método repite su propio bucle y la pila usa else y nombres de una letra.',
            code=r'''var pila = new Pila<string>();
pila.Push("a");
pila.Push("b");
Console.WriteLine(pila.Pop() + " " + pila.Peek() + " " + pila.Count);
Console.WriteLine(string.Join(", ", Funciones.Filtrar(new[] { 1, 2, 3, 4, 5 }, n => n % 2 == 1)));
Console.WriteLine(Funciones.Contar(new[] { "sol", "luna", "mar" }, s => s.Length == 3));
Console.WriteLine(string.Join(", ", Funciones.Mapear(new[] { "sol", "luna" }, s => s.Length)));
Console.WriteLine(Funciones.Mayor(new[] { "sol", "cielo", "mar" }, s => s.Length));

public class Pila<T>
{
    private readonly List<T> _items = new();

    public int Count => _items.Count;

    public void Push(T item) => _items.Add(item);

    public T Peek()
    {
        if (_items.Count == 0)
        {
            throw new InvalidOperationException("La pila está vacía");
        }
        else
        {
            return _items[_items.Count - 1];
        }
    }

    public T Pop()
    {
        if (_items.Count == 0)
        {
            throw new InvalidOperationException("La pila está vacía");
        }
        else
        {
            T cima = _items[_items.Count - 1];
            _items.RemoveAt(_items.Count - 1);
            return cima;
        }
    }
}

public static class Funciones
{
    public static List<T> Filtrar<T>(IEnumerable<T> items, Func<T, bool> condicion)
    {
        var resultado = new List<T>();
        foreach (T item in items)
        {
            if (condicion(item)) resultado.Add(item);
        }
        return resultado;
    }

    public static int Contar<T>(IEnumerable<T> items, Func<T, bool> condicion)
    {
        int x = 0;
        foreach (T item in items)
        {
            if (condicion(item)) x++;
        }
        return x;
    }

    public static List<R> Mapear<T, R>(IEnumerable<T> items, Func<T, R> transformar)
    {
        var resultado = new List<R>();
        foreach (T item in items) resultado.Add(transformar(item));
        return resultado;
    }

    public static T Mayor<T>(IEnumerable<T> items, Func<T, int> puntaje)
    {
        bool h = false;
        T mejor = default!;
        int m = 0;
        foreach (T item in items)
        {
            int p = puntaje(item);
            if (!h || p > m)
            {
                mejor = item;
                m = p;
                h = true;
            }
        }
        if (!h) throw new InvalidOperationException("Sin elementos");
        return mejor;
    }
}
''',
            smells=[
                'Peek y Pop repiten la misma validación de pila vacía, con else después del throw.',
                'Contar copia el bucle de Filtrar en vez de reutilizarlo.',
                'Las variables x, h y m no dicen qué guardan.',
            ],
            rules=[
                ('Sin else', r"\belse\b", 0, 0),
                ('Contar reutiliza Filtrar', r"\bFiltrar\(", 2, 3),
                ('Sin variables x, h, m', r"\b(?:int|bool)\s+[xhm]\b", 0, 0),
            ],
            solution=r'''var pila = new Pila<string>();
pila.Push("a");
pila.Push("b");
Console.WriteLine(pila.Pop() + " " + pila.Peek() + " " + pila.Count);
Console.WriteLine(string.Join(", ", Funciones.Filtrar(new[] { 1, 2, 3, 4, 5 }, n => n % 2 == 1)));
Console.WriteLine(Funciones.Contar(new[] { "sol", "luna", "mar" }, s => s.Length == 3));
Console.WriteLine(string.Join(", ", Funciones.Mapear(new[] { "sol", "luna" }, s => s.Length)));
Console.WriteLine(Funciones.Mayor(new[] { "sol", "cielo", "mar" }, s => s.Length));

public class Pila<T>
{
    private readonly List<T> _items = new();

    public int Count => _items.Count;

    public void Push(T item) => _items.Add(item);

    public T Peek()
    {
        if (_items.Count == 0) throw new InvalidOperationException("La pila está vacía");
        return _items[_items.Count - 1];
    }

    public T Pop()
    {
        T cima = Peek();
        _items.RemoveAt(_items.Count - 1);
        return cima;
    }
}

public static class Funciones
{
    public static List<T> Filtrar<T>(IEnumerable<T> items, Func<T, bool> condicion)
    {
        var resultado = new List<T>();
        foreach (T item in items)
        {
            if (condicion(item)) resultado.Add(item);
        }
        return resultado;
    }

    public static int Contar<T>(IEnumerable<T> items, Func<T, bool> condicion)
    {
        return Filtrar(items, condicion).Count;
    }

    public static List<R> Mapear<T, R>(IEnumerable<T> items, Func<T, R> transformar)
    {
        var resultado = new List<R>();
        foreach (T item in items) resultado.Add(transformar(item));
        return resultado;
    }

    public static T Mayor<T>(IEnumerable<T> items, Func<T, int> puntaje)
    {
        bool hay = false;
        T mejor = default!;
        int mejorPuntaje = 0;
        foreach (T item in items)
        {
            int p = puntaje(item);
            if (!hay || p > mejorPuntaje)
            {
                mejor = item;
                mejorPuntaje = p;
                hay = true;
            }
        }
        if (!hay) throw new InvalidOperationException("Sin elementos");
        return mejor;
    }
}
'''),
        predict=dict(
            code=r'''Console.WriteLine(Mayor(3, 7));
Console.WriteLine(Mayor("pera", "manzana"));
Console.WriteLine(Mayor('a', 'z'));

T Mayor<T>(T a, T b) where T : IComparable<T> => a.CompareTo(b) >= 0 ? a : b;
''',
            options=["3\npera\nz", "7\nmanzana\nz", "7\npera\na", "7\npera\nz"],
            correct=3,
            why="Un solo método genérico sirve para `int`, `string` y `char`, siempre que el tipo sea comparable. Alfabéticamente \"pera\" va después de \"manzana\", y 'z' después de 'a'."),
        sabotage=dict(
            code=r'''var pila = new Pila<string>();
pila.Push("a");
pila.Push("b");
Console.WriteLine(pila.Pop() + " " + pila.Peek() + " " + pila.Count);
Console.WriteLine(string.Join(", ", Funciones.Filtrar(new[] { 1, 2, 3, 4, 5 }, n => n % 2 == 1)));
Console.WriteLine(Funciones.Contar(new[] { "sol", "luna", "mar" }, s => s.Length == 3));
Console.WriteLine(string.Join(", ", Funciones.Mapear(new[] { "sol", "luna" }, s => s.Length)));
Console.WriteLine(Funciones.Mayor(new[] { "sol", "cielo", "mar" }, s => s.Length));

public class Pila<T>
{
    private readonly List<T> _items = new();

    public int Count => _items.Count;

    public void Push(T item) => _items.Add(item);

    public T Peek()
    {
        if (_items.Count == 0) throw new InvalidOperationException("La pila está vacía");
        return _items[_items.Count - 1];
    }

    public T Pop()
    {
        T cima = Peek();
        _items.RemoveAt(_items.Count - 1);
        return cima;
    }
}

public static class Funciones
{
    public static List<T> Filtrar<T>(IEnumerable<T> items, Func<T, bool> condicion)
    {
        var resultado = new List<T>();
        foreach (T item in items)
        {
            if (condicion(item)) resultado.Add(item);
        }
        return resultado;
    }

    public static int Contar<T>(IEnumerable<T> items, Func<T, bool> condicion)
    {
        int cuenta = 0;
        foreach (T item in items)
        {
            if (condicion(item)) cuenta++;
        }
        return cuenta;
    }

    public static List<R> Mapear<T, R>(IEnumerable<T> items, Func<T, R> transformar)
    {
        var resultado = new List<R>();
        foreach (T item in items) resultado.Insert(0, transformar(item));
        return resultado;
    }

    public static T Mayor<T>(IEnumerable<T> items, Func<T, int> puntaje)
    {
        bool hay = false;
        T mejor = default!;
        int mejorPuntaje = 0;
        foreach (T item in items)
        {
            int p = puntaje(item);
            if (!hay || p >= mejorPuntaje)
            {
                mejor = item;
                mejorPuntaje = p;
                hay = true;
            }
        }
        if (!hay) throw new InvalidOperationException("Sin elementos");
        return mejor;
    }
}
''',
            story="Mapear devuelve todo al revés y el torneo premia siempre al último empatado. Los genéricos funcionan con cualquier tipo, ¡pero no con ese criterio!",
            bugs=2),
        hints=[
            "Una clase genérica usa un parámetro de tipo `T` en vez de un tipo fijo. La pila puede apoyarse en una `List<T>` privada: la cima es el último elemento.",
            "`Pop` puede reutilizar `Peek` (que valida que no esté vacía). Cada función de `Funciones` recorre con `foreach` y llama a la función recibida: `condicion(item)`, `transformar(item)`, `puntaje(item)`.",
            "En `Mayor` necesitas saber si ya viste algún elemento (una variable `bool`) para no comparar contra un valor inventado.",
        ]),
    "8.2": dict(
        piece=dict(layer='API/Endpoints', name='API de productos', why='Recibe peticiones, las dirige a la lógica y responde con códigos de estado, como un backend de verdad.'),
        incident=dict(
            story='Soporte: después de borrar un producto y crear dos nuevos, la tienda tiene dos productos con el mismo Id y el DELETE borra el que no era.',
            log='2: Mouse\n2: Monitor\n3: Cable',
            code=r'''var tienda = new Tienda();
tienda.Eliminar(1);
tienda.Crear("Monitor");
tienda.Crear("Cable");
foreach (var p in tienda.Productos)
    Console.WriteLine($"{p.Id}: {p.Nombre}");

public record Producto(int Id, string Nombre);

public class Tienda
{
    private readonly List<Producto> _productos = new()
    {
        new Producto(1, "Teclado"),
        new Producto(2, "Mouse"),
    };

    public IReadOnlyList<Producto> Productos => _productos;

    public void Eliminar(int id) => _productos.RemoveAll(p => p.Id == id);

    public void Crear(string nombre) => _productos.Add(new Producto(_productos.Count + 1, nombre));
}
''',
            options=[
                'RemoveAll no debería usarse con records, porque los compara por referencia.',
                'Producto debería ser una clase y no un record para poder tener Ids únicos.',
                'IReadOnlyList impide que Crear agregue productos y por eso se duplican.',
                'El nuevo Id se calcula como Count + 1, y al borrar un producto el Count baja y ese número ya existe. Hace falta un contador propio (_siguienteId++) que nunca retroceda.',
            ],
            correct=3,
            why='Count + 1 asume que los Ids son 1..N sin huecos; al borrar el 1, el siguiente "nuevo" recibe el 2, que ya existía. Usa un campo private int _siguienteId = 3; y asigna _siguienteId++ en cada alta.'),
        decide=dict(
            kind='edge',
            q='Un DELETE llega para un producto que no existe (por ejemplo /productos/99). ¿Qué responde tu API?',
            options=[
                '404 No encontrado: el recurso pedido no existe y el cliente necesita saberlo.',
                '200 OK con un mensaje de éxito, porque el resultado final (que no exista) es el deseado.',
                '500 Error del servidor: algo debió salir mal en el sistema.',
                '204 sin contenido y sin mirar nada, para no revelar qué productos existen.',
            ],
            correct=0,
            why='404 le dice al cliente con claridad que no hay nada con ese id (puede que se equivocó de número) y es lo que espera cualquier cliente de una API REST. Algunos sistemas prefieren un DELETE idempotente que responde 204 aunque no exista; cambiaría a eso si el cliente reintenta peticiones y no debe fallar al repetirlas.'),
        refactor=dict(
            story='La API responde bien, pero el manejador es un laberinto de else anidados con códigos y mensajes escritos a mano en todos lados.',
            code=r'''var api = new Servidor();
Console.WriteLine(api.Manejar(new Peticion("GET", "/productos/2")));
var creado = api.Manejar(new Peticion("POST", "/productos", new Producto(0, "Monitor", 150m)));
Console.WriteLine(creado);
Console.WriteLine(api.Manejar(new Peticion("DELETE", "/productos/1")).Status);
Console.WriteLine(api.Manejar(new Peticion("GET", "/productos/99")).Status);

public record Producto(int Id, string Nombre, decimal Precio);
public record Peticion(string Metodo, string Ruta, Producto? Cuerpo = null);
public record Respuesta(int Status, object? Cuerpo);

public class Servidor
{
    private readonly List<Producto> _productos = new()
    {
        new Producto(1, "Teclado", 30m),
        new Producto(2, "Mouse", 12m),
    };
    private int _siguienteId = 3;

    public Respuesta Manejar(Peticion p)
    {
        string[] partes = p.Ruta.Split('/');
        if (partes.Length >= 2 && partes.Length <= 3 && partes[0] == "" && partes[1] == "productos")
        {
            if (partes.Length == 2)
            {
                if (p.Metodo == "GET")
                {
                    return new Respuesta(200, new List<Producto>(_productos));
                }
                else if (p.Metodo == "POST")
                {
                    if (p.Cuerpo != null && !string.IsNullOrWhiteSpace(p.Cuerpo.Nombre) && p.Cuerpo.Precio > 0)
                    {
                        var nuevo = p.Cuerpo with { Id = _siguienteId++ };
                        _productos.Add(nuevo);
                        return new Respuesta(201, nuevo);
                    }
                    else
                    {
                        return new Respuesta(400, "Datos inválidos");
                    }
                }
                else
                {
                    return new Respuesta(404, "Ruta desconocida");
                }
            }
            else
            {
                if (p.Metodo == "GET" || p.Metodo == "DELETE")
                {
                    int id;
                    if (int.TryParse(partes[2], out id))
                    {
                        int pos = _productos.FindIndex(x => x.Id == id);
                        if (pos >= 0)
                        {
                            var producto = _productos[pos];
                            if (p.Metodo == "DELETE") _productos.RemoveAt(pos);
                            return new Respuesta(200, producto);
                        }
                        else
                        {
                            return new Respuesta(404, "No encontrado");
                        }
                    }
                    else
                    {
                        return new Respuesta(404, "No encontrado");
                    }
                }
                else
                {
                    return new Respuesta(404, "Ruta desconocida");
                }
            }
        }
        else
        {
            return new Respuesta(404, "Ruta desconocida");
        }
    }
}
''',
            smells=[
                'Manejar anida hasta cinco niveles de if/else.',
                'El mensaje "Ruta desconocida" y el 404 se repiten en cuatro ramas distintas.',
                'Cada rama de error está al final, lejos de la condición que la provoca.',
            ],
            rules=[
                ('Sin else', r"\belse\b", 0, 0),
                ('"Ruta desconocida" a lo sumo 3 veces', r"Ruta desconocida", 0, 3),
                ('Sin nombres de una letra', r"\b(?:int|string|var)\s+[a-z]\b", 0, 0),
            ],
            solution=r'''var api = new Servidor();
Console.WriteLine(api.Manejar(new Peticion("GET", "/productos/2")));
var creado = api.Manejar(new Peticion("POST", "/productos", new Producto(0, "Monitor", 150m)));
Console.WriteLine(creado);
Console.WriteLine(api.Manejar(new Peticion("DELETE", "/productos/1")).Status);
Console.WriteLine(api.Manejar(new Peticion("GET", "/productos/99")).Status);

public record Producto(int Id, string Nombre, decimal Precio);
public record Peticion(string Metodo, string Ruta, Producto? Cuerpo = null);
public record Respuesta(int Status, object? Cuerpo);

public class Servidor
{
    private readonly List<Producto> _productos = new()
    {
        new Producto(1, "Teclado", 30m),
        new Producto(2, "Mouse", 12m),
    };
    private int _siguienteId = 3;

    public Respuesta Manejar(Peticion p)
    {
        string[] partes = p.Ruta.Split('/');
        if (partes.Length < 2 || partes.Length > 3 || partes[0] != "" || partes[1] != "productos")
            return new Respuesta(404, "Ruta desconocida");

        if (partes.Length == 2)
        {
            if (p.Metodo == "GET") return new Respuesta(200, new List<Producto>(_productos));
            if (p.Metodo == "POST")
            {
                if (p.Cuerpo == null || string.IsNullOrWhiteSpace(p.Cuerpo.Nombre) || p.Cuerpo.Precio <= 0)
                    return new Respuesta(400, "Datos inválidos");
                var nuevo = p.Cuerpo with { Id = _siguienteId++ };
                _productos.Add(nuevo);
                return new Respuesta(201, nuevo);
            }
            return new Respuesta(404, "Ruta desconocida");
        }

        if (p.Metodo != "GET" && p.Metodo != "DELETE") return new Respuesta(404, "Ruta desconocida");
        if (!int.TryParse(partes[2], out int id)) return new Respuesta(404, "No encontrado");
        int posicion = _productos.FindIndex(x => x.Id == id);
        if (posicion < 0) return new Respuesta(404, "No encontrado");

        var producto = _productos[posicion];
        if (p.Metodo == "DELETE") _productos.RemoveAt(posicion);
        return new Respuesta(200, producto);
    }
}
'''),
        predict=dict(
            code=r'''var api = new Api();
Console.WriteLine(api.Crear("a"));
Console.WriteLine(api.Crear("b"));
Console.WriteLine(new Api().Crear("c"));

class Api
{
    static int _n = 0;
    int _m = 0;
    public string Crear(string x) => x + (++_n) + (++_m);
}
''',
            options=["a11\nb22\nc33", "a11\nb22\nc31", "a11\nb22\nc11", "a11\nb21\nc31"],
            correct=1,
            why="El campo `static` es uno solo para toda la clase y sigue contando (1, 2, 3); el de instancia pertenece a cada objeto, y el `new Api()` arranca otra vez en 1."),
        sabotage=dict(
            code=r'''var api = new Servidor();
Console.WriteLine(api.Manejar(new Peticion("GET", "/productos/2")));
var creado = api.Manejar(new Peticion("POST", "/productos", new Producto(0, "Monitor", 150m)));
Console.WriteLine(creado);
Console.WriteLine(api.Manejar(new Peticion("DELETE", "/productos/1")).Status);
Console.WriteLine(api.Manejar(new Peticion("GET", "/productos/99")).Status);

public record Producto(int Id, string Nombre, decimal Precio);
public record Peticion(string Metodo, string Ruta, Producto? Cuerpo = null);
public record Respuesta(int Status, object? Cuerpo);

public class Servidor
{
    private readonly List<Producto> _productos = new()
    {
        new Producto(1, "Teclado", 30m),
        new Producto(2, "Mouse", 12m),
    };
    private int _siguienteId = 3;

    public Respuesta Manejar(Peticion p)
    {
        string[] partes = p.Ruta.Split('/');
        if (partes.Length < 2 || partes.Length > 3 || partes[0] != "" || partes[1] != "productos")
            return new Respuesta(404, "Ruta desconocida");

        if (partes.Length == 2)
        {
            if (p.Metodo == "GET") return new Respuesta(200, new List<Producto>(_productos));
            if (p.Metodo == "POST")
            {
                if (p.Cuerpo == null || string.IsNullOrWhiteSpace(p.Cuerpo.Nombre) || p.Cuerpo.Precio < 0)
                    return new Respuesta(400, "Datos inválidos");
                var nuevo = p.Cuerpo with { Id = _siguienteId++ };
                _productos.Add(nuevo);
                return new Respuesta(201, nuevo);
            }
            return new Respuesta(404, "Ruta desconocida");
        }

        if (p.Metodo != "GET" && p.Metodo != "DELETE") return new Respuesta(404, "Ruta desconocida");
        if (!int.TryParse(partes[2], out int id)) return new Respuesta(404, "No encontrado");
        int i = _productos.FindIndex(x => x.Id == id);
        if (i < 0) return new Respuesta(404, "No encontrado");

        var producto = _productos[i];
        return new Respuesta(200, producto);
    }
}
''',
            story="El servidor responde 200 al DELETE pero deja el producto en la estantería, y acepta regalos de precio cero como si fueran negocio.",
            bugs=2),
        hints=[
            "Separa la ruta con `Split('/')`: así distingues `/productos` de `/productos/2` y detectas rutas con partes de más.",
            "Primero valida el prefijo; si la ruta tiene 2 partes atiende GET y POST; si tiene 3, convierte el id con `TryParse` y busca el producto (`FindIndex`). GET y DELETE comparten la búsqueda.",
            "El siguiente id solo avanza cuando el POST es válido: usa un campo `_siguienteId` y `p.Cuerpo with { Id = _siguienteId++ }`.",
        ]),
    "8.3": dict(
        piece=dict(layer='API/Endpoints', name='Gestor de tareas', why='Junta todas las capas en una aplicación completa: entrada, reglas, modelo, errores y respuestas.'),
        incident=dict(
            story='Soporte: al marcar como hecha la última tarea de la lista, el gestor se cae con un error de índice.',
            log="Unhandled exception. System.ArgumentOutOfRangeException: Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')\n   at System.Collections.Generic.List`1.set_Item(Int32 index, T value)\n   at GestorTareas.Completar(Int32 numero) in main.cs:line 16\n   at Program.<Main>$(String[] args) in main.cs:line 5",
            code=r'''var gestor = new GestorTareas();
gestor.Agregar("Comprar pan");
gestor.Agregar("Estudiar C#");
gestor.Completar(1);
gestor.Completar(2);
Console.WriteLine("Pendientes: " + gestor.Pendientes());

public class GestorTareas
{
    private readonly List<bool> _hechas = new();

    public void Agregar(string titulo) => _hechas.Add(false);

    public void Completar(int numero)
    {
        _hechas[numero] = true;
    }

    public int Pendientes() => _hechas.Count(h => !h);
}
''',
            options=[
                '_hechas debería ser un arreglo de tamaño fijo, porque List no permite cambiar sus elementos.',
                'Al jugador se le muestra la lista numerada desde 1, pero la lista interna empieza en 0: _hechas[numero] salta una posición y el 2 queda fuera de rango. Hay que usar numero - 1 (y validar el rango).',
                'Pendientes debería usar un bucle for, porque Count con lambda falla con bool.',
                'Agregar no guarda el título y por eso Completar no encuentra la tarea.',
            ],
            correct=1,
            why='Hay un desfase entre la numeración visible (desde 1) y el índice interno (desde 0): Completar(1) marca la tarea equivocada y Completar(2) se sale del rango. Convierte con numero - 1 y valida 1 <= numero <= Count antes de tocar la lista.'),
        decide=dict(
            kind='tradeoff',
            q='Completar(numero) recibe un número que no existe en la lista. ¿Cómo informas del fallo?',
            options=[
                'Lanzar una excepción siempre: cualquier error debe ser ruidoso.',
                'Devolver bool (true si se pudo, false si no existe): es un caso normal en un menú donde la persona escribe, y el programa muestra "No existe esa tarea" sin atrapar nada.',
                'No hacer nada y no decir nada: la persona se dará cuenta cuando mire la lista.',
                'Cerrar el programa con Environment.Exit para no dejar el estado a medias.',
            ],
            correct=1,
            why='Escribir un número que no existe es parte del uso normal de un menú, así que un bool es suficiente y barato. Cambiaría a excepciones si el método se llamara desde otra capa que no debería equivocarse nunca, o a un resultado con mensaje si hubiese varios motivos de fallo.'),
        refactor=dict(
            story='El gestor hace su trabajo, pero el menú decide con un if tras otro y cada opción copia la misma validación de número.',
            code=r'''var g = new GestorTareas();

while (true)
{
    string? o = Console.ReadLine();
    if (o == null || o == "0") break;

    if (o == "1")
    {
        g.Agregar(Console.ReadLine() ?? "");
    }
    else if (o == "2")
    {
        List<string> lineas = g.Listar();
        for (int i = 0; i < lineas.Count; i++)
            Console.WriteLine($"{i + 1}. {lineas[i]}");
        Console.WriteLine("Pendientes: " + g.Pendientes());
    }
    else if (o == "3")
    {
        int n;
        if (!int.TryParse(Console.ReadLine(), out n) || !g.Completar(n))
            Console.WriteLine("No existe esa tarea");
    }
    else if (o == "4")
    {
        int n;
        if (!int.TryParse(Console.ReadLine(), out n) || !g.Eliminar(n))
            Console.WriteLine("No existe esa tarea");
    }
    else
    {
        Console.WriteLine("Opción no válida");
    }
}
Console.WriteLine("¡Hasta pronto!");

public class GestorTareas
{
    private record Tarea(string Titulo, bool Hecha);
    private readonly List<Tarea> _tareas = new();

    public int Agregar(string titulo)
    {
        _tareas.Add(new Tarea(titulo, false));
        return _tareas.Count;
    }

    public bool Completar(int numero)
    {
        if (numero < 1 || numero > _tareas.Count)
        {
            return false;
        }
        else
        {
            _tareas[numero - 1] = _tareas[numero - 1] with { Hecha = true };
            return true;
        }
    }

    public bool Eliminar(int numero)
    {
        if (numero < 1 || numero > _tareas.Count)
        {
            return false;
        }
        else
        {
            _tareas.RemoveAt(numero - 1);
            return true;
        }
    }

    public int Pendientes()
    {
        int c = 0;
        foreach (var t in _tareas)
        {
            if (!t.Hecha) c++;
        }
        return c;
    }

    public List<string> Listar()
    {
        var r = new List<string>();
        foreach (var t in _tareas)
        {
            string marca = t.Hecha ? "x" : " ";
            r.Add("[" + marca + "] " + t.Titulo);
        }
        return r;
    }
}
''',
            smells=[
                'El menú encadena if / else if en lugar de usar switch.',
                'Completar y Eliminar repiten la misma validación del número.',
                'Pendientes y Listar recorren la lista a mano cuando LINQ lo dice en una línea.',
            ],
            rules=[
                ('Sin else', r"\belse\b", 0, 0),
                ('Usa switch para el menú', r"\bswitch\b", 1, 3),
                ('Sin variables de una letra (g, o, n, c, r, t)', r"\b(?:int|string\??|var|List<string>)\s+[a-z]\b", 0, 0),
            ],
            solution=r'''var gestor = new GestorTareas();

while (true)
{
    string? opcion = Console.ReadLine();
    if (opcion == null || opcion == "0") break;

    switch (opcion)
    {
        case "1":
        {
            gestor.Agregar(Console.ReadLine() ?? "");
            break;
        }
        case "2":
        {
            List<string> lineas = gestor.Listar();
            for (int indice = 0; indice < lineas.Count; indice++)
                Console.WriteLine($"{indice + 1}. {lineas[indice]}");
            Console.WriteLine("Pendientes: " + gestor.Pendientes());
            break;
        }
        case "3":
        {
            if (!int.TryParse(Console.ReadLine(), out int numero) || !gestor.Completar(numero))
                Console.WriteLine("No existe esa tarea");
            break;
        }
        case "4":
        {
            if (!int.TryParse(Console.ReadLine(), out int numero) || !gestor.Eliminar(numero))
                Console.WriteLine("No existe esa tarea");
            break;
        }
        default:
            Console.WriteLine("Opción no válida");
            break;
    }
}
Console.WriteLine("¡Hasta pronto!");

public class GestorTareas
{
    private record Tarea(string Titulo, bool Hecha);
    private readonly List<Tarea> _tareas = new();

    public int Agregar(string titulo)
    {
        _tareas.Add(new Tarea(titulo, false));
        return _tareas.Count;
    }

    public bool Completar(int numero)
    {
        if (numero < 1 || numero > _tareas.Count) return false;
        _tareas[numero - 1] = _tareas[numero - 1] with { Hecha = true };
        return true;
    }

    public bool Eliminar(int numero)
    {
        if (numero < 1 || numero > _tareas.Count) return false;
        _tareas.RemoveAt(numero - 1);
        return true;
    }

    public int Pendientes() => _tareas.Count(t => !t.Hecha);

    public List<string> Listar() => _tareas.Select(t => $"[{(t.Hecha ? "x" : " ")}] {t.Titulo}").ToList();
}
'''),
        predict=dict(
            code=r'''var tareas = new List<(string T, bool H)> { ("pan", false), ("leche", false) };
tareas[0] = (tareas[0].T, true);
Console.WriteLine(tareas.Count(t => !t.H));
var l = new List<int> { 1, 2, 3 };
l.RemoveAt(0);
l.Insert(1, 9);
Console.WriteLine(string.Join("-", l));
''',
            options=["2\n2-9-3", "1\n2-9-3", "1\n9-2-3", "1\n1-9-3"],
            correct=1,
            why="Marcar la primera tarea como hecha deja una sola pendiente. En la lista, quitar la posición 0 deja [2, 3] y insertar en la posición 1 produce [2, 9, 3]."),
        sabotage=dict(
            code=r'''var gestor = new GestorTareas();

while (true)
{
    string? opcion = Console.ReadLine();
    if (opcion == null || opcion == "0") break;

    switch (opcion)
    {
        case "1":
        {
            gestor.Agregar(Console.ReadLine() ?? "");
            break;
        }
        case "2":
        {
            List<string> lineas = gestor.Listar();
            for (int i = 0; i < lineas.Count; i++)
                Console.WriteLine($"{i}. {lineas[i]}");
            Console.WriteLine("Pendientes: " + gestor.Pendientes());
            break;
        }
        case "3":
        {
            if (!int.TryParse(Console.ReadLine(), out int numero) || !gestor.Completar(numero))
                Console.WriteLine("No existe esa tarea");
            break;
        }
        case "4":
        {
            if (!int.TryParse(Console.ReadLine(), out int numero) || !gestor.Eliminar(numero))
                Console.WriteLine("No existe esa tarea");
            break;
        }
        default:
            Console.WriteLine("Opción no válida");
            break;
    }
}
Console.WriteLine("¡Hasta pronto!");

public class GestorTareas
{
    private record Tarea(string Titulo, bool Hecha);
    private readonly List<Tarea> _tareas = new();

    public int Agregar(string titulo)
    {
        _tareas.Add(new Tarea(titulo, false));
        return _tareas.Count;
    }

    public bool Completar(int numero)
    {
        if (numero < 1 || numero > _tareas.Count) return false;
        _tareas[numero - 1] = _tareas[numero - 1] with { Hecha = true };
        return true;
    }

    public bool Eliminar(int numero)
    {
        if (numero < 1 || numero > _tareas.Count) return false;
        _tareas.RemoveAt(_tareas.Count - 1);
        return true;
    }

    public int Pendientes() => _tareas.Count(t => !t.Hecha);

    public List<string> Listar() => _tareas.Select(t => $"[{(t.Hecha ? "x" : " ")}] {t.Titulo}").ToList();
}
''',
            story="La papelera siempre se lleva la última tarea sin preguntar y el listado empieza a contar desde cero. Hasta el gestor necesita un gestor.",
            bugs=2),
        hints=[
            "Primero la clase (una lista privada de tareas) y después el menú: un `while (true)` que lee la opción y sale con `break` al recibir `\"0\"` o `null`.",
            "Cada opción de un `switch` lee lo que necesita con otro `ReadLine`. Para los números usa `int.TryParse` y trata un texto no numérico igual que un número inexistente.",
            "Los números de tarea empiezan en 1; la posición en la lista es `numero - 1`.",
        ]),
}
