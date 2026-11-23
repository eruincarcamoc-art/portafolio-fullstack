# -*- coding: utf-8 -*-
"""Motor de C#: compila directo con Roslyn (csc.dll del SDK de .NET, sin msbuild: mucho más rápido que `dotnet build`)
y ejecuta con `dotnet main.dll`.

Pruebas (harness): TESTS[id]["harness"] es una lista de
  (etiqueta, expresión C#, valor esperado en C#)   o   un texto = sentencia de preparación (p. ej. "var __api = new Api();").
Se genera _aprende_test.cs, que se compila JUNTO con main.cs del estudiante; un Main propio (-main:__AprendeTest) corre las comprobaciones
y termina con Environment.Exit(0): el Main y las sentencias de nivel superior del estudiante nunca se ejecutan. Por eso lo que se prueba
debe vivir en clases (p. ej. `public static class Utilidades`): las funciones locales de nivel superior no son visibles."""
import glob
import os
import re
import shutil

import runner

_cache = {}


def _ver_key(p):
    return [int(x) if x.isdigit() else 0 for x in re.split(r"[.\-]", p)]


def _root():
    if "root" in _cache:
        return _cache["root"]
    res = None
    exe = shutil.which("dotnet")
    cands = [os.path.dirname(os.path.realpath(exe))] if exe else []
    cands += [os.environ.get("DOTNET_ROOT", ""), r"C:\Program Files\dotnet", "/usr/share/dotnet", "/usr/lib/dotnet", "/opt/dotnet"]
    for c in cands:
        if not c or not os.path.isdir(c):
            continue
        sdks = sorted(glob.glob(os.path.join(c, "sdk", "*", "Roslyn", "bincore", "csc.dll")), key=lambda p: _ver_key(p.split(os.sep)[-4]))
        refs = sorted(glob.glob(os.path.join(c, "packs", "Microsoft.NETCore.App.Ref", "*", "ref", "net*.0")),
                      key=lambda p: (_ver_key(os.path.basename(p)[3:]), _ver_key(p.split(os.sep)[-3])))
        dn = os.path.join(c, "dotnet.exe" if os.name == "nt" else "dotnet")
        if sdks and refs and (os.path.exists(dn) or exe):
            ref = refs[-1]
            major = os.path.basename(ref)[3:].split(".")[0]
            rts = sorted(glob.glob(os.path.join(c, "shared", "Microsoft.NETCore.App", major + ".*")), key=lambda p: _ver_key(os.path.basename(p)))
            rt = os.path.basename(rts[-1]) if rts else major + ".0.0"
            res = {"dotnet": dn if os.path.exists(dn) else exe, "csc": sdks[-1], "ref": ref, "major": major, "rt": rt,
                   "sdk": sdks[-1].split(os.sep)[-4]}
            break
    _cache["root"] = res
    return res


def _info():
    r = _root()
    return {"ok": bool(r), "version": r["sdk"] if r else None}


GLOBALS = """global using System;
global using System.Collections.Generic;
global using System.IO;
global using System.Linq;
global using System.Text;
global using System.Threading;
global using System.Threading.Tasks;
"""
# Entrada/salida en UTF-8, para que las tildes y la ñ salgan bien; la cultura invariante va en runtimeconfig.
INIT = """using System.Runtime.CompilerServices;
static class __AprendeInit {
    [ModuleInitializer] internal static void Init() {
        var u = new UTF8Encoding(false);
        Console.SetOut(new StreamWriter(Console.OpenStandardOutput(), u) { AutoFlush = true });
        Console.SetError(new StreamWriter(Console.OpenStandardError(), u) { AutoFlush = true });
        Console.SetIn(new StreamReader(Console.OpenStandardInput(), u));
    }
}
"""

