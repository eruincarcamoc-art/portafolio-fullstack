# -*- coding: utf-8 -*-
# Fuente única del curso. Cada lección: teoría, código de ejemplo, ejercicio, solución y quiz.
# `stdin` alimenta al programa cuando usa Scanner (solo para generar la salida de ejemplo).

WEEKS = [
    (1, "Primeros pasos", "Escribir, compilar y ejecutar tu primer programa. Variables, tipos y entrada por teclado."),
    (2, "Control de flujo", "Tomar decisiones y repetir tareas con if, switch y bucles."),
    (3, "Arreglos y métodos", "Guardar varios datos y dividir el código en funciones reutilizables."),
    (4, "Texto y listas", "Dominar String, StringBuilder y ArrayList, las herramientas de uso diario."),
    (5, "Objetos I", "Clases, objetos, constructores y encapsulamiento."),
    (6, "Objetos II", "Herencia, polimorfismo, clases abstractas e interfaces."),
    (7, "Colecciones y errores", "Mapas, conjuntos y manejo de excepciones."),
    (8, "Java moderno y proyecto", "Lambdas, streams, records, enums y un proyecto final."),
]

LESSONS = []

def L(**kw):
    LESSONS.append(kw)

# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Hola, mundo",
  ideas=[
    "Todo programa Java vive dentro de una **clase**. El archivo se llama igual que la clase pública: `Main.java`.",
    "La ejecución empieza en el método `main`. Su firma siempre es `public static void main(String[] args)`.",
    "`System.out.println` imprime y salta de línea; `System.out.print` imprime sin saltar.",
    "Cada instrucción termina con `;` y los bloques se agrupan con llaves `{ }`.",
    "Java es **compilado**: `javac` convierte el código a bytecode y `java` lo ejecuta en la JVM.",
    "Adelanto para la misión: para leer una línea escrita por el usuario usa `Scanner sc = new Scanner(System.in);` y `String x = sc.nextLine();` (con `import java.util.Scanner;` arriba). La lección 1.3 lo explica a fondo.",
  ],
  code='''public class Main {
    public static void main(String[] args) {
        System.out.println("¡Hola, mundo!");
        System.out.print("Estoy aprendiendo ");
        System.out.println("Java.");
    }
}
''',
  exercise="Credencial de agente secreto. Lee con `Scanner` dos líneas con `nextLine()`: primero el nombre del agente y luego su meta (necesitas `import java.util.Scanner;` y `new Scanner(System.in)`). **No imprimas mensajes pidiendo los datos.** Imprime exactamente cuatro líneas: `Hola, <nombre>`, `Meta: <meta>`, `<nombre> -> <meta>` (concatena con `+`) y `Letras en tu nombre: <cantidad>` (con `nombre.length()`). Con `Ana` y `construir un juego` la primera línea es `Hola, Ana`. Ojo: tu programa se prueba con otros agentes, no solo con Ana.",
  solution_stdin="Ana\nconstruir un juego\n",
  solution=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String nombre = sc.nextLine();
        String meta = sc.nextLine();

        System.out.println("Hola, " + nombre);
        System.out.println("Meta: " + meta);
        System.out.println(nombre + " -> " + meta);
        System.out.println("Letras en tu nombre: " + nombre.length());
    }
}
''',
  quiz=[
    ("¿Cómo se llama el método donde empieza a ejecutarse un programa Java?",
     ["start", "main", "run", "init"], 1,
     "La JVM busca `public static void main(String[] args)` como punto de entrada."),
    ("¿Qué comando compila un archivo `Main.java`?",
     ["java Main.java", "compile Main", "javac Main.java", "jvm Main"], 2,
     "`javac` compila a bytecode (`Main.class`). Luego `java Main` lo ejecuta."),
    ("¿Qué ocurre si olvidas el `;` al final de una instrucción?",
     ["El programa se ejecuta igual", "javac da un error de compilación y no se genera el programa", "Se ejecuta pero imprime vacío", "Java agrega el `;` solo"], 1,
     "El punto y coma es obligatorio: sin él `javac` se detiene y no hay nada que ejecutar."),
  ])

L(week=1, id="1.2", title="Variables y tipos de datos",
  ideas=[
    "Una variable tiene **tipo**, **nombre** y **valor**: `int edad = 25;`.",
    "Tipos primitivos que usarás siempre: `int` (enteros), `double` (decimales), `boolean` (true/false), `char` (un carácter).",
    "`String` no es primitivo, es una clase, pero se usa en todas partes: `String nombre = \"Ana\";`.",
    "`final` crea una constante. `var` deja que Java deduzca el tipo en variables locales.",
    "La división entre enteros descarta los decimales: `7 / 2` da `3`. Usa `7 / 2.0` o un *cast* `(double) 7 / 2`.",
    "Adelanto para la misión: `sc.nextDouble()` lee un decimal y `sc.nextInt()` un entero desde el teclado (`Scanner sc = new Scanner(System.in);`, con `import java.util.Scanner;`). Los decimales se escriben con punto: `12.5`.",
  ],
  code='''public class Main {
    public static void main(String[] args) {
        int edad = 25;
        double altura = 1.75;
        boolean estudiante = true;
        char inicial = 'A';
        String nombre = "Ana";
        final double IVA = 0.15;
        var ciudad = "Quito";   // Java deduce String

        System.out.println(nombre + " (" + inicial + ") tiene " + edad + " años");
        System.out.println("Mide " + altura + " m, estudiante: " + estudiante);
        System.out.println("Vive en " + ciudad + ", IVA " + (IVA * 100) + "%");

        System.out.println("7 / 2 = " + (7 / 2));
        System.out.println("7 / 2.0 = " + (7 / 2.0));
        System.out.println("7 % 2 = " + (7 % 2));
        int truncado = (int) 9.99;
        System.out.println("(int) 9.99 = " + truncado);
    }
}
''',
  exercise="Mini factura. Lee con `Scanner` el precio de un producto (`nextDouble()`) y la cantidad (`nextInt()`), cada uno en su línea; no imprimas mensajes de petición. Calcula `subtotal = precio × cantidad`, `IVA = subtotal × 0.15` y `total = subtotal + IVA`, y imprime exactamente cuatro líneas: `Subtotal: <x>`, `IVA: <x>`, `Total: <x>` y `Cada unidad cuesta: <total ÷ cantidad>`. Imprime los `double` tal cual (`50.0`, `7.5`...). Con precio `12.5` y cantidad `4` la primera línea es `Subtotal: 50.0`. La cantidad siempre es 1 o más.",
  solution_stdin="12.5\n4\n",
  solution=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double precio = sc.nextDouble();
        int cantidad = sc.nextInt();
        final double IVA = 0.15;

        double subtotal = precio * cantidad;
        double impuesto = subtotal * IVA;
        double total = subtotal + impuesto;

        System.out.println("Subtotal: " + subtotal);
        System.out.println("IVA: " + impuesto);
        System.out.println("Total: " + total);
        System.out.println("Cada unidad cuesta: " + total / cantidad);
    }
}
''',
  quiz=[
    ("¿Cuál es el resultado de `7 / 2` con enteros en Java?",
     ["3.5", "3", "4", "Error de compilación"], 1,
     "Entre dos `int` la división es entera y se descarta la parte decimal."),
    ("¿Qué tipo usarías para guardar `true` o `false`?",
     ["int", "char", "String", "boolean"], 3,
     "`boolean` guarda únicamente `true` o `false`."),
    ("¿Cuál de estas líneas NO compila?",
     ["double d = 5;", "String s = \"5\";", "int y = 5.5;", "long g = 5;"], 2,
     "Pasar de `double` a `int` pierde decimales, así que Java exige un *cast*: `(int) 5.5`. En cambio `int` a `double` o `long` es seguro."),
  ])

