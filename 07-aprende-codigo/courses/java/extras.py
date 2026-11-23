# -*- coding: utf-8 -*-
# Variedad por lección: predice la salida, caza el bug (solución saboteada) y 3 pistas progresivas.
# Verificar con: python tools/verificar_extras.py java

PROJECT = dict(
    name="Backend de un gestor de pedidos y tareas",
    goal="De cero a tu primer backend en Java: un sistema por capas que recibe datos, valida, calcula, guarda en colecciones y atiende peticiones desde un menú.",
    layers=['Entrada/Salida', 'Lógica de negocio', 'Modelo de dominio', 'Colecciones y datos', 'Manejo de errores', 'Servicio/API'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Entrada/Salida', name='Credencial de agente', why='Lee datos del usuario con Scanner y los muestra: la puerta de entrada del sistema.'),
        incident=dict(
            story='Soporte: la agente "Ana María" sale en su credencial con la meta " María".',
            log='Hola, Ana\nMeta:  María',
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String nombre = sc.next();
        String meta = sc.nextLine();
        System.out.println("Hola, " + nombre);
        System.out.println("Meta: " + meta);
    }
}
''',
            options=[
                'Scanner no lee tildes: la í de María corta la lectura y deja basura en la meta.',
                'next() lee solo hasta el primer espacio y deja el resto de la línea; el nextLine() siguiente se lo traga como si fuera la meta.',
                'println no imprime bien los textos que traen espacios; hay que usar print con comillas.',
                'Falta sc.close(): sin cerrarlo el Scanner mezcla las líneas.',
            ],
            correct=1,
            why='next() corta en el primer espacio y no consume el resto de la línea, así que nextLine() devuelve " María" y la meta real nunca se lee. Lee las dos con nextLine().'),
        decide=dict(
            kind='edge',
            q='El usuario pulsa Enter sin escribir su nombre y la variable llega como "". ¿Qué debería hacer la credencial?',
            options=[
                'Imprimir "Hola, " tal cual y seguir como si nada.',
                'Lanzar una RuntimeException y dejar que el programa se caiga con estilo.',
                'Comprobar nombre.isBlank() y volver a pedirlo con un mensaje claro: una credencial sin nombre no sirve para nada.',
                'Poner "Agente X" en silencio, sin avisar a nadie.',
            ],
            correct=2,
            why='Un texto vacío no es un error de Java sino del negocio, y decidir qué hacer te toca a ti. Cambiaría de opinión en un script de pruebas, donde imprimir tal cual es suficiente.'),
        refactor=dict(
            story='La credencial sale bien, pero las variables parecen sacadas de una sopa de letras.',
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner s = new Scanner(System.in);
        String a = s.nextLine();
        String b = s.nextLine();
        System.out.println("Hola, " + a);
        System.out.println("Meta: " + b);
        System.out.println(a + " -> " + b);
        System.out.println("Letras en tu nombre: " + a.length());
    }
}
''',
            smells=[
                'Las variables tienen nombres de una letra que no dicen qué guardan.',
                'Hay que adivinar que a es el nombre y b es la meta.',
            ],
            rules=[
                ('Sin la variable a', '\\ba\\b', 0, 0),
                ('Sin la variable b', '\\bb\\b', 0, 0),
                ('Sin la variable s', '\\bs\\b', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    public static void main(String[] args) {
        System.out.print("A");
        System.out.print("B");
        System.out.println("C");
        System.out.println("D" + 1 + 2);
        System.out.println(1 + 2 + "E");
    }
}
''',
            options=['ABC\nD3\n3E', 'A\nB\nC\nD12\n3E', 'ABC\nD12\n3E', 'ABC\nD12\n12E'],
            correct=2,
            why='`print` no salta de línea, así que ABC sale junto. Con un texto a la izquierda, `+` concatena: `"D" + 1 + 2` da D12; en cambio `1 + 2 + "E"` suma primero y da 3E.'),
        sabotage=dict(
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String nombre = sc.nextLine();
        String meta = sc.nextLine();

        System.out.println("Hola " + nombre);
        System.out.println("Meta: " + meta);
        System.out.println(nombre + " -> " + meta);
        System.out.println("Letras en tu nombre: " + nombre.length() + 1);
    }
}
''',
            story='El agente se presentó sin coma y contó una letra de más: hasta su propio nombre le parece largo.',
            bugs=2),
        hints=[
            '`Scanner` lee lo que escribe el usuario: `nextLine()` devuelve una línea completa como `String` y `length()` dice cuántos caracteres tiene.',
            'Crea el `Scanner`, lee dos líneas (nombre y meta) en dos variables e imprime cuatro líneas con `println`, uniendo textos con `+`.',
            'Una pieza clave: `System.out.println("Letras en tu nombre: " + nombre.length());`',
        ]),
    "1.2": dict(
        piece=dict(layer='Lógica de negocio', name='Factura con IVA', why='Calcula subtotal, impuesto y total: el dinero siempre se calcula en un solo lugar.'),
        incident=dict(
            story='Contabilidad: la mini factura nunca cobra IVA, el total siempre sale igual al subtotal.',
            log='Subtotal: 50.0\nIVA: 0.0\nTotal: 50.0',
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double precio = sc.nextDouble();
        int cantidad = sc.nextInt();
        double subtotal = precio * cantidad;
        double iva = subtotal * (15 / 100);
        double total = subtotal + iva;
        System.out.println("Subtotal: " + subtotal);
        System.out.println("IVA: " + iva);
        System.out.println("Total: " + total);
    }
}
''',
            options=[
                'subtotal es double y por eso el IVA se redondea siempre a cero.',
                'El precio debería ser float porque double pierde los decimales.',
                'El IVA debe calcularse después del total y no antes.',
                '15 / 100 son dos enteros y Java hace división entera: da 0, y subtotal por 0 es 0. Escribe 0.15 (o 15 / 100.0).',
            ],
            correct=3,
            why='Cuando los dos operandos son int la división descarta los decimales, así que 15 / 100 vale 0. Con 0.15 o 15 / 100.0 la cuenta se hace en double.'),
        decide=dict(
            kind='tradeoff',
            q='Para guardar el dinero de la factura: ¿double o algo más serio?',
            options=[
                'Para este ejercicio sirve double; en un sistema de cobros reales guarda centavos en un long o usa BigDecimal.',
                'float, que ocupa menos memoria y para dinero va sobrado.',
                'String, para no perder ningún decimal.',
                'double siempre y redondear con Math.round después de cada suma.',
            ],
            correct=0,
            why='double no representa exactos números como 0.15 y en sumas largas el error se acumula. Para una práctica es perfecto; con facturas de verdad el costo de BigDecimal o de los centavos enteros se paga solo.'),
        refactor=dict(
            story='La factura cuadra, pero el cálculo del subtotal está copiado cuatro veces y el 0.15 anda suelto.',
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double p = sc.nextDouble();
        int c = sc.nextInt();
        System.out.println("Subtotal: " + p * c);
        System.out.println("IVA: " + p * c * 0.15);
        System.out.println("Total: " + (p * c + p * c * 0.15));
        System.out.println("Cada unidad cuesta: " + (p * c + p * c * 0.15) / c);
    }
}
''',
            smells=[
                'El mismo cálculo se repite en varias líneas.',
                'El 0.15 aparece suelto, sin nombre.',
                'Las variables p y c no dicen qué son.',
            ],
            rules=[
                ('El 0.15 aparece una sola vez (como constante)', '0\\.15', 1, 1),
                ('Sin variables de una letra', '\\b[pc]\\b', 0, 0),
                ('Guarda el total en una variable', 'double\\s+total', 1, 9),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    public static void main(String[] args) {
        int a = 7, b = 2;
        System.out.println(a / b);
        System.out.println(a / (double) b);
        System.out.println((double) (a / b));
        System.out.println(a % b);
    }
}
''',
            options=['3.5\n3.5\n3.5\n1', '3\n3.5\n3\n1', '3\n3.5\n3.5\n1', '3\n3.5\n3.0\n1'],
            correct=3,
            why='`7 / 2` entre enteros da 3. Convertir un operando a `double` antes de dividir da 3.5, pero convertir el resultado ya es tarde: 3 se vuelve 3.0.'),
        sabotage=dict(
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double precio = sc.nextDouble();
        int cantidad = sc.nextInt();
        final double IVA = 1.15;

        double subtotal = precio * cantidad;
        double impuesto = subtotal * IVA;
        double total = subtotal + impuesto;

        System.out.println("Subtotal: " + subtotal);
        System.out.println("IVA: " + impuesto);
        System.out.println("Total: " + total);
        System.out.println("Cada unidad cuesta: " + subtotal / cantidad);
    }
}
''',
            story='El contador confundió «15 %» con «115 %» y repartió el precio sin impuestos: la tienda quiebra el primer día.',
            bugs=2),
        hints=[
            'Con `Scanner`, `nextDouble()` lee el precio y `nextInt()` la cantidad. El IVA es un porcentaje del **subtotal**, no del precio unitario.',
            'Calcula en orden: subtotal, IVA sobre el subtotal, total = subtotal + IVA y, al final, el total dividido entre la cantidad. Imprime las cuatro líneas con el texto exacto.',
            '`double impuesto = subtotal * 0.15;` y recuerda que `double / int` sí da decimales.',
        ]),
    "1.3": dict(
        piece=dict(layer='Entrada/Salida', name='Lector mixto de datos', why='Lee números y texto sin que el salto de línea pendiente rompa la entrada.'),
        incident=dict(
            story='Soporte: el termómetro se cae cuando alguien escribe 36.5 como temperatura.',
            log='Exception in thread "main" java.util.InputMismatchException\n\tat java.base/java.util.Scanner.throwFor(Scanner.java:947)\n\tat java.base/java.util.Scanner.next(Scanner.java:1602)\n\tat java.base/java.util.Scanner.nextInt(Scanner.java:2267)\n\tat java.base/java.util.Scanner.nextInt(Scanner.java:2221)\n\tat Main.main(Main.java:6)',
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int c = sc.nextInt();
        sc.nextLine();
        String ciudad = sc.nextLine();
        System.out.println(ciudad + ": " + c + " °C");
    }
}
''',
            options=[
                'nextInt() solo acepta enteros: la temperatura tiene decimales y debe guardarse en un double leído con nextDouble().',
                'Falta un sc.nextLine() antes, y por eso el punto decimal se lee como salto de línea.',
                'El valor 36.5 es demasiado grande para un int y se desborda.',
                'La excepción es del sistema de archivos: Main.java no está en la carpeta correcta.',
            ],
            correct=0,
            why='nextInt() rechaza "36.5" con InputMismatchException porque no es un entero. Declara double c y léelo con nextDouble().'),
        decide=dict(
            kind='edge',
            q='El usuario escribe 36,5 con coma y, según el idioma de la máquina, nextDouble lanza InputMismatchException. ¿Qué haces?',
            options=[
                'Nada: es culpa del usuario por no leer el manual.',
                'Cambiar nextDouble por nextInt para que nunca falle.',
                'Atrapar Exception con un catch vacío y seguir con temperatura 0.',
                'Leer la línea como texto, cambiar la coma por punto y convertir con Double.parseDouble dentro de un try/catch que vuelva a pedir el dato.',
            ],
            correct=3,
            why='Aceptar ambos separadores ahorra llamadas a soporte sin esconder errores reales. Si el programa corre siempre con un Locale fijo, nextDouble a secas basta.'),
        refactor=dict(
            story='El termómetro convierte bien, pero mete toda la fórmula dentro del println y las variables no dicen nada.',
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double a = sc.nextDouble();
        sc.nextLine();
        String b = sc.nextLine();
        System.out.println(b + ": " + a + " °C = " + (a * 9 / 5 + 32) + " °F = " + (a + 273.15) + " K");
    }
}
''',
            smells=[
                'Todo el cálculo está metido dentro del println, difícil de leer.',
                'Las variables a y b no dicen si son grados, ciudad o qué.',
            ],
            rules=[
                ('Sin variables de una letra', '\\b[ab]\\b', 0, 0),
                ('Calcula F y K en variables propias', 'double\\s+\\w+\\s*=\\s*\\w+\\s*[*+]', 2, 9),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    public static void main(String[] args) {
        java.util.Scanner sc = new java.util.Scanner(System.in);
        int n = sc.nextInt();
        String resto = sc.nextLine();
        String linea = sc.nextLine();
        System.out.println("[" + resto + "]");
        System.out.println("[" + linea + "]");
        System.out.println(n * 2);
    }
}
''',
            stdin='5\nhola mundo\n',
            options=['[hola mundo]\n[]\n10', '[]\n[hola mundo]\n10', '[5]\n[hola mundo]\n10', '[]\n[hola mundo]\n55'],
            correct=1,
            why='`nextInt()` lee el 5 pero deja el salto de línea pendiente; el primer `nextLine()` se lo traga y devuelve texto vacío. El segundo sí lee `hola mundo`.'),
        sabotage=dict(
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double c = sc.nextDouble();
        String ciudad = sc.nextLine();

        double f = c * 9 / 5 + 23;
        double k = c + 273.15;
        System.out.println(ciudad + ": " + c + " °C = " + f + " °F = " + k + " K");
        sc.close();
    }
}
''',
            story='El termómetro leyó una ciudad invisible y, de paso, se inventó un 23: Quito amaneció sin nombre y con fiebre rara.',
            bugs=2),
        hints=[
            '`nextDouble()` deja pendiente el salto de línea; si luego llamas a `nextLine()` obtendrás un texto vacío.',
            'Lee el número, descarta el resto de esa línea con un `nextLine()` extra y recién entonces lee la ciudad con otro `nextLine()`. Después aplica las dos fórmulas e imprime una sola línea.',
            '`sc.nextLine();` justo después de `nextDouble()`, sin guardar lo que devuelve.',
        ]),
    "2.1": dict(
        piece=dict(layer='Lógica de negocio', name='Reglas de calendario', why='Decide con condicionales cuántos días tiene un mes, incluidos los años bisiestos.'),
        incident=dict(
            story='Soporte: el calendario del dragón dice que febrero de 1900 tuvo 29 días.',
            log='Días: 29',
            code=r'''import java.util.Scanner;

public class Main {
    static boolean esBisiesto(int anio) {
        return anio % 4 == 0;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int mes = sc.nextInt();
        int anio = sc.nextInt();
        int dias = (mes == 2) ? (esBisiesto(anio) ? 29 : 28) : 30;
        System.out.println("Días: " + dias);
    }
}
''',
            options=[
                'El operador ternario de main está mal armado y por eso febrero siempre devuelve 29.',
                'El año 1900 es muy grande y el int pierde precisión al compararlo.',
                'esBisiesto solo mira si el año es divisible entre 4 y olvida la excepción de los siglos: 1900 se divide entre 100 pero no entre 400.',
                'El mes se lee antes que el año y por eso se intercambian los datos.',
            ],
            correct=2,
            why='Un año es bisiesto si es divisible entre 4 y no entre 100, o si lo es entre 400. Con return (anio % 4 == 0 && anio % 100 != 0) || anio % 400 == 0 el 1900 deja de colarse.'),
        decide=dict(
            kind='tradeoff',
            q='Para diasDelMes: ¿un switch o un arreglo int[] con los 31, 28, 31... indexado por mes - 1?',
            options=[
                'El arreglo siempre, porque es más rápido y eso es lo único que importa.',
                'El switch: cada mes queda a la vista y febrero, que depende del año, tiene su propio caso sin trucos.',
                'Doce if seguidos, que así todo se lee en orden.',
                'Un HashMap de mes a días, que para eso es la estructura estrella.',
            ],
            correct=1,
            why='La diferencia de velocidad con 12 casos es ridícula, y febrero es la excepción que el switch expresa mejor. Con una tabla de cientos de filas cambiaría a datos en un arreglo o un mapa.'),
        refactor=dict(
            story='Los días salen bien, pero el código parece una escalera sin fin de if y else.',
            code=r'''import java.util.Scanner;

public class Main {
    static boolean esBisiesto(int anio) {
        if (anio % 400 == 0) {
            return true;
        } else {
            if (anio % 100 == 0) {
                return false;
            } else {
                if (anio % 4 == 0) {
                    return true;
                } else {
                    return false;
                }
            }
        }
    }

    static int diasDelMes(int mes, int anio) {
        if (mes == 1) return 31;
        else if (mes == 2) {
            if (esBisiesto(anio)) return 29;
            else return 28;
        }
        else if (mes == 3) return 31;
        else if (mes == 4) return 30;
        else if (mes == 5) return 31;
        else if (mes == 6) return 30;
        else if (mes == 7) return 31;
        else if (mes == 8) return 31;
        else if (mes == 9) return 30;
        else if (mes == 10) return 31;
        else if (mes == 11) return 30;
        else if (mes == 12) return 31;
        else return -1;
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
            smells=[
                'esBisiesto devuelve true y false a mano dentro de if anidados.',
                'diasDelMes es una cadena de doce comparaciones casi idénticas.',
                'Hay else detrás de returns que no hacen falta.',
            ],
            rules=[
                ('esBisiesto devuelve la expresión, no true o false sueltos', 'return\\s+(true|false)\\b', 0, 0),
                ('Sin cadena de comparaciones con mes', '\\bmes\\s*==', 0, 2),
                ('Usa switch para los meses', '\\bswitch\\b', 1, 1),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    public static void main(String[] args) {
        int n = 3;
        switch (n) {
            case 1: System.out.println("uno");
            case 3: System.out.println("tres");
            case 4: System.out.println("cuatro"); break;
            default: System.out.println("otro");
        }
    }
}
''',
            options=['tres', 'tres\ncuatro\notro', 'tres\ncuatro', 'otro'],
            correct=2,
            why='Sin `break`, el `switch` sigue de largo: entra en `case 3`, cae al `case 4` y ahí un `break` por fin lo detiene. `default` no se ejecuta.'),
        sabotage=dict(
            code=r'''import java.util.Scanner;

public class Main {
    static boolean esBisiesto(int anio) {
        return anio % 4 == 0;
    }

    static int diasDelMes(int mes, int anio) {
        return switch (mes) {
            case 4, 6, 9, 11 -> 30;
            case 2 -> 28;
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
            story='El calendario cree que todo año divisible entre 4 es bisiesto... y luego olvida que febrero existe en años bisiestos.',
            bugs=2),
        hints=[
            'Un año es bisiesto si cumple una de dos condiciones unidas con `||`. El `switch` con flechas puede devolver el valor directamente.',
            'Primero `esBisiesto` con `%`; luego `diasDelMes` con un `switch` (30, 31 y febrero con 28 o 29) y un `default` para meses inválidos. En `main` lee mes y año y decide qué imprimir.',
            'En febrero: `esBisiesto(anio) ? 29 : 28`.',
        ]),
    "2.2": dict(
        piece=dict(layer='Lógica de negocio', name='Motor de reglas con bucles', why='Recorre una secuencia aplicando una regla a cada elemento y lleva la cuenta.'),
        incident=dict(
            story='Soporte: el FizzBuzz imprime Fizz en el 15 y el marcador final dice FizzBuzz: 0.',
            log='1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizz\nFizz: 5, Buzz: 2, FizzBuzz: 0',
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int fizz = 0, buzz = 0, ambos = 0;
        for (int i = 1; i <= n; i++) {
            if (i % 3 == 0) { System.out.println("Fizz"); fizz++; }
            else if (i % 5 == 0) { System.out.println("Buzz"); buzz++; }
            else if (i % 15 == 0) { System.out.println("FizzBuzz"); ambos++; }
            else { System.out.println(i); }
        }
        System.out.println("Fizz: " + fizz + ", Buzz: " + buzz + ", FizzBuzz: " + ambos);
    }
}
''',
            options=[
                'El bucle termina en 14 porque usa < en lugar de <=.',
                'El if/else se evalúa en orden y la rama del 3 atrapa al 15 antes de que llegue a la suya: el caso más específico debe ir primero.',
                'i % 15 nunca vale 0 con int; hay que escribir 15.0.',
                'Los contadores deberían ser double para poder llegar a 5.',
            ],
            correct=1,
            why='Un múltiplo de 15 también es múltiplo de 3, así que entra en la primera rama que se cumple. Pon i % 15 == 0 al principio de la cadena.'),
        decide=dict(
            kind='tradeoff',
            q='Para detectar el FizzBuzz: ¿escribes i % 15 == 0 o i % 3 == 0 && i % 5 == 0?',
            options=[
                'Ninguno: lo más claro es mirar si i termina en 3 o en 5 como texto.',
                'Cuatro if independientes sin else, cada uno imprime lo suyo.',
                'i % 3 == 0 primero, porque 3 es el menor.',
                'Cualquiera de los dos, siempre antes de los casos más generales; el && explica el porqué y el 15 es más corto.',
            ],
            correct=3,
            why='Lo importante es el orden: el caso específico primero. i % 15 es más corto, i % 3 == 0 && i % 5 == 0 se lee como la regla. Si las reglas pasaran a 7 y 11, la forma con && escala sin calcular el mínimo común múltiplo.'),
        refactor=dict(
            story='El FizzBuzz cuenta bien, pero está lleno de else con if adentro y contadores crípticos.',
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int a = 0, b = 0, c = 0;
        for (int i = 1; i <= n; i++) {
            if (i % 3 == 0 && i % 5 == 0) {
                System.out.println("FizzBuzz");
                c++;
            } else {
                if (i % 3 == 0) {
                    System.out.println("Fizz");
                    a++;
                } else {
                    if (i % 5 == 0) {
                        System.out.println("Buzz");
                        b++;
                    } else {
                        System.out.println(i);
                    }
                }
            }
        }
        System.out.println("Fizz: " + a + ", Buzz: " + b + ", FizzBuzz: " + c);
    }
}
''',
            smells=[
                'Hay else seguido de if, en lugar de else if.',
                'Los contadores a, b y c no dicen qué cuentan.',
                'La indentación crece sin necesidad.',
            ],
            rules=[
                ('Sin else { if anidado', 'else\\s*\\{\\s*if', 0, 0),
                ('Sin contadores de una letra', '\\b[abc]\\b', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    public static void main(String[] args) {
        int suma = 0;
        for (int i = 1; i <= 10; i++) {
            if (i % 2 == 0) continue;
            if (i > 7) break;
            suma += i;
        }
        System.out.println(suma);
    }
}
''',
            options=['25', '16', '12', '20'],
            correct=1,
            why='`continue` salta los pares y `break` corta el bucle al llegar al 9. Solo se suman 1, 3, 5 y 7, que dan 16.'),
        sabotage=dict(
            code=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int fizz = 0, buzz = 0, ambos = 0;
        for (int i = 1; i <= n; i++) {
            if (i % 3 == 0 && i % 5 == 0 && i < 15) {
                System.out.println("FizzBuzz");
                ambos++;
                fizz++;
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
            story='El duende dejó al 15 sin su cartel FizzBuzz y encima contó cada FizzBuzz dos veces.',
            bugs=2),
        hints=[
            'Un bucle `for` recorre del 1 al `n`. El orden de las preguntas importa: lo más específico (múltiplo de 15) va primero.',
            'Lleva tres contadores fuera del bucle; en cada vuelta decide cuál de las cuatro situaciones ocurre, imprime y suma al contador que toque. Al terminar imprime el marcador.',
            '`if (i % 15 == 0) { ... }` va antes de preguntar por 3 y por 5.',
        ]),
    "3.1": dict(
        piece=dict(layer='Colecciones y datos', name='Estadísticas de notas', why='Guarda varios valores en un arreglo y saca mínimo, máximo y promedio.'),
        incident=dict(
            story='Soporte: el boletín se cae apenas alguien carga las notas de un curso.',
            log='Nota: 5\nNota: 9\nNota: 4\nException in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 3\n\tat Main.main(Main.java:13)',
            code=r'''import java.util.Arrays;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] datos = new int[n];
        for (int i = 0; i < n; i++) {
            datos[i] = sc.nextInt();
        }
        for (int i = 0; i <= datos.length; i++) {
            System.out.println("Nota: " + datos[i]);
        }
    }
}
''',
            options=[
                'Arrays.toString no puede imprimir un arreglo de tamaño 3.',
                'Scanner entrega los números como texto y por eso el índice se sale.',
                'new int[n] crea n + 1 posiciones y por eso sobra una.',
                'El for de impresión usa i <= datos.length: los índices válidos de un arreglo de n elementos van de 0 a n - 1, así que en la última vuelta lee datos[n], que no existe.',
            ],
            correct=3,
            why='Con 3 notas los índices son 0, 1 y 2; la vuelta con i = 3 se sale del arreglo, después de imprimir las tres notas buenas. Cambia la condición a i < datos.length.'),
        decide=dict(
            kind='tradeoff',
            q='Para mostrar las notas ordenadas: ¿ordenas el arreglo original o una copia?',
            options=[
                'Una copia con Arrays.copyOf: gastas algo de memoria, pero el original conserva el orden de entrada para el resto de los cálculos.',
                'El original: ahorra memoria y para eso está Arrays.sort.',
                'Ninguno: ordenar cuesta tiempo y el boletín no lo necesita.',
                'Una copia, pero armada a mano con un bucle de double.',
            ],
            correct=0,
            why='La memoria extra son n enteros, nada frente a un bug de datos reordenados sin querer. Con millones de datos y sin necesidad de conservar el orden, ordenar en sitio sí sería la elección.'),
        refactor=dict(
            story='El boletín funciona, pero tiene siete bucles for y variables que parecen un abecedario.',
            code=r'''import java.util.Arrays;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) {
            a[i] = sc.nextInt();
        }
        int mi = a[0];
        for (int i = 1; i < n; i++) {
            if (a[i] < mi) mi = a[i];
        }
        int ma = a[0];
        for (int i = 1; i < n; i++) {
            if (a[i] > ma) ma = a[i];
        }
        int s = 0;
        for (int i = 0; i < n; i++) {
            s = s + a[i];
        }
        double p = (double) s / n;
        int c = 0;
        for (int i = 0; i < n; i++) {
            if (a[i] > p) c++;
        }
        int[] b = new int[n];
        for (int i = 0; i < n; i++) {
            b[i] = a[i];
        }
        Arrays.sort(b);
        System.out.println("Mínimo: " + mi);
        System.out.println("Máximo: " + ma);
        System.out.println("Promedio: " + p);
        System.out.println("Por encima del promedio: " + c);
        System.out.println("Ordenados: " + Arrays.toString(b));
    }
}
''',
            smells=[
                'Mínimo, máximo y suma recorren el arreglo por separado, una vez cada uno.',
                'La copia se hace a mano con otro bucle.',
                'Los nombres a, b, s, p y c no explican nada.',
            ],
            rules=[
                ('Como mucho 4 bucles for', '\\bfor\\s*\\(', 0, 4),
                ('Sin variables cortas', '\\b(a|b|s|p|c|mi|ma)\\b', 0, 0),
                ('Copia con Arrays.copyOf', 'Arrays\\.copyOf', 1, 1),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    public static void main(String[] args) {
        int[] a = {1, 2, 3};
        int[] b = a;
        b[0] = 99;
        int[] c = a.clone();
        c[1] = 50;
        System.out.println(a[0] + " " + a[1]);
        System.out.println(java.util.Arrays.toString(c));
    }
}
''',
            options=['1 2\n[99, 50, 3]', '99 50\n[99, 50, 3]', '99 2\n[99, 50, 3]', '99 2\n[1, 50, 3]'],
            correct=2,
            why='`b = a` no copia: ambas variables apuntan al mismo arreglo, así que `a[0]` cambia a 99. `clone()` sí crea una copia: tocar `c[1]` no afecta a `a`.'),
        sabotage=dict(
            code=r'''import java.util.Arrays;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] datos = new int[n];
        for (int i = 0; i < n; i++) {
            datos[i] = sc.nextInt();
        }

        int min = 0, max = 0, suma = 0;
        for (int d : datos) {
            if (d < min) min = d;
            if (d > max) max = d;
            suma += d;
        }
        double promedio = (double) suma / datos.length;
        int arriba = 0;
        for (int d : datos) {
            if (d >= promedio) arriba++;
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
            story='El boletín empezó con mínimo 0 y máximo 0 «por si acaso», y ahora ninguna nota se atreve a ganarle a un cero.',
            bugs=2),
        hints=[
            'Un arreglo guarda `n` valores del mismo tipo: se crea con `new int[n]` y se llena con un bucle que lee con `nextInt()`.',
            'Inicia mínimo y máximo con el primer elemento (no con 0), acumula la suma en el mismo recorrido, calcula el promedio con división decimal y cuenta en otro recorrido los mayores. Ordena una **copia**.',
            '`double promedio = (double) suma / n;`',
        ]),
    "3.2": dict(
        piece=dict(layer='Lógica de negocio', name='Métodos reutilizables', why='Encapsula una regla en un método para usarla desde cualquier parte sin copiarla.'),
        incident=dict(
            story='Soporte: el reporte de primos dice que 4 y 9 son primos.',
            log='Primos: 2 3 4 5 7 9 11 13 17 19\nCantidad: 10',
            code=r'''public class Main {
    static boolean esPrimo(int n) {
        if (n < 2) return false;
        for (int i = 2; i * i < n; i++) {
            if (n % i == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder("Primos:");
        int cantidad = 0;
        for (int i = 1; i <= 20; i++) {
            if (esPrimo(i)) {
                sb.append(" ").append(i);
                cantidad++;
            }
        }
        System.out.println(sb);
        System.out.println("Cantidad: " + cantidad);
    }
}
''',
            options=[
                'El bucle empieza en 2 y debería empezar en 1, por eso se cuelan números compuestos.',
                'StringBuilder agrega los números en el orden equivocado y mezcla primos con compuestos.',
                'La condición del bucle es i * i < n y se queda corta: los cuadrados perfectos como 4 y 9 nunca se prueban contra su propia raíz.',
                'esPrimo debería recibir un double para poder comparar bien con la raíz cuadrada.',
            ],
            correct=2,
            why='Para n = 4 el bucle exige que 2 al cuadrado sea menor que 4, que es falso, así que ni siquiera prueba el divisor 2. Usa i * i <= n y los cuadrados perfectos dejan de colarse.'),
        decide=dict(
            kind='edge',
            q='contarPrimos(a, b) recibe a = 10 y b = 2. ¿Qué debería hacer tu método?',
            options=[
                'Lanzar una excepción: un rango al revés es siempre un error del programador.',
                'Devolver 0: un rango vacío contiene cero primos y el bucle simplemente no corre.',
                'Intercambiar a y b en silencio para contar los primos entre 2 y 10.',
                'Devolver -1 para avisar de que los datos vienen al revés.',
            ],
            correct=1,
            why='Con a > b el for no entra ni una vez, así que 0 sale gratis y es coherente: no hay primos en un rango vacío. Intercambiar sería adivinar lo que quiso el usuario. Cambiaría de opinión si el método fuera público de una librería: ahí una excepción documentada avisa antes del error.'),
        refactor=dict(
            story='Los primos se cuentan bien, pero el código tiene más llaves que un cajón de herramientas.',
            code=r'''import java.util.Scanner;

public class Main {
    static boolean esPrimo(int n) {
        if (n < 2) {
            return false;
        } else {
            for (int i = 2; i <= n / 2; i++) {
                if (n % i == 0) {
                    return false;
                }
            }
            return true;
        }
    }

    static int contarPrimos(int a, int b) {
        int c = 0;
        for (int i = a; i <= b; i++) {
            if (esPrimo(i) == true) {
                c = c + 1;
            }
        }
        return c;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt();
        int b = sc.nextInt();
        String lista = "";
        for (int i = a; i <= b; i++) {
            if (esPrimo(i) == true) {
                lista = lista + " " + i;
            }
        }
        int cuenta = contarPrimos(a, b);
        if (cuenta == 0) {
            lista = " ninguno";
        }
        System.out.println("Primos:" + lista);
        System.out.println("Cantidad: " + cuenta);
    }
}
''',
            smells=[
                'Un else envuelve todo el cuerpo después de un return.',
                'Se compara un boolean con true, que ya es true o false.',
                'Una variable de una letra no dice qué cuenta.',
                'Se arma el texto sumando cadenas dentro de un bucle.',
            ],
            rules=[
                ('Sin else tras un return', r'\belse\b', 0, 0),
                ('Sin comparar con true', r'==\s*true', 0, 0),
                ('Sin la variable c', r'\bc\b', 0, 0),
                ('Usa StringBuilder para armar el texto', r'StringBuilder', 1, 9),
            ],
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
        StringBuilder primos = new StringBuilder("Primos:");
        for (int i = a; i <= b; i++) {
            if (esPrimo(i)) primos.append(" ").append(i);
        }
        int cantidad = contarPrimos(a, b);
        if (cantidad == 0) primos.append(" ninguno");
        System.out.println(primos);
        System.out.println("Cantidad: " + cantidad);
    }
}
'''),
        predict=dict(
            code=r'''public class Main {
    static void cambia(int x, int[] arr) {
        x = 100;
        arr[0] = 100;
        arr = new int[]{7, 7, 7};
    }

    public static void main(String[] args) {
        int n = 1;
        int[] v = {1, 1};
        cambia(n, v);
        System.out.println(n + " " + v[0] + " " + v.length);
    }
}
''',
            options=['100 100 3', '1 1 2', '1 100 2', '1 100 3'],
            correct=2,
            why='Java pasa todo por valor. `n` no cambia. Del arreglo se copia la referencia: modificar `arr[0]` sí afecta a `v`, pero reasignar `arr` solo cambia la copia local.'),
        sabotage=dict(
            code=r'''import java.util.Scanner;

public class Main {
    static boolean esPrimo(int n) {
        if (n < 1) return false;
        for (int i = 2; i * i <= n; i++) {
            if (n % i == 0) return false;
        }
        return true;
    }

    static int contarPrimos(int a, int b) {
        int total = 0;
        for (int i = a; i < b; i++) {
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
            story='El cazador declaró primo al 1 y se olvidó del último número del rango: un monstruo menos y otro de contrabando.',
            bugs=2),
        hints=[
            'Un método que devuelve `boolean` puede cortar en cuanto encuentra un divisor, y otro método puede reutilizarlo.',
            '`esPrimo`: descarta `n < 2` y prueba divisores hasta la raíz. `contarPrimos`: recorre de `a` a `b` (ambos incluidos) llamando a `esPrimo`. En `main` arma el texto con espacios.',
            '`for (int i = 2; i * i <= n; i++) if (n % i == 0) return false;`',
        ]),
    "4.1": dict(
        piece=dict(layer='Entrada/Salida', name='Normalizador de texto', why='Limpia y transforma cadenas antes de que el resto del sistema las use.'),
        incident=dict(
            story='Soporte: invertirPalabras deja huecos y espacios de más en la frase de salida.',
            log='[tres dos   uno   ]',
            code=r'''public class Main {
    static String invertirPalabras(String frase) {
        String[] palabras = frase.split(" ");
        StringBuilder sb = new StringBuilder();
        for (int i = palabras.length - 1; i >= 0; i--) {
            sb.append(palabras[i]).append(" ");
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        System.out.println("[" + invertirPalabras("  uno   dos tres ") + "]");
    }
}
''',
            options=[
                'split(" ") corta en cada espacio y fabrica cadenas vacías donde hay espacios repetidos; además el append deja un espacio tras la última palabra.',
                'StringBuilder no puede recorrerse de atrás hacia adelante; se necesita un String.',
                'El bucle empieza en length - 1 y debería empezar en length.',
                'append(" ") agrega dos espacios a la vez en cada vuelta.',
            ],
            correct=0,
            why='Cada espacio extra produce un elemento vacío, y esos vacíos reaparecen como huecos. Haz trim(), separa con split("\\s+") y pon el espacio solo entre palabras.'),
        decide=dict(
            kind='edge',
            q='esPalindromo(null): ¿qué debería pasar?',
            options=[
                'Devolver true: no hay nada que contradiga que sea palíndromo.',
                'Devolver false en silencio y que nadie se entere.',
                'Fallar rápido con IllegalArgumentException (o Objects.requireNonNull): un null es un bug de quien llama, no un texto raro.',
                'Convertir null en el texto "null" con String.valueOf y seguir.',
            ],
            correct=2,
            why='Un null disfrazado de true o false esconde el bug donde nació. Si el método se alimenta de datos poco fiables, devolver false documentado podría ser razonable.'),
        refactor=dict(
            story='El laboratorio de palabras responde bien, pero arma todo a golpe de cadenas concatenadas.',
            code=r'''public class Main {
    static boolean esPalindromo(String s) {
        String x = "";
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (Character.isLetterOrDigit(c)) {
                x = x + Character.toLowerCase(c);
            }
        }
        String y = "";
        for (int i = x.length() - 1; i >= 0; i--) {
            y = y + x.charAt(i);
        }
        if (x.equals(y) == true) {
            return true;
        } else {
            return false;
        }
    }

    static String invertirPalabras(String frase) {
        String[] p = frase.trim().split("\\s+");
        String r = "";
        for (int i = p.length - 1; i >= 0; i--) {
            r = r + p[i];
            if (i > 0) {
                r = r + " ";
            }
        }
        return r;
    }

    public static void main(String[] args) {
        System.out.println(esPalindromo("Anita lava la tina"));
        System.out.println(esPalindromo("Java"));
        System.out.println(invertirPalabras("  uno   dos tres "));
    }
}
''',
            smells=[
                'Se arma texto sumando cadenas dentro de bucles.',
                'Se devuelve true o false con un if/else en vez de la condición.',
                'Se compara un boolean con true.',
            ],
            rules=[
                ('Sin else para devolver un boolean', '\\belse\\b', 0, 0),
                ('Sin comparar con true', '==\\s*true', 0, 0),
                ('Sin concatenar en bucle (x = x + ...)', '\\b(\\w+)\\s*=\\s*\\1\\s*\\+', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    public static void main(String[] args) {
        String a = "hola";
        String b = "ho" + "la";
        String c = new String("hola");
        System.out.println(a == b);
        System.out.println(a == c);
        System.out.println(a.equals(c));
        String d = a.toUpperCase();
        a.concat("!");
        System.out.println(a + d);
    }
}
''',
            options=['true\ntrue\ntrue\nhola!HOLA', 'true\nfalse\ntrue\nholaHOLA', 'false\nfalse\ntrue\nholaHOLA', 'true\nfalse\nfalse\nHOLAHOLA'],
            correct=1,
            why='`==` compara referencias: el compilador junta `"ho" + "la"` en el mismo literal, pero `new String` crea otro objeto. Además los String son inmutables: `concat` devuelve un texto nuevo que aquí se tira.'),
        sabotage=dict(
            code=r'''public class Main {
    static boolean esPalindromo(String s) {
        String limpio = s.toLowerCase().replace(" ", "");
        String reves = new StringBuilder(limpio).reverse().toString();
        return limpio.equals(reves);
    }

    static String invertirPalabras(String frase) {
        String limpia = frase.trim();
        if (limpia.isEmpty()) return "";
        String[] palabras = limpia.split(" ");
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
            story='El laboratorio solo quitaba espacios (las comas lo arruinan todo) y cortaba las palabras por un único espacio: con dos seguidos aparecieron palabras fantasma.',
            bugs=2),
        hints=[
            'Antes de comparar, limpia el texto: minúsculas y solo letras y dígitos. Para separar palabras sirve `split` con una expresión regular.',
            '`esPalindromo`: limpia con `replaceAll`, invierte con `StringBuilder.reverse()` y compara con `equals`. `invertirPalabras`: `trim()`, `split` y recorre el arreglo de atrás hacia adelante.',
            '`split("\\\\s+")` (dos barras en Java) separa por uno o más espacios seguidos.',
        ]),
    "4.2": dict(
        piece=dict(layer='Colecciones y datos', name='Lista dinámica de pedidos', why='Guarda una cantidad de datos que crece y se filtra mientras el programa corre.'),
        incident=dict(
            story='Soporte: el limpiador de listas deja pares sin borrar: con 2, 4, 6, 7, 8, 9 se queda el 4.',
            log='Impares: [9, 7, 4]\nQuitados: 3',
            code=r'''import java.util.ArrayList;
import java.util.Collections;
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        ArrayList<Integer> nums = new ArrayList<>(Arrays.asList(2, 4, 6, 7, 8, 9));
        int antes = nums.size();
        for (int i = 0; i < nums.size(); i++) {
            if (nums.get(i) % 2 == 0) {
                nums.remove(i);
            }
        }
        Collections.sort(nums, Collections.reverseOrder());
        System.out.println("Impares: " + nums);
        System.out.println("Quitados: " + (antes - nums.size()));
    }
}
''',
            options=[
                'Borrar dentro de un recorrido hacia delante desplaza los elementos y el índice salta el siguiente: nunca se revisa el 4 ni el 8.',
                'Collections.sort con reverseOrder desordena la lista y por eso reaparecen pares.',
                'ArrayList no permite eliminar elementos con remove(int) sin copiar la lista antes.',
                'El módulo % 2 falla con números mayores que 5, así que hay que comparar con == 0 de otra forma.',
            ],
            correct=0,
            why='Al quitar el 2 en el índice 0, el 4 pasa al índice 0 pero el for ya avanza al 1 y se lo salta. Usa nums.removeIf(x -> x % 2 == 0) o recorre de atrás hacia delante.'),
        decide=dict(
            kind='tradeoff',
            q='Necesitas quitar los pares de una ArrayList de 5 elementos. ¿Qué técnica eliges?',
            options=[
                'Un for hacia delante con remove(i): es lo más directo.',
                'Copiar los impares a una lista nueva y no tocar la original nunca, aunque cueste memoria.',
                'Un while con un contador manual y un índice que retrocede cuando borras.',
                'removeIf con una lambda: dice qué quieres quitar y no te obliga a manejar índices.',
            ],
            correct=3,
            why='removeIf evita el clásico salto de elementos y se lee casi como la frase del enunciado. Con millones de datos, o si necesitas conservar la original, copiar a una lista nueva puede ser mejor; con 5 elementos, la claridad gana.'),
        refactor=dict(
            story='La lista queda limpia, pero el código ordena a mano como si no existiera la biblioteca estándar.',
            code=r'''import java.util.ArrayList;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        ArrayList<Integer> l = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            l.add(sc.nextInt());
        }
        int q = 0;
        for (int i = l.size() - 1; i >= 0; i--) {
            if (l.get(i) % 2 == 0) {
                l.remove(i);
                q = q + 1;
            }
        }
        for (int i = 0; i < l.size(); i++) {
            for (int j = 0; j < l.size() - 1 - i; j++) {
                if (l.get(j) < l.get(j + 1)) {
                    int tmp = l.get(j);
                    l.set(j, l.get(j + 1));
                    l.set(j + 1, tmp);
                }
            }
        }
        System.out.println("Impares: " + l);
        System.out.println("Quitados: " + q);
    }
}
''',
            smells=[
                'Hay un burbuja escrito a mano para algo que la biblioteca ya hace.',
                'Los nombres l, q y tmp no cuentan qué guardan.',
                'Borrar con un índice que retrocede es correcto pero delicado.',
            ],
            rules=[
                ('Usa removeIf', r'removeIf', 1, 9),
                ('Ordena con sort', r'\.sort\(', 1, 9),
                ('Sin tmp ni l', r'\b(tmp|l)\b', 0, 0),
                ('Sin bucles anidados a mano', r'(?m)^ {12,}for\b', 0, 0),
            ],
            solution=r'''import java.util.ArrayList;
import java.util.Collections;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        ArrayList<Integer> numeros = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            numeros.add(sc.nextInt());
        }
        int antes = numeros.size();
        numeros.removeIf(numero -> numero % 2 == 0);
        Collections.sort(numeros, Collections.reverseOrder());
        System.out.println("Impares: " + numeros);
        System.out.println("Quitados: " + (antes - numeros.size()));
    }
}
'''),
        predict=dict(
            code=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        ArrayList<Integer> l = new ArrayList<>(List.of(10, 20, 30, 40));
        l.remove(1);
        l.remove(Integer.valueOf(40));
        l.add(1, 5);
        System.out.println(l);
    }
}
''',
            options=['[10, 5, 30]', '[10, 20, 5]', '[5, 10, 30]', '[10, 5, 20, 30]'],
            correct=0,
            why='`remove(1)` con un `int` borra la posición 1 (el 20), mientras que `remove(Integer.valueOf(40))` borra el valor 40. Después `add(1, 5)` inserta en la posición 1.'),
        sabotage=dict(
            code=r'''import java.util.ArrayList;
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
        Collections.sort(nums);
        System.out.println("Impares: " + nums);
        System.out.println("Quitados: " + nums.size());
    }
}
''',
            story='La lista quedó ordenada al revés de lo prometido y el contador de pares eliminados anunció cuántos impares sobrevivieron.',
            bugs=2),
        hints=[
            'Borrar mientras recorres hacia delante se salta elementos: usa `removeIf` o recorre de atrás hacia delante.',
            'Lee `n` y agrega cada número; guarda el tamaño inicial; elimina los pares; ordena de mayor a menor; imprime la lista y la diferencia de tamaños.',
            '`Collections.sort(nums, Collections.reverseOrder());`',
        ]),
    "5.1": dict(
        piece=dict(layer='Modelo de dominio', name='Entidad con comportamiento', why='Agrupa datos y operaciones en una clase para modelar un objeto del negocio.'),
        incident=dict(
            story='Soporte: después de escalar un rectángulo, el original también cambia de tamaño.',
            log='r1: 75.0\nr2: 75.0',
            code=r'''class Rectangulo {
    double ancho, alto;

    double area() { return ancho * alto; }

    Rectangulo escalar(double factor) {
        ancho *= factor;
        alto *= factor;
        return this;
    }
}

public class Main {
    public static void main(String[] args) {
        Rectangulo r1 = new Rectangulo();
        r1.ancho = 4;
        r1.alto = 3;
        Rectangulo r2 = r1.escalar(2.5);
        System.out.println("r1: " + r1.area());
        System.out.println("r2: " + r2.area());
    }
}
''',
            options=[
                'area() multiplica mal: debería sumar ancho y alto.',
                'Los double se pasan siempre por referencia, por eso cambian todos.',
                'escalar modifica this y lo devuelve, así que r1 y r2 son el mismo objeto. Debe crear un Rectangulo nuevo y dejar el original intacto.',
                'main debería llamar a escalar antes de imprimir r1 para que se actualice.',
            ],
            correct=2,
            why='Al devolver this no nace ningún objeto nuevo: r1 y r2 apuntan al mismo. Crea Rectangulo r = new Rectangulo(), llena sus lados escalados y devuélvelo.'),
        decide=dict(
            kind='edge',
            q='esCuadrado() compara ancho == alto con doubles y un rectángulo de lados 0.1 + 0.2 y 0.3 da false. ¿Qué haces?',
            options=[
                'Dejar ==, que Java redondea solo.',
                'Comparar con una tolerancia pequeña: Math.abs(ancho - alto) < 1e-9, y dejarlo documentado.',
                'Pasar ambos lados a int antes de comparar.',
                'Comparar con equals, que con doubles sí es exacto.',
            ],
            correct=1,
            why='0.1 + 0.2 vale 0.30000000000000004, así que == falla por un residuo diminuto. Si los lados fueran siempre enteros o centavos, == sería exacto y la tolerancia sobraría.'),
        refactor=dict(
            story='Los rectángulos calculan bien, pero cada método da un rodeo para devolver lo que ya tiene.',
            code=r'''class Rectangulo {
    double ancho;
    double alto;

    double area() {
        double r = ancho * alto;
        return r;
    }

    double perimetro() {
        double r = (ancho + alto) * 2;
        return r;
    }

    boolean esCuadrado() {
        if (ancho == alto) {
            return true;
        } else {
            return false;
        }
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
            smells=[
                'Se guarda el resultado en una variable solo para devolverla enseguida.',
                'esCuadrado usa if/else para devolver un boolean.',
            ],
            rules=[
                ('Sin else para devolver un boolean', '\\belse\\b', 0, 0),
                ('Sin variable temporal para devolver', 'double\\s+r\\s*=', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    static class Punto { int x; }

    public static void main(String[] args) {
        Punto a = new Punto();
        a.x = 1;
        Punto b = a;
        b.x = 5;
        Punto c = new Punto();
        c.x = 5;
        System.out.println(a.x + " " + (a == c) + " " + (a == b));
    }
}
''',
            options=['1 false true', '5 true true', '5 false false', '5 false true'],
            correct=3,
            why='`b` y `a` son la misma referencia, así que cambiar `b.x` cambia `a.x`. `c` es otro objeto: aunque tenga el mismo valor, `a == c` es falso.'),
        sabotage=dict(
            code=r'''class Rectangulo {
    double ancho;
    double alto;

    double area() {
        return ancho + alto;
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
        r.alto = alto;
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
            story='El arquitecto sumó en vez de multiplicar y al «escalar» solo estiró el ancho: las casas salen como corredores.',
            bugs=2),
        hints=[
            'Una clase puede devolver objetos de su propio tipo: `escalar` no cambia `this`, crea y devuelve un `Rectangulo` nuevo.',
            'Declara `ancho` y `alto`; `area` y `perimetro` devuelven `double`; `esCuadrado` compara los lados; `escalar` crea otro rectángulo con los lados multiplicados por el factor y lo devuelve.',
            '`Rectangulo r = new Rectangulo();` dentro del método y, al final, `return r;`.',
        ]),
    "5.2": dict(
        piece=dict(layer='Modelo de dominio', name='Cuenta protegida', why='Esconde el saldo y solo deja cambiarlo por métodos que validan cada movimiento.'),
        incident=dict(
            story='Soporte: una transferencia rechazada igual le regaló 500 dólares al destinatario.',
            log='false\n100.0 / 520.0',
            code=r'''class Cuenta {
    private double saldo;

    Cuenta(double saldo) { this.saldo = saldo; }

    boolean retirar(double m) {
        if (m <= 0 || m > saldo) return false;
        saldo -= m;
        return true;
    }

    void depositar(double m) { saldo += m; }

    boolean transferir(Cuenta destino, double m) {
        destino.depositar(m);
        return retirar(m);
    }

    double getSaldo() { return saldo; }
}

public class Main {
    public static void main(String[] args) {
        Cuenta a = new Cuenta(100), b = new Cuenta(20);
        System.out.println(a.transferir(b, 500));
        System.out.println(a.getSaldo() + " / " + b.getSaldo());
    }
}
''',
            options=[
                'transferir deposita en el destino antes de comprobar que el retiro sea posible; si retirar falla, el dinero ya se creó. Retira primero y deposita solo si salió bien.',
                'retirar debería lanzar una excepción en lugar de devolver false.',
                'El saldo es private y por eso las cuentas no se enteran de la transferencia.',
                'double no puede guardar 520 sin perder decimales.',
            ],
            correct=0,
            why='El orden importa: la operación que puede fallar va primero y la que no falla, después. Con if (!retirar(m)) return false; destino.depositar(m); nadie recibe dinero que no salió de ningún lado.'),
        decide=dict(
            kind='tradeoff',
            q='retirar con saldo insuficiente: ¿devuelves false o lanzas una excepción?',
            options=[
                'Excepción siempre: así nadie puede ignorar un error.',
                'Imprimir un mensaje dentro de retirar y que el método sea void.',
                'Devolver el saldo restante y que 0 signifique error.',
                'Devolver false mientras el rechazo sea un resultado normal del negocio; la excepción se reserva para lo que no debería ocurrir.',
            ],
            correct=3,
            why='Un cajero rechaza retiros a diario, no es una emergencia, y un boolean obliga a revisar el resultado. Si olvidar la comprobación costara dinero de verdad, cambiaría a una excepción imposible de ignorar.'),
        refactor=dict(
            story='La cuenta protege bien el saldo, pero cada método está envuelto en ifs y elses anidados.',
            code=r'''class CuentaBancaria {
    private final String titular;
    private double saldo;

    CuentaBancaria(String titular, double saldoInicial) {
        this.titular = titular;
        if (saldoInicial < 0) {
            this.saldo = 0;
        } else {
            this.saldo = saldoInicial;
        }
    }

    boolean depositar(double monto) {
        if (monto > 0) {
            saldo = saldo + monto;
            return true;
        } else {
            return false;
        }
    }

    boolean retirar(double monto) {
        if (monto > 0) {
            if (monto <= saldo) {
                saldo = saldo - monto;
                return true;
            } else {
                return false;
            }
        } else {
            return false;
        }
    }

    boolean transferir(CuentaBancaria destino, double monto) {
        if (destino != null) {
            if (retirar(monto)) {
                destino.depositar(monto);
                return true;
            } else {
                return false;
            }
        } else {
            return false;
        }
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
            smells=[
                'Los ifs se anidan hasta tres niveles con else en cada uno.',
                'Las validaciones se podrían escribir como guardas al principio.',
                'Se escribe saldo = saldo + monto en vez del operador compuesto.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Sin if anidado dentro de otro if', '\\bif\\b[^\\n]*\\{\\s*if\\b', 0, 0),
                ('Usa += y -= para el saldo', 'saldo\\s*=\\s*saldo\\s*[+-]', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    static class Caja {
        int valor = 10;
        Caja() { valor += 5; }
        Caja(int extra) { this(); valor += extra; }
    }

    public static void main(String[] args) {
        System.out.println(new Caja().valor);
        System.out.println(new Caja(3).valor);
    }
}
''',
            options=['10\n13', '15\n3', '15\n15', '15\n18'],
            correct=3,
            why='El campo arranca en 10 y el constructor sin parámetros suma 5. `this()` llama a ese constructor primero (15) y después se suman los 3 extra: 18.'),
        sabotage=dict(
            code=r'''class CuentaBancaria {
    private final String titular;
    private double saldo;

    CuentaBancaria(String titular, double saldoInicial) {
        this.titular = titular;
        this.saldo = saldoInicial;
    }

    boolean depositar(double monto) {
        if (monto <= 0) return false;
        saldo += monto;
        return true;
    }

    boolean retirar(double monto) {
        if (monto <= 0 || monto >= saldo) return false;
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
            story='El banco no deja vaciar la cuenta (¡el último centavo es sagrado!) y regala deudas como saldo inicial.',
            bugs=2),
        hints=[
            'Cada operación debe comprobar antes de modificar el saldo; `transferir` puede reutilizar `retirar` y `depositar`.',
            'Constructor: si el saldo inicial es negativo usa 0. `depositar` y `retirar` validan montos. `transferir`: si el destino es `null` o `retirar` falla, devuelve `false` sin tocar nada; si no, deposita en el destino.',
            '`if (destino == null || !retirar(monto)) return false;`',
        ]),
    "6.1": dict(
        piece=dict(layer='Modelo de dominio', name='Jerarquía de figuras', why='Deja que tipos distintos respondan al mismo mensaje cada uno a su manera.'),
        incident=dict(
            story='Soporte: el reporte de áreas suma 6.0 cuando debería sumar 15.0.',
            log='Total: 6.0',
            code=r'''class Figura {
    double area() { return 0; }
}

class Cuadrado extends Figura {
    private final double lado;
    Cuadrado(double lado) { this.lado = lado; }
    double Area() { return lado * lado; }
}

class Triangulo extends Figura {
    private final double base, altura;
    Triangulo(double base, double altura) { this.base = base; this.altura = altura; }
    @Override
    double area() { return base * altura / 2; }
}

public class Main {
    public static void main(String[] args) {
        Figura[] fs = { new Cuadrado(3), new Triangulo(4, 3) };
        double total = 0;
        for (Figura f : fs) total += f.area();
        System.out.println("Total: " + total);
    }
}
''',
            options=[
                'Cuadrado no hereda de Figura, por eso su área sale 0.',
                'Cuadrado define Area() con mayúscula: es otro método y no sobrescribe area(), así que se usa el de Figura, que devuelve 0. Un @Override lo habría delatado al compilar.',
                'El area() de Figura debería ser static para que funcione el polimorfismo.',
                'Los arreglos de Figura no admiten subclases distintas.',
            ],
            correct=1,
            why='Java distingue mayúsculas: Area y area son métodos distintos. Escribe double area() con @Override y el compilador te avisa si no coincide con el de la superclase.'),
        decide=dict(
            kind='tradeoff',
            q='Figura.area() devuelve 0 por defecto. ¿Dejarlo así o hacer Figura abstracta?',
            options=[
                'Hacerla abstracta: una figura genérica no tiene área, y el compilador obliga a cada subclase a definirla en vez de dejar pasar un 0 silencioso.',
                'Dejarlo con 0: abstract solo complica el código.',
                'Dejarlo con 0 para poder hacer new Figura() en pruebas.',
                'Quitar area() de Figura y usar instanceof en Main.',
            ],
            correct=0,
            why='Con abstract, olvidar sobrescribir area() es un error de compilación y no un cero en el reporte. Si ya hubiera código que instancia Figura directamente, romperlo costaría más que el riesgo.'),
        refactor=dict(
            story='Las figuras calculan bien, pero sus datos son públicos y los bucles hacen todo a mano.',
            code=r'''class Figura {
    double area() { return 0; }
    String nombre() { return "Figura"; }
}

class Circulo extends Figura {
    double radio;
    Circulo(double radio) { this.radio = radio; }
    @Override
    double area() { return Math.PI * radio * radio; }
    @Override
    String nombre() { return "Circulo"; }
}

class Cuadrado extends Figura {
    double lado;
    Cuadrado(double lado) { this.lado = lado; }
    @Override
    double area() { return lado * lado; }
    @Override
    String nombre() { return "Cuadrado"; }
}

class Triangulo extends Figura {
    double base;
    double altura;
    Triangulo(double base, double altura) { this.base = base; this.altura = altura; }
    @Override
    double area() { return base * altura / 2; }
    @Override
    String nombre() { return "Triangulo"; }
}

public class Main {
    static double sumarAreas(Figura[] fs) {
        double total = 0;
        for (int i = 0; i < fs.length; i++) {
            total = total + fs[i].area();
        }
        return total;
    }

    static Figura mayor(Figura[] fs) {
        if (fs.length == 0) {
            return null;
        }
        Figura m = fs[0];
        for (int i = 1; i < fs.length; i++) {
            if (fs[i].area() > m.area()) {
                m = fs[i];
            }
        }
        return m;
    }

    public static void main(String[] args) {
        Figura[] figuras = { new Circulo(1), new Cuadrado(3), new Triangulo(4, 3) };
        System.out.println(String.format("Área total: %.2f", sumarAreas(figuras)));
        System.out.println("La mayor es: " + mayor(figuras).nombre());
    }
}
''',
            smells=[
                'Los atributos de las figuras son accesibles desde cualquier lugar y pueden cambiar.',
                'Se recorren arreglos con índice cuando no hace falta.',
                'Se escribe total = total + ... en lugar de +=.',
            ],
            rules=[
                ('Atributos private final', 'private\\s+final', 3, 9),
                ('Recorre con for-each', 'for\\s*\\(\\s*\\w+\\s+\\w+\\s*:', 2, 9),
                ('Sin total = total +', 'total\\s*=\\s*total', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    static class A {
        String hola() { return "A"; }
        String dos() { return hola() + hola(); }
    }
    static class B extends A {
        String hola() { return "B"; }
    }

    public static void main(String[] args) {
        A x = new B();
        System.out.println(x.hola());
        System.out.println(x.dos());
        System.out.println(new A().dos());
    }
}
''',
            options=['A\nAA\nAA', 'B\nAA\nAA', 'B\nBB\nBB', 'B\nBB\nAA'],
            correct=3,
            why='Java elige el método según el objeto real, no según el tipo de la variable. Aunque `dos()` esté en `A`, llama a `hola()` del objeto `B`; el `new A()` usa el suyo.'),
        sabotage=dict(
            code=r'''class Figura {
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
    double area() { return base * altura; }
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
            if (mejor == null || f.area() >= mejor.area()) {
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
            story='El triángulo se creyó rectángulo y el último de los empatados siempre se llevó la medalla.',
            bugs=2),
        hints=[
            'Todas las figuras comparten `area()` y `nombre()`, pero cada subclase las sobrescribe. Un arreglo de `Figura` puede mezclar subclases y Java llama a la versión correcta.',
            'Crea `Figura` y tres subclases con `extends` y `@Override`. `sumarAreas` acumula en un bucle. `mayor` guarda la mejor hasta ahora (empieza en `null`) y solo la reemplaza si otra es estrictamente mayor.',
            '`if (mejor == null || f.area() > mejor.area()) mejor = f;`',
        ]),
    "6.2": dict(
        piece=dict(layer='Servicio/API', name='Contrato Pagable', why='Define qué debe saber hacer cualquier cosa pagable, sin importar cómo lo haga.'),
        incident=dict(
            story='Soporte: el módulo de pagos ni siquiera compila después de crear la clase Empleado.',
            log='Main.java:8: error: monto() in Empleado cannot implement monto() in Pagable\n    double monto() { return salario; }\n           ^\n  attempting to assign weaker access privileges; was public\n1 error',
            code=r'''interface Pagable {
    double monto();
}

class Empleado implements Pagable {
    private final double salario;
    Empleado(double salario) { this.salario = salario; }
    double monto() { return salario; }
}

public class Main {
    public static void main(String[] args) {
        Pagable p = new Empleado(1200);
        System.out.println(p.monto());
    }
}
''',
            options=[
                'La interfaz debería declarar monto() como static para poder implementarse.',
                'Falta un constructor sin parámetros en Empleado, que toda interfaz exige.',
                'Empleado debe usar extends en lugar de implements, porque Pagable tiene un método.',
                'Los métodos de una interfaz son public de forma implícita y al implementarlos con acceso de paquete se reduce la visibilidad: hay que declarar public double monto().',
            ],
            correct=3,
            why='Una implementación no puede ser menos visible que lo que promete la interfaz. Agrega public a monto() en cada clase que implemente Pagable.'),
        decide=dict(
            kind='edge',
            q='mayorPago(ps) recibe un arreglo vacío. ¿Qué devuelve?',
            options=[
                'new Empleado(0) de relleno, para no devolver null.',
                'null, y esperar que quien llama no lo use sin revisar.',
                'Un Optional<Pagable>: el propio tipo obliga a quien llama a decidir qué hacer cuando no hay ningún elemento.',
                'Lanza ArithmeticException, que es la excepción de los números.',
            ],
            correct=2,
            why='Un null explota lejos de donde nació (en p.recibo()) y un pago de relleno inventa datos. Optional pide más ceremonia, así que en un método privado de uso interno, un null documentado puede bastar.'),
        refactor=dict(
            story='Los pagos suman bien, pero cada clase reescribe el mismo recibo palabra por palabra.',
            code=r'''interface Pagable {
    double monto();
    String recibo();
}

class Empleado implements Pagable {
    private final double salario;
    Empleado(double salario) { this.salario = salario; }
    @Override
    public double monto() { return salario; }
    @Override
    public String recibo() { return "Pagar: " + monto(); }
}

class Factura implements Pagable {
    private final double base;
    Factura(double base) { this.base = base; }
    @Override
    public double monto() { return base * 1.15; }
    @Override
    public String recibo() { return "Pagar: " + monto(); }
}

class Contratista implements Pagable {
    private final double horas;
    private final double tarifa;
    Contratista(double horas, double tarifa) { this.horas = horas; this.tarifa = tarifa; }
    @Override
    public double monto() { return horas * tarifa; }
    @Override
    public String recibo() { return "Pagar: " + monto(); }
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
            smells=[
                'El texto del recibo está copiado idéntico en tres clases.',
                'La interfaz no aprovecha un método por defecto.',
            ],
            rules=[
                ('recibo se define una sola vez', 'String\\s+recibo\\s*\\(', 1, 1),
                ('La interfaz usa un método default', '\\bdefault\\b', 1, 9),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    interface Saludo { default String di() { return "hola"; } }
    static class P implements Saludo { }
    static class Q implements Saludo {
        public String di() { return "ey " + Saludo.super.di(); }
    }

    public static void main(String[] args) {
        System.out.println(new P().di());
        Saludo s = new Q();
        System.out.println(s.di());
    }
}
''',
            options=['hola\nhola', 'hola\nej hola', 'ey hola\ney hola', 'hola\ney hola'],
            correct=3,
            why='`P` hereda el método `default` de la interfaz. `Q` lo sobrescribe y aun así puede llamar al original con `Saludo.super.di()`.'),
        sabotage=dict(
            code=r'''interface Pagable {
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
    public double monto() { return base; }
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
            if (mejor == null || p.monto() >= mejor.monto()) mejor = p;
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
            story='La factura olvidó el IVA (Hacienda ya viene en camino) y en cada empate gana el último de la fila.',
            bugs=2),
        hints=[
            'Una interfaz fija qué métodos tendrán las clases y `default` permite dar uno ya hecho que usa a los demás.',
            'Interfaz con `monto()` y `recibo()` por defecto; tres clases con `implements Pagable`, cada una con su fórmula; `total` y `mayorPago` recorren un `Pagable[]` sin saber qué clase es cada uno.',
            '`default String recibo() { return "Pagar: " + monto(); }`',
        ]),
    "7.1": dict(
        piece=dict(layer='Colecciones y datos', name='Índice por clave', why='Busca y cuenta datos por clave en tiempo casi constante con mapas y conjuntos.'),
        incident=dict(
            story='Soporte: el censo de letras se cae con NullPointerException apenas recibe un texto.',
            log='Exception in thread "main" java.lang.NullPointerException: Cannot invoke "java.lang.Integer.intValue()" because the return value of "java.util.Map.get(Object)" is null\n\tat Main.main(Main.java:11)',
            code=r'''import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String texto = sc.nextLine();
        Map<Character, Integer> conteo = new HashMap<>();
        for (char c : texto.toCharArray()) {
            conteo.put(c, conteo.get(c) + 1);
        }
        System.out.println(conteo);
    }
}
''',
            options=[
                'HashMap no admite claves de tipo char; solo String.',
                'El texto llega vacío y toCharArray lanza NullPointerException.',
                'get(c) devuelve null cuando la clave aún no existe, y sumarle 1 intenta desempaquetar un null. Usa getOrDefault(c, 0) + 1 o merge.',
                'El mapa necesita ordenarse con TreeMap antes del primer put.',
            ],
            correct=2,
            why='La primera vez que aparece una letra no hay valor guardado, así que get devuelve null y el desempaquetado a int explota. getOrDefault(c, 0) + 1 resuelve el arranque.'),
        decide=dict(
            kind='tradeoff',
            q='Para el censo de letras: ¿HashMap o TreeMap?',
            options=[
                'HashMap, porque al recorrerlo siempre sale en orden alfabético.',
                'HashSet, que ya cuenta las repeticiones.',
                'Dos arreglos paralelos, uno de letras y otro de contadores.',
                'TreeMap: ya entrega las claves ordenadas y con pocas letras distintas su costo logarítmico no se nota.',
            ],
            correct=3,
            why='El enunciado pide orden alfabético y TreeMap lo da sin código extra. Con millones de claves y sin necesidad de orden, HashMap (más rápido) ganaría y ordenarías solo al final.'),
        refactor=dict(
            story='El censo cuenta bien, pero reinventa a mano lo que el mapa ya sabe hacer.',
            code=r'''import java.util.Scanner;
import java.util.TreeMap;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String t = "";
        if (sc.hasNextLine()) {
            t = sc.nextLine();
        }
        t = t.toLowerCase();
        TreeMap<Character, Integer> m = new TreeMap<>();
        for (int i = 0; i < t.length(); i++) {
            char c = t.charAt(i);
            if (c != ' ') {
                if (m.containsKey(c)) {
                    m.put(c, m.get(c) + 1);
                } else {
                    m.put(c, 1);
                }
            }
        }
        char mejor = ' ';
        int veces = 0;
        for (char k : m.keySet()) {
            System.out.println(k + ": " + m.get(k));
            if (m.get(k) > veces) {
                veces = m.get(k);
                mejor = k;
            }
        }
        System.out.println("Distintas: " + m.size());
        if (m.size() == 0) {
            System.out.println("Más frecuente: ninguna");
        } else {
            System.out.println("Más frecuente: " + mejor + " (" + veces + ")");
        }
    }
}
''',
            smells=[
                'Se pregunta containsKey antes de cada put en lugar de usar getOrDefault o merge.',
                'El mapa se llama m, una letra sin significado.',
            ],
            rules=[
                ('Sin containsKey', 'containsKey', 0, 0),
                ('Sin la variable m', '\\bm\\b', 0, 0),
                ('Usa getOrDefault o merge', 'getOrDefault|\\.merge\\(', 1, 9),
            ],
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
'''),
        predict=dict(
            code=r'''import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> m = new HashMap<>();
        m.put("a", 1); m.put("b", 2); m.put("a", 3);
        System.out.println(m.size());
        System.out.println(m.get("a"));
        System.out.println(m.get("z"));
        Set<Integer> s = new HashSet<>(List.of(1, 2, 3));
        System.out.println(s.add(2));
    }
}
''',
            options=['3\n3\n0\ntrue', '2\n3\nnull\nfalse', '2\n1\nnull\ntrue', '2\n3\n0\nfalse'],
            correct=1,
            why='Repetir una clave sobrescribe su valor: quedan 2 entradas y `a` vale 3. Una clave inexistente da `null`, no 0, y `add` de un elemento repetido devuelve `false`.'),
        sabotage=dict(
            code=r'''import java.util.Map;
import java.util.Scanner;
import java.util.TreeMap;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String texto = sc.hasNextLine() ? sc.nextLine() : "";
        TreeMap<Character, Integer> conteo = new TreeMap<>();
        for (char c : texto.toCharArray()) {
            if (c == ' ') continue;
            conteo.put(c, conteo.getOrDefault(c, 0) + 1);
        }

        char mejor = ' ';
        int veces = 0;
        for (Map.Entry<Character, Integer> e : conteo.entrySet()) {
            System.out.println(e.getKey() + ": " + e.getValue());
            if (e.getValue() >= veces) {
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
            story='El censo cuenta «A» y «a» como especies distintas y, en los empates, siempre corona al último de la fila.',
            bugs=2),
        hints=[
            'Un `TreeMap<Character, Integer>` cuenta y ordena a la vez: cada carácter es una clave y su valor aumenta con cada aparición.',
            'Lee la línea (puede estar vacía), pasa a minúsculas, salta los espacios, cuenta con `getOrDefault`, imprime el mapa y su tamaño, y busca el mayor conteo con `>` (así gana el primero).',
            '`conteo.put(c, conteo.getOrDefault(c, 0) + 1);`',
        ]),
    "7.2": dict(
        piece=dict(layer='Manejo de errores', name='Red de seguridad', why='Convierte cada falla esperada en un mensaje útil para el cliente, sin tumbar el proceso.'),
        incident=dict(
            story='Soporte: el sumador de datos del cliente se cierra con un error en rojo cuando una celda trae una letra.',
            log='21\nException in thread "main" java.lang.NumberFormatException: For input string: "x"\n\tat java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)\n\tat java.base/java.lang.Integer.parseInt(Integer.java:662)\n\tat java.base/java.lang.Integer.parseInt(Integer.java:778)\n\tat Main.sumaSegura(Main.java:5)\n\tat Main.main(Main.java:12)',
            code=r'''public class Main {
    static int sumaSegura(String[] datos) {
        int total = 0;
        for (String d : datos) {
            total += Integer.parseInt(d.trim());
        }
        return total;
    }

    public static void main(String[] args) {
        System.out.println(sumaSegura(new String[]{"4", "10", " 7 "}));
        System.out.println(sumaSegura(new String[]{"4", "x", "10"}));
    }
}
''',
            options=[
                'parseInt debería ser parseDouble, porque los números con letras son decimales.',
                'El arreglo de datos tiene un elemento de más y basta con quitar el "x".',
                'trim() está mal puesto: quita los espacios y deja una x suelta.',
                'Nadie atrapa el NumberFormatException dentro del bucle: un solo dato inválido tumba toda la suma en vez de saltarse.',
            ],
            correct=3,
            why='parseInt lanza NumberFormatException con el texto "x" y, al no haber try/catch, la excepción sube hasta main y mata el programa. Envuelve la conversión dentro del for con try y catch (NumberFormatException) y sigue con el siguiente dato.'),
        decide=dict(
            kind='tradeoff',
            q='validarEdad recibe 200. ¿Cómo avisas del problema?',
            options=[
                'Lanzar IllegalArgumentException con un mensaje claro: el llamador no puede ignorar el error por descuido.',
                'Devolver false y esperar que quien llama se acuerde de revisar el resultado.',
                'Imprimir un mensaje con println y seguir como si nada.',
                'Devolver una edad corregida de 150 para que el programa continúe.',
            ],
            correct=0,
            why='Una excepción interrumpe el flujo y obliga a decidir qué hacer; un false se olvida con facilidad y un println desaparece en los registros. Devolver un código sería razonable en un bucle que procesa miles de filas y debe seguir adelante: ahí cuentas los inválidos y los reportas al final.'),
        refactor=dict(
            story='Los errores se manejan, pero el código atrapa todo con una red tan grande que también caza los bugs.',
            code=r'''public class Main {
    static int dividir(int a, int b) {
        int r;
        try {
            r = a / b;
        } catch (Exception e) {
            r = -1;
        }
        return r;
    }

    static int sumaSegura(String[] datos) {
        int s = 0;
        for (int i = 0; i < datos.length; i++) {
            try {
                s = s + Integer.parseInt(datos[i].trim());
            } catch (Exception e) {
            }
        }
        return s;
    }

    static void validarEdad(int edad) {
        if (edad >= 0) {
            if (edad <= 150) {
                return;
            } else {
                throw new IllegalArgumentException("Edad fuera de rango: " + edad);
            }
        } else {
            throw new IllegalArgumentException("Edad fuera de rango: " + edad);
        }
    }

    public static void main(String[] args) {
        System.out.println(dividir(10, 2));
        System.out.println(sumaSegura(new String[]{"4", "x", "10"}));
    }
}
''',
            smells=[
                'Un catch (Exception) atrapa hasta fallas que no esperabas.',
                'El mismo mensaje de error está escrito dos veces.',
                'Los if anidados esconden una sola condición: estar dentro de un rango.',
                'Hay un catch vacío y nombres de una letra.',
            ],
            rules=[
                ('Sin catch (Exception)', r'catch\s*\(\s*Exception', 0, 0),
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin variables r ni s', r'\b[rs]\b', 0, 0),
                ('El mensaje aparece una sola vez', r'Edad fuera de rango', 1, 1),
            ],
            solution=r'''public class Main {
    static final int EDAD_MAXIMA = 150;

    static int dividir(int a, int b) {
        try {
            return a / b;
        } catch (ArithmeticException e) {
            return -1;
        }
    }

    static int sumaSegura(String[] datos) {
        int total = 0;
        for (String dato : datos) {
            try {
                total += Integer.parseInt(dato.trim());
            } catch (NumberFormatException e) {
                // dato inválido: se salta
            }
        }
        return total;
    }

    static void validarEdad(int edad) {
        if (edad < 0 || edad > EDAD_MAXIMA) {
            throw new IllegalArgumentException("Edad fuera de rango: " + edad);
        }
    }

    public static void main(String[] args) {
        System.out.println(dividir(10, 2));
        System.out.println(sumaSegura(new String[]{"4", "x", "10"}));
    }
}
'''),
        predict=dict(
            code=r'''public class Main {
    static int f() {
        try {
            throw new RuntimeException("x");
        } catch (RuntimeException e) {
            System.out.println("catch");
            return 1;
        } finally {
            System.out.println("finally");
        }
    }

    public static void main(String[] args) {
        System.out.println(f());
    }
}
''',
            options=['catch\n1\nfinally', 'catch\nfinally\n1', 'finally\ncatch\n1', 'catch\n1'],
            correct=1,
            why='`finally` corre siempre, incluso cuando el `catch` ya decidió el `return`. El valor se calcula, `finally` imprime, y solo entonces el método retorna y `main` imprime 1.'),
        sabotage=dict(
            code=r'''public class Main {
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
                total += Integer.parseInt(d);
            } catch (NumberFormatException e) {
                // dato inválido: se salta
            }
        }
        return total;
    }

    static void validarEdad(int edad) {
        if (edad < 0 || edad >= 150) {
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
            story='El taller no sabe quitar espacios (« 7 » le parece basura) y declaró a los de 150 años demasiado viejos para existir.',
            bugs=2),
        hints=[
            'Cada método falla de forma distinta: `dividir` con `ArithmeticException`, el texto con `NumberFormatException` y la edad con una excepción lanzada por ti.',
            '`sumaSegura`: pon el `try/catch` **dentro** del bucle para que un dato malo no detenga a los demás. `validarEdad`: un `if` con el rango y `throw new IllegalArgumentException(...)`.',
            '`catch (NumberFormatException e) { }` dentro del `for`, y `d.trim()` antes de convertir.',
        ]),
    "8.1": dict(
        piece=dict(layer='Lógica de negocio', name='Reportes con streams', why='Convierte listas en estadísticas con una cadena de pasos declarativa.'),
        incident=dict(
            story='Soporte: con notas negativas, "Mayor impar" dice ninguno aunque la lista solo tiene impares.',
            log='Mayor impar: ninguno',
            code=r'''import java.util.ArrayList;
import java.util.List;
import java.util.OptionalInt;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        List<Integer> nums = new ArrayList<>();
        for (int i = 0; i < n; i++) nums.add(sc.nextInt());
        OptionalInt impar = nums.stream().filter(x -> x % 2 == 1).mapToInt(x -> x).max();
        System.out.println("Mayor impar: " + (impar.isPresent() ? impar.getAsInt() : "ninguno"));
    }
}
''',
            options=[
                'En Java el resto conserva el signo del dividendo: -3 % 2 vale -1 y no 1, así que x % 2 == 1 descarta a los impares negativos. Usa x % 2 != 0.',
                'filter solo deja pasar números positivos por diseño.',
                'mapToInt convierte los negativos en cero antes de llamar a max().',
                'max() de un OptionalInt ignora los valores menores que cero.',
            ],
            correct=0,
            why='Para los negativos el resto sale con signo, y la prueba contra 1 los deja fuera. Preguntar por x % 2 != 0 funciona con cualquier signo.'),
        decide=dict(
            kind='edge',
            q='average() sobre una lista de pares vacía devuelve un OptionalDouble vacío. ¿Qué haces?',
            options=[
                'Llamar getAsDouble() directo: si no hay pares ya fallará con un mensaje claro.',
                'Usar orElse(0.0) solo si 0.0 sirve como "sin datos"; si pudiera confundirse con un promedio real, deja pasar el OptionalDouble.',
                'Dividir la suma entre la cantidad a mano y tragarse el NaN.',
                'Rellenar la lista con un 0 para que nunca esté vacía.',
            ],
            correct=1,
            why='El valor por defecto es una decisión de negocio, no de Java. En un reporte donde 0.0 es un promedio posible, mostrarlo como dato real engañaría; ahí conviene devolver el Optional o un texto como "sin datos".'),
        refactor=dict(
            story='Las estadísticas salen bien, pero hay listas intermedias y bucles donde un stream basta.',
            code=r'''import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Scanner;
import java.util.stream.Collectors;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        List<Integer> nums = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            nums.add(sc.nextInt());
        }
        List<Integer> pares = nums.stream().filter(x -> x % 2 == 0).collect(Collectors.toList());
        List<Integer> impares = nums.stream().filter(x -> x % 2 != 0).collect(Collectors.toList());
        int s = 0;
        for (int p : pares) {
            s = s + p * p;
        }
        String mi = "ninguno";
        if (impares.size() > 0) {
            mi = String.valueOf(Collections.max(impares));
        }
        double pr = 0.0;
        if (pares.size() > 0) {
            int t = 0;
            for (int p : pares) {
                t = t + p;
            }
            pr = (double) t / pares.size();
        }
        System.out.println("Suma de cuadrados de pares: " + s);
        System.out.println("Mayor impar: " + mi);
        System.out.println("Promedio de pares: " + pr);
    }
}
''',
            smells=[
                'Se arman listas intermedias y se recorren con bucles para sumar y promediar.',
                'Las variables s, mi, pr y t no dicen qué guardan.',
            ],
            rules=[
                ('Sin bucles extra: solo el for de leer', '\\bfor\\s*\\(', 0, 1),
                ('Suma con mapToInt y sum', '\\.sum\\(\\)', 1, 9),
                ('Sin variables cortas', '\\b(s|t|mi|pr)\\b', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    public static void main(String[] args) {
        var s = java.util.stream.Stream.of(1, 2, 3, 4)
            .filter(n -> { System.out.println("f" + n); return n % 2 == 0; })
            .map(n -> n * 10);
        System.out.println("antes");
        System.out.println(s.findFirst().get());
    }
}
''',
            options=['f1\nf2\nf3\nf4\nantes\n20', 'antes\nf1\nf2\n20', 'antes\nf1\nf2\nf3\nf4\n20', 'f1\nf2\nantes\n20'],
            correct=1,
            why='Los streams son perezosos: nada corre hasta la operación terminal `findFirst()`. Y como esa se conforma con el primer par, se detiene tras evaluar 1 y 2.'),
        sabotage=dict(
            code=r'''import java.util.ArrayList;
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
                .mapToInt(x -> x)
                .sum();
        OptionalInt impar = nums.stream()
                .filter(x -> x % 2 == 1)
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
            story='El stream sumó los pares sin elevarlos al cuadrado y piensa que los impares negativos no cuentan como impares.',
            bugs=2),
        hints=[
            'Un stream se construye con `lista.stream()`, se transforma con operaciones intermedias (`filter`, `mapToInt`) y se cierra con una terminal (`sum`, `max`, `average`).',
            'Tres streams sobre la misma lista: pares al cuadrado con `sum()`; impares con `max()` (devuelve un `OptionalInt`, puede estar vacío); pares con `average()` y `orElse(0.0)`.',
            '`.filter(x -> x % 2 != 0)` sirve también para impares negativos (`-3 % 2` da `-1`).',
        ]),
    "8.2": dict(
        piece=dict(layer='Modelo de dominio', name='Records y estados', why='Modela datos inmutables y estados fijos que no admiten valores inválidos.'),
        incident=dict(
            story='Soporte: el sistema de notas se cae al cargar a Marta, que sacó 85 en su examen.',
            log='Exception in thread "main" java.lang.IllegalArgumentException: Nota fuera de rango: 85.0\n\tat Estudiante.<init>(Main.java:6)\n\tat Main.main(Main.java:14)',
            code=r'''enum Estado { EXCELENTE, APROBADO, REPROBADO }

record Estudiante(String nombre, double nota) {
    Estudiante {
        if (nota < 0 || nota > 10) {
            throw new IllegalArgumentException("Nota fuera de rango: " + nota);
        }
    }
}

public class Main {
    public static void main(String[] args) {
        double examenSobre100 = 85;
        Estudiante e = new Estudiante("Marta", examenSobre100);
        System.out.println(e);
    }
}
''',
            options=[
                'El constructor compacto del record está mal escrito: no debería lanzar excepciones.',
                'El dato llega en otra escala: la nota viene sobre 100 y el record valida de 0 a 10. Convierte la escala al leer (por ejemplo dividiendo entre 10).',
                'Los record no admiten parámetros double; hay que usar float.',
                'IllegalArgumentException aparece porque falta importarla.',
            ],
            correct=1,
            why='El record hizo su trabajo y rechazó un valor imposible; el error está en el punto de entrada, que mezcla escalas. Convierte 85 sobre 100 a 8.5 antes de crear el Estudiante.'),
        decide=dict(
            kind='tradeoff',
            q='¿Dónde validas que la nota esté entre 0 y 10: en el constructor compacto del record o en evaluar?',
            options=[
                'En el constructor compacto: un Estudiante con nota inválida nunca llega a existir y no repites la validación en cada método.',
                'En evaluar: es el único lugar donde la nota importa.',
                'En main antes de cada new, para que el record quede limpio.',
                'En ningún sitio: confiar en quien llama ahorra código.',
            ],
            correct=0,
            why='Validar al nacer garantiza la regla en todo el programa. Si el objeto pudiera estar a medio llenar (un formulario en construcción), validar al usarlo sería más razonable.'),
        refactor=dict(
            story='Los estados se calculan bien, pero evaluar guarda el resultado en una variable dentro de ifs anidados.',
            code=r'''enum Estado { EXCELENTE, APROBADO, REPROBADO }

record Estudiante(String nombre, double nota) {
    Estudiante {
        if (nota < 0 || nota > 10) {
            throw new IllegalArgumentException("Nota fuera de rango: " + nota);
        }
    }
}

public class Main {
    static Estado evaluar(Estudiante e) {
        Estado r;
        if (e.nota() >= 9) {
            r = Estado.EXCELENTE;
        } else {
            if (e.nota() >= 7) {
                r = Estado.APROBADO;
            } else {
                r = Estado.REPROBADO;
            }
        }
        return r;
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
            smells=[
                'Se usa una variable temporal que se asigna en cada rama y se devuelve al final.',
                'Los if anidados con else podrían ser retornos tempranos.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Sin variable temporal de Estado', '\\bEstado\\s+r\\b', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    record P(int x, int y) {}
    enum D { N, S }

    public static void main(String[] args) {
        P a = new P(1, 2);
        P b = new P(1, 2);
        System.out.println(a == b);
        System.out.println(a.equals(b));
        System.out.println(a);
        System.out.println(D.S.ordinal());
    }
}
''',
            options=['false\ntrue\nP[x=1, y=2]\n1', 'true\ntrue\nP[x=1, y=2]\n1', 'false\nfalse\nP@1b6d3586\n1', 'false\ntrue\nP[x=1, y=2]\n0'],
            correct=0,
            why='Un `record` genera `equals` y `toString` por valor, pero `==` sigue comparando referencias. En el enum, las posiciones empiezan en 0, así que `S` es 1.'),
        sabotage=dict(
            code=r'''enum Estado { EXCELENTE, APROBADO, REPROBADO }

record Estudiante(String nombre, double nota) {
    Estudiante {
        if (nota < 0 || nota >= 10) {
            throw new IllegalArgumentException("Nota fuera de rango: " + nota);
        }
    }
}

public class Main {
    static Estado evaluar(Estudiante e) {
        if (e.nota() >= 9) return Estado.EXCELENTE;
        if (e.nota() > 7) return Estado.APROBADO;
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
            story='El profesor reprobó a quien sacó justo 7 y expulsó a quien sacó un 10 perfecto: nadie entiende sus reglas.',
            bugs=2),
        hints=[
            'El constructor compacto de un record (sin paréntesis) se ejecuta antes de guardar los campos y es el lugar para validar.',
            'Declara el enum con tres valores, el record con validación y `evaluar` con `if` de mayor a menor nota (9 y 7).',
            'Dentro del constructor compacto: `if (nota < 0 || nota > 10) throw new IllegalArgumentException("Nota fuera de rango: " + nota);`',
        ]),
    "8.3": dict(
        piece=dict(layer='Servicio/API', name='Gestor de tareas', why='Une entrada, reglas y datos en un menú que atiende peticiones hasta que el usuario sale.'),
        incident=dict(
            story='Soporte: el gestor de tareas se cae cuando alguien pide eliminar la tarea 3 y solo hay una.',
            log='Exception in thread "main" java.lang.IndexOutOfBoundsException: Index 2 out of bounds for length 1\n\tat java.base/jdk.internal.util.Preconditions.outOfBounds(Preconditions.java:100)\n\tat java.base/jdk.internal.util.Preconditions.outOfBoundsCheckIndex(Preconditions.java:106)\n\tat java.base/jdk.internal.util.Preconditions.checkIndex(Preconditions.java:302)\n\tat java.base/java.util.Objects.checkIndex(Objects.java:385)\n\tat java.base/java.util.ArrayList.remove(ArrayList.java:551)\n\tat Main.main(Main.java:10)',
            code=r'''import java.util.ArrayList;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        ArrayList<String> tareas = new ArrayList<>();
        tareas.add(sc.nextLine());
        int n = Integer.parseInt(sc.nextLine().trim());
        tareas.remove(n - 1);
        System.out.println("Quedan: " + tareas.size());
    }
}
''',
            options=[
                'remove(int) borra por contenido y no por posición, y falla si no encuentra el texto.',
                'Integer.parseInt devuelve un índice basado en cero y por eso resta una posición de más.',
                'El número que escribe el usuario se usa directo como índice sin validar que esté entre 1 y tareas.size(). Comprueba el rango antes de llamar a remove.',
                'ArrayList solo permite eliminar el último elemento.',
            ],
            correct=2,
            why='Con una sola tarea el único índice válido es 0, y la entrada 3 apunta al 2. Valida con if (n < 1 || n > tareas.size()) e imprime Número inválido antes de tocar la lista.'),
        decide=dict(
            kind='edge',
            q='El usuario escribe "abc" donde se esperaba el número de opción y Integer.parseInt lanza NumberFormatException. ¿Qué haces?',
            options=[
                'Dejar que el programa muera con la traza: así aprende a escribir bien.',
                'Envolver todo main en un catch (Throwable t) vacío.',
                'Capturar NumberFormatException justo donde se lee, imprimir Opción inválida y volver al menú.',
                'Quitar parseInt y comparar la opción como texto con ==.',
            ],
            correct=2,
            why='La entrada humana falla seguido: es un caso límite esperado, no una emergencia. Captura la excepción concreta y no una genérica, que escondería otros errores.'),
        refactor=dict(
            story='El gestor funciona, pero completar y eliminar son dos bloques casi idénticos y los pendientes se cuentan a mano.',
            code=r'''import java.util.ArrayList;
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
            if (opcion == 1) {
                System.out.print("Título: ");
                tareas.add(new Tarea(sc.nextLine(), false));
            } else if (opcion == 2) {
                listar(tareas);
            } else if (opcion == 3) {
                listar(tareas);
                System.out.print("Número de tarea: ");
                int n = Integer.parseInt(sc.nextLine().trim()) - 1;
                if (n < 0 || n >= tareas.size()) {
                    System.out.println("Número inválido");
                } else {
                    tareas.set(n, new Tarea(tareas.get(n).titulo(), true));
                }
            } else if (opcion == 4) {
                listar(tareas);
                System.out.print("Número de tarea: ");
                int n = Integer.parseInt(sc.nextLine().trim()) - 1;
                if (n < 0 || n >= tareas.size()) {
                    System.out.println("Número inválido");
                } else {
                    tareas.remove(n);
                }
            } else if (opcion == 5) {
                int cuantas = 0;
                for (Tarea t : tareas) {
                    if (!t.hecha()) {
                        cuantas++;
                    }
                }
                System.out.println("Pendientes: " + cuantas);
            } else if (opcion == 0) {
                System.out.println("Hasta pronto");
            } else {
                System.out.println("Opción inválida");
            }
        } while (opcion != 0);
        sc.close();
    }
}
''',
            smells=[
                'La validación del número está copiada en completar y en eliminar.',
                'Los pendientes se cuentan con un bucle manual.',
                'Una cadena de else if gigante donde cabe un switch.',
            ],
            rules=[
                ('El mensaje Número inválido aparece una vez', 'Número inválido', 1, 1),
                ('Cuenta pendientes con stream', '\\.stream\\(\\)', 1, 9),
                ('Usa switch en lugar de else if', '\\bswitch\\b', 1, 1),
            ],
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
'''),
        predict=dict(
            code=r'''public class Main {
    record Tarea(String titulo, boolean hecha) {}

    public static void main(String[] args) {
        Tarea t = new Tarea("pan", false);
        Tarea u = new Tarea(t.titulo(), true);
        System.out.println(t.hecha() + " " + u.hecha());
        System.out.println(u);
    }
}
''',
            options=['true true\nTarea[titulo=pan, hecha=true]', 'false true\nTarea[titulo=pan, hecha=true]', 'false true\nTarea(pan, true)', 'false false\nTarea[titulo=pan, hecha=true]'],
            correct=1,
            why='Los campos de un `record` son inmutables: completar una tarea significa crear otro objeto, y el original sigue en `false`. Su `toString` usa corchetes y nombres de campo.'),
        sabotage=dict(
            code=r'''import java.util.ArrayList;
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
                    if (n < 0 || n > tareas.size()) {
                        System.out.println("Número inválido");
                    } else if (opcion == 3) {
                        tareas.set(n, new Tarea(tareas.get(n).titulo(), true));
                    } else {
                        tareas.remove(n);
                    }
                }
                case 5 -> System.out.println("Pendientes: " + tareas.stream().filter(t -> t.hecha()).count());
                case 0 -> System.out.println("Hasta pronto");
                default -> System.out.println("Opción inválida");
            }
        } while (opcion != 0);
        sc.close();
    }
}
''',
            story='El gestor cuenta las tareas hechas como pendientes y deja borrar la tarea fantasma que está justo después de la última.',
            bugs=2),
        hints=[
            'Mezclar `nextInt()` y `nextLine()` es peligroso: lee siempre líneas y convierte con `Integer.parseInt`.',
            'Añade `case 5` al `switch`: cuenta con un stream las tareas no hechas. En 3 y 4 valida el número antes de actuar y avisa si no existe.',
            '`tareas.stream().filter(t -> !t.hecha()).count()`',
        ]),
}
