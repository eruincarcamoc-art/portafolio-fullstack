# -*- coding: utf-8 -*-
"""Compila, ejecuta y califica código de verdad con las herramientas instaladas en tu equipo.
Cada lenguaje es un "motor" (ENGINES al final): Java usa javac/java y JavaScript usa Node.js."""
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time

TIMEOUT_RUN = 10        # segundos para ejecutar un programa
TIMEOUT_COMPILE = 30
MAX_OUT = 200_000       # bytes de salida que se conservan
KILL_OUT = 2_000_000    # si un programa escribe más que esto, se detiene (bucle imprimiendo)
JAVA_FLAGS = ["-Xmx256m", "-Dfile.encoding=UTF-8", "-Dstdout.encoding=UTF-8", "-Dstderr.encoding=UTF-8",
              "-Duser.language=en", "-Duser.country=US"]
_slots = threading.Semaphore(2)


# ---------------------------------------------------------------- JDK
def _tool(name):
    home = os.environ.get("JAVA_HOME")
    if home:
        p = os.path.join(home, "bin", name + (".exe" if os.name == "nt" else ""))
        if os.path.exists(p):
            return p
    return shutil.which(name)


def jdk_info():
    java, javac = _tool("java"), _tool("javac")
    version = None
    if javac:
        try:
            r = subprocess.run([javac, "-version"], capture_output=True, text=True, timeout=20)
            m = re.search(r"javac\s+([\w.\-+]+)", (r.stdout + r.stderr))
            version = m.group(1) if m else None
        except Exception:
            pass
    return {"java": bool(java), "javac": bool(javac), "version": version}


def _clean(text):
    return "\n".join(l for l in text.splitlines() if not l.startswith("Picked up "))


def _run(cmd, cwd, stdin="", timeout=TIMEOUT_RUN):
    """Ejecuta un proceso con límites de tiempo y de salida. Devuelve dict."""
    with _slots:
        t0 = time.time()
        out_f = tempfile.TemporaryFile()
        err_f = tempfile.TemporaryFile()
        kw = {}
        if os.name != "nt":
            kw["start_new_session"] = True
        p = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.PIPE, stdout=out_f, stderr=err_f, **kw)
        try:
            p.stdin.write(stdin.encode("utf-8"))
        except Exception:
            pass
        try:
            p.stdin.close()
        except Exception:
            pass
        timed_out = flooded = False
        while p.poll() is None:
            if time.time() - t0 > timeout:
                timed_out = True
            elif out_f.tell() > KILL_OUT or err_f.tell() > KILL_OUT:
                flooded = True
            if timed_out or flooded:
                _kill(p)
                break
            time.sleep(0.03)
        p.wait()
        res = {}
        for name, f in (("stdout", out_f), ("stderr", err_f)):
            f.seek(0)
            data = f.read(MAX_OUT + 1)
            res["truncated_" + name] = len(data) > MAX_OUT
            res[name] = _clean(data[:MAX_OUT].decode("utf-8", "replace"))
            f.close()
        res.update(exit=p.returncode, timeout=timed_out, flooded=flooded, ms=int((time.time() - t0) * 1000))
        return res


def _kill(p):
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
        else:
            import signal
            os.killpg(p.pid, signal.SIGKILL)
    except Exception:
        try:
            p.kill()
        except Exception:
            pass