L(week=1, id="1.3", title="Entrada por teclado con Scanner",
  ideas=[
    "`Scanner` lee datos del teclado. Se importa con `import java.util.Scanner;`.",
    "`nextInt()`, `nextDouble()` leen números; `nextLine()` lee una línea completa.",
    "Después de `nextInt()` queda un salto de línea pendiente. Si vas a llamar `nextLine()`, consume antes ese salto con un `nextLine()` extra.",
    "Cierra el scanner con `close()` o usa *try-with-resources* cuando termines.",
  ],
  stdin="Ana\n20\n",
  code='''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("¿Cómo te llamas? ");
        String nombre = sc.nextLine();

        System.out.print("¿Cuántos años tienes? ");
        int edad = sc.nextInt();

        System.out.println("Hola " + nombre + ", el próximo año tendrás " + (edad + 1) + ".");
        sc.close();
    }
}
''',
  exercise="Termómetro del viajero. Lee primero la temperatura en grados Celsius (`nextDouble()`) y después, en la línea siguiente, el nombre de la ciudad (`nextLine()`, que puede tener espacios; cuidado con el salto de línea pendiente). No imprimas mensajes de petición. Imprime **una sola línea** con este formato exacto: `<ciudad>: <C> °C = <F> °F = <K> K`, con `F = C × 9 / 5 + 32` y `K = C + 273.15`. Con `100` y `Quito` sale `Quito: 100.0 °C = 212.0 °F = 373.15 K`.",
  solution_stdin="100\nQuito\n",
  solution=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double c = sc.nextDouble();
        sc.nextLine();                      // consume el salto de línea pendiente
        String ciudad = sc.nextLine();

        double f = c * 9 / 5 + 32;
        double k = c + 273.15;
        System.out.println(ciudad + ": " + c + " °C = " + f + " °F = " + k + " K");
        sc.close();
    }
}
''',
  quiz=[
    ("¿Qué método de `Scanner` lee una línea completa de texto?",
     ["next()", "nextLine()", "readLine()", "nextText()"], 1,
     "`nextLine()` devuelve toda la línea, incluidos los espacios."),
    ("¿Qué línea necesitas para usar `Scanner`?",
     ["import java.io.Scanner;", "import java.util.Scanner;", "using Scanner;", "include Scanner;"], 1,
     "`Scanner` está en el paquete `java.util`."),
    ("Después de `int n = sc.nextInt();` llamas a `sc.nextLine()` y obtienes una cadena vacía. ¿Por qué?",
     ["`nextInt()` borra el resto del texto", "`nextLine()` solo lee números", "Queda pendiente el salto de línea que se escribió tras el número y `nextLine()` lo lee", "El Scanner se cerró solo"], 2,
     "`nextInt()` lee el número pero deja el `\\n` sin consumir; el siguiente `nextLine()` termina justo ahí y devuelve \"\"."),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="Condicionales: if, else y switch",
  ideas=[
    "`if (condición) { ... } else if (...) { ... } else { ... }` elige un camino según una condición `boolean`.",
    "Comparación: `==`, `!=`, `<`, `>`, `<=`, `>=`. Lógica: `&&` (y), `||` (o), `!` (no).",
    "**Nunca** compares `String` con `==`. Usa `texto.equals(otro)`.",
    "`switch` es ideal cuando comparas una variable contra varios valores. La forma moderna con `->` no necesita `break`.",
  ],
  code='''public class Main {
    public static void main(String[] args) {
        int nota = 78;
        String letra;
        if (nota >= 90) {
            letra = "A";
        } else if (nota >= 80) {
            letra = "B";
        } else if (nota >= 70) {
            letra = "C";
        } else {
            letra = "D";
        }
        System.out.println("Nota " + nota + " -> " + letra);

        int dia = 6;
        String tipo = switch (dia) {
            case 1, 2, 3, 4, 5 -> "laboral";
            case 6, 7 -> "fin de semana";
            default -> "día inválido";
        };
        System.out.println("El día " + dia + " es " + tipo);

        String clave = "java";
        System.out.println(clave.equals("java") ? "clave correcta" : "clave incorrecta");
    }
}
''',
  exercise="Calendario del dragón. Escribe `static boolean esBisiesto(int anio)` (divisible entre 4 y no entre 100, o divisible entre 400) y `static int diasDelMes(int mes, int anio)`, que devuelve los días del mes (1 a 12; febrero depende de `esBisiesto`) o `-1` si el mes no existe. En `main` lee el mes y luego el año y imprime `Días: <n>`, o `Mes inválido` si el mes no existe. Con `2` y `2024` sale `Días: 29`.",
  solution_stdin="2\n2024\n",
  solution=r'''import java.util.Scanner;

public class Main {
    static boolean esBisiesto(int anio) {
        return (anio % 4 == 0 && anio % 100 != 0) || anio % 400 == 0;
    }

    static int diasDelMes(int mes, int anio) {
        return switch (mes) {
            case 4, 6, 9, 11 -> 30;
            case 2 -> esBisiesto(anio) ? 29 : 28;
            case 1, 3, 5, 7, 8, 10, 12 -> 31;
            default -> -1;
        };
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int mes = sc.nextInt();
        int anio = sc.nextInt();
        int dias = diasDelMes(mes, anio);
        if (dias == -1) {
            System.out.println("Mes inválido");
        } else {
            System.out.println("Días: " + dias);
        }
    }
}
''',
  quiz=[
    ("¿Cómo se compara correctamente el contenido de dos `String`?",
     ["a == b", "a.equals(b)", "a = b", "a.same(b)"], 1,
     "`==` compara referencias; `equals` compara el contenido."),
    ("En un `switch` con flechas (`->`), ¿hace falta `break`?",
     ["Sí, siempre", "No, no hace falta", "Solo en default", "Solo con números"], 1,
     "Con `->` cada caso termina solo; no hay *fall-through*."),
    ("¿Qué pasa al compilar `int x = 5; if (x = 5) { ... }`?",
     ["Compara x con 5", "Siempre entra al if", "Error: `x = 5` es un `int`, no un `boolean`", "Reasigna x y sigue sin problema"], 2,
     "`=` asigna y `==` compara. Java exige un `boolean` dentro del `if`, así que este error se detecta al compilar."),
  ])

L(week=2, id="2.2", title="Bucles: for, while y do-while",
  ideas=[
    "`for (int i = 0; i < n; i++)` cuando sabes cuántas vueltas dar.",
    "`while (condición)` repite mientras la condición sea verdadera, y puede no ejecutarse ni una vez.",
    "`do { ... } while (condición);` ejecuta al menos una vez.",
    "`break` sale del bucle; `continue` salta a la siguiente vuelta.",
    "Cuidado con los bucles infinitos: asegúrate de que algo cambie la condición.",
  ],
  code='''public class Main {
    public static void main(String[] args) {
        // for: tabla del 7
        for (int i = 1; i <= 5; i++) {
            System.out.println("7 x " + i + " = " + (7 * i));
        }

        // while: sumar hasta pasar de 20
        int suma = 0, n = 1;
        while (suma <= 20) {
            suma += n;
            n++;
        }
        System.out.println("Suma final: " + suma + " con n = " + n);

        // continue y break
        for (int i = 1; i <= 10; i++) {
            if (i % 2 == 0) continue;
            if (i > 7) break;
            System.out.print(i + " ");
        }
        System.out.println();
    }
}
''',
  exercise="FizzBuzz con marcador. Lee `n` e imprime del 1 al `n`: `Fizz` si el número es múltiplo de 3, `Buzz` si lo es de 5, `FizzBuzz` si lo es de ambos y el número en otro caso, uno por línea. Al final añade una línea con los conteos: `Fizz: <a>, Buzz: <b>, FizzBuzz: <c>` (cada `FizzBuzz` cuenta solo como FizzBuzz). Con `n = 0` solo se imprime la línea de conteos.",
  solution_stdin="15\n",
  solution=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int fizz = 0, buzz = 0, ambos = 0;
        for (int i = 1; i <= n; i++) {
            if (i % 15 == 0) {
                System.out.println("FizzBuzz");
                ambos++;
            } else if (i % 3 == 0) {
                System.out.println("Fizz");
                fizz++;
            } else if (i % 5 == 0) {
                System.out.println("Buzz");
                buzz++;
            } else {
                System.out.println(i);
            }
        }
        System.out.println("Fizz: " + fizz + ", Buzz: " + buzz + ", FizzBuzz: " + ambos);
    }
}
''',
  quiz=[
    ("¿Qué bucle se ejecuta siempre al menos una vez?",
     ["for", "while", "do-while", "for-each"], 2,
     "`do-while` evalúa la condición al final de cada vuelta."),
    ("¿Qué hace `continue` dentro de un bucle?",
     ["Termina el programa", "Sale del bucle", "Salta a la siguiente vuelta", "Reinicia el programa"], 2,
     "`continue` omite lo que queda de la vuelta actual."),
    ("¿Cuántas veces se ejecuta el cuerpo de `for (int i = 0; i < 5; i += 2)`?",
     ["2 veces", "5 veces", "4 veces", "3 veces"], 3,
     "`i` toma los valores 0, 2 y 4; con 6 la condición `i < 5` ya es falsa."),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="Arreglos",
  ideas=[
    "Un arreglo guarda varios valores **del mismo tipo** con tamaño fijo: `int[] notas = new int[5];`.",
    "Los índices empiezan en **0**. El último es `notas.length - 1`. Salirte del rango lanza `ArrayIndexOutOfBoundsException`.",
    "Recorre con `for` clásico (si necesitas el índice) o con `for (int n : notas)`.",
    "Un arreglo bidimensional es un arreglo de arreglos: `int[][] matriz`.",
    "`java.util.Arrays` ofrece `toString`, `sort`, `fill`, `copyOf`.",
  ],
  code='''import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] notas = {70, 85, 90, 65, 100};

        int suma = 0, max = notas[0];
        for (int n : notas) {
            suma += n;
            if (n > max) max = n;
        }
        double promedio = (double) suma / notas.length;
        System.out.println("Notas: " + Arrays.toString(notas));
        System.out.println("Promedio: " + promedio + ", máximo: " + max);

        Arrays.sort(notas);
        System.out.println("Ordenadas: " + Arrays.toString(notas));

        int[][] matriz = {
            {1, 2, 3},
            {4, 5, 6}
        };
        for (int f = 0; f < matriz.length; f++) {
            for (int c = 0; c < matriz[f].length; c++) {
                System.out.print(matriz[f][c] + " ");
            }
            System.out.println();
        }
    }
}
''',
  exercise="Boletín de notas. Lee `n` (1 o más) y después `n` enteros. Imprime cinco líneas: `Mínimo: <x>`, `Máximo: <x>`, `Promedio: <x>` (un `double`, tal cual lo imprime Java), `Por encima del promedio: <cuántas notas son mayores que el promedio>` y `Ordenados: <arreglo ordenado con Arrays.toString>`. No modifiques el arreglo original antes de calcular el resto. Con `3` y las notas `5 9 4` la última línea es `Ordenados: [4, 5, 9]`.",
  solution_stdin="6\n4 9 2 7 12 5\n",
  solution=r'''import java.util.Arrays;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] datos = new int[n];
        for (int i = 0; i < n; i++) {
            datos[i] = sc.nextInt();
        }

        int min = datos[0], max = datos[0], suma = 0;
        for (int d : datos) {
            if (d < min) min = d;
            if (d > max) max = d;
            suma += d;
        }
        double promedio = (double) suma / datos.length;
        int arriba = 0;
        for (int d : datos) {
            if (d > promedio) arriba++;
        }

        int[] copia = Arrays.copyOf(datos, n);
        Arrays.sort(copia);

        System.out.println("Mínimo: " + min);
        System.out.println("Máximo: " + max);
        System.out.println("Promedio: " + promedio);
        System.out.println("Por encima del promedio: " + arriba);
        System.out.println("Ordenados: " + Arrays.toString(copia));
    }
}
''',
  quiz=[
    ("Si `int[] a = new int[5]`, ¿cuál es el índice del último elemento?",
     ["5", "4", "6", "0"], 1,
     "Con 5 elementos los índices van de 0 a 4."),
    ("¿Cómo obtienes el tamaño de un arreglo?",
     ["a.size()", "a.length()", "a.length", "len(a)"], 2,
     "En arreglos `length` es un campo, sin paréntesis. `size()` es de las listas."),
    ("¿Qué ocurre al ejecutar `int[] a = new int[3]; a[3] = 1;`?",
     ["Compila y el arreglo crece a 4 posiciones", "Error de compilación", "Lanza `ArrayIndexOutOfBoundsException` al ejecutarse", "Guarda el 1 en la posición 0"], 2,
     "Los índices válidos son 0, 1 y 2. Java no lo detecta al compilar: falla en tiempo de ejecución."),
  ])

