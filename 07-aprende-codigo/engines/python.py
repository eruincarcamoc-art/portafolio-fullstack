# -*- coding: utf-8 -*-
"""Motor de Python: usa el mismo Python que ejecuta el servidor (sys.executable, modo UTF-8).
build = revisión de sintaxis con compile(); run = arranque con runpy y tracebacks limpios; harness = namespace aparte."""
import json
import os
import platform
import re
import sys

import runner

SYNTAX_HINTS = [
    (r"expected ':'", "Falta `:` (dos puntos) al final de la línea de un `if`, `for`, `while`, `def`, `class`, `else`, `try`..."),
    (r"expected an indented block", "Después de los dos puntos la siguiente línea debe ir sangrada (indentada) con 4 espacios."),
    (r"unexpected indent", "Esta línea tiene más sangría de la que debería. Alinéala con la anterior."),
    (r"unindent does not match|inconsistent use of tabs|TabError", "La sangría no es consistente: no mezcles tabuladores y espacios; usa siempre 4 espacios."),
    (r"was never closed", "Abriste un paréntesis, corchete o llave y nunca lo cerraste. Revisa esta línea y la siguiente."),
    (r"unmatched '[\)\]\}]'|closing parenthesis", "Hay un paréntesis, corchete o llave de cierre que no coincide con ninguno abierto."),
    (r"unterminated (triple-quoted )?string|EOL while scanning|unterminated f-string", "A un texto le falta la comilla de cierre."),
    (r"Perhaps you forgot a comma", "Falta una coma entre dos valores, o un operador. Revisa esa línea."),
    (r"Maybe you meant '=='", "Para comparar se usa `==`; un solo `=` es para asignar."),
    (r"cannot assign to (literal|expression|function call)", "Solo puedes asignar a un nombre de variable. Para comparar usa `==`."),
    (r"Missing parentheses in call to 'print'", "En Python 3 `print` lleva paréntesis: `print(\"hola\")`."),
    (r"'return' outside function", "`return` solo va dentro de una función `def`. Revisa la sangría."),
    (r"expected 'except' or 'finally'", "Un `try` necesita al menos un `except` o un `finally`."),
    (r"positional argument follows keyword argument", "Primero van los argumentos normales y después los de forma nombre=valor."),
    (r"invalid decimal literal|invalid character|invalid non-printable", "Hay un carácter raro o un nombre que empieza con número. Revisa comillas “tipográficas” y espacios invisibles."),
    (r"f-string", "Revisa tu f-string: llaves `{}` bien cerradas y comillas distintas a las del texto exterior."),
    (r"invalid syntax", "Python no entiende esta línea. Mira la anterior: suele faltar un `:`, una coma, un paréntesis o una comilla."),
]
RUNTIME_HINTS = [
    (r"UnboundLocalError", "Usas una variable local antes de darle valor (¿la asignas dentro de la función y la lees antes?)."),
    (r"NameError: name '(.+?)' is not defined", "Python no conoce ese nombre. Revisa mayúsculas, que esté definido antes de usarlo y que no tenga una errata."),
    (r"TypeError: can only concatenate str", "No puedes sumar texto con número. Convierte con `str(n)` o usa una f-string."),
    (r"TypeError: unsupported operand", "Esa operación no funciona entre esos tipos (por ejemplo texto y número). Convierte con `int()`, `float()` o `str()`."),
    (r"TypeError: .*missing \d+ required positional argument|takes \d+ positional arguments? but", "Llamaste a la función con una cantidad de argumentos distinta a la que declaraste."),
    (r"TypeError: '.+' object is not callable", "Pusiste `()` a algo que no es una función (¿pisaste el nombre de una función con una variable?)."),
    (r"TypeError: '.+' object is not subscriptable", "Usas `[ ]` sobre algo que no es lista, texto ni diccionario (¿es `None`? ¿olvidaste el `return`?)."),
    (r"TypeError: '.+' object is not iterable", "Intentas recorrer algo que no es una secuencia (un número, por ejemplo). Usa `range(n)`."),
    (r"TypeError: '.+' object cannot be interpreted as an integer", "Ahí se esperaba un entero: convierte con `int()` o usa `//`."),
    (r"TypeError: .*NoneType", "Una variable vale `None` (¿una función sin `return`?)."),
    (r"TypeError", "Mezclaste tipos de datos que no son compatibles. Revisa qué tipo tiene cada valor con `type(x)`."),
    (r"IndexError", "Pediste una posición que no existe en la lista o el texto. El último índice es `len(x) - 1`."),
    (r"KeyError", "Esa clave no existe en el diccionario. Usa `dic.get(clave)` o revisa con `in`."),
    (r"ZeroDivisionError", "Dividiste entre cero. Comprueba el divisor antes de dividir."),
    (r"ValueError: invalid literal for int|ValueError: could not convert string to float", "Intentaste convertir a número un texto que no lo es (por ejemplo `int(\"abc\")`)."),
    (r"ValueError: .*unpack", "Al desempaquetar, la cantidad de variables no coincide con la de valores."),
    (r"ValueError", "La función recibió un valor del tipo correcto pero que no puede usar."),
    (r"AttributeError: .*NoneType", "Llamas a un método sobre `None`. ¿Olvidaste un `return`?"),
    (r"AttributeError", "Ese objeto no tiene ese atributo o método. Revisa el nombre (mayúsculas) y el tipo del objeto."),
    (r"RecursionError", "Recursión sin fin: falta el caso base o no se acerca a él."),
    (r"EOFError", "El programa quiso leer más datos de los que hay en la entrada. Escribe los datos en el cuadro de entrada."),
    (r"ModuleNotFoundError|ImportError", "Ese módulo no existe o no está instalado. Revisa el nombre del `import`."),
    (r"FileNotFoundError", "No existe ese archivo. Revisa el nombre y la ruta."),
    (r"JSONDecodeError", "Ese texto no es JSON válido: JSON exige comillas dobles y sin comas sobrantes."),
    (r"StopIteration", "El generador o iterador ya no tiene más valores."),
    (r"IndentationError|TabError", "Problema de sangría: usa siempre 4 espacios."),
    (r"MemoryError", "El programa usó demasiada memoria."),
]

