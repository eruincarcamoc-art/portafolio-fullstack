# -*- coding: utf-8 -*-
"""Motor de Go: `go build` / ejecutable / `go test` (archivo aprende_test.go en el mismo paquete).
harness: lista de (etiqueta, expresión Go, valor esperado en Go) o textos = instrucciones de preparación
(por ejemplo '__p := crearPersona("Ana", 25)'; las variables que declaren se marcan como usadas solas)."""
import json
import os
import re
import shutil
import subprocess
import runner

T_BUILD = 90
EXE = "prog.exe" if os.name == "nt" else "prog"
MOD = "module aprende\n\ngo 1.21\n"

BUILD_HINTS = [
    (r"declared and not used", "Declaraste una variable y nunca la usas. Úsala o bórrala (o asígnala a `_`)."),
    (r"imported and not used", "Importaste un paquete que no usas. Quita la línea del `import`."),
    (r"undefined: ", "Go no conoce ese nombre. Revisa mayúsculas, que esté declarado y que hayas importado el paquete."),
    (r"mismatched types", "Mezclas dos tipos distintos (por ejemplo `int` y `float64`). Convierte uno: `float64(x)`."),
    (r"missing return", "Una función con tipo de retorno debe terminar con un `return` en todos sus caminos."),
    (r"cannot use .* as .* value", "Pones un valor de un tipo donde se espera otro. Revisa el tipo o convierte el valor."),
    (r"assignment mismatch", "El número de variables a la izquierda no coincide con los valores que devuelve la función (¿olvidaste el `error`?)."),
    (r"no new variables on left side of :=", "`:=` declara variables nuevas; si ya existe, usa `=`."),
    (r"expected 'package'", "El archivo debe empezar con `package main`."),
    (r"non-declaration statement outside function body", "Hay código suelto fuera de una función. Todo debe ir dentro de `func main()` o de otra función."),
    (r"unexpected newline", "Falta algo al final de la línea (un paréntesis, una coma o una llave)."),
    (r"syntax error: unexpected .*, expected", "Hay un símbolo fuera de lugar: revisa llaves, paréntesis y comas de esta línea y la anterior."),
    (r"syntax error", "Error de sintaxis: revisa llaves `{ }`, paréntesis y comas. En Go la `{` va en la misma línea que el `if`, `for` o `func`."),
    (r"function main is undeclared", "Falta `func main()`: es el punto de entrada del programa."),
    (r"not enough arguments|too many arguments", "Llamas a una función con más o menos argumentos de los que pide."),
    (r"has no field or method", "Ese tipo no tiene ese campo o método. Revisa el nombre (y las mayúsculas)."),
    (r"does not implement|missing method", "El tipo no cumple la interfaz: le falta un método (o lo definiste con puntero)."),
    (r"redeclared in this block|already declared", "Declaraste dos veces el mismo nombre en el mismo bloque."),
    (r"cannot assign to", "No puedes asignar a eso (¿una constante, un carácter de un string?)."),
    (r"invalid operation", "Esa operación no es válida para esos tipos."),
]
RUN_HINTS = [
    (r"index out of range", "Pediste una posición que no existe en el slice o arreglo (los índices van de 0 a len-1)."),
    (r"assignment to entry in nil map", "Escribiste en un map que es `nil`. Créalo antes con `make(map[K]V)` o un literal."),
    (r"nil pointer dereference", "Usaste un puntero que vale `nil`: no apunta a ningún valor. Revisa que lo hayas inicializado."),
    (r"integer divide by zero", "Dividiste un entero entre cero."),
    (r"slice bounds out of range", "Cortaste un slice con límites fuera de rango."),
    (r"all goroutines are asleep|deadlock", "Interbloqueo: alguien espera en un canal o `WaitGroup` y nadie va a avanzar. Revisa `close`, `Done` y los envíos y recepciones."),
    (r"close of closed channel", "Cerraste dos veces el mismo canal."),
    (r"send on closed channel", "Enviaste un valor a un canal ya cerrado."),
    (r"negative WaitGroup counter", "Llamaste a `Done()` más veces que a `Add()`."),
    (r"stack overflow|goroutine stack exceeds", "Recursión sin fin: falta el caso base."),
    (r"interface conversion", "Una aserción de tipo falló: el valor no es del tipo que supones. Usa la forma `v, ok := x.(T)`."),
    (r"strconv\.\w+: parsing", "`strconv` no pudo convertir ese texto. Revisa el valor y maneja el `error` que devuelve."),
    (r"makeslice: len out of range", "Pediste un slice de tamaño negativo con `make`."),
    (r"panic: ", "Tu programa entró en pánico (`panic`). Lee el mensaje de arriba y la línea de `main.go` que aparece abajo."),
]


