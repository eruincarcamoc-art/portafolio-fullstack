# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): más difíciles que cualquier misión de su semana, cronometrados y sin
# pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]… (la mayoría ocultas 🔒).

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8,
         title="Jefe final: la cuenta regresiva del cohete",
         statement="""El cohete **Calcetín-1** despega dentro de una cantidad de segundos y el centro de control necesita un reloj legible.

Lee con `Scanner` un entero `s` (con `0 <= s <= 1 000 000`) de segundos e imprime **exactamente dos líneas**:

1. `<d> d <h> h <m> m <s> s`: el tiempo descompuesto en días, horas, minutos y segundos, usando el máximo posible de cada unidad (por ejemplo, `3661` es `0 d 1 h 1 m 1 s`).
2. `Minutos totales: <s ÷ 60>`: la misma cantidad en minutos como `double`, con decimales si no es exacta (`90` → `1.5`, `0` → `0.0`).

Te servirán `%` y `/` (cuidado: entre enteros descarta decimales) y un *cast* `(double)`. No imprimas mensajes de petición. Se prueba con muchas entradas, incluido el 0.""",
         starter="""import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int total = sc.nextInt();
        // Tu cuenta regresiva aquí
    }
}
""",
         stdin="3661\n",
         solution=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        long total = sc.nextLong();
        long dias = total / 86400;
        long horas = (total % 86400) / 3600;
        long minutos = (total % 3600) / 60;
        long segundos = total % 60;
        System.out.println(dias + " d " + horas + " h " + minutos + " m " + segundos + " s");
        System.out.println("Minutos totales: " + (double) total / 60);
    }
}
'''),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el dragón de Collatz",
         statement="""Un dragón guarda un número `n` y se aburre con este juego: si el número es **par** lo divide entre 2; si es **impar** lo multiplica por 3 y le suma 1; y repite hasta llegar a **1**. Se dice que siempre termina... pero nadie lo ha demostrado.

Lee **una línea** con `nextLine()` (no imprimas mensajes de petición) y imprime **tres líneas**:

- `Pasos: <k>`: cuántas veces aplicó la regla hasta llegar a 1.
- `Máximo: <m>`: el valor más grande que apareció en el camino (contando `n`).
- `Pares: <p>`: cuántas veces el número era par (cuando se dividió).

Si la línea no es un entero (`abc`, `2.5`...) o es menor que 1, imprime solo `Inválido`. Para `n = 1`: `Pasos: 0`, `Máximo: 1`, `Pares: 0`. Los valores del camino pueden pasar de lo que cabe en un `int`: usa `long`.""",
         starter="""import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String linea = sc.nextLine().trim();
        // Tu juego del dragón aquí
    }
}
""",
         stdin="6\n",
         solution=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String linea = sc.nextLine().trim();
        long n;
        try {
            n = Long.parseLong(linea);
        } catch (NumberFormatException e) {
            System.out.println("Inválido");
            return;
        }
        if (n < 1) {
            System.out.println("Inválido");
            return;
        }
        long x = n;
        int pasos = 0;
        long maximo = n;
        int pares = 0;
        while (x != 1) {
            if (x % 2 == 0) {
                pares++;
                x = x / 2;
            } else {
                x = 3 * x + 1;
            }
            pasos++;
            if (x > maximo) maximo = x;
        }
        System.out.println("Pasos: " + pasos);
        System.out.println("Máximo: " + maximo);
        System.out.println("Pares: " + pares);
    }
}
'''),
    dict(id="D3", week=3, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el mago de los pergaminos",
         statement="""El mago Arreglón tiene dos pergaminos con números **ya ordenados de menor a mayor** y quiere fusionarlos en uno solo sin desordenar nada (aprovecha que están ordenados: avanza con dos índices, no vuelvas a ordenar todo).

Entrada: primero `n` y luego `n` enteros (primer pergamino); después `m` y `m` enteros (segundo). Pueden ser 0 (pergamino vacío), pero `n + m >= 1`. Imprime **tres líneas**:

- `Fusión: <todos los números ordenados, separados por un espacio>` (los repetidos se conservan).
- `Mediana: <x>`: la mediana de la lista fusionada como `double` (el elemento central, o el promedio de los dos centrales si hay cantidad par).
- `Comunes: <k>`: cuántos valores **distintos** aparecen en los dos pergaminos a la vez.

Ejemplo: `[1, 3, 5]` y `[2, 4, 6]` dan `Fusión: 1 2 3 4 5 6`, `Mediana: 3.5` y `Comunes: 0`.""",
         starter="""import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        // Lee los dos pergaminos y fusiónalos aquí
    }
}
""",
         stdin="3\n1 3 5\n3\n2 4 6\n",
         solution=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int m = sc.nextInt();
        int[] b = new int[m];
        for (int i = 0; i < m; i++) b[i] = sc.nextInt();

        int[] c = new int[n + m];
        int i = 0, j = 0, k = 0, comunes = 0;
        Integer ultimoComun = null;
        while (i < n || j < m) {
            if (j >= m || (i < n && a[i] <= b[j])) {
                c[k++] = a[i++];
            } else {
                c[k++] = b[j++];
            }
        }
        i = 0;
        j = 0;
        while (i < n && j < m) {
            if (a[i] < b[j]) {
                i++;
            } else if (a[i] > b[j]) {
                j++;
            } else {
                if (ultimoComun == null || ultimoComun != a[i]) {
                    comunes++;
                    ultimoComun = a[i];
                }
                i++;
                j++;
            }
        }

        StringBuilder sb = new StringBuilder("Fusión:");
        for (int x : c) sb.append(" ").append(x);
        int t = c.length;
        double mediana = t % 2 == 1 ? c[t / 2] : (c[t / 2 - 1] + c[t / 2]) / 2.0;
        System.out.println(sb);
        System.out.println("Mediana: " + mediana);
        System.out.println("Comunes: " + comunes);
    }
}
'''),
    dict(id="D4", week=4, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el cifrador del espía",
         statement="""El espía Cucharita cifra sus mensajes con el **cifrado César**: cada letra se desplaza `k` posiciones en el abecedario inglés (sin `ñ`), conservando mayúsculas y minúsculas; todo lo que no sea una letra de la `A` a la `Z` queda igual. El desplazamiento `k` puede ser negativo o mayor que 26 (`29` equivale a `3`, `-3` retrocede tres).

Entrada: una línea con `k` y otra con el texto (puede estar vacía y tener espacios sobrantes). Imprime **tres líneas**:

- `Cifrado: <texto cifrado>`
- `Palabras: <cantidad de palabras>` (separadas por uno o más espacios; el texto vacío tiene 0).
- `Más larga: <palabra>`: la palabra más larga **del texto original**, tal cual se escribió, con puntuación incluida (si hay empate, la primera; sin palabras: `ninguna`).

Con `3` y `Hola Mundo`: `Cifrado: Krod Pxqgr`, `Palabras: 2` y `Más larga: Hola`.""",
         starter="""import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int k = Integer.parseInt(sc.nextLine().trim());
        String texto = sc.hasNextLine() ? sc.nextLine() : "";
        // Tu cifrador aquí
    }
}
""",
         stdin="3\nHola Mundo\n",
         solution=r'''import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int k = Integer.parseInt(sc.nextLine().trim());
        String texto = sc.hasNextLine() ? sc.nextLine() : "";

        int desp = ((k % 26) + 26) % 26;
        StringBuilder sb = new StringBuilder();
        for (char ch : texto.toCharArray()) {
            if (ch >= 'a' && ch <= 'z') {
                sb.append((char) ('a' + (ch - 'a' + desp) % 26));
            } else if (ch >= 'A' && ch <= 'Z') {
                sb.append((char) ('A' + (ch - 'A' + desp) % 26));
            } else {
                sb.append(ch);
            }
        }

        String limpio = texto.trim();
        String[] palabras = limpio.isEmpty() ? new String[0] : limpio.split("\\s+");
        String larga = "ninguna";
        for (String p : palabras) {
            if (larga.equals("ninguna") || p.length() > larga.length()) larga = p;
        }

        System.out.println("Cifrado: " + sb);
        System.out.println("Palabras: " + palabras.length);
        System.out.println("Más larga: " + larga);
    }
}
'''),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la tienda del dragón",
         statement="""El dragón Smaug abrió una tienda de tesoros y necesita su sistema de inventario. Escribe la clase `Tienda` (puedes crear las clases auxiliares que quieras; en `main` no hace falta nada). Debe tener:

- `void agregar(String nombre, int unidades, double precio)`: si el producto no existe se crea; si ya existe se **suman** las unidades y se **actualiza** el precio. Si `unidades <= 0` lanza `IllegalArgumentException("Unidades invalidas")`; si `precio <= 0`, `IllegalArgumentException("Precio invalido")` (se revisan en ese orden).
- `boolean vender(String nombre, int unidades)`: `false` (sin cambios) si el producto no existe, si `unidades <= 0` o si no alcanza el stock; si no, descuenta el stock, suma `unidades × precio` a los ingresos y devuelve `true`. Un producto cuyo stock llega a 0 **desaparece** de la tienda.
- `int stock(String nombre)`: 0 si no existe.
- `double valorInventario()`: suma de `stock × precio` de todo lo que hay.
- `double getIngresos()`: total vendido hasta ahora.
- `String masCaro()`: nombre del producto de mayor precio (el primero agregado si empatan) o `ninguno` si la tienda está vacía.
- `int variedad()`: cuántos productos distintos hay.

Los nombres distinguen mayúsculas de minúsculas. Se prueba con guiones largos de operaciones.""",
         starter="""class Tienda {
    // Tu tienda aquí
}

public class Main {
    public static void main(String[] args) {
    }
}
""",
         solution=r'''import java.util.ArrayList;