HARNESS = r'''using System.Runtime.CompilerServices;
static class __AprendeTest {
    static TextWriter __out = null!;
    static string __one(string s) => s.Replace("\r", " ").Replace("\n", " ").Replace("|", "/");
    static string __show(object? v) {
        if (v == null) return "null";
        if (v is string s) return "\"" + s + "\"";
        if (v is bool b) return b ? "true" : "false";
        if (v is char c) return "'" + c + "'";
        if (v is System.Collections.IEnumerable e) {
            var parts = new List<string>();
            foreach (var x in e) parts.Add(__show(x));
            return "[" + string.Join(", ", parts) + "]";
        }
        if (v is IFormattable f) return f.ToString(null, System.Globalization.CultureInfo.InvariantCulture);
        return v.ToString() ?? "null";
    }
    static bool __num(object? v) => v is sbyte || v is byte || v is short || v is ushort || v is int || v is uint || v is long || v is ulong || v is float || v is double || v is decimal;
    static bool __same(object? a, object? b) {
        if (a == null || b == null) return a == null && b == null;
        if (__num(a) && __num(b)) {
            double x = Convert.ToDouble(a), y = Convert.ToDouble(b);
            return Math.Abs(x - y) < 1e-6 || (double.IsNaN(x) && double.IsNaN(y));
        }
        if (a is string || b is string) return a.Equals(b);
        if (a is System.Collections.IEnumerable ea && b is System.Collections.IEnumerable eb) {
            var la = ea.Cast<object?>().ToList(); var lb = eb.Cast<object?>().ToList();
            if (la.Count != lb.Count) return false;
            for (int i = 0; i < la.Count; i++) if (!__same(la[i], lb[i])) return false;
            return true;
        }
        return a.Equals(b);
    }
    static object? __await(object? v) {
        if (v is Task t) {
            if (!t.Wait(3000)) throw new Exception("la tarea no terminó en 3 s");
            var r = t.GetType().GetProperty("Result")?.GetValue(t);
            return r != null && r.GetType().Name == "VoidTaskResult" ? null : r;
        }
        return v;
    }
    static string __err(Exception e) {
        while (e.InnerException != null && (e is AggregateException || e is System.Reflection.TargetInvocationException)) e = e.InnerException;
        return e.GetType().Name + ": " + e.Message;
    }
    static string __fallo(Action a) {
        try { a(); return "no lanzó error"; } catch (Exception e) { return __err(e).Substring(__err(e).IndexOf(": ") + 2); }
    }
    static void __t(string label, Func<object?> got, Func<object?> exp) {
        object? x = null, g = null;
        try { x = exp(); } catch (Exception e) { __out.WriteLine("@@FAIL|" + __one(label) + "|?|error en la prueba " + __one(__err(e))); return; }
        try { g = __await(got()); }
        catch (Exception e) { __out.WriteLine("@@FAIL|" + __one(label) + "|" + __one(__show(x)) + "|lanzó " + __one(__err(e))); return; }
        __out.WriteLine("@@" + (__same(g, x) ? "PASS" : "FAIL") + "|" + __one(label) + "|" + __one(__show(x)) + "|" + __one(__show(g)));
    }
    internal static void Main() {
        __out = new StreamWriter(Console.OpenStandardOutput(), new UTF8Encoding(false)) { AutoFlush = true };
        Console.SetOut(TextWriter.Null);
        Console.SetIn(new StringReader(""));
        try { Run(); }
        catch (Exception e) { __out.WriteLine("@@SETUP|" + __one(__err(e))); }
        __out.Flush();
        Environment.Exit(0);
    }
    static void Run() {
/*BODY*/
    }
}
'''

