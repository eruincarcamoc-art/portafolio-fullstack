# -*- coding: utf-8 -*-
# Fuente única del curso de C#. Cada lección: teoría, código de ejemplo, ejercicio, solución y quiz.
# `stdin` alimenta a Console.ReadLine() (solo para generar la salida de ejemplo). Las salidas se generan con
#   py -3 tools/generar_salidas.py csharp
# Nota técnica: el programa se compila con usings implícitos (System, System.Linq, System.Collections.Generic, System.IO,
# System.Text, System.Threading, System.Threading.Tasks) y con sentencias de nivel superior (sin `class Program`).

WEEKS = [
    (1, "Primeros pasos", "Tu primer programa, variables, tipos y entrada con Console.ReadLine()."),
    (2, "Control de flujo", "Tomar decisiones y repetir tareas con if, switch y bucles."),
    (3, "Arreglos, listas y métodos", "Guardar varios datos y dividir el código en métodos reutilizables."),
    (4, "Texto y colecciones", "Strings con interpolación y las colecciones Dictionary y HashSet."),
    (5, "Clases y objetos", "Clases, propiedades, constructores, herencia e interfaces."),
    (6, "Errores y LINQ", "Manejar excepciones y consultar colecciones con LINQ."),
    (7, "C# moderno y asincronía", "Records, enums, null-safety y async/await."),
    (8, "Genéricos, backend y proyecto", "Genéricos y lambdas, un backend simulado en memoria y un proyecto final."),
]

LESSONS = []


def L(**kw):
    LESSONS.append(kw)


# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Hola, mundo",
  ideas=[
    "C# es un lenguaje de Microsoft para backend, videojuegos (Unity), escritorio y web. Corre sobre **.NET**.",
    "`Console.WriteLine(...)` imprime una línea y salta a la siguiente; `Console.Write(...)` imprime sin saltar.",
    "Desde C# 9 puedes escribir **sentencias de nivel superior**: el código suelto en `main.cs` ya es un programa, sin `class Program` ni `Main`.",
    "Cada instrucción termina en `;` y los textos van entre comillas dobles. A diferencia de JavaScript, C# **sí es compilado**: primero se revisa todo y luego se ejecuta.",
    "C# distingue mayúsculas: `Console.WriteLine` funciona, `console.writeline` no.",
    "Para que tu programa **pregunte** algo usa `string nombre = Console.ReadLine() ?? \"\";`: guarda lo que escriba la persona. Un texto sabe cuántos caracteres tiene con `nombre.Length`. Lo verás a fondo en la lección 1.3.",
  ],
  code=r'''Console.WriteLine("¡Hola, mundo!");
Console.Write("Estoy aprendiendo ");
Console.WriteLine("C#.");
Console.WriteLine(2 + 3);
Console.WriteLine("2 + 3 = " + (2 + 3));

Console.Write("¿Cómo te llamas? ");
string visitante = Console.ReadLine() ?? "";
Console.WriteLine("Mucho gusto, " + visitante + " - " + visitante.Length + " letras");
''',
  stdin="Ana\n",
  exercise="Credencial de agente secreto. Lee con `Console.ReadLine()` el nombre del agente y su meta (el nombre primero). Imprime exactamente cuatro líneas: `Hola, <nombre>`, `Meta: <meta>`, `<nombre> -> <meta>` y `Letras en tu nombre: <cantidad>` (usa `nombre.Length`). Con `Ana` y `construir un juego` la primera línea es `Hola, Ana`. Ojo: tu programa se prueba con otros agentes, no solo con Ana.",
  solution=r'''string nombre = Console.ReadLine() ?? "";
string meta = Console.ReadLine() ?? "";
Console.WriteLine("Hola, " + nombre);
Console.WriteLine($"Meta: {meta}");
Console.WriteLine(nombre + " -> " + meta);
Console.WriteLine("Letras en tu nombre: " + nombre.Length);
''',
  solution_stdin="Ana\nconstruir un juego\n",
  quiz=[
    ("¿Qué diferencia hay entre `Console.Write` y `Console.WriteLine`?",
     ["Ninguna", "WriteLine salta de línea al final", "Write imprime en rojo", "WriteLine solo acepta números"], 1,
     "`WriteLine` agrega un salto de línea después del texto; `Write` deja el cursor en la misma línea."),
    ("¿Qué pasa si olvidas el `;` al final de una instrucción?",
     ["Nada, es opcional", "El programa se ejecuta con una advertencia", "No compila: error CS1002", "Se imprime un `;`"], 2,
     "C# es compilado: el compilador marca el error (CS1002, se esperaba `;`) y el programa ni siquiera arranca."),
    ("¿Qué imprime `Console.WriteLine(\"Hola \" + 1 + 2);`?",
     ["Hola 3", "Hola 12", "Hola 1 2", "No compila"], 1,
     "Desde que aparece un texto, `+` concatena de izquierda a derecha: \"Hola \" + 1 da \"Hola 1\" y luego se pega el 2: `Hola 12`."),
  ])

