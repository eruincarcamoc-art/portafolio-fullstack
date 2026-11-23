# -*- coding: utf-8 -*-
# Fuente única del curso de Go. Cada lección: teoría, código de ejemplo, ejercicio, solución y quiz.
# `stdin` alimenta al programa (solo para generar la salida de ejemplo). Las salidas se generan con
#   py -3 tools/generar_salidas.py go

WEEKS = [
    (1, "Primeros pasos", "Tu primer programa, variables, tipos y lectura de entrada con bufio."),
    (2, "Control de flujo", "Tomar decisiones con if y switch, y repetir con el único bucle de Go: for."),
    (3, "Slices y maps", "Guardar varios datos en slices y asociarlos por clave con maps."),
    (4, "Funciones, errores y texto", "Múltiples retornos, el error como valor, strings y strconv."),
    (5, "Structs y punteros", "Tipos propios con métodos y punteros para modificar valores."),
    (6, "Interfaces y errores idiomáticos", "Polimorfismo a la Go y errores que se envuelven y se comparan."),
    (7, "Concurrencia y JSON", "Goroutines, canales, WaitGroup y el paquete encoding/json."),
    (8, "Go para backend y proyecto", "Genéricos, un handler HTTP simulado y un proyecto final."),
]

LESSONS = []


def L(**kw):
    LESSONS.append(kw)


# ---------------------------------------------------------------- SEMANA 1
L(week=1, id="1.1", title="Hola, mundo",
  ideas=[
    "Go es un lenguaje **compilado** creado en Google: de tu código sale un ejecutable rápido y sin dependencias. Hoy mueve buena parte de la infraestructura de internet.",
    "Todo programa empieza con `package main` y una función `func main()`, que es donde arranca la ejecución.",
    "Los paquetes se traen con `import`. `fmt` (de *format*) imprime: `fmt.Println(...)` escribe una línea y separa los valores con un espacio.",
    "Los textos van entre comillas dobles. Las llaves `{` van en la misma línea que `func`, `if` o `for`: Go lo exige.",
    "Si importas un paquete y no lo usas, **no compila**. Go prefiere que te enteres ahora y no en producción.",
    "Una función se declara con `func nombre(parámetro tipo) tipoRetorno { ... }` y `return` entrega el resultado. `fmt.Sprintf` arma un texto con formato (`%s` texto, `%d` entero) y lo **devuelve** en vez de imprimirlo.",
  ],
  code=r'''package main

import "fmt"

func doble(n int) int {
	return n * 2
}

func main() {
	fmt.Println("¡Hola, mundo!")
	fmt.Println("Estoy aprendiendo", "Go.")
	fmt.Println("2 + 3 =", 2+3)
	linea := fmt.Sprintf("El doble de %d es %d", 21, doble(21))
	fmt.Println(linea)
}
''',
  exercise="Escribe `func presentar(nombre string, edad int) string` que devuelva el texto exacto `<nombre> tiene <edad> años` (por ejemplo `Ana tiene 25 años`), armado con `fmt.Sprintf`. En `main` imprime tres líneas, una por cada persona que elijas. Las pruebas llaman a tu función con otros datos: imprimir a mano no sirve.",
  solution=r'''package main

import "fmt"

func presentar(nombre string, edad int) string {
	return fmt.Sprintf("%s tiene %d años", nombre, edad)
}

func main() {
	fmt.Println(presentar("Ana", 25))
	fmt.Println(presentar("Luis", 31))
	fmt.Println(presentar("Mei", 19))
}
''',
  quiz=[
    ("¿Qué función es el punto de entrada de un programa Go?",
     ["start()", "main()", "run()", "init() siempre"], 1,
     "El programa arranca en `func main()` del paquete `main`."),
    ("¿Qué pasa si importas `os` y no lo usas?",
     ["Nada, solo un aviso", "Se ejecuta más lento", "Error de compilación", "Se importa solo si hace falta"], 2,
     "En Go un import sin usar es un error de compilación (`imported and not used`)."),
    ("¿Qué falla en `func main() { fmt.Println(\"hola\") }` si no hay ningún `import`?",
     ["`Println` no existe en Go", "Falta `import \"fmt\"`", "Falta un punto y coma", "`main` debe devolver un `int`"], 1,
     "Sin importar `fmt` el compilador no conoce `fmt.Println` (`undefined: fmt`)."),
  ])

L(week=1, id="1.2", title="Variables y tipos de datos",
  ideas=[
    "Hay dos formas de declarar: `var nombre string = \"Ana\"` y la corta `edad := 25`, que deduce el tipo. La corta solo vale dentro de funciones.",
    "Tipos básicos: `int`, `float64`, `string`, `bool`. Toda variable sin valor inicial arranca con su **valor cero**: `0`, `0.0`, `\"\"` o `false`.",
    "Go **no mezcla tipos** solos: sumar un `int` con un `float64` no compila. Conviertes tú con `float64(x)`.",
    "`const` declara constantes. Y recuerda: una variable declarada y no usada también es error de compilación.",
    "Con enteros, `7 / 2` da `3` (se trunca). Para obtener `3.5` hay que usar decimales. `%` es el residuo.",
  ],
  code=r'''package main

import "fmt"

func main() {
	var nombre string = "Ana"
	edad := 25
	altura := 1.75
	estudiante := true
	var mascota string // valor cero: ""
	const pi = 3.14159

	fmt.Printf("%s tiene %d años y mide %.2f m\n", nombre, edad, altura)
	edad = edad + 1
	fmt.Println("El próximo año tendrá", edad)
	fmt.Printf("%T %T %T %T\n", nombre, edad, altura, estudiante)
	fmt.Printf("mascota=%q pi=%v\n", mascota, pi)
	fmt.Println("7 / 2 =", 7/2)
	fmt.Println("7.0 / 2 =", 7.0/2)
	fmt.Println("7 mod 2 =", 7%2)
	a := 7
	fmt.Println("float64(a) / 2 =", float64(a)/2)
}
''',
  exercise="Escribe tres funciones para una tienda: `subtotal(precio float64, cantidad int) float64`, `iva(precio float64, cantidad int) float64` (el 15 % del subtotal, con una constante `0.15`) y `total(precio float64, cantidad int) float64` (subtotal más IVA). Ojo: `cantidad` es `int` y `precio` `float64`; convierte. En `main` muestra en tres líneas el subtotal, el IVA y el total de 4 unidades a `12.5`.",
  solution=r'''package main

import "fmt"

const tasaIVA = 0.15

func subtotal(precio float64, cantidad int) float64 {
	return precio * float64(cantidad)
}

func iva(precio float64, cantidad int) float64 {
	return subtotal(precio, cantidad) * tasaIVA
}

func total(precio float64, cantidad int) float64 {
	return subtotal(precio, cantidad) + iva(precio, cantidad)
}

func main() {
	fmt.Println("Subtotal:", subtotal(12.5, 4))
	fmt.Println("IVA:", iva(12.5, 4))
	fmt.Println("Total:", total(12.5, 4))
}
''',
  quiz=[
    ("¿Qué valor tiene `var n int` sin asignar?",
     ["nil", "0", "undefined", "Error de compilación"], 1,
     "Toda variable arranca con su valor cero; en `int` es `0`."),
    ("¿Cuánto da `7 / 2` con enteros?",
     ["3.5", "4", "3", "Error"], 2,
     "La división entre enteros se trunca: `3`. Con `7.0 / 2` obtienes `3.5`."),
    ("¿Qué imprime `var x int; var y float64; fmt.Println(x, y)`?",
     ["0 0.0", "0 0", "nil nil", "No compila: no están inicializadas"], 1,
     "Valor cero de `int` y `float64`: `0` y `0`. `Println` no escribe el `.0`."),
  ])

