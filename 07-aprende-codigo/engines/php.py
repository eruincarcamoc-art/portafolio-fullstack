# -*- coding: utf-8 -*-
"""Motor de PHP: `php -l` para la sintaxis y `php main.php` para ejecutar. Guía: docs/GUIA_LENGUAJES.md"""
import json
import os
import re
import shutil

import runner

FLAGS = ["-d", "display_errors=stderr", "-d", "error_reporting=E_ALL", "-d", "html_errors=0", "-d", "memory_limit=256M"]

SYNTAX_HINTS = [
    (r"unexpected end of file", "Falta cerrar una llave `}`, un paréntesis `)` o unas comillas en alguna parte."),
    (r"unexpected variable", "Casi seguro falta un `;` al final de la línea anterior (o una `,` / operador antes de esa variable)."),
    (r"unexpected token \";\"", "Hay un `;` donde PHP esperaba otra cosa: revisa paréntesis y operadores de esa línea."),
    (r"unexpected token \"\}\"", "Sobra una llave `}` o falta un `;` justo antes."),
    (r"unexpected token \"\)\"", "Sobra un paréntesis `)` o falta algo antes de él."),
    (r"unexpected identifier", "Hay un nombre donde PHP no lo esperaba: ¿falta un `;`, un `$` en una variable o un operador?"),
    (r"unexpected double-quoted string|unexpected single-quoted string|unexpected string content", "Hay dos textos seguidos: falta un `.` (concatenar), una `,` o un `;` entre ellos."),
    (r"unexpected integer|unexpected floating-point", "Hay un número donde PHP no lo esperaba: ¿falta un operador, una `,` o un `;`?"),
    (r"unterminated|Unclosed", "Hay un paréntesis, llave o comilla sin cerrar."),
    (r"unexpected token \"else\"|unexpected token \"elseif\"", "Un `else` solo puede ir justo después del bloque `if`; revisa las llaves."),
    (r"Cannot redeclare|already been declared", "Declaraste dos veces la misma función o clase. Cambia el nombre de una."),
    (r"unexpected token \"=>\"", "La flecha `=>` va dentro de un arreglo (`['a' => 1]`) o en una función flecha `fn($x) => ...`."),
    (r"syntax error, unexpected", "Hay algo fuera de lugar: revisa `;`, comas, llaves y paréntesis de esta línea y de la anterior."),
]
RUNTIME_HINTS = [
    (r"Undefined variable", "Usas una variable que no existe: revisa que esté escrita igual (con `$`, mayúsculas) y que se haya asignado antes. Dentro de una función solo ves sus propias variables."),
    (r"Undefined array key|Undefined offset", "Pediste una posición o clave del arreglo que no existe. Revisa el índice (empieza en 0) o usa `isset()` / `??`."),
    (r"Undefined property", "El objeto no tiene esa propiedad: revisa el nombre (y que lleve `$this->` dentro de la clase)."),
    (r"Call to undefined function", "Llamas a una función que no existe: revisa el nombre y las mayúsculas, o defínela antes de usarla."),
    (r"Call to undefined method", "Esa clase no tiene ese método: revisa el nombre o la clase del objeto."),
    (r"Call to a member function .* on (null|int|string|array|bool)", "Usaste `->método()` sobre algo que no es un objeto (suele ser `null`): ¿la variable se asignó bien?"),
    (r"Class \"[^\"]+\" not found", "PHP no encuentra esa clase: revisa el nombre y que la hayas definido en el archivo."),
    (r"Division by zero|DivisionByZeroError|Modulo by zero", "Dividiste entre cero. Comprueba el divisor antes de dividir."),
    (r"ArgumentCountError", "Llamaste a una función con menos argumentos de los que pide."),
    (r"Unsupported operand types", "Intentaste operar con tipos que no se pueden combinar (por ejemplo un arreglo con un número)."),
    (r"Array to string conversion", "Intentaste imprimir un arreglo como texto. Usa `implode()`, `print_r()` o `json_encode()`."),
    (r"Cannot modify readonly property", "Una propiedad `readonly` solo se puede asignar una vez, dentro del constructor."),
    (r"Cannot instantiate (abstract|interface|enum|trait)", "No se pueden crear objetos con `new` de una clase abstracta, interfaz, trait o enum."),
    (r"TypeError|must be of type", "Pasaste o devolviste un valor de un tipo que no coincide con la declaración (`int`, `string`, `array`...). Revisa los tipos."),
    (r"Maximum execution time|Maximum call stack|Allowed memory size", "El programa consume demasiado tiempo o memoria: ¿bucle infinito o recursión sin caso base?"),
    (r"Cannot access (private|protected) |Call to (private|protected) ", "Eso es `private`/`protected`: solo se usa desde dentro de la clase (o sus hijas)."),
    (r"JsonException|Syntax error", "El texto no es JSON válido: claves y textos van entre comillas dobles."),
    (r"Uncaught", "Se lanzó una excepción y nadie la atrapó: envuelve el código en `try { } catch (Exception $e) { }`."),
]

