# Guía: pilares de criterio técnico (por curso)

Todo va en `courses/<id>/extras.py`, junto a predict/sabotage/hints. Ejemplo aprobado: `courses/python/extras.py`.
Todos los campos son opcionales; la interfaz los muestra solo si existen. Mismas reglas de estilo que GUIA_EXTRAS.md.

## PROJECT (una vez por curso, constante a nivel de módulo)
`PROJECT = dict(name="...", goal="1-2 frases: el sistema real que se arma", layers=["Entrada", "Validación", ...])`
Las misiones son las piezas: al aprobar la misión, la pieza se enciende en el mapa del proyecto.

## piece (cada lección)
`piece=dict(layer="<una de PROJECT.layers>", name="nombre corto de la pieza", why="1 frase: qué hace esta pieza en el sistema real")`

## incident (Simulador de incidente: lee el error, +10 XP)
- `story`: 1 frase del reporte ("Soporte: la tienda cobra 0 a los clientes con descuento").
- `log`: el stack trace / error / salida incorrecta REAL (obténlo ejecutando `code` con `runner.run_program`).
- `code`: 5-15 líneas con un fallo realista (excepción, fallo lógico silencioso, caso límite).
- `options`: 4 diagnósticos de CAUSA RAÍZ (no síntomas); `correct`: índice (varíalo); `why`: 1-2 frases + cómo arreglarlo.

## decide (Criterio técnico: casos límite o trade-off, +10 XP)
- `kind`: `"edge"` (lista vacía, None, entrada inválida, límites) o `"tradeoff"` (claridad vs rendimiento, simple vs escalable).
- `q`: el escenario y la pregunta; `code` opcional; `options` 4; `correct`; `why` (justifica y dice cuándo cambiaría la decisión).

## refactor (Código limpio, +25 XP; se califica como "R<id>")
- `story`: 1 frase; `code`: solución que FUNCIONA (aprueba las pruebas de la lección) pero mal hecha: duplicación,
  función gigante, malos nombres, números mágicos, condicionales anidados.
- `smells`: 2-4 olores que el jugador debe notar (sin decir cómo arreglarlos).
- `rules`: `[(etiqueta, regex, min, max), ...]` 2-4 reglas de calidad medibles; usa `max` para "a lo sumo N"
  (p. ej. `(r"(?m)^[ \t]*\S", 0, 18)` = como mucho 18 líneas con código; `(r"\bx\b", 0, 0)` = sin la variable `x`).
  Los comentarios se quitan antes de revisar.
- `solution`: la versión limpia de referencia (no se envía al navegador).
- Debe cumplirse: `code` aprueba las pruebas y falla al menos una regla; `solution` aprueba todo.

## Verificación (obligatoria)
`py -3 tools/verificar_extras.py <id>` → "problemas: 0"  ·  `py -3 tools/probar_soluciones.py <id>` → "problemas: 0"
Informe final ≤ 150 palabras.