class Producto {
    String nombre;
    int stock;
    double precio;

    Producto(String nombre, int stock, double precio) {
        this.nombre = nombre;
        this.stock = stock;
        this.precio = precio;
    }
}

class Tienda {
    private final ArrayList<Producto> productos = new ArrayList<>();
    private double ingresos = 0;

    private Producto buscar(String nombre) {
        for (Producto p : productos) {
            if (p.nombre.equals(nombre)) return p;
        }
        return null;
    }

    void agregar(String nombre, int unidades, double precio) {
        if (unidades <= 0) throw new IllegalArgumentException("Unidades invalidas");
        if (precio <= 0) throw new IllegalArgumentException("Precio invalido");
        Producto p = buscar(nombre);
        if (p == null) {
            productos.add(new Producto(nombre, unidades, precio));
        } else {
            p.stock += unidades;
            p.precio = precio;
        }
    }

    boolean vender(String nombre, int unidades) {
        Producto p = buscar(nombre);
        if (p == null || unidades <= 0 || unidades > p.stock) return false;
        p.stock -= unidades;
        ingresos += unidades * p.precio;
        if (p.stock == 0) productos.remove(p);
        return true;
    }

    int stock(String nombre) {
        Producto p = buscar(nombre);
        return p == null ? 0 : p.stock;
    }