def _go():
    return shutil.which("go")


def _info():
    g = _go()
    ver = None
    if g:
        try:
            r = subprocess.run([g, "version"], capture_output=True, text=True, timeout=30)
            m = re.search(r"go(\d+\.\d+(?:\.\d+)?)", r.stdout)
            ver = m.group(1) if m else None
        except Exception:
            pass
    return {"ok": bool(g), "version": ver}


def _clean(text, d):
    out = []
    for l in text.replace(d + os.sep, "").replace(d.replace("\\", "/") + "/", "").replace(d, "").splitlines():
        if l.startswith("# ") or l.startswith("FAIL") or l.startswith("exit status"):
            continue
        out.append(l)
    return "\n".join(out).strip()


def hint(stderr):
    for pat, h in RUN_HINTS:
        if re.search(pat, stderr):
            return h
    return None


def _parse(stderr, d):
    try:
        with open(os.path.join(d, "main.go"), encoding="utf-8") as f:
            src = f.read().splitlines()
    except OSError:
        src = []
    errs = []
    for l in stderr.splitlines():
        m = re.match(r"^(?:\.[\\/])?main\.go:(\d+)(?::\d+)?: (.*)$", l.strip())
        if not m:
            continue
        n, msg = int(m.group(1)), m.group(2)
        h = next((x for pat, x in BUILD_HINTS if re.search(pat, msg)), None)
        errs.append({"file": "main.go", "line": n, "msg": msg,
                     "code": src[n - 1].strip() if 0 < n <= len(src) else "", "hint": h})
    return errs[:10]


def _prepare(d):
    p = os.path.join(d, "go.mod")
    if not os.path.exists(p):
        with open(p, "w", encoding="utf-8") as f:
            f.write(MOD)


def build(d):
    _prepare(d)
    try:
        r = runner.run_process(["go", "build", "-o", EXE, "."], cwd=d, timeout=T_BUILD)
    except OSError as e:
        return {"ok": False, "msg": str(e)}
    raw = _clean(r["stderr"], d)
    ok = r["exit"] == 0 and not r["timeout"]
    return {"ok": ok, "errors": [] if ok else _parse(raw, d), "raw": raw[:2000], "timeout": r["timeout"]}


def run(d, stdin=""):
    r = runner.run_process([os.path.join(d, EXE)], cwd=d, stdin=stdin)
    r["stderr"] = _clean(r["stderr"], d)
    return r