HARNESS = r"""<?php
error_reporting(E_ALL);
ini_set('display_errors', 'stderr');
$__T = json_decode(file_get_contents(__DIR__ . '/_aprende_tests.json'), true);
function __one($e) { return preg_replace('/[\r\n|]+/', ' ', get_class($e) . ': ' . $e->getMessage()); }
function __load() {
    ob_start();
    try { include __DIR__ . '/main.php'; }
    catch (Throwable $e) { while (ob_get_level() > 0) ob_end_clean(); echo "@@LOAD|" . __one($e) . "\n"; return; }
    while (ob_get_level() > 0) ob_end_clean();
}
function __show($v) {
    if ($v === null) return 'null';
    if ($v === true) return 'true';
    if ($v === false) return 'false';
    if (is_object($v)) return 'objeto ' . get_class($v);
    $j = json_encode($v, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PARTIAL_OUTPUT_ON_ERROR);
    return preg_replace('/[\r\n|]+/', ' ', (string)$j);
}
function __same($a, $b) {
    if ((is_int($a) || is_float($a)) && (is_int($b) || is_float($b))) return abs($a - $b) < 1e-6;
    if (is_array($a) && is_array($b)) {
        if (count($a) !== count($b)) return false;
        foreach ($b as $k => $v) { if (!array_key_exists($k, $a) || !__same($a[$k], $v)) return false; }
        return true;
    }
    return $a === $b;
}
__load();
foreach ($__T as $__t) {
    if (isset($__t['s'])) {
        try { ob_start(); eval($__t['s']); ob_end_clean(); }
        catch (Throwable $__e) { while (ob_get_level() > 0) ob_end_clean(); echo "@@SETUP|" . __one($__e) . "\n"; }
        continue;
    }
    try {
        ob_start();
        $__x = eval('return (' . $__t['x'] . ');');
        $__got = eval('return (' . $__t['e'] . ');');
        ob_end_clean();
        echo '@@' . (__same($__got, $__x) ? 'PASS' : 'FAIL') . '|' . $__t['l'] . '|' . __show($__x) . '|' . __show($__got) . "\n";
    } catch (Throwable $__e) {
        while (ob_get_level() > 0) ob_end_clean();
        echo '@@FAIL|' . $__t['l'] . '|' . __show($__x ?? null) . '|lanzó ' . __one($__e) . "\n";
    }
}
"""


def _php():
    return shutil.which("php")


def info():
    p = _php()
    version = None
    if p:
        try:
            r = runner.run_process([p, "-v"], cwd=os.getcwd(), timeout=20)
            m = re.search(r"PHP\s+([\d.]+)", r["stdout"])
            version = m.group(1) if m else None
        except Exception:
            pass
    return {"ok": bool(p), "version": version}


def _clean(text, d):
    t = text.replace(d + os.sep, "").replace(d, "")
    return "\n".join(l for l in t.splitlines() if "_aprende_" not in l).strip()


def hint(stderr):
    for pat, h in RUNTIME_HINTS:
        if re.search(pat, stderr):
            return h
    return None


def build(d):
    try:
        r = runner.run_process([_php(), "-d", "display_errors=stderr", "-l", "main.php"], cwd=d, timeout=runner.TIMEOUT_COMPILE)
    except OSError as e:
        return {"ok": False, "msg": str(e)}
    raw = _clean(r["stdout"] + "\n" + r["stderr"], d)
    if r["exit"] == 0:
        return {"ok": True, "errors": [], "raw": "", "timeout": r["timeout"]}
    errs = []
    try:
        with open(os.path.join(d, "main.php"), encoding="utf-8") as f:
            src = f.read().splitlines()
    except Exception:
        src = []
    m = re.search(r"(Parse|Fatal) error:\s+(.*?) in .*?main\.php on line (\d+)", raw)
    if m:
        n = int(m.group(3))
        h = next((h for pat, h in SYNTAX_HINTS if re.search(pat, m.group(2), re.I)), None)
        errs.append({"file": "main.php", "line": n, "msg": m.group(1) + " error: " + m.group(2),
                     "code": src[n - 1].strip() if 0 < n <= len(src) else "", "hint": h})
    return {"ok": False, "errors": errs, "raw": raw[:2000], "timeout": r["timeout"]}


def run(d, stdin=""):
    r = runner.run_process([_php()] + FLAGS + ["main.php"], cwd=d, stdin=stdin)
    r["stderr"] = _clean(r["stderr"], d)
    return r


def harness(d, tests):
    """tests['harness']: lista de (etiqueta, expresión PHP, valor esperado en PHP) o un texto = instrucciones de preparación
    (p. ej. "$__c = new Cuenta('Ana', 100);"). main.php se incluye con stdin vacío (fgets da false)."""
    items = []
    for h in tests["harness"]:
        items.append({"s": h} if isinstance(h, str) else {"l": h[0], "e": h[1], "x": h[2]})
    with open(os.path.join(d, "_aprende_tests.json"), "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False)
    with open(os.path.join(d, "_aprende_test.php"), "w", encoding="utf-8") as f:
        f.write(HARNESS)
    r = runner.run_process([_php()] + FLAGS + ["_aprende_test.php"], cwd=d)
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
            if re.search(r"undefined|not found|must be of type|ArgumentCount|TypeError", val, re.I):
                detail += need
        results.append({"label": label, "ok": ok, "detail": detail})
    if not results:
        results.append({"label": "Las pruebas no pudieron correr", "ok": False,
                        "detail": ("Tardó demasiado. " if r["timeout"] else "") + (_clean(r["stderr"], d) or _clean(r["stdout"], d) or "sin detalles")[:300]})
    return results


runner.register("php", {
    "file": "main.php",
    "comments": r"//[^\n]*|#[^\n]*|/\*[\s\S]*?\*/",
    "available": lambda: bool(_php()),
    "info": info,
    "build": build,
    "run": run,
    "harness": harness,
    "hint": hint,
    "missing": "No encontré PHP (php). Instálalo desde php.net (o con XAMPP) y reinicia el programa.",
})