    double valorInventario() {
        double total = 0;
        for (Producto p : productos) total += p.stock * p.precio;
        return total;
    }

    double getIngresos() { return ingresos; }

    String masCaro() {
        Producto mejor = null;
        for (Producto p : productos) {
            if (mejor == null || p.precio > mejor.precio) mejor = p;
        }
        return mejor == null ? "ninguno" : mejor.nombre;
    }

    int variedad() { return productos.size(); }
}

public class Main {
    public static void main(String[] args) {
        Tienda t = new Tienda();
        t.agregar("Corona", 1, 500.0);
        System.out.println(t.masCaro());
    }
}
'''),
    dict(id="D6", week=6, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el coliseo de las criaturas",
         statement="""Se abre el coliseo. Diseña la jerarquía de combatientes:

- `abstract class Criatura(String nombre, int vida)` con `getNombre()`, `getVida()`, `boolean estaViva()` (vida mayor que 0), `void recibirDanio(int d)` (resta vida; un daño negativo o cero se ignora y la vida **nunca baja de 0**) y el método abstracto `int ataque()`. Si se crea con vida negativa, empieza en 0.
- `Guerrero(String nombre, int vida, int fuerza)`: ataca con su `fuerza`.
- `Mago(String nombre, int vida, int mana)`: ataca con `2 × mana` y después **gasta 1 de maná** (mínimo 0), así que cada ataque es más débil.
- `Dragon(String nombre, int vida)`: ataca con la **mitad de su vida actual** (división entera).

En `Main` escribe `static String duelo(Criatura a, Criatura b)`: si alguno empieza sin vida gana el otro (si ninguno tiene vida, `Empate`). Si no, por rondas: primero `a` ataca a `b` (si `b` muere, gana `a`); luego `b` ataca a `a` (si `a` muere, gana `b`). Devuelve el **nombre** del ganador. Tras 100 rondas sin ganador, `Empate`.""",
         starter="""abstract class Criatura {
    // Tu jerarquía aquí
}

public class Main {
    static String duelo(Criatura a, Criatura b) {
        return "";
    }

    public static void main(String[] args) {
    }
}
""",
         solution=r'''abstract class Criatura {
    private final String nombre;
    private int vida;

    Criatura(String nombre, int vida) {
        this.nombre = nombre;
        this.vida = Math.max(0, vida);
    }

    String getNombre() { return nombre; }
    int getVida() { return vida; }
    boolean estaViva() { return vida > 0; }

    void recibirDanio(int d) {
        if (d > 0) vida = Math.max(0, vida - d);
    }

    abstract int ataque();
}