L(week=1, id="1.3", title="Entrada con bufio y strconv",
  ideas=[
    "Para leer lo que escribe el usuario se usa `bufio.NewScanner(os.Stdin)`: cada `Scan()` lee una línea y `Text()` te la da como `string`.",
    "`Scan()` devuelve `false` cuando ya no hay más datos. Compruébalo para que tu programa no se rompa sin entrada.",
    "Todo lo leído es texto. `strconv.Atoi` convierte a `int` y `strconv.ParseFloat(texto, 64)` a decimal. Ambos devuelven **dos valores**: el resultado y un `error`.",
    "`fmt.Printf` da formato: `%d` entero, `%f` decimal (`%.1f` con un decimal), `%s` texto, `%v` lo que sea.",
  ],
  stdin="Ana\n",
  code=r'''package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func main() {
	lector := bufio.NewScanner(os.Stdin)
	fmt.Print("¿Cómo te llamas? ")
	if lector.Scan() {
		nombre := strings.TrimSpace(lector.Text())
		fmt.Printf("¡Hola, %s! Tu nombre tiene %d letras.\n", nombre, len([]rune(nombre)))
	}
}
''',
  exercise="Lee una temperatura en grados Celsius (puede tener decimales) y muéstrala en Fahrenheit con la fórmula `C × 9 / 5 + 32`. Si no hay entrada o no es un número, avisa y termina. Ejemplo: `100` debe dar `212`.",
  solution_stdin="100\n",
  solution=r'''package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	lector := bufio.NewScanner(os.Stdin)
	fmt.Print("Temperatura en °C: ")
	if !lector.Scan() {
		return
	}
	texto := strings.TrimSpace(lector.Text())
	c, err := strconv.ParseFloat(texto, 64)
	if err != nil {
		fmt.Println("Eso no es un número:", texto)
		return
	}
	fmt.Printf("%.1f °C = %.1f °F\n", c, c*9/5+32)
}
''',
  quiz=[
    ("¿Qué devuelve `strconv.Atoi(\"42\")`?",
     ["Solo 42", "42 y un error nil", "\"42\"", "Un booleano"], 1,
     "Devuelve el número y un `error` (que vale `nil` si todo salió bien)."),
    ("¿Qué hace `scanner.Scan()` al llegar al final de la entrada?",
     ["Lanza un pánico", "Devuelve false", "Devuelve una línea vacía para siempre", "Cierra el programa"], 1,
     "Devuelve `false`; por eso se usa en un `if` o en un `for`."),
    ("¿Qué devuelve `strconv.Atoi(\"12abc\")`?",
     ["12 y nil", "12 y un error", "0 y un error", "Un pánico"], 2,
     "`Atoi` no convierte a medias: si el texto no es un número completo devuelve `0` y un error."),
  ])

# ---------------------------------------------------------------- SEMANA 2
L(week=2, id="2.1", title="if, else y switch",
  ideas=[
    "`if condición { ... } else if ... { ... } else { ... }`. Sin paréntesis alrededor de la condición, y las llaves son obligatorias.",
    "Un `if` puede abrir con una sentencia corta: `if n := calcular(); n > 10 { ... }`. La variable `n` solo vive dentro del `if`.",
    "Combina condiciones con `&&` (y), `||` (o) y `!` (no). Se compara con `==` y `!=`.",
    "`switch` no necesita `break`: ejecuta solo el caso que coincide. `switch { case x > 5: ... }` sin valor equivale a una cadena de `if`.",
    "Una función se declara con `func nombre(parámetro tipo) tipoRetorno { ... }`. Las que empiezan con mayúscula son públicas.",
  ],
  code=r'''package main

import "fmt"

func clasificar(nota int) string {
	switch {
	case nota >= 90:
		return "Excelente"
	case nota >= 70:
		return "Aprobado"
	default:
		return "A estudiar"
	}
}

func main() {
	for _, n := range []int{95, 72, 40} {
		fmt.Println(n, "→", clasificar(n))
	}
	dia := 3
	switch dia {
	case 6, 7:
		fmt.Println("Fin de semana")
	default:
		fmt.Println("Día laboral")
	}
}
''',
  exercise="Escribe `func esBisiesto(anio int) bool`: un año es bisiesto si es divisible entre 4, salvo los divisibles entre 100 que no lo sean entre 400. Escribe también `func diasDelMes(mes, anio int) int` (usa `switch`): devuelve los días del mes 1-12, con febrero de 29 días en año bisiesto, o `0` si el mes no existe. En `main` imprime `esBisiesto` para 1900, 2000 y 2024, y los días de febrero de 2024 y de 2023.",
  solution=r'''package main

import "fmt"

func esBisiesto(anio int) bool {
	return anio%4 == 0 && (anio%100 != 0 || anio%400 == 0)
}

func diasDelMes(mes, anio int) int {
	switch mes {
	case 1, 3, 5, 7, 8, 10, 12:
		return 31
	case 4, 6, 9, 11:
		return 30
	case 2:
		if esBisiesto(anio) {
			return 29
		}
		return 28
	default:
		return 0
	}
}

func main() {
	for _, a := range []int{1900, 2000, 2024} {
		fmt.Println(a, esBisiesto(a))
	}
	fmt.Println("Febrero 2024:", diasDelMes(2, 2024))
	fmt.Println("Febrero 2023:", diasDelMes(2, 2023))
}
''',
  quiz=[
    ("¿Hace falta `break` al final de cada `case` en Go?",
     ["Sí, siempre", "No, cada case termina solo", "Solo en el último", "Solo con enteros"], 1,
     "Go no cae al siguiente caso; si lo quieres, existe `fallthrough`."),
    ("¿Qué operador es el \"o\" lógico?",
     ["or", "|", "||", "&&"], 2,
     "`||` es \"o\" y `&&` es \"y\"."),
    ("¿Qué imprime `switch x := 5; { case x > 3: fmt.Println(\"A\"); fallthrough; case x > 10: fmt.Println(\"B\") }`?",
     ["Solo A", "A y luego B", "Solo B", "Nada"], 1,
     "`fallthrough` entra al siguiente caso **sin evaluar** su condición."),
  ])

