# -*- coding: utf-8 -*-
"""Motor de TypeScript: compila con tsc (vendor/node_modules/typescript) y reutiliza el motor de JavaScript sobre el JS emitido."""
import os
import re
import shutil
import runner

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSC = os.path.join(ROOT, "vendor", "node_modules", "typescript", "bin", "tsc")

PRELUDE = r"""process.setSourceMapsEnabled(true);
const __fs = require("fs");
let __lines = null;
globalThis.prompt = function (msg) {
  if (__lines === null) {
    let t = "";
    try { t = __fs.readFileSync(0, "utf8"); } catch (e) {}
    __lines = t.split(/\r?\n/);
    if (__lines.length && __lines[__lines.length - 1] === "") __lines.pop();
  }
  const resp = __lines.length ? __lines.shift() : null;
  if (msg !== undefined && msg !== null) process.stdout.write(String(msg) + (resp === null ? "" : resp) + "\n");
  return resp;
};
globalThis.alert = (msg) => console.log(String(msg));
require("./main.js");
"""

HINTS = {
    2322: "El tipo del valor no coincide con el tipo declarado. Revisa qué tipo espera la variable y qué le estás dando.",
    2345: "Le pasas a la función un argumento de tipo distinto al que pide su parámetro. Revisa el tipo del argumento.",
    2339: "Ese objeto no tiene esa propiedad o método (¿ortografía, mayúsculas o falta declararla en el tipo?).",
    2304: "TypeScript no conoce ese nombre: revisa mayúsculas y que esté declarado.",
    2552: "Nombre no encontrado; ¿quisiste escribir el que sugiere el mensaje?",
    7006: "Falta el tipo de un parámetro: escríbelo, por ejemplo `(x: number)`.",
    7005: "Falta el tipo de una variable: anótalo con `: tipo`.",
    7031: "Falta el tipo de un elemento: anótalo con `: tipo`.",
    2531: "El valor puede ser `null`. Compruébalo con un `if` (estrechamiento) antes de usarlo.",
    18047: "El valor puede ser `null`. Compruébalo con un `if` antes de usar sus propiedades.",
    18048: "El valor puede ser `undefined`. Compruébalo con un `if` o usa `?.` y `??`.",
    2532: "El valor puede ser `undefined`. Compruébalo con un `if` o usa `?.`.",
    18046: "El valor es de tipo `unknown`: estréchalo con `typeof` antes de usarlo.",
    2571: "El valor es de tipo `unknown`: estréchalo con `typeof` primero.",
    2554: "La cantidad de argumentos no coincide con los parámetros de la función.",
    2555: "Faltan argumentos obligatorios en la llamada.",
    2741: "Al objeto le falta una propiedad obligatoria del tipo.",
    2353: "Escribiste una propiedad que el tipo no declara (¿error de ortografía?).",
    2540: "Esa propiedad es `readonly`: no se puede modificar.",
    2588: "Intentas reasignar una `const`. Si debe cambiar, usa `let`.",
    2451: "Declaraste dos veces el mismo nombre en el mismo ámbito.",
    2300: "Declaraste dos veces el mismo nombre en el mismo ámbito.",
    2367: "Comparas tipos que nunca pueden ser iguales (¿un literal mal escrito?).",
    2365: "Ese operador no se puede aplicar a esos tipos.",
    2362: "Un lado de la operación aritmética debe ser `number`.",
    2363: "Un lado de la operación aritmética debe ser `number`.",
    2355: "Una función con tipo de retorno debe devolver un valor en todos los caminos.",
    2366: "Falta un `return` en algún camino de la función.",
    2416: "Ese miembro no es compatible con el de la clase padre.",
    2341: "Ese miembro es `private`: solo se usa dentro de su clase.",
    2445: "Ese miembro es `protected`: solo se usa dentro de la clase y sus hijas.",
    2515: "La clase hija debe implementar los miembros abstractos del padre.",
    2420: "La clase no cumple todo lo que pide la interfaz.",
    2564: "Una propiedad de la clase no se inicializa: dale un valor o asígnala en el constructor.",
    2769: "Ninguna versión de la función acepta esos argumentos.",
    2349: "Llamas con `()` a algo que no es una función.",
    2693: "Usas un tipo como si fuera un valor.",
    2749: "Usas un valor donde se esperaba un tipo (usa `typeof valor`).",
    2314: "Un tipo genérico necesita sus argumentos de tipo, por ejemplo `Array<number>`.",
    2344: "Ese tipo no cumple la restricción del genérico (`extends`).",
    2448: "Usas una variable antes de la línea donde la declaras.",
    2454: "Usas una variable antes de darle valor.",
    7053: "No se puede indexar el objeto con esa clave: su tipo no lo permite.",
    1005: "Falta un símbolo (`;`, `,`, `)`, `}`...) cerca de esa posición.",
    1109: "Falta una expresión: algo quedó a medias.",
    1128: "Falta una declaración o sobra una llave `}`.",
    1002: "Un texto quedó sin su comilla de cierre.",
    1003: "Se esperaba un nombre (identificador) en esa posición.",
    1068: "Código inesperado: revisa llaves y paréntesis.",
    1434: "Palabra inesperada: ¿falta un `;` o una palabra clave?",
    1155: "Una `const` necesita su valor inicial: `const x = 5;`.",
}