L(week=1, id="1.2", title="Variables y tipos de datos",
  ideas=[
    "C# es de **tipado estático**: cada variable tiene un tipo fijo. Los básicos: `int` (enteros), `double` y `decimal` (decimales), `bool`, `char` y `string`.",
    "Con `var` el compilador deduce el tipo: `var edad = 25;` sigue siendo un `int`. Con `const` declaras una constante.",
    "Para dinero usa `decimal` (se escribe `12.5m`): evita los errores de redondeo de `double`.",
    "La **interpolación** `$\"Hola {nombre}\"` mete valores dentro del texto. Es la forma más cómoda de armar mensajes.",
    "Ojo: `7 / 2` da `3` porque ambos son enteros. Si uno es decimal (`7 / 2.0`) da `3.5`. El residuo es `%`.",
    "Para fijar los decimales al imprimir usa un formato dentro de la interpolación: `{precio:F2}` muestra el número con **dos decimales** (`57.5` → `57.50`).",
  ],
  code=r'''string nombre = "Ana";
int edad = 25;
double altura = 1.75;
bool estudiante = true;
var ciudad = "Quito";      // el compilador deduce string
const int AnioBase = 2000;

Console.WriteLine($"{nombre} tiene {edad} años y mide {altura} m");
edad = edad + 1;
Console.WriteLine($"El próximo año tendrá {edad} y vive en {ciudad}");
Console.WriteLine("7 / 2 = " + 7 / 2);
Console.WriteLine("7 / 2.0 = " + 7 / 2.0);
Console.WriteLine("7 % 2 = " + 7 % 2);
Console.WriteLine(estudiante + " " + AnioBase);
Console.WriteLine($"Altura con dos decimales: {altura:F2}");
Console.WriteLine(nombre.GetType().Name + " " + edad.GetType().Name + " " + altura.GetType().Name);
''',
  exercise="Tienda de gadgets. Lee con `Console.ReadLine()` el precio de un producto (decimal, con punto) y las unidades que compras (entero), en ese orden. El IVA es del 15 %: guárdalo en una constante `const decimal Iva = 0.15m;`. Imprime exactamente cuatro líneas, cada cantidad con dos decimales (`{valor:F2}`): `Subtotal: <precio × unidades>`, `IVA: <subtotal × Iva>`, `Total: <subtotal + IVA>` y `Cada unidad cuesta: <total ÷ unidades>` (con IVA incluido). Con `20` y `3` el total es `Total: 69.00`. Se prueba con otras compras.",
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
''',
  solution_stdin="20\n3\n",
  quiz=[
    ("¿Cuánto vale `7 / 2` cuando ambos son `int`?",
     ["3.5", "3", "4", "Da error"], 1,
     "La división entre enteros descarta los decimales: 3. Para obtener 3.5 uno de los dos debe ser `double` o `decimal`."),
    ("¿Qué hace `var x = 10;`?",
     ["Crea una variable sin tipo que puede cambiar de tipo", "El compilador deduce que `x` es un `int`", "Crea una constante", "Da error"], 1,
     "`var` no es 'cualquier tipo': el compilador fija el tipo según el valor inicial (aquí `int`) y ya no cambia."),
    ("¿Qué problema tiene `int total = 7 / 2.0;`?",
     ["Ninguno: total vale 3.5", "No compila: 7 / 2.0 es un `double` y no cabe en un `int` sin conversión", "Compila y total vale 3", "Lanza una excepción al ejecutarse"], 1,
     "`7 / 2.0` es `double` (3.5) y C# no lo guarda en un `int` automáticamente: error de compilación CS0266. Hay que convertir con `(int)` o usar `double`."),
  ])

L(week=1, id="1.3", title="Entrada con Console.ReadLine y conversión",
  ideas=[
    "`Console.ReadLine()` lee una línea de texto de la entrada. Devuelve `string?`: es `null` si ya no hay más entrada.",
    "Lo leído siempre es **texto**. Para operar con números conviértelo: `int.Parse(\"25\")`, `double.Parse(\"3.5\")`.",
    "Si el texto no es un número, `Parse` lanza `FormatException`. Con `int.TryParse(texto, out int n)` compruebas sin explotar: devuelve `true` o `false`.",
    "Usa `?? \"valor\"` para dar un valor por defecto cuando algo es `null`: `Console.ReadLine() ?? \"\"`.",
    "En este programa los números decimales se escriben con punto (`36.6`), porque usamos la cultura invariante.",
  ],
  code=r'''Console.Write("¿Cómo te llamas? ");
string nombre = Console.ReadLine() ?? "desconocido";
Console.Write("¿Cuántos años tienes? ");
int edad = int.Parse(Console.ReadLine() ?? "0");
Console.WriteLine($"Hola, {nombre}. El próximo año tendrás {edad + 1}.");

if (int.TryParse("abc", out int n))
    Console.WriteLine("Es un número: " + n);
else
    Console.WriteLine("\"abc\" no es un número, y no explotó.");
''',
  stdin="Ana\n25\n",
  exercise="Estación meteorológica. Lee con `Console.ReadLine()` una temperatura en grados Celsius (puede ser negativa o con decimales) y muéstrala en una sola línea como `<C> °C = <F> °F = <K> K`, cada número con dos decimales (`{valor:F2}`). Fórmulas: `F = C × 9 / 5 + 32` y `K = C + 273.15`. Con `100` imprime `100.00 °C = 212.00 °F = 373.15 K`.",
  solution=r'''double celsius = double.Parse(Console.ReadLine() ?? "0");
double fahrenheit = celsius * 9 / 5 + 32;
double kelvin = celsius + 273.15;
Console.WriteLine($"{celsius:F2} °C = {fahrenheit:F2} °F = {kelvin:F2} K");
''',
  solution_stdin="100\n",
  quiz=[
    ("¿Qué tipo devuelve `Console.ReadLine()`?",
     ["int", "string? (texto, o null si no hay más entrada)", "char", "object"], 1,
     "Siempre texto. Si la entrada se acabó devuelve `null`, por eso su tipo es `string?`."),
    ("¿Qué ocurre con `int.Parse(\"hola\")`?",
     ["Devuelve 0", "Devuelve null", "Lanza FormatException", "Devuelve -1"], 2,
     "`Parse` lanza `FormatException` si el texto no es un número. `TryParse` en cambio devuelve `false`."),
    ("¿Qué hace `int.TryParse(\"12abc\", out int n)`?",
     ["Devuelve true y n vale 12", "Devuelve false (y n queda en 0)", "Lanza FormatException", "Devuelve true y n vale 0"], 1,
     "`TryParse` exige que **todo** el texto sea un número: con `12abc` devuelve `false`, deja `n` en 0 y no lanza ninguna excepción."),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="Condicionales: if, else y switch",
  ideas=[
    "`if (condición) { ... } else if (...) { ... } else { ... }` elige un camino. La condición debe ser un `bool`: en C# no vale `if (x)` con un número.",
    "Compara con `==`, `!=`, `<`, `>`, `<=`, `>=`. Combina con `&&` (y), `||` (o) y `!` (no).",
    "`switch` compara un valor contra varios casos. La versión moderna, la **expresión switch**, devuelve un valor: `x switch { 1 => \"uno\", _ => \"otro\" }`.",
    "El operador ternario `cond ? a : b` es un `if` de una línea que devuelve un valor.",
    "Los métodos que quieras reutilizar o probar van dentro de una clase. Aquí usamos `static class Utilidades`: así el calificador puede llamarlos como `Utilidades.EsBisiesto(2024)`.",
  ],
  code=r'''int nota = 78;
if (nota >= 90) Console.WriteLine("Excelente");
else if (nota >= 70) Console.WriteLine("Aprobado");
else Console.WriteLine("A recuperación");

int dia = 3;
string nombreDia = dia switch
{
    1 => "lunes",
    2 => "martes",
    3 => "miércoles",
    _ => "otro día",
};
Console.WriteLine(nombreDia);

bool llueve = true;
Console.WriteLine(llueve ? "Lleva paraguas" : "Disfruta el sol");
Console.WriteLine(Utilidades.EsPar(7) ? "7 es par" : "7 es impar");

public static class Utilidades
{
    public static bool EsPar(int n)
    {
        return n % 2 == 0;
    }
}
''',
  exercise="Calendario del reino. En `public static class Utilidades` escribe `public static bool EsBisiesto(int anio)` (divisible entre 4, salvo los múltiplos de 100 que no lo son, excepto los múltiplos de 400: 1900 no, 2000 sí) y `public static int DiasDelMes(int mes, int anio)`: cuántos días tiene ese mes (1 = enero … 12 = diciembre) del año dado. Febrero tiene 29 días en años bisiestos y 28 en los demás; abril, junio, septiembre y noviembre tienen 30; los demás, 31. Si `mes` no está entre 1 y 12, devuelve `0`. Arriba de la clase, imprime los días de febrero de 1900, 2000 y 2024, una línea por año.\n\nEl calificador llama a `Utilidades` directamente, sin ejecutar tu código suelto.",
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
''',
  quiz=[
    ("¿Cuál es una condición válida en C#?",
     ["if (x = 5)", "if (x == 5)", "if (x)  // con x entero", "if x == 5"], 1,
     "La condición debe ser `bool` y va entre paréntesis. `x = 5` asignaría (error de tipos) y un entero no es un `bool`."),
    ("¿Qué devuelve `3 switch { 1 => \"a\", 3 => \"c\", _ => \"z\" }`?",
     ["\"a\"", "\"c\"", "\"z\"", "Un error"], 1,
     "Coincide con el caso `3`. El guion bajo `_` es el caso por defecto."),
    ("¿Qué pasa con `int n = 5; if (n = 5) Console.WriteLine(\"cinco\");`?",
     ["Imprime cinco", "Compara n con 5 y da true", "No compila: `n = 5` asigna y la condición debe ser un `bool`", "Imprime cinco y n queda en 0"], 2,
     "En C# la condición de un `if` debe ser `bool`. `n = 5` es una **asignación** (da 5, un `int`), así que no compila; para comparar se usa `==`."),
  ])

