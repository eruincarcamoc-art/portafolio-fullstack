/* Aprende código: worker de Python (Pyodide, CPython en WebAssembly; archivos en vendor/pyodide/).
   Mismas revisiones que engines/python.py: compile() para errores de sintaxis y runpy con tracebacks limpios.
   Es un worker de tipo módulo (import). */
import { loadPyodide } from "../vendor/pyodide/pyodide.js";

const HELPERS = String.raw`
import json, sys, traceback, runpy
def __apr_check():
    src = open("main.py", encoding="utf-8").read()
    try:
        compile(src, "main.py", "exec")
    except SyntaxError as e:
        return json.dumps({"type": type(e).__name__, "msg": e.msg, "line": e.lineno or 1, "code": (e.text or "").strip()})
    except Exception as e:
        return json.dumps({"type": type(e).__name__, "msg": str(e), "line": 1, "code": ""})
    return ""
def __apr_run():
    try:
        runpy.run_path("main.py", run_name="__main__")
    except SystemExit as e:
        sys.stdout.flush()
        c = e.code
        if c is None or c == 0:
            return 0
        if not isinstance(c, int):
            print(c, file=sys.stderr)
            c = 1
        return c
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
        return 1
    finally:
        sys.stdout.flush()
        sys.stderr.flush()
    return 0
`;

let py = null, lines = [];
const ready = (async () => {
  py = await loadPyodide({ indexURL: new URL("../vendor/pyodide/", import.meta.url).href });
  py.runPython(HELPERS);
  const dec = (kind) => { const d = new TextDecoder(); return { write(buf) { const s = d.decode(buf, { stream: true }); if (s) postMessage({ t: kind, s }); return buf.length; } }; };
  py.setStdout(dec("out"));
  py.setStderr(dec("err"));
  py.setStdin({ stdin: () => (lines.length ? lines.shift() : undefined) });
  postMessage({ t: "ready" });
})().catch((e) => postMessage({ t: "initfail", message: String((e && e.message) || e) }));

self.onmessage = async (e) => {
  if (e.data.t !== "run") return;
  await ready;
  if (!py) return;
  const stdin = e.data.stdin || "";
  lines = stdin.split(/\r?\n/);
  if (lines.length && lines[lines.length - 1] === "") lines.pop();
  py.FS.writeFile("main.py", e.data.code);
  try {
    const chk = py.runPython("__apr_check()");
    if (chk) { postMessage({ t: "syntax", info: JSON.parse(chk) }); return; }
    const code = py.runPython("__apr_run()");
    postMessage({ t: "done", exit: code });
  } catch (err) {
    postMessage({ t: "err", s: String((err && err.message) || err) + "\n" });
    postMessage({ t: "done", exit: 1 });
  }
};
