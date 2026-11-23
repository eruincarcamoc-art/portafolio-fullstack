# -*- coding: utf-8 -*-
"""Motor de Ruby: `ruby -c` para la sintaxis, `ruby main.rb` para ejecutar y un harness que evalúa expresiones Ruby."""
import json
import os
import re
import shutil
import subprocess

import runner

SYNTAX_HINTS = [
    (r"expected an `end`|expected a matching `end`",
     "Falta un `end` para cerrar un `def`, `if`, `class`, `do`, `while`... Cuenta que cada apertura tenga su `end`."),
    (r"unexpected 'end'|unexpected `end`", "Sobra un `end` (o falta abrir un `def`, `if`, `do`... antes)."),
    (r"unterminated string", "Falta cerrar unas comillas: cada `\"` o `'` abierta necesita su pareja."),
    (r"expected a matching `\)`|unexpected '\)'|unexpected `\)`", "Los paréntesis no coinciden: falta cerrar un `(` o sobra un `)`."),
    (r"expected a matching `\]`|unexpected '\]'|unexpected `\]`", "Los corchetes no coinciden: falta cerrar un `[` o sobra un `]`."),
    (r"expected a matching `\}`|unexpected '\}'|unexpected `\}`", "Las llaves no coinciden: falta cerrar un `{` o sobra un `}`."),
    (r"expected a `then`|expected .*`then`", "Después de la condición de `if`/`when` va un salto de línea o la palabra `then`."),
    (r"expected a `do`", "Falta el `do` del bloque (o un salto de línea) después del `while`/`until`/`for`."),
    (r"unexpected '=>'|unexpected `=>`", "Un `=>` está fuera de lugar: solo va dentro de un hash `{ \"clave\" => valor }` o en `rescue X => e`."),
    (r"unexpected '='|unexpected `=`", "Hay un `=` donde Ruby no lo esperaba. Para comparar usa `==`."),
    (r"unexpected local variable or method|unexpected string literal|unexpected integer|unexpected constant",
     "Hay dos valores seguidos sin nada en medio: ¿falta una coma, un operador o cerrar la línea anterior?"),
    (r"class or module name must be a constant|class/module name must be CONSTANT",
     "Los nombres de clase y módulo empiezan con mayúscula: `class Perro`."),
    (r"unexpected 'else'|unexpected `else`|unexpected 'elsif'|unexpected `elsif`|unexpected 'when'|unexpected `when`",
     "Un `else`, `elsif` o `when` está fuera de lugar: revisa que su `if`/`case` esté bien abierto y que no sobre un `end`."),
    (r"unexpected '\|'|unexpected `\|`", "Los parámetros de un bloque van entre barras así: `do |x| ... end`."),
    (r"invalid character|Invalid char", "Hay un carácter extraño (¿comillas tipográficas “ ” copiadas de un documento?)."),
    (r"unexpected end-of-input", "Falta cerrar algo (`end`, `}` o `)`) antes del final del archivo."),
    (r"syntax error|unexpected", "Hay algo fuera de lugar: revisa `end`, paréntesis, comillas y comas en esta línea y la anterior."),
]
RUNTIME_HINTS = [
    (r"undefined method .* for nil",
     "Llamaste un método sobre `nil` (nada): la variable no tiene lo que crees (¿índice fuera de rango, clave inexistente, `gets` sin datos?)."),
    (r"NoMethodError", "Ruby no conoce ese método para ese tipo de objeto. Revisa el nombre (mayúsculas, plural, `_`) y qué clase de valor tienes."),
    (r"undefined local variable or method", "Ruby no conoce ese nombre: revisa que esté escrito igual y asignado antes de usarlo."),
    (r"uninitialized constant", "Ruby no conoce esa constante o clase: revisa mayúsculas y que esté definida (o haz `require` si es una librería)."),
    (r"NameError", "Ruby no conoce ese nombre: revisa mayúsculas y que esté definido antes de usarlo."),
    (r"wrong number of arguments", "Llamaste un método con más o menos argumentos de los que declara."),
    (r"no implicit conversion|can't be coerced",
     "Mezclaste tipos: no puedes sumar un texto con un número. Convierte con `.to_s`, `.to_i` o `.to_f`, o usa interpolación `\"#{x}\"`."),
    (r"TypeError", "Ruby esperaba otro tipo de dato en esa operación (¿texto contra número, o `nil`?)."),
    (r"ArgumentError", "Un método recibió un argumento que no esperaba (cantidad o valor inválido)."),
    (r"ZeroDivisionError", "Dividiste un entero entre cero. Comprueba el divisor antes de dividir."),
    (r"KeyError", "Pediste con `fetch` una clave que el hash no tiene."),
    (r"FrozenError", "Intentaste modificar algo congelado (`freeze`)."),
    (r"stack level too deep|SystemStackError", "Recursión sin fin: falta el caso base o no se acerca a él."),
    (r"JSON::ParserError", "`JSON.parse` recibió un texto que no es JSON válido (claves y textos van con comillas dobles)."),
    (r"cannot load such file", "`require` no encontró esa librería: revisa el nombre (por ejemplo `require \"json\"`)."),
    (r"private method|protected method", "Llamaste un método privado o protegido desde fuera de la clase."),
    (r"IndexError", "Pediste una posición que no existe en la lista."),
    (r"NotImplementedError", "Falta implementar ese método en la clase hija."),
]