L(week=2, id="2.2", title="Bucles: for, while y foreach",
  ideas=[
    "`for (int i = 0; i < 5; i++) { ... }` repite un número conocido de veces: inicio, condición y paso.",
    "`while (condición) { ... }` repite mientras la condición sea verdadera; `do { ... } while (...)` ejecuta el cuerpo al menos una vez.",
    "`foreach (var x in colección)` recorre cada elemento sin manejar índices. Es el favorito para listas y arreglos.",
    "`break` sale del bucle y `continue` salta a la siguiente vuelta.",
    "Cuidado con el bucle infinito: si la condición nunca se vuelve falsa, el programa no termina (aquí se detiene a los 10 segundos).",
  ],
  code=r'''for (int i = 1; i <= 3; i++)
    Console.WriteLine("Vuelta " + i);

int cuenta = 3;
while (cuenta > 0)
{
    Console.WriteLine("Cuenta regresiva: " + cuenta);
    cuenta--;
}

int suma = 0;
foreach (int n in new[] { 4, 8, 15, 16, 23, 42 })
{
    if (n % 2 != 0) continue;   // salta los impares
    suma += n;
}
Console.WriteLine("Suma de pares: " + suma);
''',
  exercise="FizzBuzz con marcador. Lee con `Console.ReadLine()` un número `n` e imprime del 1 al `n`, cada uno en su línea: múltiplo de 3 → `Fizz`, de 5 → `Buzz`, de ambos → `FizzBuzz`, y si no, el número. Al final imprime una línea con el marcador: `Fizz: <a>, Buzz: <b>, FizzBuzz: <c>`, contando cuántas veces imprimiste cada palabra. Si `n` es 0, solo se imprime el marcador (`Fizz: 0, Buzz: 0, FizzBuzz: 0`).",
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
''',
  solution_stdin="15\n",
  quiz=[
    ("¿Cuántas veces se ejecuta `for (int i = 0; i < 4; i++)`?",
     ["3", "4", "5", "Infinitas"], 1,
     "i vale 0, 1, 2 y 3: cuatro vueltas. Cuando llega a 4 la condición `i < 4` deja de cumplirse."),
    ("¿Qué hace `continue` dentro de un bucle?",
     ["Termina el bucle", "Salta a la siguiente vuelta", "Reinicia el programa", "No hace nada"], 1,
     "`continue` se salta el resto del cuerpo en esa vuelta y sigue con la siguiente; `break` es el que sale del bucle."),
    ("¿Cuántas líneas imprime `for (int i = 0; i < 10; i += 3) Console.WriteLine(i);`?",
     ["3", "4", "10", "5"], 1,
     "`i` vale 0, 3, 6 y 9; con 12 la condición `i < 10` ya es falsa. Son 4 vueltas."),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="Arreglos y List<T>",
  ideas=[
    "Un **arreglo** guarda un número fijo de elementos del mismo tipo: `int[] notas = { 7, 9, 5 };`. Se indexa desde 0 y su tamaño es `Length`.",
    "`new int[3]` crea un arreglo de 3 posiciones llenas de ceros. Pedir `notas[3]` en uno de 3 lanza `IndexOutOfRangeException`.",
    "`List<T>` es una lista que crece: `var nombres = new List<string>();` con `Add`, `Remove`, `Contains`, `Count` e índices como un arreglo.",
    "Se recorren con `for` o con `foreach`. Un `foreach` no permite agregar ni quitar elementos de la lista mientras la recorre.",
    "Un método que recibe un arreglo o una lista puede calcular cosas sobre él: eso haremos en el ejercicio, dentro de una clase.",
  ],
  code=r'''int[] notas = { 7, 9, 5, 10 };
Console.WriteLine("Primera nota: " + notas[0]);
Console.WriteLine("Cantidad: " + notas.Length);
notas[2] = 6;

var nombres = new List<string> { "Ana", "Luis" };
nombres.Add("Rosa");
nombres.Remove("Luis");
Console.WriteLine("Lista: " + string.Join(", ", nombres) + " (" + nombres.Count + ")");
Console.WriteLine("¿Está Rosa? " + nombres.Contains("Rosa"));

int total = 0;
for (int i = 0; i < notas.Length; i++) total += notas[i];
Console.WriteLine("Promedio: " + (double)total / notas.Length);
''',
  exercise="Boletín de notas. Crea `public static class Estadisticas` con cinco métodos estáticos que reciben un `int[]` **no vacío** (sin usar `Min`, `Max`, `Average`, `Sum` ni LINQ; recórrelo tú): `Minimo`, `Maximo`, `Promedio` (devuelve `double`), `SobrePromedio` (cuántos elementos son **estrictamente mayores** que el promedio) y `Mediana` (devuelve `double`: el valor central al ordenar; con cantidad par, el promedio de los dos centrales). `Mediana` **no debe modificar** el arreglo recibido (trabaja sobre una copia). Las notas pueden ser negativas o repetirse. Arriba de la clase, pruébalos con `{ 10, 2, 12, 5, 8, 3, 7, 5 }`: mínimo 2, máximo 12, promedio 6.5, 4 sobre el promedio y mediana 6.",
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
''',
  quiz=[
    ("En `int[] a = new int[3];`, ¿qué vale `a[1]` al crearlo?",
     ["null", "0", "1", "Da error"], 1,
     "Los arreglos numéricos se llenan con ceros al crearse."),
    ("¿Qué diferencia principal tiene `List<T>` frente a un arreglo?",
     ["La lista es más lenta siempre", "La lista puede crecer y encoger", "El arreglo guarda tipos distintos", "No hay diferencia"], 1,
     "El arreglo tiene tamaño fijo; la lista crece con `Add` y encoge con `Remove`."),
    ("¿Qué ocurre al ejecutar `int[] a = new int[3]; a[3] = 1;`?",
     ["Compila y agrega un cuarto elemento", "No compila: el índice 3 no existe", "Lanza IndexOutOfRangeException al ejecutarse", "a[3] queda en 0 y no pasa nada"], 2,
     "Un arreglo de 3 elementos tiene índices 0, 1 y 2. El compilador no lo detecta: la excepción aparece al ejecutar."),
  ])

L(week=3, id="3.2", title="Métodos",
  ideas=[
    "Un método es una receta con nombre: `static int Doble(int n) { return n * 2; }`. Declara el tipo que devuelve (`void` si no devuelve nada) y el tipo de cada parámetro.",
    "Si el método es de una sola expresión puedes abreviarlo con `=>`: `static int Doble(int n) => n * 2;`.",
    "Parámetros **opcionales** (`string saludo = \"Hola\"`), **nombrados** (`Saludar(saludo: \"Buenas\", nombre: \"Ana\")`) y `params int[] xs` para recibir cualquier cantidad de argumentos.",
    "Los métodos pueden **sobrecargarse**: mismo nombre, distintos parámetros. C# elige el que encaja.",
    "Puedes devolver varios valores con una **tupla**: `(int min, int max) Rango(...)`, y desarmarla con `var (a, b) = ...`.",
  ],
  code=r'''Console.WriteLine(Mate.Doble(21));
Console.WriteLine(Mate.Saludar("Ana"));
Console.WriteLine(Mate.Saludar("Luis", "Buenas"));
Console.WriteLine(Mate.Sumar(1, 2, 3, 4));
var (menor, mayor) = Mate.Rango(5, 2, 9);
Console.WriteLine($"Rango: {menor}-{mayor}");

public static class Mate
{
    public static int Doble(int n) => n * 2;

    public static string Saludar(string nombre, string saludo = "Hola") => $"{saludo}, {nombre}";

    public static int Sumar(params int[] numeros)
    {
        int total = 0;
        foreach (int n in numeros) total += n;
        return total;
    }

    public static (int Min, int Max) Rango(int a, int b, int c)
    {
        int min = Math.Min(a, Math.Min(b, c));
        int max = Math.Max(a, Math.Max(b, c));
        return (min, max);
    }
}
''',
  exercise="Laboratorio de números. En `public static class Utilidades` escribe, **en este orden**: `EsPrimo(int n)` (devuelve `bool`; 0, 1 y los negativos no son primos), `Factorial(int n)` (devuelve `long`; el factorial de 0 es 1), `Saludar(string nombre, string saludo = \"Hola\")` (devuelve `\"Hola, Ana\"`) y `Factorizar(int n)`, que devuelve un `List<int>` con los factores primos de `n` de menor a mayor, repitiendo los repetidos (`12` → `[2, 2, 3]`); para `n` menor que 2 devuelve una lista vacía. Sé eficiente: `Factorizar(999999937)` debe responder al instante. Arriba de la clase, imprime al menos tres resultados (por ejemplo `EsPrimo(17)`, `Factorial(5)` y los factores de 360).",
  solution=r'''Console.WriteLine(Utilidades.EsPrimo(17));
Console.WriteLine(Utilidades.Factorial(5));
Console.WriteLine(Utilidades.Saludar("Ana"));
Console.WriteLine(Utilidades.Saludar("Luis", "Buenas"));
Console.WriteLine(string.Join(" x ", Utilidades.Factorizar(360)));

public static class Utilidades
{
    public static bool EsPrimo(int n)
    {
        if (n < 2) return false;
        for (int i = 2; i * i <= n; i++)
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
        if (n > 1) factores.Add(n);
        return factores;
    }
}
''',
  quiz=[
    ("¿Qué significa `void` en `static void Imprimir()`?",
     ["El método no recibe parámetros", "El método no devuelve ningún valor", "El método es privado", "El método devuelve null"], 1,
     "`void` indica que no devuelve nada. Los parámetros van entre los paréntesis."),
    ("¿Qué permite `params int[] xs`?",
     ["Llamar al método con cualquier cantidad de enteros", "Que `xs` sea opcional siempre", "Pasar solo un arreglo vacío", "Devolver varios valores"], 0,
     "Con `params` puedes escribir `Sumar(1, 2, 3)`: el compilador arma el arreglo por ti."),
    ("¿Qué imprime este programa? `static void Subir(int n) { n++; } int x = 5; Subir(x); Console.WriteLine(x);`",
     ["6", "5", "0", "No compila"], 1,
     "Los `int` se pasan **por valor**: `Subir` modifica su propia copia y `x` sigue valiendo 5. Para cambiar el original haría falta `ref`."),
  ])

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="Strings e interpolación",
  ideas=[
    "Los `string` son **inmutables**: `texto.ToUpper()` devuelve un texto nuevo y no cambia el original. Guarda el resultado.",
    "Métodos útiles: `Length`, `ToUpper`, `ToLower`, `Trim`, `Contains`, `StartsWith`, `Replace`, `Substring(inicio, largo)`, `IndexOf`, `Split` y `string.Join`.",
    "Un string es una secuencia de `char`: `texto[0]` es el primer carácter y puedes recorrerlo con `foreach`.",
    "Interpolación con formato: `$\"{precio:F2}\"` (dos decimales), `{n:N0}` (miles) y `{valor,10}` (ancho fijo). `string.IsNullOrWhiteSpace(x)` revisa vacíos.",
    "Para armar textos largos en un bucle usa `StringBuilder` en vez de sumar strings muchas veces.",
  ],
  code=r'''string frase = "  Aprendo C# desde cero  ";
string limpia = frase.Trim();
Console.WriteLine($"[{limpia}] mide {limpia.Length}");
Console.WriteLine(limpia.ToUpper());
Console.WriteLine(limpia.Replace("cero", "mil"));
Console.WriteLine(limpia.Substring(0, 7));
Console.WriteLine(limpia.Contains("C#"));

string[] palabras = limpia.Split(' ');
Console.WriteLine(palabras.Length + " palabras; la última: " + palabras[^1]);
Console.WriteLine(string.Join("-", palabras));

double precio = 1234.5;
Console.WriteLine($"Precio: {precio:F2} | Miles: {1234567:N0}");

var sb = new StringBuilder();
for (int i = 1; i <= 3; i++) sb.Append(i).Append(' ');
Console.WriteLine(sb.ToString().Trim());
''',
  exercise="Laboratorio de textos. En `public static class Textos` escribe cuatro métodos: (1) `EsPalindromo(string s)`: `true` si el texto se lee igual al derecho y al revés contando **solo letras y dígitos** y sin distinguir mayúsculas (`\"A man, a plan, a canal: Panama\"` sí lo es; `\"hola\"` no; un texto sin letras ni dígitos también cuenta como palíndromo). (2) `ContarVocales(string s)`: cuenta a, e, i, o, u sin importar mayúsculas (las vocales con tilde no hace falta contarlas). (3) `Titulo(string s)`: pone en mayúscula la primera letra de cada palabra y en minúscula el resto, con un solo espacio entre palabras y ninguno en los extremos (`\"  hOLA   mundo \"` → `\"Hola Mundo\"`; vacío da `\"\"`). (4) `Comprimir(string s)`: reemplaza cada racha de letras iguales seguidas por la letra y su cantidad (`\"aaabcc\"` → `\"a3b1c2\"`; distingue mayúsculas; vacío da `\"\"`). Arriba, imprime un ejemplo de cada uno.",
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
''',
  quiz=[
    ("Si `string t = \"hola\";` y llamas `t.ToUpper();` sin guardar el resultado, ¿cuánto vale `t`?",
     ["\"HOLA\"", "\"hola\"", "null", "Da error"], 1,
     "Los strings son inmutables: `ToUpper()` devuelve un string nuevo y `t` no cambia."),
    ("¿Qué imprime `$\"{3.14159:F2}\"`?",
     ["3.14159", "3.14", "3.1", "F2"], 1,
     "`F2` formatea con exactamente dos decimales (redondea)."),
    ("¿Qué imprime `Console.WriteLine(\"banana\".Replace(\"an\", \"AN\"));`?",
     ["bANana", "banana", "bANANa", "bANAna"], 2,
     "`Replace` cambia **todas** las apariciones: b + AN + AN + a = `bANANa`."),
  ])

L(week=4, id="4.2", title="Dictionary y HashSet",
  ideas=[
    "`Dictionary<TClave, TValor>` guarda pares clave-valor y busca por clave casi al instante: `var edades = new Dictionary<string, int>();`.",
    "Agrega con `d[\"Ana\"] = 25;` (o `Add`, que falla si la clave ya existe). Pedir una clave que no está con `d[\"X\"]` lanza `KeyNotFoundException`.",
    "Para consultar con seguridad usa `ContainsKey(clave)` o `TryGetValue(clave, out var valor)`.",
    "Recorre con `foreach (var par in d)`: cada `par` tiene `Key` y `Value`. También puedes escribir `foreach (var (clave, valor) in d)`.",
    "`HashSet<T>` guarda elementos **sin repetir**: ideal para eliminar duplicados y preguntar `Contains` rapidísimo.",
  ],
  code=r'''var edades = new Dictionary<string, int>
{
    ["Ana"] = 25,
    ["Luis"] = 31,
};
edades["Rosa"] = 28;
edades["Ana"] = 26;     // reemplaza el valor