RUNTIME = [
    (r"Cannot read properties of (undefined|null)", "Usaste `.algo` sobre un valor `undefined` o `null` (un dato de fuera del tipo, como JSON o `as`, no trajo lo esperado)."),
    (r"is not a function", "Llamas con `()` a algo que no es una función."),
    (r"is not defined", "Ese nombre no existe en tiempo de ejecución."),
    (r"Maximum call stack size exceeded", "Recursión sin fin: falta el caso base o no se acerca a él."),
    (r"Cannot access '[^']+' before initialization", "Usas una variable antes de la línea donde la declaras."),
    (r"is not valid JSON|Unexpected token .* in JSON|Unexpected end of JSON input", "`JSON.parse` recibió un texto que no es JSON válido."),
    (r"Class constructor .* cannot be invoked without 'new'", "Para crear un objeto de una clase hay que usar `new`."),
    (r"is not iterable", "Intentaste recorrer algo que no es un arreglo."),
    (r"heap out of memory", "El programa usó demasiada memoria."),
]


def _node():
    return shutil.which("node")


def _available():
    return bool(_node()) and os.path.exists(TSC)


def _info():
    ok = _available()
    v = None
    if ok:
        try:
            r = runner.run_process([_node(), TSC, "--version"], cwd=ROOT, timeout=20)
            m = re.search(r"Version (\S+)", r["stdout"])
            v = m.group(1) if m else None
        except Exception:
            pass
    return {"ok": ok, "version": v}


def _clean(text, d):
    return text.replace(d + os.sep, "").replace(d, "").strip()


def build(d):
    with open(os.path.join(d, "main.ts"), encoding="utf-8") as f:
        src = f.read().splitlines()
    cmd = [_node(), TSC, "--strict", "--noEmitOnError", "--target", "es2022", "--lib", "es2022,dom",
           "--module", "commonjs", "--moduleDetection", "force", "--outDir", "out", "--inlineSourceMap",
           "--pretty", "false", "main.ts"]
    try:
        r = runner.run_process(cmd, cwd=d, timeout=40)
    except OSError as e:
        return {"ok": False, "msg": str(e)}
    text = r["stdout"] + r["stderr"]
    errs = []
    for l in text.splitlines():
        m = re.match(r"main\.ts\((\d+),(\d+)\): error TS(\d+): (.*)$", l.strip())
        if m:
            n, code = int(m.group(1)), int(m.group(3))
            errs.append({"file": "main.ts", "line": n, "msg": "TS%d: %s" % (code, m.group(4)),
                         "code": src[n - 1].strip() if 0 < n <= len(src) else "", "hint": HINTS.get(code)})
    ok = r["exit"] == 0 and not errs
    if not ok and not errs and not r["timeout"]:
        errs = [{"file": "main.ts", "line": 1, "msg": _clean(text, d)[:300], "code": "", "hint": None}]
    return {"ok": ok, "errors": errs, "raw": _clean(text, d)[:2000], "timeout": r["timeout"]}


def _out(d):
    return os.path.join(d, "out")


def run(d, stdin=""):
    o = _out(d)
    with open(os.path.join(o, "_aprende_run.js"), "w", encoding="utf-8") as f:
        f.write(PRELUDE)
    r = runner.js_engine["run"](o, stdin)
    r["stderr"] = r["stderr"].replace(d + os.sep, "").replace(d, "")
    return r


def harness(d, tests):
    return runner.js_engine["harness"](_out(d), tests)


def hint(stderr):
    for pat, h in RUNTIME:
        if re.search(pat, stderr):
            return h
    return None


runner.register("typescript", {
    "file": "main.ts",
    "available": _available,
    "info": _info,
    "build": build,
    "run": run,
    "harness": harness,
    "hint": hint,
    "missing": "No encontré Node.js o TypeScript. Instala Node.js desde nodejs.org, ejecuta `npm install typescript` en la carpeta vendor y reinicia el programa.",
})
