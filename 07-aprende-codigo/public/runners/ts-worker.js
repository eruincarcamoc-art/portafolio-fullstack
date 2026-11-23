/* Aprende código: worker de TypeScript. Compila main.ts con el compilador oficial (vendor/typescript/typescript.js)
   con las mismas opciones que engines/typescript.py (--strict --target es2022 --lib es2022,dom --module commonjs
   --moduleDetection force --inlineSourceMap) y devuelve el JS o los errores. Las librerías de tipos van en libs.json. */
"use strict";
var BASE = new URL("../vendor/typescript/", self.location.href).href;
var libs = null;

function init() {
  importScripts(BASE + "typescript.js");
  return fetch(BASE + "libs.json").then(function (r) { return r.json(); }).then(function (j) { libs = j; });
}

var cache = {};
function compile(code) {
  var ts = self.ts;
  var opts = {
    strict: true, target: ts.ScriptTarget.ES2022, lib: ["lib.es2022.d.ts", "lib.dom.d.ts"], module: ts.ModuleKind.CommonJS,
    moduleDetection: ts.ModuleDetectionKind.Force, inlineSourceMap: true, noEmitOnError: true, types: [], skipLibCheck: false
  };
  var out = null, src = ts.createSourceFile("main.ts", code, opts.target, true);
  var host = {
    getSourceFile: function (f, lv) {
      if (f === "main.ts") return src;
      var b = f.replace(/^.*\//, "");
      if (libs[b] === undefined) return undefined;
      return cache[b] || (cache[b] = ts.createSourceFile(f, libs[b], lv, true));
    },
    getDefaultLibFileName: function () { return "/lib/lib.es2022.d.ts"; },
    getDefaultLibLocation: function () { return "/lib"; },
    writeFile: function (f, text) { if (/\.js$/.test(f)) out = text; },
    getCurrentDirectory: function () { return "/"; },
    getCanonicalFileName: function (f) { return f; },
    useCaseSensitiveFileNames: function () { return true; },
    getNewLine: function () { return "\n"; },
    fileExists: function (f) { return f === "main.ts" || libs[f.replace(/^.*\//, "")] !== undefined; },
    readFile: function (f) { return f === "main.ts" ? code : libs[f.replace(/^.*\//, "")]; },
    directoryExists: function () { return true; }, getDirectories: function () { return []; }
  };
  var program = ts.createProgram(["main.ts"], opts, host);
  // Mismo orden que tsc: primero sintaxis; si no hay, opciones/globales y, si tampoco, semántica.
  var diags = program.getSyntacticDiagnostics().slice();
  if (!diags.length) {
    diags = diags.concat(program.getOptionsDiagnostics(), program.getGlobalDiagnostics());
    if (!diags.length) diags = diags.concat(program.getSemanticDiagnostics());
  }
  diags = ts.sortAndDeduplicateDiagnostics(diags).slice();
  var errors = [], raw = [], lines = code.split(/\r?\n/);
  diags.forEach(function (d) {
    var msg = ts.flattenDiagnosticMessageText(d.messageText, "\n");
    if (d.file && d.file.fileName === "main.ts") {
      var lc = d.file.getLineAndCharacterOfPosition(d.start), n = lc.line + 1;
      errors.push({ file: "main.ts", line: n, code: lines[n - 1] === undefined ? "" : lines[n - 1].trim(), num: d.code, msg: "TS" + d.code + ": " + msg.split("\n")[0] });
      raw.push("main.ts(" + n + "," + (lc.character + 1) + "): error TS" + d.code + ": " + msg);
    } else raw.push("error TS" + d.code + ": " + msg);
  });
  if (diags.length) return { ok: false, errors: errors, raw: raw.join("\n") };
  program.emit();
  return { ok: true, js: out, errors: [], raw: "" };
}

var ready = init().then(function () { postMessage({ t: "ready" }); }, function (e) { postMessage({ t: "initfail", message: String(e && e.message || e) }); });
self.onmessage = function (e) {
  if (e.data.t !== "run") return;
  ready.then(function () {
    try { postMessage({ t: "result", r: compile(e.data.code) }); }
    catch (err) { postMessage({ t: "result", r: { ok: false, errors: [{ file: "main.ts", line: 1, code: "", msg: String(err && err.message || err) }], raw: String(err && err.stack || err) } }); }
  });
};