Console.WriteLine("Edad de Ana: " + edades["Ana"]);
Console.WriteLine("Total: " + edades.Count);
if (edades.TryGetValue("Pedro", out int e)) Console.WriteLine(e);
else Console.WriteLine("Pedro no está");

foreach (var (nombre, edad) in edades)
    Console.WriteLine($"{nombre} -> {edad}");

var vistos = new HashSet<int> { 3, 1, 3, 2, 1 };
Console.WriteLine("Únicos: " + vistos.Count + " | ¿hay un 2? " + vistos.Contains(2));
''',
  exercise="Analizador de chats. En `public static class Colecciones` escribe: (1) `ContarPalabras(string texto)`: un `Dictionary<string, int>` con cuántas veces aparece cada palabra (todo en minúsculas, separadas por espacios, ignorando los espacios repetidos; texto vacío → diccionario vacío). (2) `Unicos(int[] numeros)`: un `List<int>` sin repetidos conservando el orden de primera aparición. (3) `MasRepetida(string texto)`: la palabra más frecuente con la misma normalización de (1); en empate, la que apareció primero; `null` si no hay palabras (devuelve `string?`). (4) `Interseccion(int[] a, int[] b)`: un `List<int>` con los elementos de `a` que también están en `b`, sin repetidos y en el orden de `a` (usa `HashSet`). Arriba, prueba cada uno con un ejemplo.",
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
''',
  quiz=[
    ("¿Qué ocurre con `d[\"zzz\"]` si esa clave no existe en el `Dictionary`?",
     ["Devuelve null", "Devuelve 0", "Lanza KeyNotFoundException", "Crea la clave"], 2,
     "Para evitarlo usa `TryGetValue` o `ContainsKey` antes de leer."),
    ("¿Qué devuelve `HashSet<int>.Add(5)` si el 5 ya estaba?",
     ["true", "false", "Lanza una excepción", "Duplica el 5"], 1,
     "`Add` devuelve `false` cuando el elemento ya existe y no lo agrega: un truco útil para detectar repetidos."),
    ("¿Qué ocurre con `var d = new Dictionary<string, int>(); Console.WriteLine(d[\"x\"]);`?",
     ["Imprime 0", "Imprime una línea vacía", "Lanza KeyNotFoundException", "No compila"], 2,
     "Leer una clave que no existe con `d[\"x\"]` lanza `KeyNotFoundException`. Para evitarlo usa `TryGetValue` o `ContainsKey`."),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="Clases, propiedades y constructores",
  ideas=[
    "Una **clase** es el molde y un **objeto** es cada cosa creada con `new`. Tiene **campos** (datos), **propiedades** y **métodos**.",
    "Las **propiedades** son la puerta de entrada a los datos: `public decimal Saldo { get; private set; }` se lee desde fuera pero solo la propia clase la modifica. Eso es **encapsulamiento**.",
    "El **constructor** tiene el nombre de la clase y prepara el objeto: `public Cuenta(string titular) { Titular = titular; }`. Desde C# 12 hay constructores primarios: `class Cuenta(string titular)`.",
    "`init` permite asignar la propiedad solo al crear el objeto: `public string Nombre { get; init; }`. `this` es el propio objeto.",
    "Valida en los métodos: si algo no tiene sentido (depositar un monto negativo), lanza una excepción: `throw new ArgumentException(\"...\")`.",
  ],
  code=r'''var c = new Contador("clics");
c.Incrementar();
c.Incrementar();
Console.WriteLine($"{c.Nombre}: {c.Valor}");

var otro = new Contador("visitas") { Valor = 10 };
otro.Incrementar();
Console.WriteLine($"{otro.Nombre}: {otro.Valor} | {otro}");

public class Contador
{
    public string Nombre { get; }                // solo lectura
    public int Valor { get; set; }               // lectura y escritura

    public Contador(string nombre)
    {
        Nombre = nombre;
    }

    public void Incrementar() => Valor++;

    public override string ToString() => $"Contador({Nombre}={Valor})";
}
''',
  exercise="Banco con historial. Crea `public class CuentaBancaria` con: un constructor `(string titular, decimal saldoInicial)`, la propiedad `Titular` (solo lectura) y `Saldo` con `private set`. `void Depositar(decimal monto)` lanza `ArgumentException` con el mensaje `\"Monto inválido\"` si el monto es 0 o negativo. `bool Retirar(decimal monto)` devuelve `false` y no cambia nada si el monto es inválido o mayor al saldo; si no, descuenta y devuelve `true` (retirar todo el saldo sí vale). `bool Transferir(CuentaBancaria destino, decimal monto)`: retira de esta cuenta y deposita en `destino`; devuelve `true`, o `false` si no se pudo (y entonces ninguna cuenta cambia). La propiedad `List<string> Movimientos` devuelve una **copia** del historial con textos como `\"depósito 50\"` y `\"retiro 30\"`, solo de las operaciones exitosas y en orden (una transferencia es un retiro en una cuenta y un depósito en la otra; el saldo inicial no cuenta). Arriba, prueba tu clase.",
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
''',
  quiz=[
    ("¿Qué logra `public int Edad { get; private set; }`?",
     ["Que nadie pueda leer Edad", "Que se lea desde fuera pero solo se modifique dentro de la clase", "Que Edad sea constante", "Nada, es lo mismo que un campo"], 1,
     "Es encapsulamiento: lectura pública, escritura restringida a la propia clase."),
    ("¿Para qué sirve el constructor?",
     ["Para borrar el objeto", "Para dejar el objeto en un estado inicial válido al crearlo con `new`", "Para imprimir en consola", "Para heredar"], 1,
     "Se ejecuta al hacer `new` y recibe los datos que el objeto necesita para nacer completo."),
    ("¿Para qué sirve `private set` en una propiedad como `Saldo`?",
     ["Impide leer el valor desde fuera", "Solo la propia clase puede cambiarlo; desde fuera solo se lee", "Convierte la propiedad en una constante", "Oculta la propiedad del código externo"], 1,
     "`get` público + `set` privado: cualquiera puede **leer** el saldo, pero solo los métodos de la clase pueden **modificarlo**, y así controlas las reglas."),
  ])

L(week=5, id="5.2", title="Herencia, interfaces y polimorfismo",
  ideas=[
    "Con `class Hija : Padre` la hija hereda los miembros del padre. Una clase **abstracta** (`abstract`) no se puede instanciar y obliga a las hijas a implementar sus miembros `abstract`.",
    "`virtual` en el padre permite que la hija lo cambie con `override`. `base.Metodo()` llama a la versión del padre.",
    "El **polimorfismo**: una variable del tipo padre puede guardar hijas y cada una responde a su manera: `Figura f = new Circulo(2);`.",
    "Una **interfaz** (`interface IVolador { void Volar(); }`) es un contrato: una clase puede implementar varias (`class Pato : Animal, IVolador, INadador`), pero hereda de una sola clase.",
    "`is` comprueba el tipo (`f is Circulo c`) y `as` intenta convertir devolviendo `null` si no se puede.",
  ],
  code=r'''var animales = new List<Animal> { new Perro("Rex"), new Gato("Misi") };
foreach (Animal a in animales)
    Console.WriteLine(a.Presentarse());

IRuidoso r = new Perro("Toby");
Console.WriteLine(r.HacerRuido());

public interface IRuidoso
{
    string HacerRuido();
}

public abstract class Animal
{
    public string Nombre { get; }
    protected Animal(string nombre) { Nombre = nombre; }

    public abstract string Sonido();
    public virtual string Presentarse() => $"Soy {Nombre} y digo {Sonido()}";
}

public class Perro : Animal, IRuidoso
{
    public Perro(string nombre) : base(nombre) { }
    public override string Sonido() => "guau";
    public string HacerRuido() => "¡GUAU!";
}

public class Gato : Animal
{
    public Gato(string nombre) : base(nombre) { }
    public override string Sonido() => "miau";
    public override string Presentarse() => base.Presentarse() + " (y me estiro)";
}
''',
  exercise="Fábrica de figuras. Crea la clase abstracta `Figura` con un constructor `protected Figura(string nombre)`, la propiedad `Nombre`, el método abstracto `double Area()` y un método `string Describir()` que devuelve `\"<Nombre>: área <área con 2 decimales>\"` usando `Area()` (`\"Círculo: área 3.14\"`). Sus hijas, cada una con su `Area()` y llamando a `: base(...)`: `Circulo(double radio)` con nombre `\"Círculo\"` (área `Math.PI` × radio²), `Cuadrado(double lado)` con `\"Cuadrado\"` y `Triangulo(double baseT, double altura)` con `\"Triángulo\"`. **No** repitas `Describir()` en las hijas. Además, en `public static class Geometria`: `double AreaTotal(IEnumerable<Figura> figuras)` (suma las áreas; vacío → 0) y `Figura? Mayor(IEnumerable<Figura> figuras)` (la de mayor área; la primera si empatan; `null` si no hay). Arriba, imprime un ejemplo.",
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
''',
  quiz=[
    ("¿Qué no puedes hacer con una clase `abstract`?",
     ["Heredar de ella", "Crear un objeto directamente con `new`", "Ponerle métodos", "Ponerle propiedades"], 1,
     "Es una base incompleta: solo se instancian sus hijas concretas."),
    ("¿Cuántas clases puede heredar una clase en C#?",
     ["Una sola, pero puede implementar varias interfaces", "Todas las que quiera", "Ninguna", "Dos como máximo"], 0,
     "C# tiene herencia simple de clases y herencia múltiple de interfaces."),
    ("Si `Figura` es `abstract`, ¿qué pasa con `var f = new Figura();`?",
     ["Crea una figura sin área", "No compila: una clase abstracta no se puede instanciar", "Compila y falla al llamar a `Area()`", "Crea una figura con nombre vacío"], 1,
     "Una clase abstracta es solo una plantilla: no se puede crear con `new`, solo sus hijas concretas (que implementan los miembros abstractos)."),
  ])

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="Manejo de excepciones",
  ideas=[
    "Cuando algo sale mal en tiempo de ejecución, .NET **lanza** una excepción: `FormatException`, `NullReferenceException`, `DivideByZeroException`...",
    "Las atrapas con `try { ... } catch (Tipo e) { ... }`. Puedes encadenar varios `catch`, del más específico al más general. `e.Message` explica qué pasó.",
    "`finally` se ejecuta siempre, haya error o no: ideal para limpiar. `using` cierra solo los recursos (archivos, conexiones).",
    "Tú también lanzas: `throw new ArgumentException(\"Edad inválida\")`. Usa el tipo que describa el problema. No atrapes errores solo para ignorarlos.",
    "Para entradas del usuario prefiere `TryParse` y guardas (`if`) antes que usar excepciones como flujo normal: son más lentas y menos claras.",
  ],
  code=r'''static int Dividir(int a, int b)
{
    if (b == 0) throw new ArgumentException("No se puede dividir entre cero");
    return a / b;
}

try
{
    Console.WriteLine(Dividir(10, 2));
    Console.WriteLine(Dividir(1, 0));
    Console.WriteLine("esta línea no se ejecuta");
}
catch (ArgumentException e)
{
    Console.WriteLine("Error controlado: " + e.Message);
}
finally
{
    Console.WriteLine("finally siempre se ejecuta");
}

try
{
    int[] datos = new int[2];
    datos[5] = 1;
}
catch (Exception e)
{
    Console.WriteLine(e.GetType().Name);
}
''',
  exercise="Registro civil. En `public static class Validador` escribe: (1) `int LeerEdad(string texto)`: ignora los espacios de los extremos; si el texto queda vacío o no es un entero lanza `ArgumentException` con el mensaje `\"Edad inválida\"`; si es un entero fuera de 0 a 120 lanza `ArgumentException` con `\"Edad fuera de rango\"`; si no, devuelve la edad. (2) `int? EdadSegura(string texto)`: usa `LeerEdad` pero devuelve `null` en lugar de lanzar el error (una edad de 0 es válida y no es `null`). (3) `double? PromedioEdades(IEnumerable<string> textos)`: el promedio de las edades válidas de la lista, ignorando las que fallan; `null` si ninguna es válida. Arriba, prueba con `\"25\"`, `\"abc\"` y `\"200\"` usando `try/catch`.",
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
''',
  quiz=[
    ("¿Cuándo se ejecuta el bloque `finally`?",
     ["Solo si hay error", "Solo si no hay error", "Siempre", "Nunca"], 2,
     "Se ejecuta pase lo que pase: con error o sin él. Sirve para liberar recursos."),
    ("¿En qué orden conviene escribir varios `catch`?",
     ["Del más general al más específico", "Del más específico al más general", "Da igual", "Solo puede haber uno"], 1,
     "Si pones `catch (Exception)` primero, atrapa todo y los demás nunca se alcanzan (el compilador lo marca como error)."),
    ("¿Qué imprime `try { Console.Write(\"A\"); throw new Exception(); } catch { Console.Write(\"B\"); } finally { Console.Write(\"C\"); }`?",
     ["AC", "ABC", "AB", "BC"], 1,
     "Se ejecuta el `try` (A), salta al `catch` por la excepción (B) y el `finally` corre siempre (C): `ABC`."),
  ])

L(week=6, id="6.2", title="LINQ: consultas sobre colecciones",
  ideas=[
    "**LINQ** (`using System.Linq;`, ya incluido aquí) agrega métodos a cualquier colección: `Where` (filtrar), `Select` (transformar), `OrderBy`, `Sum`, `Count`, `Any`, `First`, `GroupBy`...",
    "Se encadenan: `numeros.Where(n => n % 2 == 0).Select(n => n + 1).ToList()`. Lo que va dentro es una **lambda**: `n => n * n` significa 'dado n, devuelve n por n'.",
    "Las consultas LINQ son **perezosas**: no se ejecutan hasta que las recorres o llamas a `ToList()`, `ToArray()`, `Sum()`...",
    "`First()` lanza error si no hay elementos; `FirstOrDefault()` devuelve el valor por defecto (null o 0). Con `Any()` preguntas si hay alguno.",
    "`GroupBy` agrupa: `palabras.GroupBy(p => p.Length)` da un grupo por longitud; cada grupo tiene `Key` y sus elementos.",
  ],
  code=r'''int[] numeros = { 5, 2, 8, 1, 9, 4, 6 };