# ---------------------------------------------------------------- Errores en español
COMPILE_HINTS = [
    (r"';' expected", "Falta un `;` al final de la instrucción. Revisa esta línea o la anterior."),
    (r"'\)' expected|'\(' expected|'\]' expected", "Falta cerrar o abrir un paréntesis o corchete."),
    (r"reached end of file while parsing", "Falta cerrar una llave `}` en alguna parte."),
    (r"class, interface, enum, or record expected", "Sobra o falta una llave `}` cerca de aquí."),
    (r"illegal start of expression|illegal start of type", "Hay algo fuera de lugar: revisa llaves y paréntesis de las líneas anteriores."),
    (r"not a statement", "Esa línea no hace nada por sí sola. ¿Falta un `=`, unos `()` o un `;`?"),
    (r"cannot find symbol", "Java no reconoce ese nombre. Revisa mayúsculas y minúsculas, que esté declarado y los `import`."),
    (r"incompatible types: possible lossy conversion", "Estás metiendo un número con decimales en un `int`. Usa `double` o un cast `(int)`."),
    (r"incompatible types", "Guardas un tipo de dato en una variable de otro tipo (por ejemplo un `String` en un `int`)."),
    (r"missing return statement", "Un método con tipo de retorno debe devolver algo en todos los caminos."),
    (r"might not have been initialized", "Usas una variable antes de darle un valor."),
    (r"is already defined", "Declaraste dos veces la misma variable o método."),
    (r"unreported exception", "Ese código puede lanzar una excepción: usa `try/catch` o `throws`."),
    (r"non-static .* cannot be referenced from a static context", "Usas algo no estático desde `main`: hazlo `static` o crea un objeto."),
    (r"unclosed string literal", "A un texto le falta la comilla de cierre."),
    (r"does not override or implement a method", "Ese `@Override` no coincide con ningún método del padre: revisa el nombre y los parámetros."),
    (r"is not abstract and does not override abstract method", "La clase debe implementar todos los métodos de la interfaz o clase abstracta."),
    (r"has private access", "Ese atributo o método es `private`: usa un getter o un método público."),
    (r"no suitable constructor|constructor .* cannot be applied", "Estás llamando a un constructor con parámetros que no coinciden con los que definiste."),
    (r"class .* is public, should be declared in a file named", "La clase pública debe llamarse `Main`."),
]
RUNTIME_HINTS = {
    "NullPointerException": "Usaste una variable que vale `null` (nunca hiciste `new`, o no le asignaste un objeto).",
    "ArrayIndexOutOfBoundsException": "Te pasaste del rango del arreglo. Recuerda: el último índice es `length - 1`.",
    "StringIndexOutOfBoundsException": "Pediste una posición que no existe en el texto.",
    "IndexOutOfBoundsException": "Pediste una posición que no existe en la lista.",
    "ArithmeticException": "Dividiste un entero entre cero.",
    "NumberFormatException": "Intentaste convertir a número un texto que no lo es.",
    "InputMismatchException": "El programa esperaba un tipo de dato distinto al que escribiste en la entrada.",
    "NoSuchElementException": "El programa quiso leer más datos de los que hay en la entrada. Escribe los datos en el cuadro de entrada.",
    "StackOverflowError": "Recursión sin fin: falta el caso base o no se acerca a él.",
    "ClassCastException": "Convertiste un objeto a un tipo que no es.",
    "ConcurrentModificationException": "Modificaste una lista mientras la recorrías con for-each. Usa `removeIf` o un Iterator.",
    "OutOfMemoryError": "El programa usó demasiada memoria.",
}


def parse_compile(stderr):
    errs, lines = [], _clean(stderr).splitlines()
    i = 0
    while i < len(lines):
        m = re.match(r"^([\w$]+\.java):(\d+): error: (.*)$", lines[i])
        if m:
            code_line = lines[i + 1].strip() if i + 1 < len(lines) else ""
            hint = next((h for pat, h in COMPILE_HINTS if re.search(pat, m.group(3))), None)
            errs.append({"file": m.group(1), "line": int(m.group(2)), "msg": m.group(3), "code": code_line, "hint": hint})
        i += 1
    return errs[:8]


def runtime_hint(stderr):
    for name, hint in RUNTIME_HINTS.items():
        if name in stderr:
            return hint
    return None


# ---------------------------------------------------------------- Compilar y ejecutar
def _no_jdk():
    return {"ok": False, "no_jdk": True, "msg": "No encontré el JDK (javac). Instala Java 21 y reinicia el programa."}


