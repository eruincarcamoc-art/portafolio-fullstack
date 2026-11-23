/* Aprende código: arranque del programa del estudiante (JavaScript/TypeScript) dentro de un Web Worker.
   index.js lo concatena entre `var __aprStdin = "...";` + inspect.js y el código del estudiante (el worker es un Blob).
   Lo que hace: console/prompt/alert/process mínimos, salida por postMessage, errores sin capturar y fin cuando ya no
   quedan temporizadores. Todo va dentro de una función para no ensuciar el ámbito global del estudiante. */
(function () {
  "use strict";
  var G = self, post = G.postMessage.bind(G);
  var realST = G.setTimeout.bind(G), realCT = G.clearTimeout.bind(G), realSI = G.setInterval.bind(G), realCI = G.clearInterval.bind(G);
  var lines = String(__aprStdin).split(/\r?\n/);
  if (lines.length && lines[lines.length - 1] === "") lines.pop();
  var sent = 0, FLOOD = 2000000, groupInd = "", done = false;

  function emit(kind, s) {
    sent += s.length;
    post({ t: kind, s: s });
    if (sent > FLOOD) { post({ t: "flood" }); for (;;) { /* el hilo principal termina este worker */ } }
  }
  function say(kind, s) {
    if (groupInd) s = s.split("\n").map(function (l) { return groupInd + l; }).join("\n");
    emit(kind, s + "\n");
  }
  function fmt() { return aprFormat([].slice.call(arguments)); }

  var counts = {}, timers = {};
  var con = {
    log: function () { say("out", fmt.apply(null, arguments)); },
    error: function () { say("err", fmt.apply(null, arguments)); },
    dir: function (o, opts) { say("out", aprInspect(o, opts)); },
    group: function () { if (arguments.length) con.log.apply(null, arguments); groupInd += "  "; },
    groupEnd: function () { groupInd = groupInd.slice(2); },
    assert: function (c) { if (!c) { var a = [].slice.call(arguments, 1); a[0] = "Assertion failed" + (a.length ? ": " + a[0] : ""); if (a.length === 1 && a[0] === "Assertion failed") a = ["Assertion failed"]; con.error.apply(null, a); } },
    count: function (l) { l = l === undefined ? "default" : String(l); counts[l] = (counts[l] || 0) + 1; con.log(l + ": " + counts[l]); },
    countReset: function (l) { counts[l === undefined ? "default" : String(l)] = 0; },
    time: function (l) { timers[l === undefined ? "default" : String(l)] = Date.now(); },
    timeEnd: function (l) { l = l === undefined ? "default" : String(l); if (l in timers) { con.log(l + ": " + (Date.now() - timers[l]) + "ms"); delete timers[l]; } },
    timeLog: function (l) { l = l === undefined ? "default" : String(l); if (l in timers) con.log(l + ": " + (Date.now() - timers[l]) + "ms"); },
    trace: function () { var a = [].slice.call(arguments); a[0] = "Trace" + (a.length ? ": " + a[0] : ""); con.error.apply(null, a); },
    clear: function () {},
    table: function (data, cols) {
      if (data === null || typeof data !== "object") return con.log(data);
      var cell = function (v) { return aprInspect(v, { depth: 1 }).replace(/\n\s*/g, " "); };
      var rows = [], keys = [], hasVal = false, idxName = "(index)", entries;
      if (data instanceof Map) { idxName = "(iteration index)"; entries = Array.from(data).map(function (kv, i) { return [i, { Key: kv[0], Values: kv[1] }]; }); }
      else if (data instanceof Set) { idxName = "(iteration index)"; entries = Array.from(data).map(function (v, i) { return [i, v]; }); hasVal = true; entries = entries.map(function (e) { return [e[0], { __v: e[1] }]; }); }
      else entries = Object.keys(data).map(function (k) { return [k, data[k]]; });
      entries.forEach(function (e) {
        var r = { idx: String(e[0]), cells: {}, val: undefined, hasV: false }, v = e[1];
        if (v !== null && typeof v === "object" && !(v instanceof Date) && !(v instanceof RegExp)) {
          if ("__v" in v && Object.keys(v).length === 1 && data instanceof Set) { r.val = cell(v.__v); r.hasV = true; hasVal = true; }
          else Object.keys(v).forEach(function (k) { if (keys.indexOf(k) === -1) keys.push(k); r.cells[k] = cell(v[k]); });
        } else { r.val = cell(v); r.hasV = true; hasVal = true; }
        rows.push(r);
      });
      if (Array.isArray(cols)) keys = cols.map(String);
      var head = [idxName].concat(keys); if (hasVal) head.push("Values");
      var body = rows.map(function (r) { var a = [r.idx]; keys.forEach(function (k) { a.push(k in r.cells ? r.cells[k] : ""); }); if (hasVal) a.push(r.hasV ? r.val : ""); return a; });
      var w = head.map(function (h, i) { return Math.max.apply(null, [Array.from(h).length].concat(body.map(function (b) { return Array.from(b[i]).length; }))) + 2; });
      var pad = function (s, n) { return " " + s + " ".repeat(n - 1 - Array.from(s).length); };
      var bar = function (l, m, r) { return l + w.map(function (n) { return "─".repeat(n); }).join(m) + r; };
      var line = function (a) { return "│" + a.map(function (s, i) { return pad(s, w[i]); }).join("│") + "│"; };
      con.log([bar("┌", "┬", "┐"), line(head), bar("├", "┼", "┤")].concat(body.map(line), [bar("└", "┴", "┘")]).join("\n"));
    }
  };
  con.info = con.debug = con.log; con.warn = con.error; con.groupCollapsed = con.group; con.dirxml = con.log;
  G.console = con;

  G.prompt = function (msg) {
    var resp = lines.length ? lines.shift() : null;
    // Muestra la pregunta y la respuesta, como si alguien la escribiera en una terminal.
    if (msg !== undefined && msg !== null) say("out", String(msg) + (resp === null ? "" : resp));
    return resp;
  };
  G.alert = function (msg) { say("out", String(msg)); };

  // Temporizadores: se cuentan para saber cuándo termina el programa (como Node, que espera a los pendientes).
  var active = {};
  G.setTimeout = function (fn, ms) {
    var args = [].slice.call(arguments, 2), id;
    id = realST(function () { delete active[id]; if (typeof fn === "function") fn.apply(G, args); }, ms);
    active[id] = 1; return id;
  };
  G.setInterval = function (fn, ms) {
    var args = [].slice.call(arguments, 2), id = realSI(function () { if (typeof fn === "function") fn.apply(G, args); }, ms);
    active[id] = 1; return id;
  };
  G.setImmediate = function (fn) { var a = [].slice.call(arguments, 1); return G.setTimeout.apply(G, [fn, 0].concat(a)); };
  G.clearTimeout = function (id) { delete active[id]; realCT(id); };
  G.clearInterval = function (id) { delete active[id]; realCI(id); };
  G.clearImmediate = G.clearTimeout;

  function exitNow(code) { post({ t: "exit", code: code | 0 }); for (;;) { /* termina el hilo principal */ } }
  G.process = {
    argv: ["node", "main.js"], env: {}, platform: "linux", version: "v22.0.0", versions: { node: "22.0.0" }, pid: 1, exitCode: 0,
    exit: function (c) { exitNow(c === undefined ? (G.process.exitCode || 0) : c); },
    stdout: { write: function (s) { emit("out", String(s)); return true; }, isTTY: false, columns: 80 },
    stderr: { write: function (s) { emit("err", String(s)); return true; }, isTTY: false },
    nextTick: function (fn) { var a = [].slice.call(arguments, 1); Promise.resolve().then(function () { fn.apply(null, a); }); },
    hrtime: function () { var t = performance.now(); return [Math.floor(t / 1000), Math.floor((t % 1000) * 1e6)]; },
    memoryUsage: function () { return { rss: 0, heapTotal: 0, heapUsed: 0, external: 0 }; },
    cwd: function () { return "/"; }, uptime: function () { return performance.now() / 1000; }, on: function () { return G.process; }
  };
  G.process.hrtime.bigint = function () { return BigInt(Math.floor(performance.now() * 1e6)); };
  G.module = { exports: {} };
  G.exports = G.module.exports;
  G.require = function (name) {
    name = String(name).replace(/^node:/, "");
    if (name === "util") return { inspect: aprInspect, format: fmt, promisify: function (f) { return function () { var a = [].slice.call(arguments), me = this; return new Promise(function (ok, no) { a.push(function (e, v) { e ? no(e) : ok(v); }); f.apply(me, a); }); }; } };
    var err = new Error("Cannot find module '" + name + "'"); err.code = "MODULE_NOT_FOUND"; throw err;
  };

  function fatal(e) {
    if (done) return;
    var o = { t: "fatal" };
    if (e !== null && typeof e === "object" && (e instanceof Error || typeof e.message === "string")) {
      o.name = String(e.name || "Error"); o.message = String(e.message); o.stack = String(e.stack || "");
    } else { o.name = ""; o.message = "Uncaught " + aprInspect(e); o.stack = ""; o.thrown = true; }
    post(o);
    for (;;) { /* el hilo principal termina este worker */ }
  }
  G.addEventListener("error", function (ev) { ev.preventDefault(); fatal(ev.error || new Error(ev.message)); });
  G.addEventListener("unhandledrejection", function (ev) { ev.preventDefault(); fatal(ev.reason); });

  G.__aprDone = function () {
    var chk = function () {
      if (Object.keys(active).length === 0) { done = true; post({ t: "done" }); }
      else realST(chk, 5);
    };
    realST(chk, 0);
  };
  post({ t: "start" });
})();