class Guerrero extends Criatura {
    private final int fuerza;

    Guerrero(String nombre, int vida, int fuerza) {
        super(nombre, vida);
        this.fuerza = fuerza;
    }

    @Override
    int ataque() { return fuerza; }
}

class Mago extends Criatura {
    private int mana;

    Mago(String nombre, int vida, int mana) {
        super(nombre, vida);
        this.mana = mana;
    }

    @Override
    int ataque() {
        int golpe = mana * 2;
        if (mana > 0) mana--;
        return golpe;
    }
}

class Dragon extends Criatura {
    Dragon(String nombre, int vida) { super(nombre, vida); }

    @Override
    int ataque() { return getVida() / 2; }
}

public class Main {
    static String duelo(Criatura a, Criatura b) {
        if (!a.estaViva() && !b.estaViva()) return "Empate";
        if (!a.estaViva()) return b.getNombre();
        if (!b.estaViva()) return a.getNombre();
        for (int ronda = 1; ronda <= 100; ronda++) {
            b.recibirDanio(a.ataque());
            if (!b.estaViva()) return a.getNombre();
            a.recibirDanio(b.ataque());
            if (!a.estaViva()) return b.getNombre();
        }
        return "Empate";
    }

    public static void main(String[] args) {
        System.out.println(duelo(new Guerrero("Conan", 100, 12), new Dragon("Smaug", 120)));
    }
}
'''),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la bibliotecaria implacable",
         statement="""La bibliotecaria Doña Estricta controla los préstamos con órdenes escritas, una por línea, que lees con `Scanner` hasta una línea `FIN` o hasta que se acaben (las líneas en blanco se ignoran; las palabras se separan por uno o más espacios; las órdenes van en mayúsculas). Por **cada** orden imprime una respuesta:

- `PRESTAR <libro> <socio>`: si el libro ya está prestado, `Error: ya prestado a <socio actual>`; si el socio ya tiene 2 libros, `Error: limite de prestamos`; si no, `OK` y queda registrado. Con otra cantidad de palabras, `Error: formato`.
- `DEVOLVER <libro>`: `OK: devuelto por <socio>`, o `Error: no estaba prestado`. (`Error: formato` si faltan o sobran palabras.)
- `ESTADO <libro>`: `<libro>: prestado a <socio>` o `<libro>: disponible`. (`Error: formato` igual.)
- `RESUMEN`: una línea `<socio>: <cantidad>` por cada socio con libros, en orden alfabético, o `Nadie tiene libros` si no hay ninguno.
- Cualquier otra orden: `Error: comando desconocido`.

Se prueba con muchos guiones distintos; los mapas (`HashMap`, `TreeMap`) te harán la vida fácil.""",
         starter="""import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        while (sc.hasNextLine()) {
            String linea = sc.nextLine().trim();
            // Tu bibliotecaria aquí
        }
    }
}
""",
         stdin="PRESTAR dune ana\nPRESTAR dune luis\nESTADO dune\nRESUMEN\nFIN\n",
         solution=r'''import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;