def compile_files(d, files):
    javac = _tool("javac")
    if not javac:
        return _no_jdk()
    try:
        r = _run([javac, "-encoding", "UTF-8", "-Xlint:none", "-cp", "."] + files, d, timeout=TIMEOUT_COMPILE)
    except OSError as e:
        return {"ok": False, "msg": str(e)}
    errs = parse_compile(r["stderr"])
    return {"ok": r["exit"] == 0, "errors": errs, "raw": r["stderr"][:2000], "timeout": r["timeout"]}


def run_class(d, cls, stdin=""):
    java = _tool("java")
    return _run([java] + JAVA_FLAGS + ["-cp", ".", cls], d, stdin=stdin)


def _write_files(d, eng, code, setup):
    with open(os.path.join(d, eng["file"]), "w", encoding="utf-8") as f:
        f.write(code)
    if setup and eng.get("setup_file"):
        with open(os.path.join(d, eng["setup_file"]), "w", encoding="utf-8") as f:
            f.write(setup)


def run_program(code, stdin="", lang="java", setup=""):
    """Botón 'Ejecutar': revisa/compila el archivo del estudiante y lo ejecuta.
    `setup`: código oculto de la lección (por ejemplo las tablas de SQL) que el motor carga antes."""
    eng = ENGINES[lang]
    if not eng["available"]():
        return {"compiled": False, "no_tool": True, "message": eng["missing"]}
    with tempfile.TemporaryDirectory(prefix="aprende-") as d:
        _write_files(d, eng, code, setup)
        c = eng["build"](d)
        if not c["ok"]:
            return {"compiled": False, "errors": c.get("errors", []), "raw": c.get("raw", c.get("msg", "")),
                    "timeout": c.get("timeout", False)}
        r = eng["run"](d, stdin)
        r["compiled"] = True
        r["hint"] = eng["hint"](r["stderr"]) if r["exit"] else None
        return r


# ---------------------------------------------------------------- Calificar
C_COMMENTS = r"//[^\n]*|/\*[\s\S]*?\*/"


def _strip_comments(code, comments=C_COMMENTS):
    """Quita los comentarios (regex del motor: clave opcional "comments") respetando los textos entre comillas."""
    rx = re.compile(r'(' + comments + r')|("""[\s\S]*?"""|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|`(?:\\.|[^`\\])*`)|([\s\S])')
    out = []
    for m in rx.finditer(code):
        out.append(" " if m.group(1) else m.group(0))
    return "".join(out)


HARNESS = """import java.util.function.Supplier;
public class Test {
    static void check(String label, Supplier<Object> s, Object exp) {
        try {
            Object got = s.get();
            boolean ok = (got instanceof Number a && exp instanceof Number b)
                ? Math.abs(a.doubleValue() - b.doubleValue()) < 1e-6
                : java.util.Objects.equals(got, exp);
            System.out.println("@@" + (ok ? "PASS" : "FAIL") + "|" + label + "|" + exp + "|" + got);
        } catch (Throwable t) {
            Throwable r = t; while (r.getCause() != null) r = r.getCause();
            System.out.println("@@FAIL|" + label + "|" + exp + "|lanzó " + r);
        }
    }
    static Object make(String cls, String[] fields, Object... vals) {
        try {
            Class<?> c = Class.forName(cls);
            for (var k : c.getDeclaredConstructors()) {
                if (k.getParameterCount() == vals.length) {
                    try { k.setAccessible(true); return k.newInstance(vals); } catch (IllegalArgumentException e) { }
                }
            }
            var k0 = c.getDeclaredConstructor(); k0.setAccessible(true);
            Object o = k0.newInstance();
            for (int i = 0; i < fields.length; i++) {
                var f = c.getDeclaredField(fields[i]); f.setAccessible(true); f.set(o, vals[i]);
            }
            return o;
        } catch (Exception e) { throw new RuntimeException(e); }
    }
    static Object call(Object o, String name, Object... args) {
        try {
            for (var m : o.getClass().getDeclaredMethods()) {
                if (m.getName().equals(name) && m.getParameterCount() == args.length) { m.setAccessible(true); return m.invoke(o, args); }
            }
            throw new NoSuchMethodException(name);
        } catch (Exception e) { throw new RuntimeException(e); }
    }
    %(helpers)s
    public static void main(String[] args) {
%(body)s
    }
}
"""


