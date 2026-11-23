# Guía para añadir un lenguaje (motor + curso)

Objetivo: el lenguaje `<id>` queda listo cuando existen `engines/<id>.py` y `courses/<id>/__init__.py`.
Referencia completa y probada: **JavaScript** → `courses/javascript/*` y la sección "JavaScript (Node.js)" de `runner.py`.
Lee esos archivos (por partes) antes de empezar; copia su forma.

## Reglas de trabajo
- Solo creas/editas `engines/<id>.py` y `courses/<id>/`. NO toques `runner.py`, `server.py`, `public/*`, `courses/__init__.py`,
  `courses/base.py`, otros cursos ni otros motores. Si necesitas un cambio en el núcleo, dilo en tu informe.
- No instales software, no inicies el servidor, no hagas commits.
- Ahorra tokens: lee solo los rangos que necesitas; manda las salidas largas a un archivo y lee solo las fallas.
- Al importar `engines/<id>.py` no hagas trabajo pesado: solo definir funciones y `runner.register(...)`.

## Motor: `engines/<id>.py`
```python
import runner
runner.register("<id>", {
    "file": "main.<ext>",          # archivo del estudiante dentro del directorio temporal d
    "available": lambda: ...,      # barato (shutil.which); True si la herramienta existe
    "info": lambda: {"ok": bool, "version": "x.y" or None},
    "build": build,                # build(d) -> {"ok", "errors": [{"file","line","msg","code","hint"}], "raw", "timeout"}
    "run": run,                    # run(d, stdin) -> dict de runner.run_process (stdout, stderr, exit, timeout, flooded, ms)
    "harness": harness,            # harness(d, tests) -> [{"label", "ok", "detail"}]
    "hint": hint,                  # hint(stderr) -> pista en español o None
    "missing": "No encontré ... Instálalo desde ... y reinicia el programa.",
    # "setup_file": "setup.sql",   # opcional: ahí se escribe el código oculto `setup` de la lección
})
```
- Todo proceso con `runner.run_process(cmd, cwd=d, stdin="", timeout=...)` (pone límites de tiempo y de salida).
- Lenguajes interpretados: `build` = solo revisión de sintaxis. `errors` con número de línea, mensaje original, línea de código
  y una pista en español (12-20 pistas para los errores más comunes de compilación y de ejecución).
- Quita las rutas del directorio temporal de los mensajes (que se lea `main.py:3`, no `C:\...\main.py`).
- La entrada se lee con la forma natural del lenguaje (input(), gets, fgets(STDIN), Console.ReadLine...).
- **harness**: carga el código del estudiante SIN ejecutar su parte interactiva, evalúa cada comprobación y escribe
  líneas `@@PASS|etiqueta|esperado|obtenido` o `@@FAIL|...`; se parsean como en `_js_harness`. Una comprobación que lanza
  error = FAIL con "lanzó <error>". Números decimales: tolerancia 1e-6. Si falta lo que pide la misión, añade
  `tests["requires"]` al detalle. Variables auxiliares de las pruebas con nombres que empiecen por `__` (o el equivalente
  del lenguaje) para no chocar con las del estudiante. Documenta el formato de `harness` en el docstring de `tests.py`.

## Curso: `courses/<id>/`
- `__init__.py` igual al de JavaScript: `ID, NAME, FILE, STARTER, META, OUTPUTS, client_course(), spec()`.
- `META`: `file, solFile, starter, compiled (bool), headline, stdinLabel, keywords (separadas por espacios), ranks
  (7 rangos con XP 0/100/250/420/600/800/1000; el último "Maestro <Nombre>"), tool {name, what, install [3 pasos], check, tip}`.
  Opcionales: `comment` (código de una expresión regular JS para comentarios, p. ej. `"#[^\\n]*"`; por defecto `//` y `/* */`),
  `keywordsCaseInsensitive` (SQL), `noStdin` (oculta el cuadro de entrada), `preview` (HTML: el botón Ejecutar dibuja la página).
- `lessons.py`: `WEEKS` (8 tuplas) y 18 lecciones con ids EXACTOS `1.1 1.2 1.3 2.1 2.2 3.1 3.2 4.1 4.2 5.1 5.2 6.1 6.2 7.1
  7.2 8.1 8.2 8.3`. Campos: `week, id, title, ideas (4-5), code, exercise, solution, quiz (2 tuplas: pregunta, 4 opciones,
  índice correcto, explicación)`; opcionales `stdin`, `solution_stdin`, `setup`. Código en cadenas crudas `r'''...'''`.
- `fun.py`: `WEEK_FUN` {n: (título divertido, nombre del trofeo, meta)} y `FUN` {id: hook, dato, bug}.
- `checks.py`: `CHECKS` {id: [(etiqueta, regex, mínimo)]} sobre el código sin comentarios.
- `tests.py`: `TESTS` {id: {stdout: [...], harness: [...], requires, strict}} — tipos de `stdout`: regex | lines |
  min_lines | digit_lines. TODAS las misiones deben calificarse con pruebas reales (harness y/o stdout), no solo con regex.

## Contenido
- Español neutro latinoamericano, tuteo, tono divertido como el curso de JavaScript. Progresión de cero a nivel útil en
  fullstack; la semana 8 cierra con algo aplicado (p. ej. un backend o consulta real) y un proyecto final 8.3.
- Ejemplos deterministas (sin azar ni fechas actuales). Todo `dato` curioso debe ser cierto y comprobable.
- Los textos (ideas, ejercicio, quiz, fun) usan mini-markdown: `` `código` ``, `**negrita**`, `*cursiva*`. NUNCA pongas
  dos asteriscos sueltos en el mismo texto, ni siquiera dentro de `` `...` `` (se convierte en cursiva y rompe todo):
  di "multiplicado por" o usa `×`. No metas comillas invertidas dentro de un `` `...` ``.
- Las misiones que el harness carga y que además leen entrada deben poder cargarse sin entrada (terminar si no hay datos o
  separar la parte interactiva) — explícalo en el enunciado.

## Verificación (obligatoria, al final)
```
py -3 tools/generar_salidas.py <id>     > salida.txt 2>&1   (debe decir "errores: 0")
py -3 tools/probar_soluciones.py <id>   > prueba.txt 2>&1   (debe terminar en "problemas: 0")
py -3 -c "import courses; print([l for l in courses.LANGUAGES if l['id']=='<id>'])"   (ready: True)
```
Además prueba a mano 2-3 errores típicos (sintaxis y ejecución) con `runner.run_program(codigo, "", "<id>")` y revisa que
la línea y la pista en español salgan bien.

## Informe final (≤ 200 palabras)
Archivos creados, resultado de la autoprueba (18/18), tiempos aproximados por calificación, problemas abiertos y cualquier
cambio que necesites en el núcleo.
