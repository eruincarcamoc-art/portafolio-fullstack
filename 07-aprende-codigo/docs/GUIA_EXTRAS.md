# Guía: extras contra la monotonía (por curso)

Archivo nuevo por curso: `courses/<id>/extras.py` con `EXTRAS = {id_lección: dict(predict=..., sabotage=..., hints=[...])}`
para las 18 lecciones. Ejemplo real y aprobado: `courses/javascript/extras.py` (lecciones 1.1 y 1.2). Copia su forma.

## predict (Predice la salida, +10 XP)
- `code`: 3-12 líneas, determinista, que se ejecuta solo (sin depender de la misión). `stdin` opcional.
  En SQL corre con el `setup` de la lección; en HTML/CSS no se ejecuta: el código es HTML y las opciones describen
  en palabras lo que se vería o qué estilo gana (cascada, especificidad, box model...).
- `options`: 4 salidas EXACTAS (texto completo de lo que imprime, con saltos de línea). Obtén la real ejecutando
  `runner.run_program(code, stdin, "<id>", setup)` y crea 3 distractores basados en errores típicos de principiante.
- `correct`: índice 0-3 — VARÍA la posición entre lecciones (no siempre 0). `why`: 1-2 frases que explican la trampa.
- Que enseñe algo de esa lección (precedencia, mutabilidad, división entera, orden de evaluación, null, alcance...).

## sabotage (Caza el bug)
- `code`: la `solution` de la lección con 1-3 errores realistas (prefiere errores de lógica: un `<` por `<=`, un índice
  corrido, olvidar un `return`, un operador cambiado; puede haber uno de sintaxis). DEBE reprobar la calificación.
- `bugs`: número exacto de errores. `story`: 1 frase divertida y distinta en cada lección (un culpable, una consecuencia).

## hints (3 pistas progresivas para la misión)
1. Qué concepto usar. 2. Cómo plantearlo (pasos). 3. Casi la solución (una línea clave o pseudocódigo), sin darla entera.

## Frases repetidas entre cursos (en fun.py)
`py -3 tools/frases_repetidas.py <id>` lista los hook/dato/bug de tu curso que se parecen a los de otro curso.
Reescribe SOLO esos, con otra imagen o broma propia del lenguaje (evita metáforas gastadas: cajita con etiqueta,
robot obediente, receta, tren de vagones, el programa que "hablaba solo"). Los `dato` deben seguir siendo ciertos.

## Reglas
- Solo editas `courses/<id>/extras.py` y `courses/<id>/fun.py` de TUS cursos. Nada más.
- Mini-markdown: nunca dos `*` sueltos en un texto (ni dentro de `` `...` ``); sin comillas invertidas dentro de `` `...` ``.
- Código en cadenas crudas `r'''...'''`. Español neutro, tuteo, con humor.
- Ahorra tokens: lee por partes; manda las salidas largas a un archivo del scratchpad y lee solo las fallas.

## Verificación (obligatoria)
```
py -3 tools/verificar_extras.py <id>   → "problemas: 0"
py -3 tools/frases_repetidas.py <id>   → "marcados: 0"  (si otro agente está editando, quedará algo: repórtalo)
py -3 tools/probar_soluciones.py <id>  → "problemas: 0"  (fun.py no debe romper nada)
```
Informe final ≤ 150 palabras: resultado de las 3 verificaciones y cualquier problema.