CS_HINTS = [
    (r"CS1002", "Falta un `;` al final de la instrucción. Revisa esta línea o la anterior."),
    (r"CS1003|CS1026|CS1025", "Falta un símbolo (por ejemplo `;`, `)` o `,`): revisa esta línea y la anterior."),
    (r"CS1513", "Falta cerrar una llave `}` en alguna parte."),
    (r"CS1514", "Falta abrir una llave `{` después de la declaración."),
    (r"CS1022", "Sobra una llave `}` o falta abrir una `{` antes."),
    (r"CS1010|CS1039", "Un texto no tiene su comilla de cierre."),
    (r"CS1501|CS7036", "Llamas a un método o constructor con parámetros que no coinciden con los que definiste."),
    (r"CS0103", "C# no reconoce ese nombre. Revisa mayúsculas y minúsculas, que la variable esté declarada y al alcance (dentro del bloque donde la usas)."),
    (r"CS0029", "Guardas un tipo de dato en una variable de otro tipo (por ejemplo un `string` en un `int`). Convierte con `int.Parse` o `ToString()`."),
    (r"CS0266", "Estás metiendo un número con decimales (`double`) en un `int`, o un tipo grande en uno chico. Usa un cast como `(int)x` o cambia el tipo."),
    (r"CS0161", "Un método con tipo de retorno debe devolver algo (`return`) en todos los caminos."),
    (r"CS0165", "Usas una variable antes de darle un valor."),
    (r"CS0246", "C# no conoce ese tipo o espacio de nombres. Revisa el nombre (mayúsculas) y los `using` (por ejemplo `System.Text`)."),
    (r"CS0234", "Ese espacio de nombres no existe dentro de aquel. Revisa el `using`."),
    (r"CS1061", "Ese objeto no tiene ese método o propiedad. Revisa el nombre (mayúsculas, plural) y el tipo del valor."),
    (r"CS0128|CS0111|CS0102", "Declaraste dos veces el mismo nombre en el mismo lugar. Usa otro nombre."),
    (r"CS0136|CS0841", "Ya existe una variable con ese nombre en este alcance, o la usas antes de declararla."),
    (r"CS0120", "Usas algo no estático desde un método `static`: crea un objeto con `new` o hazlo `static`."),
    (r"CS0122", "Ese miembro es `private`: usa una propiedad o un método público."),
    (r"CS0535|CS0534", "La clase debe implementar todos los miembros de la interfaz o de la clase abstracta."),
    (r"CS0115|CS0506", "Para usar `override`, el método del padre debe ser `virtual` o `abstract` y tener la misma firma."),
    (r"CS0200|CS8852|CS0191", "Esa propiedad o campo es de solo lectura: solo se asigna en el constructor o en su inicializador."),
    (r"CS0019|CS0023", "Ese operador no se puede usar con esos tipos de datos (por ejemplo comparar un `string` con un `int`)."),
    (r"CS8600|CS8602|CS8604", "Puede haber un `null` aquí. Comprueba con `if (x != null)` o usa `?.` y `??`."),
    (r"CS0030|CS0031", "No se puede convertir ese valor a ese tipo."),
    (r"CS4033|CS4032", "`await` solo funciona dentro de un método marcado `async`."),
    (r"CS0117|CS0426", "Esa clase no tiene ese miembro. Revisa el nombre."),
    (r"CS1503|CS1502", "Un argumento no tiene el tipo que el método espera."),
    (r"CS0305|CS0308", "A ese tipo genérico le faltan o le sobran tipos entre `<>`."),
    (r"CS8803|CS8801", "Las sentencias de nivel superior (código suelto) van antes de las clases y solo en un archivo."),
]
RUN_HINTS = [
    (r"NullReferenceException", "Usaste una variable que vale `null` (nunca hiciste `new`, o no le asignaste un objeto)."),
    (r"IndexOutOfRangeException", "Te pasaste del rango del arreglo. Recuerda: el último índice es `Length - 1`."),
    (r"ArgumentOutOfRangeException", "Pediste una posición que no existe en la lista o en el texto."),
    (r"DivideByZeroException", "Dividiste un entero entre cero."),
    (r"FormatException", "Intentaste convertir a número un texto que no lo es. Usa `int.TryParse` para comprobar antes."),
    (r"OverflowException", "El número no cabe en ese tipo (por ejemplo, demasiado grande para un `int`)."),
    (r"InvalidCastException", "Convertiste un objeto a un tipo que no es."),
    (r"KeyNotFoundException", "Pediste una clave que no está en el `Dictionary`. Usa `TryGetValue` o `ContainsKey`."),
    (r"InvalidOperationException: Collection was modified", "Modificaste una lista mientras la recorrías con foreach. Usa un `for` hacia atrás o `RemoveAll`."),
    (r"InvalidOperationException: Sequence contains no", "Pediste `First`, `Single` o `Max` de una secuencia vacía. Usa `FirstOrDefault` o comprueba `Any()`."),
    (r"InvalidOperationException", "Esa operación no es válida en el estado actual del objeto."),
    (r"StackOverflowException|Stack overflow", "Recursión sin fin: falta el caso base o no se acerca a él."),
    (r"ArgumentNullException", "Pasaste `null` a algo que no lo acepta."),
    (r"ArgumentException", "Le pasaste a un método un argumento que no acepta (por ejemplo una clave repetida en un `Dictionary`)."),
    (r"OutOfMemoryException", "El programa usó demasiada memoria."),
    (r"NotImplementedException", "Llegaste a un método que todavía no está implementado."),
    (r"FileNotFoundException|DirectoryNotFoundException", "Ese archivo no existe (aquí el programa corre en una carpeta temporal)."),
    (r"TaskCanceledException|OperationCanceledException", "Una tarea se canceló o se agotó su tiempo."),
]

MISSING = "No encontré el SDK de .NET (dotnet). Instálalo desde dotnet.microsoft.com/download (.NET 10) y reinicia el programa."


def hint(stderr):
    for pat, h in RUN_HINTS:
        if re.search(pat, stderr or ""):
            return h
    return None


def _clean(text, d):
    out = []
    for l in text.replace(d + os.sep, "").replace(d, "").splitlines():
        if "_aprende_" in l or "__Aprende" in l:
            continue
        out.append(l.rstrip())
    return "\n".join(out).strip()


def _write(d, name, text):
    with open(os.path.join(d, name), "w", encoding="utf-8") as f:
        f.write(text)