HARNESS = r'''require "stringio"
require "timeout"
$__out = $stdout
$__say = lambda { |s| $__out.write(s.to_s + "\n"); $__out.flush }
$__one = lambda { |e| "#{e.class}: #{e.message}".gsub(/[\r\n|]+/, " ") }
$__show = lambda { |v| v.nil? ? "nil" : v.inspect.gsub(/[\r\n|]+/, " ") }
$__same = lambda { |a, b|
  if a.is_a?(Numeric) && b.is_a?(Numeric)
    (a - b).abs < 1e-6
  elsif a.is_a?(Array) && b.is_a?(Array)
    a.size == b.size && a.zip(b).all? { |x, y| $__same.call(x, y) }
  elsif a.is_a?(Hash) && b.is_a?(Hash)
    a.size == b.size && b.all? { |k, v| a.key?(k) && $__same.call(a[k], v) }
  else
    a == b
  end
}
$__T = [
/*ITEMS*/
]
$stdin = StringIO.new("")
$stdout = StringIO.new
begin
  Timeout.timeout(4) { eval(File.read("main.rb", encoding: "UTF-8"), TOPLEVEL_BINDING, "main.rb") }
rescue Exception => e
  $__say.call("@@LOAD|" + $__one.call(e))
end
$__T.each do |t|
  $stdin = StringIO.new("")
  $stdout = StringIO.new
  if t[0] == :s
    begin
      Timeout.timeout(4) { eval(t[1], TOPLEVEL_BINDING, "pruebas") }
    rescue Exception => e
      $__say.call("@@SETUP|" + $__one.call(e))
    end
    next
  end
  label, expr, exp = t[1], t[2], t[3]
  begin
    x = eval(exp, TOPLEVEL_BINDING, "esperado")
    got = Timeout.timeout(4) { eval(expr, TOPLEVEL_BINDING, "pruebas") }
    $__say.call("@@" + ($__same.call(got, x) ? "PASS" : "FAIL") + "|" + label + "|" + $__show.call(x) + "|" + $__show.call(got))
  rescue Exception => e
    $__say.call("@@FAIL|" + label + "|" + exp.gsub(/[\r\n|]+/, " ") + "|lanzó " + $__one.call(e))
  end
end
$stdout = $__out
exit!(0)
'''


def _ruby():
    return shutil.which("ruby")


def info():
    r = _ruby()
    version = None
    if r:
        try:
            out = subprocess.run([r, "--version"], capture_output=True, text=True, timeout=20).stdout
            m = re.search(r"ruby (\d+\.\d+(?:\.\d+)?)", out)
            version = m.group(1) if m else None
        except Exception:
            pass
    return {"ok": bool(r), "version": version}


