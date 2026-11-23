/* Aprende código: formato de console.log igual al de Node (util.inspect simplificado). Sin dependencias.
   Se incluye dentro del worker de JavaScript/TypeScript. Expone aprInspect(valor, opciones) y aprFormat(args). */
var aprInspect, aprFormat;
(function () {
  "use strict";
  var kObject = 0, kArray = 1, kArrayExtras = 2;
  var META = ["\\x00","\\x01","\\x02","\\x03","\\x04","\\x05","\\x06","\\x07","\\b","\\t","\\n","\\x0B","\\f","\\r",
    "\\x0E","\\x0F","\\x10","\\x11","\\x12","\\x13","\\x14","\\x15","\\x16","\\x17","\\x18","\\x19","\\x1A","\\x1B",
    "\\x1C","\\x1D","\\x1E","\\x1F"];
  var escRe = /[\x00-\x1f\x27\x5c\x7f-\x9f]|[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/;
  var escReG = new RegExp(escRe.source, "g");
  var keyRe = /^[a-zA-Z_][a-zA-Z_0-9]*$/;

  function esc(c) {
    var n = c.charCodeAt(0);
    if (n === 39) return "\\'";
    if (n === 92) return "\\\\";
    if (n < 32) return META[n];
    if (n >= 0x7f && n <= 0x9f) return "\\x" + n.toString(16).toUpperCase();
    return "\\u" + n.toString(16).toUpperCase();
  }
  var escNoQ = /[\x00-\x1f\x5c\x7f-\x9f]|[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/;
  var escNoQG = new RegExp(escNoQ.source, "g");
  function strEscape(str) {
    var q = "'";
    if (str.indexOf("'") !== -1) {
      if (str.indexOf('"') === -1) q = '"';
      else if (str.indexOf("`") === -1 && str.indexOf("${") === -1) q = "`";
    }
    var re = q === "'" ? escRe : escNoQ, reG = q === "'" ? escReG : escNoQG;
    if (!re.test(str)) return q + str + q;
    return q + str.replace(reG, esc) + q;
  }
  function ctorName(obj) {
    var o = obj, first = true;
    while (o !== null && o !== undefined) {
      var d = Object.getOwnPropertyDescriptor(o, "constructor");
      if (d !== undefined && typeof d.value === "function" && d.value.name !== "") return d.value.name;
      o = Object.getPrototypeOf(o);
      if (first) first = false;
    }
    return null;
  }
  function prefix(ctor, tag, fallback, size) {
    size = size || "";
    if (ctor === null) {
      if (tag !== "" && fallback !== tag) return "[" + fallback + size + ": null prototype] [" + tag + "] ";
      return "[" + fallback + size + ": null prototype] ";
    }
    if (tag !== "" && ctor !== tag) return ctor + size + " [" + tag + "] ";
    return ctor + size + " ";
  }
  function fmtNumber(n) { return Object.is(n, -0) ? "-0" : String(n); }
  function fmtPrimitive(ctx, v) {
    switch (typeof v) {
      case "string":
        if (v.length > 16 && v.length > ctx.breakLength - ctx.indent - 10 && v.indexOf("\n") !== -1 && v.indexOf("\n") !== v.length - 1) {
          return v.split(/(?<=\n)/).map(strEscape).join(" +\n" + " ".repeat(ctx.indent + 2));
        }
        return strEscape(v);
      case "number": return fmtNumber(v);
      case "bigint": return String(v) + "n";
      case "boolean": return String(v);
      case "undefined": return "undefined";
      case "symbol": return v.toString();
    }
  }
  function fnBase(v, ctor, tag) {
    var s = Function.prototype.toString.call(v), base;
    if (/^class[\s{]/.test(s)) {
      base = "[class " + (v.name ? v.name : "(anonymous)");
      var sup = Object.getPrototypeOf(v);
      if (sup && sup.name) base += " extends " + sup.name;
      base += "]";
      if (ctor !== "Function" && ctor !== null) base += " " + ctor;
      return base;
    }
    var type = "Function";
    if (/^async\s*\*/.test(s) || ctor === "AsyncGeneratorFunction") type = "AsyncGeneratorFunction";
    else if (ctor === "AsyncFunction") type = "AsyncFunction";
    else if (ctor === "GeneratorFunction") type = "GeneratorFunction";
    base = "[" + type;
    if (ctor === null) base += " (null prototype)";
    base += v.name === "" ? " (anonymous)" : ": " + v.name;
    base += "]";
    if (ctor !== type && ctor !== null) base += " " + ctor;
    if (tag !== "" && ctor !== tag) base += " [" + tag + "]";
    return base;
  }
  function getKeys(v) {
    var keys = Object.keys(v), syms = Object.getOwnPropertySymbols(v);
    for (var i = 0; i < syms.length; i++) if (Object.prototype.propertyIsEnumerable.call(v, syms[i])) keys.push(syms[i]);
    return keys;
  }
  function fmtValue(ctx, v, rt, typed) {
    if (typeof v !== "object" && typeof v !== "function") return fmtPrimitive(ctx, v);
    if (v === null) return "null";
    if (ctx.seen.indexOf(v) !== -1) {
      var idx = 1;
      if (ctx.circular === undefined) { ctx.circular = new Map(); ctx.circular.set(v, idx); }
      else { idx = ctx.circular.get(v); if (idx === undefined) { idx = ctx.circular.size + 1; ctx.circular.set(v, idx); } }
      return "[Circular *" + idx + "]";
    }
    return fmtRaw(ctx, v, rt, typed);
  }
  function fmtRaw(ctx, value, rt) {
    var ctor = ctorName(value), tag, keys, base = "", fmt = null, braces, extras = kObject, noIter = false, i;
    try { tag = value[Symbol.toStringTag]; } catch (e) { tag = ""; }
    if (typeof tag !== "string" || (tag !== "" && (ctx.showHidden ? Object.prototype.hasOwnProperty.call(value, Symbol.toStringTag) : false))) tag = "";
    if (typeof tag === "string" && tag === ctor) tag = "";
    keys = getKeys(value);
    var isTyped = ArrayBuffer.isView(value) && !(value instanceof DataView);
    if (Array.isArray(value)) {
      keys = keys.filter(function (k) { return typeof k === "symbol" || !/^(0|[1-9]\d*)$/.test(k) || +k >= value.length; });
      var pre = (ctor !== "Array" || tag !== "") ? prefix(ctor, tag, "Array", "(" + value.length + ")") : "";
      braces = [pre + "[", "]"];
      if (value.length === 0 && keys.length === 0) return braces[0] + "]";
      extras = kArrayExtras; fmt = fmtArray;
    } else if (value instanceof Set) {
      var sz = value.size, pre2 = prefix(ctor, tag, "Set", "(" + sz + ")");
      if (sz === 0 && keys.length === 0) return pre2 + "{}";
      braces = [pre2 + "{", "}"]; fmt = fmtSet;
    } else if (value instanceof Map) {
      var sz2 = value.size, pre3 = prefix(ctor, tag, "Map", "(" + sz2 + ")");
      if (sz2 === 0 && keys.length === 0) return pre3 + "{}";
      braces = [pre3 + "{", "}"]; fmt = fmtMap;
    } else if (isTyped) {
      keys = keys.filter(function (k) { return typeof k === "symbol" || !/^(0|[1-9]\d*)$/.test(k); });
      var pre4 = prefix(ctor, tag, ctor || "TypedArray", "(" + value.length + ")");
      braces = [pre4 + "[", "]"];
      if (value.length === 0 && keys.length === 0) return braces[0] + "]";
      extras = kArrayExtras; fmt = fmtArray;
    } else {
      noIter = true;
    }
    if (noIter) {
      if (typeof value === "function") {
        base = fnBase(value, ctor, tag);
        if (keys.length === 0) return base;
        braces = ["{", "}"];
      } else if (value instanceof RegExp) {
        base = RegExp.prototype.toString.call(value);
        var p = prefix(ctor, tag, "RegExp");
        if (p !== "RegExp ") base = p + base;
        if (keys.length === 0) return base;
        braces = ["{", "}"];
      } else if (value instanceof Date) {
        base = isNaN(value.getTime()) ? "Invalid Date" : Date.prototype.toISOString.call(value);
        var p2 = prefix(ctor, tag, "Date");
        if (p2 !== "Date ") base = p2 + base;
        if (keys.length === 0) return base;
        braces = ["{", "}"];
      } else if (value instanceof Error) {
        base = errBase(value, ctor, keys);
        if (keys.length === 0) return base;
        braces = ["{", "}"];
      } else if (value instanceof WeakSet || value instanceof WeakMap) {
        return prefix(ctor, tag, value instanceof WeakSet ? "WeakSet" : "WeakMap") + "{ <items unknown> }";
      } else if (value instanceof Promise) {
        braces = [prefix(ctor, tag, "Promise") + "{", "}"]; fmt = function () { return ["<pending>"]; };
      } else if (typeof value.valueOf === "function" && (value instanceof Number || value instanceof String || value instanceof Boolean || (typeof BigInt !== "undefined" && value instanceof BigInt) || value instanceof Symbol)) {
        var prim = value.valueOf(), type = value instanceof Number ? "Number" : value instanceof String ? "String" : value instanceof Boolean ? "Boolean" : value instanceof Symbol ? "Symbol" : "BigInt";
        if (value instanceof String) keys = keys.filter(function (k) { return typeof k === "symbol" || !/^(0|[1-9]\d*)$/.test(k); });
        base = "[" + type;
        if (type !== ctor) base += ctor === null ? " (null prototype)" : " (" + ctor + ")";
        base += ": " + fmtPrimitive({ breakLength: Infinity, indent: 0 }, prim) + "]";
        if (tag !== "" && tag !== ctor) base += " [" + tag + "]";
        if (keys.length === 0) return base;
        braces = ["{", "}"];
      } else {
        if (keys.length === 0) {
          if (ctor === "Object" && tag === "") return "{}";
          return prefix(ctor, tag, "Object") + "{}";
        }
        braces = [ctor === "Object" && tag === "" ? "{" : prefix(ctor, tag, "Object") + "{", "}"];
      }
    }
    if (rt > ctx.depth) {
      var nm = ctor === null ? "Object: null prototype" : (ctor || "Object");
      return Array.isArray(value) ? "[Array]" : "[" + nm + (tag !== "" && tag !== ctor ? " [" + tag + "]" : "") + "]";
    }
    rt += 1;
    ctx.seen.push(value);
    ctx.currentDepth = rt;
    var output;
    try {
      output = fmt ? fmt(ctx, value, rt) : [];
      for (i = 0; i < keys.length; i++) output.push(fmtProp(ctx, value, rt, keys[i], extras === kArray ? kArrayExtras : kObject));
    } finally { ctx.seen.pop(); }
    if (ctx.circular !== undefined) {
      var ref = ctx.circular.get(value);
      if (ref !== undefined) {
        var r = "<ref *" + ref + ">";
        if (base === "") braces[0] = r + " " + braces[0]; else base = r + " " + base;
      }
    }
    return reduce(ctx, output, base, braces, extras, rt, value);
  }
  function errBase(err, ctor, keys) {
    var stack = typeof err.stack === "string" && err.stack ? err.stack : null;
    var name = err.name != null ? String(err.name) : "Error";
    if (stack === null) stack = "[" + Error.prototype.toString.call(err) + "]";
    ["name", "message", "stack"].forEach(function (k) {
      var i = keys.indexOf(k);
      if (i !== -1 && (typeof err[k] !== "string" || stack.indexOf(err[k]) !== -1)) keys.splice(i, 1);
    });
    if ("cause" in err && keys.indexOf("cause") === -1 && Object.prototype.hasOwnProperty.call(err, "cause")) keys.push("cause");
    // El rastro "at ..." depende del motor; se deja solo la primera línea (como cuando el rastro no existe).
    var lines = stack.split("\n"), head = [];
    for (var i = 0; i < lines.length; i++) { if (/^\s+at /.test(lines[i])) break; head.push(lines[i]); }
    var out = head.join("\n");
    var ind = ctxIndentForError;
    if (ind) out = out.split("\n").join("\n" + " ".repeat(ind));
    return out + (head.length < lines.length ? "\n" + lines.slice(head.length).map(function (l) { return (ind ? " ".repeat(ind) : "") + l; }).join("\n") : "");
  }
  var ctxIndentForError = 0;
  function fmtArray(ctx, value, rt) {
    var len = value.length, out = [], i = 0;
    while (i < len && out.length < 100) {
      if (!Object.prototype.hasOwnProperty.call(value, i)) {
        var j = i; while (j < len && !Object.prototype.hasOwnProperty.call(value, j)) j++;
        var n = j - i;
        out.push("<" + n + " empty item" + (n > 1 ? "s" : "") + ">");
        i = j;
      } else { out.push(fmtProp(ctx, value, rt, String(i), kArray)); i++; }
    }
    if (i < len) out.push("... " + (len - i) + " more item" + (len - i > 1 ? "s" : ""));
    return out;
  }
  function fmtSet(ctx, value, rt) {
    var out = [];
    ctx.indent += 2;
    value.forEach(function (v) { out.push(fmtValue(ctx, v, rt)); });
    ctx.indent -= 2;
    return out;
  }
  function fmtMap(ctx, value, rt) {
    var out = [];
    ctx.indent += 2;
    value.forEach(function (v, k) { out.push(fmtValue(ctx, k, rt) + " => " + fmtValue(ctx, v, rt)); });
    ctx.indent -= 2;
    return out;
  }
  function fmtProp(ctx, obj, rt, key, type) {
    var name, str, desc = Object.getOwnPropertyDescriptor(obj, key) || { value: obj[key], enumerable: true };
    if (desc.value !== undefined) {
      ctx.indent += 2;
      var saved = ctxIndentForError; ctxIndentForError = ctx.indent;
      str = fmtValue(ctx, desc.value, rt);
      ctxIndentForError = saved;
      ctx.indent -= 2;
    } else if (desc.get !== undefined) {
      str = desc.set !== undefined ? "[Getter/Setter]" : "[Getter]";
    } else if (desc.set !== undefined) {
      str = "[Setter]";
    } else str = "undefined";
    if (type === kArray) return str;
    if (typeof key === "symbol") name = "[" + key.toString() + "]";
    else if (key === "__proto__") name = "['__proto__']";
    else if (desc.enumerable === false) name = "[" + key + "]";
    else if (keyRe.test(key)) name = key;
    else name = strEscape(key);
    return name + ": " + str;
  }
  function belowBreak(ctx, output, start, base) {
    var total = output.length + start;
    if (total + output.length > ctx.breakLength) return false;
    for (var i = 0; i < output.length; i++) {
      total += output[i].length;
      if (total > ctx.breakLength) return false;
    }
    return base === "" || base.indexOf("\n") === -1;
  }
  function reduce(ctx, output, base, braces, extras, rt, value) {
    var entries = output.length;
    if (extras === kArrayExtras && entries > 6) output = group(ctx, output, value);
    if (ctx.currentDepth - rt < ctx.compact && entries === output.length) {
      var start = output.length + ctx.indent + braces[0].length + base.length + 10;
      if (belowBreak(ctx, output, start, base)) {
        var joined = output.join(", ");
        if (joined.indexOf("\n") === -1) return (base ? base + " " : "") + braces[0] + " " + joined + " " + braces[1];
      }
    }
    var ind = "\n" + " ".repeat(ctx.indent);
    return (base ? base + " " : "") + braces[0] + ind + "  " + output.join("," + ind + "  ") + ind + braces[1];
  }
  function group(ctx, output, value) {
    var total = 0, maxLength = 0, i = 0, outputLength = output.length;
    if (100 < output.length) outputLength--;
    var sep = 2, dataLen = new Array(outputLength);
    for (; i < outputLength; i++) {
      var len = Array.from(output[i]).length;
      dataLen[i] = len; total += len + sep;
      if (maxLength < len) maxLength = len;
    }
    var actualMax = maxLength + sep;
    if (actualMax * 3 + ctx.indent < ctx.breakLength && (total / actualMax > 5 || maxLength <= 6)) {
      var averageBias = Math.sqrt(actualMax - total / output.length), biasedMax = Math.max(actualMax - 3 - averageBias, 1);
      var columns = Math.min(Math.round(Math.sqrt(2.5 * biasedMax * outputLength) / biasedMax),
        Math.floor((ctx.breakLength - ctx.indent) / actualMax), ctx.compact * 4, 15);
      if (columns <= 1) return output;
      var tmp = [], maxLineLength = [], c, j;
      for (c = 0; c < columns; c++) {
        var lineLength = 0;
        for (j = c; j < output.length; j += columns) if (dataLen[j] > lineLength) lineLength = dataLen[j];
        maxLineLength.push(lineLength + sep);
      }
      var padStart = true;
      if (value !== undefined) {
        for (c = 0; c < output.length; c++) {
          if (typeof value[c] !== "number" && typeof value[c] !== "bigint") { padStart = false; break; }
        }
      }
      for (c = 0; c < outputLength; c += columns) {
        var max = Math.min(c + columns, outputLength), str = "";
        j = c;
        for (; j < max - 1; j++) {
          var padding = maxLineLength[j - c] + output[j].length - dataLen[j], cell = output[j] + ", ";
          str += padStart ? cell.padStart(padding, " ") : cell.padEnd(padding, " ");
        }
        if (padStart) {
          var pad2 = maxLineLength[j - c] + output[j].length - dataLen[j] - sep;
          str += output[j].padStart(pad2, " ");
        } else str += output[j];
        tmp.push(str);
      }
      if (100 < output.length) tmp.push(output[outputLength]);
      output = tmp;
    }
    return output;
  }

  aprInspect = function (v, opts) {
    opts = opts || {};
    var ctx = { seen: [], indent: 0, currentDepth: 0, depth: opts.depth === undefined ? 2 : opts.depth === null ? Infinity : opts.depth,
      compact: 3, breakLength: opts.breakLength || 80, circular: undefined };
    return fmtValue(ctx, v, 0);
  };

  aprFormat = function (args) {
    var first = args[0], a = 0, out = "";
    if (typeof first === "string") {
      if (args.length === 1) return first;
      var tmp = "", last = 0;
      for (var i = 0; i < first.length - 1; i++) {
        if (first.charCodeAt(i) === 37) {
          var c = first.charCodeAt(++i);
          if (a + 1 !== args.length) {
            var rep;
            switch (c) {
              case 115: {
                var x = args[++a];
                if (typeof x === "number") rep = fmtNumber(x);
                else if (typeof x === "bigint") rep = x + "n";
                else if (typeof x !== "object" || x === null) rep = String(x);
                else rep = aprInspect(x, { depth: 0 });
                break;
              }
              case 106: try { rep = JSON.stringify(args[++a]); } catch (e) { rep = "[Circular]"; } break;
              case 100: { var y = args[++a]; rep = typeof y === "bigint" ? y + "n" : typeof y === "symbol" ? "NaN" : typeof y === "object" && y !== null ? "NaN" : fmtNumber(Number(y)); break; }
              case 79: rep = aprInspect(args[++a]); break;
              case 111: rep = aprInspect(args[++a], { depth: 4 }); break;
              case 105: { var z = args[++a]; rep = typeof z === "bigint" ? z + "n" : typeof z === "symbol" ? "NaN" : fmtNumber(parseInt(z)); break; }
              case 102: { var w = args[++a]; rep = typeof w === "symbol" ? "NaN" : fmtNumber(parseFloat(w)); break; }
              case 99: a += 1; rep = ""; break;
              case 37: tmp += first.slice(last, i); last = i + 1; continue;
              default: continue;
            }
            if (last !== i - 1) tmp += first.slice(last, i - 1);
            tmp += rep; last = i + 1;
          } else if (c === 37) { tmp += first.slice(last, i); last = i + 1; }
        }
      }
      if (last !== 0) { a++; out = tmp; if (last < first.length) out += first.slice(last); }
    }
    while (a < args.length) {
      var v = args[a];
      out += (a !== 0 ? " " : "") + (typeof v === "string" ? v : aprInspect(v));
      a++;
    }
    return out;
  };
})();
