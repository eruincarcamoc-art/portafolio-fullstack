/* Aprende código: ejecución en el dispositivo (sin servidor).
   window.LocalRun = { supports(lang), run(lang, code, stdin, setup) -> Promise<resultado>, preload(lang) }
   El resultado tiene el MISMO JSON que /api/run: { compiled, stdout, stderr, exit, timeout, flooded, ms,
   errors:[{file,line,msg,code,hint}], hint }  (si no compila: { compiled:false, errors, raw, timeout }).
   Cada ejecución corre en un Web Worker propio que se termina al pasar 10 s. Los motores se cargan solo al usarlos:
   javascript = worker Blob (js-prelude.js + inspect.js); typescript = ts-worker.js (vendor/typescript);
   python = py-worker.js (vendor/pyodide); sql = sql-worker.js (vendor/sqljs). htmlcss lo hace la vista previa. */
(function () {
  "use strict";
  var scriptSrc = (document.currentScript && document.currentScript.src) || "";
  var BASE = scriptSrc ? new URL(".", scriptSrc).href : new URL("/runners/", location.href).href;
  var LIMIT_RUN = 10000, LIMIT_COMPILE = 30000, LIMIT_LOAD = 90000, MAX_OUT = 200000, KILL_OUT = 2000000;
  var LANGS = { javascript: 1, typescript: 1, python: 1, sql: 1 };
  var WORKERS = { typescript: ["ts-worker.js", false], python: ["py-worker.js", true], sql: ["sql-worker.js", false] };

  // ---------------------------------------------------------------- Pistas en español (hints.json)
  var hintsP = null;
  function hints() {
    return hintsP || (hintsP = fetch(BASE + "hints.json").then(function (r) { return r.json(); }));
  }
  function pick(list, text, flags) {
    for (var i = 0; i < list.length; i++) if (new RegExp(list[i][0], flags || "").test(text || "")) return list[i][1];
    return null;
  }

  // ---------------------------------------------------------------- Textos de apoyo (se piden una vez)
  var textP = {};
  function text(file) {
    return textP[file] || (textP[file] = fetch(BASE + file).then(function (r) { if (!r.ok) throw new Error(file); return r.text(); }));
  }

  // ---------------------------------------------------------------- Workers calientes (python/sql/ts)
  var pool = {};
  function spawn(lang) {
    var spec = WORKERS[lang], w = new Worker(BASE + spec[0], spec[1] ? { type: "module" } : undefined);
    var entry = { w: w };
    entry.ready = new Promise(function (ok, no) {
      w.addEventListener("message", function f(e) {
        if (e.data.t === "ready") { w.removeEventListener("message", f); ok(); }
        else if (e.data.t === "initfail") { w.removeEventListener("message", f); no(new Error(e.data.message)); }
      });
      w.addEventListener("error", function (e) { no(new Error(e.message || "No se pudo cargar el motor")); });
    });
    entry.ready.catch(function () {});
    return entry;
  }
  function take(lang) {
    var e = pool[lang] || spawn(lang);
    pool[lang] = null;
    return e;
  }
  function rewarm(lang) { setTimeout(function () { if (!pool[lang]) { try { pool[lang] = spawn(lang); } catch (e) { /* sin worker */ } } }, 50); }
  function preload(lang) { if (WORKERS[lang] && !pool[lang]) { try { pool[lang] = spawn(lang); } catch (e) { /* nada */ } } }

  // ---------------------------------------------------------------- Ejecución genérica en un worker
  // Recoge la salida en streaming; resuelve con { stdout, stderr, extra, timeout, flooded }.
  function collect(w, limit, onMsg) {
    return new Promise(function (resolve) {
      var o = { stdout: "", stderr: "", tOut: false, tErr: false, size: 0, timeout: false, flooded: false, msg: null, errEvent: null };
      var finished = false, started = false;
      var timer = setTimeout(function () { o.timeout = true; end(); }, limit);
      function end() {
        if (finished) return; finished = true; clearTimeout(timer);
        try { w.terminate(); } catch (e) { /* nada */ }
        resolve(o);
      }
      function add(k, s) {
        o.size += s.length;
        var key = k === "out" ? "stdout" : "stderr", tk = k === "out" ? "tOut" : "tErr";
        if (o[key].length < MAX_OUT) { o[key] += s; if (o[key].length > MAX_OUT) { o[key] = o[key].slice(0, MAX_OUT); o[tk] = true; } } else o[tk] = true;
        if (o.size > KILL_OUT) { o.flooded = true; end(); }
      }
      w.addEventListener("message", function (e) {
        var d = e.data;
        if (d.t === "out" || d.t === "err") return add(d.t, d.s);
        if (d.t === "flood") { o.flooded = true; return end(); }
        if (d.t === "start") { started = true; return; }
        if (onMsg && onMsg(d, o)) end();
      });
      w.addEventListener("error", function (e) {
        e.preventDefault();
        o.errEvent = { message: e.message, line: e.lineno, started: started };
        end();
      });
      o.end = end;
    });
  }

  // Igual que el servidor: "\n".join(splitlines()) = sin el salto de línea final y con \n como separador.
  function norm(s) { return s.replace(/\r\n?/g, "\n").replace(/\n$/, ""); }

  function baseResult(o, exit, ms) {
    return { compiled: true, stdout: norm(o.stdout), stderr: norm(o.stderr), exit: o.timeout || o.flooded ? -9 : exit, timeout: o.timeout, flooded: o.flooded,
      truncated_stdout: o.tOut, truncated_stderr: o.tErr, ms: ms, hint: null };
  }

  // ---------------------------------------------------------------- JavaScript / TypeScript (worker Blob)
  function decodeVlq(s) {
    var B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", out = [], shift = 0, val = 0;
    for (var i = 0; i < s.length; i++) {
      var d = B64.indexOf(s[i]); val += (d & 31) << shift;
      if (d & 32) shift += 5; else { out.push(val & 1 ? -(val >> 1) : val >> 1); val = 0; shift = 0; }
    }
    return out;
  }
  // Línea del .ts que corresponde a una línea del JS emitido (mapa en línea al final del JS).
  function tsLine(js, jsLine) {
    var m = /\/\/# sourceMappingURL=data:application\/json;(?:charset=[^;]+;)?base64,([A-Za-z0-9+/=]+)/.exec(js);
    if (!m) return jsLine;
    try {
      var map = JSON.parse(atob(m[1])), lines = map.mappings.split(";"), srcLine = 0, res = jsLine;
      for (var i = 0; i < lines.length && i < jsLine; i++) {
        var segs = lines[i] ? lines[i].split(",") : [], first = true;
        for (var j = 0; j < segs.length; j++) {
          var f = decodeVlq(segs[j]); if (f.length < 4) continue;
          srcLine += f[2];
          if (i === jsLine - 1 && first) { res = srcLine + 1; first = false; }
        }
      }
      return res;
    } catch (e) { return jsLine; }
  }

  async function runJs(code, stdin, opt) {
    opt = opt || {};
    var H = await hints(), parts = await Promise.all([text("inspect.js"), text("js-prelude.js")]);
    var head = "var __aprStdin=" + JSON.stringify(stdin || "") + ";\n" + parts[0] + "\n" + parts[1] + "\n";
    var offset = head.split("\n").length - 1;
    var body = opt.wrap ? "(function(){" + code + "\n})();" : code;
    var url = URL.createObjectURL(new Blob([head + body + "\n;self.__aprDone&&self.__aprDone();"], { type: "text/javascript" }));
    var t0 = performance.now(), w = new Worker(url);
    var o = await collect(w, LIMIT_RUN, function (d, o) {
      if (d.t === "done") { o.msg = d; return true; }
      if (d.t === "exit") { o.msg = d; return true; }
      if (d.t === "fatal") { o.msg = d; return true; }
      return false;
    });
    URL.revokeObjectURL(url);
    var ms = Math.round(performance.now() - t0), src = opt.srcText || code, srcLines = src.split(/\r?\n/);
    var file = opt.file || "main.js";
    if (o.errEvent && !o.errEvent.started && !o.msg) {
      // Error de sintaxis: el worker ni arrancó.
      var line = Math.max(1, (o.errEvent.line || 1) - offset), msg = String(o.errEvent.message || "SyntaxError").replace(/^Uncaught\s+/, "");
      var codeLine = (srcLines[line - 1] || "").trim();
      return { compiled: false, errors: [{ file: file, line: line, msg: msg, code: codeLine, hint: pick(H.js_syntax, msg) }],
        raw: file + ":" + line + "\n" + codeLine + "\n\n" + msg, timeout: false };
    }
    var res = baseResult(o, 0, ms), m = o.msg;
    if (m && m.t === "exit") res.exit = m.code;
    if (m && m.t === "fatal") {
      var line2 = 0, col = 0, frame = /(?:blob:[^\s)]+|<anonymous>):(\d+):(\d+)/.exec(m.stack || "");
      if (frame) { line2 = +frame[1] - offset; col = +frame[2]; }
      if (line2 < 1) line2 = 0;
      var shown = line2 && opt.map ? tsLine(opt.map, line2) : line2;
      var head2 = shown ? file + ":" + shown + "\n" + (srcLines[shown - 1] || "").trim() + "\n\n" : "";
      var title = m.thrown ? m.message : (m.name ? m.name + ": " : "") + m.message;
      res.stderr += (res.stderr ? "\n" : "") + head2 + title + (shown ? "\n    at " + file + ":" + shown + (col ? ":" + col : "") : "");
      res.exit = 1;
    }
    if (res.exit) res.hint = pick(opt.runtimeHints ? H[opt.runtimeHints] : H.js_runtime, res.stderr);
    return res;
  }

  async function runTs(code, stdin) {
    var H = await hints(), ent = take("typescript"), t0 = performance.now();
    try {
      await Promise.race([ent.ready, new Promise(function (_, no) { setTimeout(function () { no(new Error("tiempo de carga agotado")); }, LIMIT_LOAD); })]);
    } catch (e) { try { ent.w.terminate(); } catch (x) { /* nada */ } rewarm("typescript"); return noTool("TypeScript", e); }
    ent.w.postMessage({ t: "run", code: code });
    var o = await collect(ent.w, LIMIT_COMPILE, function (d, o) { if (d.t === "result") { o.msg = d; return true; } return false; });
    rewarm("typescript");
    if (o.timeout) return { compiled: false, errors: [], raw: "", timeout: true };
    if (o.errEvent || !o.msg) return noTool("TypeScript", new Error(o.errEvent ? o.errEvent.message : "sin respuesta"));
    var r = o.msg.r;
    if (!r.ok) {
      r.errors.forEach(function (e) { e.hint = e.num ? (H.ts_codes[String(e.num)] || null) : null; delete e.num; });
      return { compiled: false, errors: r.errors, raw: String(r.raw || "").slice(0, 2000), timeout: false };
    }
    var res = await runJs(r.js, stdin, { wrap: true, file: "main.ts", srcText: code, map: r.js, runtimeHints: "ts_runtime" });
    if (res.compiled) res.ms = Math.round(performance.now() - t0);
    return res;
  }

  // ---------------------------------------------------------------- Python / SQL (workers de módulo)
  function noTool(name, e) {
    return { compiled: false, no_tool: true, message: "No pude cargar el motor de " + name + " en este dispositivo (" + ((e && e.message) || e) + ")." };
  }
  async function startWorker(lang, label) {
    var ent = take(lang);
    try {
      await Promise.race([ent.ready, new Promise(function (_, no) { setTimeout(function () { no(new Error("tiempo de carga agotado")); }, LIMIT_LOAD); })]);
    } catch (e) { try { ent.w.terminate(); } catch (x) { /* nada */ } rewarm(lang); throw Object.assign(e, { noTool: noTool(label, e) }); }
    return ent;
  }

  async function runPython(code, stdin) {
    var H = await hints(), ent;
    try { ent = await startWorker("python", "Python"); } catch (e) { return e.noTool; }
    var t0 = performance.now();
    ent.w.postMessage({ t: "run", code: code, stdin: stdin || "" });
    var o = await collect(ent.w, LIMIT_RUN, function (d, o) { if (d.t === "done" || d.t === "syntax") { o.msg = d; return true; } return false; });
    rewarm("python");
    var ms = Math.round(performance.now() - t0);
    if (o.msg && o.msg.t === "syntax") {
      var j = o.msg.info, msg = j.type + ": " + j.msg;
      return { compiled: false, errors: [{ file: "main.py", line: j.line, msg: msg, code: j.code, hint: pick(H.py_syntax, msg) }], raw: "", timeout: false };
    }
    if (o.errEvent && !o.msg) return noTool("Python", new Error(o.errEvent.message));
    var res = baseResult(o, o.msg ? o.msg.exit : 1, ms);
    res.stderr = res.stderr.replace(/\n+$/, "") ; if (res.stderr) res.stderr = res.stderr.trim();
    if (res.exit) res.hint = pick(H.py_runtime, res.stderr);
    return res;
  }

  async function runSql(code, stdin, setup) {
    var H = await hints(), ent;
    try { ent = await startWorker("sql", "SQL"); } catch (e) { return e.noTool; }
    var t0 = performance.now();
    ent.w.postMessage({ t: "run", code: code, setup: setup || "" });
    var o = await collect(ent.w, LIMIT_RUN, function (d, o) { if (d.t === "result") { o.msg = d; return true; } return false; });
    rewarm("sql");
    if (o.timeout) return { compiled: true, stdout: "", stderr: "", exit: -9, timeout: true, flooded: false, ms: Math.round(performance.now() - t0), hint: null };
    if (o.errEvent || !o.msg) return noTool("SQL", new Error(o.errEvent ? o.errEvent.message : "sin respuesta"));
    var r = o.msg.r;
    if (r.setupError) return { compiled: true, stdout: "", stderr: r.setupError + "\n", exit: 1, timeout: false, flooded: false, ms: Math.round(performance.now() - t0), hint: null };
    if (r.error) {
      r.error.hint = pick(H.sql, r.error.msg, "i");
      return { compiled: false, errors: [r.error], raw: "", timeout: false };
    }
    var out = norm(r.out.length > MAX_OUT ? r.out.slice(0, MAX_OUT) : r.out);
    return { compiled: true, stdout: out, stderr: "", exit: 0, timeout: false, flooded: false, truncated_stdout: r.out.length > MAX_OUT,
      truncated_stderr: false, ms: Math.round(performance.now() - t0), hint: null };
  }

  // ---------------------------------------------------------------- API pública
  window.LocalRun = {
    supports: function (lang) { return !!LANGS[lang] && typeof Worker !== "undefined" && (lang === "javascript" || typeof WebAssembly !== "undefined" || lang === "typescript"); },
    preload: preload,
    run: async function (lang, code, stdin, setup) {
      code = String(code == null ? "" : code);
      try {
        if (lang === "javascript") return await runJs(code, stdin);
        if (lang === "typescript") return await runTs(code, stdin);
        if (lang === "python") return await runPython(code, stdin);
        if (lang === "sql") return await runSql(code, stdin, setup);
      } catch (e) {
        return { compiled: false, no_tool: true, message: "No pude ejecutar el código en este dispositivo: " + ((e && e.message) || e) };
      }
      return { compiled: false, no_tool: true, message: "Este lenguaje no se ejecuta en el dispositivo." };
    }
  };
})();