def _eval_assert(kind, arg, out):
    lines = [l.strip() for l in out.splitlines() if l.strip()]
    if kind == "min_lines":
        return len(lines) >= arg, f"Tu programa imprimió {len(lines)} línea(s)."
    if kind == "digit_lines":
        n = sum(1 for l in lines if re.search(r"\d", l))
        return n >= arg, f"Hay {n} línea(s) con números."
    if kind == "regex":
        return re.search(arg, out, re.M) is not None, "No encontré eso en la salida."
    if kind == "lines":
        ok = lines == arg
        return ok, "Esperaba:\n" + "\n".join(arg) + "\n\nImprimiste:\n" + "\n".join(lines[:30])
    return False, "prueba desconocida"


def _java_harness(d, tests):
    """Pruebas que llaman a los métodos y clases que pide la misión (clase Test aparte)."""
    results = []
    body = "\n".join("        " + l for l in tests["harness"].splitlines())
    src = HARNESS % {"body": body, "helpers": tests.get("helpers", "")}
    with open(os.path.join(d, "Test.java"), "w", encoding="utf-8") as f:
        f.write(src)
    ct = compile_files(d, ["Test.java"])
    if not ct["ok"]:
        first = (ct["errors"][0]["msg"] if ct.get("errors") else "no compiló")
        return [{"label": "Tu código tiene lo que pide la misión", "ok": False,
                 "detail": "La misión pide: " + tests.get("requires", "revisa el enunciado") + f"\nJava dice: {first}"}]
    r = run_class(d, "Test")
    got = [l for l in r["stdout"].splitlines() if l.startswith("@@")]
    for l in got:
        status, label, exp, val = (l.split("|", 3) + ["", "", ""])[:4]
        ok = status == "@@PASS"
        results.append({"label": label, "ok": ok, "detail": "" if ok else f"Esperaba {exp} y obtuve {val}"})
    if not got:
        results.append({"label": "Las pruebas no pudieron correr", "ok": False, "detail": (r["stderr"] or "sin detalles")[:300]})
    return results


def grade(code, spec, lang="java"):
    """Califica un intento. Devuelve el informe que ve el navegador."""
    eng = ENGINES[lang]
    tests = spec["tests"]
    checks_spec = spec["checks"]
    clean = _strip_comments(code, eng.get("comments", C_COMMENTS))
    report = {"compiled": False, "errors": [], "tests": [], "checks": [], "score": 0, "pass": False}

    # Revisiones de estructura (se calculan siempre)
    for c in checks_spec:
        try:
            n = len(re.findall(c["pattern"], clean))
        except re.error:
            n = 0
        report["checks"].append({"label": c["label"], "ok": c["min"] <= n <= c.get("max", n)})   # max: refactor (a lo sumo N)

    if not eng["available"]():
        report["no_tool"] = True
        report["message"] = eng["missing"]
        return report

    with tempfile.TemporaryDirectory(prefix="aprende-") as d:
        _write_files(d, eng, code, spec.get("setup", ""))
        c = eng["build"](d)
        if not c["ok"]:
            report["errors"] = c.get("errors", [])
            report["raw"] = c.get("raw", c.get("msg", ""))
            ratio = sum(1 for x in report["checks"] if x["ok"]) / max(1, len(report["checks"]))
            report["score"] = int(round(15 * ratio))
            return report
        report["compiled"] = True

        results = []
        if tests.get("harness"):
            results += eng["harness"](d, tests)
        # Pruebas con la salida del programa
        for case in tests.get("stdout", []):
            r = eng["run"](d, case.get("stdin", ""))
            if r["timeout"] or r["flooded"]:
                results.append({"label": "Tu programa termina a tiempo", "ok": False,
                                "detail": "Tardó demasiado o imprimió sin parar. ¿Hay un bucle infinito?"})
                continue
            if r["exit"] != 0:
                results.append({"label": "Tu programa se ejecuta sin errores", "ok": False,
                                "detail": (eng["hint"](r["stderr"]) or "") + "\n" + r["stderr"][:400]})
                continue
            for label, kind, arg in case["asserts"]:
                ok, detail = _eval_assert(kind, arg, r["stdout"])
                results.append({"label": label, "ok": ok, "detail": "" if ok else detail})
        # Pruebas ocultas (etiqueta que empieza con "🔒"): si fallan no se revela la entrada ni lo esperado.
        for t in results:
            if t["label"].startswith("🔒") and not t["ok"]:
                t["detail"] = ("Prueba oculta: tu programa no da el resultado correcto en un caso que no se muestra. "
                               "Piensa en casos borde: vacío, cero, negativos, repetidos, límites, mayúsculas.")
        report["tests"] = results

    t_ok = sum(1 for t in results if t["ok"])
    t_ratio = t_ok / len(results) if results else 1.0
    chk = report["checks"]
    c_ratio = (sum(1 for x in chk if x["ok"]) / len(chk)) if chk else 1.0
    report["score"] = int(round(10 + 70 * t_ratio + 20 * c_ratio))
    all_tests = all(t["ok"] for t in results)
    all_checks = all(x["ok"] for x in chk)
    report["pass"] = bool(all_tests and (all_checks or not spec["strict"]))
    if all_tests and not all_checks and not spec["strict"]:
        report["score"] = min(report["score"], 95)
    if not report["pass"]:
        report["score"] = min(report["score"], 89)
    return report