L(week=3, id="3.2", title="Métodos",
  ideas=[
    "Un método agrupa código reutilizable: `static int suma(int a, int b) { return a + b; }`.",
    "`void` significa que no devuelve nada. Si declaras un tipo de retorno, debes usar `return`.",
    "**Sobrecarga**: varios métodos con el mismo nombre y distintos parámetros.",
    "Los parámetros se pasan **por valor**: el método recibe una copia (de la referencia, en objetos y arreglos).",
    "**Recursión**: un método que se llama a sí mismo necesita siempre un caso base.",
  ],
  code='''public class Main {
    static int suma(int a, int b) {
        return a + b;
    }

    static double suma(double a, double b) {   // sobrecarga
        return a + b;
    }

    static void saludar(String nombre) {
        System.out.println("Hola, " + nombre);
    }

    static long factorial(int n) {
        if (n <= 1) return 1;                  // caso base
        return n * factorial(n - 1);
    }

    public static void main(String[] args) {
        saludar("Ana");
        System.out.println(suma(2, 3));
        System.out.println(suma(2.5, 3.5));
        System.out.println("5! = " + factorial(5));
    }
}
''',
  exercise="Cazador de primos. Escribe `static boolean esPrimo(int n)` (0, 1 y los negativos no son primos) y `static int contarPrimos(int a, int b)`, que cuenta los primos entre `a` y `b` **incluidos** (si `a > b` devuelve 0); `contarPrimos` debe usar `esPrimo`. En `main` lee `a` y `b` e imprime dos líneas: `Primos: <lista separada por espacios>` (o `Primos: ninguno`) y `Cantidad: <k>`. Con `1` y `10` salen `Primos: 2 3 5 7` y `Cantidad: 4`.",
  solution_stdin="1\n30\n",
  solution=r'''import java.util.Scanner;

public class Main {
    static boolean esPrimo(int n) {
        if (n < 2) return false;
        for (int i = 2; i * i <= n; i++) {
            if (n % i == 0) return false;
        }
        return true;
    }

    static int contarPrimos(int a, int b) {
        int total = 0;
        for (int i = a; i <= b; i++) {
            if (esPrimo(i)) total++;
        }
        return total;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        StringBuilder sb = new StringBuilder("Primos:");
        for (int i = a; i <= b; i++) {
            if (esPrimo(i)) sb.append(" ").append(i);
        }
        int cantidad = contarPrimos(a, b);
        if (cantidad == 0) sb.append(" ninguno");
        System.out.println(sb);
        System.out.println("Cantidad: " + cantidad);
    }
}
''',
  quiz=[
    ("¿Qué es la sobrecarga de métodos?",
     ["Un método que se llama a sí mismo", "Mismo nombre con distintos parámetros", "Un método muy largo", "Heredar un método"], 1,
     "Java elige la versión según el número y tipo de argumentos."),
    ("¿Qué necesita siempre una función recursiva para terminar?",
     ["Un bucle for", "Un caso base", "La palabra static", "Un arreglo"], 1,
     "Sin caso base la recursión nunca se detiene y produce `StackOverflowError`."),
    ("Un método recibe un `int x` y hace `x = x + 10;`. ¿Qué pasa con la variable original del que llamó?",
     ["Cambia también, porque comparten memoria", "No cambia: el método recibió una copia del valor", "Da error de compilación", "Se vuelve `null`"], 1,
     "Java pasa los primitivos por valor: el método trabaja con una copia. (Con objetos se copia la referencia.)"),
  ])

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="Strings y StringBuilder",
  ideas=[
    "Los `String` son **inmutables**: cada operación devuelve un texto nuevo.",
    "Métodos clave: `length()`, `charAt(i)`, `substring(a, b)`, `indexOf`, `toUpperCase`, `trim`, `replace`, `split`, `contains`.",
    "Compara con `equals` o `equalsIgnoreCase`, nunca con `==`.",
    "`StringBuilder` construye textos con muchos cambios sin crear objetos de más.",
    "`String.format(\"%.2f\", x)` da formato a números y textos.",
  ],
  code='''public class Main {
    public static void main(String[] args) {
        String frase = "  Aprender Java es divertido  ";
        String limpia = frase.trim();

        System.out.println("Largo: " + limpia.length());
        System.out.println("Mayúsculas: " + limpia.toUpperCase());
        System.out.println("Primera letra: " + limpia.charAt(0));
        System.out.println("Subcadena: " + limpia.substring(9, 13));
        System.out.println("Contiene 'Java': " + limpia.contains("Java"));

        String[] palabras = limpia.split(" ");
        System.out.println("Palabras: " + palabras.length);

        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= 5; i++) {
            sb.append(i).append(i < 5 ? "-" : "");
        }
        System.out.println(sb);
        System.out.println(sb.reverse());

        System.out.println(String.format("Precio: $%.2f", 12.3456));
    }
}
''',
  exercise="Laboratorio de palabras. Escribe en `Main` dos métodos estáticos. `boolean esPalindromo(String s)`: ignora mayúsculas, espacios y signos de puntuación (solo cuentan letras y dígitos); la cadena vacía es palíndromo. `String invertirPalabras(String frase)`: devuelve las palabras en orden inverso separadas por **un** espacio, ignorando espacios sobrantes al inicio, al final y entre palabras (`\"  uno   dos \"` → `\"dos uno\"`). En `main` pruébalos con tus propios ejemplos.",
  solution=r'''public class Main {
    static boolean esPalindromo(String s) {
        String limpio = s.toLowerCase().replaceAll("[^a-z0-9]", "");
        String reves = new StringBuilder(limpio).reverse().toString();
        return limpio.equals(reves);
    }

    static String invertirPalabras(String frase) {
        String limpia = frase.trim();
        if (limpia.isEmpty()) return "";
        String[] palabras = limpia.split("\\s+");
        StringBuilder sb = new StringBuilder();
        for (int i = palabras.length - 1; i >= 0; i--) {
            sb.append(palabras[i]);
            if (i > 0) sb.append(" ");
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        System.out.println(esPalindromo("Anita lava la tina"));
        System.out.println(esPalindromo("Java"));
        System.out.println(invertirPalabras("  uno   dos tres "));
    }
}
''',
  quiz=[
    ("¿Qué significa que `String` sea inmutable?",
     ["No se puede imprimir", "Una vez creado no cambia; los métodos devuelven uno nuevo", "No acepta números", "Solo guarda una letra"], 1,
     "Por eso `s.toUpperCase()` no modifica `s`; hay que guardar el resultado."),
    ("¿Qué devuelve `\"Java\".substring(1, 3)`?",
     ["Jav", "av", "ava", "Ja"], 1,
     "`substring(inicio, fin)` incluye el inicio y excluye el fin: posiciones 1 y 2."),
    ("¿Qué imprime `String s = \"hola\"; s.toUpperCase(); System.out.println(s);`?",
     ["HOLA", "hola", "Error de compilación", "null"], 1,
     "Los `String` son inmutables: `toUpperCase()` devuelve un texto nuevo y aquí se descartó. Habría que escribir `s = s.toUpperCase();`."),
  ])

