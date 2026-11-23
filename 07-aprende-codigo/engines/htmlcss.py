# -*- coding: utf-8 -*-
"""Motor de HTML y CSS (Python estándar). Un solo archivo index.html con su CSS en <style>.
build: revisa la estructura con html.parser. run: resumen de la página. harness: mini DOM + selectores + lector de CSS."""
import os
import re
from html.parser import HTMLParser

import runner

FILE = "index.html"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
# Etiquetas cuyo cierre HTML permite omitir: no se marcan como error si no se cierran.
OPTIONAL = {"p", "li", "dt", "dd", "tr", "td", "th", "thead", "tbody", "tfoot", "option", "optgroup", "colgroup", "html", "body", "head"}


# ---------------------------------------------------------------- Revisión (build)
class _Checker(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=True)
        self.lines = src.splitlines()
        self.stack = []       # (etiqueta, línea)
        self.errors = []
        self.doctype = False
        self.closed_html = False
        self.style_blocks = []   # (línea, texto)
        self._in_style = None

    def err(self, line, msg, hint):
        code = self.lines[line - 1].strip() if 0 < line <= len(self.lines) else ""
        self.errors.append({"file": FILE, "line": line, "msg": msg, "code": code, "hint": hint})

    def handle_decl(self, decl):
        if decl.lower().startswith("doctype"):
            self.doctype = True

    def handle_starttag(self, tag, attrs):
        ln = self.getpos()[0]
        if self.closed_html:
            self.err(ln, "Hay contenido después de </html>", "Todo el documento debe ir antes de `</html>`. Borra lo que sobra o muévelo dentro de `<body>`.")
            self.closed_html = False
        if tag in VOID:
            return
        if tag in ("li", "p", "td", "th", "tr", "option", "dt", "dd"):   # un hermano cierra al anterior
            if self.stack and self.stack[-1][0] == tag:
                self.stack.pop()
        self.stack.append((tag, ln))
        if tag == "style":
            self._in_style = [ln, ""]

    def handle_startendtag(self, tag, attrs):
        if tag not in VOID:
            self.handle_starttag(tag, attrs)

    def handle_data(self, data):
        if self._in_style is not None:
            self._in_style[1] += data
        elif self.closed_html and data.strip():
            self.err(self.getpos()[0], "Hay texto después de </html>", "Todo el contenido debe ir antes de `</html>`. ¿Sobra alguna llave o texto al final?")
            self.closed_html = False

    def handle_endtag(self, tag):
        ln = self.getpos()[0]
        if tag == "style" and self._in_style is not None:
            self.style_blocks.append(tuple(self._in_style))
            self._in_style = None
        if tag in VOID:
            self.err(ln, "`</%s>` no existe" % tag, "`<%s>` es una etiqueta vacía: no lleva cierre." % tag)
            return
        names = [t for t, _ in self.stack]
        if tag not in names:
            self.err(ln, "Cierre sobrante `</%s>`" % tag, "Esa etiqueta nunca se abrió (o ya la cerraste). Revisa si sobra o si falta el `<%s>` de apertura." % tag)
            return
        while self.stack and self.stack[-1][0] != tag:
            t, l0 = self.stack.pop()
            if t not in OPTIONAL:
                self.err(l0, "`<%s>` abierta en la línea %d no se cerró antes de `</%s>`" % (t, l0, tag),
                         "Cierra `</%s>` antes de cerrar `</%s>`: las etiquetas se cierran en orden inverso, como cajas una dentro de otra." % (t, tag))
        if self.stack:
            self.stack.pop()
        if tag == "html":
            self.closed_html = True

    def finish(self):
        self.close()
        for t, l0 in self.stack:
            if t not in OPTIONAL:
                self.err(l0, "`<%s>` abierta en la línea %d nunca se cierra" % (t, l0), "Falta escribir `</%s>` para cerrarla." % t)
        for ln, css in self.style_blocks:
            css = re.sub(r"/\*[\s\S]*?\*/", "", css)
            if css.count("{") != css.count("}"):
                self.err(ln, "Las llaves `{ }` del CSS no coinciden (%d abren, %d cierran)" % (css.count("{"), css.count("}")),
                         "Cada regla CSS se abre con `{` y se cierra con `}`. Revisa que no falte ninguna.")
        if not self.doctype:
            self.err(1, "Falta `<!DOCTYPE html>`", "La primera línea del documento debe ser `<!DOCTYPE html>`: le dice al navegador que uses HTML5.")
        self.errors.sort(key=lambda e: e["line"])
        return self.errors


