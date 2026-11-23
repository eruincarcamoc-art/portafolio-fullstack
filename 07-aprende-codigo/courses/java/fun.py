# -*- coding: utf-8 -*-
# Capa divertida: gancho, dato curioso y error clásico por lección; nombres y trofeos por semana.

WEEK_FUN = {
    1: ("Despertando al robot", "Primer Hola", "Tu compu es un robot obediente y muy literal. Hoy le das sus primeras órdenes."),
    2: ("Decisiones y vueltas", "Domador de Bucles", "Tu programa aprende a elegir caminos y a repetir lo aburrido por ti."),
    3: ("Cajas y recetas", "Chef de Métodos", "Guarda muchos datos en fila y escribe recetas que puedes cocinar mil veces."),
    4: ("Palabras y listas", "Hechicero de Strings", "Manipula texto como un mago y crea listas que crecen solas."),
    5: ("Fábrica de objetos", "Arquitecto", "Diseña planos (clases) y construye objetos a tu gusto."),
    6: ("Familias y contratos", "Rey del Polimorfismo", "Herencia, interfaces y objetos que se comportan a su manera."),
    7: ("Mapas y catástrofes", "A Prueba de Balas", "Diccionarios para buscar al instante y escudos contra errores."),
    8: ("Modo pro", "Maestro Java", "Código moderno, elegante y tu primer proyecto de portafolio."),
}