# ================================================================ JavaScript (Node.js)
def node_info():
    node = shutil.which("node")
    version = None
    if node:
        try:
            r = subprocess.run([node, "--version"], capture_output=True, text=True, timeout=20)
            version = r.stdout.strip().lstrip("v") or None
        except Exception:
            pass
    return {"ok": bool(node), "version": version}


JS_SYNTAX_HINTS = [
    (r"missing \) after argument list", "Falta cerrar un paréntesis `)` en una llamada, o falta un `+` o una `,` entre dos valores."),
    (r"Unexpected end of input", "Falta cerrar una llave `}`, un paréntesis `)` o un corchete `]` en alguna parte."),
    (r"Invalid or unexpected token", "Hay un texto sin su comilla de cierre o un carácter extraño (¿comillas tipográficas “ ” copiadas de un documento?)."),
    (r"Unexpected string", "Hay dos textos seguidos: falta un `+`, una `,` o un operador entre ellos."),
    (r"Unexpected identifier", "Hay un nombre donde JavaScript no lo esperaba: ¿falta una `,`, un operador o cerrar comillas en la línea anterior?"),
    (r"Unexpected number", "Hay un número donde JavaScript no lo esperaba: ¿falta un operador o una `,`?"),
    (r"Unexpected token '\}'", "Sobra una llave `}` o falta abrir una `{` antes."),
    (r"Unexpected token '\)'", "Sobra un paréntesis `)` o falta abrir uno antes."),
    (r"Unexpected token", "Hay algo fuera de lugar: revisa llaves, paréntesis y comas de esta línea y la anterior."),
    (r"has already been declared", "Declaraste dos veces el mismo nombre con `let`, `const` o `class`. Usa otro nombre o quita la segunda declaración."),
    (r"Missing initializer in const declaration", "Una constante `const` necesita su valor en la misma línea: `const x = 5;`."),
    (r"Illegal return statement", "Hay un `return` fuera de una función."),
    (r"await is only valid", "`await` solo funciona dentro de una función `async`."),
    (r"Cannot use import statement", "Aquí el programa es un archivo simple: no uses `import`; todo va en el mismo archivo."),
    (r"Unexpected token 'export'", "Aquí el programa es un archivo simple: no uses `export`."),
    (r"Invalid left-hand side in assignment", "Estás asignando a algo que no es una variable. ¿Querías comparar con `===` en vez de `=`?"),
]
JS_RUNTIME_HINTS = [
    (r"ReferenceError: (\S+) is not defined", "JavaScript no conoce ese nombre. Revisa mayúsculas y minúsculas y que esté declarado con `let`, `const` o `function`."),
    (r"Cannot access '[^']+' before initialization", "Usas una variable `let`/`const` antes de la línea donde la declaras."),
    (r"Assignment to constant variable", "Intentaste cambiar una `const`. Si su valor debe cambiar, declárala con `let`."),
    (r"Cannot read properties of (undefined|null)", "Usaste `.algo` sobre un valor `undefined` o `null`: esa variable no tiene lo que crees (¿índice fuera de rango o propiedad mal escrita?)."),
    (r"Cannot set properties of (undefined|null)", "Intentaste guardar una propiedad en algo que vale `undefined` o `null`."),
    (r"is not a function", "Llamas con `()` a algo que no es una función. Revisa el nombre del método (mayúsculas, plural) y el tipo del valor."),
    (r"is not a constructor", "Usaste `new` con algo que no es una clase."),
    (r"is not iterable", "Intentaste recorrer con `for...of` o `...` algo que no es un arreglo ni una lista."),
    (r"Maximum call stack size exceeded", "Recursión sin fin: falta el caso base o no se acerca a él."),
    (r"Invalid array length", "Creaste un arreglo con un tamaño negativo o no entero."),
    (r"is not valid JSON|Unexpected token .* in JSON|Unexpected end of JSON input", "`JSON.parse` recibió un texto que no es JSON válido (las claves y textos van entre comillas dobles)."),
    (r"heap out of memory|Allocation failed", "El programa usó demasiada memoria (¿un arreglo que crece sin parar?)."),
    (r"Class constructor .* cannot be invoked without 'new'", "Para crear un objeto de una clase hay que usar `new`."),
    (r"must call super constructor|Must call super", "En una clase hija, llama a `super(...)` al inicio del constructor, antes de usar `this`."),
]

