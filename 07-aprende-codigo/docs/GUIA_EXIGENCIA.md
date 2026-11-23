# Guía: cursos exigentes (pero entretenidos)

Objetivo: que aprobar exija **programar de verdad**. Nada se resuelve copiando, adivinando o imprimiendo a mano.
Referencia de formato: `courses/<id>/` actual + docs/GUIA_LENGUAJES.md y docs/GUIA_EXTRAS.md. Tus archivos: solo
`courses/<id>/` (lessons.py, tests.py, checks.py, extras.py, fun.py, challenges.py nuevo, outputs.json regenerado).

## 1. Misiones (lessons.py → exercise/solution; tests.py; checks.py)
- Dificultad creciente: la misión debe pedir **más** que el ejemplo de "Míralo en acción" (combinar 2 ideas, un caso
  borde, una regla extra). El ejemplo NO puede ser casi la solución.
- **Antitrampa**: ninguna misión se aprueba imprimiendo la salida a mano. Usa entrada (stdin) con **varios casos** o
  funciones probadas con el harness. Las misiones 1.1/1.2 (sin entrada) deben usar al menos variables/cálculos que
  las pruebas verifiquen (p. ej. leer datos o funciones).
- **Pruebas ocultas 🔒**: cada misión tiene **≥ 3** pruebas cuya etiqueta empieza con `🔒 ` (ej. `"🔒 Caso borde: lista vacía"`):
  entradas distintas, vacíos, cero, negativos, repetidos, mayúsculas/acentos, límites. El runner oculta su detalle.
  Mantén 1-2 pruebas visibles que expliquen el formato esperado.
- `strict=True` cuando la estructura sea el objetivo de la lección (usar bucle, función, clase…).
- El enunciado dice exactamente formato de salida y nombres; nada de adivinar.

## 2. Preguntas (lessons.py → quiz)
- **3 preguntas por lección** (añade 1). Distractores basados en errores reales; nada obvio; mezcla de "qué imprime",
  "qué falla" y concepto. Evita que la correcta sea siempre la más larga.

## 3. Pistas (extras.py → hints)
- 3 niveles: (1) concepto, (2) estrategia en pasos, (3) la idea clave o UNA línea; **nunca** el programa completo ni
  más de una línea de código. Actualiza `sabotage` si cambió la solución (debe seguir reprobando).

## 4. Desafío de la semana (challenges.py, nuevo)
`CHALLENGES = [dict(id="D1", week=1, title=..., statement=..., solution=r'''...''', starter=r'''...''' (opcional),
stdin="" (ejemplo), minutes=20, attempts=3, min_grade=8, setup="" (SQL)), …]` → **8 desafíos (D1–D8)**, uno por
semana, más difíciles que cualquier misión de esa semana: combinan todo lo visto, sin pistas ni solución visible,
pensados para 15-25 min. Pruebas en `TESTS["D1"]`… con **≥ 5 pruebas, la mayoría 🔒**. Tono de "jefe final" en el título.

## 5. Mantener la diversión
Ganchos y bromas siguen; los retos tienen contexto (un juego, una tienda, un robot), no ejercicios secos.

## Verificación obligatoria (todo debe terminar en 0)
```
py -3 tools/generar_salidas.py <id>
py -3 tools/probar_soluciones.py <id>      (incluye desafíos)
py -3 tools/verificar_exigencia.py <id>    (salida escrita a mano debe REPROBAR; muestra pruebas 🔒 por misión: ≥3)
py -3 tools/verificar_extras.py <id>
```
Ahorra tokens (lee por partes, salidas largas a archivos). Informe ≤ 200 palabras: qué endureciste (ejemplos), números
de las verificaciones y dudas.