def build(d):
    with open(os.path.join(d, FILE), encoding="utf-8") as f:
        src = f.read()
    c = _Checker(src)
    try:
        c.feed(src)
        errs = c.finish()
    except Exception as e:
        errs = [{"file": FILE, "line": 1, "msg": "No pude leer el HTML: %s" % e, "code": "", "hint": "Revisa las etiquetas y comillas."}]
    raw = "\n".join("%s:%d: %s" % (e["file"], e["line"], e["msg"]) for e in errs)
    return {"ok": not errs, "errors": errs, "raw": raw, "timeout": False}


# ---------------------------------------------------------------- DOM mínimo
class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent = tag, attrs, parent
        self.children, self.texts = [], []

    def text(self):
        parts = list(self.texts)
        for c in self.children:
            parts.append(c.text())
        return re.sub(r"\s+", " ", " ".join(parts)).strip()

    def walk(self):
        yield self
        for c in self.children:
            yield from c.walk()


class _Dom(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None)
        self.cur = self.root
        self.styles = []

    def handle_starttag(self, tag, attrs):
        n = Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        if self.cur.tag == "style":
            self.styles.append(data)
        elif self.cur.tag != "script":
            self.cur.texts.append(data)


def parse_dom(src):
    p = _Dom()
    p.feed(src)
    p.close()
    return p.root, p.styles


# ---------------------------------------------------------------- Selectores
_TOK = re.compile(r"\*|[A-Za-z][\w-]*|\.[\w-]+|#[\w-]+|\[[^\]]+\]")


def _compound(s):
    """'a.b#c[x=y]' -> lista de condiciones, o None si usa algo no soportado (pseudo-clases...)."""
    conds, pos = [], 0
    while pos < len(s):
        m = _TOK.match(s, pos)
        if not m:
            return None
        t = m.group(0)
        pos = m.end()
        if t == "*":
            continue
        if t[0] == ".":
            conds.append(("class", t[1:]))
        elif t[0] == "#":
            conds.append(("id", t[1:]))
        elif t[0] == "[":
            body = t[1:-1].strip()
            if "=" in body:
                k, v = body.split("=", 1)
                conds.append(("attr", k.strip(), v.strip().strip("\"'")))
            else:
                conds.append(("attr", body, None))
        else:
            conds.append(("tag", t.lower()))
    return conds


def parse_selector(sel):
    """Devuelve [(combinador, [condiciones])...] de izquierda a derecha, o None si no se soporta."""
    sel = re.sub(r"\s*>\s*", " > ", sel.strip())
    comb, out = " ", []
    for p in sel.split():
        if p == ">":
            comb = ">"
            continue
        c = _compound(p)
        if c is None:
            return None
        out.append((comb, c))
        comb = " "
    return out or None


def _match_compound(n, conds):
    for c in conds:
        if c[0] == "tag" and n.tag != c[1]:
            return False
        if c[0] == "class" and c[1] not in n.attrs.get("class", "").split():
            return False
        if c[0] == "id" and n.attrs.get("id") != c[1]:
            return False
        if c[0] == "attr":
            if c[1] not in n.attrs or (c[2] is not None and n.attrs[c[1]] != c[2]):
                return False
    return True


def _match(n, chain, i):
    comb, conds = chain[i]
    if not _match_compound(n, conds):
        return False
    if i == 0:
        return True
    p = n.parent
    if comb == ">":
        return p is not None and p.tag != "#root" and _match(p, chain, i - 1)
    while p is not None and p.tag != "#root":
        if _match(p, chain, i - 1):
            return True
        p = p.parent
    return False


def matches(n, chain):
    return chain is not None and _match(n, chain, len(chain) - 1)


def select(root, sel):
    chain = parse_selector(sel)
    if chain is None:
        return []
    return [n for n in root.walk() if n.tag != "#root" and matches(n, chain)]


def specificity(chain):
    a = b = c = 0
    for _, conds in chain:
        for x in conds:
            if x[0] == "id":
                a += 1
            elif x[0] in ("class", "attr"):
                b += 1
            else:
                c += 1
    return (a, b, c)