L(week=2, id="2.2", title="El bucle for",
  ideas=[
    "Go tiene **un solo bucle**: `for`. No existe `while`.",
    "Forma clásica: `for i := 0; i < 5; i++ { ... }`. Forma tipo while: `for condición { ... }`. Infinito: `for { ... }` (se sale con `break`).",
    "`for i, v := range coleccion` recorre slices, maps y strings dando índice y valor. Si no usas uno, ponle `_`.",
    "`continue` salta a la siguiente vuelta y `break` sale del bucle.",
    "`%` te dice si un número divide a otro: `i%3 == 0`.",
  ],
  code=r'''package main

import "fmt"

func main() {
	for i := 1; i <= 3; i++ {
		fmt.Println("vuelta", i)
	}
	n := 1
	for n < 100 {
		n *= 2
	}
	fmt.Println("primera potencia de 2 mayor que 100:", n)
	for i, letra := range "Go!" {
		fmt.Println(i, string(letra))
	}
}
''',
  exercise="FizzBuzz con marcador: lee un entero `n` (con `bufio.Scanner`) e imprime los números de 1 a `n`, uno por línea, cambiando los múltiplos de 3 por `Fizz`, los de 5 por `Buzz` y los de ambos por `FizzBuzz`. Al final imprime una línea `Fizz: <a>, Buzz: <b>, FizzBuzz: <c>` con cuántas veces salió cada palabra (un `FizzBuzz` no cuenta como Fizz ni como Buzz). Si `n` es 0, negativo o no es un número, imprime solo esa última línea con ceros.",
  solution_stdin="15\n",
  solution=r'''package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	n := 0
	sc := bufio.NewScanner(os.Stdin)
	if sc.Scan() {
		if v, err := strconv.Atoi(strings.TrimSpace(sc.Text())); err == nil {
			n = v
		}
	}
	fizz, buzz, ambos := 0, 0, 0
	for i := 1; i <= n; i++ {
		switch {
		case i%15 == 0:
			fmt.Println("FizzBuzz")
			ambos++
		case i%3 == 0:
			fmt.Println("Fizz")
			fizz++
		case i%5 == 0:
			fmt.Println("Buzz")
			buzz++
		default:
			fmt.Println(i)
		}
	}
	fmt.Printf("Fizz: %d, Buzz: %d, FizzBuzz: %d\n", fizz, buzz, ambos)
}
''',
  quiz=[
    ("¿Cómo se escribe un bucle \"while\" en Go?",
     ["while cond { }", "for cond { }", "loop cond { }", "do { } while cond"], 1,
     "Es `for condición { ... }`: Go solo tiene la palabra `for`."),
    ("En `for _, v := range xs`, ¿qué significa `_`?",
     ["Un error", "Ignoro el índice", "Ignoro el valor", "Un tipo vacío"], 1,
     "`_` descarta un valor: aquí el índice, porque no lo necesitas."),
    ("¿Cuántas veces imprime `hola`: `for i := 0; i < 10; i += 3 { fmt.Println(\"hola\") }`?",
     ["3", "4", "10", "Infinitas"], 1,
     "`i` vale 0, 3, 6 y 9: cuatro vueltas."),
  ])

# ---------------------------------------------------------------- SEMANA 3
L(week=3, id="3.1", title="Arrays y slices",
  ideas=[
    "Un **array** tiene tamaño fijo en su tipo (`[3]int`). Un **slice** (`[]int`) crece y es lo que usarás casi siempre.",
    "`len(xs)` da la cantidad y `append(xs, valor)` agrega al final. **Importante:** `append` devuelve el slice nuevo, así que se escribe `xs = append(xs, 4)`.",
    "Cortes: `xs[1:3]` toma los elementos 1 y 2. Los índices empiezan en 0 y pedir uno fuera de rango provoca un `panic`.",
    "`make([]int, 0, 10)` crea un slice vacío con capacidad reservada. Un slice sin inicializar vale `nil` y funciona como vacío.",
  ],
  code=r'''package main

import "fmt"

func main() {
	frutas := []string{"manzana", "pera"}
	frutas = append(frutas, "uva")
	fmt.Println(frutas, len(frutas))
	fmt.Println(frutas[1:], frutas[0])

	cuadrados := make([]int, 0)
	for i := 1; i <= 5; i++ {
		cuadrados = append(cuadrados, i*i)
	}
	fmt.Println(cuadrados)
}
''',
  exercise="Lee la cantidad `n` de notas (primera línea) y luego las `n` notas enteras, una por línea. Guárdalas en un slice e imprime exactamente 4 líneas: `Mínimo: <x>`, `Máximo: <x>`, `Promedio: <p>` (con 2 decimales, `%.2f`) y `Por encima del promedio: <k>` (notas estrictamente mayores que el promedio). Si `n` es 0, no hay entrada o no hay ninguna nota válida, imprime solo `Sin notas`. Usa un solo recorrido con `range` para mínimo, máximo y suma.",
  solution_stdin="8\n2\n12\n6\n6\n5\n8\n7\n6\n",
  solution=r'''package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	n := 0
	if sc.Scan() {
		if v, err := strconv.Atoi(strings.TrimSpace(sc.Text())); err == nil {
			n = v
		}
	}
	notas := []int{}
	for i := 0; i < n && sc.Scan(); i++ {
		if v, err := strconv.Atoi(strings.TrimSpace(sc.Text())); err == nil {
			notas = append(notas, v)
		}
	}
	if len(notas) == 0 {
		fmt.Println("Sin notas")
		return
	}
	minimo, maximo, suma := notas[0], notas[0], 0
	for _, v := range notas {
		if v < minimo {
			minimo = v
		}
		if v > maximo {
			maximo = v
		}
		suma += v
	}
	promedio := float64(suma) / float64(len(notas))
	arriba := 0
	for _, v := range notas {
		if float64(v) > promedio {
			arriba++
		}
	}
	fmt.Println("Mínimo:", minimo)
	fmt.Println("Máximo:", maximo)
	fmt.Printf("Promedio: %.2f\n", promedio)
	fmt.Println("Por encima del promedio:", arriba)
}
''',
  quiz=[
    ("¿Cómo agregas un elemento a un slice?",
     ["xs.add(4)", "xs.push(4)", "xs = append(xs, 4)", "xs[len(xs)] = 4"], 2,
     "`append` devuelve el slice actualizado; hay que guardarlo."),
    ("¿Qué pasa con `xs[10]` si el slice tiene 3 elementos?",
     ["Devuelve 0", "Devuelve nil", "Pánico: index out of range", "Agrega espacio"], 2,
     "Go no te deja salirte del slice: el programa entra en pánico."),
    ("¿Qué imprime `a := []int{1, 2, 3}; b := a[:2]; b = append(b, 9); fmt.Println(a)`?",
     ["[1 2 3]", "[1 2 9]", "[1 2]", "[9 2 3]"], 1,
     "`b` comparte el arreglo de `a` y aún tiene capacidad: `append` sobrescribe `a[2]`."),
  ])

L(week=3, id="3.2", title="Maps",
  ideas=[
    "Un `map[string]int` asocia claves de texto con valores enteros. Se crea con `make(map[string]int)` o con un literal `map[string]int{\"a\": 1}`.",
    "Leer una clave que no existe da el valor cero. Para distinguir usa la forma con dos valores: `v, ok := m[clave]`.",
    "`m[clave]++` funciona aunque la clave sea nueva (parte de 0). `delete(m, clave)` la quita.",
    "Escribir en un map `nil` provoca un pánico: siempre inicialízalo. El orden de recorrido con `range` es aleatorio a propósito; `fmt.Println` sí los muestra ordenados por clave.",
  ],
  code=r'''package main

import "fmt"

func main() {
	edades := map[string]int{"Ana": 25, "Luis": 30}
	edades["Eva"] = 22
	if e, ok := edades["Ana"]; ok {
		fmt.Println("Ana tiene", e)
	}
	_, existe := edades["Zoe"]
	fmt.Println("¿Existe Zoe?", existe)
	delete(edades, "Luis")
	fmt.Println(edades, len(edades))
}
''',
  exercise="Escribe `func contarPalabras(texto string) map[string]int` que cuente cuántas veces aparece cada palabra, sin distinguir mayúsculas de minúsculas (usa `strings.Fields` y `strings.ToLower`). En `main` pruébala con una frase e imprime el resultado.",
  solution=r'''package main

import (
	"fmt"
	"strings"
)

func contarPalabras(texto string) map[string]int {
	cuenta := make(map[string]int)
	for _, p := range strings.Fields(strings.ToLower(texto)) {
		cuenta[p]++
	}
	return cuenta
}

func main() {
	fmt.Println(contarPalabras("Go es genial y Go es rápido"))
}
''',
  quiz=[
    ("¿Qué devuelve `m[\"x\"]` si la clave no existe?",
     ["Un error", "nil siempre", "El valor cero del tipo", "Un pánico"], 2,
     "Para saber si existe, usa `v, ok := m[\"x\"]`."),
    ("¿Qué ocurre al escribir en un map que vale nil?",
     ["Se crea solo", "Se ignora", "Pánico", "Error de compilación"], 2,
     "`assignment to entry in nil map`: créalo antes con `make` o un literal."),
    ("¿Qué pasa con `var m map[string]int; m[\"a\"] = 1`?",
     ["Crea el map y guarda 1", "No compila", "Pánico: asignación a un map nil", "Guarda 0 en `a`"], 2,
     "Un map sin inicializar es `nil`: leer funciona, pero escribir provoca un pánico. Usa `make`."),
  ])

