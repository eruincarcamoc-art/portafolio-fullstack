/* Aprende código: worker de SQL (sql.js = SQLite en WebAssembly, vendor/sqljs/). Reproduce engines/sql.py:
   BD en memoria, foreign_keys = ON, `setup` oculto de la lección y luego las sentencias del estudiante una a una.
   Devuelve las tablas de texto (encabezados, alineación, "(N filas)", "N fila(s) afectada(s)") o el primer error. */
"use strict";
var BASE = new URL("../vendor/sqljs/", self.location.href).href;
importScripts(BASE + "sql-wasm.js");
var SQL = null;
var ready = self.initSqlJs({ locateFile: function (f) { return BASE + f; } }).then(function (s) { SQL = s; postMessage({ t: "ready" }); },
  function (e) { postMessage({ t: "initfail", message: String(e && e.message || e) }); });

var LEAD = /^(?:\s|--[^\n]*|\/\*[\s\S]*?\*\/)*/;
function len(s) { return Array.from(s).length; }
function count(s, ch) { var n = 0, i = -1; while ((i = s.indexOf(ch, i + 1)) !== -1) n++; return n; }

function floatRepr(v) {
  if (v === Infinity) return "inf";
  if (v === -Infinity) return "-inf";
  v = Number(v.toFixed(6));
  var a = Math.abs(v);
  if (a !== 0 && (a < 1e-4 || a >= 1e16)) {
    var m = v.toExponential().match(/^(-?[\d.]+)e([+-])(\d+)$/);
    return m[1] + "e" + m[2] + (m[3].length < 2 ? "0" : "") + m[3];
  }
  var s = String(v);
  return /[.e]/.test(s) ? s : s + ".0";
}
// tipos de columna de SQLite: 1 entero, 2 real, 3 texto, 4 blob, 5 NULL
function rowWithTypes(stmt, ptrKey, n) {
  var vals = stmt.get(), types = [];
  for (var i = 0; i < n; i++) types.push(SQL._sqlite3_column_type(stmt[ptrKey], i));
  return { vals: vals, types: types };
}
function cellText(v, t) {
  if (t === 5 || v === null) return "NULL";
  if (t === 4) return "<blob>";
  if (t === 2) return floatRepr(v);
  return String(v);
}
function table(cols, rows) {
  var shown = rows.slice(0, 50), cells = shown.map(function (r) { return r.vals.map(function (v, i) { return cellText(v, r.types[i]); }); });
  var w = cols.map(function (c, i) { return Math.max.apply(null, [len(String(c))].concat(cells.map(function (r) { return len(r[i]); }))); });
  var num = cols.map(function (c, i) { return shown.every(function (r) { return r.types[i] === 5 || r.types[i] === 1 || r.types[i] === 2; }); });
  function line(vals, head) {
    return vals.map(function (v, i) {
      v = String(v); var pad = " ".repeat(Math.max(0, w[i] - len(v)));
      return num[i] && !head ? pad + v : v + pad;
    }).join(" | ").replace(/\s+$/, "");
  }
  var out = [line(cols, true), w.map(function (x) { return "-".repeat(x); }).join("-+-")];
  cells.forEach(function (r) { out.push(line(r, false)); });
  var n = rows.length;
  if (n > 50) out.push("... (se muestran las primeras 50)");
  out.push("(" + n + " fila" + (n === 1 ? "" : "s") + ")");
  return out.join("\n");
}
function errinfo(line, stmt, msg) {
  var off = 0, m = /near "([^"]+)"/.exec(msg) || /no such (?:table|column): (\S+)/.exec(msg);
  if (m) { var i = stmt.indexOf(m[1]); if (i >= 0) off = count(stmt.slice(0, i), "\n"); }
  var lines = stmt.split(/\r?\n/);
  return { file: "main.sql", line: line + off, msg: msg, code: (lines[Math.min(off, lines.length - 1)] || "").trim() };
}

// Ejecuta setup + código; devuelve { out, error }.
function exec(code, setup) {
  var db = new SQL.Database(), out = [], error = null;
  try {
    db.exec("PRAGMA foreign_keys = ON");
    if (setup) db.exec(setup);
  } catch (e) { return { out: "", setupError: String(e && e.message || e) }; }
  var it, rest = code, ptrKey = null;
  try { it = db.iterateStatements(code); } catch (e) { return { out: "", error: errinfo(1, code, String(e.message || e)) }; }
  for (;;) {
    var before = rest, lead = LEAD.exec(before)[0], body = before.slice(lead.length);
    var line = 1 + count(code.slice(0, code.length - before.length), "\n") + count(lead, "\n");
    var stmt, r;
    try {
      r = it.next();
    } catch (e) {
      error = errinfo(line, (/^[^;]*;?/.exec(body) || [body])[0], String(e && e.message || e)); break;
    }
    if (r.done) break;
    stmt = r.value; rest = it.getRemainingSQL();
    var text = body.slice(0, body.length - rest.length).trim();
    try {
      var names = stmt.getColumnNames();
      if (ptrKey === null) { for (var k in stmt) if (typeof stmt[k] === "number") { ptrKey = k; break; } }
      if (names.length) {
        var rows = [];
        while (stmt.step()) rows.push(rowWithTypes(stmt, ptrKey, names.length));
        out.push(table(names, rows) + "\n\n");
      } else {
        stmt.step();
        var kw = (/^\w+/.exec(text) || [""])[0].toUpperCase();
        if (kw === "INSERT" || kw === "UPDATE" || kw === "DELETE" || kw === "REPLACE") out.push(db.getRowsModified() + " fila(s) afectada(s)\n\n");
        else out.push("Listo (" + kw + ").\n\n");
      }
    } catch (e) {
      error = errinfo(line, text, String(e && e.message || e)); stmt.free(); break;
    }
    stmt.free();
  }
  try { db.close(); } catch (e) { /* nada */ }
  return { out: out.join(""), error: error };
}

self.onmessage = function (e) {
  if (e.data.t !== "run") return;
  ready.then(function () {
    if (!SQL) return;
    try { postMessage({ t: "result", r: exec(e.data.code, e.data.setup || "") }); }
    catch (err) { postMessage({ t: "result", r: { out: "", error: { file: "main.sql", line: 1, msg: String(err && err.message || err), code: "" } } }); }
  });
};