# ---------------------------------------------------------------- Lector de CSS
def norm_val(v):
    v = re.sub(r"\s+", " ", str(v)).strip().lower().rstrip(";").strip()
    v = re.sub(r"\s*,\s*", ",", v)
    v = re.sub(r"(?<![\w.])0+\.(\d)", r".\1", v)   # 0.3s == .3s
    return v


def norm_media(c):
    return re.sub(r"[\s()]", "", c.lower())


def _props(text):
    out = {}
    for decl in text.split(";"):
        if ":" in decl:
            k, v = decl.split(":", 1)
            k = k.strip()
            if k:
                out[k if k.startswith("--") else k.lower()] = norm_val(v)
    return out


def parse_css(css, media=None, rules=None, atrules=None):
    """Devuelve (reglas, atrules). Regla: {sel, props, media, order}. atrules: lista de (@nombre, resto)."""
    rules = [] if rules is None else rules
    atrules = [] if atrules is None else atrules
    css = re.sub(r"/\*[\s\S]*?\*/", "", css)
    i = 0
    while True:
        j = css.find("{", i)
        if j < 0:
            break
        prelude, depth, k = css[i:j].strip(), 1, j + 1
        while k < len(css) and depth:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        body = css[j + 1:k - 1]
        i = k
        if prelude.startswith("@media"):
            parse_css(body, norm_media(prelude[6:]), rules, atrules)
        elif prelude.startswith("@"):
            parts = prelude.split(None, 1)
            atrules.append((parts[0].lower(), parts[1].strip() if len(parts) > 1 else ""))
        else:
            props = _props(body)
            for s in prelude.split(","):
                s = re.sub(r"\s+", " ", s.strip())
                if s:
                    rules.append({"sel": s, "props": props, "media": media, "order": len(rules)})
    return rules, atrules


def _value(root, rules, sel, prop, media=None):
    """Valor de `prop` para el primer elemento que coincide con `sel` (cascada simple) o, si el selector usa
    pseudo-clases (:hover, :root...), para las reglas escritas exactamente con ese selector.
    Con `media`, solo cuentan las reglas de ese @media."""
    sel_n = re.sub(r"\s*>\s*", " > ", re.sub(r"\s+", " ", sel.strip()))
    if media is None:
        pool = [r for r in rules if r["media"] is None]
    else:
        pool = [r for r in rules if r["media"] and media in r["media"]]
    cands = []
    chain = parse_selector(sel_n)
    if chain is None:
        for r in pool:
            if re.sub(r"\s*>\s*", " > ", r["sel"]) == sel_n and prop in r["props"]:
                cands.append(((0, 0, 0), r["order"], r["props"][prop]))
    else:
        els = select(root, sel_n)
        if not els:
            return None
        el = els[0]
        for r in pool:
            ch = parse_selector(r["sel"])
            if ch and matches(el, ch) and prop in r["props"]:
                cands.append((specificity(ch), r["order"], r["props"][prop]))
        if media is None and "style" in el.attrs:
            st = _props(el.attrs["style"])
            if prop in st:
                cands.append(((9, 0, 0), 10 ** 9, st[prop]))
    if not cands:
        return None
    return max(cands, key=lambda c: (c[0], c[1]))[2]


# ---------------------------------------------------------------- Resumen (run)
def _analyze(src):
    root, styles = parse_dom(src)
    els = [n for n in root.walk() if n.tag != "#root"]

    def by(t):
        return [n for n in els if n.tag == t]
    title = by("title")[0].text() if by("title") else ""
    heads = {t: len(by(t)) for t in ("h1", "h2", "h3", "h4", "h5", "h6") if by(t)}
    html = by("html")[0] if by("html") else None
    warns = []
    if not html or not html.attrs.get("lang"):
        warns.append("Falta el atributo lang en <html> (por ejemplo lang=\"es\"): los lectores de pantalla lo necesitan.")
    if not title:
        warns.append("Falta <title> (o está vacío): es el nombre de la pestaña y lo que ve Google.")
    for im in by("img"):
        if "alt" not in im.attrs:
            warns.append("Imagen sin alt: <img src=\"%s\">. Describe la imagen para quien no puede verla." % im.attrs.get("src", ""))
    if len(by("h1")) != 1 and els:
        warns.append("Lo normal es un solo <h1> por página (hay %d)." % len(by("h1")))
    if not any(m.attrs.get("charset") for m in by("meta")):
        warns.append("Falta <meta charset=\"UTF-8\">: sin él las tildes pueden verse mal.")
    for a in by("a"):
        if not a.text() and not a.attrs.get("aria-label"):
            warns.append("Enlace sin texto: <a href=\"%s\">. Usa un texto que diga a dónde lleva." % a.attrs.get("href", ""))
    ids = {n.attrs.get("id") for n in els}
    for lb in by("label"):
        if lb.attrs.get("for") and lb.attrs["for"] not in ids:
            warns.append("El label for=\"%s\" no coincide con ningún id." % lb.attrs["for"])
    return title, heads, len(by("a")), len(by("img")), warns, "\n".join(styles)


