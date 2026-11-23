# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): más difíciles que cualquier misión de su semana, cronometrados y sin
# pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]… (la mayoría ocultas 🔒).

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8,
         title="Jefe final: la cuenta regresiva del cohete",
         statement="""El cohete **Calcetín-1** despega dentro de una cantidad de segundos y el centro de control necesita un reloj legible.

Lee con `Console.ReadLine()` un entero `s >= 0` de segundos e imprime **exactamente dos líneas**:

1. `<d> d <h> h <m> m <s> s`: el tiempo descompuesto en días, horas, minutos y segundos, usando el máximo posible de cada unidad (por ejemplo, `3661` es `0 d 1 h 1 m 1 s`).
2. `Minutos totales: <s ÷ 60>`: la misma cantidad en minutos con **dos decimales** (`90` → `1.50`; usa `{valor:F2}`).

Te servirán `%` y `/` entre enteros. Se prueba con muchas entradas, incluido el 0.""",
         starter="""int total = int.Parse(Console.ReadLine() ?? "0");
// Tu cuenta regresiva aquí
""",
         stdin="3661\n",
         solution=r'''int total = int.Parse(Console.ReadLine() ?? "0");
int dias = total / 86400;
int horas = total % 86400 / 3600;
int minutos = total % 3600 / 60;
int segundos = total % 60;
Console.WriteLine($"{dias} d {horas} h {minutos} m {segundos} s");
Console.WriteLine($"Minutos totales: {total / 60.0:F2}");
'''),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el dragón de Collatz",
         statement="""Un dragón guarda un número `n` y se aburre con este juego: si el número es **par** lo divide entre 2; si es **impar** lo multiplica por 3 y le suma 1; y repite hasta llegar a **1**. Se dice que siempre termina... pero nadie lo ha demostrado.

Lee con `Console.ReadLine()` el número `n` e imprime **tres líneas**:

- `Pasos: <k>`: cuántas veces aplicó la regla hasta llegar a 1.
- `Máximo: <m>`: el valor más grande que apareció en el camino (contando `n`).
- `Pares: <p>`: cuántas veces el número era par (cuando se dividió).

Si el texto no es un entero mayor o igual que 1 (puede ser `abc`, `2.5`, `0` o negativo), imprime solo `Inválido`. Para `n = 1`: `Pasos: 0`, `Máximo: 1`, `Pares: 0`. Usa `long` para que los números grandes no se desborden.""",
         starter="""string? linea = Console.ReadLine();
// Tu juego del dragón aquí
""",
         stdin="6\n",
         solution=r'''string? linea = Console.ReadLine();

if (!long.TryParse(linea, out long n) || n < 1)
{
    Console.WriteLine("Inválido");
}
else
{
    long x = n;
    int pasos = 0;
    long maximo = n;
    int pares = 0;
    while (x != 1)
    {
        if (x % 2 == 0)
        {
            pares++;
            x /= 2;
        }
        else
        {
            x = 3 * x + 1;
        }
        pasos++;
        if (x > maximo) maximo = x;
    }
    Console.WriteLine($"Pasos: {pasos}");
    Console.WriteLine($"Máximo: {maximo}");
    Console.WriteLine($"Pares: {pares}");
}
'''),
    dict(id="D3", week=3, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: la mezcladora del DJ",
         statement="""El DJ **Byte** mezcla listas de reproducción a mano. Ayúdalo con dos métodos estáticos en `public static class Laboratorio`:

1. `int[] Fusionar(int[] a, int[] b)`: recibe dos arreglos **ya ordenados** de menor a mayor y devuelve uno nuevo, también ordenado, con todos los elementos de ambos (los repetidos se conservan). Hazlo en **un solo recorrido** con dos índices: **sin** `Array.Sort`, `OrderBy` ni `Concat`.
2. `int[] Rotar(int[] a, int k)`: devuelve un arreglo nuevo con los elementos desplazados `k` posiciones **a la derecha** (`{1,2,3,4,5}` con `k = 2` → `{4,5,1,2,3}`). Si `k` es negativo rota a la izquierda, y si `|k|` supera el largo da vueltas completas (`k = 7` equivale a `2`). Un arreglo vacío devuelve uno vacío.

Ningún método debe modificar los arreglos recibidos. Arriba de tu clase deja al menos una línea de prueba con `Console.WriteLine`: C# la necesita como punto de arranque (el calificador no la ejecuta).""",
         starter="""Console.WriteLine(string.Join(", ", Laboratorio.Fusionar(new[] { 1, 3, 5 }, new[] { 2, 4 })));
Console.WriteLine(string.Join(", ", Laboratorio.Rotar(new[] { 1, 2, 3, 4, 5 }, 2)));

public static class Laboratorio
{
    public static int[] Fusionar(int[] a, int[] b)
    {
        // Tu código aquí
        return new int[0];
    }

    public static int[] Rotar(int[] a, int k)
    {
        // Tu código aquí
        return new int[0];
    }
}
""",
         solution=r'''Console.WriteLine(string.Join(", ", Laboratorio.Fusionar(new[] { 1, 3, 5 }, new[] { 2, 4 })));
Console.WriteLine(string.Join(", ", Laboratorio.Rotar(new[] { 1, 2, 3, 4, 5 }, 2)));

public static class Laboratorio
{
    public static int[] Fusionar(int[] a, int[] b)
    {
        var res = new int[a.Length + b.Length];
        int i = 0, j = 0, k = 0;
        while (i < a.Length && j < b.Length)
        {
            if (a[i] <= b[j]) res[k++] = a[i++];
            else res[k++] = b[j++];
        }
        while (i < a.Length) res[k++] = a[i++];
        while (j < b.Length) res[k++] = b[j++];
        return res;
    }

    public static int[] Rotar(int[] a, int k)
    {
        int n = a.Length;
        var res = new int[n];
        if (n == 0) return res;
        int d = ((k % n) + n) % n;
        for (int i = 0; i < n; i++)
            res[(i + d) % n] = a[i];
        return res;
    }
}
'''),
    dict(id="D4", week=4, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el espía de los mensajes cifrados",
         statement="""La agencia **Sombra** intercepta mensajes y te pide una caja de herramientas: `public static class Cifrados` con tres métodos estáticos.

1. `string Cesar(string texto, int k)`: cifra desplazando cada letra **A-Z / a-z** `k` posiciones en el alfabeto (dando la vuelta: `z` + 1 = `a`) y conservando mayúsculas y minúsculas. Todo lo demás (espacios, signos, dígitos, `ñ`...) queda igual. `k` puede ser negativo o mayor que 26 (`Cesar("Hola, Mundo!", 3)` → `"Krod, Pxqgr!"`).
2. `bool EsAnagrama(string a, string b)`: `true` si ambos textos usan las mismas letras el mismo número de veces, ignorando **mayúsculas y espacios** (`"Roma"` y `"a mor"` sí lo son).
3. `List<List<string>> AgruparAnagramas(string[] palabras)`: agrupa las palabras que son anagramas entre sí. Los grupos salen en el orden en que aparece su primera palabra y, dentro de cada grupo, las palabras conservan el orden de entrada y su forma original. Arriba de tu clase deja al menos una línea de prueba con `Console.WriteLine`: C# la necesita como punto de arranque (el calificador no la ejecuta).""",
         starter="""Console.WriteLine(Cifrados.Cesar("Hola, Mundo!", 3));
Console.WriteLine(Cifrados.EsAnagrama("Roma", "a mor"));

public static class Cifrados
{
    public static string Cesar(string texto, int k)
    {
        // Tu código aquí
        return texto;
    }

    public static bool EsAnagrama(string a, string b)
    {
        // Tu código aquí
        return false;
    }

    public static List<List<string>> AgruparAnagramas(string[] palabras)
    {
        // Tu código aquí
        return new List<List<string>>();
    }
}
""",
         solution=r'''Console.WriteLine(Cifrados.Cesar("Hola, Mundo!", 3));
Console.WriteLine(Cifrados.EsAnagrama("Roma", "a mor"));

public static class Cifrados
{
    public static string Cesar(string texto, int k)
    {
        var sb = new StringBuilder();
        int d = ((k % 26) + 26) % 26;
        foreach (char c in texto)
        {
            if (c >= 'a' && c <= 'z') sb.Append((char)('a' + (c - 'a' + d) % 26));
            else if (c >= 'A' && c <= 'Z') sb.Append((char)('A' + (c - 'A' + d) % 26));
            else sb.Append(c);
        }
        return sb.ToString();
    }

    private static string Firma(string s)
    {
        char[] letras = s.ToLower().Replace(" ", "").ToCharArray();
        Array.Sort(letras);
        return new string(letras);
    }

    public static bool EsAnagrama(string a, string b) => Firma(a) == Firma(b);

    public static List<List<string>> AgruparAnagramas(string[] palabras)
    {
        var grupos = new Dictionary<string, List<string>>();
        var orden = new List<string>();
        foreach (string p in palabras)
        {
            string f = Firma(p);
            if (!grupos.ContainsKey(f))
            {
                grupos[f] = new List<string>();
                orden.Add(f);
            }
            grupos[f].Add(p);
        }
        var resultado = new List<List<string>>();
        foreach (string f in orden) resultado.Add(grupos[f]);
        return resultado;
    }
}
'''),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la biblioteca encantada",
         statement="""En la biblioteca encantada los libros desaparecen si nadie lleva la cuenta. Crea `public class Biblioteca` con:

- `bool Agregar(string titulo)`: añade un libro; devuelve `false` (y no hace nada) si ya existía un libro con exactamente ese título.
- `bool Prestar(string socio, string titulo)`: presta el libro al socio. Devuelve `false` si el libro no existe, ya está prestado, o el socio **ya tiene 2 libros** prestados; si no, `true`.
- `bool Devolver(string socio, string titulo)`: `true` solo si ese socio tenía ese libro; el libro vuelve a estar disponible.
- `List<string> Prestados(string socio)`: los títulos que tiene el socio, **en el orden en que los pidió** (una lista vacía si no tiene o no existe). Devuelve una copia: modificarla no cambia la biblioteca.
- `List<string> Disponibles()`: los títulos que nadie tiene prestados, en **orden alfabético** (`string.CompareOrdinal`). Arriba de tu clase deja al menos una línea de prueba con `Console.WriteLine`: C# la necesita como punto de arranque (el calificador no la ejecuta).""",
         starter="""var biblioteca = new Biblioteca();
biblioteca.Agregar("Mapa");
Console.WriteLine(biblioteca.Prestar("ana", "Mapa"));

public class Biblioteca
{
    // Tu código aquí
}
""",
         solution=r'''var biblioteca = new Biblioteca();
biblioteca.Agregar("Mapa");
Console.WriteLine(biblioteca.Prestar("ana", "Mapa"));

public class Biblioteca
{
    private readonly HashSet<string> _libros = new();
    private readonly Dictionary<string, string> _prestamos = new();            // título -> socio
    private readonly Dictionary<string, List<string>> _porSocio = new();       // socio -> títulos

    public bool Agregar(string titulo) => _libros.Add(titulo);

    public bool Prestar(string socio, string titulo)
    {
        if (!_libros.Contains(titulo) || _prestamos.ContainsKey(titulo)) return false;
        if (!_porSocio.TryGetValue(socio, out var lista))
        {
            lista = new List<string>();
            _porSocio[socio] = lista;
        }
        if (lista.Count >= 2) return false;
        lista.Add(titulo);
        _prestamos[titulo] = socio;
        return true;
    }

    public bool Devolver(string socio, string titulo)
    {
        if (!_porSocio.TryGetValue(socio, out var lista) || !lista.Remove(titulo)) return false;
        _prestamos.Remove(titulo);
        return true;
    }

    public List<string> Prestados(string socio)
    {
        return _porSocio.TryGetValue(socio, out var lista) ? new List<string>(lista) : new List<string>();
    }

    public List<string> Disponibles()
    {
        var resultado = new List<string>();
        foreach (string t in _libros)
            if (!_prestamos.ContainsKey(t)) resultado.Add(t);
        resultado.Sort(string.CompareOrdinal);
        return resultado;
    }
}
'''),
    dict(id="D6", week=6, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el contador del bazar",
         statement="""El bazar guarda sus ventas como líneas de texto `producto;cantidad;precio` (por ejemplo `Mouse;2;12.50`). Algunas líneas llegan rotas. Escribe `public static class Ventas` con tres métodos estáticos (usa LINQ donde convenga):

Una línea es **válida** si tiene exactamente 3 campos separados por `;`, el producto (sin espacios en los extremos) no está vacío, la cantidad es un entero **mayor o igual que 1** y el precio es un decimal **mayor que 0**. Los nombres de producto se comparan sin importar mayúsculas y se usan en **minúsculas**.

1. `Dictionary<string, decimal> TotalPorProducto(IEnumerable<string> lineas)`: producto (en minúsculas) → suma de cantidad × precio de sus líneas válidas.
2. `int LineasInvalidas(IEnumerable<string> lineas)`: cuántas líneas no son válidas.
3. `List<string> Top(IEnumerable<string> lineas, int n)`: los `n` productos con mayor total, de mayor a menor; en empate, por nombre alfabético. Si `n <= 0` devuelve una lista vacía.

Ninguna debe lanzar excepciones por datos mal escritos. Arriba de tu clase deja al menos una línea de prueba con `Console.WriteLine`: C# la necesita como punto de arranque (el calificador no la ejecuta).""",
         starter="""Console.WriteLine(Ventas.LineasInvalidas(new[] { "Mouse;2;12.50", "roto" }));

public static class Ventas
{
    // Tu código aquí
}
""",
         solution=r'''Console.WriteLine(Ventas.LineasInvalidas(new[] { "Mouse;2;12.50", "roto" }));

public static class Ventas
{
    private static (string Producto, int Cantidad, decimal Precio)? Leer(string linea)
    {
        string[] partes = linea.Split(';');
        if (partes.Length != 3) return null;
        string nombre = partes[0].Trim().ToLower();
        if (nombre == "") return null;
        if (!int.TryParse(partes[1], out int cantidad) || cantidad < 1) return null;
        if (!decimal.TryParse(partes[2], out decimal precio) || precio <= 0) return null;
        return (nombre, cantidad, precio);
    }

    public static Dictionary<string, decimal> TotalPorProducto(IEnumerable<string> lineas)
    {
        return lineas
            .Select(Leer)
            .Where(v => v != null)
            .Select(v => v!.Value)
            .GroupBy(v => v.Producto)
            .ToDictionary(g => g.Key, g => g.Sum(v => v.Cantidad * v.Precio));
    }

    public static int LineasInvalidas(IEnumerable<string> lineas)
    {
        return lineas.Count(l => Leer(l) == null);
    }

    public static List<string> Top(IEnumerable<string> lineas, int n)
    {
        return TotalPorProducto(lineas)
            .OrderByDescending(p => p.Value)
            .ThenBy(p => p.Key)
            .Take(Math.Max(n, 0))
            .Select(p => p.Key)
            .ToList();
    }
}
'''),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el servidor que no se rinde",
         statement="""Un servidor pierde la conexión a cada rato y tú le enseñas a no rendirse. Escribe `public record Resultado(int Id, bool Ok, string Detalle)` y `public static class Resiliencia` con:

1. `Task<T> ReintentarAsync<T>(Func<int, Task<T>> operacion, int intentos)`: llama a `operacion(n)` con `n = 1, 2, 3...` hasta que **no falle** y devuelve su resultado; no la vuelvas a llamar después de un éxito. Si falla las `intentos` veces, lanza `InvalidOperationException` con el mensaje `Falló tras <intentos> intentos: <mensaje del último error>`. Si `intentos < 1`, lanza `ArgumentException` con `Intentos inválidos`. (La operación puede fallar lanzando la excepción de inmediato o devolviendo una tarea fallida.)
2. `Task<List<Resultado>> ProcesarAsync(int[] ids, Func<int, Task<string>> operacion)`: ejecuta `operacion(id)` para **todos los ids a la vez** (no uno tras otro: 4 operaciones de 100 ms deben tardar cerca de 100 ms, no 400) y devuelve un `Resultado` por id, **en el mismo orden** que `ids`: `Ok = true` con el texto devuelto como `Detalle`, o `Ok = false` con el mensaje de la excepción. Nunca lanza por un fallo de una operación. Arriba de tu clase deja al menos una línea de prueba con `Console.WriteLine`: C# la necesita como punto de arranque (el calificador no la ejecuta).""",
         starter="""Console.WriteLine(await Resiliencia.ReintentarAsync(n => Task.FromResult(n * 10), 3));

public record Resultado(int Id, bool Ok, string Detalle);

public static class Resiliencia
{
    // Tu código aquí
}
""",
         solution=r'''Console.WriteLine(await Resiliencia.ReintentarAsync(n => Task.FromResult(n * 10), 3));

public record Resultado(int Id, bool Ok, string Detalle);

public static class Resiliencia
{
    public static async Task<T> ReintentarAsync<T>(Func<int, Task<T>> operacion, int intentos)
    {
        if (intentos < 1) throw new ArgumentException("Intentos inválidos");
        Exception? ultimo = null;
        for (int n = 1; n <= intentos; n++)
        {
            try
            {
                return await operacion(n);
            }
            catch (Exception e)
            {
                ultimo = e;
            }
        }
        throw new InvalidOperationException($"Falló tras {intentos} intentos: {ultimo!.Message}");
    }

    public static async Task<List<Resultado>> ProcesarAsync(int[] ids, Func<int, Task<string>> operacion)
    {
        var tareas = ids.Select(async id =>
        {
            try
            {
                return new Resultado(id, true, await operacion(id));
            }
            catch (Exception e)
            {
                return new Resultado(id, false, e.Message);
            }
        }).ToList();
        return (await Task.WhenAll(tareas)).ToList();
    }
}
'''),
    dict(id="D8", week=8, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la caché del mago",
         statement="""El mago **Memo** recuerda solo lo último que usó. Crea la clase genérica `public class CacheLru<TClave, TValor> where TClave : notnull` (una caché que, al llenarse, olvida lo que lleva **más tiempo sin usarse**):

- Constructor `CacheLru(int capacidad)`: si `capacidad < 1` lanza `ArgumentException` con `Capacidad inválida`.
- `int Count`: cuántos elementos guarda.
- `void Poner(TClave clave, TValor valor)`: guarda o **reemplaza** el valor y lo marca como el más recientemente usado. Si la clave es nueva y la caché está llena, primero se elimina el menos recientemente usado.
- `TValor Obtener(TClave clave)`: devuelve el valor y lo marca como el más reciente; si no existe lanza `KeyNotFoundException` con `Clave no encontrada`.
- `bool Contiene(TClave clave)`: solo consulta; **no** cuenta como uso.
- `TValor ObtenerOCrear(TClave clave, Func<TClave, TValor> fabrica)`: si la clave existe la devuelve (como `Obtener`); si no, llama a `fabrica(clave)` **una sola vez**, la guarda con `Poner` y devuelve el valor.
- `List<TClave> Claves()`: las claves de la más reciente a la menos reciente. Arriba de tu clase deja al menos una línea de prueba con `Console.WriteLine`: C# la necesita como punto de arranque (el calificador no la ejecuta).""",
         starter="""var cache = new CacheLru<string, int>(2);
cache.Poner("a", 1);
Console.WriteLine(cache.Obtener("a"));

public class CacheLru<TClave, TValor> where TClave : notnull
{
    // Tu código aquí
}
""",
         solution=r'''var cache = new CacheLru<string, int>(2);
cache.Poner("a", 1);
Console.WriteLine(cache.Obtener("a"));

public class CacheLru<TClave, TValor> where TClave : notnull
{
    private readonly int _capacidad;
    private readonly Dictionary<TClave, TValor> _datos = new();
    private readonly List<TClave> _uso = new();      // el último es el más reciente

    public CacheLru(int capacidad)
    {
        if (capacidad < 1) throw new ArgumentException("Capacidad inválida");
        _capacidad = capacidad;
    }

    public int Count => _datos.Count;

    private void Usar(TClave clave)
    {
        _uso.Remove(clave);
        _uso.Add(clave);
    }

    public void Poner(TClave clave, TValor valor)
    {
        if (!_datos.ContainsKey(clave) && _datos.Count == _capacidad)
        {
            TClave viejo = _uso[0];
            _uso.RemoveAt(0);
            _datos.Remove(viejo);
        }
        _datos[clave] = valor;
        Usar(clave);
    }

    public TValor Obtener(TClave clave)
    {
        if (!_datos.TryGetValue(clave, out var valor)) throw new KeyNotFoundException("Clave no encontrada");
        Usar(clave);
        return valor;
    }

    public bool Contiene(TClave clave) => _datos.ContainsKey(clave);

    public TValor ObtenerOCrear(TClave clave, Func<TClave, TValor> fabrica)
    {
        if (_datos.ContainsKey(clave)) return Obtener(clave);
        TValor nuevo = fabrica(clave);
        Poner(clave, nuevo);
        return nuevo;
    }

    public List<TClave> Claves()
    {
        var copia = new List<TClave>(_uso);
        copia.Reverse();
        return copia;
    }
}
'''),
]