import java.util.TreeMap;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        HashMap<String, String> prestados = new HashMap<>();   // libro -> socio
        while (sc.hasNextLine()) {
            String linea = sc.nextLine().trim();
            if (linea.isEmpty()) continue;
            String[] p = linea.split("\\s+");
            if (p[0].equals("FIN")) break;
            switch (p[0]) {
                case "PRESTAR" -> {
                    if (p.length != 3) {
                        System.out.println("Error: formato");
                    } else if (prestados.containsKey(p[1])) {
                        System.out.println("Error: ya prestado a " + prestados.get(p[1]));
                    } else {
                        int tiene = 0;
                        for (String socio : prestados.values()) {
                            if (socio.equals(p[2])) tiene++;
                        }
                        if (tiene >= 2) {
                            System.out.println("Error: limite de prestamos");
                        } else {
                            prestados.put(p[1], p[2]);
                            System.out.println("OK");
                        }
                    }
                }
                case "DEVOLVER" -> {
                    if (p.length != 2) {
                        System.out.println("Error: formato");
                    } else if (!prestados.containsKey(p[1])) {
                        System.out.println("Error: no estaba prestado");
                    } else {
                        System.out.println("OK: devuelto por " + prestados.remove(p[1]));
                    }
                }
                case "ESTADO" -> {
                    if (p.length != 2) {
                        System.out.println("Error: formato");
                    } else if (prestados.containsKey(p[1])) {
                        System.out.println(p[1] + ": prestado a " + prestados.get(p[1]));
                    } else {
                        System.out.println(p[1] + ": disponible");
                    }
                }
                case "RESUMEN" -> {
                    TreeMap<String, Integer> cuenta = new TreeMap<>();
                    for (String socio : prestados.values()) {
                        cuenta.merge(socio, 1, Integer::sum);
                    }
                    if (cuenta.isEmpty()) {
                        System.out.println("Nadie tiene libros");
                    } else {
                        for (Map.Entry<String, Integer> e : cuenta.entrySet()) {
                            System.out.println(e.getKey() + ": " + e.getValue());
                        }
                    }
                }
                default -> System.out.println("Error: comando desconocido");
            }
        }
    }
}
'''),
    dict(id="D8", week=8, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el ranking del gran torneo",
         statement="""El torneo de Villa Bit termina y hay que publicar el ranking. Usa un `enum Categoria { ORO, PLATA, BRONCE }`, un `record Competidor(String nombre, Categoria categoria, int puntos)` y **streams** donde ayuden.

Entrada: una línea con `n` y luego `n` líneas `nombre,categoria,puntos`. Se ignoran espacios alrededor de cada campo y la categoría no distingue mayúsculas. Una línea es **inválida** (se salta y se cuenta) si no tiene exactamente 3 campos, el nombre queda vacío, la categoría no existe o los puntos no son un entero mayor o igual que 0.

Imprime, con los competidores válidos:

1. `Ranking:` y debajo los 3 mejores por puntos (de mayor a menor; en empate, por nombre alfabético): `<posición>. <nombre> (<CATEGORIA>) <puntos>`.
2. Una línea por categoría **que tenga al menos un competidor**, en el orden ORO, PLATA, BRONCE: `<CATEGORIA>: <cantidad> competidores, <suma de puntos> puntos`.
3. `Invalidos: <cuántas líneas inválidas>`.

Ejemplo de ranking: `1. Ana (ORO) 95`.""",
         starter="""import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = Integer.parseInt(sc.nextLine().trim());
        // Tu ranking aquí
    }
}
""",
         stdin="5\nAna,ORO,95\nLuis,PLATA,80\nMarta,BRONCE,60\nZoe,ORO,95\nBeto,oro,70\n",
         solution=r'''import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Scanner;

enum Categoria { ORO, PLATA, BRONCE }

record Competidor(String nombre, Categoria categoria, int puntos) {}

public class Main {
    static Competidor leer(String linea) {
        String[] p = linea.split(",", -1);
        if (p.length != 3) return null;
        String nombre = p[0].trim();
        if (nombre.isEmpty()) return null;
        try {
            Categoria cat = Categoria.valueOf(p[1].trim().toUpperCase());
            int puntos = Integer.parseInt(p[2].trim());
            if (puntos < 0) return null;
            return new Competidor(nombre, cat, puntos);
        } catch (IllegalArgumentException e) {
            return null;
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = Integer.parseInt(sc.nextLine().trim());
        List<Competidor> validos = new ArrayList<>();
        int invalidos = 0;
        for (int i = 0; i < n; i++) {
            Competidor c = leer(sc.hasNextLine() ? sc.nextLine() : "");
            if (c == null) invalidos++;
            else validos.add(c);
        }

        List<Competidor> top = validos.stream()
                .sorted(Comparator.comparingInt(Competidor::puntos).reversed().thenComparing(Competidor::nombre))
                .limit(3)
                .toList();
        System.out.println("Ranking:");
        for (int i = 0; i < top.size(); i++) {
            Competidor c = top.get(i);
            System.out.println((i + 1) + ". " + c.nombre() + " (" + c.categoria() + ") " + c.puntos());
        }
        for (Categoria cat : Categoria.values()) {
            long cantidad = validos.stream().filter(c -> c.categoria() == cat).count();
            int suma = validos.stream().filter(c -> c.categoria() == cat).mapToInt(Competidor::puntos).sum();
            if (cantidad > 0) {
                System.out.println(cat + ": " + cantidad + " competidores, " + suma + " puntos");
            }
        }
        System.out.println("Invalidos: " + invalidos);
    }
}
'''),
]
