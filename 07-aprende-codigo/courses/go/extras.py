# -*- coding: utf-8 -*-
# Variedad por lección: predice la salida, caza el bug (solución saboteada) y 3 pistas progresivas.
# Verificar con: python tools/verificar_extras.py go

PROJECT = dict(
    name="Backend de gestor de tareas en Go",
    goal="De cero a un backend real en Go: recibe peticiones, valida, calcula, guarda y responde JSON, con capas propias y sin frameworks.",
    layers=['Entrada/Salida', 'Validación y errores', 'Lógica de negocio', 'Modelo de datos', 'Concurrencia', 'API/Endpoints'])

EXTRAS = {
    "1.1": dict(
        piece=dict(layer='Entrada/Salida', name='Saludo y formato', why='Da formato a los textos que el sistema muestra: mensajes, recibos y respuestas legibles.'),
        incident=dict(
            story='Soporte: los correos de bienvenida dicen «%!s(int=25) tiene %!d(string=Ana) años» en vez de «Ana tiene 25 años».',
            log='%!s(int=25) tiene %!d(string=Ana) años\n%!s(int=31) tiene %!d(string=Luis) años',
            code=r'''package main

import "fmt"

func presentar(nombre string, edad int) string {
	return fmt.Sprintf("%s tiene %d años", edad, nombre)
}

func main() {
	fmt.Println(presentar("Ana", 25))
	fmt.Println(presentar("Luis", 31))
}
''',
            options=[
                'Sprintf no sabe formatear textos en español porque faltan las tildes.',
                'Los argumentos de Sprintf van en otro orden que los verbos: %s recibe el entero y %d recibe el texto.',
                'La función debería usar Println en lugar de devolver un string.',
                'Faltó importar un paquete de formato además de fmt.',
            ],
            correct=1,
            why='Sprintf asocia cada verbo con el argumento de su misma posición: el primer verbo toma el primer argumento. Pon los argumentos en el orden de la plantilla: fmt.Sprintf("%s tiene %d años", nombre, edad). La herramienta go vet avisa de esto.'),
        decide=dict(
            kind='tradeoff',
            q='Tu función presentar va a usarse en la consola hoy y en respuestas web mañana. ¿Dónde conviene imprimir?',
            options=[
                'Que presentar llame a fmt.Println por dentro, es lo más corto.',
                'Que presentar escriba directo en os.Stdout para ahorrar una variable.',
                'Que presentar devuelva el texto con Sprintf y que quien llama decida dónde mostrarlo.',
                'Duplicar la función: una versión que imprime y otra para la web.',
            ],
            correct=2,
            why='Una función que devuelve el texto se puede probar, reutilizar y mostrar en cualquier sitio. Imprimir dentro la ata a la consola. Solo en un script desechable de una línea valdría imprimir directo.'),
        refactor=dict(
            story='Alguien armó el texto pegando pedacitos con + y convirtiendo el número a mano. Funciona, pero lee como una cadena de eslabones sueltos.',
            code=r'''package main

import (
	"fmt"
	"strconv"
)

func presentar(nombre string, edad int) string {
	var resultado string
	resultado = ""
	resultado = resultado + nombre
	resultado = resultado + " tiene "
	resultado = resultado + strconv.Itoa(edad)
	resultado = resultado + " años"
	return resultado
}

func main() {
	fmt.Println(presentar("Ana", 25))
	fmt.Println(presentar("Luis", 31))
	fmt.Println(presentar("Mei", 19))
}
''',
            smells=[
                'El texto se arma pegando trozos uno por uno y la plantilla final no se ve.',
                'Hay una variable temporal que se reasigna cinco veces.',
                'Se convierte el número a mano cuando el formato podría hacerlo.',
            ],
            rules=[
                ('Usa Sprintf', '\\bSprintf\\b', 1, 3),
                ('Sin strconv', 'strconv', 0, 0),
                ('Sin pegar textos con +', '"\\s*\\+|\\+\\s*"', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import "fmt"

func main() {
	fmt.Println("a", "b", 1, 2)
	fmt.Print("a", "b", 1, 2, "\n")
	fmt.Print(1, 2, "\n")
}
''',
            options=["a b 1 2\na b 1 2\n1 2", "a b 1 2\nab12\n12", "a b 1 2\nab1 2\n1 2", "ab12\nab1 2\n1 2"],
            correct=2,
            why="`Println` separa siempre con espacios. `Print` solo los pone entre dos operandos que no son texto: por eso `ab1 2` (el espacio aparece entre el 1 y el 2) y `1 2`."),
        sabotage=dict(
            code=r'''package main

import "fmt"

func presentar(nombre string, edad int) string {
	return fmt.Sprintf("%s tienes %d años", nombre, edad)
}

func main() {
	fmt.Println(presentar("Ana", 25))
	fmt.Println(presentar("Luis", 31))
	fmt.Println(presentar("Mei", 19))
}
''',
            story="El becario escribió «tienes» en vez de «tiene». Ahora todos los usuarios del sistema le hablan a sí mismos en segunda persona y nadie sabe quién es quién.",
            bugs=1),
        hints=[
            "Una función recibe parámetros con su tipo y devuelve un texto: `func presentar(nombre string, edad int) string`.",
            "Arma el texto con `fmt.Sprintf`, que usa `%s` para texto y `%d` para enteros, y devuélvelo con `return`.",
            "La plantilla que necesitas es `\"%s tiene %d años\"`; en `main` imprime lo que devuelve la función.",
        ]),
    "1.2": dict(
        piece=dict(layer='Lógica de negocio', name='Cálculo de precios', why='Calcula subtotal, impuesto y total de cada pedido con tipos numéricos exactos.'),
        incident=dict(
            story='Soporte: la tienda lleva una semana sin cobrar IVA; el total de 4 unidades de 12.5 sale igual al subtotal.',
            log='Total: 50\nTotal: 10',
            code=r'''package main

import "fmt"

func total(precio float64, cantidad int) float64 {
	var tasa float64 = 15 / 100
	sub := precio * float64(cantidad)
	return sub + sub*tasa
}

func main() {
	fmt.Println("Total:", total(12.5, 4))
	fmt.Println("Total:", total(10, 1))
}
''',
            options=[
                'float64 redondea hacia abajo cualquier tasa menor que 1.',
                'La multiplicación sub*tasa se evalúa antes que la suma y anula el IVA.',
                'El paquete fmt trunca los decimales al imprimir un float64.',
                '15 / 100 son dos constantes enteras: Go las divide como enteros (da 0) antes de convertir a float64.',
            ],
            correct=3,
            why='La división 15 / 100 se resuelve en enteros y vale 0, aunque la variable sea float64. Escribe la tasa con decimales: const tasaIVA = 0.15 (o 15.0 / 100).'),
        decide=dict(
            kind='edge',
            q='Un cliente devuelve mercancía y llega subtotal(10, -2). ¿Qué decisión tomas?',
            options=[
                'Dejar que subtotal devuelva -20 y esperar que alguien lo note en el reporte.',
                'Validar la cantidad en la entrada del sistema y rechazarla ahí, dejando subtotal como cálculo puro.',
                'Devolver 0 en silencio para que el total nunca sea negativo.',
                'Hacer panic dentro de subtotal para que la tienda se detenga entera.',
            ],
            correct=1,
            why='La función matemática no debe adivinar reglas de negocio: se valida en la frontera (formulario, handler) y el cálculo queda simple. Si las devoluciones son un caso legítimo, un total negativo es correcto y se documenta.'),
        refactor=dict(
            story='Los tres cálculos repiten la misma multiplicación y el 0.15 anda suelto por todas partes. Cambiar la tasa sería una cacería.',
            code=r'''package main

import "fmt"

func subtotal(precio float64, cantidad int) float64 {
	return precio * float64(cantidad)
}

func iva(precio float64, cantidad int) float64 {
	return precio * float64(cantidad) * 0.15
}

func total(precio float64, cantidad int) float64 {
	return precio*float64(cantidad) + precio*float64(cantidad)*0.15
}

func main() {
	fmt.Println("Subtotal:", subtotal(12.5, 4))
	fmt.Println("IVA:", iva(12.5, 4))
	fmt.Println("Total:", total(12.5, 4))
}
''',
            smells=[
                'El número 0.15 aparece repetido sin nombre.',
                'La multiplicación precio por cantidad se copia en tres funciones.',
                'total no reutiliza las funciones que ya existen.',
            ],
            rules=[
                ('Tasa como constante', '\\bconst\\b', 1, 3),
                ('0.15 aparece una sola vez', '0\\.15', 1, 1),
                ('La conversión a float64 solo una vez', 'float64\\(cantidad\\)', 1, 1),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import "fmt"

func main() {
	var a int = 7
	b := 2
	fmt.Println(a/b, a%b)
	fmt.Println(float64(a) / float64(b))
	var x uint8 = 250
	x += 10
	fmt.Println(x)
	var s string
	var z int
	var ok bool
	fmt.Printf("%q %d %t\n", s, z, ok)
}
''',
            options=["3 1\n3.5\n4\n\"\" 0 false", "3.5 1\n3.5\n260\n\"\" 0 false", "3 1\n3\n4\n  0 false", "3 1\n3.5\n4\n\"\" 0 true"],
            correct=0,
            why="Entre enteros, `/` descarta los decimales. Un `uint8` solo llega a 255, así que 260 da la vuelta y queda en 4. Y los tipos sin asignar arrancan en su valor cero."),
        sabotage=dict(
            code=r'''package main

import "fmt"

const tasaIVA = 0.15

func subtotal(precio float64, cantidad int) float64 {
	return precio * float64(cantidad)
}

func iva(precio float64, cantidad int) float64 {
	return subtotal(precio, cantidad) * tasaIVA
}

func total(precio float64, cantidad int) float64 {
	return subtotal(precio, cantidad) + tasaIVA
}

func main() {
	fmt.Println("Subtotal:", subtotal(12.5, 4))
	fmt.Println("IVA:", iva(12.5, 4))
	fmt.Println("Total:", total(12.5, 4))
}
''',
            story="Al sumar el total, el cajero agregó la tasa (0.15) en vez del IVA calculado. La tienda cobra casi lo mismo que el subtotal y el dueño celebra... hasta fin de mes.",
            bugs=1),
        hints=[
            "Son tres funciones pequeñas: cada una recibe `precio float64` y `cantidad int`.",
            "Go no multiplica `float64` por `int`: convierte la cantidad antes de operar. `iva` y `total` pueden apoyarse en `subtotal`.",
            "Todo parte de `precio * float64(cantidad)`.",
        ]),
    "1.3": dict(
        piece=dict(layer='Entrada/Salida', name='Lectura de datos', why='Recibe lo que escribe el usuario y lo convierte en números que el programa entiende.'),
        incident=dict(
            story='Soporte: un usuario escribió «veinte» y el conversor le contestó que 0.0 °C son 32.0 °F, tan campante.',
            log='0.0 °C = 32.0 °F',
            code=r'''package main

import (
	"fmt"
	"strconv"
	"strings"
)

func main() {
	texto := strings.TrimSpace("veinte")
	c, _ := strconv.ParseFloat(texto, 64)
	fmt.Printf("%.1f °C = %.1f °F\n", c, c*9/5+32)
}
''',
            options=[
                'ParseFloat no admite texto en español y por eso devuelve cero.',
                'La fórmula c*9/5+32 falla con temperaturas que no son enteras.',
                'Se descartó el error de ParseFloat con _, así que el texto inválido se convierte en 0 sin avisar.',
                'TrimSpace borra las letras de la entrada antes de convertir.',
            ],
            correct=2,
            why='ParseFloat devuelve (0, error) cuando falla y el código tiró el error con _. Guarda el error en una variable, revísalo con if err != nil y avisa al usuario antes de calcular.'),
        decide=dict(
            kind='edge',
            q='El usuario cierra la entrada sin escribir nada (Scan devuelve false). ¿Qué debe hacer el programa?',
            options=[
                'Terminar sin calcular y, si es una herramienta interactiva, decir que no recibió ninguna temperatura.',
                'Seguir adelante con el texto vacío y tratarlo como 0 grados.',
                'Quedarse en un bucle esperando hasta que alguien escriba algo.',
                'Hacer panic para que el sistema operativo avise del problema.',
            ],
            correct=0,
            why='Si Scan da false no hay línea que convertir: lo honesto es terminar (y avisar si hay un humano delante). Convertir texto vacío en 0 inventa un dato. Un servicio que reintenta leer sí podría esperar, pero eso se decide a propósito.'),
        refactor=dict(
            story='El programa funciona, pero la fórmula tiene números sueltos y cada decisión se anida dentro de otra.',
            code=r'''package main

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
	if lector.Scan() {
		texto := strings.TrimSpace(lector.Text())
		c, err := strconv.ParseFloat(texto, 64)
		if err == nil {
			f := c*9/5 + 32
			fmt.Printf("%.1f °C = %.1f °F\n", c, f)
		} else {
			fmt.Println("Eso no es un número:", texto)
		}
	}
}
''',
            smells=[
                'La conversión está escrita en línea con números sueltos (9, 5, 32).',
                'Los else anidan el programa en lugar de salir temprano.',
                'Todo vive dentro de main, sin una función que se pueda probar.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Función aFahrenheit', 'func aFahrenheit', 1, 1),
                ('El 32 se nombra una sola vez', '\\b32\\b', 0, 1),
            ],
            solution=r'''package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

const (
	escala  = 9.0 / 5.0
	desfase = 32.0
)

func aFahrenheit(c float64) float64 {
	return c*escala + desfase
}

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
	fmt.Printf("%.1f °C = %.1f °F\n", c, aFahrenheit(c))
}
'''),
        predict=dict(
            code=r'''package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	n, err := strconv.Atoi(sc.Text())
	fmt.Println(n, err != nil)
	f, _ := strconv.ParseFloat("2.50", 64)
	fmt.Println(f)
	_, err = strconv.Atoi("12a")
	fmt.Println(err)
}
''',
            stdin="abc\n",
            options=["0 false\n2.5\nstrconv.Atoi: parsing \"12a\": invalid syntax", "abc true\n2.50\ninvalid syntax", "0 true\n2.50\n12", "0 true\n2.5\nstrconv.Atoi: parsing \"12a\": invalid syntax"],
            correct=3,
            why="Con `abc` el `Atoi` falla: devuelve 0 y un error no nulo. Imprimir un `float64` quita los ceros sobrantes (2.5), y el mensaje del error cita el texto exacto."),
        sabotage=dict(
            code=r'''package main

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
	if lector.Scan() {
		return
	}
	texto := strings.TrimSpace(lector.Text())
	c, err := strconv.ParseFloat(texto, 64)
	if err != nil {
		fmt.Println("Eso no es un número:", texto)
		return
	}
	fmt.Printf("%.1f °C = %.1f °F\n", c, c*5/9+32)
}
''',
            story="El termómetro volteó la fracción y además se apagó justo cuando había alguien escribiendo. Sensación térmica: confusión.",
            bugs=2),
        hints=[
            "`bufio.NewScanner(os.Stdin)` y `Scan()` leen una línea; `strings.TrimSpace` la limpia.",
            "`strconv.ParseFloat(texto, 64)` devuelve el número y un error que debes revisar.",
            "Si `err != nil` avisa y termina; si no, imprime con `fmt.Printf(\"%.1f\", c*9/5+32)`.",
        ]),
    "2.1": dict(
        piece=dict(layer='Lógica de negocio', name='Reglas de decisión', why='Decide qué hacer según las condiciones: fechas válidas, descuentos, rangos.'),
        incident=dict(
            story='Soporte: la nómina del año 2000 pagó un día menos en febrero y contabilidad jura que ese año sí era bisiesto.',
            log='Febrero 1900 tiene 28 días\nFebrero 2000 tiene 28 días\nFebrero 2024 tiene 29 días',
            code=r'''package main

import "fmt"

func esBisiesto(anio int) bool {
	return anio%4 == 0 && anio%100 != 0
}

func diasDelMes(mes, anio int) int {
	switch mes {
	case 2:
		if esBisiesto(anio) {
			return 29
		}
		return 28
	case 4, 6, 9, 11:
		return 30
	}
	return 31
}

func main() {
	for _, anio := range []int{1900, 2000, 2024} {
		fmt.Println("Febrero", anio, "tiene", diasDelMes(2, anio), "días")
	}
}
''',
            options=[
                'El switch de diasDelMes no tiene caso para febrero y siempre devuelve 28.',
                'esBisiesto compara con anio%100 en lugar de anio%4 y por eso los años redondos fallan.',
                'esBisiesto descarta todo año divisible entre 100 y olvida la excepción: los divisibles entre 400 sí son bisiestos.',
                'fmt.Println formatea mal los números de cuatro cifras al unirlos con texto.',
            ],
            correct=2,
            why='La regla tiene tres niveles y la función solo implementa dos: el año 2000 es divisible entre 100 pero también entre 400. Arréglalo con return anio%400 == 0 || (anio%4 == 0 && anio%100 != 0).'),
        decide=dict(
            kind='edge',
            q='Un formulario te manda el mes 13 por error. ¿Qué debería devolver diasDelMes(13, 2023)?',
            options=[
                '31, porque es el valor por defecto de la mayoría de los meses.',
                '30, el promedio, para no equivocarse mucho.',
                'Un panic, para que el error se note de inmediato.',
                '0, un valor imposible como cantidad de días que el llamador puede detectar (o un error, si la firma pudiera cambiar).',
            ],
            correct=3,
            why='Un valor por defecto creíble esconde el fallo y alguien cobrará 31 días de un mes inexistente. 0 se distingue de cualquier respuesta real. Si el código fuera nuevo y pudieras cambiar la firma, devolver un error sería todavía mejor.'),
        refactor=dict(
            story='Alguien resolvió los meses con una escalera de if-else de doce peldaños. Funciona, pero da vértigo.',
            code=r'''package main

import "fmt"

func esBisiesto(anio int) bool {
	if anio%400 == 0 {
		return true
	} else {
		if anio%100 == 0 {
			return false
		} else {
			if anio%4 == 0 {
				return true
			} else {
				return false
			}
		}
	}
}

func diasDelMes(mes, anio int) int {
	if mes == 1 {
		return 31
	} else if mes == 2 {
		if esBisiesto(anio) {
			return 29
		} else {
			return 28
		}
	} else if mes == 3 {
		return 31
	} else if mes == 4 {
		return 30
	} else if mes == 5 {
		return 31
	} else if mes == 6 {
		return 30
	} else if mes == 7 {
		return 31
	} else if mes == 8 {
		return 31
	} else if mes == 9 {
		return 30
	} else if mes == 10 {
		return 31
	} else if mes == 11 {
		return 30
	} else if mes == 12 {
		return 31
	} else {
		return 0
	}
}

func main() {
	fmt.Println(esBisiesto(1900))
	fmt.Println(esBisiesto(2000))
	fmt.Println(esBisiesto(2024))
	fmt.Println(diasDelMes(2, 2024))
	fmt.Println(diasDelMes(2, 2023))
}
''',
            smells=[
                'Una cadena de doce if-else repite la misma comparación con el mes.',
                'Los else después de un return sobran y anidan el código.',
                'Los meses con 30 y 31 días se repiten una y otra vez en lugar de agruparse.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Usa switch', r'\bswitch\b', 1, 3),
                ('Como mucho 30 líneas con código', r'(?m)^[ \t]*\S', 0, 30),
            ],
            solution=r'''package main

import "fmt"

func esBisiesto(anio int) bool {
	return anio%400 == 0 || (anio%4 == 0 && anio%100 != 0)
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
	}
	return 0
}

func main() {
	fmt.Println(esBisiesto(1900))
	fmt.Println(esBisiesto(2000))
	fmt.Println(esBisiesto(2024))
	fmt.Println(diasDelMes(2, 2024))
	fmt.Println(diasDelMes(2, 2023))
}
'''),
        predict=dict(
            code=r'''package main

import "fmt"

func main() {
	n := 5
	switch {
	case n > 3:
		fmt.Println("mayor que 3")
		fallthrough
	case n > 10:
		fmt.Println("mayor que 10")
	default:
		fmt.Println("otro")
	}
	if x := n * 2; x > 8 {
		fmt.Println("x grande", x)
	} else if x > 4 {
		fmt.Println("x medio")
	}
}
''',
            options=["mayor que 3\nx grande 10", "mayor que 3\nmayor que 10\nx grande 10", "mayor que 3\nmayor que 10\notro\nx grande 10", "mayor que 3\nmayor que 10\nx medio"],
            correct=1,
            why="En Go el `switch` no cae al siguiente caso solo; `fallthrough` obliga a entrar en el siguiente sin mirar su condición. La variable `x` del `if` se declara allí mismo."),
        sabotage=dict(
            code=r'''package main

import "fmt"

func esBisiesto(anio int) bool {
	return anio%4 == 0 && (anio%100 != 0 && anio%400 == 0)
}

func diasDelMes(mes, anio int) int {
	switch mes {
	case 1, 3, 5, 7, 8, 10, 12:
		return 31
	case 4, 6, 9, 11:
		return 30
	case 2:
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
            story="Un calendario creyó que 2000 no fue bisiesto y que febrero nunca tiene 29 días. Los nacidos el 29 de febrero pidieron una disculpa pública.",
            bugs=2),
        hints=[
            "Son dos funciones: una devuelve `bool` y la otra `int`. Los meses se resuelven con `switch`.",
            "Bisiesto: divisible entre 4, salvo los de 100 que no lo sean entre 400. Para los días agrupa meses con `case 4, 6, 9, 11:`.",
            "Febrero llama a `esBisiesto(anio)` y devuelve 29 o 28; el `default` devuelve 0.",
        ]),
    "2.2": dict(
        piece=dict(layer='Lógica de negocio', name='Procesamiento por lotes', why='Recorre todos los pedidos o registros repitiendo la misma regla, con su resumen final.'),
        incident=dict(
            story='Soporte: en la jornada de FizzBuzz el 15 salió como «Fizz» y nadie vio jamás un «FizzBuzz» en pantalla.',
            log='1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizz',
            code=r'''package main

import "fmt"

func main() {
	for i := 1; i <= 15; i++ {
		switch {
		case i%3 == 0:
			fmt.Println("Fizz")
		case i%5 == 0:
			fmt.Println("Buzz")
		case i%15 == 0:
			fmt.Println("FizzBuzz")
		default:
			fmt.Println(i)
		}
	}
}
''',
            options=[
                'El switch evalúa los casos en orden: i%3 y i%5 atrapan al 15 antes de llegar al caso i%15, que queda inalcanzable.',
                'Go ejecuta todos los casos del switch que coinciden, y el último pisa a los demás.',
                'El operador % no funciona con números mayores que 10.',
                'Println imprime Fizz y FizzBuzz en la misma línea y se pierde uno.',
            ],
            correct=0,
            why='Un switch sin valor toma el primer caso verdadero y se detiene. El caso más específico (divisible entre 15) debe ir primero. Muévelo arriba de los otros dos.'),
        decide=dict(
            kind='tradeoff',
            q='Hoy FizzBuzz tiene 3 reglas fijas. Mañana el negocio pide 20 reglas que cambian cada semana. ¿Cómo lo modelas?',
            options=[
                'Un switch cada vez más largo con una combinación de casos por cada mezcla posible.',
                'Copiar y pegar el programa una vez por cada regla nueva.',
                'Un if anidado por regla, bien indentado para que se vea ordenado.',
                'Una tabla de reglas (slice de estructuras divisor y palabra) que se recorre en un bucle.',
            ],
            correct=3,
            why='Con 3 reglas el switch es perfecto y más claro. Con 20 las combinaciones explotan y los datos (la tabla) escalan mejor que el código. La decisión cambia según cuántas reglas esperes y cuánto cambien.'),
        refactor=dict(
            story='Un bucle con ifs anidados y tres contadores llamados a, b y c. Funciona, pero necesitas un mapa para leerlo.',
            code=r'''package main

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
		v, err := strconv.Atoi(strings.TrimSpace(sc.Text()))
		if err == nil {
			n = v
		}
	}
	a := 0
	b := 0
	c := 0
	for i := 1; i <= n; i++ {
		if i%3 == 0 {
			if i%5 == 0 {
				fmt.Println("FizzBuzz")
				c++
			} else {
				fmt.Println("Fizz")
				a++
			}
		} else {
			if i%5 == 0 {
				fmt.Println("Buzz")
				b++
			} else {
				fmt.Println(i)
			}
		}
	}
	fmt.Printf("Fizz: %d, Buzz: %d, FizzBuzz: %d\n", a, b, c)
}
''',
            smells=[
                'Los contadores se llaman a, b y c y no dicen qué cuentan.',
                'Los if anidados repiten la misma pregunta por ramas distintas.',
                'Cada caso lleva su else y el código se hunde hacia la derecha.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Usa switch', '\\bswitch\\b', 1, 1),
                ('Sin variables a, b ni c', '\\b[abc]\\b', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import "fmt"

func main() {
	suma := 0
	for i := 0; i < 5; i++ {
		if i == 1 {
			continue
		}
		if i == 4 {
			break
		}
		suma += i
	}
	fmt.Println(suma)
	n := 0
	for n < 3 {
		n += 2
	}
	fmt.Println(n)
	for i := 0; i < 3; i++ {
		defer fmt.Print(i)
	}
	fmt.Println("fin")
}
''',
            options=["6\n3\nfin\n012", "5\n4\nfin\n210", "5\n4\nfin\n012", "5\n3\nfin\n210"],
            correct=1,
            why="`continue` salta el 1 y `break` corta en el 4: 0 + 2 + 3 = 5. El `for` con solo condición se repite hasta que `n` pasa de 3. Y los `defer` se ejecutan al final en orden inverso: 210."),
        sabotage=dict(
            code=r'''package main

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
	for i := 1; i < n; i++ {
		switch {
		case i%5 == 0:
			fmt.Println("Buzz")
			buzz++
		case i%3 == 0:
			fmt.Println("Fizz")
			fizz++
		case i%15 == 0:
			fmt.Println("FizzBuzz")
			ambos++
		default:
			fmt.Println(i)
		}
	}
	fmt.Printf("Fizz: %d, Buzz: %d, FizzBuzz: %d\n", fizz, buzz, ambos)
}
''',
            story="Al FizzBuzz se le cruzaron los cables: el 15 se quedó en Buzz, el último número nunca apareció y el jefe pidió más Fizz y menos pizza.",
            bugs=2),
        hints=[
            "Lee `n` con `bufio.Scanner` y `strconv.Atoi`; si no es un número, trátalo como 0.",
            "Un `for` de 1 a `n` con un `switch` sin expresión y tres contadores; el orden de los casos importa.",
            "Pregunta por el múltiplo de 15 antes que por 3 o por 5.",
        ]),
    "3.1": dict(
        piece=dict(layer='Modelo de datos', name='Lista de pedidos', why='Guarda una colección ordenada de datos y calcula estadísticas sobre ella.'),
        incident=dict(
            story='Soporte: el reporte de notas de un curso vacío tumbó el servicio entero con un panic.',
            log='Promedio: 9\npanic: runtime error: integer divide by zero\n\ngoroutine 1 [running]:\nmain.promedio(...)\n\tmain.go:10\nmain.main()\n\tmain.go:15 +0xcb',
            code=r'''package main

import "fmt"

func promedio(notas []int) int {
	suma := 0
	for _, n := range notas {
		suma += n
	}
	return suma / len(notas)
}

func main() {
	fmt.Println("Promedio:", promedio([]int{8, 9, 10}))
	fmt.Println("Promedio:", promedio([]int{}))
}
''',
            options=[
                'El bucle range recorre una posición de más y rompe el slice.',
                'Los slices no pueden pasarse como parámetro a una función.',
                'Nadie revisó el caso de la lista vacía: len(notas) vale 0 y la división entera entre cero provoca panic.',
                'suma debería ser float64, porque un int no admite dividirse.',
            ],
            correct=2,
            why='Dividir un entero entre 0 hace panic en tiempo de ejecución, y un slice vacío tiene len 0. Revisa if len(notas) == 0 antes de dividir y decide qué devolver o informar.'),
        decide=dict(
            kind='tradeoff',
            q='Para mínimo, máximo, suma y cuántas notas superan el promedio, ¿un solo recorrido o varios bucles pequeños? Son 30 notas por curso.',
            options=[
                'Un bucle por cada dato, aunque sean cinco recorridos idénticos, porque se leen más fácil.',
                'Un recorrido para mínimo, máximo y suma, y uno más para contar las que superan el promedio (que exige conocerlo).',
                'Un único recorrido que calcule todo, forzando una versión aproximada del promedio.',
                'Ordenar el slice primero para que mínimo y máximo sean los extremos, aunque se destruya el orden original.',
            ],
            correct=1,
            why='Con 30 notas el rendimiento no importa: manda la claridad, y el segundo recorrido es inevitable porque el promedio no se conoce antes. Con millones de datos o un flujo continuo sí valdría la pena fusionar recorridos.'),
        refactor=dict(
            story='Un recorrido por cada dato y nombres de dos letras. Con ganas de leerlo y paciencia, se entiende.',
            code=r'''package main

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
	mn := notas[0]
	for _, v := range notas {
		if v < mn {
			mn = v
		}
	}
	mx := notas[0]
	for _, v := range notas {
		if v > mx {
			mx = v
		}
	}
	s := 0
	for _, v := range notas {
		s += v
	}
	p := float64(s) / float64(len(notas))
	arriba := 0
	for _, v := range notas {
		if float64(v) > p {
			arriba++
		}
	}
	fmt.Println("Mínimo:", mn)
	fmt.Println("Máximo:", mx)
	fmt.Printf("Promedio: %.2f\n", p)
	fmt.Println("Por encima del promedio:", arriba)
}
''',
            smells=[
                'Mínimo, máximo y suma recorren la lista tres veces por separado.',
                'Los nombres mn, mx, s y p obligan a adivinar qué guardan.',
                'main lo hace todo: leer, calcular e imprimir.',
            ],
            rules=[
                ('Como mucho 3 bucles for', '\\bfor\\b', 0, 3),
                ('Sin nombres crípticos mn, mx, s, p', '\\b(mn|mx|s|p)\\b', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import "fmt"

func main() {
	a := [3]int{1, 2, 3}
	b := a
	b[0] = 99
	s := []int{1, 2, 3}
	t := s
	t[0] = 99
	fmt.Println(a[0], s[0])
	u := append(s[:1], 7)
	fmt.Println(s, len(u), cap(s))
}
''',
            options=["99 99\n[99 7 3] 2 3", "1 99\n[99 2 3] 2 3", "1 1\n[99 7 3] 4 3", "1 99\n[99 7 3] 2 3"],
            correct=3,
            why="Un array se copia entero al asignarlo, pero un slice comparte su arreglo de fondo. Por eso `append(s[:1], 7)` pisa la posición 1 de `s`: queda `[99 7 3]`."),
        sabotage=dict(
            code=r'''package main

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
		if v > minimo {
			minimo = v
		}
		if v > maximo {
			maximo = v
		}
		suma += v
	}
	promedio := float64(suma / len(notas))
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
            story="El maestro calculó el promedio con enteros y buscó el mínimo con el signo cambiado. La nota más baja resultó ser un 12 de honor.",
            bugs=2),
        hints=[
            "Guarda las notas en un slice; un solo `range` sirve para mínimo, máximo y suma.",
            "Parte con `notas[0]` como mínimo y máximo. El promedio necesita `float64` en ambos lados y un segundo recorrido cuenta las que lo superan.",
            "Para el promedio con dos decimales: `fmt.Printf(\"Promedio: %.2f\\n\", promedio)`.",
        ]),
    "3.2": dict(
        piece=dict(layer='Modelo de datos', name='Índice por clave', why='Busca y cuenta por clave en tiempo constante: inventario, usuarios, frecuencias.'),
        incident=dict(
            story='Soporte: el contador de palabras del blog se cae con un panic apenas procesa la primera frase.',
            log='panic: assignment to entry in nil map\n\ngoroutine 1 [running]:\nmain.contarPalabras({0x7ff7fbaff6ca?, 0x70?})\n\tmain.go:11 +0x3e\nmain.main()\n\tmain.go:17 +0x1f',
            code=r'''package main

import (
	"fmt"
	"strings"
)

func contarPalabras(texto string) map[string]int {
	var conteo map[string]int
	for _, palabra := range strings.Fields(strings.ToLower(texto)) {
		conteo[palabra]++
	}
	return conteo
}

func main() {
	fmt.Println(contarPalabras("Go go GO es Go"))
}
''',
            options=[
                'El map se declaró con var y vale nil: leer funciona, pero escribir hace panic. Hay que crearlo con make(map[string]int).',
                'strings.Fields devuelve un slice vacío y el for nunca entra.',
                'Las claves de un map deben estar en mayúsculas para poder escribirse.',
                'El operador ++ no existe sobre elementos de un map y el compilador lo convierte en un panic.',
            ],
            correct=0,
            why='Un map declarado sin inicializar es nil: se puede leer, pero no escribir. Cámbialo por conteo := make(map[string]int) y el resto funciona tal cual.'),
        decide=dict(
            kind='edge',
            q='Alguien llama a contarPalabras con un texto vacío o solo espacios. ¿Qué debería devolver?',
            options=[
                'Un panic: sin palabras no hay nada que contar.',
                'Un map vacío creado con make, para que el llamador pueda leerlo y hasta escribirle sin revisar nada.',
                'Un map nil, porque es lo más barato.',
                'Un error, porque un texto sin palabras es entrada inválida.',
            ],
            correct=1,
            why='strings.Fields da un slice vacío y el bucle simplemente no corre, así que el resultado natural es un map vacío. Un nil también se puede leer, pero revienta al escribir. Pedirías un error solo si tu negocio considerara inválido el texto vacío.'),
        refactor=dict(
            story='La función cuenta palabras con nombres de una letra y un if-else que hace dos veces lo mismo.',
            code=r'''package main

import (
	"fmt"
	"strings"
)

func contarPalabras(t string) map[string]int {
	r := make(map[string]int)
	p := strings.Fields(t)
	for i := 0; i < len(p); i++ {
		w := strings.ToLower(p[i])
		_, ok := r[w]
		if ok {
			r[w] = r[w] + 1
		} else {
			r[w] = 1
		}
	}
	return r
}

func main() {
	fmt.Println(contarPalabras("Go go GO es Go"))
}
''',
            smells=[
                'Los nombres de una letra no dicen qué guarda cada variable.',
                'El if-else distingue entre palabra nueva y repetida, pero un map ya devuelve 0 si la clave no existe.',
                'El bucle con índice manual hace más trabajo del necesario.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Sin nombres de una letra (r, p, w, i, t)', r'\b[rpwit]\b', 0, 0),
                ('Recorre con range', r'\brange\b', 1, 2),
                ('Como mucho 15 líneas con código', r'(?m)^[ \t]*\S', 0, 15),
            ],
            solution=r'''package main

import (
	"fmt"
	"strings"
)

func contarPalabras(texto string) map[string]int {
	conteo := make(map[string]int)
	for _, palabra := range strings.Fields(strings.ToLower(texto)) {
		conteo[palabra]++
	}
	return conteo
}

func main() {
	fmt.Println(contarPalabras("Go go GO es Go"))
}
'''),
        predict=dict(
            code=r'''package main

import "fmt"

func main() {
	m := map[string]int{"a": 1}
	m["b"]++
	v, ok := m["z"]
	fmt.Println(v, ok, len(m))
	var nm map[string]int
	fmt.Println(nm["x"], len(nm))
	delete(m, "a")
	fmt.Println(m)
}
''',
            options=["0 false 2\n0 0\nmap[b:1]", "0 true 2\n0 0\nmap[b:1]", "0 false 3\npanic\nmap[b:1]", "0 false 2\n0 0\nmap[a:1 b:1]"],
            correct=0,
            why="Leer una clave que no existe da el valor cero (0) y `ok` en `false`; no revienta. Leer un map `nil` también es seguro; solo escribir en él provoca un panic."),
        sabotage=dict(
            code=r'''package main

import (
	"fmt"
	"strings"
)

func contarPalabras(texto string) map[string]int {
	cuenta := make(map[string]int)
	for _, p := range strings.Fields(texto) {
		cuenta[p] = 1
	}
	return cuenta
}

func main() {
	fmt.Println(contarPalabras("Go es genial y Go es rápido"))
}
''',
            story="El contador de palabras creyó que Go y go eran vecinos distintos, y además solo sabía contar hasta uno. Rima con lo que le pasó al informe.",
            bugs=2),
        hints=[
            "Un `map[string]int` cuenta cuántas veces aparece cada clave.",
            "`strings.Fields` parte en palabras y `strings.ToLower` iguala las mayúsculas.",
            "`cuenta[p]++` funciona aunque la clave no exista: arranca en cero.",
        ]),
    "4.1": dict(
        piece=dict(layer='Validación y errores', name='Funciones con error', why='Cada operación devuelve su resultado y un error explícito que el llamador debe revisar.'),
        incident=dict(
            story='Soporte: el reporte de raíces muestra 0 para los números negativos y nadie se enteró del error.',
            log='raizEntera 49 = 7\nraizEntera 50 = 7\nraizEntera -4 = 0',
            code=r'''package main

import (
	"fmt"
	"math"
)

func raizEntera(n int) (int, error) {
	if n < 0 {
		return 0, fmt.Errorf("no hay raíz de %d", n)
	}
	return int(math.Sqrt(float64(n))), nil
}

func main() {
	for _, n := range []int{49, 50, -4} {
		raiz, _ := raizEntera(n)
		fmt.Println("raizEntera", n, "=", raiz)
	}
}
''',
            options=[
                'math.Sqrt no admite números negativos y por eso devuelve 0.',
                'raizEntera debería redondear hacia arriba, y por eso 50 da 7 en vez de 8.',
                'fmt.Errorf crea el error pero no lo devuelve, así que se pierde.',
                'main descarta el error con _ y nunca comprueba err != nil, y un 0 inventado parece un resultado válido.',
            ],
            correct=3,
            why='raizEntera sí devolvió el error, pero main lo tiró a la basura con el guion bajo. Recíbelo en una variable y revísalo: raiz, err := raizEntera(n); if err != nil { fmt.Println("error:", err); continue }.'),
        decide=dict(
            kind='tradeoff',
            q='Un compañero propone que dividir(10, 0) devuelva 0 y no un error, para que el código de quien llama sea más corto. ¿Qué respondes?',
            options=[
                'Aceptarlo: menos ifs, menos ruido y todo sigue compilando.',
                'Devolver math.Inf(1) sin error, que es lo que hace la fórmula.',
                'Devolver el error: 0 también es un resultado legítimo (por ejemplo dividir(0, 5)) y quien llama no podría distinguirlos.',
                'Hacer panic cuando b sea 0 para que el programa no continúe.',
            ],
            correct=2,
            why='Un valor mágico como 0 se confunde con una respuesta real y el fallo viaja en silencio hasta el reporte. El error obliga a decidir. Cambiaría solo en un cálculo interno donde la división por cero sea imposible por construcción.'),
        refactor=dict(
            story='Estas dos funciones revisan el error al revés, repiten errores sueltos y usan variables crípticas.',
            code=r'''package main

import (
	"errors"
	"fmt"
	"math"
)

func dividir(a, b float64) (float64, error) {
	if b != 0 {
		return a / b, nil
	} else {
		return 0, errors.New("no se puede dividir entre cero")
	}
}

func raizEntera(n int) (int, error) {
	if n >= 0 {
		r := math.Sqrt(float64(n))
		x := int(r)
		return x, nil
	} else {
		return 0, errors.New("no hay raíz de un número negativo")
	}
}

func main() {
	fmt.Println(dividir(10, 4))
	fmt.Println(raizEntera(50))
}
''',
            smells=[
                'Los else después de un return anidan el camino feliz dentro de un if.',
                'Los errores se crean sueltos dentro de cada función y no se pueden comparar con errors.Is.',
                'Las variables r y x no dicen qué guardan.',
            ],
            rules=[
                ('Sin else', r'\belse\b', 0, 0),
                ('Errores con nombre (var ErrX = errors.New)', r'\bErr\w+\s*=\s*errors\.New', 2, 4),
                ('Sin nombres de una letra (r, x)', r'\b[rx]\b', 0, 0),
            ],
            solution=r'''package main

import (
	"errors"
	"fmt"
	"math"
)

var ErrDivisionPorCero = errors.New("no se puede dividir entre cero")
var ErrRaizNegativa = errors.New("no hay raíz de un número negativo")

func dividir(a, b float64) (float64, error) {
	if b == 0 {
		return 0, ErrDivisionPorCero
	}
	return a / b, nil
}

func raizEntera(n int) (int, error) {
	if n < 0 {
		return 0, ErrRaizNegativa
	}
	return int(math.Sqrt(float64(n))), nil
}

func main() {
	fmt.Println(dividir(10, 4))
	fmt.Println(raizEntera(50))
}
'''),
        predict=dict(
            code=r'''package main

import (
	"errors"
	"fmt"
)

func partir(n int) (mitad, resto int) {
	mitad = n / 2
	resto = n % 2
	return
}

func main() {
	fmt.Println(partir(7))
	_, r := partir(10)
	fmt.Println(r)
	e := errors.New("x")
	fmt.Println(e == errors.New("x"), e == e)
	defer fmt.Println("fin")
	fmt.Println("medio")
}
''',
            options=["3 1\n0\ntrue true\nfin\nmedio", "3 1\n0\ntrue true\nmedio\nfin", "3 1\n0\nfalse true\nmedio\nfin", "3 1\n5\nfalse true\nmedio\nfin"],
            correct=2,
            why="Dos errores creados con `errors.New` son valores distintos aunque tengan el mismo texto. Y `defer` retrasa la llamada hasta que la función termina: `fin` sale al final."),
        sabotage=dict(
            code=r'''package main

import (
	"errors"
	"fmt"
	"math"
)

func dividir(a, b float64) (float64, error) {
	if b < 0 {
		return 0, errors.New("división entre cero")
	}
	return a * b, nil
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
            story="La calculadora multiplicó en vez de dividir y solo se asustó con divisores negativos. Dividir entre cero lo dejó tan tranquilo.",
            bugs=2),
        hints=[
            "Una función puede devolver dos valores: el resultado y un `error`.",
            "Si `b == 0` devuelve `0` y un error creado con `errors.New`; si no, el resultado y `nil`. En `raizEntera` descarta primero los negativos.",
            "La raíz entera es `int(math.Sqrt(float64(n)))`.",
        ]),
    "4.2": dict(
        piece=dict(layer='Entrada/Salida', name='Texto y conversión', why='Interpreta texto externo (CSV, cadenas) y lo convierte, avisando si no es válido.'),
        incident=dict(
            story='Contabilidad: el archivo con «4,x» sumó 4 y nadie supo que había un dato corrupto; la nómina quedó corta.',
            log='6\n4',
            code=r'''package main

import (
	"fmt"
	"strconv"
	"strings"
)

func sumaCSV(texto string) int {
	total := 0
	for _, parte := range strings.Split(texto, ",") {
		n, _ := strconv.Atoi(strings.TrimSpace(parte))
		total += n
	}
	return total
}

func main() {
	fmt.Println(sumaCSV("1, 2, 3"))
	fmt.Println(sumaCSV("4,x"))
}
''',
            options=[
                'strings.Split no separa bien cuando hay una x entre las comas.',
                'sumaCSV descarta el error de Atoi con _ y devuelve solo un int: el dato corrupto cuenta como 0 sin avisar.',
                'total debería ser un string para poder acumular texto y números.',
                'TrimSpace elimina la x antes de convertirla en número.',
            ],
            correct=1,
            why='Atoi devuelve (0, error) con «x» y el código ignoró el error. Cambia la firma a (int, error), devuelve el error en cuanto aparezca y que el llamador decida qué hacer con el archivo.'),
        decide=dict(
            kind='edge',
            q='Llega sumaCSV(""), un campo vacío porque la exportación falló. ¿Qué debe devolver?',
            options=[
                '(0, nil), porque la suma de nada es cero y así no molestamos a nadie.',
                '(-1, nil), un valor centinela que el llamador deberá recordar revisar.',
                'Un panic, para que el servicio se reinicie y se arregle solo.',
                'Un error: strings.Split da un trozo vacío que no es un número, y un dato perdido no debe pasar por un 0.',
            ],
            correct=3,
            why='Un campo vacío casi siempre es un dato perdido: devolver 0 lo esconde. Atoi("") ya da error y basta con propagarlo. Si la columna es opcional por diseño, entonces sí saltarte el vacío es correcto.'),
        refactor=dict(
            story='Una función que invierte un texto pegando letra por letra al frente, y otra con un else que sobra. Funcionan, claro.',
            code=r'''package main

import (
	"fmt"
	"strconv"
	"strings"
)

func sumaCSV(texto string) (int, error) {
	total := 0
	partes := strings.Split(texto, ",")
	for i := 0; i < len(partes); i++ {
		n, err := strconv.Atoi(strings.TrimSpace(partes[i]))
		if err != nil {
			return 0, err
		} else {
			total = total + n
		}
	}
	return total, nil
}

func invertir(s string) string {
	resultado := ""
	for _, c := range s {
		resultado = string(c) + resultado
	}
	return resultado
}

func main() {
	fmt.Println(sumaCSV("1, 2, 3"))
	fmt.Println(sumaCSV("4,x"))
	fmt.Println(invertir("canción"))
}
''',
            smells=[
                'Hay un else después de un return que no hace falta.',
                'Se recorre el slice con un índice cuando range basta.',
                'invertir crea un texto nuevo en cada vuelta al pegar una letra al frente.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Invertir con []rune', '\\[\\]rune', 1, 2),
                ('Sin recorrer con índice', 'for \\w+ := 0;', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import (
	"fmt"
	"strconv"
	"strings"
)

func main() {
	s := "añá"
	fmt.Println(len(s), len([]rune(s)))
	fmt.Println(s[1], string(s[0]))
	for i, r := range "hé" {
		fmt.Print(i, ":", string(r), ";")
	}
	fmt.Println()
	fmt.Println(strings.Repeat("ab", 2) + strconv.Itoa(7))
}
''',
            options=["3 3\n195 a\n0:h;1:é;\nabab7", "5 3\n241 a\n0:h;2:é;\nabab7", "5 3\n195 a\n0:h;1:é;\nabab14", "5 3\n195 a\n0:h;1:é;\nabab7"],
            correct=3,
            why="`len` cuenta bytes y la ñ y la á ocupan dos cada una: 5 bytes, 3 runes. Indexar con `s[1]` da un byte (195), y `range` avanza por runes: la é empieza en el byte 1."),
        sabotage=dict(
            code=r'''package main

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
		total = n
	}
	return total, nil
}

func invertir(s string) string {
	r := []byte(s)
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
            story="El invertidor de textos le dio la vuelta a canción y devolvió símbolos de otro planeta. La suma, por su parte, se quedó con el último número.",
            bugs=2),
        hints=[
            "`strings.Split` parte el texto y `strconv.Atoi` convierte cada trozo.",
            "Si `Atoi` devuelve error, devuélvelo de inmediato; si no, acumula.",
            "Para `invertir`, trabaja con `[]rune(s)` e intercambia extremos hasta encontrarte.",
        ]),
    "5.1": dict(
        piece=dict(layer='Modelo de datos', name='Entidades del dominio', why='Agrupa los datos y el comportamiento de un concepto (producto, rectángulo) en un solo tipo.'),
        incident=dict(
            story='Soporte: el editor de planos dice que el rectángulo de 3 por 4 sigue midiendo 12 de área después de escalarlo al doble.',
            log='Área tras escalar x2: 12',
            code=r'''package main

import "fmt"

type Rectangulo struct{ Ancho, Alto float64 }

func (r Rectangulo) Area() float64 { return r.Ancho * r.Alto }

func (r Rectangulo) Escalar(f float64) {
	r.Ancho *= f
	r.Alto *= f
}

func main() {
	r := Rectangulo{Ancho: 3, Alto: 4}
	r.Escalar(2)
	fmt.Println("Área tras escalar x2:", r.Area())
}
''',
            options=[
                'Escalar tiene receptor por valor: modifica una copia del rectángulo y el original queda intacto.',
                'Los campos Ancho y Alto son de solo lectura una vez creado el struct.',
                'El operador *= no funciona con campos de un struct.',
                'Area se calcula antes de llamar a Escalar y guarda el resultado viejo.',
            ],
            correct=0,
            why='Con receptor por valor Go copia el struct al llamar al método, así que los cambios se pierden. Para modificar el original usa receptor puntero: func (r *Rectangulo) Escalar(f float64).'),
        decide=dict(
            kind='edge',
            q='EsCuadrado compara Ancho == Alto. Un rectángulo sale de calcular 0.1 + 0.2 por un lado y 0.3 por el otro. ¿Qué haces?',
            options=[
                'Dejar == porque en matemáticas 0.1 + 0.2 es igual a 0.3.',
                'Convertir ambos lados a string y comparar los textos.',
                'Comparar con una tolerancia pequeña, por ejemplo math.Abs(r.Ancho-r.Alto) < 1e-9, y documentarlo.',
                'Redondear siempre a cero decimales antes de comparar.',
            ],
            correct=2,
            why='Los decimales binarios no representan 0.1 ni 0.2 con exactitud, y 0.1 + 0.2 da 0.30000000000000004. Comparar con tolerancia evita falsos negativos. Si las medidas son enteras (milímetros), usar int y == es más simple y exacto.'),
        refactor=dict(
            story='Los métodos funcionan, pero tienen variables temporales que sobran y un if que devuelve true o false a mano.',
            code=r'''package main

import "fmt"

type Rectangulo struct {
	Ancho, Alto float64
}

func (r Rectangulo) Area() float64 {
	var area float64
	area = r.Ancho * r.Alto
	return area
}

func (r Rectangulo) Perimetro() float64 {
	var suma float64
	suma = r.Ancho + r.Alto
	suma = suma * 2
	return suma
}

func (r Rectangulo) EsCuadrado() bool {
	if r.Ancho == r.Alto {
		return true
	} else {
		return false
	}
}

func main() {
	a := Rectangulo{Ancho: 3, Alto: 4}
	b := Rectangulo{Ancho: 5, Alto: 5}
	fmt.Println(a.Area(), a.Perimetro(), a.EsCuadrado())
	fmt.Println(b.Area(), b.Perimetro(), b.EsCuadrado())
}
''',
            smells=[
                'Cada método declara una variable temporal solo para devolverla.',
                'Un if con else devuelve true o false cuando la condición ya es un bool.',
                'El perímetro se calcula en dos pasos que caben en uno.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Sin var', '\\bvar\\b', 0, 0),
                ('Sin return true ni return false', 'return (true|false)', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import "fmt"

type P struct{ X int }

func (p P) Sube()   { p.X++ }
func (p *P) Sube2() { p.X++ }

func main() {
	p := P{1}
	p.Sube()
	fmt.Println(p.X)
	p.Sube2()
	fmt.Println(p.X)
	fmt.Printf("%v %+v\n", p, p)
}
''',
            options=["2\n3\n{3} {X:3}", "1\n2\n{2} {X:2}", "1\n2\n{X:2} {2}", "1\n1\n{1} {X:1}"],
            correct=1,
            why="Un receptor por valor trabaja con una copia: `Sube` no cambia nada. El receptor puntero sí modifica la original. Y `%+v` muestra los nombres de los campos."),
        sabotage=dict(
            code=r'''package main

import "fmt"

type Rectangulo struct {
	Ancho, Alto float64
}

func (r Rectangulo) Area() float64 {
	return r.Ancho * r.Alto
}

func (r Rectangulo) Perimetro() float64 {
	return r.Ancho + r.Alto
}

func (r Rectangulo) EsCuadrado() bool {
	return r.Ancho >= r.Alto
}

func main() {
	a := Rectangulo{Ancho: 3, Alto: 4}
	b := Rectangulo{Ancho: 5, Alto: 5}
	fmt.Println(a.Area(), a.Perimetro(), a.EsCuadrado())
	fmt.Println(b.Area(), b.Perimetro(), b.EsCuadrado())
}
''',
            story="El arquitecto calculó medio perímetro y declaró cuadrado todo lo que fuera más ancho que alto. Las puertas del edificio no cerraron.",
            bugs=2),
        hints=[
            "Un struct con dos campos y tres métodos con receptor por valor.",
            "El perímetro suma los cuatro lados: dos veces ancho más alto.",
            "`EsCuadrado` compara `r.Ancho == r.Alto` y devuelve el `bool`.",
        ]),
    "5.2": dict(
        piece=dict(layer='Modelo de datos', name='Estado compartido', why='Modifica la misma cuenta o registro en su lugar, sin copias que se desincronicen.'),
        incident=dict(
            story='Soporte: depositar a un cliente que no existe tumbó el servicio de cuentas con un panic.',
            log='Depositando a Luis...\npanic: runtime error: invalid memory address or nil pointer dereference\n[signal 0xc0000005 code=0x0 addr=0x10 pc=0x7ff73f544b66]\n\ngoroutine 1 [running]:\nmain.(*Cuenta).Depositar(...)\n\tmain.go:10\nmain.main()\n\tmain.go:16 +0x166',
            code=r'''package main

import "fmt"

type Cuenta struct {
	Titular string
	Saldo   float64
}

func (c *Cuenta) Depositar(monto float64) { c.Saldo += monto }

func main() {
	cuentas := map[string]*Cuenta{"Ana": {Titular: "Ana", Saldo: 100}}
	c := cuentas["Luis"]
	fmt.Println("Depositando a Luis...")
	c.Depositar(50)
	fmt.Println(c.Saldo)
}
''',
            options=[
                'Depositar debería tener receptor por valor para no fallar con punteros.',
                'El map cuentas no se puede indexar con un string.',
                'El campo Saldo es privado y no se puede modificar desde un método.',
                'Buscar una clave que no existe en el map devuelve un puntero nil, y nadie lo revisó antes de usarlo.',
            ],
            correct=3,
            why='Un map devuelve el valor cero del tipo si falta la clave, y para *Cuenta eso es nil; acceder a c.Saldo sobre un nil provoca el panic. Usa la forma c, ok := cuentas[nombre] y responde con un error si !ok.'),
        decide=dict(
            kind='edge',
            q='Alguien llama a Retirar(-100) en una cuenta con saldo 50. Con la implementación simple, ¿qué pasa y qué decides?',
            options=[
                'Rechazar los montos de 0 o menos (devolver false); si no, el saldo sube y la cuenta se llena de dinero sin depósito.',
                'Nada grave: -100 es menor que el saldo y la operación se acepta tal cual.',
                'Aceptarlo y que Retirar actúe como un Depositar; quien lo usó sabrá lo que quería.',
                'Hacer panic con el monto negativo para que el problema no pase desapercibido.',
            ],
            correct=0,
            why='monto > Saldo es falso con un negativo, así que Saldo -= -100 suma 100: un retiro que regala dinero. Valida monto <= 0 al principio. En un sistema con ajustes contables podrías aceptar negativos, pero con un método propio y con nombre claro.'),
        refactor=dict(
            story='El saldo se actualiza con asignaciones largas, Retirar anida un if-else, y duplicar usa una variable de paso innecesaria.',
            code=r'''package main

import "fmt"

type Cuenta struct {
	Titular string
	Saldo   float64
}

func (c *Cuenta) Depositar(monto float64) {
	c.Saldo = c.Saldo + monto
}

func (c *Cuenta) Retirar(monto float64) bool {
	if monto <= c.Saldo {
		c.Saldo = c.Saldo - monto
		return true
	} else {
		return false
	}
}

func duplicar(n *int) {
	var temporal int = *n
	temporal = temporal * 2
	*n = temporal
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
            smells=[
                'Se escribe c.Saldo = c.Saldo + algo cuando Go tiene operadores compuestos.',
                'Retirar usa else después de decidir, en lugar de salir temprano.',
                'duplicar pasa por una variable temporal que no aporta nada.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Sin var', '\\bvar\\b', 0, 0),
                ('Usa += y -=', 'c\\.Saldo = c\\.Saldo', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import "fmt"

func main() {
	x := 5
	p := &x
	q := p
	*q = 8
	fmt.Println(x, *p, p == q)
	var np *int
	fmt.Println(np == nil)
	a := []int{1}
	f := func(s []int) {
		s[0] = 9
		s = append(s, 2)
	}
	f(a)
	fmt.Println(a, len(a))
}
''',
            options=["5 8 true\ntrue\n[9 2] 2", "8 8 true\nfalse\n[9] 1", "8 8 true\ntrue\n[9] 1", "8 8 true\ntrue\n[1] 1"],
            correct=2,
            why="`p` y `q` apuntan a la misma variable, así que cambiar `*q` cambia `x`. Dentro de `f`, el `s[0] = 9` sí llega al original, pero el `append` solo crece la copia local del slice."),
        sabotage=dict(
            code=r'''package main

import "fmt"

type Cuenta struct {
	Titular string
	Saldo   float64
}

func (c Cuenta) Depositar(monto float64) {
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
	*n = *n + 2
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
            story="El cajero depositó 50 pesos en una copia de tu cuenta, y el duplicador de enteros sumó dos en lugar de duplicar. La copia está feliz.",
            bugs=2),
        hints=[
            "Para modificar el original necesitas receptor puntero: `func (c *Cuenta)`.",
            "`Retirar` devuelve `false` y no toca el saldo si no alcanza.",
            "Para duplicar: `*n = *n * 2`, con el asterisco para llegar al valor apuntado.",
        ]),
    "6.1": dict(
        piece=dict(layer='Lógica de negocio', name='Contratos con interfaces', why='Permite que tipos distintos se usen igual, sin que el resto del código sepa cuál es cuál.'),
        incident=dict(
            story='Soporte: sumar las áreas de un plano con un círculo y un cuadrado tumba el servicio con un panic de conversión.',
            log='panic: interface conversion: main.Figura is main.Cuadrado, not main.Circulo\n\ngoroutine 1 [running]:\nmain.sumaRadios(...)\n\tmain.go:16\nmain.main()\n\tmain.go:22 +0xd2',
            code=r'''package main

import "fmt"

type Figura interface{ Area() float64 }

type Circulo struct{ Radio float64 }
type Cuadrado struct{ Lado float64 }

func (c Circulo) Area() float64  { return 3.14 * c.Radio * c.Radio }
func (c Cuadrado) Area() float64 { return c.Lado * c.Lado }

func sumaRadios(figuras []Figura) float64 {
	total := 0.0
	for _, f := range figuras {
		total += f.(Circulo).Radio
	}
	return total
}

func main() {
	fmt.Println(sumaRadios([]Figura{Circulo{Radio: 1}, Cuadrado{Lado: 2}}))
}
''',
            options=[
                'Cuadrado no implementa la interfaz Figura porque le falta un método.',
                'Una interfaz no puede guardarse dentro de un slice.',
                'Se hizo una aserción forzada f.(Circulo) sobre todas las figuras, y el Cuadrado no es un Circulo.',
                'El campo Radio debería ser un entero para poder sumarse.',
            ],
            correct=2,
            why='La aserción f.(Circulo) sin la forma con ok hace panic si el valor guardado es de otro tipo. Pregunta por el comportamiento común (f.Area()) o usa r, ok := f.(Circulo) y trata el caso contrario.'),
        decide=dict(
            kind='tradeoff',
            q='Tu interfaz Figura tiene Area. Otro equipo pide agregar Perimetro, Dibujar y Serializar a la misma interfaz. ¿Qué haces?',
            options=[
                'Mantener interfaces pequeñas por uso (Figura con Area, otra para dibujar) y combinar solo cuando una función de verdad necesite varias.',
                'Agregar todo a Figura para que exista una sola interfaz oficial y completa.',
                'Reemplazar la interfaz por una función gigante con un switch por tipo.',
                'Hacer que cada figura devuelva un map[string]any con todas sus capacidades.',
            ],
            correct=0,
            why='En Go las interfaces se definen donde se consumen y cuanto más pequeñas, más tipos las cumplen y menos se rompe al cambiar. Una interfaz grande te obliga a implementar métodos que nadie usa. Si siempre se usan juntos, entonces una interfaz mayor se justifica.'),
        refactor=dict(
            story='SumaAreas decide a mano el tipo de cada figura con un type switch y repite las fórmulas, en lugar de dejar que cada tipo haga lo suyo.',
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

func (c Circulo) Area() float64 {
	return math.Pi * c.Radio * c.Radio
}

func (c Cuadrado) Area() float64 {
	return c.Lado * c.Lado
}

func SumaAreas(figuras []Figura) float64 {
	total := 0.0
	for i := 0; i < len(figuras); i++ {
		switch v := figuras[i].(type) {
		case Circulo:
			total = total + math.Pi*v.Radio*v.Radio
		case Cuadrado:
			total = total + v.Lado*v.Lado
		}
	}
	return total
}

func main() {
	fmt.Printf("%.2f\n", SumaAreas([]Figura{Circulo{Radio: 1}, Cuadrado{Lado: 2}}))
}
''',
            smells=[
                'Un type switch repite las fórmulas que ya viven en cada Area.',
                'Agregar una figura nueva obligaría a editar SumaAreas.',
                'Se recorre con índice y se acumula con total = total + algo.',
            ],
            rules=[
                ('Sin type switch', '\\.\\(type\\)', 0, 0),
                ('Llama a .Area() de cada figura', '\\.Area\\(\\)', 1, 2),
                ('Sin recorrer con índice', 'for \\w+ := 0;', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import "fmt"

type Animal interface{ Sonido() string }
type Perro struct{}

func (Perro) Sonido() string { return "guau" }

func main() {
	var a Animal
	fmt.Println(a == nil)
	a = Perro{}
	fmt.Println(a.Sonido())
	var p *Perro
	var b Animal = p
	fmt.Println(b == nil)
	_, ok := a.(fmt.Stringer)
	fmt.Println(ok)
}
''',
            options=["true\nguau\nfalse\nfalse", "true\nguau\ntrue\nfalse", "false\nguau\nfalse\nfalse", "true\nguau\nfalse\ntrue"],
            correct=0,
            why="Una interfaz vacía es `nil`, pero una interfaz que guarda un puntero `nil` ya no lo es: lleva el tipo `*Perro` dentro. `Perro` no implementa `Stringer`, así que `ok` es `false`."),
        sabotage=dict(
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

func (c Circulo) Area() float64 {
	return math.Pi * c.Radio * 2
}

func (c Cuadrado) Area() float64 {
	return c.Lado * c.Lado
}

func SumaAreas(figuras []Figura) float64 {
	total := 0.0
	for _, f := range figuras {
		total = f.Area()
	}
	return total
}

func main() {
	fmt.Printf("%.2f\n", SumaAreas([]Figura{Circulo{Radio: 1}, Cuadrado{Lado: 2}}))
}
''',
            story="El agrimensor midió el círculo con la fórmula del perímetro y apuntó solo la última figura. El terreno resultó del tamaño de un posavasos.",
            bugs=2),
        hints=[
            "Una interfaz con un método y dos tipos que lo implementan.",
            "Los tipos no declaran que implementan la interfaz: basta con tener el método.",
            "`SumaAreas` recorre el slice y acumula `f.Area()` con `+=`.",
        ]),
    "6.2": dict(
        piece=dict(layer='Validación y errores', name='Errores con nombre', why='Distingue los fallos por tipo para que el sistema responda distinto a cada uno.'),
        incident=dict(
            story='Soporte: retirar más de lo que hay muestra «error desconocido» y el cajero no ofrece al cliente consultar su saldo.',
            log='error desconocido: retirar 500 de 100: saldo insuficiente',
            code=r'''package main

import (
	"errors"
	"fmt"
)

var ErrSaldoInsuficiente = errors.New("saldo insuficiente")

func retirar(saldo, monto float64) (float64, error) {
	if monto > saldo {
		return saldo, fmt.Errorf("retirar %v de %v: %w", monto, saldo, ErrSaldoInsuficiente)
	}
	return saldo - monto, nil
}

func main() {
	_, err := retirar(100, 500)
	if err == ErrSaldoInsuficiente {
		fmt.Println("Te faltan fondos")
	} else if err != nil {
		fmt.Println("error desconocido:", err)
	}
}
''',
            options=[
                'fmt.Errorf no puede envolver errores y por eso los convierte en texto plano.',
                'El error viene envuelto con %w, así que == contra el centinela ya no coincide: hay que usar errors.Is.',
                'ErrSaldoInsuficiente debería ser un string constante y no un error.',
                'La comparación falla porque monto y saldo son float64.',
            ],
            correct=1,
            why='Al envolver con %w el error devuelto es otro valor que contiene al original; == compara el envoltorio. errors.Is(err, ErrSaldoInsuficiente) recorre la cadena de errores y sí lo encuentra.'),
        decide=dict(
            kind='tradeoff',
            q='Quieres que el llamador sepa cuánto dinero faltó, además de que fue saldo insuficiente. ¿Qué eliges?',
            options=[
                'Seguir con el centinela y meter el monto dentro del texto del mensaje para que el llamador lo lea.',
                'Un tipo de error propio con campos (Faltante) que se detecta con errors.As, manteniendo Unwrap hacia el centinela.',
                'Devolver un segundo valor float64 en todas las funciones del programa.',
                'Un panic con el monto, que el llamador recupera con recover.',
            ],
            correct=1,
            why='Un centinela es lo más simple cuando basta saber qué pasó. Si necesitas datos, un tipo con campos permite leerlos sin analizar texto. Mantén el centinela cuando solo se pregunta si ocurrió; el tipo propio cuesta más código.'),
        refactor=dict(
            story='retirar anida tres niveles de if y else para llegar al caso feliz, que queda enterrado al fondo.',
            code=r'''package main

import (
	"errors"
	"fmt"
)

var ErrSaldoInsuficiente = errors.New("saldo insuficiente")
var ErrMontoInvalido = errors.New("monto inválido")

func retirar(saldo, monto float64) (float64, error) {
	if monto > 0 {
		if monto <= saldo {
			return saldo - monto, nil
		} else {
			return saldo, fmt.Errorf("retirar %v de %v: %w", monto, saldo, ErrSaldoInsuficiente)
		}
	} else {
		return saldo, fmt.Errorf("retirar %v: %w", monto, ErrMontoInvalido)
	}
}

func main() {
	fmt.Println(retirar(100, 30))
	_, err := retirar(100, 500)
	fmt.Println(err, errors.Is(err, ErrSaldoInsuficiente))
}
''',
            smells=[
                'El caso feliz está enterrado al fondo de ifs anidados.',
                'Los else repiten estructura después de un return.',
                'Hay que leer tres niveles de sangría para entender un error.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Como mucho 2 niveles de sangría', '(?m)^\\t{3}\\S', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import (
	"errors"
	"fmt"
)

var ErrBase = errors.New("base")

func main() {
	e1 := fmt.Errorf("capa 1: %w", ErrBase)
	e2 := fmt.Errorf("capa 2: %w", e1)
	fmt.Println(e2)
	fmt.Println(errors.Is(e2, ErrBase), e2 == ErrBase)
	e3 := fmt.Errorf("otra: %v", ErrBase)
	fmt.Println(errors.Is(e3, ErrBase), errors.Unwrap(e1) == ErrBase)
}
''',
            options=["capa 2: capa 1: base\ntrue false\nfalse true", "capa 2: capa 1: base\ntrue true\ntrue true", "capa 1: base\ntrue false\nfalse true", "capa 2: capa 1: base\ntrue false\ntrue true"],
            correct=0,
            why="`%w` envuelve y deja un rastro que `errors.Is` puede seguir capa por capa; con `%v` solo queda el texto y la conexión se pierde. Comparar con `==` no mira dentro del envoltorio."),
        sabotage=dict(
            code=r'''package main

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
		return saldo, fmt.Errorf("retirar %v de %v: %v", monto, saldo, ErrSaldoInsuficiente)
	}
	return saldo, nil
}

func main() {
	fmt.Println(retirar(100, 30))
	_, err := retirar(100, 500)
	fmt.Println(err, errors.Is(err, ErrSaldoInsuficiente))
}
''',
            story="El banco olvidó envolver el error, así que nadie supo por qué falló el retiro; y cuando salió bien, el saldo no se movió. Misterio de oficina.",
            bugs=2),
        hints=[
            "Declara los errores con `errors.New` a nivel de paquete.",
            "Envuélvelos con `fmt.Errorf(\"...: %w\", ErrX)` para que `errors.Is` los reconozca.",
            "Valida primero el monto inválido, luego el saldo insuficiente, y al final devuelve el saldo nuevo.",
        ]),
    "7.1": dict(
        piece=dict(layer='Concurrencia', name='Trabajo en paralelo', why='Reparte el trabajo pesado entre goroutines y reúne los resultados por canales.'),
        incident=dict(
            story='Soporte: el generador de cuadrados se queda colgado y luego muere con «all goroutines are asleep».',
            log='fatal error: all goroutines are asleep - deadlock!\n\ngoroutine 1 [chan receive]:\nmain.cuadradosCanal(0x3)\n\tmain.go:13 +0xd2\nmain.main()\n\tmain.go:20 +0x18',
            code=r'''package main

import "fmt"

func cuadradosCanal(n int) []int {
	ch := make(chan int)
	go func() {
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
	fmt.Println(cuadradosCanal(3))
}
''',
            options=[
                'El canal ch no tiene buffer y por eso solo admite un valor en total.',
                'La goroutine debería lanzarse después del bucle for-range.',
                'append no es seguro entre goroutines y bloquea el programa.',
                'Nadie cierra el canal: el range sigue esperando un valor que nunca llegará y todas las goroutines quedan dormidas.',
            ],
            correct=3,
            why='for v := range ch termina solo cuando el canal se cierra. Quien envía debe cerrarlo al acabar: defer close(ch) dentro de la goroutine. Sin eso, Go detecta el deadlock y aborta.'),
        decide=dict(
            kind='tradeoff',
            q='sumarEnParalelo lanza una goroutine por trozo. Hoy hay 8 trozos grandes; mañana habrá 10 millones de trozos de 3 números. ¿Qué haces?',
            options=[
                'Mantener una goroutine por trozo siempre, porque las goroutines no cuestan nada.',
                'Pasar todo a un solo bucle secuencial en cualquier caso, porque la concurrencia siempre es más lenta.',
                'Con pocos trozos grandes, una goroutine por trozo; con millones de pequeños, un grupo fijo de trabajadores o procesar por lotes.',
                'Lanzar goroutines y no esperarlas, para ahorrar el tiempo de WaitGroup.',
            ],
            correct=2,
            why='Las goroutines son baratas, no gratis: con 10 millones se gasta memoria y planificación para trabajo mínimo. Un número fijo de trabajadores (más o menos los núcleos) reparte bien. Mide antes de optimizar; con trozos pequeños y pocos, el bucle secuencial puede ganar.'),
        refactor=dict(
            story='Un recorrido con índices, un chequeo ok == false y un close suelto al final de la goroutine. Si algo falla antes, el canal nunca se cierra.',
            code=r'''package main

import (
	"fmt"
	"sync"
)

func sumarEnParalelo(trozos [][]int) []int {
	res := make([]int, len(trozos))
	var wg sync.WaitGroup
	for i := 0; i < len(trozos); i++ {
		wg.Add(1)
		go func(i int) {
			defer wg.Done()
			s := 0
			for j := 0; j < len(trozos[i]); j++ {
				s = s + trozos[i][j]
			}
			res[i] = s
		}(i)
	}
	wg.Wait()
	return res
}

func cuadradosCanal(n int) []int {
	ch := make(chan int)
	go func() {
		for i := 1; i <= n; i++ {
			ch <- i * i
		}
		close(ch)
	}()
	var out []int
	for {
		v, ok := <-ch
		if ok == false {
			break
		}
		out = append(out, v)
	}
	return out
}

func main() {
	fmt.Println(sumarEnParalelo([][]int{{1, 2, 3}, {4, 5}, {}}))
	fmt.Println(cuadradosCanal(5))
}
''',
            smells=[
                'Se recorren los trozos con índices cuando range lo hace más claro.',
                'El canal se cierra al final del cuerpo, no de forma garantizada.',
                'Un bucle infinito con break hace a mano lo que range ya sabe hacer.',
            ],
            rules=[
                ('Recorre con range', 'for \\w+ := 0;', 0, 0),
                ('Cierre garantizado con defer', 'defer close', 1, 1),
                ('Sin comparar con false', '== false', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import (
	"fmt"
	"sync"
)

func main() {
	ch := make(chan int, 2)
	ch <- 1
	ch <- 2
	close(ch)
	for v := range ch {
		fmt.Print(v, " ")
	}
	v, ok := <-ch
	fmt.Println(v, ok)
	var wg sync.WaitGroup
	var mu sync.Mutex
	n := 0
	for i := 0; i < 50; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			mu.Lock()
			n++
			mu.Unlock()
		}()
	}
	wg.Wait()
	fmt.Println(n)
}
''',
            options=["1 2 0 true\n50", "1 2 2 false\n50", "1 2 0 false\n50", "1 2 0 false\n49"],
            correct=2,
            why="Un canal cerrado sigue entregando lo que tenía guardado; cuando se vacía, recibe el valor cero y `ok` en `false`. El `Mutex` evita que 50 goroutines pisen el contador."),
        sabotage=dict(
            code=r'''package main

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
				s = n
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
		for i := 1; i < n; i++ {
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
            story="Cinco cocineros sumaron los ingredientes sin ponerse de acuerdo: uno se quedó con el último, otro olvidó el último cuadrado. El menú salió raro.",
            bugs=2),
        hints=[
            "Una goroutine por trozo, y `sync.WaitGroup` para esperar a todas.",
            "Cada goroutine escribe en `res[i]`: su propia posición, sin pelearse.",
            "Para el canal: una goroutine envía `i * i` y hace `close(ch)`; quien recibe usa `range`.",
        ]),
    "7.2": dict(
        piece=dict(layer='API/Endpoints', name='Serialización JSON', why='Convierte los datos a JSON y de vuelta para hablar con cualquier cliente.'),
        incident=dict(
            story='Soporte: la API de productos responde «{}» para todo; el catálogo del front aparece vacío.',
            log='{} <nil>',
            code=r'''package main

import (
	"encoding/json"
	"fmt"
)

type Producto struct {
	nombre string
	precio float64
}

func main() {
	p := Producto{nombre: "Té", precio: 2.5}
	b, err := json.Marshal(p)
	fmt.Println(string(b), err)
}
''',
            options=[
                'Los campos empiezan con minúscula: no son exportados y encoding/json no puede verlos.',
                'json.Marshal solo funciona con maps y no con structs.',
                'Falta la etiqueta json en cada campo; sin ella Marshal devuelve vacío.',
                'El precio debería ser un string para poder serializarse.',
            ],
            correct=0,
            why='El paquete json solo serializa campos exportados (los que empiezan con mayúscula). Renómbralos a Nombre y Precio y agrega etiquetas json:"nombre" para controlar el nombre en el JSON. Marshal no da error, por eso el fallo es silencioso.'),
        decide=dict(
            kind='edge',
            q='deJSON recibe {"nombre":"Té"} sin precio ni stock. Con int y float64 el producto queda con precio 0 y stock 0. ¿Qué haces si esos ceros significan cosas distintas de «no vino»?',
            options=[
                'Usar punteros (*float64, *int) o validar los campos obligatorios, para poder distinguir ausente de cero.',
                'Dejarlo así: un precio 0 siempre es un valor válido y nadie lo notará.',
                'Rechazar cualquier JSON que contenga un cero en algún campo.',
                'Convertir todos los campos a string y revisar si están vacíos.',
            ],
            correct=0,
            why='Con tipos simples Go no distingue campo ausente de campo en cero. Un puntero queda nil cuando falta. Si un 0 vale tanto como «sin dato», el tipo simple es más cómodo; si no, el puntero o una validación evita regalar productos a precio cero.'),
        refactor=dict(
            story='Las dos funciones tienen un else que sobra tras el return, y una variable temporal que no aporta.',
            code=r'''package main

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
	} else {
		var texto string
		texto = string(b)
		return texto, nil
	}
}

func deJSON(texto string) (Producto, error) {
	var p Producto
	err := json.Unmarshal([]byte(texto), &p)
	if err != nil {
		return Producto{}, err
	} else {
		return p, nil
	}
}

func main() {
	s, _ := aJSON(Producto{Nombre: "Té", Precio: 2.5, Stock: 10})
	fmt.Println(s)
	fmt.Println(deJSON(s))
}
''',
            smells=[
                'Hay else después de un return en las dos funciones.',
                'Una variable temporal copia un valor que ya se podía devolver.',
                'deJSON separa el error del resultado cuando ambos ya vienen juntos.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Sin var texto', '\\bvar texto\\b', 0, 0),
                ('Como mucho 30 líneas con código', '(?m)^[ \\t]*\\S', 0, 30),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import (
	"encoding/json"
	"fmt"
)

type U struct {
	Nombre string `json:"nombre"`
	edad   int
	Mail   string `json:"mail,omitempty"`
}

func main() {
	b, _ := json.Marshal(U{"Ana", 30, ""})
	fmt.Println(string(b))
	var u U
	err := json.Unmarshal([]byte(`{"nombre":"Luis","edad":5,"extra":1}`), &u)
	fmt.Println(u.Nombre, u.edad, err)
}
''',
            options=["{\"nombre\":\"Ana\",\"edad\":30,\"mail\":\"\"}\nLuis 5 <nil>", "{\"nombre\":\"Ana\"}\nLuis 0 <nil>", "{\"nombre\":\"Ana\",\"mail\":\"\"}\nLuis 0 <nil>", "{\"nombre\":\"Ana\"}\nLuis 5 <nil>"],
            correct=1,
            why="Los campos que empiezan en minúscula no se exportan, así que JSON los ignora al leer y al escribir. `omitempty` omite el campo si está vacío; las claves de más se descartan sin error."),
        sabotage=dict(
            code=r'''package main

import (
	"encoding/json"
	"fmt"
)

type Producto struct {
	Nombre string  `json:"nombre"`
	Precio float64 `json:"price"`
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
	err := json.Unmarshal([]byte(texto), p)
	return p, err
}

func main() {
	s, _ := aJSON(Producto{Nombre: "Té", Precio: 2.5, Stock: 10})
	fmt.Println(s)
	fmt.Println(deJSON(s))
}
''',
            story="La tienda en línea escribió price en el JSON, y su socio esperaba precio. Además el cargador no recibió la dirección del producto: todo llegó vacío.",
            bugs=2),
        hints=[
            "Los campos del struct deben empezar en mayúscula y llevar etiquetas `json:\"...\"`.",
            "`json.Marshal` devuelve bytes y error; conviértelos con `string(b)`.",
            "`json.Unmarshal([]byte(texto), &p)` necesita la dirección de `p` para llenarla.",
        ]),
    "8.1": dict(
        piece=dict(layer='API/Endpoints', name='Enrutador HTTP', why='Recibe método, ruta y cuerpo, y responde con el código de estado y el JSON correctos.'),
        incident=dict(
            story='Soporte: mandar texto basura a POST /productos responde 201 y crea un producto sin nombre.',
            log='201 {"id":3,"nombre":""}',
            code=r'''package main

import (
	"encoding/json"
	"fmt"
)

type producto struct {
	ID     int    `json:"id"`
	Nombre string `json:"nombre"`
}

func crear(cuerpo string) (int, string) {
	var p producto
	_ = json.Unmarshal([]byte(cuerpo), &p)
	p.ID = 3
	b, _ := json.Marshal(p)
	return 201, string(b)
}

func main() {
	fmt.Println(crear("esto no es json"))
}
''',
            options=[
                'json.Marshal debería devolver 400 automáticamente cuando el cuerpo es basura.',
                'El código de estado 201 está prohibido para el método POST.',
                'Se ignora el error de json.Unmarshal: con un cuerpo inválido p queda en cero y el handler responde 201 igual.',
                'El campo ID no puede asignarse después de declarar la variable p.',
            ],
            correct=2,
            why='Unmarshal devuelve un error cuando el JSON no es válido y aquí se descartó con _. Revísalo: if err != nil { return 400, ... } antes de usar p. Después valida que el nombre no venga vacío (422).'),
        decide=dict(
            kind='tradeoff',
            q='Tu Manejar tiene 3 rutas dentro de un switch. El producto crecerá a 40 rutas con varios métodos. ¿Qué haces?',
            options=[
                'Seguir con un switch gigante, un solo archivo con todo a la vista.',
                'Crear un archivo distinto por ruta y un if gigante que los llame.',
                'Un switch sobre el texto completo «método ruta» con 40 casos.',
                'Pasar a una tabla ruta y método que apunta a funciones manejadoras, aunque hoy el switch sea más corto.',
            ],
            correct=3,
            why='Con 3 rutas el switch es claro y no merece abstracción. Con 40 la tabla permite probar cada manejador por separado y agregar rutas sin tocar la lógica de despacho. Cámbialo cuando el mantenimiento duela, no antes.'),
        refactor=dict(
            story='Manejar es un mar de if-else anidados donde el mensaje de método no permitido se repite y el JSON se escribe a mano.',
            code=r'''package main

import (
	"encoding/json"
	"fmt"
	"strings"
)

type producto struct {
	ID     int    `json:"id"`
	Nombre string `json:"nombre"`
}

func Manejar(metodo, ruta, cuerpo string) (int, string) {
	if ruta == "/saludo" {
		if metodo == "GET" {
			return 200, `{"mensaje":"hola"}`
		} else {
			return 405, `{"error":"método no permitido"}`
		}
	} else if ruta == "/productos" {
		if metodo == "GET" {
			return 200, `[{"id":1,"nombre":"Teclado"},{"id":2,"nombre":"Mouse"}]`
		} else if metodo == "POST" {
			var p producto
			err := json.Unmarshal([]byte(cuerpo), &p)
			if err != nil {
				return 400, `{"error":"json inválido"}`
			} else {
				if strings.TrimSpace(p.Nombre) == "" {
					return 422, `{"error":"nombre requerido"}`
				} else {
					p.ID = 3
					b, _ := json.Marshal(p)
					return 201, string(b)
				}
			}
		} else {
			return 405, `{"error":"método no permitido"}`
		}
	} else {
		return 404, `{"error":"no encontrado"}`
	}
}

func main() {
	fmt.Println(Manejar("GET", "/saludo", ""))
	fmt.Println(Manejar("POST", "/productos", `{"nombre":"Cable"}`))
	fmt.Println(Manejar("DELETE", "/productos", ""))
}
''',
            smells=[
                'Los else anidados esconden el caso normal entre ramas de error.',
                'El mensaje de método no permitido está copiado tres veces.',
                'Las respuestas de error se escriben a mano en vez de armarse con una función.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('El mensaje de 405 aparece como mucho dos veces', 'método no permitido', 1, 2),
                ('Como mucho 60 líneas con código', '(?m)^[ \\t]*\\S', 0, 60),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import (
	"encoding/json"
	"fmt"
)

func main() {
	codigos := map[int]string{200: "OK", 404: "No encontrado"}
	fmt.Println(codigos[201] == "", codigos[404])
	var cuerpo struct {
		Id int `json:"id"`
	}
	err := json.Unmarshal([]byte("{mal"), &cuerpo)
	fmt.Println(err != nil, cuerpo.Id)
	b, _ := json.Marshal(map[string]any{"z": 1, "a": []int{}, "n": nil})
	fmt.Println(string(b))
}
''',
            options=["false No encontrado\ntrue 0\n{\"z\":1,\"a\":[],\"n\":null}", "true No encontrado\nfalse 0\n{\"a\":[],\"n\":null,\"z\":1}", "true No encontrado\ntrue 0\n{\"a\":null,\"n\":null,\"z\":1}", "true No encontrado\ntrue 0\n{\"a\":[],\"n\":null,\"z\":1}"],
            correct=3,
            why="Una clave ausente da el valor cero (texto vacío). Un JSON roto devuelve error y deja el struct intacto. `json.Marshal` ordena las claves de un map alfabéticamente."),
        sabotage=dict(
            code=r'''package main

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
			p.ID = 1
			return 200, aJSON(p)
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
            story="El servidor respondió 200 a la creación y le dio el id 1 al tercer producto. Dos Teclados en el inventario y un Mouse celoso.",
            bugs=2),
        hints=[
            "Un `switch` sobre la ruta y, dentro de cada ruta conocida, otro sobre el método.",
            "Los errores devuelven un código y un JSON con la clave `error`; el cuerpo del POST se decodifica con `json.Unmarshal`.",
            "Si el JSON no se puede leer es 400; si se lee pero el nombre está vacío, 422.",
        ]),
    "8.2": dict(
        piece=dict(layer='Lógica de negocio', name='Utilidades genéricas', why='Filtra, transforma y compara colecciones de cualquier tipo sin repetir código.'),
        incident=dict(
            story='Soporte: la API devuelve «pares»: null en vez de una lista vacía y el front se rompe al llamar a .map().',
            log='{"pares":null}',
            code=r'''package main

import (
	"encoding/json"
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

func main() {
	pares := Filtrar([]int{1, 3, 5}, func(n int) bool { return n%2 == 0 })
	b, _ := json.Marshal(map[string]any{"pares": pares})
	fmt.Println(string(b))
}
''',
            options=[
                'json.Marshal no sabe serializar slices genéricos y escribe null.',
                'Cuando nada coincide, out sigue siendo un slice nil, y json lo serializa como null en vez de [].',
                'Filtrar debería devolver un puntero al slice para evitar el nil.',
                'El predicado f recibe una copia de cada elemento y por eso nunca coincide.',
            ],
            correct=1,
            why='Un slice declarado con var out []T es nil, y un nil se serializa como null. Inicializa con out := []T{} (o make([]T, 0)) para que el resultado vacío sea una lista vacía real.'),
        decide=dict(
            kind='edge',
            q='Maximo asume un slice con elementos. Un día alguien lo llama con una lista vacía y xs[0] hace panic. ¿Qué decides?',
            options=[
                'Cambiar la firma a (T, bool) o a un error, para que el llamador sepa si había un máximo y decida qué hacer.',
                'Devolver el valor cero del tipo, así nunca falla y todos contentos.',
                'Dejar el panic y confiar en recuperarlo con recover en alguna capa superior.',
                'Agregar un comentario de «no llamar con listas vacías» y listo.',
            ],
            correct=0,
            why='Devolver 0 se confunde con un máximo real (por ejemplo en una lista de negativos). Un bool o un error hacen explícito el caso vacío. Si el contrato garantiza listas no vacías y se valida en la frontera, mantener la firma simple es razonable.'),
        refactor=dict(
            story='Los tres genéricos recorren con índices, comparan con == true y dejan el código lleno de xs[i] repetido.',
            code=r'''package main

import (
	"cmp"
	"fmt"
)

func Filtrar[T any](xs []T, f func(T) bool) []T {
	var out []T
	for i := 0; i < len(xs); i++ {
		if f(xs[i]) == true {
			out = append(out, xs[i])
		}
	}
	return out
}

func Mapear[T, U any](xs []T, f func(T) U) []U {
	out := make([]U, 0)
	for i := 0; i < len(xs); i++ {
		out = append(out, f(xs[i]))
	}
	return out
}

func Maximo[T cmp.Ordered](xs []T) T {
	m := xs[0]
	for i := 1; i < len(xs); i++ {
		if xs[i] > m {
			m = xs[i]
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
            smells=[
                'Se recorre con un índice y se repite xs[i] en cada línea.',
                'Se compara un bool con true, que ya es verdadero o falso por sí solo.',
                'Los tres genéricos tienen el mismo patrón de recorrido escrito a mano.',
            ],
            rules=[
                ('Recorre con range', 'for \\w+ := [01];', 0, 0),
                ('Sin comparar con true', '== true', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import "fmt"

func Primero[T any](xs []T) T { return xs[0] }

func Suma[T int | float64](xs []T) T {
	var s T
	for _, x := range xs {
		s += x
	}
	return s
}

func main() {
	fmt.Println(Primero([]string{"a", "b"}), Suma([]float64{1.5, 2}), Suma([]int{}))
	fmt.Printf("%T %T\n", Primero([]int{1}), Suma([]float64{1}))
}
''',
            options=["a 3 0\nint float64", "a 3.5 0.0\nint float64", "a 3.5 0\nint float64", "a 3.5 0\nT T"],
            correct=2,
            why="Go infiere `T` a partir del argumento: `Suma([]float64{...})` devuelve `float64` y `Suma([]int{})` un entero 0. `%T` muestra el tipo real, no la letra genérica."),
        sabotage=dict(
            code=r'''package main

import (
	"cmp"
	"fmt"
)

func Filtrar[T any](xs []T, f func(T) bool) []T {
	var out []T
	for _, x := range xs {
		if !f(x) {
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
		if x < m {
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
            story="La función genérica Maximo devolvió el mínimo y Filtrar se quedó con todo lo que debía tirar. Funciona con cualquier tipo, hasta con los errores.",
            bugs=2),
        hints=[
            "Un parámetro de tipo va entre corchetes antes de los normales: `[T any]`.",
            "`Maximo` necesita `cmp.Ordered` para poder comparar con `>`.",
            "`Filtrar` agrega a un slice nuevo solo cuando `f(x)` es `true`; `Mapear` crea un `[]U` con `f(x)` de cada elemento.",
        ]),
    "8.3": dict(
        piece=dict(layer='Modelo de datos', name='Almacén de tareas', why='Guarda, completa y consulta las tareas del sistema en un almacén propio.'),
        incident=dict(
            story='Soporte: el usuario marca una tarea como hecha, la app dice «ok», pero la tarea sigue apareciendo como pendiente.',
            log='<nil>\n[{1 Estudiar Go false}]',
            code=r'''package main

import "fmt"

type Tarea struct {
	ID     int
	Titulo string
	Hecha  bool
}

type Almacen struct{ tareas []Tarea }

func (a *Almacen) Completar(id int) error {
	for _, t := range a.tareas {
		if t.ID == id {
			t.Hecha = true
			return nil
		}
	}
	return fmt.Errorf("no existe la tarea %d", id)
}

func main() {
	a := &Almacen{tareas: []Tarea{{1, "Estudiar Go", false}}}
	fmt.Println(a.Completar(1))
	fmt.Println(a.tareas)
}
''',
            options=[
                'Completar tiene receptor puntero y por eso no puede modificar el slice.',
                'El campo Hecha es un bool y Go no permite asignar true a un bool de un struct.',
                'El método debería devolver la tarea modificada para que el cambio se guarde.',
                'El for-range entrega una copia de cada Tarea: se marca la copia y la tarea guardada en el slice no cambia.',
            ],
            correct=3,
            why='En for _, t := range, t es una copia del elemento. Modifica por índice: for i := range a.tareas { if a.tareas[i].ID == id { a.tareas[i].Hecha = true } }, o guarda punteros en el slice.'),
        decide=dict(
            kind='tradeoff',
            q='El almacén guarda las tareas en un slice y Completar las busca una por una. Hoy hay 50 tareas por usuario; el plan es llegar a 5 millones en total. ¿Qué haces?',
            options=[
                'Dejar el slice mientras sean pocas, y pasar a un map por ID cuando la búsqueda duela, aceptando que ordenar exige un paso extra.',
                'Cambiar a un map ya mismo en todos los casos, porque la búsqueda lineal siempre es un error.',
                'Guardar las tareas en un archivo de texto y releerlo en cada llamada.',
                'Mantener el slice y mover un mutex global para cada búsqueda por ID.',
            ],
            correct=0,
            why='Con 50 elementos una búsqueda lineal tarda microsegundos y el slice conserva el orden gratis. Con millones, un map por ID da búsqueda directa pero pierde el orden. Mide el costo real antes de complicar la estructura.'),
        refactor=dict(
            story='El almacén funciona, pero las búsquedas usan índices a mano, hay else tras los return y los booleanos se comparan con true o false.',
            code=r'''package main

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
	} else {
		t := Tarea{ID: len(a.tareas) + 1, Titulo: titulo}
		a.tareas = append(a.tareas, t)
		return t, nil
	}
}

func (a *Almacen) Completar(id int) error {
	for i := 0; i < len(a.tareas); i++ {
		if a.tareas[i].ID == id {
			a.tareas[i].Hecha = true
			return nil
		}
	}
	return fmt.Errorf("no existe la tarea %d", id)
}

func (a *Almacen) Pendientes() []Tarea {
	var out []Tarea
	for i := 0; i < len(a.tareas); i++ {
		if a.tareas[i].Hecha == false {
			out = append(out, a.tareas[i])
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
            smells=[
                'Se recorre con un índice a mano en lugar de usar range.',
                'Agregar lleva un else tras un return.',
                'Se compara un bool con false para negarlo.',
            ],
            rules=[
                ('Sin else', '\\belse\\b', 0, 0),
                ('Sin recorrer con índice', 'for \\w+ := 0;', 0, 0),
                ('Sin comparar con true o false', '== (true|false)', 0, 0),
            ],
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
'''),
        predict=dict(
            code=r'''package main

import "fmt"

type T struct {
	N string
	H bool
}

func main() {
	ts := []T{{"a", false}, {"b", false}}
	for _, t := range ts {
		t.H = true
	}
	fmt.Println(ts)
	for i := range ts {
		ts[i].H = true
	}
	fmt.Println(ts)
	ps := []*T{{"c", false}}
	for _, p := range ps {
		p.H = true
	}
	fmt.Println(*ps[0])
}
''',
            options=["[{a true} {b true}]\n[{a true} {b true}]\n{c true}", "[{a false} {b false}]\n[{a true} {b true}]\n{c true}", "[{a false} {b false}]\n[{a false} {b false}]\n{c false}", "[{a false} {b false}]\n[{a true} {b true}]\n{c false}"],
            correct=1,
            why="En `for _, t := range` la variable `t` es una copia del elemento, así que cambiarla no afecta al slice. Con el índice o con punteros sí se modifica el original."),
        sabotage=dict(
            code=r'''package main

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
	t := Tarea{ID: len(a.tareas), Titulo: titulo}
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
		if t.Hecha {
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
            story="El gestor numeró las tareas desde cero y mostró como pendientes las que ya estaban hechas. El equipo celebra lo que aún no hizo.",
            bugs=2),
        hints=[
            "Un struct `Almacen` con un slice de `Tarea` y métodos con receptor puntero.",
            "El id sale de un contador que solo avanza cuando la tarea se agrega; `Completar` recorre por índice para modificar de verdad.",
            "Un título solo de espacios también es vacío (`strings.TrimSpace`), y `ExportarJSON` debe partir de un slice no nulo para dar `[]`.",
        ]),
}