# ---------------------------------------------------------------- SEMANA 4
L(week=4, id="4.1", title="Funciones, retornos múltiples y errores",
  ideas=[
    "Una función puede devolver **varios valores**: `func dividir(a, b float64) (float64, error)`.",
    "En Go los errores son **valores**, no excepciones. Por convención el último retorno es un `error`, que vale `nil` cuando todo salió bien.",
    "El patrón de todos los días: `resultado, err := f(); if err != nil { ... }`. Se escribe cientos de veces; es normal.",
    "Crea errores con `errors.New(\"mensaje\")` o con `fmt.Errorf(\"... %d\", x)`. Los mensajes van en minúscula y sin punto final.",
    "`panic` existe, pero se reserva para fallos de programación, no para entradas inválidas.",
  ],
  code=r'''package main

import (
	"errors"
	"fmt"
)

func dividir(a, b float64) (float64, error) {
	if b == 0 {
		return 0, errors.New("no se puede dividir entre cero")
	}
	return a / b, nil
}

func main() {
	if r, err := dividir(10, 4); err == nil {
		fmt.Println("10 / 4 =", r)
	}
	if _, err := dividir(1, 0); err != nil {
		fmt.Println("Error:", err)
	}
}
''',
  exercise="Escribe `func dividir(a, b float64) (float64, error)` que devuelva un error cuando `b` sea 0, y `func raizEntera(n int) (int, error)` que devuelva la raíz cuadrada entera (parte entera de la raíz; usa `math.Sqrt`) o un error si `n` es negativo. En `main` prueba ambas.",
  solution=r'''package main

import (
	"errors"
	"fmt"
	"math"
)

func dividir(a, b float64) (float64, error) {
	if b == 0 {
		return 0, errors.New("división entre cero")
	}
	return a / b, nil
}

func raizEntera(n int) (int, error) {
	if n < 0 {
		return 0, fmt.Errorf("n no puede ser negativo: %d", n)
	}
	return int(math.Sqrt(float64(n))), nil
}

func main() {
	fmt.Println(dividir(10, 4))
	fmt.Println(dividir(1, 0))
	fmt.Println(raizEntera(50))
	fmt.Println(raizEntera(-4))
}
''',
  quiz=[
    ("¿Cómo señala una función Go que algo salió mal?",
     ["Lanza una excepción", "Devuelve un error como último valor", "Termina el programa", "Devuelve -1 siempre"], 1,
     "Por convención devuelve un `error` aparte; `nil` significa éxito."),
    ("¿Con qué se comprueba un error?",
     ["try / catch", "if err != nil", "if err == 0", "on error"], 1,
     "`if err != nil { ... }` es el patrón más repetido del lenguaje."),
    ("Si `f()` devuelve `(int, error)` y solo te importa el error, ¿cómo descartas el número?",
     ["`err := f()`", "`_, err := f()`", "`nil, err := f()`", "`int _, err := f()`"], 1,
     "Hay que recibir todos los valores; `_` descarta el que no usas."),
  ])

L(week=4, id="4.2", title="Strings, runes y strconv",
  ideas=[
    "Un `string` es una secuencia de **bytes UTF-8** e inmutable. `len(\"ñ\")` da `2`: cuenta bytes, no letras.",
    "Para trabajar con letras convierte a `[]rune`: `[]rune(\"canción\")` tiene 7 elementos. `string(runas)` vuelve al texto.",
    "El paquete `strings` trae `Split`, `Join`, `TrimSpace`, `Contains`, `ToUpper`, `Repeat`, `Fields`, `Replace`...",
    "`strconv.Atoi` y `strconv.Itoa` convierten entre texto y entero; `Atoi` devuelve un `error` si el texto no es número.",
  ],
  code=r'''package main

import (
	"fmt"
	"strconv"
	"strings"
)

func main() {
	s := "canción"
	fmt.Println(len(s), len([]rune(s)))
	fmt.Println(strings.ToUpper(s), strings.Contains(s, "ció"))
	partes := strings.Split("a,b,c", ",")
	fmt.Println(partes, strings.Join(partes, "-"))
	n, err := strconv.Atoi("123")
	fmt.Println(n+1, err)
	_, err = strconv.Atoi("abc")
	fmt.Println(err)
}
''',
  exercise="Escribe `func sumaCSV(texto string) (int, error)` que sume los enteros de un texto separado por comas (puede haber espacios: `\"1, 2, 3\"` da 6) y devuelva el error de `strconv` si algún trozo no es número. Escribe también `func invertir(s string) string` que invierta un texto respetando tildes (usa runes).",
  solution=r'''package main

import (
	"fmt"
	"strconv"
	"strings"
)

func sumaCSV(texto string) (int, error) {
	total := 0
	for _, parte := range strings.Split(texto, ",") {
		n, err := strconv.Atoi(strings.TrimSpace(parte))
		if err != nil {
			return 0, err
		}
		total += n
	}
	return total, nil
}

func invertir(s string) string {
	r := []rune(s)
	for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {
		r[i], r[j] = r[j], r[i]
	}
	return string(r)
}

func main() {
	fmt.Println(sumaCSV("1, 2, 3"))
	fmt.Println(sumaCSV("4,x"))
	fmt.Println(invertir("canción"))
}
''',
  quiz=[
    ("¿Cuánto da `len(\"ñ\")` en Go?",
     ["1", "2", "0", "Error"], 1,
     "`len` cuenta bytes; la `ñ` ocupa 2 bytes en UTF-8. Con `[]rune` cuentas letras."),
    ("¿Qué devuelve `strconv.Atoi(\"abc\")`?",
     ["0 y un error", "Un pánico", "-1", "nil"], 0,
     "Devuelve `0` y un error que explica que no pudo convertir."),
    ("¿Qué imprime `fmt.Println(len(\"añ\"), len([]rune(\"añ\")))`?",
     ["2 2", "3 2", "3 3", "2 3"], 1,
     "`ñ` ocupa 2 bytes en UTF-8: el texto pesa 3 bytes pero tiene 2 runes."),
  ])