L(week=4, id="4.2", title="ArrayList",
  ideas=[
    "`ArrayList<T>` es una lista que crece sola. A diferencia del arreglo, su tamaño no es fijo.",
    "Se declara con el tipo entre ángulos: `ArrayList<String> nombres = new ArrayList<>();`.",
    "Operaciones: `add`, `get(i)`, `set(i, x)`, `remove(i)`, `size()`, `contains(x)`, `isEmpty()`.",
    "Con tipos primitivos se usan envoltorios: `ArrayList<Integer>`, `ArrayList<Double>`.",
    "`Collections.sort(lista)` ordena; `for (String n : lista)` recorre.",
  ],
  code='''import java.util.ArrayList;
import java.util.Collections;

public class Main {
    public static void main(String[] args) {
        ArrayList<String> compras = new ArrayList<>();
        compras.add("pan");
        compras.add("leche");
        compras.add("huevos");
        compras.add(1, "queso");        // inserta en la posición 1

        System.out.println(compras + " tamaño=" + compras.size());
        System.out.println("¿Hay leche? " + compras.contains("leche"));

        compras.remove("pan");
        Collections.sort(compras);
        for (String c : compras) {
            System.out.println("- " + c);
        }

        ArrayList<Integer> numeros = new ArrayList<>();
        for (int i = 1; i <= 5; i++) numeros.add(i * i);
        System.out.println(numeros);
    }
}
''',
  exercise="Limpiador de lista. Lee `n` (puede ser 0) y luego `n` enteros y guárdalos en un `ArrayList<Integer>`. Elimina **todos los pares** (cuidado: borrar mientras recorres hacia delante se salta elementos; usa `removeIf` o recorre hacia atrás) y ordena los impares de **mayor a menor** (`Collections.sort(lista, Collections.reverseOrder())`). Imprime dos líneas: `Impares: <lista tal cual se imprime>` y `Quitados: <cuántos pares eliminaste>`. Con `1 2 3 4 5` sale `Impares: [5, 3, 1]` y `Quitados: 2`.",
  solution_stdin="10\n1 2 3 4 5 6 7 8 9 10\n",
  solution=r'''import java.util.ArrayList;
import java.util.Collections;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        ArrayList<Integer> nums = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            nums.add(sc.nextInt());
        }
        int antes = nums.size();
        nums.removeIf(x -> x % 2 == 0);
        Collections.sort(nums, Collections.reverseOrder());
        System.out.println("Impares: " + nums);
        System.out.println("Quitados: " + (antes - nums.size()));
    }
}
''',
  quiz=[
    ("¿Cómo declaras una lista de enteros?",
     ["ArrayList<int>", "ArrayList<Integer>", "List<integer>()", "int[] lista = new ArrayList()"], 1,
     "Los genéricos no aceptan primitivos; se usa el envoltorio `Integer`."),
    ("¿Qué método devuelve la cantidad de elementos de un `ArrayList`?",
     ["length", "length()", "size()", "count()"], 2,
     "Las listas usan `size()`; los arreglos usan el campo `length`."),
    ("Tienes `ArrayList<Integer> l = new ArrayList<>(List.of(5, 3, 8));`. ¿Qué hace `l.remove(1)`?",
     ["Quita el valor 1 (no existe, no pasa nada)", "Quita el elemento que está en la posición 1 (el 3)", "Error de compilación por ambigüedad", "Quita el primer elemento"], 1,
     "Con un `int` literal, `remove` borra por índice. Para borrar por valor hay que escribir `l.remove(Integer.valueOf(1))`."),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="Clases y objetos",
  ideas=[
    "Una **clase** es el molde; un **objeto** es una instancia creada con `new`.",
    "Tiene **atributos** (datos) y **métodos** (comportamiento).",
    "`this` se refiere al objeto actual.",
    "Los objetos se guardan por **referencia**: dos variables pueden apuntar al mismo objeto.",
    "Un archivo puede tener varias clases, pero solo una `public` con el nombre del archivo.",
  ],
  code='''class Perro {
    String nombre;
    int edad;

    void ladrar() {
        System.out.println(nombre + " dice: ¡Guau!");
    }

    int edadHumana() {
        return edad * 7;
    }
}

public class Main {
    public static void main(String[] args) {
        Perro p1 = new Perro();
        p1.nombre = "Toby";
        p1.edad = 3;
        p1.ladrar();
        System.out.println(p1.nombre + " tiene " + p1.edadHumana() + " años humanos");

        Perro p2 = p1;          // misma referencia
        p2.nombre = "Rex";
        System.out.println("p1 ahora se llama " + p1.nombre);
    }
}
''',
  exercise="Crea la clase `Rectangulo` con los atributos `ancho` y `alto` (`double`) y los métodos `double area()`, `double perimetro()`, `boolean esCuadrado()` y `Rectangulo escalar(double factor)`, que devuelve **otro** rectángulo con los lados multiplicados por el factor y deja intacto el original. En `main` crea dos rectángulos e imprime sus datos.",
  solution=r'''class Rectangulo {
    double ancho;
    double alto;

    double area() {
        return ancho * alto;
    }

    double perimetro() {
        return 2 * (ancho + alto);
    }

    boolean esCuadrado() {
        return ancho == alto;
    }

    Rectangulo escalar(double factor) {
        Rectangulo r = new Rectangulo();
        r.ancho = ancho * factor;
        r.alto = alto * factor;
        return r;
    }
}

public class Main {
    public static void main(String[] args) {
        Rectangulo r1 = new Rectangulo();
        r1.ancho = 4;
        r1.alto = 3;
        Rectangulo r2 = r1.escalar(2.5);
        System.out.println("r1: área " + r1.area() + ", perímetro " + r1.perimetro() + ", cuadrado: " + r1.esCuadrado());
        System.out.println("r2: área " + r2.area() + ", perímetro " + r2.perimetro() + ", cuadrado: " + r2.esCuadrado());
    }
}
''',
  quiz=[
    ("¿Qué palabra clave crea un objeto?",
     ["make", "new", "create", "object"], 1,
     "`new Perro()` reserva memoria y crea la instancia."),
    ("Si `Perro p2 = p1;` y cambias `p2.nombre`, ¿qué pasa con `p1`?",
     ["Nada", "También cambia, es el mismo objeto", "Da error", "Se borra"], 1,
     "Ambas variables guardan la misma referencia al mismo objeto."),
    ("¿Qué valor tiene `edad` justo después de `Perro p = new Perro();` si la clase declara `int edad;`?",
     ["null", "0", "Basura: depende de la memoria", "No compila hasta asignarla"], 1,
     "Los atributos reciben un valor por defecto: 0 para números, `false` para `boolean` y `null` para objetos. (Las variables locales no.)"),
  ])

L(week=5, id="5.2", title="Constructores y encapsulamiento",
  ideas=[
    "Un **constructor** tiene el nombre de la clase, no devuelve nada y inicializa el objeto.",
    "**Encapsulamiento**: atributos `private` y acceso mediante métodos `public` (getters y setters).",
    "Así puedes validar los datos antes de aceptarlos y proteger el estado del objeto.",
    "Sobrescribe `toString()` para que `System.out.println(objeto)` muestre algo útil.",
    "`static` pertenece a la clase, no a cada objeto (por ejemplo un contador de instancias).",
  ],
  code='''class Persona {
    private String nombre;
    private int edad;
    private static int total = 0;

    Persona(String nombre, int edad) {
        this.nombre = nombre;
        setEdad(edad);
        total++;
    }

    String getNombre() { return nombre; }
    int getEdad() { return edad; }

    void setEdad(int edad) {
        if (edad < 0) {
            System.out.println("Edad inválida, se ignora");
            return;
        }
        this.edad = edad;
    }

    static int getTotal() { return total; }

    @Override
    public String toString() {
        return nombre + " (" + edad + ")";
    }
}

public class Main {
    public static void main(String[] args) {
        Persona a = new Persona("Ana", 30);
        Persona b = new Persona("Luis", 22);
        b.setEdad(-5);
        System.out.println(a);
        System.out.println(b);
        System.out.println("Personas creadas: " + Persona.getTotal());
    }
}
''',
  exercise="Crea `CuentaBancaria` con el constructor `CuentaBancaria(String titular, double saldoInicial)` (si el saldo inicial es negativo, empieza en 0) y el saldo privado. `depositar(double)` solo acepta montos positivos; `retirar(double)` solo montos positivos que no dejen el saldo en negativo (retirar todo el saldo sí vale); y `transferir(CuentaBancaria destino, double monto)` retira de esta cuenta y deposita en `destino`, **sin tocar ninguna cuenta si no se puede**. Los tres devuelven `true` si hicieron la operación y `false` si no. Agrega `getSaldo()` y prueba varios casos en `main`.",
  solution=r'''class CuentaBancaria {
    private final String titular;
    private double saldo;

    CuentaBancaria(String titular, double saldoInicial) {
        this.titular = titular;
        this.saldo = saldoInicial < 0 ? 0 : saldoInicial;
    }

    boolean depositar(double monto) {
        if (monto <= 0) return false;
        saldo += monto;
        return true;
    }

    boolean retirar(double monto) {
        if (monto <= 0 || monto > saldo) return false;
        saldo -= monto;
        return true;
    }

    boolean transferir(CuentaBancaria destino, double monto) {
        if (destino == null || !retirar(monto)) return false;
        destino.depositar(monto);
        return true;
    }

    double getSaldo() { return saldo; }

    @Override
    public String toString() {
        return titular + ": $" + saldo;
    }
}

public class Main {
    public static void main(String[] args) {
        CuentaBancaria a = new CuentaBancaria("Ana", 100);
        CuentaBancaria b = new CuentaBancaria("Luis", 20);
        System.out.println(a.depositar(50));
        System.out.println(a.retirar(500));
        System.out.println(a.transferir(b, 70));
        System.out.println(a);
        System.out.println(b);
    }
}
''',
  quiz=[
    ("¿Qué ventaja da usar atributos `private` con setters?",
     ["El código corre más rápido", "Puedes validar los datos antes de guardarlos", "Ocupa menos memoria", "Es obligatorio en Java"], 1,
     "El setter es el punto de control para mantener el objeto en un estado válido."),
    ("¿Qué devuelve un constructor?",
     ["void", "El objeto creado, sin declarar tipo de retorno", "int", "null"], 1,
     "Un constructor no declara tipo de retorno; `new` entrega el objeto."),
    ("Una clase define solo `Persona(String nombre)`. ¿Qué pasa con `new Persona()`?",
     ["Crea una persona con nombre null", "No compila: al definir un constructor desaparece el constructor por defecto", "Compila pero falla al ejecutar", "Usa el constructor de `Object` y funciona"], 1,
     "Java solo genera el constructor vacío si la clase no declara ninguno. Si lo quieres, escríbelo tú."),
  ])

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="Herencia y polimorfismo",
  ideas=[
    "`class Perro extends Animal` hereda atributos y métodos de `Animal`.",
    "`super(...)` llama al constructor del padre; `@Override` redefine un método heredado.",
    "**Polimorfismo**: una variable del tipo padre puede guardar un hijo, y se ejecuta el método del hijo.",
    "Java permite heredar de **una sola** clase, pero implementar muchas interfaces.",
    "Úsala cuando la relación sea \"es un\": un Perro **es un** Animal.",
  ],
  code='''class Animal {
    protected String nombre;

    Animal(String nombre) {
        this.nombre = nombre;
    }

    void hablar() {
        System.out.println(nombre + " hace un sonido");
    }
}

class Perro extends Animal {
    Perro(String nombre) { super(nombre); }

    @Override
    void hablar() {
        System.out.println(nombre + " dice: ¡Guau!");
    }
}

class Gato extends Animal {
    Gato(String nombre) { super(nombre); }

    @Override
    void hablar() {
        System.out.println(nombre + " dice: ¡Miau!");
    }
}

public class Main {
    public static void main(String[] args) {
        Animal[] granja = { new Perro("Toby"), new Gato("Misu"), new Animal("Bicho") };
        for (Animal a : granja) {
            a.hablar();      // cada objeto responde a su manera
        }
    }
}
''',
  exercise="Crea la clase `Figura` con `double area()` (devuelve 0) y `String nombre()` (devuelve `\"Figura\"`). Haz que `Circulo(double radio)`, `Cuadrado(double lado)` y `Triangulo(double base, double altura)` hereden de ella y sobrescriban ambos métodos (`\"Circulo\"`, `\"Cuadrado\"`, `\"Triangulo\"`). En `Main` escribe `static double sumarAreas(Figura[] fs)` (0 si está vacío) y `static Figura mayor(Figura[] fs)`, que devuelve la figura de mayor área (la primera si hay empate, `null` si no hay figuras).",
  solution=r'''class Figura {
    double area() { return 0; }
    String nombre() { return "Figura"; }
}

class Circulo extends Figura {
    private final double radio;
    Circulo(double radio) { this.radio = radio; }
    @Override
    double area() { return Math.PI * radio * radio; }
    @Override
    String nombre() { return "Circulo"; }
}

class Cuadrado extends Figura {
    private final double lado;
    Cuadrado(double lado) { this.lado = lado; }
    @Override
    double area() { return lado * lado; }
    @Override
    String nombre() { return "Cuadrado"; }
}

class Triangulo extends Figura {
    private final double base;
    private final double altura;
    Triangulo(double base, double altura) { this.base = base; this.altura = altura; }
    @Override
    double area() { return base * altura / 2; }
    @Override
    String nombre() { return "Triangulo"; }
}

public class Main {
    static double sumarAreas(Figura[] fs) {
        double total = 0;
        for (Figura f : fs) {
            total += f.area();
        }
        return total;
    }

    static Figura mayor(Figura[] fs) {
        Figura mejor = null;
        for (Figura f : fs) {
            if (mejor == null || f.area() > mejor.area()) {
                mejor = f;
            }
        }
        return mejor;
    }

    public static void main(String[] args) {
        Figura[] figuras = { new Circulo(1), new Cuadrado(3), new Triangulo(4, 3) };
        System.out.println(String.format("Área total: %.2f", sumarAreas(figuras)));
        System.out.println("La mayor es: " + mayor(figuras).nombre());
    }
}
''',
  quiz=[
    ("¿Qué palabra clave se usa para heredar de otra clase?",
     ["implements", "extends", "inherits", "super"], 1,
     "`extends` para clases; `implements` es para interfaces."),
    ("Con `Animal a = new Perro(\"Toby\"); a.hablar();` ¿qué versión de `hablar` se ejecuta?",
     ["La de Animal", "La de Perro", "Ninguna", "Error de compilación"], 1,
     "Eso es polimorfismo: se decide según el objeto real, no según el tipo de la variable."),
    ("Con `Figura f = new Circulo(1);`, ¿cuál de estas líneas NO compila si `radio()` existe solo en `Circulo`?",
     ["`f.area();`", "`Object o = f;`", "`f.radio();`", "`((Circulo) f).radio();`"], 2,
     "El compilador mira el tipo de la variable (`Figura`), no el del objeto. Con un *cast* sí puedes acceder a lo propio de `Circulo`."),
  ])

