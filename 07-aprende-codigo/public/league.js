/* Liga semanal: tabla de posiciones y formulario de alias. Módulo independiente (estilos inyectados una vez).
   window.League.render(container, data, opts)   data = respuesta de GET /api/league
     opts: { onAlias: () => abre el formulario (muestra el botón "Cambiar alias"), labels: {...textos} }
   window.League.aliasForm(container, current, onSave)   onSave(alias|null, hidden) puede devolver una promesa;
     si lanza/rechaza con Error, el mensaje se muestra en el formulario. */
(function () {
  "use strict";
  var TIERS = {
    bronce: { name: "Bronce", c: "#b4713b", ic: "🥉" },
    plata: { name: "Plata", c: "#8d99a8", ic: "🥈" },
    oro: { name: "Oro", c: "#d4a017", ic: "🥇" },
    diamante: { name: "Diamante", c: "#2bb5e8", ic: "💎" }
  };
  var TXT = {
    title: "Liga semanal", closes: "Cierra en", closed: "Semana cerrada", rank: "Puesto", you: "Tú", xp: "XP",
    promo: "Zona de ascenso", demo: "Zona de descenso", alias: "Cambiar alias", empty: "Aún no hay nadie en tu grupo.",
    hidden: "No participas en la liga.", join: "Participar", aliasLabel: "Tu alias (3-20: letras, números, _ y espacios)",
    save: "Guardar", hide: "No participar en la liga", cancel: "Cancelar", saved: "Guardado", hideDone: "Ya no participas",
    rankOf: "Vas en el puesto {n} de {t}", days: "d"
  };
  var CSS = ".lg{font-family:inherit;color:var(--ink,#1a1a2e);max-width:560px;margin:0 auto}" +
    ".lg-h{display:flex;align-items:center;gap:12px;padding:14px 16px;border:1px solid var(--line,#e3e3ea);border-radius:14px;background:var(--surface,#fff);margin-bottom:12px}" +
    ".lg-badge{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;font-size:26px;flex:none;background:color-mix(in srgb,var(--tc) 18%,transparent);border:2px solid var(--tc)}" +
    ".lg-t{font-family:var(--font-display,inherit);font-weight:800;font-size:20px;line-height:1.1;margin:0}" +
    ".lg-s{font-size:13px;color:var(--muted,#6b6b80);margin-top:2px}" +
    ".lg-cd{margin-left:auto;text-align:right;font-variant-numeric:tabular-nums;font-weight:700;font-size:15px;white-space:nowrap}" +
    ".lg-cd small{display:block;font-weight:500;font-size:11px;color:var(--muted,#6b6b80)}" +
    ".lg-l{list-style:none;margin:0;padding:0;border:1px solid var(--line,#e3e3ea);border-radius:14px;background:var(--surface,#fff);overflow:hidden}" +
    ".lg-r{display:flex;align-items:center;gap:12px;padding:10px 16px;border-top:1px solid var(--line,#e3e3ea);font-size:15px}" +
    ".lg-r:first-child{border-top:0}" +
    ".lg-r.up{background:color-mix(in srgb,var(--good,#1f9d55) 13%,transparent);box-shadow:inset 4px 0 0 var(--good,#1f9d55)}" +
    ".lg-r.down{background:color-mix(in srgb,var(--bad,#d64545) 13%,transparent);box-shadow:inset 4px 0 0 var(--bad,#d64545)}" +
    ".lg-r.me{outline:2px solid var(--brand,#5b5bd6);outline-offset:-2px;font-weight:800;background-image:linear-gradient(color-mix(in srgb,var(--brand,#5b5bd6) 10%,transparent),color-mix(in srgb,var(--brand,#5b5bd6) 10%,transparent))}" +
    ".lg-n{width:28px;text-align:center;font-weight:800;color:var(--muted,#6b6b80);flex:none}" +
    ".lg-r.up .lg-n{color:var(--good,#1f9d55)}.lg-r.down .lg-n{color:var(--bad,#d64545)}" +
    ".lg-a{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}" +
    ".lg-a em{font-style:normal;font-size:11px;font-weight:700;color:var(--brand,#5b5bd6);margin-left:6px;text-transform:uppercase}" +
    ".lg-x{font-variant-numeric:tabular-nums;font-weight:700}" +
    ".lg-z{display:flex;gap:14px;flex-wrap:wrap;font-size:12px;color:var(--muted,#6b6b80);margin:10px 4px}" +
    ".lg-z i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}" +
    ".lg-e{padding:20px;text-align:center;color:var(--muted,#6b6b80);border:1px dashed var(--line,#e3e3ea);border-radius:14px}" +
    ".lg-b,.lg-f button{font:inherit;font-weight:700;border-radius:10px;padding:9px 14px;cursor:pointer;border:1px solid var(--line,#e3e3ea);background:var(--surface,#fff);color:var(--ink,#1a1a2e)}" +
    ".lg-f button.p{background:var(--brand,#5b5bd6);border-color:var(--brand,#5b5bd6);color:#fff}" +
    ".lg-b{margin-top:6px}" +
    ".lg-f{display:grid;gap:10px;padding:14px 16px;border:1px solid var(--line,#e3e3ea);border-radius:14px;background:var(--surface,#fff)}" +
    ".lg-f label{font-size:13px;color:var(--muted,#6b6b80)}" +
    ".lg-f input{font:inherit;padding:10px 12px;border-radius:10px;border:1px solid var(--line,#e3e3ea);background:var(--surface,#fff);color:var(--ink,#1a1a2e);width:100%;box-sizing:border-box}" +
    ".lg-f input:focus-visible,.lg-b:focus-visible,.lg-f button:focus-visible{outline:2px solid var(--brand,#5b5bd6);outline-offset:2px}" +
    ".lg-row{display:flex;gap:8px;flex-wrap:wrap}" +
    ".lg-m{min-height:18px;font-size:13px;color:var(--muted,#6b6b80)}.lg-m.err{color:var(--bad,#d64545)}.lg-m.ok{color:var(--good,#1f9d55)}";

  function css() {
    if (document.getElementById("league-css")) return;
    var s = document.createElement("style"); s.id = "league-css"; s.textContent = CSS; document.head.appendChild(s);
  }
  function el(tag, cls, text) {
    var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e;
  }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function fmt(ms, T) {
    if (ms <= 0) return T.closed;
    var s = Math.floor(ms / 1000), d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60);
    return (d ? d + T.days + " " : "") + pad(h) + ":" + pad(m) + ":" + pad(s % 60);
  }

  function render(container, data, opts) {
    css(); opts = opts || {};
    var T = Object.assign({}, TXT, opts.labels || {});
    if (container._lgTimer) { clearInterval(container._lgTimer); container._lgTimer = null; }
    container.textContent = "";
    var tier = TIERS[data && data.tier] || TIERS.bronce;
    var root = el("div", "lg"); root.style.setProperty("--tc", tier.c);
    var head = el("div", "lg-h");
    var badge = el("div", "lg-badge", tier.ic); badge.setAttribute("role", "img"); badge.setAttribute("aria-label", tier.name);
    var box = el("div");
    box.appendChild(el("h3", "lg-t", T.title + " · " + tier.name));
    var group = (data && data.group) || [];
    box.appendChild(el("div", "lg-s", data && data.my_rank ? T.rankOf.replace("{n}", data.my_rank).replace("{t}", group.length) : (data && data.week) || ""));
    head.appendChild(badge); head.appendChild(box);
    var cd = el("div", "lg-cd"), cdv = el("span"); cd.appendChild(el("small", null, T.closes)); cd.appendChild(cdv);
    head.appendChild(cd); root.appendChild(head);

    if (data && data.hidden) {
      cd.style.display = "none";
      root.appendChild(el("div", "lg-e", T.hidden));
    } else if (!group.length) {
      root.appendChild(el("div", "lg-e", T.empty));
    } else {
      var up = data.promote_n || 0, down = data.demote_n || 0, n = group.length;
      if (n < 6) down = 0;   // el servidor no baja a nadie en grupos de menos de 6
      var ol = el("ol", "lg-l");
      group.forEach(function (g, i) {
        var pos = i + 1, cls = "lg-r";
        if (up && pos <= up && g.xp > 0) cls += " up";
        else if (down && pos > n - down && pos > up) cls += " down";
        if (g.me) cls += " me";
        var li = el("li", cls); if (g.me) li.setAttribute("aria-current", "true");
        li.appendChild(el("span", "lg-n", pos));
        var a = el("span", "lg-a", g.alias); if (g.me) a.appendChild(el("em", null, T.you));
        li.appendChild(a); li.appendChild(el("span", "lg-x", g.xp + " " + T.xp)); ol.appendChild(li);
      });
      root.appendChild(ol);
      var z = el("div", "lg-z");
      if (up) { var u = el("span"), ui = el("i"); ui.style.background = "var(--good,#1f9d55)"; u.appendChild(ui); u.appendChild(document.createTextNode(T.promo + " (" + up + ")")); z.appendChild(u); }
      if (down) { var d = el("span"), di = el("i"); di.style.background = "var(--bad,#d64545)"; d.appendChild(di); d.appendChild(document.createTextNode(T.demo + " (" + down + ")")); z.appendChild(d); }
      if (z.childNodes.length) root.appendChild(z);
    }
    if (opts.onAlias) {
      var b = el("button", "lg-b", T.alias); b.type = "button"; b.onclick = function () { opts.onAlias(); }; root.appendChild(b);
    }
    container.appendChild(root);

    var end = data && data.ends_at ? Date.parse(data.ends_at) : 0;
    function tick() {
      if (!container.isConnected) { clearInterval(container._lgTimer); container._lgTimer = null; return; }
      cdv.textContent = end ? fmt(end - Date.now(), T) : "";
    }
    tick();
    if (end) container._lgTimer = setInterval(tick, 1000);
  }

  function aliasForm(container, current, onSave, opts) {
    css();
    var T = Object.assign({}, TXT, (opts && opts.labels) || {});
    container.textContent = "";
    var f = el("form", "lg-f");
    var id = "lg-alias-" + Math.random().toString(36).slice(2, 7);
    var lab = el("label", null, T.aliasLabel); lab.htmlFor = id;
    var inp = el("input"); inp.id = id; inp.type = "text"; inp.maxLength = 20; inp.minLength = 3; inp.autocomplete = "off";
    inp.value = current || ""; inp.setAttribute("aria-describedby", id + "-m");
    var msg = el("div", "lg-m"); msg.id = id + "-m"; msg.setAttribute("role", "status");
    var row = el("div", "lg-row");
    var ok = el("button", "p", T.save); ok.type = "submit";
    var hide = el("button", null, T.hide); hide.type = "button";
    row.appendChild(ok); row.appendChild(hide);
    if (opts && opts.onCancel) { var cn = el("button", null, T.cancel); cn.type = "button"; cn.onclick = opts.onCancel; row.appendChild(cn); }
    f.appendChild(lab); f.appendChild(inp); f.appendChild(msg); f.appendChild(row); container.appendChild(f);

    function run(alias, hidden, okMsg) {
      var re = /^[\p{L}\p{N}_ ]{3,20}$/u;
      if (alias != null && !re.test(alias.trim())) { msg.className = "lg-m err"; msg.textContent = T.aliasLabel; return; }
      ok.disabled = hide.disabled = true; msg.className = "lg-m"; msg.textContent = "…";
      Promise.resolve().then(function () { return onSave(alias == null ? null : alias.trim(), hidden); }).then(function () {
        msg.className = "lg-m ok"; msg.textContent = okMsg;
      }, function (e) {
        msg.className = "lg-m err"; msg.textContent = (e && e.message) || "Error";
      }).then(function () { ok.disabled = hide.disabled = false; });
    }
    f.onsubmit = function (ev) { ev.preventDefault(); run(inp.value, false, T.saved); };
    hide.onclick = function () { run(null, true, T.hideDone); };
    inp.focus();
  }

  window.League = { render: render, aliasForm: aliasForm, TIERS: TIERS };
})();