# ---------------------------------------------------------------- SEMANA 5
L(week=5, id="5.1", title="Structs y métodos",
  ideas=[
    "Un `struct` agrupa campos: `type Persona struct { Nombre string; Edad int }`. Go no tiene clases; los structs y los métodos cumplen ese papel.",
    "Se crea con un literal: `Persona{Nombre: \"Ana\", Edad: 25}`. Se accede con punto: `p.Nombre`. Los campos no inicializados quedan en su valor cero.",
    "Un **método** es una función con receptor: `func (p Persona) Saludar() string { ... }` y se llama `p.Saludar()`.",
    "Los nombres con mayúscula inicial son públicos (exportados) fuera del paquete; con minúscula, privados.",
  ],
  code=r'''package main

import "fmt"

type Persona struct {
	Nombre string
	Edad   int
}

func (p Persona) Saludar() string {
	return fmt.Sprintf("Hola, soy %s y tengo %d años", p.Nombre, p.Edad)
}

func main() {
	p := Persona{Nombre: "Ana", Edad: 25}
	fmt.Println(p.Saludar())
	fmt.Printf("%+v\n", p)
}
''',
  exercise="Define `type Rectangulo struct { Ancho, Alto float64 }` con los métodos `Area() float64`, `Perimetro() float64` y `EsCuadrado() bool`. Usa receptores por valor. En `main` crea dos rectángulos e imprime sus resultados.",
  solution=r'''package main

import "fmt"

type Rectangulo struct {
	Ancho, Alto float64
}

func (r Rectangulo) Area() float64 {
	return r.Ancho * r.Alto
}

func (r Rectangulo) Perimetro() float64 {
	return 2 * (r.Ancho + r.Alto)
}

func (r Rectangulo) EsCuadrado() bool {
	return r.Ancho == r.Alto
}

func main() {
	a := Rectangulo{Ancho: 3, Alto: 4}
	b := Rectangulo{Ancho: 5, Alto: 5}
	fmt.Println(a.Area(), a.Perimetro(), a.EsCuadrado())
	fmt.Println(b.Area(), b.Perimetro(), b.EsCuadrado())
}
''',
  quiz=[
    ("¿Tiene Go clases?",
     ["Sí, con la palabra class", "No: usa structs con métodos", "Solo con genéricos", "Solo en la librería estándar"], 1,
     "Go usa `struct` y métodos; no hay herencia de clases."),
    ("¿Qué hace público a un campo o función?",
     ["La palabra public", "Empezar con mayúscula", "Escribirlo en un archivo aparte", "Nada: todo es público"], 1,
     "Exportado = nombre con mayúscula inicial."),
    ("¿Qué imprime `p := P{1}; p.Sube(); fmt.Println(p.N)` si `func (p P) Sube() { p.N++ }`?",
     ["2", "1", "0", "No compila"], 1,
     "El receptor por valor recibe una **copia**: el `p` original no cambia."),
  ])

L(week=5, id="5.2", title="Punteros",
  ideas=[
    "Go pasa **copias**: al llamar una función con un `int` o un struct, ella recibe una copia y no cambia el original.",
    "Un puntero guarda la dirección de un valor. `&x` obtiene la dirección y el tipo \"puntero a T\" se escribe con una estrella delante de T. Para leer o cambiar el valor apuntado se usa el operador de desreferencia delante del puntero.",
    "Con structs no hace falta desreferenciar a mano: `p.Campo` funciona igual con `p` valor o puntero.",
    "Un método con **receptor puntero** (`func (c *Cuenta) Depositar(...)`) puede modificar el struct. Un puntero sin inicializar vale `nil` y usarlo provoca un pánico.",
  ],
  code=r'''package main

import "fmt"

func duplicarMal(n int) { n = n * 2 }
func duplicar(n *int)   { *n = *n * 2 }

type Contador struct{ Total int }

func (c *Contador) Sumar() { c.Total++ }

func main() {
	x := 5
	duplicarMal(x)
	fmt.Println(x)
	duplicar(&x)
	fmt.Println(x)

	c := Contador{}
	c.Sumar()
	c.Sumar()
	fmt.Println(c.Total)
}
''',
  exercise="Define `type Cuenta struct { Titular string; Saldo float64 }` con los métodos `Depositar(monto float64)` y `Retirar(monto float64) bool` (receptor puntero; retirar devuelve `false` y no cambia nada si no alcanza el saldo). Escribe también `func duplicar(n *int)` que duplique el entero apuntado.",
  solution=r'''package main

import "fmt"

type Cuenta struct {
	Titular string
	Saldo   float64
}

func (c *Cuenta) Depositar(monto float64) {
	c.Saldo += monto
}

func (c *Cuenta) Retirar(monto float64) bool {
	if monto > c.Saldo {
		return false
	}
	c.Saldo -= monto
	return true
}

func duplicar(n *int) {
	*n = *n * 2
}

func main() {
	c := &Cuenta{Titular: "Ana", Saldo: 100}
	c.Depositar(50)
	fmt.Println(c.Retirar(500), c.Retirar(30), c.Saldo)
	x := 4
	duplicar(&x)
	fmt.Println(x)
}
''',
  quiz=[
    ("¿Qué recibe una función cuando le pasas un `int`?",
     ["La variable original", "Una copia", "Un puntero", "Una referencia mágica"], 1,
     "Go pasa por valor: una copia. Para modificar, pasa un puntero."),
    ("¿Qué obtiene `&x`?",
     ["El valor de x", "La dirección de x", "El tipo de x", "Una copia de x"], 1,
     "`&` da la dirección de memoria, o sea un puntero a x."),
    ("¿Qué ocurre si un método con receptor puntero escribe un campo y lo llamas sobre un puntero `nil`?",
     ["Crea el struct solo", "Se ignora la escritura", "Pánico: nil pointer dereference", "No compila"], 2,
     "Un puntero `nil` no apunta a nada: escribir por él provoca un pánico en ejecución."),
  ])

# ---------------------------------------------------------------- SEMANA 6
L(week=6, id="6.1", title="Interfaces",
  ideas=[
    "Una interfaz es un conjunto de métodos: `type Figura interface { Area() float64 }`.",
    "En Go se cumple **implícitamente**: si un tipo tiene los métodos, ya implementa la interfaz. No hay palabra `implements`.",
    "Así escribes código genérico: una función que recibe `Figura` funciona con círculos, cuadrados y lo que inventes después.",
    "`any` (o `interface{}`) acepta cualquier valor. Con `v, ok := x.(Circulo)` compruebas el tipo concreto sin riesgo de pánico.",
  ],
  code=r'''package main

import (
	"fmt"
	"math"
)

type Figura interface {
	Area() float64
}

type Circulo struct{ Radio float64 }
type Cuadrado struct{ Lado float64 }

func (c Circulo) Area() float64  { return math.Pi * c.Radio * c.Radio }
func (c Cuadrado) Area() float64 { return c.Lado * c.Lado }

func main() {
	figuras := []Figura{Circulo{Radio: 1}, Cuadrado{Lado: 2}}
	for _, f := range figuras {
		fmt.Printf("%T con área %.2f\n", f, f.Area())
	}
}
''',
  exercise="Define la interfaz `Figura` (método `Area() float64`), los tipos `Circulo` (campo `Radio`) y `Cuadrado` (campo `Lado`) con receptores por valor, y `func SumaAreas(figuras []Figura) float64`. Usa `math.Pi`.",
  solution=r'''package main

import (
	"fmt"
	"math"
)

type Figura interface {
	Area() float64
}

type Circulo struct{ Radio float64 }
type Cuadrado struct{ Lado float64 }

func (c Circulo) Area() float64 {
	return math.Pi * c.Radio * c.Radio
}

func (c Cuadrado) Area() float64 {
	return c.Lado * c.Lado
}

func SumaAreas(figuras []Figura) float64 {
	total := 0.0
	for _, f := range figuras {
		total += f.Area()
	}
	return total
}

func main() {
	fmt.Printf("%.2f\n", SumaAreas([]Figura{Circulo{Radio: 1}, Cuadrado{Lado: 2}}))
}
''',
  quiz=[
    ("¿Cómo declara un tipo que implementa una interfaz?",
     ["Con implements", "Con extends", "No lo declara: basta con tener los métodos", "Con un decorador"], 2,
     "Las interfaces de Go se satisfacen de forma implícita."),
    ("¿Qué es `any`?",
     ["Un alias de interface{}", "Un tipo numérico", "Una palabra reservada para bucles", "Un paquete"], 0,
     "`any` es otro nombre para `interface{}`: cualquier valor."),
    ("Si `Area()` de `Circulo` tiene receptor puntero (`func (c *Circulo) Area()`), ¿qué pasa con `var f Figura = Circulo{1}`?",
     ["Compila bien", "Error: `Circulo` (valor) no implementa `Figura`", "Pánico al ejecutar", "Go toma la dirección solo"], 1,
     "Los métodos con receptor puntero pertenecen al puntero: habría que escribir `&Circulo{1}`."),
  ])