var pares = numeros.Where(n => n % 2 == 0).ToList();
Console.WriteLine("Pares: " + string.Join(", ", pares));
Console.WriteLine("Cuadrados: " + string.Join(", ", numeros.Select(n => n * n)));
Console.WriteLine("Ordenados: " + string.Join(", ", numeros.OrderBy(n => n)));
Console.WriteLine("Suma: " + numeros.Sum() + " | Máximo: " + numeros.Max() + " | Promedio: " + numeros.Average());
Console.WriteLine("¿Alguno mayor a 8? " + numeros.Any(n => n > 8));

string[] palabras = { "sol", "luna", "mar", "cielo", "paz" };
foreach (var g in palabras.GroupBy(p => p.Length).OrderBy(g => g.Key))
    Console.WriteLine($"{g.Key} letras: {string.Join(", ", g)}");
''',
  exercise="En `public static class Consultas` escribe con LINQ: (1) `List<int> CuadradosDePares(IEnumerable<int> numeros)`: los cuadrados de los números pares (el 0 y los negativos pares cuentan), en el mismo orden. (2) `List<string> PalabrasLargas(string[] palabras, int minimo)`: las de largo mayor o igual a `minimo`, en MAYÚSCULAS y ordenadas alfabéticamente. (3) `Dictionary<int, int> ContarPorLongitud(IEnumerable<string> palabras)`: longitud → cuántas palabras tienen esa longitud. (4) `Dictionary<char, List<string>> PorInicial(IEnumerable<string> palabras)`: agrupa las palabras por su letra inicial **en minúscula** (`\"Mar\"` y `\"mono\"` van al grupo `'m'`), con cada grupo ordenado alfabéticamente; ignora las palabras vacías. Arriba, imprime un ejemplo de cada una.",
  solution=r'''Console.WriteLine(string.Join(", ", Consultas.CuadradosDePares(new[] { 1, 2, 3, 4 })));