def run(d, stdin=""):
    with open(os.path.join(d, FILE), encoding="utf-8") as f:
        src = f.read()
    title, heads, na, ni, warns, css = _analyze(src)
    rules, _ = parse_css(css)
    det = " (" + ", ".join("%s: %d" % kv for kv in heads.items()) + ")" if heads else ""
    lines = ["Título: " + (title or "(sin título)"),
             "Encabezados: %d%s" % (sum(heads.values()), det),
             "Enlaces: %d" % na, "Imágenes: %d" % ni, "Reglas CSS: %d" % len(rules),
             "Avisos de accesibilidad: " + ("ninguno, ¡bien!" if not warns else str(len(warns)))]
    lines += ["  - " + w for w in warns]
    return {"stdout": "\n".join(lines) + "\n", "stderr": "", "exit": 0, "timeout": False, "flooded": False, "ms": 0}


# ---------------------------------------------------------------- Pruebas (harness)
def _check(root, rules, atrules, h):
    kind, args, exp = h[1], list(h[2:-1]), h[-1]
    if kind == "count":
        got = len(select(root, args[0]))
        if isinstance(exp, str) and exp.startswith(">="):
            return got >= int(exp[2:]), exp, got
        return got == int(exp), exp, got
    if kind == "text":
        els = select(root, args[0])
        got = els[0].text() if els else None
    elif kind == "attr":
        els = select(root, args[0])
        got = els[0].attrs.get(args[1]) if els else None
    elif kind == "css":
        got = _value(root, rules, args[0], args[1])
    elif kind == "media":
        got = _value(root, rules, args[1], args[2], norm_media(args[0]))
    elif kind == "keyframes":
        got = str(any(a[0].endswith("keyframes") and a[1] == args[0] for a in atrules)).lower()
    elif kind == "labels":
        ids = {n.attrs.get("id") for n in root.walk()}
        lbs = select(root, "label[for]")
        got = str(bool(lbs) and all(x.attrs["for"] in ids for x in lbs)).lower()
    else:
        return False, exp, "prueba desconocida"
    if got is None:
        return False, exp, "no encontrado"
    exp_s = str(exp)
    if kind in ("css", "media"):
        g = norm_val(got)
    else:
        g = re.sub(r"\s+", " ", got).strip()
    if exp_s == "*":
        return True, exp, got
    if exp_s.startswith("re:"):
        return re.search(exp_s[3:], g, re.I) is not None, exp, got
    if exp_s.startswith("~"):
        return exp_s[1:].lower() in g.lower(), exp, got
    e = norm_val(exp_s) if kind in ("css", "media") else exp_s
    return g.lower() == e.lower(), exp, got


def harness(d, tests):
    need = ("\nLa misión pide: " + tests["requires"]) if tests.get("requires") else ""
    with open(os.path.join(d, FILE), encoding="utf-8") as f:
        src = f.read()
    try:
        root, styles = parse_dom(src)
        rules, atrules = parse_css("\n".join(styles))
    except Exception as e:
        return [{"label": "Tu página se puede leer", "ok": False, "detail": "lanzó %s%s" % (e, need)}]
    results = []
    for h in tests["harness"]:
        try:
            ok, exp, got = _check(root, rules, atrules, h)
            detail = "" if ok else "Esperaba %s y obtuve %s" % (exp, got) + (need if got in (0, "no encontrado") else "")
        except Exception as e:
            ok, detail = False, "lanzó %s: %s" % (type(e).__name__, e)
        results.append({"label": h[0], "ok": ok, "detail": detail})
    return results


def hint(stderr):
    return None


runner.register("htmlcss", {
    "file": FILE,
    "available": lambda: True,
    "info": lambda: {"ok": True, "version": None},
    "build": build,
    "run": run,
    "harness": harness,
    "hint": hint,
    "missing": "El navegador integrado no está disponible.",
})