L(week=6, id="6.2", title="Errores idiomáticos: envolver y comparar",
  ideas=[
    "Un **error centinela** es una variable global: `var ErrSaldoInsuficiente = errors.New(\"saldo insuficiente\")`. Quien llama puede reconocerlo.",
    "Para añadir contexto sin perder el error original, **envuélvelo** con `%w`: `fmt.Errorf(\"retirar %v: %w\", monto, ErrSaldoInsuficiente)`.",
    "`errors.Is(err, ErrX)` busca el error dentro de la cadena de envolturas. Nunca compares mensajes de texto.",
    "También puedes crear tus propios tipos de error: basta con un método `Error() string`. `errors.As` los recupera.",
  ],
  code=r'''package main

import (
	"errors"
	"fmt"
)

var ErrNoHayStock = errors.New("no hay stock")

func pedir(n int) error {
	if n > 5 {
		return fmt.Errorf("pedir %d unidades: %w", n, ErrNoHayStock)
	}
	return nil
}

func main() {
	err := pedir(9)
	fmt.Println(err)
	fmt.Println(errors.Is(err, ErrNoHayStock))
	fmt.Println(errors.Unwrap(err) == ErrNoHayStock)
}
''',
  exercise="Declara los errores `ErrSaldoInsuficiente` y `ErrMontoInvalido` y escribe `func retirar(saldo, monto float64) (float64, error)`: si el monto es 0 o negativo devuelve `ErrMontoInvalido`; si supera el saldo devuelve `ErrSaldoInsuficiente`; en ambos casos **envuelto** con `%w` y contexto; si todo va bien devuelve el saldo nuevo.",
  solution=r'''package main

import (
	"errors"
	"fmt"
)

var ErrSaldoInsuficiente = errors.New("saldo insuficiente")
var ErrMontoInvalido = errors.New("monto inválido")

func retirar(saldo, monto float64) (float64, error) {
	if monto <= 0 {
		return saldo, fmt.Errorf("retirar %v: %w", monto, ErrMontoInvalido)
	}
	if monto > saldo {
		return saldo, fmt.Errorf("retirar %v de %v: %w", monto, saldo, ErrSaldoInsuficiente)
	}
	return saldo - monto, nil
}

func main() {
	fmt.Println(retirar(100, 30))
	_, err := retirar(100, 500)
	fmt.Println(err, errors.Is(err, ErrSaldoInsuficiente))
}
''',
  quiz=[
    ("¿Qué verbo de `fmt.Errorf` envuelve un error?",
     ["%v", "%s", "%w", "%e"], 2,
     "`%w` conserva el error original para que `errors.Is` lo encuentre."),
    ("¿Cómo compruebas si un error es (o contiene) `ErrX`?",
     ["err == ErrX siempre", "err.Error() == \"x\"", "errors.Is(err, ErrX)", "err.is(ErrX)"], 2,
     "`errors.Is` recorre la cadena de errores envueltos."),
    ("Con `err := fmt.Errorf(\"cargar: %v\", ErrX)`, ¿qué da `errors.Is(err, ErrX)`?",
     ["true", "false", "Pánico", "Depende del mensaje"], 1,
     "`%v` solo copia el texto; únicamente `%w` conserva el error original dentro de la cadena."),
  ])

# ---------------------------------------------------------------- SEMANA 7
L(week=7, id="7.1", title="Goroutines y canales",
  ideas=[
    "Una **goroutine** es una función que corre al mismo tiempo que las demás: `go miFuncion()`. Son baratísimas; puedes lanzar miles.",
    "`sync.WaitGroup` espera a que terminen: `wg.Add(1)` antes de lanzar, `defer wg.Done()` dentro, `wg.Wait()` al final.",
    "Un **canal** (`chan int`) pasa valores entre goroutines. `ch <- v` envía, `v := <-ch` recibe, `close(ch)` avisa que ya no habrá más, y `for v := range ch` los recibe todos.",
    "Para resultados **deterministas** no dependas de quién termina primero: guarda cada resultado en su propia posición (`res[i]`) o ordena al final.",
  ],
  code=r'''package main

import (
	"fmt"
	"sync"
)

func main() {
	var wg sync.WaitGroup
	res := make([]int, 4)
	for i := 0; i < 4; i++ {
		wg.Add(1)
		go func(i int) {
			defer wg.Done()
			res[i] = i * i
		}(i)
	}
	wg.Wait()
	fmt.Println(res)

	ch := make(chan string)
	go func() {
		ch <- "mensaje desde otra goroutine"
	}()
	fmt.Println(<-ch)
}
''',
  exercise="Escribe `func sumarEnParalelo(trozos [][]int) []int`: lanza una goroutine por trozo, cada una suma el suyo y guarda el resultado en su posición (usa `sync.WaitGroup`); devuelve las sumas en orden. Escribe también `func cuadradosCanal(n int) []int`: una goroutine envía por un canal los cuadrados de 1 a n y cierra el canal; la función los recibe y los devuelve en un slice.",
  solution=r'''package main

import (
	"fmt"
	"sync"
)

func sumarEnParalelo(trozos [][]int) []int {
	res := make([]int, len(trozos))
	var wg sync.WaitGroup
	for i, t := range trozos {
		wg.Add(1)
		go func(i int, t []int) {
			defer wg.Done()
			s := 0
			for _, n := range t {
				s += n
			}
			res[i] = s
		}(i, t)
	}
	wg.Wait()
	return res
}

func cuadradosCanal(n int) []int {
	ch := make(chan int)
	go func() {
		defer close(ch)
		for i := 1; i <= n; i++ {
			ch <- i * i
		}
	}()
	var out []int
	for v := range ch {
		out = append(out, v)
	}
	return out
}

func main() {
	fmt.Println(sumarEnParalelo([][]int{{1, 2, 3}, {4, 5}, {}}))
	fmt.Println(cuadradosCanal(5))
}
''',
  quiz=[
    ("¿Cómo lanzas una goroutine?",
     ["async f()", "go f()", "thread f()", "spawn f()"], 1,
     "Basta con anteponer `go` a la llamada."),
    ("¿Para qué sirve `wg.Wait()`?",
     ["Para dormir el programa", "Para esperar a que todas las goroutines llamen a Done", "Para cerrar un canal", "Para crear una goroutine"], 1,
     "Bloquea hasta que el contador del `WaitGroup` llega a cero."),
    ("¿Qué pasa con `ch := make(chan int); ch <- 1` si nadie recibe de `ch`?",
     ["Se guarda para después", "Se descarta el valor", "Se bloquea para siempre (deadlock)", "Devuelve un error"], 2,
     "Un canal sin búfer espera a un receptor; sin él, el programa se bloquea."),
  ])