Console.WriteLine(string.Join(", ", Consultas.PalabrasLargas(new[] { "sol", "cielo", "luna" }, 4)));
foreach (var par in Consultas.ContarPorLongitud(new[] { "sol", "mar", "luna" }))
    Console.WriteLine($"{par.Key} letras: {par.Value}");
foreach (var par in Consultas.PorInicial(new[] { "sol", "mar", "sal", "mono" }))
    Console.WriteLine($"{par.Key}: {string.Join(", ", par.Value)}");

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
''',
  quiz=[
    ("¿Qué devuelve `new[] { 1, 2, 3, 4 }.Where(n => n > 2).Count()`?",
     ["2", "3", "4", "1"], 0,
     "`Where` deja el 3 y el 4: son 2 elementos."),
    ("¿Qué significa que LINQ sea perezoso?",
     ["Que es lento", "Que la consulta no se ejecuta hasta que se recorre o se llama `ToList()`", "Que solo sirve con listas", "Que ignora los errores"], 1,
     "Armar la consulta no hace el trabajo: se ejecuta al pedir los resultados."),
    ("¿Cuándo se calcula realmente `var q = numeros.Where(n => n > 2);`?",
     ["Al escribir esa línea", "Cuando se recorre `q` (foreach, ToList, Count...)", "Nunca: `Where` no ejecuta nada", "Al compilar el programa"], 1,
     "LINQ usa **ejecución diferida**: `Where` solo describe la consulta; se ejecuta al recorrer el resultado (con `foreach`, `ToList()`, `Count()`...)."),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="Records, enums y null-safety",
  ideas=[
    "Un **record** es una clase pensada para datos: `public record Producto(string Nombre, decimal Precio);` te da constructor, propiedades de solo lectura, `ToString` y comparación **por valor** (`==` compara el contenido).",
    "Los records son inmutables: para 'cambiar' uno creas una copia con `with`: `var barato = p with { Precio = 5m };`.",
    "Un **enum** es un conjunto de nombres: `public enum Nivel { Bajo, Medio, Alto }`. Se combina de maravilla con `switch`.",
    "**Null-safety**: con `string` el compilador asume que no es `null`; si puede serlo, se escribe `string?` y te avisa si lo usas sin comprobar.",
    "Operadores contra el null: `x?.Length` (si x es null, da null), `x ?? \"por defecto\"` y `x ??= valor`. `x!` le dice al compilador 'confía en mí' (úsalo poco).",
  ],
  code=r'''var p = new Producto("Mouse", 25m);
var q = new Producto("Mouse", 25m);
Console.WriteLine(p);
Console.WriteLine("¿Iguales por valor? " + (p == q));
var oferta = p with { Precio = 20m };
Console.WriteLine(oferta.Precio + " (original: " + p.Precio + ")");

Nivel n = Nivel.Medio;
string texto = n switch
{
    Nivel.Bajo => "reponer ya",
    Nivel.Medio => "vigilar",
    _ => "todo bien",
};
Console.WriteLine($"{n}: {texto}");

string? apodo = null;
Console.WriteLine(apodo?.Length ?? -1);
Console.WriteLine(apodo ?? "sin apodo");

public record Producto(string Nombre, decimal Precio);
public enum Nivel { Bajo, Medio, Alto }
''',
  exercise="Define `public record Producto(string Nombre, decimal Precio)` y `public enum Nivel { Bajo, Medio, Alto }`. En `public static class Inventario` escribe: (1) `Nivel Clasificar(int cantidad)`: menos de 10 → Bajo, de 10 a 49 → Medio, 50 o más → Alto (los negativos son Bajo). (2) `string NombreSeguro(Producto? p)`: el nombre, o `\"Sin producto\"` si es null. (3) `Producto ConDescuento(Producto p, decimal porcentaje)`: un producto **nuevo** (con `with`) con el precio rebajado ese porcentaje (10 % sobre 100 → 90); si `porcentaje` es menor que 0 o mayor que 100 lanza `ArgumentException` con `\"Porcentaje inválido\"`. (4) `Producto? MasCaro(IEnumerable<Producto?> productos)`: el de mayor precio ignorando los `null` (el primero si empatan; `null` si no hay ninguno). Arriba, prueba.",
  solution=r'''var mouse = new Producto("Mouse", 100m);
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
''',
  quiz=[
    ("Dos records con los mismos datos, ¿qué da `a == b`?",
     ["false, siempre son objetos distintos", "true, se comparan por valor", "Error de compilación", "Depende de la memoria"], 1,
     "Los records implementan igualdad por valor; con una clase normal `==` compara referencias."),
    ("¿Qué hace `texto?.Length`?",
     ["Falla si texto es null", "Devuelve null si texto es null; si no, su longitud", "Convierte texto en entero", "Siempre devuelve 0"], 1,
     "El operador `?.` corta la cadena en null en vez de lanzar `NullReferenceException`."),
    ("Si `P` es un `record`, ¿qué imprime `Console.WriteLine(new P(\"x\", 1) == new P(\"x\", 1));`?",
     ["False: son dos objetos distintos", "True: los records se comparan por valor", "No compila", "Depende de la memoria"], 1,
     "A diferencia de una clase normal, un `record` compara **por valor**: mismos datos, son iguales (`True`)."),
  ])

L(week=7, id="7.2", title="Asincronía: Task y async/await",
  ideas=[
    "Operaciones lentas (red, disco, bases de datos) no deben bloquear el programa. En C# se modelan con `Task` (no devuelve valor) y `Task<T>` (devuelve un `T` en el futuro).",
    "Un método `async` devuelve `Task`/`Task<T>` y dentro usa `await` para esperar sin bloquear: `string s = await ObtenerAsync();`. Por convención, su nombre termina en `Async`.",
    "`await Task.Delay(100)` espera 100 ms (el `Thread.Sleep` de la asincronía). `Task.WhenAll(t1, t2)` espera varias tareas a la vez.",
    "Los errores viajan con la tarea: un `await` sobre una tarea fallida lanza su excepción, que puedes atrapar con `try/catch` normal.",
    "En programas de consola con sentencias de nivel superior puedes usar `await` directamente. Evita `.Result` y `.Wait()` fuera de pruebas: pueden bloquear.",
  ],
  code=r'''Console.WriteLine("Inicio");