CHECK = r'''
import json, sys
src = open("main.py", encoding="utf-8").read()
try:
    compile(src, "main.py", "exec")
except SyntaxError as e:
    print(json.dumps({"type": type(e).__name__, "msg": e.msg, "line": e.lineno or 1, "code": (e.text or "").strip()}))
    sys.exit(1)
except Exception as e:
    print(json.dumps({"type": type(e).__name__, "msg": str(e), "line": 1, "code": ""}))
    sys.exit(1)
'''

RUN = r'''
import runpy, sys, traceback
try:
    runpy.run_path("main.py", run_name="__main__")
except SystemExit as e:
    sys.stdout.flush()
    c = e.code
    if c is None or c == 0:
        sys.exit(0)
    if not isinstance(c, int):
        print(c, file=sys.stderr)
        c = 1
    sys.exit(c)
except BaseException as e:
    sys.stdout.flush()
    tb = traceback.extract_tb(e.__traceback__)
    mine = [f for f in tb if f.filename.endswith("main.py")]
    out = ["Traceback (most recent call last):"]
    if len(mine) > 12:
        mine = mine[:4] + mine[-6:]
    for f in mine:
        out.append('  File "main.py", line %d, in %s' % (f.lineno, f.name))
        if f.line:
            out.append("    " + f.line.strip())
    out.extend(l.rstrip("\n") for l in traceback.format_exception_only(type(e), e))
    print("\n".join(out), file=sys.stderr)
    sys.exit(1)
'''

HARNESS = r'''
import io, json, sys
__real = sys.stdout
__items = json.load(open("_aprende_items.json", encoding="utf-8"))
def __say(s):
    __real.write(s + "\n"); __real.flush()
def __one(x):
    return str(x).replace("\r", " ").replace("\n", " ").replace("|", "/")
def __show(v):
    return __one(repr(v))
def __same(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b if isinstance(a, bool) and isinstance(b, bool) else a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) < 1e-6 or (a != a and b != b)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return type(a) == type(b) and len(a) == len(b) and all(__same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(__same(a[k], b[k]) for k in a)
    return a == b
def __err(e):
    return "%s: %s" % (type(e).__name__, e)
__ns = {"__name__": "__aprende__", "__file__": "main.py"}
sys.stdin = io.StringIO("")
sys.stdout = io.StringIO()
try:
    exec(compile(open("main.py", encoding="utf-8").read(), "main.py", "exec"), __ns)
except BaseException as e:
    __say("@@LOAD|" + __one(__err(e)))
sys.setrecursionlimit(1500)
for __t in __items:
    sys.stdout = io.StringIO()
    if "s" in __t:
        try:
            exec(__t["s"], __ns)
        except BaseException as e:
            __say("@@SETUP|" + __one(__err(e)))
        continue
    try:
        __x = eval(__t["x"], {})
        __g = eval(__t["e"], __ns)
        __say("@@%s|%s|%s|%s" % ("PASS" if __same(__g, __x) else "FAIL", __one(__t["l"]), __show(__x), __show(__g)))
    except BaseException as e:
        __say("@@FAIL|%s|%s|lanzó %s" % (__one(__t["l"]), __one(__t["x"]), __one(__err(e))))
sys.stdout = __real
'''