L(week=7, id="7.2", title="JSON con encoding/json",
  ideas=[
    "`encoding/json` viene en la librería estándar. `json.Marshal(v)` convierte un valor Go en JSON (`[]byte`) y `json.Unmarshal(datos, &v)` hace lo contrario.",
    "Solo se convierten los campos **exportados** (con mayúscula). Con una etiqueta `json` al lado del campo controlas el nombre que sale en el JSON (mira el ejemplo).",
    "`Unmarshal` necesita un **puntero** al destino y devuelve un `error` si el JSON es inválido: compruébalo siempre.",
    "`json.MarshalIndent(v, \"\", \"  \")` produce JSON con sangría, útil para mostrar.",
  ],
  code=r'''package main

import (
	"encoding/json"
	"fmt"
)

type Usuario struct {
	Nombre string `json:"nombre"`
	Edad   int    `json:"edad"`
}

func main() {
	u := Usuario{Nombre: "Ana", Edad: 25}
	b, _ := json.Marshal(u)
	fmt.Println(string(b))

	var v Usuario
	err := json.Unmarshal([]byte(`{"nombre":"Luis","edad":30}`), &v)
	fmt.Println(v, err)
	fmt.Println(json.Unmarshal([]byte(`{nombre:`), &v) != nil)
}
''',
  exercise="Define `type Producto struct` con los campos `Nombre string`, `Precio float64` y `Stock int` (etiquetas JSON en minúscula: `nombre`, `precio`, `stock`). Escribe `func aJSON(p Producto) (string, error)` y `func deJSON(texto string) (Producto, error)`.",
  solution=r'''package main

import (
	"encoding/json"
	"fmt"
)

type Producto struct {
	Nombre string  `json:"nombre"`
	Precio float64 `json:"precio"`
	Stock  int     `json:"stock"`
}

func aJSON(p Producto) (string, error) {
	b, err := json.Marshal(p)
	if err != nil {
		return "", err
	}
	return string(b), nil
}

func deJSON(texto string) (Producto, error) {
	var p Producto
	err := json.Unmarshal([]byte(texto), &p)
	return p, err
}

func main() {
	s, _ := aJSON(Producto{Nombre: "Té", Precio: 2.5, Stock: 10})
	fmt.Println(s)
	fmt.Println(deJSON(s))
}
''',
  quiz=[
    ("¿Por qué los campos de un struct para JSON empiezan con mayúscula?",
     ["Por estilo", "Solo los exportados se convierten", "Lo pide el compilador siempre", "Para ahorrar memoria"], 1,
     "`encoding/json` solo ve campos exportados."),
    ("¿Qué le pasas a `json.Unmarshal` como destino?",
     ["El valor", "Un puntero al valor", "Un string", "Nada"], 1,
     "Necesita `&variable` para poder rellenarla."),
    ("¿Qué hace `json.Marshal` con un campo `edad int` en minúscula y sin etiqueta?",
     ["Lo escribe como `edad`", "Lo escribe como `Edad`", "No lo incluye", "Devuelve un error"], 2,
     "Los campos no exportados (minúscula) se ignoran: el JSON sale sin ellos."),
  ])

# ---------------------------------------------------------------- SEMANA 8
L(week=8, id="8.1", title="Un handler HTTP simulado",
  ideas=[
    "Un backend en Go recibe un **método** (`GET`, `POST`...), una **ruta** (`/productos`) y a veces un **cuerpo** JSON, y responde con un **código** (200, 201, 400, 404...) y un cuerpo.",
    "Aquí lo simulamos sin abrir puertos: una función `Manejar(metodo, ruta, cuerpo string) (int, string)`. Es la misma lógica que pondrías dentro de un `http.HandlerFunc`.",
    "Un `switch` sobre la ruta y otro sobre el método bastan para enrutar. Códigos típicos: 200 OK, 201 creado, 400 petición inválida, 404 no encontrado, 405 método no permitido, 422 datos incorrectos.",
    "Probar un handler como función pura es la forma más rápida de testear una API.",
  ],
  code=r'''package main

import "fmt"

func Manejar(metodo, ruta, cuerpo string) (int, string) {
	switch ruta {
	case "/ping":
		if metodo != "GET" {
			return 405, `{"error":"método no permitido"}`
		}
		return 200, `{"mensaje":"pong"}`
	}
	return 404, `{"error":"no encontrado"}`
}

func main() {
	fmt.Println(Manejar("GET", "/ping", ""))
	fmt.Println(Manejar("POST", "/ping", ""))
	fmt.Println(Manejar("GET", "/otra", ""))
}
''',
  exercise="Implementa `func Manejar(metodo, ruta, cuerpo string) (int, string)` con estas reglas: `GET /saludo` → 200 y `{\"mensaje\":\"hola\"}`. `GET /productos` → 200 y `[{\"id\":1,\"nombre\":\"Teclado\"},{\"id\":2,\"nombre\":\"Mouse\"}]`. `POST /productos` con cuerpo `{\"nombre\":\"Cable\"}` → 201 y `{\"id\":3,\"nombre\":\"Cable\"}`; si el cuerpo no es JSON válido → 400 y `{\"error\":\"json inválido\"}`; si el nombre está vacío → 422 y `{\"error\":\"nombre requerido\"}`. Otro método en una ruta conocida → 405 y `{\"error\":\"método no permitido\"}`. Ruta desconocida → 404 y `{\"error\":\"no encontrado\"}`. Usa `encoding/json`.",
  solution=r'''package main

import (
	"encoding/json"
	"fmt"
	"strings"
)

type producto struct {
	ID     int    `json:"id"`
	Nombre string `json:"nombre"`
}

func aJSON(v any) string {
	b, _ := json.Marshal(v)
	return string(b)
}

func fallo(codigo int, msg string) (int, string) {
	return codigo, aJSON(map[string]string{"error": msg})
}

func Manejar(metodo, ruta, cuerpo string) (int, string) {
	switch ruta {
	case "/saludo":
		if metodo != "GET" {
			return fallo(405, "método no permitido")
		}
		return 200, aJSON(map[string]string{"mensaje": "hola"})
	case "/productos":
		switch metodo {
		case "GET":
			return 200, aJSON([]producto{{1, "Teclado"}, {2, "Mouse"}})
		case "POST":
			var p producto
			if err := json.Unmarshal([]byte(cuerpo), &p); err != nil {
				return fallo(400, "json inválido")
			}
			if strings.TrimSpace(p.Nombre) == "" {
				return fallo(422, "nombre requerido")
			}
			p.ID = 3
			return 201, aJSON(p)
		default:
			return fallo(405, "método no permitido")
		}
	}
	return fallo(404, "no encontrado")
}

func main() {
	fmt.Println(Manejar("GET", "/saludo", ""))
	fmt.Println(Manejar("POST", "/productos", `{"nombre":"Cable"}`))
	fmt.Println(Manejar("DELETE", "/productos", ""))
}
''',
  quiz=[
    ("¿Qué código HTTP indica que algo se creó?",
     ["200", "201", "301", "404"], 1,
     "201 Created es la respuesta típica de un `POST` que crea un recurso."),
    ("¿Qué código usas para una ruta que no existe?",
     ["400", "401", "404", "500"], 2,
     "404 Not Found."),
    ("Un `POST` con JSON válido pero `{\"nombre\":\"\"}` se responde mejor con:",
     ["400 Bad Request", "404 Not Found", "422 Unprocessable Entity", "500 Internal Server Error"], 2,
     "El JSON se entiende, pero los datos no cumplen las reglas: 422. El 400 es para el cuerpo ilegible."),
  ])

