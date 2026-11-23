# -*- coding: utf-8 -*-
# Desafíos de la semana (uno por semana, D1-D8): más difíciles que cualquier misión de su semana, cronometrados y sin
# pistas ni solución visible. Sus pruebas están en tests.py → TESTS["D1"]… (la mayoría ocultas 🔒).

CHALLENGES = [
    dict(id="D1", week=1, minutes=15, attempts=3, min_grade=8,
         title="Jefe final: la cuenta regresiva del cohete",
         statement=r"""El cohete **Calcetín-1** despega dentro de una cantidad de segundos y el centro de control necesita un reloj legible.

Lee de la entrada (una línea) un entero `s >= 0` de segundos e imprime **exactamente dos líneas**:

1. `<d> d <h> h <m> m <s> s`: el tiempo descompuesto en días, horas, minutos y segundos, usando el máximo posible de cada unidad (por ejemplo, `3661` es `0 d 1 h 1 m 1 s`).
2. `Minutos totales: <x>`: la misma cantidad en minutos con **2 decimales** (`90` → `Minutos totales: 1.50`).

Si la línea no es un entero o es negativo, imprime solo `Inválido`. Se prueba con muchas entradas, incluido el 0.""",
         starter=r"""package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	s, err := strconv.Atoi(strings.TrimSpace(sc.Text()))
	// Tu cuenta regresiva aquí
	_, _ = s, err
	fmt.Println()
}
""",
         stdin="3661\n",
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
	sc.Scan()
	s, err := strconv.Atoi(strings.TrimSpace(sc.Text()))
	if err != nil || s < 0 {
		fmt.Println("Inválido")
		return
	}
	fmt.Printf("%d d %d h %d m %d s\n", s/86400, s%86400/3600, s%3600/60, s%60)
	fmt.Printf("Minutos totales: %.2f\n", float64(s)/60)
}
'''),
    dict(id="D2", week=2, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el dragón de Collatz",
         statement=r"""Un dragón guarda un número `n` y se aburre con este juego: si el número es **par** lo divide entre 2; si es **impar** lo multiplica por 3 y le suma 1; y repite hasta llegar a **1**. Se dice que siempre termina... pero nadie lo ha demostrado.

Lee `n` de la entrada e imprime **tres líneas**:

- `Pasos: <k>`: cuántas veces aplicó la regla hasta llegar a 1.
- `Máximo: <m>`: el valor más grande que apareció en el camino (contando `n`).
- `Pares: <p>`: cuántas veces el número era par (cuando se dividió).

Si `n` no es un entero mayor o igual que 1, imprime solo `Inválido`. Para `n = 1`: `Pasos: 0`, `Máximo: 1`, `Pares: 0`.""",
         starter=r"""package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	n, err := strconv.Atoi(strings.TrimSpace(sc.Text()))
	// Tu juego del dragón aquí
	_, _ = n, err
	fmt.Println()
}
""",
         stdin="6\n",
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
	sc.Scan()
	n, err := strconv.Atoi(strings.TrimSpace(sc.Text()))
	if err != nil || n < 1 {
		fmt.Println("Inválido")
		return
	}
	x, pasos, maximo, pares := n, 0, n, 0
	for x != 1 {
		if x%2 == 0 {
			pares++
			x /= 2
		} else {
			x = 3*x + 1
		}
		pasos++
		if x > maximo {
			maximo = x
		}
	}
	fmt.Println("Pasos:", pasos)
	fmt.Println("Máximo:", maximo)
	fmt.Println("Pares:", pares)
}
'''),
    dict(id="D3", week=3, minutes=20, attempts=3, min_grade=8,
         title="Jefe final: el mago de los pergaminos",
         statement=r"""El mago Arreglón tiene pergaminos con números y tres hechizos. Escríbelos **sin usar el paquete `sort`** (el mago es purista):

- `func fusionar(a, b []int) []int`: recibe dos slices ya ordenados de menor a mayor y devuelve un slice **nuevo**, también ordenado, con todos los elementos de ambos (los repetidos se conservan). Recórrelos con dos índices a la vez.
- `func rotar(xs []int, k int) []int`: devuelve un slice **nuevo** con los elementos desplazados `k` posiciones a la derecha (`rotar([]int{1, 2, 3, 4, 5}, 2)` da `[4 5 1 2 3]`). Con `k` negativo gira a la izquierda; `k` puede ser mayor que el largo y el slice puede estar vacío.
- `func repetidos(xs []int) []int`: devuelve los valores que aparecen **más de una vez**, cada uno una sola vez, en el orden de su primera aparición (`[4 1 4 2 1 4]` → `[4 1]`). Usa un `map`.

Ninguna función debe modificar los slices que recibe. Incluye un `func main()` (puede estar vacío).""",
         starter=r"""package main

func fusionar(a, b []int) []int {
	return nil
}

func rotar(xs []int, k int) []int {
	return nil
}

func repetidos(xs []int) []int {
	return nil
}

func main() {
}
""",
         solution=r'''package main

import "fmt"

func fusionar(a, b []int) []int {
	res := make([]int, 0, len(a)+len(b))
	i, j := 0, 0
	for i < len(a) && j < len(b) {
		if a[i] <= b[j] {
			res = append(res, a[i])
			i++
		} else {
			res = append(res, b[j])
			j++
		}
	}
	res = append(res, a[i:]...)
	res = append(res, b[j:]...)
	return res
}

func rotar(xs []int, k int) []int {
	n := len(xs)
	res := make([]int, n)
	if n == 0 {
		return res
	}
	k = ((k % n) + n) % n
	for i, v := range xs {
		res[(i+k)%n] = v
	}
	return res
}

func repetidos(xs []int) []int {
	cuenta := map[int]int{}
	for _, v := range xs {
		cuenta[v]++
	}
	res := []int{}
	visto := map[int]bool{}
	for _, v := range xs {
		if cuenta[v] > 1 && !visto[v] {
			visto[v] = true
			res = append(res, v)
		}
	}
	return res
}

func main() {
	fmt.Println(fusionar([]int{1, 3, 5}, []int{2, 4}))
	fmt.Println(rotar([]int{1, 2, 3, 4, 5}, 2))
	fmt.Println(repetidos([]int{4, 1, 4, 2, 1, 4}))
}
'''),
    dict(id="D4", week=4, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la calculadora del pirata",
         statement=r"""El pirata Barbacuenta calcula con **notación polaca inversa** (RPN): primero los números y después el operador. `3 4 +` es `3 + 4`; `5 1 2 + 4 * + 3 -` es `5 + (1 + 2) * 4 - 3`. Escribe:

- `func rpn(expr string) (int, error)`: separa la expresión por espacios y la evalúa con una pila de enteros. Operadores: `+ - * /`. En `a b -` el resultado es `a - b`; la división es entera (como la de Go) y los números pueden ser negativos (`-7`). Devuelve un **error** si hay un token que no es número ni operador, si faltan operandos para un operador, si divides entre cero, si la expresión está vacía o si al final no queda exactamente **un** valor en la pila.
- `func esPalindromo(s string) bool`: indica si el texto se lee igual al derecho y al revés **ignorando mayúsculas, espacios y signos** (solo cuentan letras y dígitos; las tildes no se normalizan: `á` y `a` son distintas). Usa runes. El texto vacío es palíndromo.

Incluye un `func main()` (puede estar vacío).""",
         starter=r"""package main

func rpn(expr string) (int, error) {
	return 0, nil
}

func esPalindromo(s string) bool {
	return false
}

func main() {
}
""",
         solution=r'''package main

import (
	"errors"
	"fmt"
	"strconv"
	"strings"
	"unicode"
)

func rpn(expr string) (int, error) {
	pila := []int{}
	for _, t := range strings.Fields(expr) {
		switch t {
		case "+", "-", "*", "/":
			if len(pila) < 2 {
				return 0, fmt.Errorf("faltan operandos para %s", t)
			}
			a, b := pila[len(pila)-2], pila[len(pila)-1]
			pila = pila[:len(pila)-2]
			var r int
			switch t {
			case "+":
				r = a + b
			case "-":
				r = a - b
			case "*":
				r = a * b
			default:
				if b == 0 {
					return 0, errors.New("división entre cero")
				}
				r = a / b
			}
			pila = append(pila, r)
		default:
			n, err := strconv.Atoi(t)
			if err != nil {
				return 0, fmt.Errorf("token inválido %q: %w", t, err)
			}
			pila = append(pila, n)
		}
	}
	if len(pila) != 1 {
		return 0, errors.New("expresión incompleta")
	}
	return pila[0], nil
}

func esPalindromo(s string) bool {
	var runas []rune
	for _, r := range strings.ToLower(s) {
		if unicode.IsLetter(r) || unicode.IsDigit(r) {
			runas = append(runas, r)
		}
	}
	for i, j := 0, len(runas)-1; i < j; i, j = i+1, j-1 {
		if runas[i] != runas[j] {
			return false
		}
	}
	return true
}

func main() {
	fmt.Println(rpn("5 1 2 + 4 * + 3 -"))
	fmt.Println(esPalindromo("Anita lava la tina"))
}
'''),
    dict(id="D5", week=5, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: el almacén del tendero gruñón",
         statement=r"""Don Gruñón vende piezas sueltas y se enoja con cualquier descuido. Escribe el tipo `Inventario` y estas funciones y métodos (receptor **puntero**; ya hay un tipo, no copies datos):

- `func NuevoInventario() *Inventario`
- `Agregar(nombre string, cantidad int) error`: suma unidades. El nombre se normaliza (sin espacios en los extremos y en minúsculas: `"  Tornillo "` es `tornillo`). Devuelve error si el nombre queda vacío o si `cantidad <= 0`; en ese caso no cambia nada.
- `Quitar(nombre string, cantidad int) error`: resta unidades. Error si la pieza no existe, si `cantidad <= 0` o si hay menos unidades de las pedidas (sin cambiar nada). Cuando una pieza llega a 0 **desaparece** del inventario.
- `Cantidad(nombre string) int`: unidades de la pieza (0 si no existe; también normaliza el nombre).
- `Total() int`: unidades de todas las piezas.
- `Nombres() []string`: los nombres de las piezas existentes en **orden alfabético**.

Cada inventario es independiente de los demás. Incluye un `func main()` (puede estar vacío).""",
         starter=r"""package main

type Inventario struct {
}

func NuevoInventario() *Inventario {
	return &Inventario{}
}

func main() {
}
""",
         solution=r'''package main

import (
	"errors"
	"fmt"
	"sort"
	"strings"
)

type Inventario struct {
	piezas map[string]int
}

func NuevoInventario() *Inventario {
	return &Inventario{piezas: map[string]int{}}
}

func normalizar(nombre string) string {
	return strings.ToLower(strings.TrimSpace(nombre))
}

func (inv *Inventario) Agregar(nombre string, cantidad int) error {
	n := normalizar(nombre)
	if n == "" {
		return errors.New("nombre vacío")
	}
	if cantidad <= 0 {
		return errors.New("cantidad inválida")
	}
	inv.piezas[n] += cantidad
	return nil
}

func (inv *Inventario) Quitar(nombre string, cantidad int) error {
	n := normalizar(nombre)
	actual, ok := inv.piezas[n]
	if !ok {
		return fmt.Errorf("no existe %q", n)
	}
	if cantidad <= 0 {
		return errors.New("cantidad inválida")
	}
	if cantidad > actual {
		return fmt.Errorf("solo hay %d de %s", actual, n)
	}
	if cantidad == actual {
		delete(inv.piezas, n)
	} else {
		inv.piezas[n] = actual - cantidad
	}
	return nil
}

func (inv *Inventario) Cantidad(nombre string) int {
	return inv.piezas[normalizar(nombre)]
}

func (inv *Inventario) Total() int {
	t := 0
	for _, c := range inv.piezas {
		t += c
	}
	return t
}

func (inv *Inventario) Nombres() []string {
	res := []string{}
	for n := range inv.piezas {
		res = append(res, n)
	}
	sort.Strings(res)
	return res
}

func main() {
	inv := NuevoInventario()
	inv.Agregar("Tornillo", 10)
	fmt.Println(inv.Cantidad("tornillo"), inv.Nombres())
}
'''),
    dict(id="D6", week=6, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la caja registradora con descuentos",
         statement=r"""La tienda **Todo a Mitad de Precio (o casi)** aplica descuentos en cadena. Define:

- `var ErrDescuentoInvalido` y `var ErrPrecioInvalido` (con `errors.New`).
- La interfaz `Descuento` con el método `Aplicar(precio float64) (float64, error)`.
- `type Porcentaje struct{ Valor float64 }`: rebaja ese porcentaje del precio (`Valor` de 0 a 100; fuera de ese rango devuelve `ErrDescuentoInvalido`).
- `type Fijo struct{ Monto float64 }`: resta esa cantidad, pero el precio **nunca baja de 0**; un `Monto` negativo devuelve `ErrDescuentoInvalido`.
- `type Redondeo struct{}`: deja el precio redondeado a 2 decimales (`math.Round`); nunca falla.
- `func Combinar(precio float64, ds []Descuento) (float64, error)`: aplica los descuentos **en orden** (el resultado de uno es la entrada del siguiente). Si `precio` es negativo devuelve `ErrPrecioInvalido`. Si un descuento falla, devuelve ese error **envuelto con `%w`** y un contexto que incluya `descuento N` (N empieza en 1) para que `errors.Is` siga reconociéndolo.

Todos los tipos usan receptor por valor. Incluye un `func main()` (puede estar vacío).""",
         starter=r"""package main

import "errors"

var ErrDescuentoInvalido = errors.New("descuento inválido")
var ErrPrecioInvalido = errors.New("precio inválido")

type Descuento interface {
	Aplicar(precio float64) (float64, error)
}

func main() {
}
""",
         solution=r'''package main

import (
	"errors"
	"fmt"
	"math"
)

var ErrDescuentoInvalido = errors.New("descuento inválido")
var ErrPrecioInvalido = errors.New("precio inválido")

type Descuento interface {
	Aplicar(precio float64) (float64, error)
}

type Porcentaje struct{ Valor float64 }

func (p Porcentaje) Aplicar(precio float64) (float64, error) {
	if p.Valor < 0 || p.Valor > 100 {
		return 0, ErrDescuentoInvalido
	}
	return precio * (1 - p.Valor/100), nil
}

type Fijo struct{ Monto float64 }

func (f Fijo) Aplicar(precio float64) (float64, error) {
	if f.Monto < 0 {
		return 0, ErrDescuentoInvalido
	}
	return math.Max(0, precio-f.Monto), nil
}

type Redondeo struct{}

func (Redondeo) Aplicar(precio float64) (float64, error) {
	return math.Round(precio*100) / 100, nil
}

func Combinar(precio float64, ds []Descuento) (float64, error) {
	if precio < 0 {
		return 0, ErrPrecioInvalido
	}
	for i, d := range ds {
		var err error
		precio, err = d.Aplicar(precio)
		if err != nil {
			return 0, fmt.Errorf("descuento %d: %w", i+1, err)
		}
	}
	return precio, nil
}

func main() {
	fmt.Println(Combinar(200, []Descuento{Porcentaje{10}, Fijo{30}}))
}
'''),
    dict(id="D7", week=7, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la fábrica de reportes",
         statement=r"""La directora necesita reportes rápidos de las notas y un grupo de obreros-goroutine para el trabajo pesado. Escribe:

- `func sumaCuadradosPares(nums []int, trabajadores int) int`: reparte los números entre `trabajadores` goroutines con un **canal de trabajos** y un **canal de resultados**; cada obrero eleva al cuadrado los números pares que recibe (los impares aportan 0). Devuelve la suma total. Si `trabajadores < 1`, usa 1. No debe quedar ninguna goroutine bloqueada ni dar resultados distintos entre ejecuciones.
- `type Alumno struct` con `Nombre string` y `Notas []float64` (etiquetas JSON `nombre` y `notas`) y `type Resumen struct` con `Nombre string`, `Promedio float64` y `Aprobado bool` (etiquetas `nombre`, `promedio` y `aprobado`).
- `func reporte(entrada string) (string, error)`: recibe un **arreglo JSON** de alumnos y devuelve un arreglo JSON de resúmenes. El promedio se redondea a 2 decimales (un alumno sin notas tiene promedio 0) y `aprobado` es `promedio >= 6`. Los resúmenes salen **ordenados** por promedio de mayor a menor y, en empate, por nombre alfabético. Una lista vacía da `[]` (no `null`). Si el JSON es inválido devuelve un error.

Incluye un `func main()` (puede estar vacío).""",
         starter=r"""package main

func sumaCuadradosPares(nums []int, trabajadores int) int {
	return 0
}

func main() {
}
""",
         solution=r'''package main

import (
	"encoding/json"
	"fmt"
	"math"
	"sort"
	"sync"
)

func sumaCuadradosPares(nums []int, trabajadores int) int {
	if trabajadores < 1 {
		trabajadores = 1
	}
	trabajos := make(chan int)
	resultados := make(chan int)
	var wg sync.WaitGroup
	for w := 0; w < trabajadores; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for n := range trabajos {
				if n%2 == 0 {
					resultados <- n * n
				} else {
					resultados <- 0
				}
			}
		}()
	}
	go func() {
		for _, n := range nums {
			trabajos <- n
		}
		close(trabajos)
	}()
	go func() {
		wg.Wait()
		close(resultados)
	}()
	total := 0
	for r := range resultados {
		total += r
	}
	return total
}

type Alumno struct {
	Nombre string    `json:"nombre"`
	Notas  []float64 `json:"notas"`
}

type Resumen struct {
	Nombre   string  `json:"nombre"`
	Promedio float64 `json:"promedio"`
	Aprobado bool    `json:"aprobado"`
}

func reporte(entrada string) (string, error) {
	var alumnos []Alumno
	if err := json.Unmarshal([]byte(entrada), &alumnos); err != nil {
		return "", err
	}
	res := []Resumen{}
	for _, a := range alumnos {
		prom := 0.0
		if len(a.Notas) > 0 {
			suma := 0.0
			for _, n := range a.Notas {
				suma += n
			}
			prom = math.Round(suma/float64(len(a.Notas))*100) / 100
		}
		res = append(res, Resumen{a.Nombre, prom, prom >= 6})
	}
	sort.Slice(res, func(i, j int) bool {
		if res[i].Promedio != res[j].Promedio {
			return res[i].Promedio > res[j].Promedio
		}
		return res[i].Nombre < res[j].Nombre
	})
	b, err := json.Marshal(res)
	if err != nil {
		return "", err
	}
	return string(b), nil
}

func main() {
	fmt.Println(sumaCuadradosPares([]int{1, 2, 3, 4}, 3))
	fmt.Println(reporte(`[{"nombre":"Ana","notas":[8,9]}]`))
}
'''),
    dict(id="D8", week=8, minutes=25, attempts=3, min_grade=8,
         title="Jefe final: la caché olvidadiza",
         statement=r"""El servidor de **Memoria de Pez** solo recuerda lo último que usó. Escribe una caché genérica **LRU** (la menos usada recientemente se olvida primero) y un utilitario:

- `type Cache[K comparable, V any] struct` y `func NuevoCache[K comparable, V any](capacidad int) *Cache[K, V]`.
- `Poner(clave K, valor V)`: guarda o actualiza el valor y lo marca como el **más reciente**. Si la caché ya está llena y la clave es nueva, primero olvida la clave menos reciente. Con `capacidad <= 0` no guarda nada.
- `Obtener(clave K) (V, bool)`: devuelve el valor y `true` (y lo marca como el más reciente) o el valor cero y `false` si no está.
- `Tamano() int`: cuántas claves guarda.
- `Claves() []K`: las claves de la **más reciente a la menos reciente**.
- `func Reducir[T, A any](xs []T, inicial A, f func(A, T) A) A`: va acumulando `f` sobre cada elemento (con una lista vacía devuelve `inicial`).

Incluye un `func main()` (puede estar vacío). Compatible con Go 1.21.""",
         starter=r"""package main

type Cache[K comparable, V any] struct {
}

func NuevoCache[K comparable, V any](capacidad int) *Cache[K, V] {
	return &Cache[K, V]{}
}

func main() {
}
""",
         solution=r'''package main

import "fmt"

type Cache[K comparable, V any] struct {
	capacidad int
	orden     []K // el último es el más reciente
	datos     map[K]V
}

func NuevoCache[K comparable, V any](capacidad int) *Cache[K, V] {
	return &Cache[K, V]{capacidad: capacidad, datos: map[K]V{}}
}

func (c *Cache[K, V]) tocar(k K) {
	for i, x := range c.orden {
		if x == k {
			c.orden = append(c.orden[:i], c.orden[i+1:]...)
			break
		}
	}
	c.orden = append(c.orden, k)
}

func (c *Cache[K, V]) Poner(k K, v V) {
	if c.capacidad <= 0 {
		return
	}
	if _, ok := c.datos[k]; !ok && len(c.datos) >= c.capacidad {
		viejo := c.orden[0]
		c.orden = c.orden[1:]
		delete(c.datos, viejo)
	}
	c.datos[k] = v
	c.tocar(k)
}

func (c *Cache[K, V]) Obtener(k K) (V, bool) {
	v, ok := c.datos[k]
	if ok {
		c.tocar(k)
	}
	return v, ok
}

func (c *Cache[K, V]) Tamano() int {
	return len(c.datos)
}

func (c *Cache[K, V]) Claves() []K {
	res := make([]K, len(c.orden))
	for i, k := range c.orden {
		res[len(c.orden)-1-i] = k
	}
	return res
}

func Reducir[T, A any](xs []T, inicial A, f func(A, T) A) A {
	acc := inicial
	for _, x := range xs {
		acc = f(acc, x)
	}
	return acc
}

func main() {
	c := NuevoCache[string, int](2)
	c.Poner("a", 1)
	c.Poner("b", 2)
	c.Obtener("a")
	c.Poner("c", 3)
	fmt.Println(c.Claves(), Reducir([]int{1, 2, 3}, 0, func(a, x int) int { return a + x }))
}
'''),
]