def _py(name):
    return [sys.executable, "-X", "utf8", name]


def _write(d, name, text):
    with open(os.path.join(d, name), "w", encoding="utf-8") as f:
        f.write(text)


def _clean(text, d):
    out = []
    for l in text.replace(d + os.sep, "").replace(d, "").splitlines():
        if "_aprende_" in l:
            continue
        out.append(l)
    return "\n".join(out).strip()


def hint(stderr):
    for pat, h in RUNTIME_HINTS:
        if re.search(pat, stderr or ""):
            return h
    return None


def build(d):
    _write(d, "_aprende_check.py", CHECK)
    try:
        r = runner.run_process(_py("_aprende_check.py"), cwd=d, stdin="", timeout=15)
    except OSError as e:
        return {"ok": False, "msg": str(e)}
    if r["exit"] == 0:
        return {"ok": True, "errors": [], "raw": "", "timeout": r["timeout"]}
    errs = []
    try:
        j = json.loads(r["stdout"].strip().splitlines()[-1])
        msg = j["type"] + ": " + j["msg"]
        h = next((h for pat, h in SYNTAX_HINTS if re.search(pat, msg)), None)
        errs = [{"file": "main.py", "line": j["line"], "msg": msg, "code": j["code"], "hint": h}]
    except Exception:
        pass
    return {"ok": False, "errors": errs, "raw": _clean(r["stderr"] or r["stdout"], d)[:2000], "timeout": r["timeout"]}


def run(d, stdin=""):
    _write(d, "_aprende_run.py", RUN)
    r = runner.run_process(_py("_aprende_run.py"), cwd=d, stdin=stdin)
    r["stderr"] = _clean(r["stderr"], d)
    return r


def harness(d, tests):
    """tests['harness']: lista de (etiqueta, expresión Python, valor esperado como literal Python) o textos = instrucciones
    de preparación (p. ej. "__c = Cuenta('Ana', 100)"). main.py se carga con __name__ == "__aprende__", print silenciado,
    stdin vacío; los decimales se comparan con tolerancia 1e-6."""
    items = [{"s": h} if isinstance(h, str) else {"l": h[0], "e": h[1], "x": h[2]} for h in tests["harness"]]
    _write(d, "_aprende_items.json", json.dumps(items, ensure_ascii=False))
    _write(d, "_aprende_test.py", HARNESS)
    r = runner.run_process(_py("_aprende_test.py"), cwd=d, stdin="", timeout=10)
    need = "\nLa misión pide: " + tests["requires"] if tests.get("requires") else ""
    results = []
    for l in r["stdout"].splitlines():
        if not l.startswith("@@"):
            continue
        if l.startswith("@@LOAD|") or l.startswith("@@SETUP|"):
            err = l.split("|", 1)[1]
            results.append({"label": "Tu código se carga sin errores", "ok": False,
                            "detail": err + ("\n" + (hint(err) or "")).rstrip() + need})
            continue
        status, label, exp, val = (l.split("|", 3) + ["", "", ""])[:4]
        ok = status == "@@PASS"
        detail = ""
        if not ok:
            detail = f"Esperaba {exp} y obtuve {val}"
            if re.search(r"NameError|AttributeError|not callable|TypeError: .*argument", val):
                detail += need
        results.append({"label": label, "ok": ok, "detail": detail})
    if not results:
        results.append({"label": "Las pruebas no pudieron correr", "ok": False,
                        "detail": ("Tardó demasiado. " if r["timeout"] else "") + (_clean(r["stderr"], d) or "sin detalles")[:300]})
    return results


runner.register("python", {
    "file": "main.py",
    "comments": r"#[^\n]*",
    "available": lambda: bool(sys.executable),
    "info": lambda: {"ok": True, "version": platform.python_version()},
    "build": build,
    "run": run,
    "harness": harness,
    "hint": hint,
    "missing": "No encontré Python. Instálalo desde python.org y reinicia el programa.",
})