L(week=8, id="8.2", title="Genéricos",
  ideas=[
    "Desde Go 1.18 puedes escribir funciones **genéricas**: `func Filtrar[T any](xs []T, f func(T) bool) []T`. `T` es un tipo que se decide al llamar.",
    "Las restricciones dicen qué tipos valen: `any` acepta todo; `cmp.Ordered` acepta números y strings (se pueden comparar con `<`).",
    "Casi nunca escribes el tipo al llamar: Go lo **infiere** de los argumentos.",
    "Los genéricos son útiles para utilidades de colecciones (filtrar, mapear, máximo). Para todo lo demás, una interfaz suele bastar.",
  ],
  code=r'''package main

import (
	"cmp"
	"fmt"
)

func Maximo[T cmp.Ordered](xs []T) T {
	m := xs[0]
	for _, x := range xs {
		if x > m {
			m = x
		}
	}
	return m
}

func main() {
	fmt.Println(Maximo([]int{3, 9, 2}))
	fmt.Println(Maximo([]string{"pera", "uva", "kiwi"}))
}
''',
  exercise="Escribe tres funciones genéricas: `Filtrar[T any](xs []T, f func(T) bool) []T`, `Mapear[T, U any](xs []T, f func(T) U) []U` y `Maximo[T cmp.Ordered](xs []T) T` (asume que el slice no está vacío). Pruébalas en `main`.",
  solution=r'''package main

import (
	"cmp"
	"fmt"
)

func Filtrar[T any](xs []T, f func(T) bool) []T {
	var out []T
	for _, x := range xs {
		if f(x) {
			out = append(out, x)
		}
	}
	return out
}

func Mapear[T, U any](xs []T, f func(T) U) []U {
	out := make([]U, 0, len(xs))
	for _, x := range xs {
		out = append(out, f(x))
	}
	return out
}

func Maximo[T cmp.Ordered](xs []T) T {
	m := xs[0]
	for _, x := range xs {
		if x > m {
			m = x
		}
	}
	return m
}

func main() {
	pares := Filtrar([]int{1, 2, 3, 4}, func(n int) bool { return n%2 == 0 })
	fmt.Println(pares)
	fmt.Println(Mapear([]int{1, 2, 3}, func(n int) string { return fmt.Sprint(n * 10) }))
	fmt.Println(Maximo([]float64{1.5, 9.25, 3}))
}
''',
  quiz=[
    ("¿Qué significa `[T any]` en una función?",
     ["T es una variable", "T es un tipo que se decide al llamar", "T es un paquete", "T es un error"], 1,
     "Es un parámetro de tipo: la función sirve para varios tipos."),
    ("¿Qué restricción permite usar `<` y `>`?",
     ["any", "comparable", "cmp.Ordered", "error"], 2,
     "`cmp.Ordered` agrupa números y strings, que se pueden ordenar."),
    ("¿Por qué no compila `func Max[T any](a, b T) T { if a > b { return a }; return b }`?",
     ["`any` no garantiza que `T` se pueda comparar con `>`", "Falta un segundo parámetro de tipo", "Los genéricos no pueden devolver `T`", "`if` no admite `>` con genéricos"], 0,
     "Hay que restringir `T` con `cmp.Ordered` para poder usar `>`."),
  ])

L(week=8, id="8.3", title="Proyecto final: gestor de tareas",
  ideas=[
    "Vas a juntar todo: structs, métodos con puntero, slices, errores y JSON en un pequeño servicio de tareas, listo para colgarle una API.",
    "Define `type Tarea struct` con `ID int`, `Titulo string` y `Hecha bool` (etiquetas JSON `id`, `titulo`, `hecha`) y `type Almacen struct` que guarda las tareas.",
    "Métodos del almacén: `Agregar`, `Completar`, `Pendientes` y `ExportarJSON`. Los ids empiezan en 1 y crecen de uno en uno.",
    "Los errores son parte del diseño: título vacío y id inexistente deben devolver un `error`, no hacer pánico.",
  ],
  code=r'''package main

import "fmt"

type Tarea struct {
	ID     int
	Titulo string
	Hecha  bool
}

type Almacen struct {
	tareas []Tarea
}

func NuevoAlmacen() *Almacen {
	return &Almacen{}
}

func (a *Almacen) Agregar(titulo string) Tarea {
	t := Tarea{ID: len(a.tareas) + 1, Titulo: titulo}
	a.tareas = append(a.tareas, t)
	return t
}

func main() {
	a := NuevoAlmacen()
	fmt.Println(a.Agregar("Aprender Go"))
	fmt.Println(len(a.tareas))
}
''',
  exercise="Implementa `NuevoAlmacen() *Almacen` y estos métodos con receptor puntero: `Agregar(titulo string) (Tarea, error)` (error si el título está vacío o solo espacios; ids desde 1), `Completar(id int) error` (error si no existe), `Pendientes() []Tarea` (las no hechas, en orden de id) y `ExportarJSON() (string, error)` (todas las tareas como arreglo JSON). Usa los nombres exactos de campos `ID`, `Titulo`, `Hecha`.",
  solution=r'''package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"strings"
)

type Tarea struct {
	ID     int    `json:"id"`
	Titulo string `json:"titulo"`
	Hecha  bool   `json:"hecha"`
}

type Almacen struct {
	tareas []Tarea
}

func NuevoAlmacen() *Almacen {
	return &Almacen{}
}

func (a *Almacen) Agregar(titulo string) (Tarea, error) {
	titulo = strings.TrimSpace(titulo)
	if titulo == "" {
		return Tarea{}, errors.New("el título no puede estar vacío")
	}
	t := Tarea{ID: len(a.tareas) + 1, Titulo: titulo}
	a.tareas = append(a.tareas, t)
	return t, nil
}

func (a *Almacen) Completar(id int) error {
	for i := range a.tareas {
		if a.tareas[i].ID == id {
			a.tareas[i].Hecha = true
			return nil
		}
	}
	return fmt.Errorf("no existe la tarea %d", id)
}

func (a *Almacen) Pendientes() []Tarea {
	var out []Tarea
	for _, t := range a.tareas {
		if !t.Hecha {
			out = append(out, t)
		}
	}
	return out
}

func (a *Almacen) ExportarJSON() (string, error) {
	lista := a.tareas
	if lista == nil {
		lista = []Tarea{}
	}
	b, err := json.Marshal(lista)
	return string(b), err
}

func main() {
	a := NuevoAlmacen()
	a.Agregar("Estudiar Go")
	a.Agregar("Hacer un backend")
	a.Completar(1)
	fmt.Println(a.Pendientes())
	fmt.Println(a.ExportarJSON())
}
''',
  quiz=[
    ("¿Por qué `Agregar` usa receptor puntero?",
     ["Por estilo", "Para poder modificar el almacén", "Para que sea público", "Porque devuelve un error"], 1,
     "Con receptor por valor se modificaría una copia y el almacén original no cambiaría."),
    ("Si pides completar un id que no existe, lo correcto es...",
     ["Hacer panic", "Ignorarlo en silencio", "Devolver un error", "Crear la tarea"], 2,
     "Los fallos esperables se devuelven como `error` para que quien llama decida."),
    ("¿Qué da `json.Marshal` de un slice `nil` de `Tarea`?",
     ["`[]`", "`null`", "`{}`", "Un error"], 1,
     "Un slice `nil` se codifica como `null`; para obtener `[]` hay que partir de un slice vacío no nulo."),
  ])