PRELUDE = r"""package main

import (
	"errors"
	"fmt"
	"reflect"
	"strings"
	"testing"
	"time"
)

var _ = errors.Is

func __one(v interface{}) string {
	return strings.NewReplacer("\r", " ", "\n", " ", "|", " ").Replace(fmt.Sprint(v))
}

func __show(v interface{}) string {
	if s, ok := v.(string); ok {
		return __one(fmt.Sprintf("%q", s))
	}
	if v == nil {
		return "nil"
	}
	return __one(fmt.Sprintf("%v", v))
}

func __num(v interface{}) (float64, bool) {
	rv := reflect.ValueOf(v)
	switch rv.Kind() {
	case reflect.Int, reflect.Int8, reflect.Int16, reflect.Int32, reflect.Int64:
		return float64(rv.Int()), true
	case reflect.Uint, reflect.Uint8, reflect.Uint16, reflect.Uint32, reflect.Uint64:
		return float64(rv.Uint()), true
	case reflect.Float32, reflect.Float64:
		return rv.Float(), true
	}
	return 0, false
}

func __same(a, b interface{}) bool {
	x, ok1 := __num(a)
	y, ok2 := __num(b)
	if ok1 && ok2 {
		d := x - y
		return d < 1e-6 && d > -1e-6
	}
	if reflect.DeepEqual(a, b) {
		return true
	}
	return a != nil && b != nil && fmt.Sprintf("%#v", a) == fmt.Sprintf("%#v", b)
}

func __chk(l string, f func() interface{}, x interface{}) {
	type res struct {
		v interface{}
		p interface{}
		e bool
	}
	ch := make(chan res, 1)
	go func() {
		var r res
		defer func() {
			if e := recover(); e != nil {
				r.p, r.e = e, true
			}
			ch <- r
		}()
		r.v = f()
	}()
	select {
	case r := <-ch:
		if r.e {
			fmt.Println("@@FAIL|" + l + "|" + __show(x) + "|lanzó pánico: " + __one(r.p))
		} else if __same(r.v, x) {
			fmt.Println("@@PASS|" + l + "|" + __show(x) + "|" + __show(r.v))
		} else {
			fmt.Println("@@FAIL|" + l + "|" + __show(x) + "|" + __show(r.v))
		}
	case <-time.After(3 * time.Second):
		fmt.Println("@@FAIL|" + l + "|" + __show(x) + "|tardó demasiado (¿bucle infinito?)")
	}
}

func TestAprende(t *testing.T) {
"""


def _gen(tests):
    out = [PRELUDE]
    for h in tests["harness"]:
        if isinstance(h, str):
            out.append("\t" + h + "\n")
            m = re.match(r"^\s*(\w+(?:\s*,\s*\w+)*)\s*:=", h)
            if m:
                for n in re.split(r"\s*,\s*", m.group(1)):
                    if n != "_":
                        out.append("\t_ = " + n + "\n")
        else:
            out.append("\t__chk(%s, func() interface{} { return %s }, %s)\n" % (json.dumps(h[0], ensure_ascii=False), h[1], h[2]))
    out.append("}\n")
    return "".join(out)


def harness(d, tests):
    _prepare(d)
    with open(os.path.join(d, "aprende_test.go"), "w", encoding="utf-8") as f:
        f.write(_gen(tests))
    r = runner.run_process(["go", "test", "-vet=off", "-v", "-count=1", "-run", "TestAprende", "."], cwd=d, timeout=T_BUILD)
    need = "\nLa misión pide: " + tests["requires"] if tests.get("requires") else ""
    results = []
    for l in r["stdout"].splitlines():
        if not l.startswith("@@"):
            continue
        status, label, exp, val = (l.split("|", 3) + ["", "", ""])[:4]
        ok = status == "@@PASS"
        results.append({"label": label, "ok": ok, "detail": "" if ok else "Esperaba %s y obtuve %s" % (exp, val)})
    if not results:
        txt = _clean(r["stdout"] + "\n" + r["stderr"], d).replace("aprende_test.go", "las pruebas")
        if re.search(r"undefined|cannot use|not enough arguments|too many arguments|has no field or method|assignment mismatch|cannot call", txt):
            results.append({"label": "Tu código tiene lo que pide la misión", "ok": False, "detail": txt[:300] + need})
        else:
            results.append({"label": "Las pruebas no pudieron correr", "ok": False,
                            "detail": ("Tardó demasiado. " if r["timeout"] else "") + (txt or "sin detalles")[:300]})
    return results


runner.register("go", {
    "file": "main.go",
    "available": lambda: bool(_go()),
    "info": _info,
    "build": build,
    "run": run,
    "harness": harness,
    "hint": hint,
    "missing": "No encontré Go (go). Instálalo desde go.dev/dl y reinicia el programa.",
})