def _csc(d, sources, out, main=None):
    r = _root()
    dlls = sorted(glob.glob(os.path.join(r["ref"], "*.dll")))
    _write(d, "_aprende_refs.rsp", "\n".join('-r:"%s"' % p for p in dlls))
    _write(d, "_aprende_globals.cs", GLOBALS)
    _write(d, "_aprende_init.cs", INIT)
    cmd = [r["dotnet"], r["csc"], "-nologo", "-nullable:enable", "-langversion:latest", "-debug:embedded", "-warn:0",
           "-utf8output", "-out:" + out] + (["-main:" + main] if main else []) + [ "@_aprende_refs.rsp", "_aprende_globals.cs", "_aprende_init.cs"] + sources
    res = runner.run_process(cmd, cwd=d, timeout=runner.TIMEOUT_COMPILE)
    _write(d, os.path.splitext(out)[0] + ".runtimeconfig.json",
           '{"runtimeOptions":{"tfm":"net%s.0","framework":{"name":"Microsoft.NETCore.App","version":"%s"},'
           '"configProperties":{"System.Globalization.Invariant":true,"System.GC.HeapHardLimit":402653184,'
           '"System.GC.Concurrent":false,"System.Runtime.TieredPGO":false}}}' % (r["major"], r["rt"]))
    return res


def _parse(text, d, src="main.cs"):
    errs = []
    try:
        with open(os.path.join(d, src), encoding="utf-8") as f:
            lines = f.read().splitlines()
    except OSError:
        lines = []
    for l in text.replace(d + os.sep, "").replace(d, "").splitlines():
        m = re.match(r"^(\S+?)\((\d+),(\d+)\): error (CS\d+): (.*?)(\s+\[.*\])?$", l.strip())
        if m and m.group(1) == src:
            ln = int(m.group(2))
            h = next((x for pat, x in CS_HINTS if re.search(pat, m.group(4))), None)
            errs.append({"file": src, "line": ln, "msg": m.group(4) + ": " + m.group(5),
                         "code": lines[ln - 1].strip() if 0 < ln <= len(lines) else "", "hint": h})
    return errs[:8]


def build(d):
    if not _root():
        return {"ok": False, "msg": MISSING}
    try:
        r = _csc(d, ["main.cs"], "main.dll")
    except OSError as e:
        return {"ok": False, "msg": str(e)}
    txt = r["stdout"] + "\n" + r["stderr"]
    return {"ok": r["exit"] == 0, "errors": _parse(txt, d), "raw": _clean(txt, d)[:2000], "timeout": r["timeout"]}


def run(d, stdin=""):
    res = runner.run_process([_root()["dotnet"], "main.dll"], cwd=d, stdin=stdin)
    res["stderr"] = _clean(res["stderr"], d)
    return res


def harness(d, tests):
    body = []
    for h in tests["harness"]:
        if isinstance(h, str):
            body.append("        " + h)
        else:
            lab = h[0].replace("\\", "\\\\").replace('"', '\\"')
            body.append('        __t("%s", () => (object?)(%s), () => (object?)(%s));' % (lab, h[1], h[2]))
    _write(d, "_aprende_test.cs", HARNESS.replace("/*BODY*/", "\n".join(body)))
    need = "\nLa misión pide: " + tests["requires"] if tests.get("requires") else ""
    c = _csc(d, ["main.cs", "_aprende_test.cs"], "test.dll", "__AprendeTest")
    if c["exit"] != 0:
        txt = c["stdout"] + c["stderr"]
        errs = _parse(txt, d) or _parse(txt, d, "_aprende_test.cs")
        first = errs[0]["msg"] if errs else _clean(txt, d)[:200]
        return [{"label": "Tu código tiene lo que pide la misión", "ok": False, "detail": "C# dice: " + first + need}]
    r = runner.run_process([_root()["dotnet"], "test.dll"], cwd=d, timeout=15)
    results = []
    for l in r["stdout"].splitlines():
        if not l.startswith("@@"):
            continue
        if l.startswith("@@SETUP|"):
            results.append({"label": "Tu código se carga sin errores", "ok": False, "detail": l.split("|", 1)[1] + need})
            continue
        status, label, exp, val = (l.split("|", 3) + ["", "", ""])[:4]
        ok = status == "@@PASS"
        results.append({"label": label, "ok": ok, "detail": "" if ok else f"Esperaba {exp} y obtuve {val}"})
    if not results:
        results.append({"label": "Las pruebas no pudieron correr", "ok": False,
                        "detail": ("Tardó demasiado. " if r["timeout"] else "") + (_clean(r["stderr"], d) or "sin detalles")[:300]})
    return results


runner.register("csharp", {
    "file": "main.cs",
    "available": lambda: bool(_root()),
    "info": _info,
    "build": build,
    "run": run,
    "harness": harness,
    "hint": hint,
    "missing": MISSING,
})
