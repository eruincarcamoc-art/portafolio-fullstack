# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Despertando al compilador", "Primer WriteLine", "Le das tus primeras órdenes a la máquina y el compilador las revisa antes de ejecutarlas."),
    2: ("Decisiones y vueltas", "Domador de Bucles", "Tu programa aprende a elegir caminos y a repetir lo aburrido por ti."),
    3: ("Cajas y recetas", "Chef de Métodos", "Guarda muchos datos en fila y escribe recetas que puedes cocinar mil veces."),
    4: ("Palabras y diccionarios", "Rey del Dictionary", "Manipula texto y busca datos por clave al instante."),
    5: ("Fábrica de objetos", "Arquitecto de Clases", "Diseña moldes, protege tus datos y crea familias de objetos."),
    6: ("Errores y consultas", "Ninja de LINQ", "Escudos contra errores y consultas que filtran listas en una línea."),
    7: ("C# moderno", "Domador del Tiempo", "Records, null-safety y código que sabe esperar sin congelarse."),
    8: ("Modo backend", "Maestro C#", "Genéricos, una API simulada en memoria y un proyecto de portafolio."),
}

FUN = {
    "1.1": dict(
        hook="Escribes una línea, el compilador de .NET la revisa con lupa y solo entonces la máquina se pone en marcha. Hoy conoces a tu nuevo corrector de estilo, de paciencia muy corta.",
        dato="El nombre C# se lee «C sharp», como el sostenido musical que sube un tono a una nota. Es un guiño a la idea de ser un C mejorado.",
        bug="Olvidar el `;` o escribir `console.WriteLine` en minúscula. C# distingue mayúsculas y el compilador te marca el error antes de correr."),
    "1.2": dict(
        hook="En C# cada variable nace con un tipo y no lo cambia jamás: si dice `int`, rechazará tu `\"hola\"` con un error rojo y mucha dignidad.",
        dato="`0.1 + 0.2 == 0.3` es `false` con `double`, pero `0.1m + 0.2m == 0.3m` es `true` con `decimal`. Por eso el dinero se guarda en `decimal`.",
        bug="Escribir `decimal precio = 12.5;` sin la `m`: `12.5` es un `double` y C# no lo convierte solo a `decimal`. Hay que escribir `12.5m`."),
    "1.3": dict(
        hook="Tu programa pasa del monólogo a la conversación: `Console.ReadLine()` espera, tú tecleas y, sorpresa, lo que llega siempre es texto, hasta el número 25.",
        dato="`Console.ReadLine()` devuelve `null` cuando ya no hay más entrada, y por eso su tipo es `string?`.",
        bug="Hacer `int.Parse` de un texto como \"abc\": lanza `FormatException`. Con `int.TryParse` el programa no se cae."),
    "2.1": dict(
        hook="Tu programa llega a un cruce con letrero: `if` mira la condición y toma la calle de la derecha o la de la izquierda, nunca las dos.",
        dato="La expresión `switch` con `=>` llegó en C# 8 (2019) y reemplazó muchos `switch` largos con `break` en cada caso.",
        bug="Escribir `if (x = 5)`: en C# ni compila, porque una asignación de entero no es un `bool`. El compilador te cuida."),
    "2.2": dict(
        hook="Un bucle es el empleado que repite la misma tarea sin quejarse, sin sindicato y sin pausa para el café. Úsalo con cariño.",
        dato="Dentro de un `foreach` no puedes agregar ni quitar elementos de la `List` que recorres: lanza `InvalidOperationException`.",
        bug="Usar `<=` en vez de `<` al recorrer un arreglo: el bucle visita una posición de más y lanza `IndexOutOfRangeException`."),
    "3.1": dict(
        hook="Un arreglo es un casillero de gimnasio: puertas numeradas y de tamaño fijo, con la fila arrancando en cero para que nadie se confíe.",
        dato="Desde C# 8 puedes escribir `lista[^1]` para el último elemento: el índice `^1` cuenta desde el final.",
        bug="Crear `new int[3]` y creer que está vacío: C# lo llena de ceros, y uno de textos se llena de `null`."),
    "3.2": dict(
        hook="Un método es un favorito de tu teléfono: tocas un nombre y se ejecuta una secuencia entera sin que marques cada número.",
        dato="Un método puede devolver varios valores a la vez con una tupla: `(int Min, int Max)`.",
        bug="Olvidar el `return` en algún camino: el compilador lo detecta con el error CS0161 (no todas las rutas devuelven un valor)."),
    "4.1": dict(
        hook="Tu app puede ser genial, pero el usuario solo ve letras: títulos, saludos, errores. Hoy aprendes a cortarlas, pegarlas y darles la vuelta.",
        dato="La interpolación `$\"Hola {nombre}\"` llegó con C# 6, en 2015.",
        bug="Comparar con `==` esperando ignorar mayúsculas: `\"Ana\" == \"ana\"` es `false`. Usa `string.Equals(a, b, StringComparison.OrdinalIgnoreCase)`."),
    "4.2": dict(
        hook="Un `Dictionary` es un guardarropa con fichas: entregas el número y te devuelven tu abrigo sin revisar toda la fila de perchas.",
        dato="Buscar en un `Dictionary` toma, en promedio, un tiempo casi constante sin importar cuántos elementos tenga: se basa en tablas hash.",
        bug="Llamar `d.Add(clave, valor)` con una clave repetida lanza `ArgumentException`. Con `d[clave] = valor` la sobrescribes sin drama."),
    "5.1": dict(
        hook="Una clase es el formulario en blanco; cada objeto es ese formulario ya llenado con los datos de una persona distinta.",
        dato="Las propiedades automáticas (`{ get; set; }`) llegaron con C# 3.0, en 2007, para ahorrar escribir campos y métodos a mano.",
        bug="Poner todo `public` y modificar los datos desde cualquier parte. Con `private set` proteges el estado del objeto."),
    "5.2": dict(
        hook="Con herencia y polimorfismo tratas distintas cosas igual: le dices `Area()` a cualquier figura y cada una sabe qué hacer.",
        dato="En C# todos los tipos, incluso `int`, heredan en última instancia de `System.Object`.",
        bug="Olvidar `override` o `virtual`: sin ellos el método del hijo solo esconde al del padre y el polimorfismo no funciona."),
    "6.1": dict(
        hook="Los errores son inevitables; lo que cambia es si tu programa se cae o los maneja con elegancia.",
        dato="Un bloque `finally` se ejecuta aunque dentro del `try` haya un `return`.",
        bug="Un `catch (Exception) { }` vacío: tragarse el error sin hacer nada esconde los bugs en lugar de resolverlos."),
    "6.2": dict(
        hook="LINQ te deja preguntar a tus listas casi en español: dame los pares, ordénalos, súmalos.",
        dato="LINQ llegó con C# 3.0 y .NET Framework 3.5, en 2007.",
        bug="Llamar `First()` sobre una lista vacía: `InvalidOperationException`. Usa `FirstOrDefault()` o `Any()`."),
    "7.1": dict(
        hook="Los records son clases para datos y el null-safety es el escudo del compilador contra el temido NullReferenceException.",
        dato="Un `record` te regala `Equals`, `GetHashCode` y `ToString` ya escritos, y `with` crea una copia cambiando solo lo que indiques.",
        bug="Usar `!` por todos lados para callar las advertencias: apagas la alarma, no apagas el incendio."),
    "7.2": dict(
        hook="Con async/await tu programa espera una respuesta lenta sin quedarse congelado, como pedir una pizza y seguir con tu vida.",
        dato="`async`/`await` llegaron con C# 5, en 2012, y después otros lenguajes copiaron la idea.",
        bug="Llamar `.Result` o `.Wait()` en vez de `await`: puede bloquear el programa y, en algunas aplicaciones, provocar un interbloqueo."),
    "8.1": dict(
        hook="Los genéricos son moldes con comodín: una sola `Pila<T>` sirve para enteros, textos o clientes.",
        dato="Los genéricos llegaron a C# 2.0 en 2005; antes las colecciones guardaban `object` y había que convertir a mano.",
        bug="Olvidar la restricción `where T : IComparable<T>` y que `a.CompareTo(b)` no compile: el compilador no sabe si T se puede comparar."),
    "8.2": dict(
        hook="Cada vez que abres una app, un backend recibe peticiones y responde con un código. Hoy lo simulas entero en memoria.",
        dato="Los minimal APIs de ASP.NET Core llegaron con .NET 6, en 2021, y permiten una API entera en unas pocas líneas.",
        bug="Guardar los datos en un campo `static`: todos los servidores comparten la lista y los resultados se contaminan."),
    "8.3": dict(
        hook="Un proyecto final es tu carta de presentación: junta todo lo aprendido en algo que funciona de punta a punta.",
        dato="`dotnet new console` crea un proyecto de consola listo; el mismo código de este curso funciona allí.",
        bug="Mezclar lógica y entrada/salida en un solo bloque: después es imposible probar o reutilizar la lógica."),
}