FUN = {
    "1.1": dict(
        hook="Tu computadora es un robot muy obediente y muy literal. Hoy le das su primera orden. Si olvidas un punto y coma, te mirará como un perro al que le hablas en chino.",
        dato="Imprimir «Hello, World» es la primera prueba de casi todo programador desde los años 70. Saltársela dicen que trae mala suerte. No hay evidencia, pero ¿para qué arriesgar?",
        bug="Olvidar el `;` al final de la línea. Java te dirá `expected ;` y tú jurarás que ahí estaba."),
    "1.2": dict(
        hook="Una variable es una cajita con etiqueta. Java es tan estricto que si la etiqueta dice `int`, no te deja guardar adentro una pizza.",
        dato="Java tiene solo 8 tipos primitivos: `byte`, `short`, `int`, `long`, `float`, `double`, `boolean` y `char`. Todo lo demás es un objeto.",
        bug="Dividir enteros y esperar decimales: `7 / 2` da `3`. Tu calculadora no mintió; Java solo fue muy literal."),
    "1.3": dict(
        hook="Hasta ahora tu programa hablaba solo, como tú en la ducha. Con `Scanner` por fin te escucha.",
        dato="`Scanner` llegó con Java 5, en 2004. Antes, leer del teclado era un trámite bastante más feo.",
        bug="Usar `nextInt()` y luego `nextLine()`: el Enter queda pendiente y Java lee una línea vacía. Les pasa a todos."),
    "2.1": dict(
        hook="Ahora tu programa aprende a decidir. Es un guardia de discoteca: si cumples la condición entras, si no, vas a la otra puerta.",
        dato="El operador ternario `cond ? a : b` es un `if` en una línea. Úsalo con moderación o tus compañeros te odiarán.",
        bug="Comparar `String` con `==`. A veces parece funcionar y a veces no: un bug fantasma. Usa `equals`."),
    "2.2": dict(
        hook="Los bucles sirven para lo que no quieres hacer mil veces. Por eso existen las computadoras.",
        dato="`while (true)` no siempre es un error: los servidores y los videojuegos viven dentro de un bucle infinito a propósito.",
        bug="Olvidar el `i++` y dejar tu compu girando para siempre. `Ctrl + C` es tu botón de escape."),
    "3.1": dict(
        hook="Un arreglo es un tren con vagones numerados... que empiezan en 0. Sí, Java cuenta desde cero. No es un error, es una forma de vida.",
        dato="Un arreglo de un millón de `int` ocupa unos 4 MB. Java los recorre en un parpadeo.",
        bug="Pedir `a[5]` en un arreglo de 5 elementos: `ArrayIndexOutOfBoundsException`. El último vagón es el 4."),
    "3.2": dict(
        hook="Un método es una receta: la escribes una vez y la cocinas las veces que quieras.",
        dato="Si buscas «recursividad» en Google, te sugiere «recursividad». Es el chiste favorito de los programadores.",
        bug="Recursión sin caso base: `StackOverflowError`. Sí, la famosa web para programadores se llama como este error."),
    "4.1": dict(
        hook="Los `String` en Java son como tatuajes: no cambian. Si quieres otro, te hacen uno nuevo.",
        dato="Hacer `texto += x` dentro de un bucle largo crea montones de Strings desechables. Por eso existe `StringBuilder`.",
        bug="Escribir `s.toUpperCase();` y esperar que `s` cambie. Hay que guardar el resultado: `s = s.toUpperCase();`."),
    "4.2": dict(
        hook="`ArrayList` es el arreglo con superpoderes: crece cuando se lo pides y nunca se queja de falta de espacio.",
        dato="Por dentro, un `ArrayList` es un arreglo normal que se agranda (más o menos un 50 %) cada vez que se llena.",
        bug="Borrar elementos dentro de un for-each: `ConcurrentModificationException`. Usa `removeIf`."),
    "5.1": dict(
        hook="Una clase es el plano de una casa; los objetos son las casas. Con un plano puedes construir mil casas y pintar cada una de otro color.",
        dato="En Java todo lo que no es primitivo es un objeto, incluso los arreglos.",
        bug="`NullPointerException`: tienes la variable pero nunca hiciste `new`. Es el error más famoso del mundo Java."),
    "5.2": dict(
        hook="Encapsular es poner un portero a la puerta de tus datos. Nadie cambia el saldo de la cuenta sin pasar por `depositar()`.",
        dato="Los getters y setters son tan comunes que cualquier IDE los genera con un clic.",
        bug="Dejar atributos `public` «para ir más rápido». Después alguien guarda `edad = -300` y el programa se cree que es un vampiro."),
    "6.1": dict(
        hook="Herencia: el hijo recibe cosas del padre sin pedirlas. Pero a diferencia de la vida real, aquí puede cambiarlas con `@Override`.",
        dato="En Java todas las clases heredan de `Object`, aunque no lo escribas. Por eso todo objeto tiene `toString()`.",
        bug="Olvidar `super(...)` cuando el constructor del padre pide parámetros. El compilador se enoja."),
    "6.2": dict(
        hook="Una interfaz es un contrato de trabajo: no dice cómo lo haces, solo que debes saber hacerlo.",
        dato="Desde Java 8, una interfaz puede traer métodos `default` ya implementados.",
        bug="Implementar un método de interfaz sin `public`. Los métodos de una interfaz siempre son públicos."),
    "7.1": dict(
        hook="`HashMap` es un diccionario: buscas la palabra y llegas directo a la definición, sin leer todo el libro.",
        dato="Buscar en un `HashMap` es casi instantáneo, aunque tenga millones de claves.",
        bug="Creer que `HashMap` recuerda el orden en que insertaste. No lo hace. Para eso existe `LinkedHashMap`."),
    "7.2": dict(
        hook="Las excepciones son los imprevistos: se cae el internet, no existe el archivo, el usuario escribe «abc» donde iba un número. Un buen programa no muere: se recupera.",
        dato="Un `catch` vacío se llama «tragarse la excepción». Es de las peores costumbres: el error ocurre y nadie se entera.",
        bug="`catch (Exception e) { }` y nada más. Silencio total hasta que todo explota."),
    "8.1": dict(
        hook="Los streams son una línea de ensamblaje: la lista entra, pasa por filtros y transformaciones, y sale lo que querías. Sin bucles a la vista.",
        dato="Las lambdas llegaron en Java 8 (2014) y cambiaron la forma de escribir Java para siempre.",
        bug="Reutilizar un stream ya consumido: `IllegalStateException`. Un stream se usa una sola vez."),
    "8.2": dict(
        hook="Los records son la flojera positiva: escribes una línea y Java te regala constructor, getters, `equals` y `toString`.",
        dato="Los records son estándar desde Java 16.",
        bug="Querer modificar un campo de un record. Son inmutables: crea otro."),
    "8.3": dict(
        hook="Último nivel. No hay trucos nuevos: usas todo lo que ya sabes. Es como cuando acaba el tutorial de un videojuego y empieza el juego de verdad.",
        dato="Un buen portafolio tiene 2 o 3 proyectos pequeños bien terminados. Este puede ser el primero.",
        bug="Querer hacerlo todo de golpe. Primero que agregue y liste; después sumas funciones."),
}
