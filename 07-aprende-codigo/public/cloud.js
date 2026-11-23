/* Cliente de la API: modo local (server.py, sin cuentas) o nube (cuentas + sincronización).
   Guarda sesión, copia del estado y cola de cambios en IndexedDB, así funciona sin conexión. */
(function () {
  try { const t = localStorage.getItem("aprende.themeCache"); if (t) document.documentElement.dataset.theme = t; } catch (e) {}   // tema sin parpadeo
  const API_BASE = String(window.API_BASE || (function () { try { return localStorage.getItem("aprende.api_base"); } catch (e) { return ""; } })() || "").replace(/\/$/, "");
  const WRITES = { answer: 1, done: 1, draft: 1 };   // en nube: van a la cola y se envían a /api/sync
  const listeners = [];
  let db = null, token = "", user = null, mode = "local", status = navigator.onLine === false ? "offline" : "online", pending = 0, flushing = null, retryT = 0;

  function open() {
    if (db) return db;
    db = new Promise(res => {
      try {
        const rq = indexedDB.open("aprende-pwa", 1);
        rq.onupgradeneeded = () => { rq.result.createObjectStore("kv"); rq.result.createObjectStore("queue", { keyPath: "id" }); };
        rq.onsuccess = () => res(rq.result); rq.onerror = () => res(null); rq.onblocked = () => res(null);
      } catch (e) { res(null); }
    });
    return db;
  }
  async function tx(store, rw, fn) {
    const d = await open(); if (!d) return null;
    return new Promise(res => {
      try {
        const t = d.transaction(store, rw), r = fn(t.objectStore(store)); let out;
        if (r) r.onsuccess = () => { out = r.result; };
        t.oncomplete = () => res(out); t.onerror = t.onabort = () => res(null);
      } catch (e) { res(null); }
    });
  }
  const kvGet = k => tx("kv", "readonly", s => s.get(k));
  const kvSet = (k, v) => tx("kv", "readwrite", s => s.put(v, k));
  const kvDel = k => tx("kv", "readwrite", s => s.delete(k));
  const qAll = async () => ((await tx("queue", "readonly", s => s.getAll())) || []).sort((a, b) => a.at - b.at);
  const qPut = ev => tx("queue", "readwrite", s => s.put(ev));
  const qDel = id => tx("queue", "readwrite", s => s.delete(id));

  function setStatus(s) { status = s; emit(); }
  function emit() { listeners.forEach(f => { try { f(status, pending); } catch (e) {} }); }
  async function countPending() { pending = (await qAll()).length; emit(); return pending; }

  async function raw(route, body, opts) {
    const h = { "X-Requested-With": "aprende" };
    if (body !== undefined) h["Content-Type"] = "application/json";
    if (token) h.Authorization = "Bearer " + token;
    let r;
    const method = (opts && opts.method) || (body === undefined ? "GET" : "POST");
    try { r = await fetch(API_BASE + "/api/" + route, body === undefined ? { method, headers: h } : { method, headers: h, body: JSON.stringify(body) }); }
    catch (e) { const err = new Error("Sin conexión"); err.net = true; if (!(opts && opts.quiet)) setStatus("offline"); throw err; }
    const j = await r.json().catch(() => ({}));
    if (!r.ok) {
      const err = new Error(j.error || j.detail || r.statusText); err.status = r.status; err.data = j;
      if (r.status === 401 && mode === "cloud" && token && !(opts && opts.noAuthLost)) { await clearSession(); window.dispatchEvent(new Event("cloud-auth-lost")); }
      throw err;
    }
    if (status === "offline" && !flushing) setStatus("online");
    return j;
  }
  async function clearSession() { token = ""; user = null; await kvDel("token"); await kvDel("user"); }

  function overlay(lang, st, evs) {
    evs.filter(e => e.lang === lang).forEach(e => {
      if (e.type === "answer") ((st.answers = st.answers || {})[e.lesson] = st.answers[e.lesson] || {})[e.q] = e.choice;
      else if (e.type === "done") (st.done = st.done || {})[e.lesson] = !!e.value;
      else if (e.type === "draft") (st.drafts = st.drafts || {})[e.lesson] = e.code;
    });
    return st;
  }

  async function flush() {
    if (mode !== "cloud" || !token) return;
    if (flushing) return flushing;
    flushing = (async () => {
      try {
        for (let guard = 0; guard < 20; guard++) {
          const evs = await qAll();
          pending = evs.length;
          if (!evs.length) { setStatus(navigator.onLine === false ? "offline" : "online"); return; }
          if (navigator.onLine === false) { setStatus("offline"); return; }
          setStatus("sync");
          const batch = evs.slice(0, 100);
          try { await raw("sync", { events: batch }, { quiet: true }); }
          catch (e) {
            if (e.net || e.status >= 500 || e.status === 401 || e.status === 429) { setStatus(e.net ? "offline" : "online"); clearTimeout(retryT); retryT = setTimeout(flush, 20000); return; }
            console.warn("Cambios rechazados por la API; se descartan", e.message);   // 4xx: no se reintenta
          }
          for (const ev of batch) await qDel(ev.id);
        }
      } finally { flushing = null; await countPending(); }
    })();
    return flushing;
  }
  async function enqueue(ev) {
    ev.id = crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + Math.random().toString(16).slice(2);
    ev.at = Date.now();
    if (ev.type === "draft" || ev.type === "prefs") {   // solo cuenta el último de cada uno
      for (const o of await qAll()) if (o.type === ev.type && o.lang === ev.lang && o.lesson === ev.lesson) await qDel(o.id);
    }
    await qPut(ev); await countPending(); flush();
  }

  const Cloud = {
    API_BASE,
    get mode() { return mode; }, get user() { return user; }, get token() { return token; }, get status() { return status; }, get pending() { return pending; },
    get authed() { return mode !== "cloud" || !!token; },
    onStatus(f) { listeners.push(f); },
    async init() {
      token = (await kvGet("token")) || ""; user = (await kvGet("user")) || null;
      let h = null, offline = false;
      try { h = await raw("health", undefined, { quiet: true }); await kvSet("health", h); }
      catch (e) { offline = true; h = await kvGet("health"); if (navigator.onLine === false) setStatus("offline"); }
      mode = (h && h.mode === "cloud") ? "cloud" : "local";
      await countPending(); if (mode === "cloud" && token) flush();
      return { mode, authed: Cloud.authed, offline, health: h };
    },
    login(email, password) { return auth("auth/login", { email, password }); },
    register(email, password, name) { return auth("auth/register", { email, password, name }); },
    // Liga semanal (solo en la nube): tabla del grupo y cambio de apodo / participación
    league(lang) { return raw("league?lang=" + encodeURIComponent(lang)); },
    setAlias(alias, hidden) { return raw("league/alias", hidden ? { hidden: true } : { alias, hidden: false }, { method: "PUT" }); },
    async logout() { await clearSession(); await kvDel("prefs"); emit(); },
    async api(route, body) {
      const base = route.split("?")[0];
      if (mode === "cloud" && body !== undefined && WRITES[base]) {   // offline-first: cola + sync
        await enqueue(Object.assign({ type: base }, body)); return { ok: true, queued: true };
      }
      if (body === undefined) {
        const lang = (route.match(/[?&]lang=([\w-]+)/) || [])[1];
        try {
          if (base === "state" && mode === "cloud" && (await countPending())) await flush();
          const j = await raw(route);
          if (base === "health") await kvSet("health", j);
          if (base === "state") { await kvSet("state:" + lang, j); if (pending) overlay(lang, j, await qAll()); }
          return j;
        } catch (e) {
          if (!e.net) throw e;
          const c = await kvGet(base === "state" ? "state:" + lang : base);
          if (c) return base === "state" ? overlay(lang, c, await qAll()) : c;
          throw e;
        }
      }
      return raw(route, body);
    },
    async getPrefs() {
      try { const j = await raw("prefs"); const p = (j && typeof j.data === "object" && j.data) ? j.data : (j || {}); await kvSet("prefs", p); return { prefs: p, online: true }; }
      catch (e) { if (!e.net && e.status !== 404) throw e; return { prefs: (await kvGet("prefs")) || {}, online: false }; }
    },
    async savePrefs(p) {
      await kvSet("prefs", p);
      if (mode === "cloud") { await enqueue({ type: "prefs", data: p }); return true; }
      try { await raw("prefs", p, { quiet: true }); return true; } catch (e) { return false; }
    },
    flush
  };
  async function auth(route, body) {
    const j = await raw(route, body, { noAuthLost: true });
    token = j.token; user = j.user || { email: body.email };
    await kvSet("token", token); await kvSet("user", user); flush();
    return user;
  }
  addEventListener("online", () => { setStatus("online"); flush(); });
  addEventListener("offline", () => setStatus("offline"));
  window.Cloud = Cloud;
})();