JS_RUN_PRELUDE = r"""// Arranque de Aprende código: prompt() lee una línea de la entrada del programa, como en el navegador.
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
  // Muestra la pregunta y la respuesta, como si alguien la escribiera en una terminal.
  if (msg !== undefined && msg !== null) process.stdout.write(String(msg) + (resp === null ? "" : resp) + "\n");
  return resp;
};
globalThis.alert = (msg) => console.log(String(msg));
require("./main.js");
"""

JS_HARNESS = r""""use strict";
const fs = require("fs"), vm = require("vm");
const src = fs.readFileSync(__dirname + "/main.js", "utf8");
const noop = () => {};
const box = {
  console: { log: noop, info: noop, warn: noop, error: noop, table: noop, dir: noop, clear: noop },
  prompt: () => null, alert: noop, setTimeout, clearTimeout, setInterval, clearInterval, queueMicrotask, structuredClone,
  require, module: { exports: {} }, process: { argv: [], env: {}, exit: noop },
};
box.exports = box.module.exports;
const ctx = vm.createContext(box);
const say = (s) => process.stdout.write(s + "\n");
const oneLine = (e) => String(e && e.name ? e.name + ": " + e.message : e).replace(/[\r\n|]+/g, " ");
function show(v) {
  if (v === undefined) return "undefined";
  if (typeof v === "function") return "una función";
  if (typeof v === "number" && Number.isNaN(v)) return "NaN";
  try { const j = JSON.stringify(v); return j === undefined ? String(v) : j; } catch (e) { return String(v); }
}
function same(a, b) {
  if (typeof a === "number" && typeof b === "number") return Math.abs(a - b) < 1e-6 || (Number.isNaN(a) && Number.isNaN(b));
  if (a === b) return true;
  if (a && b && typeof a === "object" && typeof b === "object") {
    if (Array.isArray(a) !== Array.isArray(b)) return false;
    const ka = Object.keys(a), kb = Object.keys(b);
    return ka.length === kb.length && kb.every((k) => same(a[k], b[k]));
  }
  return false;
}
const T = [
/*ITEMS*/
];
(async () => {
  try { vm.runInContext(src, ctx, { filename: "main.js", timeout: 4000 }); }
  catch (e) { say("@@LOAD|" + oneLine(e)); }
  for (const t of T) {
    if (t.s !== undefined) {
      try { vm.runInContext(t.s, ctx, { timeout: 4000 }); } catch (e) { say("@@SETUP|" + oneLine(e)); }
      continue;
    }
    try {
      let got = vm.runInContext(t.e, ctx, { timeout: 4000 });
      if (got && typeof got.then === "function")
        got = await Promise.race([got, new Promise((_, no) => setTimeout(() => no(new Error("la promesa no terminó en 3 s")), 3000))]);
      say("@@" + (same(got, t.x) ? "PASS" : "FAIL") + "|" + t.l + "|" + show(t.x) + "|" + show(got));
    } catch (e) { say("@@FAIL|" + t.l + "|" + show(t.x) + "|lanzó " + oneLine(e)); }
  }
  process.exit(0);
})();
"""


