# -*- coding: utf-8 -*-
# Revisión automática básica por lección: (etiqueta, expresión regular, mínimo de coincidencias).
# Se aplica al código del estudiante sin comentarios. Cada solución de referencia debe pasarlas todas.

PRINT = r"fmt\.Print(ln|f)?\s*\("

CHECKS = {
    "1.1": [
        ("Imprime al menos 3 líneas con `fmt.Println`", PRINT, 3),
        ("Declara `func presentar`", r"func\s+presentar\s*\(", 1),
        ("Arma el texto con `fmt.Sprintf`", r"fmt\.Sprintf\s*\(", 1),
    ],
    "1.2": [
        ("Declara `func subtotal`, `func iva` y `func total`", r"func\s+(subtotal|iva|total)\s*\(", 3),
        ("Usa el IVA del 15 % (0.15)", r"0\.15", 1),
        ("Convierte la cantidad con `float64(...)`", r"float64\s*\(", 1),
        ("Imprime subtotal, IVA y total (3 impresiones)", PRINT, 3),
    ],
    "1.3": [
        ("Lee con `bufio.NewScanner` o `bufio.NewReader`", r"bufio\.New(Scanner|Reader)\s*\(", 1),
        ("Convierte el texto a número con `strconv`", r"strconv\.(ParseFloat|Atoi)\s*\(", 1),
        ("Aplica la fórmula C × 9 / 5 + 32", r"(9\s*/\s*5|1\.8)", 1),
        ("Suma 32", r"\+\s*32", 1),
    ],
    "2.1": [
        ("Usa el residuo `% 4`", r"%\s*4\b", 1),
        ("Usa el residuo `% 100`", r"%\s*100\b", 1),
        ("Usa el residuo `% 400`", r"%\s*400\b", 1),
        ("Combina condiciones con `&&` o `||`", r"(&&|\|\|)", 1),
        ("Declara `func esBisiesto`", r"func\s+esBisiesto\s*\(", 1),
        ("Declara `func diasDelMes` y usa `switch`", r"func\s+diasDelMes\s*\([\s\S]*\bswitch\b", 1),
        ("Prueba los años 1900, 2000 y 2024", r"1900[\s\S]*2000[\s\S]*2024", 1),
    ],
    "2.2": [
        ("Lee `n` con `bufio.Scanner`", r"bufio\.NewScanner\s*\(", 1),
        ("Usa un bucle `for`", r"\bfor\b", 1),
        ("Usa el residuo `%`", r"%\s*\d", 1),
        ("Imprime `Fizz`, `Buzz` y `FizzBuzz`", r"\"Fizz\"[\s\S]*\"Buzz\"|\"Buzz\"[\s\S]*\"Fizz\"", 1),
    ],
    "3.1": [
        ("Lee las notas con `bufio.Scanner`", r"bufio\.NewScanner\s*\(", 1),
        ("Declara un slice `[]int`", r"\[\]int\s*\{", 1),
        ("Recorre con `range`", r"\brange\b", 1),
        ("Convierte a `float64` para el promedio", r"float64\s*\(", 1),
        ("Usa `len`", r"\blen\s*\(", 1),
    ],
    "3.2": [
        ("Declara `func contarPalabras`", r"func\s+contarPalabras\s*\(", 1),
        ("Devuelve un `map[string]int`", r"map\[string\]int", 1),
        ("Pasa a minúsculas con `strings.ToLower`", r"strings\.ToLower\s*\(", 1),
        ("Separa con `strings.Fields` o `strings.Split`", r"strings\.(Fields|Split)\s*\(", 1),
    ],
    "4.1": [
        ("Devuelve un `error` junto al resultado", r"\(\s*float64\s*,\s*error\s*\)", 1),
        ("Crea errores con `errors.New` o `fmt.Errorf`", r"(errors\.New|fmt\.Errorf)\s*\(", 1),
        ("Comprueba con `err != nil` o `err == nil`", r"err\s*[!=]=\s*nil", 1),
        ("Usa `math.Sqrt`", r"math\.Sqrt\s*\(", 1),
    ],
    "4.2": [
        ("Usa `strings.Split`", r"strings\.Split\s*\(", 1),
        ("Convierte con `strconv.Atoi`", r"strconv\.Atoi\s*\(", 1),
        ("Usa `[]rune` para invertir", r"\[\]rune\s*\(", 1),
        ("Quita espacios con `strings.TrimSpace`", r"strings\.TrimSpace\s*\(", 1),
    ],
    "5.1": [
        ("Define `type Rectangulo struct`", r"type\s+Rectangulo\s+struct", 1),
        ("Define tres métodos con receptor", r"func\s*\(\s*\w+\s+Rectangulo\s*\)\s*\w+\s*\(", 3),
        ("Crea un `Rectangulo` en `main`", r"Rectangulo\s*\{", 2),
    ],
    "5.2": [
        ("Define `type Cuenta struct`", r"type\s+Cuenta\s+struct", 1),
        ("Usa receptor puntero `(c *Cuenta)`", r"func\s*\(\s*\w+\s+\*Cuenta\s*\)", 2),
        ("Recibe un puntero `*int`", r"\*int\b", 1),
        ("Usa `&` para pasar una dirección", r"&\w+", 1),
    ],
    "6.1": [
        ("Define `type Figura interface`", r"type\s+Figura\s+interface", 1),
        ("Define `Circulo` y `Cuadrado` como structs", r"type\s+(Circulo|Cuadrado)\s+struct", 2),
        ("Implementa dos métodos `Area`", r"\)\s*Area\s*\(\s*\)\s*float64", 2),
        ("Usa `math.Pi`", r"math\.Pi", 1),
    ],
    "6.2": [
        ("Declara dos errores con `errors.New`", r"errors\.New\s*\(", 2),
        ("Envuelve con `%w`", r"%w", 1),
        ("Declara `func retirar`", r"func\s+retirar\s*\(", 1),
    ],
    "7.1": [
        ("Lanza goroutines con `go`", r"\bgo\s+\w+", 1),
        ("Usa `sync.WaitGroup`", r"sync\.WaitGroup", 1),
        ("Crea un canal con `make(chan`", r"make\s*\(\s*chan\b", 1),
        ("Cierra el canal con `close`", r"\bclose\s*\(", 1),
    ],
    "7.2": [
        ("Usa `json.Marshal` y `json.Unmarshal`", r"json\.(Marshal|Unmarshal)\s*\(", 2),
        ("Define `type Producto struct`", r"type\s+Producto\s+struct", 1),
        ("Usa etiquetas `json:`", r"`json:\"", 3),
    ],
    "8.1": [
        ("Declara `func Manejar`", r"func\s+Manejar\s*\(", 1),
        ("Usa `switch`", r"\bswitch\b", 1),
        ("Usa `json.Unmarshal`", r"json\.Unmarshal\s*\(", 1),
        ("Devuelve distintos códigos (404 y 405)", r"404[\s\S]*405|405[\s\S]*404", 1),
    ],
    "8.2": [
        ("Declara una función genérica con `[T any]`", r"\[\s*T\s*any\s*\]", 1),
        ("Usa `cmp.Ordered`", r"cmp\.Ordered", 1),
        ("Declara `Mapear[T, U any]`", r"Mapear\s*\[\s*T\s*,\s*U\s+any\s*\]", 1),
    ],
    "8.3": [
        ("Define `type Tarea struct` y `type Almacen struct`", r"type\s+(Tarea|Almacen)\s+struct", 2),
        ("Usa receptor puntero `*Almacen`", r"func\s*\(\s*\w+\s+\*Almacen\s*\)", 3),
        ("Usa `json.Marshal`", r"json\.Marshal\s*\(", 1),
        ("Devuelve errores", r"(errors\.New|fmt\.Errorf)\s*\(", 1),
    ],
}