string saludo = await SaludarAsync("Ana");
Console.WriteLine(saludo);

// Tres tareas "a la vez": tardan lo de la más lenta, no la suma.
var tareas = new[] { DoblarAsync(1, 60), DoblarAsync(2, 20), DoblarAsync(3, 40) };
int[] resultados = await Task.WhenAll(tareas);
Console.WriteLine("Resultados: " + string.Join(", ", resultados));

try
{
    await FallarAsync();
}
catch (InvalidOperationException e)
{
    Console.WriteLine("Atrapado: " + e.Message);
}

static async Task<string> SaludarAsync(string nombre)
{
    await Task.Delay(30);
    return $"Hola, {nombre}";
}

static async Task<int> DoblarAsync(int n, int ms)
{
    await Task.Delay(ms);
    return n * 2;
}

static async Task FallarAsync()
{
    await Task.Delay(10);
    throw new InvalidOperationException("la tarea falló");
}
''',
  exercise="Directorio de usuarios. En `public static class Servicio` escribe: (1) `Task EsperarAsync(int ms)`: espera ese tiempo con `Task.Delay`. (2) `Task<string> ObtenerUsuarioAsync(int id)`: espera **100 ms** y devuelve `\"Ana\"` para el id 1 y `\"Luis\"` para el 2; para cualquier otro lanza `KeyNotFoundException` con el mensaje `\"Usuario no encontrado\"`. (3) `Task<string> NombreDeAsync(int id)`: usa el anterior y, si falla, devuelve `\"desconocido\"`. (4) `Task<string[]> NombresDeVariosAsync(int[] ids)`: devuelve los nombres en el **mismo orden** que los ids, pero consultándolos **todos a la vez**: con 5 ids no debe tardar 500 ms sino cerca de 100. Arriba, usa `await` para imprimir los nombres de los ids 1 y 9.",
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
''',
  quiz=[
    ("¿Qué devuelve un método `async` que produce un `int`?",
     ["int", "Task<int>", "void", "Task"], 1,
     "Devuelve `Task<int>`: una promesa de entregar el entero. Con `await` obtienes el valor."),
    ("¿Qué ventaja tiene `await Task.Delay(1000)` sobre `Thread.Sleep(1000)`?",
     ["Espera más tiempo", "No bloquea el hilo mientras espera", "No necesita async", "Ninguna"], 1,
     "Con `await` el hilo queda libre para hacer otro trabajo mientras pasa el tiempo."),
    ("¿Qué pasa si un método `async Task` no contiene ningún `await`?",
     ["No compila", "Compila con una advertencia y se ejecuta de forma síncrona", "Nunca se ejecuta", "Siempre corre en otro hilo"], 1,
     "El compilador avisa (CS1998) de que el método no espera nada y lo ejecuta de forma síncrona: `async` por sí solo no crea paralelismo."),
  ])

# ---------------------------------------------------------------- SEMANA 8
L(week=8, id="8.1", title="Genéricos, lambdas y delegados",
  ideas=[
    "Los **genéricos** escriben código para cualquier tipo: `List<T>`, `Dictionary<K, V>`... y también los tuyos: `class Caja<T>`, `static T Primero<T>(List<T> xs)`.",
    "`Func<T, R>` es un tipo para funciones que reciben `T` y devuelven `R`; `Action<T>` no devuelve nada; `Predicate<T>`/`Func<T, bool>` decide sí o no. Son **delegados**.",
    "Una **lambda** `x => x * 2` es una función sin nombre que puedes pasar como argumento. Así funciona todo LINQ.",
    "Una restricción como `where T : IComparable<T>` exige que `T` sepa compararse, para poder usar `CompareTo`.",
    "Las colecciones genéricas ya existentes (`Stack<T>`, `Queue<T>`) son buenos modelos para construir las tuyas.",
  ],
  code=r'''Func<int, int> triple = x => x * 3;
Console.WriteLine(triple(7));

Action<string> gritar = s => Console.WriteLine(s.ToUpper() + "!");
gritar("hola");

Console.WriteLine(string.Join(", ", Herramientas.Transformar(new[] { 1, 2, 3 }, n => n * 10)));
Console.WriteLine(string.Join(", ", Herramientas.Transformar(new[] { "a", "bb" }, s => s.Length)));
Console.WriteLine(Herramientas.Mayor(3, 9) + " " + Herramientas.Mayor("pera", "manzana"));

var caja = new Caja<string>("tesoro");
Console.WriteLine(caja.Contenido + " " + caja);

public static class Herramientas
{
    public static List<R> Transformar<T, R>(IEnumerable<T> items, Func<T, R> f)
    {
        var resultado = new List<R>();
        foreach (T item in items) resultado.Add(f(item));
        return resultado;
    }

    public static T Mayor<T>(T a, T b) where T : IComparable<T> => a.CompareTo(b) >= 0 ? a : b;
}

public class Caja<T>
{
    public T Contenido { get; }
    public Caja(T contenido) { Contenido = contenido; }
    public override string ToString() => $"Caja<{typeof(T).Name}>";
}
''',
  exercise="Crea la clase genérica `public class Pila<T>` con `void Push(T item)`, `T Pop()` (lanza `InvalidOperationException` con el mensaje `\"La pila está vacía\"` si no hay elementos), `T Peek()` (mira la cima sin sacarla; mismo error si está vacía) y la propiedad `int Count`. El último en entrar es el primero en salir. Además, en `public static class Funciones`: `List<T> Filtrar<T>(IEnumerable<T> items, Func<T, bool> condicion)`, `int Contar<T>(IEnumerable<T> items, Func<T, bool> condicion)`, `List<R> Mapear<T, R>(IEnumerable<T> items, Func<T, R> transformar)` y `T Mayor<T>(IEnumerable<T> items, Func<T, int> puntaje)` (el elemento de mayor puntaje; el primero si empatan; si no hay elementos lanza `InvalidOperationException` con `\"Sin elementos\"`). Escribe tú el código (sin `Stack<T>` ni LINQ) y pruébalo arriba.",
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
''',
  quiz=[
    ("¿Qué es `Func<int, string>`?",
     ["Un entero que contiene un texto", "Una función que recibe un int y devuelve un string", "Una clase genérica con dos campos", "Un error de sintaxis"], 1,
     "En `Func<..., R>` el último tipo es lo que devuelve y los anteriores son los parámetros."),
    ("En `Caja<T>`, ¿qué es `T`?",
     ["Una clase llamada T", "Un tipo que se decide al usar la clase, como `Caja<int>`", "Una constante", "Un método"], 1,
     "Es un parámetro de tipo: la misma clase sirve para enteros, textos u objetos."),
    ("¿Qué tipo tiene `x` en `Func<int, string> f = n => n.ToString(); var x = f(5);`?",
     ["int", "string", "Func<int, string>", "object"], 1,
     "`f` es una función que recibe un `int` y devuelve un `string`: al llamarla, `x` es un `string`."),
  ])

L(week=8, id="8.2", title="Tu primer backend (simulado)",
  ideas=[
    "Un backend recibe **peticiones** (método + ruta + datos) y devuelve **respuestas** (código de estado + datos). Los códigos: 200 OK, 201 Creado, 400 petición inválida, 404 no encontrado.",
    "En ASP.NET Core un *minimal API* se escribe como `app.MapGet(\"/productos\", () => lista);`. Aquí simulamos la misma idea **en memoria**, sin red: tu clase `Servidor` recibe un objeto `Peticion` y devuelve una `Respuesta`.",
    "Los **records** son perfectos para esto: `Peticion`, `Respuesta` y `Producto` son solo datos.",
    "Una `List<Producto>` hace de base de datos. Cada servidor tiene la suya (un campo de instancia, no `static`).",
    "El enrutado se hace con `switch` sobre el método y la ruta; las rutas con id (`/productos/2`) se leen con `StartsWith` y `int.TryParse`.",
  ],
  code=r'''var api = new Servidor();
Mostrar(api.Manejar(new Peticion("GET", "/saludo")));
Mostrar(api.Manejar(new Peticion("GET", "/items/2")));
Mostrar(api.Manejar(new Peticion("GET", "/items/9")));
Mostrar(api.Manejar(new Peticion("POST", "/items", "Libro")));
Mostrar(api.Manejar(new Peticion("POST", "/items", "")));
Mostrar(api.Manejar(new Peticion("GET", "/nada")));

static void Mostrar(Respuesta r) => Console.WriteLine($"{r.Status} -> {r.Cuerpo}");

public record Peticion(string Metodo, string Ruta, string? Cuerpo = null);
public record Respuesta(int Status, object? Cuerpo);

public class Servidor
{
    private readonly List<string> _items = new() { "Pan", "Leche" };

    public Respuesta Manejar(Peticion p)
    {
        if (p.Metodo == "GET" && p.Ruta == "/saludo") return new Respuesta(200, "¡Hola desde el servidor!");

        if (p.Metodo == "GET" && p.Ruta.StartsWith("/items/") && int.TryParse(p.Ruta.Substring(7), out int id))
        {
            if (id < 1 || id > _items.Count) return new Respuesta(404, "No existe");
            return new Respuesta(200, _items[id - 1]);
        }

        if (p.Metodo == "POST" && p.Ruta == "/items")
        {
            if (string.IsNullOrWhiteSpace(p.Cuerpo)) return new Respuesta(400, "Falta el nombre");
            _items.Add(p.Cuerpo);
            return new Respuesta(201, p.Cuerpo);
        }

        return new Respuesta(404, "Ruta desconocida");
    }
}
''',
  exercise="Simula una API de productos con borrado. Escribe los records `public record Producto(int Id, string Nombre, decimal Precio)`, `public record Peticion(string Metodo, string Ruta, Producto? Cuerpo = null)` y `public record Respuesta(int Status, object? Cuerpo)`, y la clase `public class Servidor` con `Respuesta Manejar(Peticion p)`. Cada `Servidor` tiene sus propios datos iniciales: id 1 Teclado 30, id 2 Mouse 12. Rutas **exactas**:\n\n- `GET /productos` → 200 con una **copia** de la `List<Producto>` completa.\n- `GET /productos/<id>` → 200 con ese producto; si el id no existe o no es un número → 404 con el texto `\"No encontrado\"`.\n- `DELETE /productos/<id>` → 200 con el producto eliminado, o 404 igual que arriba.\n- `POST /productos` con un `Cuerpo` → crea el producto con el siguiente id (3, 4...) y responde 201 con el producto creado; responde 400 con el texto `\"Datos inválidos\"` si falta el cuerpo, el nombre es vacío o solo espacios, o el precio es 0 o menos. Los ids nuevos siguen contando hacia adelante: **nunca se reutiliza** el id de un producto borrado ni se gasta uno en un POST inválido.\n- Cualquier otra ruta o método (incluida `/productos/2/extra`) → 404.\n\nArriba, prueba algunas peticiones.",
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
        int i = _productos.FindIndex(x => x.Id == id);
        if (i < 0) return new Respuesta(404, "No encontrado");

        var producto = _productos[i];
        if (p.Metodo == "DELETE") _productos.RemoveAt(i);
        return new Respuesta(200, producto);
    }
}
''',
  quiz=[
    ("¿Qué código de estado HTTP indica 'recurso creado'?",
     ["200", "201", "400", "404"], 1,
     "201 Created: se usa tras un POST exitoso. 200 es 'OK' general."),
    ("¿Por qué la lista de productos es un campo de instancia y no `static`?",
     ["Porque static no existe en C#", "Para que cada servidor tenga sus propios datos", "Para que sea más rápido", "Es obligatorio"], 1,
     "Con `static` todos los servidores compartirían la misma lista y las pruebas se contaminarían entre sí."),
    ("¿Qué código HTTP devuelve normalmente un `POST` que crea un recurso con éxito?",
     ["200", "201", "204", "400"], 1,
     "`201 Created` significa que se creó un recurso nuevo. `200` es éxito general, `204` éxito sin contenido y `400` petición inválida."),
  ])