def _node():
    return shutil.which("node")


def _js_clean(text, d):
    out = []
    for l in text.replace(d + os.sep, "").replace(d, "").splitlines():
        if "node:internal" in l or "_aprende_" in l or l.startswith("Node.js v") or "vm.js" in l:
            continue
        out.append(l)
    return "\n".join(out).strip()


def js_hint(stderr):
    for pat, hint in JS_RUNTIME_HINTS:
        if re.search(pat, stderr):
            return hint
    return None


def _js_parse_syntax(stderr):
    lines = stderr.splitlines()
    line_no, code, msg = None, "", None
    for i, l in enumerate(lines):
        m = re.search(r"main\.js:(\d+)\s*$", l)
        if m and line_no is None:
            line_no = int(m.group(1))
            code = lines[i + 1].strip() if i + 1 < len(lines) else ""
        m2 = re.match(r"^(\w*Error): (.*)$", l.strip())
        if m2 and msg is None:
            msg = m2.group(1) + ": " + m2.group(2)
    if msg is None:
        return []
    hint = next((h for pat, h in JS_SYNTAX_HINTS if re.search(pat, msg)), None)
    return [{"file": "main.js", "line": line_no or 1, "msg": msg, "code": code, "hint": hint}]


def js_build(d):
    """Revisión de sintaxis con `node --check` (JavaScript no se compila, pero así se detectan errores antes de correr)."""
    try:
        r = _run([_node(), "--check", "main.js"], d, timeout=TIMEOUT_COMPILE)
    except OSError as e:
        return {"ok": False, "msg": str(e)}
    errs = _js_parse_syntax(r["stderr"])
    return {"ok": r["exit"] == 0, "errors": errs, "raw": _js_clean(r["stderr"], d)[:2000], "timeout": r["timeout"]}


def js_run(d, stdin=""):
    p = os.path.join(d, "_aprende_run.js")
    if not os.path.exists(p):
        with open(p, "w", encoding="utf-8") as f:
            f.write(JS_RUN_PRELUDE)
    r = _run([_node(), "--max-old-space-size=256", "_aprende_run.js"], d, stdin=stdin)
    r["stderr"] = _js_clean(r["stderr"], d)
    return r