L(week=6, id="6.2", title="Clases abstractas e interfaces",
  ideas=[
    "Una clase `abstract` no se puede instanciar y puede dejar métodos sin cuerpo para que los hijos los implementen.",
    "Una `interface` define un **contrato**: qué métodos debe tener una clase, sin decir cómo.",
    "Una clase puede implementar varias interfaces: `class Pato implements Volador, Nadador`.",
    "Programar contra interfaces hace el código flexible y fácil de probar.",
    "Regla práctica: interfaz para \"sabe hacer\", clase abstracta para compartir código base.",
  ],
  code='''interface Volador {
    void volar();
}

abstract class Ave {
    protected String nombre;
    Ave(String nombre) { this.nombre = nombre; }

    abstract String sonido();          // sin cuerpo

    void presentar() {
        System.out.println(nombre + " hace " + sonido());
    }
}

class Loro extends Ave implements Volador {
    Loro(String nombre) { super(nombre); }

    @Override
    String sonido() { return "¡Hola!"; }

    @Override
    public void volar() {
        System.out.println(nombre + " vuela alto");
    }
}

public class Main {
    public static void main(String[] args) {
        Loro l = new Loro("Rico");
        l.presentar();
        l.volar();

        Volador v = l;     // se puede ver como Volador
        v.volar();
    }
}
''',
  exercise="Define la interfaz `Pagable` con `double monto()` y un método `default String recibo()` que devuelve `\"Pagar: \"` seguido del monto. Crea tres clases que la implementen: `Empleado(double salario)` (monto = salario), `Factura(double base)` (monto = base más 15 % de IVA) y `Contratista(double horas, double tarifa)` (monto = horas × tarifa). En `Main` escribe `static double total(Pagable[] ps)` y `static Pagable mayorPago(Pagable[] ps)` (el de mayor monto; el primero si empatan; `null` si no hay).",
  solution=r'''interface Pagable {
    double monto();

    default String recibo() {
        return "Pagar: " + monto();
    }
}

class Empleado implements Pagable {
    private final double salario;
    Empleado(double salario) { this.salario = salario; }
    @Override
    public double monto() { return salario; }
}

class Factura implements Pagable {
    private final double base;
    Factura(double base) { this.base = base; }
    @Override
    public double monto() { return base * 1.15; }
}

class Contratista implements Pagable {
    private final double horas;
    private final double tarifa;
    Contratista(double horas, double tarifa) { this.horas = horas; this.tarifa = tarifa; }
    @Override
    public double monto() { return horas * tarifa; }
}

public class Main {
    static double total(Pagable[] ps) {
        double t = 0;
        for (Pagable p : ps) t += p.monto();
        return t;
    }

    static Pagable mayorPago(Pagable[] ps) {
        Pagable mejor = null;
        for (Pagable p : ps) {
            if (mejor == null || p.monto() > mejor.monto()) mejor = p;
        }
        return mejor;
    }

    public static void main(String[] args) {
        Pagable[] pagos = { new Empleado(1200), new Factura(350.50), new Contratista(10, 25.5) };
        System.out.println("Total a pagar: " + total(pagos));
        System.out.println(mayorPago(pagos).recibo());
    }
}
''',
  quiz=[
    ("¿Se puede crear un objeto de una clase `abstract` con `new`?",
     ["Sí", "No", "Solo con constructor", "Solo en main"], 1,
     "Una clase abstracta está incompleta; solo se instancian sus subclases concretas."),
    ("¿Cuántas interfaces puede implementar una clase?",
     ["Una", "Dos", "Todas las que necesite", "Ninguna"], 2,
     "Java permite implementar varias interfaces, aunque solo herede de una clase."),
    ("¿Para qué sirve un método `default` en una interfaz?",
     ["Para que la interfaz se pueda instanciar", "Para dar una implementación que las clases heredan y pueden sobrescribir", "Para hacer el método privado", "Para heredar de dos clases a la vez"], 1,
     "Permite añadir comportamiento a una interfaz sin obligar a todas las clases que ya la implementan a reescribirlo."),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="HashMap y HashSet",
  ideas=[
    "`HashMap<K, V>` guarda pares clave → valor con búsqueda muy rápida.",
    "Operaciones: `put`, `get`, `containsKey`, `getOrDefault`, `remove`, `keySet()`, `entrySet()`.",
    "`HashSet<T>` guarda elementos **sin repetir**.",
    "`HashMap` no garantiza orden. Usa `TreeMap` para orden por clave o `LinkedHashMap` para orden de inserción.",
    "Patrón típico: contar frecuencias con `mapa.put(k, mapa.getOrDefault(k, 0) + 1)`.",
  ],
  code='''import java.util.HashSet;
import java.util.Map;
import java.util.TreeMap;

public class Main {
    public static void main(String[] args) {
        String texto = "el gato y el perro y el loro";
        TreeMap<String, Integer> frecuencia = new TreeMap<>();
        for (String palabra : texto.split(" ")) {
            frecuencia.put(palabra, frecuencia.getOrDefault(palabra, 0) + 1);
        }
        for (Map.Entry<String, Integer> e : frecuencia.entrySet()) {
            System.out.println(e.getKey() + " -> " + e.getValue());
        }

        HashSet<Integer> unicos = new HashSet<>();
        int[] datos = {3, 1, 3, 2, 1, 5};
        for (int d : datos) unicos.add(d);
        System.out.println("Únicos: " + unicos.size());
    }
}
''',
  exercise="Censo de letras. Lee **una línea** de texto (puede estar vacía) y cuenta cada carácter que no sea espacio, sin distinguir mayúsculas de minúsculas. Imprime una línea por carácter ordenados alfabéticamente: `<carácter>: <veces>`; luego `Distintas: <cuántos caracteres diferentes>` y por último `Más frecuente: <carácter> (<veces>)` (si hay empate gana el primero en orden alfabético; con texto vacío imprime `Más frecuente: ninguna`). Con `Ala` salen `a: 2`, `l: 1`, `Distintas: 2` y `Más frecuente: a (2)`.",
  solution_stdin="programacion java\n",
  solution=r'''import java.util.Map;
import java.util.Scanner;
import java.util.TreeMap;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String texto = sc.hasNextLine() ? sc.nextLine() : "";
        TreeMap<Character, Integer> conteo = new TreeMap<>();
        for (char c : texto.toLowerCase().toCharArray()) {
            if (c == ' ') continue;
            conteo.put(c, conteo.getOrDefault(c, 0) + 1);
        }

        char mejor = ' ';
        int veces = 0;
        for (Map.Entry<Character, Integer> e : conteo.entrySet()) {
            System.out.println(e.getKey() + ": " + e.getValue());
            if (e.getValue() > veces) {
                veces = e.getValue();
                mejor = e.getKey();
            }
        }
        System.out.println("Distintas: " + conteo.size());
        if (conteo.isEmpty()) {
            System.out.println("Más frecuente: ninguna");
        } else {
            System.out.println("Más frecuente: " + mejor + " (" + veces + ")");
        }
    }
}
''',
  quiz=[
    ("¿Qué estructura usarías para eliminar elementos repetidos?",
     ["ArrayList", "HashSet", "int[]", "StringBuilder"], 1,
     "Un `Set` no permite duplicados."),
    ("¿Qué hace `mapa.getOrDefault(k, 0)`?",
     ["Borra la clave k", "Devuelve el valor de k o 0 si no existe", "Inserta k con valor 0", "Lanza una excepción si no existe"], 1,
     "Evita tener que comprobar `containsKey` antes de leer."),
    ("Si `\"a\"` ya está en el mapa con valor 1, ¿qué devuelve `mapa.put(\"a\", 2)`?",
     ["`null`", "`2`", "`true`", "`1`, el valor anterior"], 3,
     "`put` devuelve el valor que había antes (o `null` si la clave era nueva)."),
  ])

L(week=7, id="7.2", title="Excepciones",
  ideas=[
    "Una excepción es un evento que interrumpe el flujo normal: dividir entre cero, convertir \"abc\" a número, acceder a un índice inexistente.",
    "`try { ... } catch (TipoDeError e) { ... } finally { ... }`: `finally` se ejecuta siempre.",
    "Captura excepciones **específicas** antes que las generales.",
    "`throw new ...` lanza una excepción; `throws` en la firma avisa que un método puede lanzarla.",
    "Puedes crear la tuya con `class MiError extends Exception`.",
  ],
  code='''class SaldoInsuficiente extends Exception {
    SaldoInsuficiente(String mensaje) { super(mensaje); }
}

public class Main {
    static void retirar(double saldo, double monto) throws SaldoInsuficiente {
        if (monto > saldo) {
            throw new SaldoInsuficiente("Faltan " + (monto - saldo));
        }
        System.out.println("Retiro exitoso");
    }

    public static void main(String[] args) {
        try {
            int n = Integer.parseInt("12a");
            System.out.println(n);
        } catch (NumberFormatException e) {
            System.out.println("No es un número válido");
        } finally {
            System.out.println("Esto siempre se ejecuta");
        }

        try {
            int[] a = new int[3];
            a[5] = 1;
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Índice fuera de rango: " + e.getMessage());
        }

        try {
            retirar(100, 250);
        } catch (SaldoInsuficiente e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
''',
  exercise="Taller de errores. Escribe en `Main`: `static int dividir(int a, int b)` (devuelve -1 si `b` es 0, capturando `ArithmeticException`); `static int sumaSegura(String[] datos)`, que suma los textos que sean enteros válidos (ignora espacios alrededor) y **salta** los inválidos como `\"x\"`, `\"3.5\"` o `\"\"` sin detener el recorrido; y `static void validarEdad(int edad)`, que lanza `IllegalArgumentException` con el mensaje `Edad fuera de rango: <edad>` si la edad es menor que 0 o mayor que 150. Pruébalos en `main`.",
  solution=r'''public class Main {
    static int dividir(int a, int b) {
        try {
            return a / b;
        } catch (ArithmeticException e) {
            System.out.println("No se puede dividir entre cero");
            return -1;
        }
    }

    static int sumaSegura(String[] datos) {
        int total = 0;
        for (String d : datos) {
            try {
                total += Integer.parseInt(d.trim());
            } catch (NumberFormatException e) {
                // dato inválido: se salta
            }
        }
        return total;
    }

    static void validarEdad(int edad) {
        if (edad < 0 || edad > 150) {
            throw new IllegalArgumentException("Edad fuera de rango: " + edad);
        }
    }

    public static void main(String[] args) {
        System.out.println(dividir(10, 2));
        System.out.println(dividir(5, 0));
        System.out.println(sumaSegura(new String[]{"4", "x", "10", " 7 "}));
        try {
            validarEdad(-5);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
    }
}
''',
  quiz=[
    ("¿Cuándo se ejecuta el bloque `finally`?",
     ["Solo si hay error", "Solo si no hay error", "Siempre", "Nunca"], 2,
     "Se ejecuta haya o no excepción, ideal para liberar recursos."),
    ("¿Qué palabra lanza una excepción?",
     ["throws", "throw", "raise", "catch"], 1,
     "`throw` lanza; `throws` solo se escribe en la firma del método."),
    ("Un `try` tiene `catch (Exception e)` y justo después `catch (ArithmeticException e)`. ¿Qué pasa?",
     ["Funciona: se usa el más específico", "Error de compilación: el segundo `catch` es inalcanzable", "Se ejecutan los dos", "Solo falla si ocurre la excepción"], 1,
     "Los `catch` se revisan en orden: el general `Exception` ya atrapa todo y el compilador rechaza el que quedó escondido. Va primero el más específico."),
  ])

# ---------------------------------------------------------------- SEMANA 8
L(week=8, id="8.1", title="Lambdas y Streams",
  ideas=[
    "Una **lambda** es una función corta sin nombre: `(a, b) -> a + b`.",
    "Un **stream** procesa colecciones en cadena: `filter` (filtrar), `map` (transformar), `sorted`, `collect` o `toList()` (resultado).",
    "Los streams no modifican la lista original; devuelven un resultado nuevo.",
    "Terminadores comunes: `sum`, `count`, `forEach`, `toList()`, `reduce`.",
    "`List.of(...)` crea listas inmutables de forma rápida.",
  ],
  code='''import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> numeros = List.of(5, 12, 8, 3, 20, 7, 14);

        List<Integer> pares = numeros.stream()
                .filter(n -> n % 2 == 0)
                .toList();
        System.out.println("Pares: " + pares);

        int sumaCuadrados = numeros.stream()
                .mapToInt(n -> n * n)
                .sum();
        System.out.println("Suma de cuadrados: " + sumaCuadrados);

        List<String> nombres = List.of("Zoe", "ana", "Luis", "bea");
        nombres.stream()
                .map(String::toUpperCase)
                .sorted()
                .forEach(System.out::println);
    }
}
''',
  exercise="Estadísticas con streams. Lee `n` (puede ser 0) y luego `n` enteros en una `List<Integer>`; calcula con **streams** (`filter`, `mapToInt`, `max`, `average`...) y imprime tres líneas: `Suma de cuadrados de pares: <s>`, `Mayor impar: <x>` (o `Mayor impar: ninguno`) y `Promedio de pares: <p>` (un `double`; `0.0` si no hay pares). Con `1 2 3 4` salen `Suma de cuadrados de pares: 20`, `Mayor impar: 3` y `Promedio de pares: 3.0`.",
  solution_stdin="10\n1 2 3 4 5 6 7 8 9 10\n",
  solution=r'''import java.util.ArrayList;
import java.util.List;
import java.util.OptionalInt;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        List<Integer> nums = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            nums.add(sc.nextInt());
        }

        int suma = nums.stream()
                .filter(x -> x % 2 == 0)
                .mapToInt(x -> x * x)
                .sum();
        OptionalInt impar = nums.stream()
                .filter(x -> x % 2 != 0)
                .mapToInt(x -> x)
                .max();
        String mayorImpar = impar.isPresent() ? String.valueOf(impar.getAsInt()) : "ninguno";
        double promedio = nums.stream()
                .filter(x -> x % 2 == 0)
                .mapToInt(x -> x)
                .average()
                .orElse(0.0);

        System.out.println("Suma de cuadrados de pares: " + suma);
        System.out.println("Mayor impar: " + mayorImpar);
        System.out.println("Promedio de pares: " + promedio);
    }
}
''',
  quiz=[
    ("¿Qué hace `filter` en un stream?",
     ["Transforma cada elemento", "Conserva solo los que cumplen la condición", "Ordena la lista", "Borra la lista original"], 1,
     "`filter` recibe una condición y deja pasar los elementos que la cumplen."),
    ("¿Qué es `n -> n * 2`?",
     ["Una clase", "Una lambda", "Un arreglo", "Una excepción"], 1,
     "Es una expresión lambda: parámetros, flecha y cuerpo."),
    ("¿Cuándo se ejecuta el `filter` de `lista.stream().filter(x -> x > 2);` si no hay nada más?",
     ["Inmediatamente, al llamar a `filter`", "Nunca: los streams son perezosos y necesitan una operación terminal", "Cuando se imprime la lista original", "Solo si la lista tiene más de 100 elementos"], 1,
     "Las operaciones intermedias (`filter`, `map`) solo se ejecutan cuando una operación terminal (`sum`, `collect`, `forEach`...) pide el resultado."),
  ])

L(week=8, id="8.2", title="Records, enums y text blocks",
  ideas=[
    "Un `record` es una clase de datos inmutable en una línea: `record Punto(int x, int y) {}`. Genera constructor, getters (`p.x()`), `equals`, `hashCode` y `toString`.",
    "Un `enum` define un conjunto fijo de valores: días, estados, niveles.",
    "Los `enum` combinan muy bien con `switch`.",
    "Un *text block* (`\"\"\" ... \"\"\"`) escribe texto de varias líneas sin concatenar.",
  ],
  code='''record Producto(String nombre, double precio) {}

enum Nivel { BAJO, MEDIO, ALTO }

public class Main {
    static String describir(Nivel n) {
        return switch (n) {
            case BAJO -> "Poco urgente";
            case MEDIO -> "Atender pronto";
            case ALTO -> "Urgente";
        };
    }

    public static void main(String[] args) {
        Producto p = new Producto("Cuaderno", 2.50);
        System.out.println(p);
        System.out.println(p.nombre() + " cuesta " + p.precio());

        for (Nivel n : Nivel.values()) {
            System.out.println(n + " -> " + describir(n));
        }

        String mensaje = """
                Línea uno
                  Línea dos con sangría
                Línea tres
                """;
        System.out.print(mensaje);
    }
}
''',
  exercise="Crea `enum Estado { EXCELENTE, APROBADO, REPROBADO }` y `record Estudiante(String nombre, double nota)`. El record debe rechazar notas fuera de 0 a 10 lanzando `IllegalArgumentException` con el mensaje `Nota fuera de rango: <nota>` (usa un constructor compacto). En `Main` escribe `static Estado evaluar(Estudiante e)`: `EXCELENTE` con 9 o más, `APROBADO` con 7 o más y `REPROBADO` en otro caso. Muestra en `main` el resultado de tres estudiantes.",
  solution=r'''enum Estado { EXCELENTE, APROBADO, REPROBADO }

record Estudiante(String nombre, double nota) {
    Estudiante {
        if (nota < 0 || nota > 10) {
            throw new IllegalArgumentException("Nota fuera de rango: " + nota);
        }
    }
}

public class Main {
    static Estado evaluar(Estudiante e) {
        if (e.nota() >= 9) return Estado.EXCELENTE;
        if (e.nota() >= 7) return Estado.APROBADO;
        return Estado.REPROBADO;
    }

    public static void main(String[] args) {
        Estudiante[] lista = {
            new Estudiante("Ana", 9.1),
            new Estudiante("Luis", 6.5),
            new Estudiante("Marta", 7.0)
        };
        for (Estudiante e : lista) {
            System.out.println(e.nombre() + ": " + evaluar(e));
        }
    }
}
''',
  quiz=[
    ("¿Qué genera automáticamente un `record`?",
     ["Solo el constructor", "Constructor, getters, equals, hashCode y toString", "Nada", "Un main"], 1,
     "Es la forma más corta de declarar una clase de solo datos."),
    ("¿Para qué sirve un `enum`?",
     ["Para guardar texto largo", "Para un conjunto fijo de valores con nombre", "Para leer teclado", "Para ordenar listas"], 1,
     "Ejemplos: días de la semana, estados de un pedido, niveles de prioridad."),
    ("¿Puedes cambiar la nota de un `record Estudiante(String nombre, double nota)` con un setter?",
     ["Sí, el record genera `setNota`", "No: los campos de un record son finales; creas otro record", "Solo si el campo es `private`", "Solo dentro de un `enum`"], 1,
     "Un record es inmutable: no tiene setters. Para \"cambiar\" un dato se crea un record nuevo con el valor distinto."),
  ])

L(week=8, id="8.3", title="Proyecto final: gestor de tareas",
  ideas=[
    "Reúne todo lo aprendido: clases, `ArrayList`, `Scanner`, bucle con menú y `switch`.",
    "Estructura: un `record` para la tarea, una lista para guardarlas y un bucle `while` que muestra el menú hasta que el usuario sale.",
    "Primero haz que funcione agregar y listar. Después amplía.",
    "Cuando termines, súbelo a GitHub: será tu primer proyecto de portafolio.",
  ],
  stdin="1\nComprar pan\n1\nEstudiar Java\n2\n0\n",
  code='''import java.util.ArrayList;
import java.util.Scanner;

record Tarea(String titulo) {}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        ArrayList<Tarea> tareas = new ArrayList<>();
        int opcion;

        do {
            System.out.println("\\n1) Agregar  2) Listar  0) Salir");
            System.out.print("Opción: ");
            opcion = Integer.parseInt(sc.nextLine().trim());

            switch (opcion) {
                case 1 -> {
                    System.out.print("Título: ");
                    tareas.add(new Tarea(sc.nextLine()));
                }
                case 2 -> {
                    if (tareas.isEmpty()) System.out.println("(sin tareas)");
                    for (int i = 0; i < tareas.size(); i++) {
                        System.out.println((i + 1) + ". " + tareas.get(i).titulo());
                    }
                }
                case 0 -> System.out.println("Hasta pronto");
                default -> System.out.println("Opción inválida");
            }
        } while (opcion != 0);
        sc.close();
    }
}
''',
  exercise="Amplía el gestor: opción 3 (completar) y 4 (eliminar): cada una muestra la lista, pide el número de tarea y actúa (`Número inválido` si no existe). Añade la opción 5, que imprime `Pendientes: <cuántas tareas faltan por completar>` usando un stream. Cambia `Tarea` a `record Tarea(String titulo, boolean hecha)` y muestra `[x]` o `[ ]` al listar (`1. [x] Comprar pan`); una lista vacía muestra `(sin tareas)` y una opción desconocida `Opción inválida`. Reto extra: guarda las tareas en un archivo con `java.nio.file.Files`.",
  solution_stdin="1\nComprar pan\n1\nEstudiar Java\n3\n1\n2\n5\n4\n2\n2\n0\n",
  solution=r'''import java.util.ArrayList;
import java.util.Scanner;

record Tarea(String titulo, boolean hecha) {}

public class Main {
    static void listar(ArrayList<Tarea> tareas) {
        if (tareas.isEmpty()) {
            System.out.println("(sin tareas)");
            return;
        }
        for (int i = 0; i < tareas.size(); i++) {
            Tarea t = tareas.get(i);
            System.out.println((i + 1) + ". [" + (t.hecha() ? "x" : " ") + "] " + t.titulo());
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        ArrayList<Tarea> tareas = new ArrayList<>();
        int opcion;
        do {
            System.out.println("\n1) Agregar  2) Listar  3) Completar  4) Eliminar  5) Pendientes  0) Salir");
            System.out.print("Opción: ");
            opcion = Integer.parseInt(sc.nextLine().trim());
            switch (opcion) {
                case 1 -> {
                    System.out.print("Título: ");
                    tareas.add(new Tarea(sc.nextLine(), false));
                }
                case 2 -> listar(tareas);
                case 3, 4 -> {
                    listar(tareas);
                    System.out.print("Número de tarea: ");
                    int n = Integer.parseInt(sc.nextLine().trim()) - 1;
                    if (n < 0 || n >= tareas.size()) {
                        System.out.println("Número inválido");
                    } else if (opcion == 3) {
                        tareas.set(n, new Tarea(tareas.get(n).titulo(), true));
                    } else {
                        tareas.remove(n);
                    }
                }
                case 5 -> System.out.println("Pendientes: " + tareas.stream().filter(t -> !t.hecha()).count());
                case 0 -> System.out.println("Hasta pronto");
                default -> System.out.println("Opción inválida");
            }
        } while (opcion != 0);
        sc.close();
    }
}
''',
  quiz=[
    ("¿Qué estructura usarías para guardar una cantidad variable de tareas?",
     ["int[] de tamaño 10", "ArrayList<Tarea>", "Un solo String", "char"], 1,
     "`ArrayList` crece según se necesite."),
    ("¿Qué bucle encaja mejor en un menú que debe mostrarse al menos una vez?",
     ["do-while", "for-each", "switch", "if"], 0,
     "`do-while` muestra el menú y luego decide si repetir."),
    ("En el gestor se lee con `Integer.parseInt(sc.nextLine())` en vez de `sc.nextInt()`. ¿Qué problema evita?",
     ["Que el número sea negativo", "Que quede un salto de línea pendiente que rompe la lectura del título", "Que `Scanner` se cierre solo", "Que el número tenga decimales"], 1,
     "Mezclar `nextInt()` con `nextLine()` deja un `\\n` colgando. Leer siempre líneas y convertir con `parseInt` mantiene la entrada ordenada."),
  ])