L(week=8, id="8.3", title="Proyecto final: gestor de tareas",
  ideas=[
    "Es hora de juntar todo: clases, `List<T>`, métodos, entrada con `Console.ReadLine()`, bucles, `switch` y validación. Este proyecto va directo a tu portafolio.",
    "Separa responsabilidades: una clase de dominio (`GestorTareas`) con la lógica y un programa principal con el menú. Así la lógica se puede probar sola.",
    "El menú lee opciones hasta que llegue `0` **o se acabe la entrada** (`ReadLine()` devuelve `null`). Así tu programa también termina cuando se ejecuta sin más datos.",
    "Usa `int.TryParse` para leer números sin que un error del usuario tumbe el programa.",
    "Cuando este proyecto funcione, el siguiente paso real es ASP.NET Core con Entity Framework: lo que ya sabes (clases, LINQ, async) es la base.",
  ],
  code=r'''var gestor = new GestorTareas();
gestor.Agregar("Estudiar C#");
gestor.Agregar("Hacer ejercicio");
gestor.Completar(1);
foreach (string linea in gestor.Listar())
    Console.WriteLine(linea);
Console.WriteLine("Pendientes: " + gestor.Pendientes());

public class GestorTareas
{
    private record Tarea(int Id, string Titulo, bool Hecha);
    private readonly List<Tarea> _tareas = new();

    public int Agregar(string titulo)
    {
        int id = _tareas.Count + 1;
        _tareas.Add(new Tarea(id, titulo, false));
        return id;
    }

    public bool Completar(int id)
    {
        int i = _tareas.FindIndex(t => t.Id == id);
        if (i < 0) return false;
        _tareas[i] = _tareas[i] with { Hecha = true };
        return true;
    }

    public int Pendientes() => _tareas.Count(t => !t.Hecha);

    public List<string> Listar() => _tareas.Select(t => $"[{(t.Hecha ? "x" : " ")}] {t.Titulo}").ToList();
}
''',
  exercise="Proyecto final: gestor de tareas con papelera. La clase `public class GestorTareas` tiene: `int Agregar(string titulo)` (añade una tarea pendiente y devuelve **cuántas tareas hay**), `bool Completar(int numero)` (marca la tarea número 1, 2, 3…; `true`, o `false` si el número no existe), `bool Eliminar(int numero)` (la quita de la lista y devuelve `true`, o `false` si el número no es válido; los números se recorren), `int Pendientes()` y `List<string> Listar()` con líneas `\"[x] Comprar pan\"` (hecha) o `\"[ ] Estudiar\"` (pendiente).\n\nEl programa principal lee opciones con `Console.ReadLine()`, **sin imprimir menú**: `1` agrega (lee el título en la línea siguiente; no imprime nada), `2` lista (cada línea de `Listar()` como `<n>. <línea>` y después `Pendientes: <n>`), `3` completa (lee el número en la línea siguiente), `4` elimina (lee el número) y `0` sale. Si completar o eliminar falla, o el número no es un entero, imprime `No existe esa tarea`; una opción desconocida imprime `Opción no válida`. Debe terminar también si la entrada se acaba (`ReadLine()` devuelve `null`). Al salir imprime `¡Hasta pronto!`.\n\nEl calificador carga tu clase sin ejecutar el menú y además lo ejecuta con datos de prueba.",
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
            for (int i = 0; i < lineas.Count; i++)
                Console.WriteLine($"{i + 1}. {lineas[i]}");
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
''',
  solution_stdin="1\nComprar pan\n1\nEstudiar C#\n3\n1\n2\n0\n",
  quiz=[
    ("¿Por qué separar la lógica (`GestorTareas`) del menú?",
     ["Porque C# lo exige", "Para poder probar y reutilizar la lógica sin la entrada/salida", "Para que compile más rápido", "No tiene ninguna ventaja"], 1,
     "Una clase sin `Console` se prueba sola y se reutiliza después en una API web o una app de escritorio."),
    ("¿Cómo detectas que se acabó la entrada con `Console.ReadLine()`?",
     ["Devuelve una cadena vacía", "Devuelve null", "Lanza una excepción", "Devuelve \"fin\""], 1,
     "Al llegar al final de la entrada, `ReadLine()` devuelve `null`: por eso su tipo es `string?`."),
    ("¿Qué hace `continue` dentro de un `while`?",
     ["Sale del bucle", "Salta a la siguiente vuelta, sin terminar la actual", "Detiene el programa", "Repite la vuelta actual desde el principio"], 1,
     "`continue` abandona lo que queda de esta vuelta y vuelve a evaluar la condición; `break` es el que sale del bucle."),
  ])