def _js_harness(d, tests):
    """Carga el código del estudiante en un contexto aparte y evalúa expresiones contra lo esperado.
    tests['harness'] es una lista: (etiqueta, expresión JS, valor esperado en JS) o un texto = instrucción de preparación."""
    items = []
    for h in tests["harness"]:
        if isinstance(h, str):
            items.append("{s: %s}" % json.dumps(h, ensure_ascii=False))
        else:
            items.append("{l: %s, e: %s, x: (%s)}" % (json.dumps(h[0], ensure_ascii=False), json.dumps(h[1], ensure_ascii=False), h[2]))
    with open(os.path.join(d, "_aprende_test.js"), "w", encoding="utf-8") as f:
        f.write(JS_HARNESS.replace("/*ITEMS*/", ",\n".join(items)))
    r = _run([_node(), "--max-old-space-size=256", "_aprende_test.js"], d)
    need = "\nLa misión pide: " + tests["requires"] if tests.get("requires") else ""
    results = []
    for l in r["stdout"].splitlines():
        if not l.startswith("@@"):
            continue
        if l.startswith("@@LOAD|") or l.startswith("@@SETUP|"):
            err = l.split("|", 1)[1]
            results.append({"label": "Tu código se carga sin errores", "ok": False,
                            "detail": err + ("\n" + (js_hint(err) or "")).rstrip() + need})
            continue
        status, label, exp, val = (l.split("|", 3) + ["", "", ""])[:4]
        ok = status == "@@PASS"
        detail = ""
        if not ok:
            detail = f"Esperaba {exp} y obtuve {val}"
            if re.search(r"is not defined|is not a function|is not a constructor|Cannot read properties", val):
                detail += need
        results.append({"label": label, "ok": ok, "detail": detail})
    if not results:
        results.append({"label": "Las pruebas no pudieron correr", "ok": False,
                        "detail": ("Tardó demasiado. " if r["timeout"] else "") + (_js_clean(r["stderr"], d) or "sin detalles")[:300]})
    return results


# ================================================================ Registro de motores
ENGINES = {
    "java": {
        "file": "Main.java",
        "available": lambda: bool(_tool("javac") and _tool("java")),
        "build": lambda d: compile_files(d, ["Main.java"]),
        "run": lambda d, stdin="": run_class(d, "Main", stdin),
        "harness": _java_harness,
        "hint": runtime_hint,
        "missing": "No encontré el JDK (javac). Instala Java 21 y reinicia el programa.",
        "info": lambda: (lambda j: {"ok": j["javac"] and j["java"], "version": j["version"]})(jdk_info()),
    },
    "javascript": {
        "file": "main.js",
        "available": lambda: bool(_node()),
        "build": js_build,
        "run": js_run,
        "harness": _js_harness,
        "hint": js_hint,
        "missing": "No encontré Node.js (node). Instálalo desde nodejs.org y reinicia el programa.",
        "info": node_info,
    },
}

# Nombres públicos para los motores de engines/ (no uses los privados desde allí).
run_process = _run          # (cmd, cwd, stdin="", timeout=TIMEOUT_RUN) -> {stdout, stderr, exit, timeout, flooded, ms, ...}
kill_process = _kill
js_engine = ENGINES["javascript"]


def register(lang, engine):
    """Lo llama cada motor de engines/<lang>.py. Claves: file, available, build, run, harness, hint, missing, info
    y opcionalmente setup_file (archivo donde se escribe el código oculto de la lección)."""
    ENGINES[lang] = engine


_TOOLS = {"at": 0.0, "data": None}
_TOOLS_LOCK = threading.Lock()
TOOLS_TTL = 600   # segundos: preguntar la versión de 10 herramientas cuesta ~1 s, así que se guarda


def _one_info(eng):
    try:
        return eng["info"]()
    except Exception as e:   # un motor roto no debe tumbar el servidor
        return {"ok": False, "version": None, "error": str(e)}


def tools_info(fresh=False):
    """Estado de la herramienta de cada lenguaje, para la página. Se consulta en paralelo y se guarda TOOLS_TTL segundos."""
    with _TOOLS_LOCK:
        if not fresh and _TOOLS["data"] is not None and time.time() - _TOOLS["at"] < TOOLS_TTL:
            return _TOOLS["data"]
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=len(ENGINES)) as ex:
            data = dict(zip(ENGINES.keys(), ex.map(_one_info, ENGINES.values())))
        _TOOLS.update(at=time.time(), data=data)
        return data


def _load_engines():
    import importlib
    import sys
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "engines")
    if not os.path.isdir(here):
        return
    for name in sorted(os.listdir(here)):
        if name.endswith(".py") and not name.startswith("_"):
            try:
                importlib.import_module("engines." + name[:-3])
            except Exception as e:
                sys.stderr.write("No pude cargar el motor %s: %r\n" % (name, e))


_load_engines()
