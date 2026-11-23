# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Despertando al gopher", "Primer Println", "Tu primer programa compilado: rápido, sencillo y sin adornos."),
    2: ("Decisiones y vueltas", "Domador de Bucles", "Aprende a elegir caminos y a repetir con el único bucle de Go."),
    3: ("Cajas y diccionarios", "Señor de los Slices", "Guarda muchos datos en fila y búscalos por clave en un instante."),
    4: ("Errores como valores", "Cazador de err", "Funciones con varios retornos y el famoso if err != nil."),
    5: ("Tipos a tu medida", "Arquitecto de Structs", "Crea tus propios tipos, con métodos y punteros."),
    6: ("Contratos y fallos elegantes", "Maestro de Interfaces", "Polimorfismo sin herencia y errores que cuentan su historia."),
    7: ("Todo a la vez", "Ninja de Goroutines", "Concurrencia al estilo Go y el idioma de las APIs: JSON."),
    8: ("Modo backend", "Maestro Go", "Genéricos, un handler de API y un proyecto de portafolio."),
}

FUN = {
    "1.1": dict(
        hook="Go compila en segundos y entrega un ejecutable que puedes copiar a cualquier servidor. Empecemos por lo más pequeño: saludar.",
        dato="Go fue diseñado en Google por Robert Griesemer, Rob Pike y Ken Thompson, y se presentó públicamente en 2009. La versión 1.0 salió en 2012.",
        bug="Importar un paquete y no usarlo: Go se niega a compilar con `imported and not used`."),
    "1.2": dict(
        hook="Go es estricto con los tipos: no te deja sumar un entero con un decimal. Al principio molesta, después te salva de errores tontos.",
        dato="Si declaras una variable y no la usas, el programa no compila. Los autores de Go lo decidieron a propósito para mantener el código limpio.",
        bug="Calcular `7 / 2` con enteros y esperar `3.5`: Go devuelve `3` porque trunca."),
    "1.3": dict(
        hook="Tu programa ya sabe hablar; ahora le toca escuchar. Con `bufio` lees líneas y con `strconv` las conviertes en números.",
        dato="`bufio.Scanner` lee por defecto líneas de hasta 64 KB. Para líneas más largas se le amplía el búfer con `Buffer`.",
        bug="Olvidar que `ParseFloat` devuelve un `error` y usar el resultado sin revisarlo: con texto inválido obtienes 0 sin enterarte."),
    "2.1": dict(
        hook="`if` y `switch` en Go van sin paréntesis y sin `break`: el lenguaje quitó el ruido para que solo queden las decisiones.",
        dato="Cada `case` de un `switch` en Go termina solo: no hay que escribir `break`, a diferencia de C o Java.",
        bug="Poner la llave `{` en la línea siguiente al `if`: Go inserta un punto y coma y el compilador protesta."),
    "2.2": dict(
        hook="Un solo bucle para gobernarlos a todos: `for` hace de for, de while y de bucle infinito.",
        dato="Go no tiene la palabra `while`. El bucle `for condición { }` cumple ese papel.",
        bug="Un bucle `for` sin condición que nunca llega a un `break`: tu programa gira para siempre."),
    "3.1": dict(
        hook="Los slices son la lista del día a día en Go: crecen, se cortan y se recorren con `range`.",
        dato="Un slice no guarda los datos: apunta a un arreglo subyacente con una longitud y una capacidad.",
        bug="Escribir `append(xs, 4)` sin guardar el resultado: el slice original no cambia."),
    "3.2": dict(
        hook="Un map es la agenda del teléfono: das el nombre y te devuelve el número al instante, sin hojear página por página.",
        dato="El orden de recorrido de un map es aleatorio a propósito en Go, para que nadie dependa de un orden que no existe.",
        bug="Escribir en un map declarado con `var m map[string]int` sin `make`: pánico por map nil."),
    "4.1": dict(
        hook="En Go no hay excepciones. Las funciones devuelven el error junto al resultado y tú decides qué hacer.",
        dato="Go no tiene `try` ni `catch`: el manejo de errores es explícito con `if err != nil`.",
        bug="Ignorar el error con `_` y seguir con un valor inválido; el fallo reaparece mucho más tarde."),
    "4.2": dict(
        hook="Un texto en Go son bytes UTF-8. Si quieres letras de verdad, necesitas conocer las runes.",
        dato="`len(\"ñ\")` es 2 porque la `ñ` ocupa 2 bytes en UTF-8; `len([]rune(\"ñ\"))` es 1.",
        bug="Recorrer un texto con tildes por índices de byte y partir una letra por la mitad."),
    "5.1": dict(
        hook="Sin clases ni herencia, Go construye todo con structs y métodos. Menos magia, más claridad.",
        dato="`gofmt` formatea el código de Go de una única manera, así que los equipos no discuten sobre estilo.",
        bug="Olvidar la mayúscula en el nombre de un campo y descubrir luego que no es visible fuera del paquete."),
    "5.2": dict(
        hook="Go pasa copias. Si quieres que una función cambie algo, dale su dirección: un puntero.",
        dato="Los punteros de Go no admiten aritmética como los de C, lo que evita toda una familia de errores.",
        bug="Usar un método con receptor por valor esperando modificar el struct: cambias una copia."),
    "6.1": dict(
        hook="Si camina como pato y hace cuac, es un pato: las interfaces de Go se cumplen solas.",
        dato="La interfaz `io.Reader` de la librería estándar tiene un solo método, y la implementan archivos, conexiones de red y mucho más.",
        bug="Definir los métodos con receptor puntero y luego usar el valor (no el puntero) como la interfaz: no compila."),
    "6.2": dict(
        hook="Un error con contexto vale oro: envuélvelo con `%w` y quien lo reciba aún podrá reconocer la causa.",
        dato="`errors.Is` y `errors.As` llegaron en Go 1.13 junto al verbo `%w` de `fmt.Errorf`.",
        bug="Comparar el texto del mensaje de error con `==` en vez de usar `errors.Is`."),
    "7.1": dict(
        hook="Lanzar mil tareas a la vez cuesta una palabra: `go`. Coordinarlas bien es el verdadero arte.",
        dato="Las goroutines empiezan con una pila de apenas unos pocos kilobytes, por eso puedes tener cientos de miles.",
        bug="Olvidar `wg.Wait()` y que `main` termine antes que las goroutines."),
    "7.2": dict(
        hook="JSON es el idioma de las APIs, y Go lo habla de fábrica con un paquete de la librería estándar.",
        dato="Para leer y escribir JSON en Go no instalas nada: `encoding/json` viene en la librería estándar desde las primeras versiones.",
        bug="Poner un campo en minúscula y ver que desaparece del JSON: solo los campos exportados se convierten."),
    "8.1": dict(
        hook="Toda API es, en el fondo, una pregunta y una respuesta con número de estado. Hoy escribes al que responde.",
        dato="La librería estándar de Go incluye `net/http`, con la que se puede levantar un servidor web sin frameworks.",
        bug="Devolver 200 con un mensaje de error en el cuerpo: los clientes miran el código, no el texto."),
    "8.2": dict(
        hook="Un `Maximo` que sirve para enteros, decimales y textos, escrito una sola vez. Eso son los genéricos.",
        dato="Los genéricos llegaron a Go en la versión 1.18, publicada en marzo de 2022.",
        bug="Usar `any` como restricción y luego intentar comparar con `<`: hace falta `cmp.Ordered`."),
    "8.3": dict(
        hook="Último nivel: juntas todo en un gestor de tareas que ya podrías colgar de una API real.",
        dato="Programas muy conocidos como Docker y Kubernetes están escritos en Go.",
        bug="Devolver un slice `nil` y encontrarte con `null` en el JSON en vez de `[]`."),
}