def _clean(text, d):
    out = []
    for l in text.replace(d + os.sep, "").replace(d, "").splitlines():
        l = re.sub(r"^\S*ruby(\.exe)?: ", "", l)
        l = re.sub(r"[A-Za-z]:[\\/][^ :]*[\\/]", "", l)
        if "_aprende_" in l and "main.rb" not in l:
            continue
        out.append(l)
    return "\n".join(out).strip()


def hint(stderr):
    for pat, h in RUNTIME_HINTS:
        if re.search(pat, stderr or ""):
            return h
    return None


def _parse_syntax(stderr):
    m = re.search(r"main\.rb:(\d+):\s*(.*)", stderr)
    if not m:
        return []
    line_no = int(m.group(1))
    code, msgs = "", []
    for l in stderr.splitlines():
        mm = re.match(r"^[> ]\s*(\d+) \| ?(.*)$", l)
        if mm:
            if int(mm.group(1)) == line_no and not code:
                code = mm.group(2).strip()
            continue
        mm = re.match(r"^\s*\|\s*\^~*\s*(.+)$", l)
        if mm:
            msgs.append(mm.group(1).strip())
    if not msgs:
        msgs = [re.sub(r"\s*\(SyntaxError\)", "", m.group(2)).strip()]
    allmsg = " ; ".join(msgs)
    pat, h = next(((p, h) for p, h in SYNTAX_HINTS if re.search(p, allmsg)), (None, None))
    msgs.sort(key=lambda m: 0 if pat and re.search(pat, m) else 1)
    msg = msgs[0] + (" (y %d aviso(s) más)" % (len(msgs) - 1) if len(msgs) > 1 else "")
    return [{"file": "main.rb", "line": line_no, "msg": msg, "code": code, "hint": h}]


def build(d):
    try:
        r = runner.run_process([_ruby(), "-c", "main.rb"], cwd=d, stdin="", timeout=20)
    except OSError as e:
        return {"ok": False, "msg": str(e)}
    errs = [] if r["exit"] == 0 else _parse_syntax(_clean(r["stderr"], d))
    return {"ok": r["exit"] == 0, "errors": errs, "raw": _clean(r["stderr"], d)[:2000], "timeout": r["timeout"]}


def run(d, stdin=""):
    r = runner.run_process([_ruby(), "-E", "UTF-8:UTF-8", "main.rb"], cwd=d, stdin=stdin)
    r["stderr"] = _clean(r["stderr"], d)
    return r


def _q(x):
    """Texto Ruby literal: JSON con `#` escapado para que no se interpole."""
    return json.dumps(x, ensure_ascii=False).replace("#", "\\#")


def harness(d, tests):
    """tests['harness']: lista de (etiqueta, expresión Ruby, valor esperado en Ruby) o textos = instrucción de preparación
    (guarda objetos en globales `$__x`). Se evalúan tras cargar main.rb con la entrada vacía; gets devuelve nil."""
    items = []
    for h in tests["harness"]:
        if isinstance(h, str):
            items.append("[:s, %s]" % _q(h))
        else:
            items.append("[:t, %s, %s, %s]" % tuple(_q(x) for x in h))
    with open(os.path.join(d, "_aprende_test.rb"), "w", encoding="utf-8") as f:
        f.write(HARNESS.replace("/*ITEMS*/", ",\n".join(items)))
    r = runner.run_process([_ruby(), "-E", "UTF-8:UTF-8", "_aprende_test.rb"], cwd=d, stdin="")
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
            if re.search(r"NameError|NoMethodError|uninitialized constant|wrong number of arguments", val):
                detail += need
        results.append({"label": label, "ok": ok, "detail": detail})
    if not results:
        results.append({"label": "Las pruebas no pudieron correr", "ok": False,
                        "detail": ("Tardó demasiado. " if r["timeout"] else "") + (_clean(r["stderr"], d) or "sin detalles")[:300]})
    return results


runner.register("ruby", {
    "file": "main.rb",
    "comments": r"#[^\n]*|^=begin[\s\S]*?^=end",
    "available": lambda: bool(_ruby()),
    "info": info,
    "build": build,
    "run": run,
    "harness": harness,
    "hint": hint,
    "missing": "No encontré Ruby (ruby). Instálalo desde ruby-lang.org (en Windows, RubyInstaller) y reinicia el programa.",
})
