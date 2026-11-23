let course = null, HEALTH = {};
let LANG = new URLSearchParams(location.search).get("lang") || localStorage.getItem("aprende.lang") || "java";

/* ---------- Estado (vive en la base de datos local; aquí solo una copia) ---------- */
let state = { done: {}, answers: {}, days: [], drafts: {}, results: {}, pass: {}, attempts: {}, best: {} };
function save() {}
const api = (route, body) => Cloud.api(route, body);   // cloud.js: modo local o nube, con IndexedDB y cola de sincronización
const netErr = e => !!(e && e.net);

/* ---------- Utilidades ---------- */
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const md = s => esc(s).replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>").replace(/\*([^*]+)\*/g, "<i>$1</i>");
const byId = id => course.lessons.find(l => l.id === id);
const slug = id => "leccion-" + id.replace(".", "-");
const LESSON_RE = /^leccion-(\d+)-(\d+)(?:\/(\w+))?$/;

/* ---------- Preferencias del navegador: vidas, meta diaria, gemas, sonido, tema ---------- */
let PREFS = {};   // vidas, meta, gemas, sonido y tema viven en /api/prefs (servidor); aquí una copia
const LS = {
  get(k, d) {
    if (k === "hearts") return PREFS.lives == null ? d : { n: PREFS.lives, t: PREFS.lives_at || Date.now() };
    if (k === "mute") return PREFS.sound == null ? d : !PREFS.sound;
    return PREFS[k] == null ? d : PREFS[k];
  },
  set(k, v) {
    if (k === "hearts") { PREFS.lives = v.n; PREFS.lives_at = v.t; } else if (k === "mute") PREFS.sound = !v; else PREFS[k] = v;
    pushPrefs();
  }
};
let prefT = 0;
function pushPrefs() { clearTimeout(prefT); prefT = setTimeout(() => Cloud.savePrefs(Object.assign({}, PREFS)).catch(() => {}), 300); }
async function loadPrefs() {   // la primera vez migra lo que hubiera en localStorage
  try { PREFS = (await Cloud.getPrefs()).prefs || {}; } catch (e) { PREFS = {}; }
  const old = {}; let any = false;
  ["hearts", "goal", "daily", "gems", "mute", "theme"].forEach(k => { try { const v = localStorage.getItem("aprende." + k); if (v != null) { old[k] = JSON.parse(v); any = true; } } catch (e) {} });
  if (!any) return;
  let ok = true;
  if (!Object.keys(PREFS).length) { Object.keys(old).forEach(k => { if (k === "hearts") { PREFS.lives = old.hearts.n; PREFS.lives_at = old.hearts.t; } else if (k === "mute") PREFS.sound = !old.mute; else PREFS[k] = old[k]; }); ok = (await Cloud.savePrefs(Object.assign({}, PREFS))) !== false; }
  if (ok) Object.keys(old).forEach(k => { try { localStorage.removeItem("aprende." + k); } catch (e) {} });
}
const goal = () => LS.get("goal", 50);
function dailyXp() { const d = LS.get("daily", {}); return d.day === dayKey(new Date()) ? d.xp : 0; }
function addDaily(x) { const k = dayKey(new Date()), d = LS.get("daily", {}); LS.set("daily", { day: k, xp: (d.day === k ? d.xp : 0) + x }); }
const gems = () => LS.get("gems", 0);

/* Sonidos cortos generados al vuelo (sin archivos) */
let AC = null;
const SFX = { tap: [[540, .05]], ok: [[660, .09], [990, .16]], bad: [[230, .12, "square"], [175, .2, "square"]], win: [[523, .1], [659, .1], [784, .1], [1047, .3]], step: [[440, .05], [560, .06]] };
function sfx(kind) {
  if (LS.get("mute", false) || !SFX[kind]) return;
  try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); if (AC.state === "suspended") AC.resume(); } catch (e) { return; }
  let t = AC.currentTime + .01;
  SFX[kind].forEach(([f, d, type]) => {
    const o = AC.createOscillator(), g = AC.createGain();
    o.type = type || "triangle"; o.frequency.value = f;
    g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(type ? .06 : .16, t + .012); g.gain.exponentialRampToValueAtTime(.0001, t + d);
    o.connect(g); g.connect(AC.destination); o.start(t); o.stop(t + d + .03); t += d * .85;
  });
}
const isDark = () => { const t = document.documentElement.dataset.theme; return t ? t === "dark" : matchMedia("(prefers-color-scheme: dark)").matches; };
function applyPrefs() {
  const t = LS.get("theme", "");
  if (t) document.documentElement.dataset.theme = t; else delete document.documentElement.dataset.theme;
  try { localStorage.setItem("aprende.themeCache", t); } catch (e) {}   // solo para pintar el tema sin parpadeo al abrir
  const mute = LS.get("mute", false);
  $("#sndBtn").innerHTML = mute ? IC.mute : IC.sound; $("#sndBtn").setAttribute("aria-pressed", String(mute));
  $("#sndBtn").setAttribute("aria-label", mute ? "Activar sonidos" : "Silenciar sonidos");
  $("#themeBtn").innerHTML = isDark() ? IC.sun : IC.moon;
}

/* ---------- Iconos ---------- */
const IC = {
  heart: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 21s-7.6-4.6-9.7-9.3C1 8.5 3.1 4.8 6.7 4.8c2.1 0 3.6 1.2 5.3 3 1.7-1.8 3.2-3 5.3-3 3.6 0 5.7 3.7 4.4 6.9C19.6 16.4 12 21 12 21z"/><path fill="#fff" opacity=".35" d="M6.3 7.2c1-.6 2.3-.4 2.8.2-1.4.3-2.3 1.2-2.8 2.4-.5-.9-.6-2 0-2.6z"/></svg>',
  gem: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.5 3h11l4.5 6.2L12 21.5 2 9.2z"/><path fill="#fff" opacity=".4" d="M6.5 3 9 9.2h6L17.5 3zM2 9.2h7L12 21.5z"/></svg>',
  check: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  cross: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 6.5l11 11M17.5 6.5l-11 11" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/></svg>',
  lock: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="3" fill="currentColor"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" fill="none" stroke="currentColor" stroke-width="2.6"/></svg>',
  star: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.6l2.9 5.9 6.4.9-4.6 4.5 1.1 6.4L12 17.3l-5.8 3 1.1-6.4-4.6-4.5 6.4-.9z"/></svg>',
  code: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8.5 7 3.5 12l5 5M15.5 7l5 5-5 5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  trophy: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 3h10v2h3.2v2.6A4.4 4.4 0 0 1 16.4 12a5 5 0 0 1-3.4 2.8V17h3v4H8v-4h3v-2.2A5 5 0 0 1 7.6 12 4.4 4.4 0 0 1 3.8 7.6V5H7zm-1.2 4v.6c0 1 .5 1.8 1.2 2.2V7zm11.2 0v2.8c.7-.4 1.2-1.2 1.2-2.2V7z"/></svg>',
  close: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>',
  sound: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
  mute: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 9.5l5 5M21.5 9.5l-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
  sun: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5" fill="currentColor"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
  moon: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>',
  path: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="7" cy="5" r="3" fill="currentColor"/><circle cx="16" cy="12" r="3" fill="currentColor"/><circle cx="8" cy="19" r="3" fill="currentColor"/><path d="M8.5 7.5 14 10M14 14l-4.5 3" stroke="currentColor" stroke-width="2"/></svg>',
  list: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><circle cx="4.5" cy="6" r="1.7" fill="currentColor"/><circle cx="4.5" cy="12" r="1.7" fill="currentColor"/><circle cx="4.5" cy="18" r="1.7" fill="currentColor"/></svg>',
  gear: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="13" rx="2.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M8 21h8M12 17v4M7.5 9l2.5 2-2.5 2M12 13h4" stroke="currentColor" stroke-width="2" stroke-linecap="round" fill="none"/></svg>',
  globe: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
  book: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5zM4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/></svg>'
};

/* ---------- Juego: XP, rangos, racha, trofeos ---------- */
let RANKS = [[0, "Principiante"]];   // cada curso trae los suyos
const GOOD = ["¡Eso!", "¡Crack!", "Exacto.", "Limpio, sin errores.", "¡Bien ahí!", "Directo a producción."];
const BAD = ["Casi. Respira.", "Ups, a todos nos pasa.", "Esa no era, pero ya aprendiste algo.", "Error de compilación mental.", "Nop. La explicación te salva."];
const pick = (arr, seed) => arr[[...seed].reduce((a, c) => a + c.charCodeAt(0), 0) % arr.length];
function weekDone(n) {   // trofeo: todas las lecciones completas y, si hay desafío, superado
  const ls = course.lessons.filter(l => l.week === n), ch = challengeOf(n);
  return ls.every(l => state.done[l.id]) && (!ch || challengeWon(ch));
}
const challengeOf = n => (course.challenges || []).find(c => c.week === n);
const challengeNota = c => ((state.best || {})[c.id] || 0) / 10;
const challengeWon = c => !!(state.pass || {})[c.id] && challengeNota(c) >= (c.min_grade || 8);
function weekAvg(n) {   // promedio de la semana: las lecciones sin hacer cuentan 0
  const ls = course.lessons.filter(l => l.week === n);
  return ls.length ? ls.reduce((x, l) => { const g = lessonGrade(l); return x + (g.status === "pendiente" ? 0 : g.nota); }, 0) / ls.length : 10;
}
const weekOpen = n => n <= 1 || weekAvg(n - 1) >= 7;
function xpOf() {
  let xp = 0;
  course.lessons.forEach(l => {
    if (state.done[l.id]) xp += 20;
    if ((state.pass || {})[l.id]) xp += 30;
    const a = state.answers[l.id] || {};
    l.quiz.forEach((q, i) => { if (a[i] === q.correct) xp += 10; });
    if (l.predict && a[PREDICT_Q] === l.predict.correct) xp += 10;
    if (l.incident && a[INCIDENT_Q] === l.incident.correct) xp += 10;
    if (l.decide && a[DECIDE_Q] === l.decide.correct) xp += 10;
    if (l.refactor && (state.pass || {})["R" + l.id]) xp += REF_XP;
  });
  course.weeks.forEach(w => { if (weekDone(w.n)) xp += 50; });
  return xp;
}
function rankIdx(xp) { let r = 0; RANKS.forEach((x, i) => { if (xp >= x[0]) r = i; }); return r; }
const dayKey = d => d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
function touch() { const k = dayKey(new Date()); if (!state.days.includes(k)) state.days.push(k); }
function streakOf() {
  const set = new Set(state.days); const d = new Date(); let n = 0;
  if (!set.has(dayKey(d))) d.setDate(d.getDate() - 1);
  while (set.has(dayKey(d))) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
const FLAME = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2c1 4-3 5.5-3 9.5 0 1.4.6 2.4 1.5 3C9.6 12 12 10 12 7c3 2 5 5 5 8.2A5.2 5.2 0 0 1 12 20.5 5.2 5.2 0 0 1 6.8 15.3C6.8 11 11 9 12 2z"/></svg>';
function badge(on, n, color) {
  return '<svg viewBox="0 0 64 64" aria-hidden="true"><polygon points="32,3 58,18 58,46 32,61 6,46 6,18" fill="' + (on ? color : "#b8a899") + '" stroke="#0F172A" stroke-width="2.5"/><polygon points="32,11 51,22 51,42 32,53 13,42 13,22" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/><text x="32" y="41" text-anchor="middle" font-family="Inter, sans-serif" font-weight="600" font-size="24" fill="#fff">' + n + "</text></svg>";
}
const BCOL = ["#6246EA", "#0369A1", "#C0267A", "#4C35C9", "#0868D8", "#9D0BAE", "#0E7490", "#334155"];   // tonos de la marca Bilsop (texto blanco legible)
const BDARK = ["#4330B8", "#075985", "#8E1A5A", "#33238F", "#0650A8", "#6F0880", "#0B5566", "#1E293B"];
/* Tazo y sus caras: happy (normal), wow (sorprendido), sad (falló), think (misión), party (celebra) */
const MOOD_LABEL = { happy: "contento", wow: "sorprendido", sad: "triste", think: "pensativo", party: "celebrando" };
function mascot(cls, mood) {
  mood = mood || "happy";
  const S = ' fill="none" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"';
  const eyes = (dx, dy) => '<ellipse class="eye" cx="38" cy="54" rx="4.5" ry="6" fill="#fff" stroke="var(--ink)" stroke-width="2"/><ellipse class="eye" cx="58" cy="54" rx="4.5" ry="6" fill="#fff" stroke="var(--ink)" stroke-width="2"/><circle cx="' + (39 + dx) + '" cy="' + (55 + dy) + '" r="2.2" fill="var(--ink)"/><circle cx="' + (59 + dx) + '" cy="' + (55 + dy) + '" r="2.2" fill="var(--ink)"/>';
  const face = {
    happy: eyes(0, 0) + '<path d="M40 68q8 8 16 0"' + S + "/>",
    wow: eyes(0, -1) + '<ellipse cx="48" cy="71" rx="4" ry="5" fill="var(--ink)"/><path d="M33 44l9-2M54 42l9 2"' + S + ' stroke-width="2.5"/>',
    sad: eyes(0, 2) + '<path d="M40 73q8-7 16 0"' + S + '/><path d="M32 45l10 3M64 45l-10 3"' + S + ' stroke-width="2.5"/><path d="M33 61q-2 4 0 6q2-2 0-6z" fill="#7cc4ff"/>',
    think: eyes(2, -3) + '<path d="M43 71h10"' + S + '/><circle cx="84" cy="20" r="6" fill="var(--surface)" stroke="var(--line)" stroke-width="2"/><circle cx="76" cy="30" r="3" fill="var(--surface)" stroke="var(--line)" stroke-width="2"/><text x="84" y="24" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ink)">?</text>',
    party: '<path d="M33 55q5-7 10 0M53 55q5-7 10 0"' + S + '/><path d="M38 65h20a10 10 0 0 1-20 0z" fill="var(--ink)"/><path d="M44 69h8" stroke="#ff7b8a" stroke-width="3" stroke-linecap="round"/>'
  }[mood] || "";
  const top = mood === "party" ? '<path d="M36 30 48 4l12 26z" fill="#7c3aed" stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round"/><circle cx="48" cy="5" r="4" fill="#ffb20f"/><path d="M41 22l14 0M44 14l8 0" stroke="#ffb20f" stroke-width="3"/>' : mood === "think" ? "" : '<g class="steam" fill="none" stroke="var(--muted)" stroke-width="3" stroke-linecap="round"><path d="M38 20c-5-5 5-8 0-14"/><path d="M52 20c-5-5 5-8 0-14"/><path d="M66 20c-5-5 5-8 0-14"/></g>';
  return '<svg class="mascot m-' + mood + (cls ? " " + cls : "") + '" viewBox="0 0 100 100" role="img" aria-label="Tazo, la mascota (' + MOOD_LABEL[mood] + ')">' + top + '<path d="M20 30h56v30a24 24 0 0 1-24 24h-8a24 24 0 0 1-24-24z" fill="var(--tazo)" stroke="var(--ink)" stroke-width="3"/><path d="M76 38h6a10 10 0 0 1 0 20h-8" fill="none" stroke="var(--ink)" stroke-width="3.5" stroke-linecap="round"/>' + face + '<ellipse cx="30" cy="64" rx="4" ry="2.5" fill="#fff" opacity=".35"/><ellipse cx="66" cy="64" rx="4" ry="2.5" fill="#fff" opacity=".35"/></svg>';
}
/* Tipo de paso: color e ícono propios */
const STEP = {
  learn: ["Idea clave", "#1d4ed8", '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'],
  facts: ["Dato y error clásico", "#a16207", '<path fill="currentColor" d="M12 2.6l2.9 5.9 6.4.9-4.6 4.5 1.1 6.4L12 17.3l-5.8 3 1.1-6.4-4.6-4.5 6.4-.9z"/>'],
  example: ["Ejemplo", "#0b8077", '<path d="M8.5 7 3.5 12l5 5M15.5 7l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'],
  predict: ["Predice la salida", "#7c3aed", '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="12" cy="12" r="3.2" fill="currentColor"/>'],
  quiz: ["Quiz", "#be185d", '<path d="M9 9a3 3 0 1 1 4.2 2.8c-.8.4-1.2 1-1.2 1.9V15" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/><circle cx="12" cy="19" r="1.5" fill="currentColor"/>'],
  mission: ["Tu misión", "#5B3FD9", '<rect x="3" y="4" width="18" height="16" rx="3" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M7 10l3 2.5L7 15M12.5 15H17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'],
  bug: ["Caza el bug", "#b91c1c", '<path d="M8 8a4 4 0 0 1 8 0M7 10h10v4a5 5 0 0 1-10 0zM12 10v9M3 13h4M17 13h4M4 8l3 2M20 8l-3 2M4 19l3-2M20 19l-3-2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'],
  decide: ["Criterio técnico", "#0369a1", '<path d="M12 3v18M5 7h14M5 7l-3 6a3 3 0 0 0 6 0zM19 7l-3 6a3 3 0 0 0 6 0z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>'],
  incident: ["Incidente en producción", "#c2410c", '<path d="M12 3 2 20h20zM12 10v4" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="12" cy="17" r="1.4" fill="currentColor"/>'],
  refactor: ["Código limpio", "#047857", '<path d="M4 20l9-9M14 4l6 6-3 3-6-6zM4 20h4" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>'],
  end: ["¡Logrado!", "#8a5a00", '<path fill="currentColor" d="M7 3h10v2h3.2v2.6A4.4 4.4 0 0 1 16.4 12a5 5 0 0 1-3.4 2.8V17h3v4H8v-4h3v-2.2A5 5 0 0 1 7.6 12 4.4 4.4 0 0 1 3.8 7.6V5H7z"/>']
};
const stype = (t, extra) => '<div class="stype" style="--sc:' + STEP[t][1] + '"><span class="sico"><svg viewBox="0 0 24 24" aria-hidden="true">' + STEP[t][2] + "</svg></span><b>" + STEP[t][0] + "</b>" + (extra ? "<span>" + esc(extra) + "</span>" : "") + "</div>";
/* Color y monograma propios de cada lenguaje (sin logotipos oficiales) */
const LC = { java: ["#c2410c", "#8a2e08", "#fb923c", "Jv"], javascript: ["#a16207", "#713f04", "#facc15", "JS"], htmlcss: ["#be185d", "#831843", "#f472b6", "</>"], sql: ["#475569", "#1e293b", "#a5b4c8", "SQL"], python: ["#15803d", "#0f5a2b", "#4ade80", "Py"], typescript: ["#1d4ed8", "#173a9e", "#60a5fa", "TS"], csharp: ["#7c3aed", "#4c1d95", "#a78bfa", "C#"], php: ["#4f46e5", "#312e81", "#a5b4fc", "PHP"], go: ["#0369a1", "#0c4a6e", "#38bdf8", "Go"], ruby: ["#b91c1c", "#7f1d1d", "#f87171", "Rb"] };
const lc = id => LC[id] || ["#57534e", "#3a3633", "#d6d3d1", String(id).slice(0, 2)];
// Ícono del lenguaje: su logo (img/lang/, Devicon MIT) sobre una ficha clara; HTML y CSS lleva los dos.
const mono = id => '<span class="mono logo" aria-hidden="true"><img src="img/lang/' + id + '.svg" alt="">' + (id === "htmlcss" ? '<img src="img/lang/htmlcss-2.svg" alt="">' : "") + "</span>";
// Logo del lenguaje del curso (Devicon, MIT; img/lang/). HTML y CSS lleva los dos.
function langLogo() {
  const src = id => '<img src="img/lang/' + id + '.svg" alt="" width="64" height="64" loading="lazy">';
  return '<div class="lang-logo" role="img" aria-label="Logo de ' + esc(course.name) + '">' + src(LANG) + (LANG === "htmlcss" ? src("htmlcss-2") : "") + "</div>";
}
// Marca Bilsop: el acento es el mismo violeta en todos los cursos; cada lenguaje conserva su color solo en su monograma.
function applyAccent() { const s = document.documentElement.style; ["--lc", "--lcd", "--lcl"].forEach(k => s.removeProperty(k)); }
// Avisos temporales: kind = "xp" (puntos), "win" (logro), "info" (por defecto) o "error". Máximo 2 a la vez;
// los de XP seguidos se suman en el mismo aviso en vez de apilarse.
const TOAST_IC = { xp: "⚡", win: "🏆", info: "💬", error: "⚠️" };
function toast(msg, kind) {
  if (kind === true) kind = "win";
  kind = kind || "info";
  const box = $("#toasts"), ms = kind === "win" ? 4200 : 2400;
  const xpNum = kind === "xp" && +String(msg).replace(/[^0-9]/g, "");
  const prevXp = kind === "xp" && box.querySelector(".toast.xp:not(.out)");
  if (prevXp) {   // sumar al aviso de XP que ya está visible
    const total = +prevXp.dataset.n + xpNum; prevXp.dataset.n = total;
    prevXp.querySelector(".tx").textContent = "+" + total + " XP";
    clearTimeout(prevXp._t); prevXp._t = setTimeout(() => hideToast(prevXp), ms); return;
  }
  if ([...box.children].some(t => t.dataset.msg === msg && !t.classList.contains("out"))) return;   // sin duplicados
  const t = document.createElement("div");
  t.className = "toast " + kind; t.dataset.msg = msg; if (kind === "xp") t.dataset.n = xpNum;
  t.innerHTML = '<span class="ic" aria-hidden="true">' + TOAST_IC[kind] + '</span><span class="tx"></span>';
  t.querySelector(".tx").textContent = kind === "xp" ? "+" + xpNum + " XP" : msg;
  box.appendChild(t);
  const live = [...box.children].filter(x => !x.classList.contains("out"));
  if (live.length > 2) hideToast(live[0]);
  t._t = setTimeout(() => hideToast(t), ms);
}
function hideToast(t) { if (!t || t.classList.contains("out")) return; t.classList.add("out"); setTimeout(() => t.remove(), 260); }
function confetti() {
  if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const cv = $("#confetti"), ctx = cv.getContext("2d"); cv.width = innerWidth; cv.height = innerHeight;
  const cols = BCOL.slice(0, 6).concat(["#ffb20f"]);
  const ps = Array.from({ length: 140 }, () => ({ x: innerWidth / 2 + (Math.random() - .5) * 200, y: innerHeight * .62, vx: (Math.random() - .5) * 14, vy: -Math.random() * 15 - 5, r: Math.random() * 6 + 3, c: cols[(Math.random() * cols.length) | 0], a: Math.random() * 6, va: (Math.random() - .5) * .4 }));
  let t0 = performance.now();
  (function frame(now) {
    const dt = now - t0; ctx.clearRect(0, 0, cv.width, cv.height);
    ps.forEach(p => { p.vy += .45; p.x += p.vx; p.y += p.vy; p.vx *= .99; p.a += p.va; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a); ctx.fillStyle = p.c; ctx.globalAlpha = Math.max(0, 1 - dt / 2600); ctx.fillRect(-p.r, -p.r / 2, p.r * 2, p.r); ctx.restore(); });
    if (dt < 2600) requestAnimationFrame(frame); else ctx.clearRect(0, 0, cv.width, cv.height);
  })(t0);
}
function celebrate(beforeXp, beforeWeeks) {
  const xp = xpOf(), gain = xp - beforeXp;
  if (gain > 0) {
    const before = dailyXp(); addDaily(gain); LS.set("gems", gems() + Math.max(1, Math.round(gain / 10)));
    toast("+" + gain + " XP", "xp");
    if (before < goal() && dailyXp() >= goal()) { LS.set("gems", gems() + 10); toast("¡Meta diaria cumplida! +10 gemas", true); sfx("win"); confetti(); }
  }
  course.weeks.forEach(w => { if (weekDone(w.n) && !beforeWeeks.includes(w.n)) { toast("Trofeo desbloqueado: " + w.badge, true); confetti(); } });
  if (rankIdx(xp) > rankIdx(beforeXp)) { toast("¡Subiste a " + RANKS[rankIdx(xp)][1] + "!", true); confetti(); }
  renderHud();
}
const doneWeeks = () => course.weeks.filter(w => weekDone(w.n)).map(w => w.n);
function goalRing(size) {
  const p = Math.min(1, dailyXp() / goal()), r = 15, c = 2 * Math.PI * r;
  return '<svg viewBox="0 0 40 40" aria-hidden="true"' + (size ? ' width="' + size + '" height="' + size + '"' : "") + '><circle cx="20" cy="20" r="' + r + '" fill="none" stroke="var(--line)" stroke-width="6"/><circle cx="20" cy="20" r="' + r + '" fill="none" stroke="var(--gold)" stroke-width="6" stroke-linecap="round" stroke-dasharray="' + (c * p) + " " + c + '" transform="rotate(-90 20 20)"/>' + (p >= 1 ? '<path d="M14 20.5l4 4 8-8" fill="none" stroke="var(--gold-dark)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>' : '<path fill="var(--gold)" d="M20 13l2 4.2 4.6.6-3.4 3.2.9 4.5-4.1-2.3-4.1 2.3.9-4.5-3.4-3.2 4.6-.6z"/>') + "</svg>";
}

/* ---------- Resaltado de sintaxis (palabras clave según el curso) ---------- */
let KW = new Set(), KW_CI = false, COMMENT = "\\/\\/[^\\n]*|\\/\\*[\\s\\S]*?\\*\\/";
function highlight(code) {
  // Grupo 1: comentarios (según el curso: course.comment es el código de una expresión regular)
  const re = new RegExp("(" + COMMENT + ")|(\"\"\"[\\s\\S]*?\"\"\"|\"(?:\\\\.|[^\"\\\\\\n])*\"|'(?:\\\\.|[^'\\\\\\n])*'|`(?:\\\\.|[^`\\\\])*`)|(@\\w+)|(\\b\\d+(?:\\.\\d+)?[dDfFlL]?\\b)|([A-Za-z_$]\\w*)|([\\s\\S])", "g");
  let out = "", m;
  while ((m = re.exec(code))) {
    if (m[1]) out += '<span class="c">' + esc(m[1]) + "</span>";
    else if (m[2]) out += '<span class="s">' + esc(m[2]) + "</span>";
    else if (m[3]) out += '<span class="a">' + esc(m[3]) + "</span>";
    else if (m[4]) out += '<span class="nm">' + m[4] + "</span>";
    else if (m[5]) {
      if (KW.has(KW_CI ? m[5].toLowerCase() : m[5])) out += '<span class="k">' + m[5] + "</span>";
      else if (/^[A-Z]/.test(m[5]) && !/^[A-Z0-9_]+$/.test(m[5])) out += '<span class="t">' + m[5] + "</span>";
      else out += m[5];
    } else out += esc(m[6]);
  }
  return out;
}
function codeBox(code, label, outText, stdin) {
  let h = '<div class="codebox"><div class="codebar"><span>' + label + '</span><button class="copy" data-copy="' + esc(code) + '">Copiar</button></div><pre><code style="background:none;color:inherit;padding:0;font-size:inherit">' + highlight(code) + "</code></pre>";
  if (outText != null) {
    h += '<div class="out"><div class="codebar"><span>Salida</span></div>';
    if (stdin) h += '<div class="stdin">Entrada simulada: ' + esc(stdin.trim().split("\n").join("  ⏎  ")) + "</div>";
    h += "<pre>" + esc(outText.replace(/\n+$/, "")) + "</pre></div>";
  }
  return h + "</div>";
}

/* ---------- Editor, ejecución y calificación (servidor local) ---------- */
const tool = () => (HEALTH.tools || {})[LANG] || {};
const toolLabel = () => course.tool.name + (tool().version ? " " + tool().version : "");
// Descarga a demanda de la herramienta (java, csharp, go, ruby, php): botón + barra de progreso que consulta /api/install-status.
const INSTALLABLE = { java: 205, csharp: 290, go: 79, ruby: 17, php: 35 };
const INSTALL = {};
function installBox() {
  const mb = INSTALLABLE[LANG]; if (!mb) return "";
  if (!INSTALL[LANG]) { // tras recargar la página: si el servidor sigue instalando, reanuda la barra
    INSTALL[LANG] = { state: "idle" }; const l = LANG;
    api("install-status?lang=" + l).then(s => { if (s.state === "downloading" || s.state === "extracting") { INSTALL[l] = s; pollInstall(l); } }).catch(() => {});
  }
  const s = INSTALL[LANG] || {}, busy = s.state === "downloading" || s.state === "extracting";
  const bar = busy ? '<div style="height:10px;border:2px solid var(--line);border-radius:8px;overflow:hidden;margin:8px 0 4px"><div style="height:100%;width:' + Math.round((s.progress || 0) * 100) + '%;background:var(--good)"></div></div>' : "";
  const msg = s.state === "error" ? '<p class="hint" style="margin:6px 0 0">' + esc(s.message || "") + "</p>" : busy ? '<p class="hint" style="margin:0">' + esc(s.message || "") + (s.state === "downloading" && s.total_mb ? " " + esc(s.mb + " de " + s.total_mb + " MB") : "") + "</p>" : "";
  return '<div class="inst-box" data-lang="' + LANG + '" style="margin-top:10px"><button class="btn good small" data-install="' + LANG + '"' + (busy ? " disabled" : "") + ">" + (busy ? "Instalando..." : s.state === "error" ? "Reintentar instalación" : "Instalar " + esc(course.tool.name) + " (≈" + mb + " MB)") + "</button>" + bar + msg + "</div>";
}
async function pollInstall(lang) {
  if (INSTALL[lang] && INSTALL[lang].polling) return;
  INSTALL[lang] = Object.assign(INSTALL[lang] || {}, { polling: true });
  try {
    for (;;) {
      const s = await api("install-status?lang=" + lang);
      INSTALL[lang] = Object.assign(s, { polling: true });
      if (lang === LANG) document.querySelectorAll(".inst-box").forEach(b => { b.outerHTML = installBox(); });
      if (s.state === "done" || s.state === "error" || s.state === "idle") break;
      await new Promise(r => setTimeout(r, 1000));
    }
  } catch (e) { INSTALL[lang] = { state: "error", message: "Se perdió la conexión con el programa." }; }
  const fin = INSTALL[lang]; INSTALL[lang].polling = false;
  if (fin.state === "done") {
    try { HEALTH_P = null; HEALTH = await api("health"); delete INSTALL[lang]; renderChrome(); renderLangs(); route(); } catch (e) { location.reload(); }
  } else if (lang === LANG) document.querySelectorAll(".inst-box").forEach(b => { b.outerHTML = installBox(); });
}
document.addEventListener("click", async e => {
  const b = e.target.closest("[data-install]"); if (!b) return;
  const lang = b.dataset.install; INSTALL[lang] = { state: "downloading", progress: 0, message: "Empezando..." };
  document.querySelectorAll(".inst-box").forEach(x => { x.outerHTML = installBox(); });
  try { await api("install", { lang }); } catch (err) { INSTALL[lang] = { state: "error", message: "No pude iniciar la descarga." }; document.querySelectorAll(".inst-box").forEach(x => { x.outerHTML = installBox(); }); return; }
  pollInstall(lang);
});
const noToolHtml = () => '<div class="warn"><b>No encontré ' + esc(course.tool.name) + " en este equipo.</b> " + (INSTALLABLE[LANG] ? "Puedes descargarlo aquí con un clic (fuente oficial, se verifica antes de instalar) y seguir sin reiniciar." : md(course.tool.install[0]) + " Después reinicia el programa.") + " Mientras tanto puedes leer las lecciones y hacer los quizzes." + installBox() + "</div>";
function editorHtml(l) {
  const code = isBugStep() || isRefStep() ? bugCode(l) : state.drafts[l.id] != null ? state.drafts[l.id] : starterOf(l);
  return '<h3 style="font-size:17px;margin:16px 0 8px">Escribe tu código aquí</h3>' + (tool().ok ? "" : noToolHtml()) +
    '<div class="ed" id="ed"><div class="ed-gut" id="edGut" aria-hidden="true"></div><div class="ed-body"><pre class="ed-hl" id="edHl" aria-hidden="true"></pre><textarea class="ed-ta" id="edTa" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" aria-label="Editor de código ' + esc(course.name) + '" wrap="off">' + esc(code) + "</textarea></div></div>" +
    '<div class="ed-tools"><button class="btn blue" id="runBtn">▶ Ejecutar</button><button class="btn primary" id="gradeBtn">Calificar mi código</button><button class="btn small" id="exBtn"' + (l.challenge ? " hidden" : "") + ' title="Cargar el ejemplo de la lección como punto de partida">Partir del ejemplo</button><button class="btn small" id="resetBtn">Borrar todo</button><span class="edhint">Tab sangra · Esc y luego Tab para salir del editor</span></div>' +
    (course.noStdin ? "" : '<details class="sol" style="margin-top:10px"' + (l.solStdin ? " open" : "") + '><summary>Entrada del programa (' + esc(course.stdinLabel) + ')</summary><textarea class="stdin-ta" id="stdinTa" rows="3" spellcheck="false" aria-label="Entrada del programa" placeholder="Una línea por cada dato que lea tu programa">' + esc(l.solStdin || "") + "</textarea></details>") +
    '<div class="console" id="console" hidden></div><div class="result" id="result" hidden></div>' +
    (l.challenge ? "" : '<details class="sol" style="margin-top:12px"><summary>Salida de ejemplo (las pruebas usan además casos ocultos 🔒)</summary><div class="codebox"><div class="out" style="border-top:0"><div class="codebar"><span>Salida esperada</span></div>' + (l.solStdin ? '<div class="stdin">Entrada: ' + esc(l.solStdin.trim().split("\n").join("  ⏎  ")) + "</div>" : "") + "<pre>" + esc(l.solOut.replace(/\n+$/, "")) + "</pre></div></div></details>");
}
const starterOf = l => (l.challenge && l.challenge.starter) || course.starter;   // los desafíos traen su propio código inicial
const isBugStep = () => !!(P && P.steps[P.i] && P.steps[P.i].t === "bug");
const isRefStep = () => !!(P && P.steps[P.i] && P.steps[P.i].t === "refactor");
const gidOf = l => (isRefStep() ? "R" : "") + l.id;   // id calificable: el refactor se guarda como "R" + lección
const altStart = l => isRefStep() ? l.refactor.code : l.sabotage ? l.sabotage.code : "";
const bugKey = l => "aprende." + (isRefStep() ? "ref." : "bug.") + LANG + "." + l.id;
function bugCode(l) { try { const v = localStorage.getItem(bugKey(l)); if (v != null) return v; } catch (e) {} return altStart(l); }
function saveBug(l, code) { try { localStorage.setItem(bugKey(l), code); } catch (e) {} }
function markSolutionViewed(l, why) {   // ver la solución (o el código saboteado) antes de aprobar: la misión vale la mitad
  if (!l || state.pass[l.id] || (state.answers[l.id] || {})[SOL_Q] === 1) return;
  (state.answers[l.id] = state.answers[l.id] || {})[SOL_Q] = 1;
  api("answer", { lang: LANG, lesson: l.id, q: SOL_Q, choice: 1 }).catch(() => {});
  toast(why || "Viste la solución: la misión de esta lección valdrá la mitad.", "info"); renderChrome();
}
function initEditor(l) {
  const bug = isBugStep() || isRefStep(), gid = gidOf(l);
  const ta = $("#edTa"); if (!ta) return;
  const hl = $("#edHl"), gut = $("#edGut");
  const sync = () => { hl.scrollTop = ta.scrollTop; hl.scrollLeft = ta.scrollLeft; gut.scrollTop = ta.scrollTop; };
  const paint = () => {
    hl.innerHTML = highlight(ta.value) + "\n ";
    const n = ta.value.split("\n").length;
    let g = ""; for (let i = 1; i <= n; i++) g += "<div>" + i + "</div>"; gut.innerHTML = g;
    sync();
  };
  let timer;
  const flush = () => { clearTimeout(timer); if (bug) saveBug(l, ta.value); else api("draft", { lang: LANG, lesson: l.id, code: ta.value }).catch(() => {}); };
  ta.addEventListener("input", () => { if (!bug) state.drafts[l.id] = ta.value; paint(); clearTimeout(timer); timer = setTimeout(flush, 600); });
  ta.addEventListener("scroll", sync);
  ta.addEventListener("blur", () => { delete ta.dataset.free; flush(); });
  const insert = txt => { ta.focus(); if (!document.execCommand || !document.execCommand("insertText", false, txt)) { ta.setRangeText(txt, ta.selectionStart, ta.selectionEnd, "end"); ta.dispatchEvent(new Event("input")); } };
  ta.addEventListener("keydown", e => {
    if (e.key === "Escape") { ta.dataset.free = "1"; return; }
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); $("#runBtn").click(); return; }
    if (e.key === "Tab" && !ta.dataset.free && !e.ctrlKey && !e.altKey && !e.metaKey) { e.preventDefault(); insert("    "); return; }
    if (e.key === "Enter" && !e.ctrlKey && !e.metaKey) {
      const v = ta.value, p = ta.selectionStart, ls = v.lastIndexOf("\n", p - 1) + 1;
      const indent = (v.slice(ls, p).match(/^[ \t]*/) || [""])[0];
      const before = v[p - 1], after = v[p];
      e.preventDefault();
      if (before === "{" && after === "}") insert("\n" + indent + "    \n" + indent);
      else insert("\n" + indent + (before === "{" ? "    " : ""));
      if (before === "{" && after === "}") { const q = ta.selectionStart - indent.length - 1; ta.setSelectionRange(q, q); }
    }
  });
  $("#resetBtn").onclick = () => { ta.value = bug ? altStart(l) : starterOf(l); if (!bug) state.drafts[l.id] = ta.value; flush(); paint(); ta.focus(); };
  if (bug) { $("#resetBtn").textContent = isRefStep() ? "Volver al código original" : "Volver al código saboteado"; $("#exBtn").hidden = true; }
  $("#exBtn").onclick = () => { ta.value = l.code; state.drafts[l.id] = ta.value; flush(); paint(); ta.focus(); };
  $("#runBtn").onclick = () => { sfx("tap"); runCode(l, ta.value, $("#stdinTa") ? $("#stdinTa").value : ""); };
  $("#gradeBtn").onclick = () => grade(l, ta.value);
  $("#console").addEventListener("click", e => { const b = e.target.closest("[data-line]"); if (b) jumpTo(ta, +b.dataset.line); });
  $("#result").addEventListener("click", e => { const b = e.target.closest("[data-line]"); if (b) jumpTo(ta, +b.dataset.line); });
  paint();
  if (state.results[gid]) renderResult(l, state.results[gid], false, true);
}
function jumpTo(ta, line) {
  const lines = ta.value.split("\n"); let start = 0;
  for (let i = 0; i < line - 1 && i < lines.length; i++) start += lines[i].length + 1;
  ta.focus(); ta.setSelectionRange(start, start + (lines[line - 1] || "").length);
  ta.scrollTop = Math.max(0, (line - 4) * 24.75);
}
function errList(errs, raw) {
  if (!errs || !errs.length) return raw ? '<pre class="con-err">' + esc(raw) + "</pre>" : "";
  return '<ul class="errs">' + errs.map(e => '<li><button class="ln" data-line="' + e.line + '" title="Ir a esa línea">Línea ' + e.line + "</button> " + esc(e.msg) + (e.code ? "<br><code>" + esc(e.code) + "</code>" : "") + (e.hint ? "<br><b>Tazo:</b> " + md(e.hint) : "") + "</li>").join("") + "</ul>";
}
async function runCode(l, code, stdin) {
  const box = $("#console"), btn = $("#runBtn");
  box.hidden = false; box.innerHTML = '<div class="con-h"><span class="spin"></span>' + (course.compiled ? "Compilando y ejecutando…" : "Ejecutando…") + "</div>";
  btn.disabled = true;
  try {
    await loadRunners();
    let r;
    if (window.LocalRun?.supports(LANG)) r = await LocalRun.run(LANG, code, stdin, l.setup || "");   // en el dispositivo, sin red
    else {
      try { r = await api("run", { lang: LANG, lesson: l.id, code, stdin }); }
      catch (e) { if (netErr(e) && course.preview) r = { compiled: true, stdout: "" }; else throw e; }   // la vista previa HTML/CSS no necesita servidor
    }
    if (r.no_tool) { box.innerHTML = noToolHtml(); return; }
    if (course.preview) {   // HTML y CSS: se dibuja la página en un marco aislado (sin scripts)
      box.innerHTML = '<div class="con-h good">Vista previa</div><iframe class="preview" sandbox title="Vista previa de tu página"></iframe>' +
        (r.stdout ? '<pre class="con-out">' + esc(r.stdout) + "</pre>" : "");
      box.querySelector("iframe").srcdoc = code;
      return;
    }
    if (!r.compiled) { box.innerHTML = '<div class="con-h bad">' + failWord() + "</div>" + errList(r.errors, r.raw); return; }
    const state_ = r.timeout ? "Se detuvo: pasó de 10 segundos (¿bucle infinito?)" : r.flooded ? "Se detuvo: imprimía sin parar" : r.exit === 0 ? "Terminó bien" : "Terminó con error";
    box.innerHTML = '<div class="con-h ' + (r.exit === 0 && !r.timeout && !r.flooded ? "good" : "bad") + '">' + state_ + " · " + r.ms + " ms</div>" +
      '<pre class="con-out">' + (r.stdout ? esc(r.stdout) : '<span class="muted">(sin salida)</span>') + "</pre>" +
      (r.stderr ? '<pre class="con-err">' + esc(r.stderr) + "</pre>" : "") + (r.hint ? '<div class="tip"><b>Pista de Tazo:</b> ' + md(r.hint) + "</div>" : "");
  } catch (e) { box.innerHTML = netErr(e) ? offlineWarn("Ejecutar " + course.tool.name) : '<div class="warn">No pude hablar con ' + srvWord() + ": " + esc(e.message) + "</div>"; }
  finally { btn.disabled = false; }
}
function ringSvg(score) {
  const col = score >= 70 ? "var(--good)" : score >= 40 ? "var(--gold-dark)" : "var(--bad)", r = 34, c = 2 * Math.PI * r;
  return '<svg class="ring" viewBox="0 0 84 84" role="img" aria-label="Puntaje ' + score + ' de 100"><circle cx="42" cy="42" r="' + r + '" fill="none" stroke="var(--line)" stroke-width="8"/><circle cx="42" cy="42" r="' + r + '" fill="none" stroke="' + col + '" stroke-width="8" stroke-linecap="round" stroke-dasharray="' + (c * score / 100) + " " + c + '" transform="rotate(-90 42 42)"/><text x="42" y="49" text-anchor="middle" font-size="22" fill="var(--ink)">' + score + "</text></svg>";
}
const failWord = () => course.compiled ? "No compila" : "Error de sintaxis";
function renderResult(l, r, pending, old) {
  const box = $("#result"); if (!box) return;
  box.hidden = false;
  if (pending) { box.innerHTML = '<div class="res-top"><div></div><div><div class="verdict mid">Calificando…</div><p class="res-sum"><span class="spin"></span>' + (course.compiled ? "Compilando tu código" : "Revisando tu código") + " y corriendo las pruebas.</p></div></div>"; return; }
  const score = r.score, cls = r.pass ? "ok" : score >= 40 ? "mid" : "no";
  const title = !r.compiled ? failWord() : r.pass ? (score >= 95 ? "¡Excelente!" : "¡Aprobado!") : score >= 50 ? "Casi lo logras" : "Sigue intentando";
  const okWord = course.compiled ? "compila" : "se ejecuta";
  const sum = !r.compiled ? "Corrige los errores marcados y vuelve a calificar." : r.pass ? "Tu código " + okWord + " y pasa todas las pruebas." : "Tu código " + okWord + ", pero algunas pruebas no pasaron. Mira las marcadas con ✗.";
  let h = '<div class="res-top">' + ringSvg(score) + '<div><div class="verdict ' + cls + '">' + title + '</div><p class="res-sum">' + sum + "</p></div></div>";
  if (!r.compiled) h += '<div class="res-h">' + (course.compiled ? "Errores del compilador" : "Errores de sintaxis") + "</div>" + errList(r.errors, r.raw);
  if (r.tests && r.tests.length) h += '<div class="res-h">Pruebas</div><ul class="chk">' + r.tests.map(t => '<li><span class="m ' + (t.ok ? "y" : "n") + '">' + (t.ok ? "✓" : "✗") + '</span><span>' + md(t.label) + (t.ok ? "" : (t.detail ? '<pre class="det">' + esc(t.detail) + "</pre>" : "")) + "</span></li>").join("") + "</ul>";
  if (r.checks && r.checks.length) h += '<div class="res-h">Estructura del código</div><ul class="chk">' + r.checks.map(c => '<li><span class="m ' + (c.ok ? "y" : "n") + '">' + (c.ok ? "✓" : "✗") + "</span><span>" + md(c.label) + "</span></li>").join("") + "</ul>";
  h += '<p class="src">' + (old ? "Último intento guardado. " : "") + (course.compiled ? "Compilado y ejecutado" : "Ejecutado") + " de verdad con " + esc(toolLabel()) + " en tu equipo" + (r.attempts ? " · intento " + r.attempts : "") + ".</p>";
  box.innerHTML = h;
}
const srvWord = () => Cloud.mode === "cloud" ? "el servidor" : "el servidor local";
const offlineWarn = (what, saved) => '<div class="warn"><b>' + what + " necesita conexión.</b> " + (Cloud.mode === "cloud" ? "Ahora mismo no hay internet. " : "No logro llegar al servidor local. ") + (saved ? "Tu código sigue guardado en este dispositivo: cuando vuelvas a estar en línea pulsa de nuevo el botón. " : "") + "Mientras tanto puedes seguir con las lecciones y usar «Ejecutar» en los lenguajes que corren en tu dispositivo (JavaScript, TypeScript, Python, SQL y HTML/CSS).</div>";
let RUNNERS_P = null;   // runners/index.js (WebAssembly en el dispositivo) se carga solo cuando hace falta
const loadRunners = () => RUNNERS_P = RUNNERS_P || new Promise(res => {
  if (window.LocalRun) return res();
  const sc = document.createElement("script"); sc.src = "runners/index.js"; sc.onload = sc.onerror = () => res(); document.head.appendChild(sc);
});
let grading = false;
async function grade(l, code) {
  if (grading) return;
  if (l.challenge) {
    const c = l.challenge;
    if (!chLeft(c)) { toast("Se acabó el tiempo del desafío.", "error"); return; }
    if (((state.attempts || {})[c.id] || 0) >= c.attempts) { toast("No te quedan intentos en este desafío.", "error"); return; }
  }
  const gid = l.challenge ? l.id : gidOf(l);
  const btn = $("#gradeBtn"); grading = true; btn.disabled = true; btn.textContent = "Calificando…";
  if (Cloud.mode === "cloud" && navigator.onLine === false) {
    $("#result").hidden = false; $("#result").innerHTML = offlineWarn("Calificar", true); grading = false; btn.disabled = false; btn.textContent = "Calificar mi código"; return;
  }
  renderResult(l, null, true);
  try {
    const r = await api("grade", { lang: LANG, lesson: gid, code });
    if (r.no_tool) { $("#result").innerHTML = noToolHtml(); return; }
    const bx = xpOf(), bw = doneWeeks();
    state.results[gid] = r; state.attempts[gid] = r.attempts;
    state.best = state.best || {}; if (r.compiled) state.best[gid] = Math.max(state.best[gid] || 0, r.score || 0);
    if (r.pass && !state.pass[gid]) { state.pass[gid] = true; touch(); confetti(); }
    sfx(r.pass ? "ok" : "bad");
    renderResult(l, r); renderChrome(); celebrate(bx, bw);
    if (P && $("#foot")) $("#foot").outerHTML = footHtml();
    if (!l.challenge) { const sb = $("#solbox"); if (sb) sb.outerHTML = solBox(l); const hb = $("#hintsbox"); if (hb) hb.outerHTML = hintsHtml(l); }
    if (l.challenge) { const cb = $("#chinfo"); if (cb) cb.outerHTML = challengeInfo(l.challenge); }
  } catch (e) {
    $("#result").innerHTML = netErr(e) ? offlineWarn("Calificar", true) : '<div class="warn">No pude hablar con ' + srvWord() + ": " + esc(e.message) + "</div>";
  } finally { grading = false; btn.disabled = false; btn.textContent = "Calificar mi código"; }
}

/* ---------- Navegación: barra superior, temario, panel y pestañas ---------- */
function done() { return course.lessons.filter(l => state.done[l.id]).length; }
function renderHud() {
  if (!course) return;
  const st = streakOf(), g = gems(), avg = courseAverage();
  $("#hud").innerHTML =
    '<span class="hp streak' + (st ? "" : " off") + '" title="' + (st ? st + " día(s) seguidos estudiando" : "Estudia hoy para iniciar tu racha") + '">' + FLAME + st + "</span>" +
    '<span class="hp gems" title="Gemas: ganas al sumar XP y al cumplir la meta diaria">' + IC.gem + g + "</span>" +
    '<a class="hp nota' + (avg.n ? (avg.avg >= 7 ? " ok" : " low") : " off") + '" href="#notas" title="Promedio de tus lecciones (sobre 10)">' + IC.book.replace("<svg", '<svg width="18" height="18"') + (avg.n ? fmtNota(avg.avg) : "–") + "</a>" +
    '<button class="hp goal" id="goalBtn" title="Meta diaria: ' + dailyXp() + " de " + goal() + ' XP" aria-label="Meta diaria: ' + dailyXp() + " de " + goal() + ' XP. Cambiar meta">' + goalRing() + "</button>";
}
function goalCard() {
  const g = goal(), d = dailyXp();
  return '<div class="card"><h3>Meta diaria</h3><div class="goalrow">' + goalRing() + "<div><b>" + Math.min(d, g) + " / " + g + " XP</b><span class=\"xpt\">" + (d >= g ? "¡Cumplida hoy! Tazo está orgulloso." : "Te faltan " + (g - d) + " XP hoy.") + "</span></div></div>" +
    '<div class="goal-pick" role="group" aria-label="Elegir meta diaria">' + [20, 50, 100].map(v => '<button data-goal="' + v + '" aria-pressed="' + (v === g) + '">' + v + " XP</button>").join("") + "</div></div>";
}
function gradeCard() {
  const avg = courseAverage();
  return '<div class="card"><h3>' + IC.book.replace("<svg", '<svg width="22" height="22" style="color:var(--accent)"') + 'Calificación</h3>' +
    (avg.n ? '<div class="gradebig ' + (avg.avg >= 7 ? "ok" : "low") + '">' + fmtNota(avg.avg) + '<small>/10</small></div><span class="xpt">Promedio de ' + avg.n + " lección(es) · " + avg.ok + " aprobada(s)</span>"
      : '<p class="hint">Aún no tienes notas. Completa tu primera lección.</p>') +
    '<p class="hint" style="margin-top:8px"><a href="#notas">Ver mi registro de notas</a></p></div>';
}
function rankCard() {
  const xp = xpOf(), ri = rankIdx(xp), lo = RANKS[ri][0], hi = RANKS[ri + 1] ? RANKS[ri + 1][0] : lo + 1;
  return '<div class="card"><h3>' + IC.trophy.replace("<svg", '<svg width="22" height="22" style="color:var(--gold)"') + 'Rango</h3><div class="rankname">' + esc(RANKS[ri][1]) + '</div><div class="xpbar"><i style="width:' + (RANKS[ri + 1] ? (xp - lo) / (hi - lo) * 100 : 100) + '%"></i></div><span class="xpt">' + xp + " XP" + (RANKS[ri + 1] ? " · faltan " + (hi - xp) + " para " + esc(RANKS[ri + 1][1]) : " · nivel máximo") + '</span><p class="hint" style="margin-top:8px"><a href="#trofeos">Ver trofeos y rangos</a></p></div>';
}
function rulesCard() {
  return '<div class="card"><h3>Cómo se gana XP</h3><ul class="xprules"><li><b>+10</b>Cada respuesta correcta</li><li><b>+20</b>Cada lección completada</li><li><b>+30</b>Cuando tu código pasa las pruebas</li><li><b>+50</b>Por terminar una semana</li></ul>' +
    '<details class="sol"><summary>Rutina diaria sugerida</summary><ul class="xprules"><li><b>20m</b>Leer la lección</li><li><b>30m</b>Escribir y modificar el ejemplo</li><li><b>40m</b>Resolver la misión sin mirar</li><li><b>10m</b>Repaso rápido</li></ul><p class="hint">Con 1 a 1,5 horas diarias completas una semana en 5 o 6 días.</p></details></div>';
}
const asideHtml = () => goalCard() + projectCard() + gradeCard() + rankCard() + rulesCard();
function renderChrome() {
  renderHud();
  const xp = xpOf(), ri = rankIdx(xp), lo = RANKS[ri][0], hi = RANKS[ri + 1] ? RANKS[ri + 1][0] : lo + 1;
  const cur = location.hash.slice(1).replace(/\/\w+$/, "") || "inicio";
  let h = '<div class="rankbox"><span class="xpt">Tu rango</span><div class="rankname" id="rank">' + esc(RANKS[ri][1]) + '</div><div class="xpbar" aria-hidden="true"><i id="xpBar" style="width:' + (RANKS[ri + 1] ? (xp - lo) / (hi - lo) * 100 : 100) + '%"></i></div><span class="xpt" id="xpText">' + xp + " XP" + (RANKS[ri + 1] ? " · faltan " + (hi - xp) : " · nivel máximo") + "</span></div>" +
    "<h2>Empezar</h2>" + navLink("inicio", "", "Camino de lecciones", cur) + navLink("preparacion", "", "Preparar tu equipo", cur) + navLink("trofeos", "", "Trofeos y rango", cur) + navLink("notas", "", "Mis calificaciones", cur) + navLink("liga", "", "Liga semanal", cur);
  course.weeks.forEach(w => {
    h += "<h2>Semana " + w.n + " · " + esc(w.title) + (weekDone(w.n) ? " ★" : "") + "</h2>";
    course.lessons.filter(l => l.week === w.n).forEach(l => { h += navLink(slug(l.id), l.id, l.title, cur, state.done[l.id]); });
  });
  h += "<h2>Más adelante</h2>" + navLink("idiomas", "", "Otros lenguajes", cur) + '<p class="hint" style="margin:18px 8px 0">Servidor local · ' + esc(tool().ok ? toolLabel() : "sin " + course.tool.name) + "<br>Base de datos: " + esc(HEALTH.db || "") + "</p>";
  $("#side").innerHTML = h;
  $("#aside").innerHTML = asideHtml();
  const tab = (href, icon, label) => '<a class="tab" href="#' + href + '"' + (cur === href ? ' aria-current="page"' : "") + ">" + icon + label + "</a>";
  $("#tabs").innerHTML = tab("inicio", IC.path, "Camino") + '<button class="tab" id="menuBtn" aria-expanded="false" aria-controls="side">' + IC.list + "Temario</button>" + (Cloud.mode === "cloud" ? tab("liga", IC.trophy, "Liga") : tab("trofeos", IC.trophy, "Trofeos")) + tab("notas", IC.book, "Notas") + tab("idiomas", IC.globe, "Lenguajes");
}
function navLink(hash, n, label, cur, ok) {
  return '<a class="nav-link" href="#' + hash + '"' + (cur === hash ? ' aria-current="page"' : "") + '><span class="n">' + (n || "·") + "</span><span>" + esc(label) + "</span>" + (ok ? '<span class="ck" aria-label="completada">' + IC.check + "</span>" : "") + "</a>";
}
function setMenu(open) {
  $("#side").classList.toggle("open", open); $("#scrim").hidden = !open;
  ["#menuBtn", "#sideBtn"].forEach(s => { const b = $(s); if (b) b.setAttribute("aria-expanded", String(open)); });
  if (open) { const cur = $("#side [aria-current='page']"); if (cur) cur.scrollIntoView({ block: "center" }); }
}
function renderLangs() {
  const all = HEALTH.languages || [{ id: "java", name: "Java", ready: true }];
  const cur = all.find(l => l.id === LANG) || { name: LANG };
  $("#langs").innerHTML = '<button class="langbtn" id="langBtn" aria-haspopup="dialog" aria-label="Lenguaje: ' + esc(cur.name) + '. Cambiar">' + mono(LANG) + "<span>" + esc(cur.name) + '</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>';
  $("#langDlg").innerHTML = '<div class="dlg-h"><h2>Elige un lenguaje</h2><form method="dialog"><button class="ib" aria-label="Cerrar">' + IC.close + "</button></form></div>" + langGrid(all) + '<p class="hint">Cada lenguaje guarda su propio progreso.</p>';
}
const langGrid = all => '<div class="langgrid">' + all.map(l => '<button class="lang" data-lang="' + esc(l.id) + '" ' + (l.ready ? 'aria-pressed="' + (l.id === LANG) + '"' : 'disabled') + ">" + mono(l.id) + "<b>" + esc(l.name) + "</b><span>" + (l.id === LANG ? "Estás aquí" : l.ready ? esc(l.area || "Disponible") : "Próximamente") + "</span></button>").join("") + "</div>";
function switchLang(id) {
  if (id === LANG) return;
  LANG = id; localStorage.setItem("aprende.lang", id);
  if (location.hash && location.hash !== "#inicio") history.replaceState(null, "", "#inicio");
  P = null; boot();
}

/* ---------- Vistas ---------- */
const OFFSETS = [0, 46, 72, 46, 0, -46, -72, -46];
function viewHome() {
  const next = course.lessons.find(l => !state.done[l.id]);
  const nextIdx = next ? course.lessons.indexOf(next) : course.lessons.length;
  let h = '<div class="course-head">' + langLogo() + '<div><div class="kicker">Curso de ' + esc(course.name) + "</div><h1>" + esc(course.headline) + '</h1><p class="hint">' + done() + " de " + course.lessons.length + " lecciones · " + (course.compiled ? "compilas y ejecutas " : "ejecutas ") + "de verdad en tu equipo.</p></div></div>" +
    (tool().ok ? "" : noToolHtml());
  let k = 0;
  course.weeks.forEach((w, wi) => {
    const ls = course.lessons.filter(l => l.week === w.n), wd = weekDone(w.n), open = weekOpen(w.n), ch = challengeOf(w.n);
    h += '<section class="unit" style="--u:' + BCOL[wi % 8] + ";--ud:" + BDARK[wi % 8] + '"><div class="unit-head"><span class="unit-wm" aria-hidden="true">' + w.n + '</span><div><div class="unit-k">Semana ' + w.n + (w.topic ? " · " + esc(w.topic) : "") + "</div><h2>" + esc(w.title) + "</h2><p>" + esc(w.goal) + '</p></div><a class="unit-trophy" href="#trofeos" title="Trofeo: ' + esc(w.badge) + (wd ? " (desbloqueado)" : "") + '" aria-label="Trofeo de la semana ' + w.n + ": " + esc(w.badge) + '">' + badge(wd, w.n, BCOL[wi % 8]) + '</a></div><div class="path"><svg class="trail" aria-hidden="true"></svg>';
    ls.forEach(l => {
      const x = OFFSETS[k % OFFSETS.length]; k++;
      const idx = course.lessons.indexOf(l), isDone = !!state.done[l.id], isCur = l === next && open, lock = !open || (!isDone && idx > nextIdx);
      const cls = isDone ? "s-done" : isCur ? "s-cur" : lock ? "s-lock" : "s-done";
      const icon = isDone ? IC.check : isCur ? IC.star : lock ? IC.lock : IC.star;
      h += '<div class="prow" style="--x:' + x + 'px">' + (isCur ? '<div class="start-tip">' + (done() ? "Continuar" : "Empezar") + "</div>" : "") +
        '<a class="pnode ' + cls + '" href="#' + slug(l.id) + '" aria-label="Lección ' + l.id + ": " + esc(l.title) + (isDone ? " (completada)" : isCur ? " (actual)" : lock ? " (sugerido más adelante)" : "") + '">' + icon +
        (state.pass[l.id] ? '<span class="crown" title="Código aprobado">' + IC.code + "</span>" : "") + "</a>" +
        '<span class="plabel"><b>' + l.id + "</b>" + esc(l.title) + "</span>" +
        (isCur ? '<div class="pmascot ' + (x > 0 ? "l" : "r") + '">' + mascot() + "</div>" : "") + "</div>";
    });
    const x = OFFSETS[k % OFFSETS.length]; k++;
    const chHref = ch ? "#desafio-" + w.n : "#trofeos";
    h += '<div class="prow" style="--x:' + x + 'px"><a class="pnode chest' + (wd ? "" : " s-lock") + '" href="' + chHref + '" aria-label="' + (ch ? "Desafío de la semana " + w.n : "Trofeo semana " + w.n) + (wd ? " superado" : "") + '">' + IC.trophy + '</a><span class="plabel">' + (ch ? "<b>Desafío</b>" + esc(ch.title) : esc(w.badge)) + "</span></div>" +
      (open ? "" : '<div class="wklock">' + IC.lock + "<div><b>Semana bloqueada.</b> Se abre con promedio ≥ 7 en la semana " + (w.n - 1) + " (vas en " + fmtNota(weekAvg(w.n - 1)) + "). Repite lecciones para subir tu nota.</div></div>") + "</div></section>";
  });
  if (!next) h += '<div class="card" style="text-align:center"><h3 style="justify-content:center">¡Curso completo!</h3><p>Eres ' + esc(RANKS[RANKS.length - 1][1]) + '. Prueba otro lenguaje.</p><a class="b3" href="#idiomas">Otros lenguajes</a></div>';
  return h + '<div class="m-only home-more">' + asideHtml() + "</div>";
}
function viewTrophies() {
  const xp = xpOf(), ri = rankIdx(xp);
  let h = '<div class="kicker">Tu colección</div><h1>Trofeos y rango</h1><p class="lead">Para ganar el trofeo de una semana (+50 XP) completa sus lecciones y supera su desafío con nota ≥ 8.</p><div class="trophies">';
  course.weeks.forEach((w, i) => {
    const on = weekDone(w.n);
    h += '<div class="trophy' + (on ? "" : " locked") + '">' + badge(on, w.n, BCOL[i % 8]) + "<b>" + esc(w.badge) + "</b><span>" + (on ? "¡Desbloqueado!" : "Semana " + w.n + " · " + esc(w.title)) + "</span></div>";
  });
  h += '</div><section class="block"><h2>Escalera de rangos</h2><ul class="ladder">';
  RANKS.forEach((r, i) => { h += '<li class="' + (i === ri ? "cur" : "") + '"><span>' + (i <= ri ? "✓" : "·") + "</span><span>" + r[1] + (i === ri ? " (tú estás aquí)" : "") + '</span><span class="xp">' + r[0] + " XP</span></li>"; });
  h += '</ul></section><div class="hero" style="margin-top:28px">' + mascot() + '<div class="bubble">Tienes <b>' + xp + " XP</b>, <b>" + gems() + "</b> gemas y una racha de <b>" + streakOf() + "</b> día(s). " + (streakOf() ? "No me dejes sin café: vuelve mañana." : "Haz una lección hoy y enciendo la racha.") + "</div></div>" +
    '<section class="block"><h2>Zona delicada</h2><p class="hint" style="margin-top:0">Borra todo el progreso de este curso de la base de datos (respuestas, misiones, borradores e intentos).</p><button class="btn small" id="wipeBtn">Reiniciar mi progreso</button></section>';
  return h;
}
function viewSetup() {
  const t = course.tool;
  const status = tool().ok ? '<div class="okbox"><b>' + esc(course.name) + " listo:</b> " + esc(toolLabel()) + " detectado. Todo preparado para ejecutar tu código.</div>" : noToolHtml();
  const others = (HEALTH.languages || []).filter(l => l.ready).map(l => {
    const s = (HEALTH.tools || {})[l.id] || {};
    return "<li><b>" + esc(l.name) + ":</b> " + (s.ok ? "listo" + (s.version ? " (versión " + esc(s.version) + ")" : "") : "falta su herramienta") + "</li>";
  }).join("");
  return '<div class="kicker">Tu equipo</div><h1>Cómo funciona este programa</h1><p class="lead">Es un servidor que corre en tu computadora (solo accesible desde ella). Ejecuta tu código de verdad y guarda tu progreso en una base de datos local.</p>' + status +
    '<section class="block"><h2>Qué hay detrás</h2><ul class="ideas">' +
    "<li><b>Servidor:</b> <code>python server.py</code> abre esta página en <code>http://localhost:" + esc(location.port) + "</code>. Para cerrarlo, <code>Ctrl + C</code> en su ventana.</li>" +
    "<li><b>Base de datos:</b> el archivo <code>" + esc(HEALTH.db || "data/aprende.db") + "</code> (SQLite). Guarda respuestas, misiones, borradores e intentos de cada lenguaje. Para un respaldo, copia ese archivo.</li>" +
    "<li><b>" + esc(course.name) + ":</b> " + md(t.what) + ", con límite de 10 segundos y de salida por ejecución.</li>" +
    "<li><b>Privacidad:</b> " + (Cloud.mode === "cloud" ? "tu progreso se guarda cifrado en tránsito (HTTPS) en el servidor de Bilsop Solutions; JavaScript, TypeScript, Python, SQL y HTML se ejecutan en tu propio dispositivo y el resto en un entorno aislado del servidor, sin acceso a internet." : "nada sale de tu computadora: el código, el progreso y las tipografías están en tu equipo.") + " Vidas, meta diaria, gemas, sonido y tema se guardan " + (Cloud.mode === "cloud" ? "en tu cuenta" : "en la base de datos local") + ".</li><li><b>Autoría:</b> Hecho por Bilsop Solutions⁠​‌​​​​‌​​‌​​‌​​‌​‌​​‌‌​​​‌​‌​​‌‌​‌​​‌‌‌‌​‌​‌​​​​​​‌‌‌​‌​​​‌‌​‌‌‌​​‌‌​‌​‌​‌‌​​​‌‌​‌‌​​‌‌​​​‌‌​‌‌‌​​‌‌​‌​​​​‌‌​​‌‌​‌‌​​‌​​​​‌‌​‌​‌​​‌‌‌​​​​​‌‌‌​​​​‌‌​​​‌‌​‌‌​​‌​​​​‌‌‌​​​​‌‌​​​‌‌​‌‌​​‌​​⁠. © 2026, todos los derechos reservados.</li></ul></section>" +
    '<section class="block"><h2>Lenguajes en este equipo</h2><ul class="ideas">' + others + "</ul></section>" +
    '<section class="block"><h2>Si no tienes ' + esc(t.name) + '</h2><ol class="steps">' + t.install.map(x => "<li>" + md(x) + "</li>").join("") + "</ol>" + codeBox(t.check, "terminal") +
    '<p class="hint">' + md(t.tip) + "</p></section>" +
    (Cloud.mode === "cloud" ? '<section class="block"><h2>Tu cuenta</h2><p class="hint" style="margin-top:0">Sesión iniciada como <b>' + esc((Cloud.user || {}).email || "") + '</b>. Tu progreso se guarda en la nube y también en este dispositivo.</p><button class="b3 ghost" id="outBtn">Cerrar sesión</button></section>' : "") +
    '<div class="actions"><a class="b3" href="#' + slug(course.lessons[0].id) + '">Ir a la lección ' + course.lessons[0].id + "</a></div>";
}
function viewLangs() {
  const all = HEALTH.languages || [];
  return '<div class="kicker">Ruta fullstack</div><h1>Otros lenguajes</h1><p class="lead">Cada lenguaje es un curso propio con editor, calificador real y progreso separado en la misma base de datos. Toca uno para cambiar.</p>' +
    langGrid(all) +
    '<p class="hint">Orden sugerido para fullstack: JavaScript, HTML y CSS, SQL, y luego un lenguaje de backend (Python, Java, C#, PHP, Go o Ruby).</p>';
}
/* ---------- Variedad: predice la salida, pistas en 3 niveles y caza el bug ---------- */
const PREDICT_Q = 100;
const SOL_Q = 200;   // "vio la solución antes de aprobar" se guarda como la pregunta 200 (misma tabla, sin cambios en la BD)
const fmtNota = n => (Math.round(n * 10) / 10).toFixed(1).replace(".", ",");
/* Calificación de una lección sobre 10 (se aprueba con 7):
   · Preguntas (quiz + predice la salida): 3 puntos, proporcional a las acertadas.
   · Misión: 7 puntos × el puntaje de tu mejor intento. Si no la aprobaste, o viste la solución antes de aprobarla,
     cuenta la mitad. Las pistas no restan. */
function lessonGrade(l) {
  const a = state.answers[l.id] || {};
  const qs = l.quiz.map((q, i) => a[i] === q.correct); if (l.predict) qs.push(a[PREDICT_Q] === l.predict.correct);
  const qOk = qs.filter(Boolean).length, qPts = qs.length ? 3 * qOk / qs.length : 3;
  const best = (state.best || {})[l.id] || 0, passed = !!(state.pass || {})[l.id], viewed = a[SOL_Q] === 1;
  const hints = +(a[HINT_Q] || 0), hintCost = HINT_COST.slice(0, hints).reduce((x, y) => x + y, 0);
  const fails = Math.max(0, ((state.attempts || {})[l.id] || 0) - (passed ? 1 : 0));
  const tryCost = Math.min(1.5, 0.25 * Math.max(0, fails - 2));   // desde el 3.er intento fallido: −0,25 c/u (máx. −1,5)
  const mPts = Math.max(0, 7 * best / 100 * (passed && !viewed ? 1 : 0.5) - hintCost - tryCost);
  const started = !!state.done[l.id] || best > 0 || Object.keys(a).length > 0;
  const nota = Math.round((qPts + mPts) * 10) / 10;
  return { nota, qOk, qTotal: qs.length, best, passed, viewed, mPts, qPts, hints, hintCost, fails, tryCost,
           status: !started ? "pendiente" : nota >= 7 ? "aprobada" : "reprobada" };
}
function courseAverage() {
  const gs = course ? course.lessons.map(lessonGrade).filter(g => g.status !== "pendiente") : [];
  return { n: gs.length, ok: gs.filter(g => g.status === "aprobada").length, avg: gs.length ? gs.reduce((x, g) => x + g.nota, 0) / gs.length : 0 };
}   // la predicción se guarda como la "pregunta 100" del quiz (misma tabla, sin cambios en la BD)
const ORD = {};   // orden mezclado de las opciones de cada pregunta (se mantiene mientras no recargues)
function optsHtml(options, chosen, correct, sel, pre, grid, key) {
  let order = options.map((_, i) => i);
  if (key) { if (!ORD[key]) { ORD[key] = order.slice(); for (let i = order.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [ORD[key][i], ORD[key][j]] = [ORD[key][j], ORD[key][i]]; } } order = ORD[key]; }
  return '<div class="opts' + (grid ? " grid2" : "") + '">' + order.map((oi, pos) => { const o = options[oi];
    let cls = "";
    if (chosen != null) { if (oi === correct) cls = " ok"; else if (oi === chosen) cls = " no"; }
    else if (oi === sel) cls = " sel";
    return '<button class="opt' + (pre ? " popt" : "") + cls + '" data-o="' + oi + '"' + (chosen != null ? " disabled" : "") + ' aria-pressed="' + (oi === sel || oi === chosen) + '"><span class="l">' + (pos + 1) + "</span>" + (pre ? '<pre class="pout">' + esc(o) + "</pre>" : "<span>" + md(o) + "</span>") + "</button>";
  }).join("") + "</div>";
}
const fbLine = (ok, seed, why) => '<p class="fb"><b class="' + (ok ? "ok" : "no") + '">' + pick(ok ? GOOD : BAD, seed) + "</b> " + md(why) + "</p>";
function predictHtml(l, ans) {
  const p = l.predict; if (!p) return "";
  const chosen = ans[PREDICT_Q];
  return '<section class="block"><h2>Predice la salida<span class="pill">+10 XP</span></h2><p class="hint" style="margin-top:0">Antes de ejecutar nada: ¿qué imprime este código?' + (p.stdin ? " (entrada: " + esc(p.stdin.trim().split("\n").join(" ⏎ ")) + ")" : "") + "</p>" + codeBox(p.code, course.file) +
    '<div class="q" data-pq="1">' + optsHtml(p.options, chosen, p.correct, null, true, false, LANG + l.id + "p") + (chosen != null ? fbLine(chosen === p.correct, l.id + "p", p.why) : "") + "</div></section>";
}
const SOL_AFTER = 3;   // intentos calificados antes de poder ver la solución
const attemptsOf = l => (state.attempts || {})[l.id] || 0;
function solBox(l) {
  const need = SOL_AFTER - attemptsOf(l);
  if (!state.pass[l.id] && need > 0) return '<div class="solock" id="solbox">' + IC.lock + '<div><b>Solución bloqueada.</b> Se desbloquea tras ' + SOL_AFTER + ' intentos calificados (te ' + (need === 1 ? "falta 1" : "faltan " + need) + "). Lee los errores, usa las pistas y vuelve a intentar: así es como se aprende.</div></div>";
  return '<details class="sol solview" id="solbox"><summary>Ver una solución' + (state.pass[l.id] ? "" : " (la misión valdrá la mitad)") + "</summary>" + codeBox(l.solution, course.solFile, l.solOut, l.solStdin) + "</details>";
}
const INCIDENT_Q = 101, DECIDE_Q = 102;   // diagnóstico de incidente y criterio técnico (misma tabla de respuestas)
const REF_XP = 25;                        // refactor aprobado ("R" + id de la lección)
const HINT_Q = 201;                     // cuántas pistas vio (misma tabla de respuestas)
const HINT_COST = [0, 0.5, 1];          // costo de cada pista en puntos de la misión
const hintsSeen = l => +((state.answers[l.id] || {})[HINT_Q] || 0);
function hintsHtml(l) {
  if (!l.hints || !l.hints.length) return "";
  if (!attemptsOf(l) && !state.pass[l.id]) return '<div class="hints" id="hintsbox"><div class="solock small">' + IC.lock + "<div>Las pistas se desbloquean tras tu primer intento. ¡Primero inténtalo!</div></div></div>";
  const seen = hintsSeen(l), n = l.hints.length;
  const btn = seen < n ? '<button class="btn small" id="hintBtn">Ver pista ' + (seen + 1) + " de " + n + (HINT_COST[seen] ? " (−" + fmtNota(HINT_COST[seen]) + " en la misión)" : " (gratis)") + "</button>" : "";
  return '<div class="hints" id="hintsbox">' + l.hints.slice(0, seen).map((x, i) => '<div class="tip"><b>Pista ' + (i + 1) + ":</b> " + md(x) + "</div>").join("") + btn + "</div>";
}
function sabotageHtml(l, inStep) {
  const s = l.sabotage; if (!s) return "";
  return (inStep ? "" : '<section class="block"><h2>Caza el bug<span class="pill">reto</span></h2>') + '<div class="callout bug" style="margin:0"><b class="h"><i>!</i>Alguien saboteó la solución</b>' + md(s.story) +
    " Tiene <b>" + s.bugs + " error" + (s.bugs > 1 ? "es" : "") + "</b>.</div>" +
    '<div class="actions" style="margin-top:14px"><button class="btn primary" id="bugBtn">Cargar el código saboteado en mi editor</button></div><p class="hint">Se reemplaza lo que tengas en el editor. Arréglalo y pulsa <b>Calificar</b>: si pasa las pruebas, cazaste todos los bugs.</p>' + (inStep ? "" : "</section>");
}
const callouts = l => '<div class="callouts"><div class="callout fact"><b class="h"><i>★</i>Dato curioso</b>' + md(l.dato) + '</div><div class="callout bug"><b class="h"><i>!</i>Error clásico</b>' + md(l.bug) + "</div></div>";
/* Modo repaso: la lección completa en una sola página */
function viewLesson(l) {
  const w = course.weeks.find(x => x.n === l.week);
  const i = course.lessons.indexOf(l), prev = course.lessons[i - 1], next = course.lessons[i + 1];
  const ans = state.answers[l.id] || {};
  let h = '<div class="repaso-bar"><a class="btn small" href="#inicio">← Camino</a><a class="b3 blue" href="#' + slug(l.id) + '">Hacer como lección</a></div>' +
    '<div class="kicker">Repaso · Semana ' + w.n + " · " + esc(w.title) + " · Lección " + l.id + "</div><h1>" + esc(l.title) + "</h1>" +
    '<div class="hero">' + mascot() + '<div class="bubble">' + md(l.hook) + "</div></div>" +
    '<section class="block"><h2>Lo que necesitas saber</h2><ul class="ideas">' + l.ideas.map(x => "<li>" + md(x) + "</li>").join("") + "</ul></section>" +
    '<section class="block">' + callouts(l) + "</section>" +
    '<section class="block"><h2>Míralo en acción</h2>' + codeBox(l.code, course.file, l.out, l.stdin) + '<p class="hint">Escríbelo a mano, ejecútalo y rómpelo a propósito: cambia valores y mira qué explota.</p></section>' +
    predictHtml(l, ans) +
    '<section class="block"><h2>Tu misión<span class="pill">+30 XP si aprueba</span></h2><div class="exercise"><p>' + md(l.exercise) + "</p>" + editorHtml(l) + hintsHtml(l) + solBox(l) + "</div></section>" +
    sabotageHtml(l) + pillarsReview(l, ans) +
    '<section class="block"><h2>Prueba rápida<span class="pill">+10 XP c/u</span></h2>' +
    l.quiz.map((q, qi) => { const chosen = ans[qi]; return '<div class="q" data-q="' + qi + '"><p class="t">' + md(q.q) + "</p>" + optsHtml(q.options, chosen, q.correct, null, false, false, LANG + l.id + "q" + qi) + (chosen != null ? fbLine(chosen === q.correct, l.id + qi, q.why) : "") + "</div>"; }).join("") + "</section>" +
    '<div class="actions"><button class="btn ' + (state.done[l.id] ? "done" : "primary") + '" id="doneBtn">' + (state.done[l.id] ? "✓ Lección completada" : "Marcar como completada (+20 XP)") + "</button>" +
    (prev ? '<a class="btn" href="#' + slug(prev.id) + '/repaso">← ' + esc(prev.title) + "</a>" : "") +
    (next ? '<a class="btn" href="#' + slug(next.id) + '/repaso">' + esc(next.title) + " →</a>" : "") + "</div>";
  return h;
}

/* ---------- Lección paso a paso ---------- */
let P = null;   // { l, steps, i, sel, startXp }
function buildSteps(l) {
  const s = [{ t: "learn" }, { t: "facts" }, { t: "example" }];
  if (l.predict) s.push({ t: "predict" });
  l.quiz.forEach((q, qi) => s.push({ t: "quiz", qi }));
  if (l.decide) s.push({ t: "decide" });
  s.push({ t: "mission" });
  if (l.sabotage) s.push({ t: "bug" });
  if (l.incident) s.push({ t: "incident" });
  if (l.refactor) s.push({ t: "refactor" });
  s.push({ t: "end" });
  return s;
}
const stepQ = st => st.t === "quiz" ? [st.qi, P.l.quiz[st.qi]] : st.t === "predict" ? [PREDICT_Q, P.l.predict] :
  st.t === "incident" ? [INCIDENT_Q, P.l.incident] : st.t === "decide" ? [DECIDE_Q, P.l.decide] : null;
const qOf = (l, qi) => qi === PREDICT_Q ? l.predict : qi === INCIDENT_Q ? l.incident : qi === DECIDE_Q ? l.decide : l.quiz[qi];
function noLivesHtml() { return ""; }   // (las vidas se reemplazaron por la calificación)
function stepBody() {
  const l = P.l, st = P.steps[P.i], ans = state.answers[l.id] || {};
  const w = course.weeks.find(x => x.n === l.week);
  switch (st.t) {
    case "learn": return stype("learn", "Semana " + w.n + " · Lección " + l.id) + "<h1>" + esc(l.title) + '</h1><div class="hero">' + mascot("", "happy") + '<div class="bubble">' + md(l.hook) + '</div></div><h2 class="sub">Lo que necesitas saber</h2><ul class="ideas two">' + l.ideas.map(x => "<li>" + md(x) + "</li>").join("") + "</ul>";
    case "facts": return stype("facts", "Antes de seguir") + "<h1>Ojo con esto</h1>" + callouts(l) + '<div class="hero">' + mascot("", "wow") + '<div class="bubble">Guárdate el error clásico: te lo vas a encontrar en la misión.</div></div>';
    case "example": return stype("example", "Míralo en acción") + "<h1>Así se ve en código</h1>" + codeBox(l.code, course.file, l.out, l.stdin) + '<p class="hint">Lee cada línea y compárala con la salida. En la misión podrás partir de este ejemplo.</p>';
    case "predict": {
      const p = l.predict;
      return noLivesHtml() + stype("predict", "+10 XP") + '<div class="q" data-pq="1"><p class="t">¿Qué imprime este código?' + (p.stdin ? " (entrada: " + esc(p.stdin.trim().split("\n").join(" ⏎ ")) + ")" : "") + '</p><div class="pgrid"><div>' + codeBox(p.code, course.file) + "</div>" + optsHtml(p.options, ans[PREDICT_Q], p.correct, P.sel, true, false, LANG + l.id + "p") + "</div></div>";
    }
    case "quiz": {
      const q = l.quiz[st.qi], short = q.options.every(o => String(o).length <= 38);
      return noLivesHtml() + stype("quiz", "Pregunta " + (st.qi + 1) + " de " + l.quiz.length + " · +10 XP") + '<div class="q" data-q="' + st.qi + '"><p class="t">' + md(q.q) + "</p>" + optsHtml(q.options, ans[st.qi], q.correct, P.sel, false, short, LANG + l.id + "q" + st.qi) + "</div>";
    }
    case "mission": return stype("mission", "+30 XP si aprueba") + '<div class="mhead">' + mascot("", "think") + '<div><h1>Ahora te toca</h1><div class="exercise"><p>' + md(l.exercise) + "</p></div>" + pieceTag(l) + "</div></div>" + editorHtml(l) + hintsHtml(l) + solBox(l) + "";
    case "decide": return stype("decide", (l.decide.kind === "edge" ? "Casos límite" : "Trade-off") + " · +10 XP") + decideBody(l, ans, P.sel);
    case "incident": return stype("incident", "Diagnostica la causa raíz · +10 XP") + incidentBody(l, ans, P.sel);
    case "refactor": return stype("refactor", "+" + REF_XP + " XP si aprueba") + '<div class="mhead">' + mascot("", "think") + "<div><h1>Refactoriza sin romper nada</h1>" + refactorIntro(l) + "</div></div>" + editorHtml(l);
    case "bug": return stype("bug", "Reto extra") + '<div class="mhead">' + mascot("", "think") + "<div><h1>Caza el bug</h1>" + sabotageHtml(l, true) + "</div></div>" + editorHtml(l);
    case "end": {
      const gain = Math.max(0, xpOf() - P.startXp), qs = l.quiz.map((q, qi) => ans[qi] === q.correct);
      if (l.predict) qs.push(ans[PREDICT_Q] === l.predict.correct);
      const g = goal(), d = dailyXp(), gr = lessonGrade(l);
      return stype('end', 'Fin de la lección') + '<div class="end">' + mascot('', 'party') + "<h1>¡Lección completada!</h1><p class=\"lead\">" + esc(l.title) + "</p>" +
        '<div class="tiles"><div class="tile" style="--tc:var(--gold);--tl:#3b2600;--tv:var(--gold-text)"><span>XP ganado</span><b>+' + gain + '</b></div><div class="tile" style="--tc:' + (gr.nota >= 7 ? "var(--good)" : "var(--bad)") + ';--tl:#fff;--tv:' + (gr.nota >= 7 ? "var(--good)" : "var(--bad)") + '"><span>Nota</span><b>' + fmtNota(gr.nota) + '<small>/10</small></b></div><div class="tile" style="--tc:var(--accent);--tl:var(--on-accent);--tv:var(--accent-text)"><span>Racha</span><b>' + FLAME + streakOf() + "</b></div></div>" +
        '<div class="card goalbar"><h3>Meta diaria</h3><div class="xpbar"><i style="width:' + Math.min(100, d / g * 100) + '%"></i></div><span class="xpt">' + Math.min(d, g) + " / " + g + " XP" + (d >= g ? " · ¡cumplida!" : "") + "</span></div>" +
        gradeBreakdown(gr) + "</div>";
    }
  }
  return "";
}
const foot = (cls, main, left) => '<div class="ply-foot ' + cls + '" id="foot"><div class="foot-in"><div class="foot-left">' + left + "</div>" + main + "</div></div>";
function footHtml() {
  const l = P.l, st = P.steps[P.i], sq = stepQ(st);
  if (sq) {
    const [qi, q] = sq, chosen = (state.answers[l.id] || {})[qi];
    if (chosen == null) return foot("", '<button class="b3 big" id="checkBtn"' + (P.sel == null ? " disabled" : "") + ">Comprobar</button>", '<button class="b3 ghost" id="skipBtn">Saltar</button>');
    const ok = chosen === q.correct;
    return foot(ok ? "ok" : "no", '<button class="b3 big ' + (ok ? "good" : "bad") + '" id="nextBtn">Continuar</button>',
      '<div class="fb-msg" role="status"><span class="fb-ic">' + mascot("", ok ? "happy" : "sad") + "</span><div><b>" + pick(ok ? GOOD : BAD, l.id + qi) + "</b>" + (ok ? "" : '<span class="fb-ans">La correcta era: ' + esc(String(q.options[q.correct]).replace(/`/g, "")) + ".</span>") + "<p>" + md(q.why) + "</p></div></div>");
  }
  if (st.t === "end") {
    const next = course.lessons[course.lessons.indexOf(l) + 1];
    return foot("col", next ? '<a class="b3 big" href="#' + slug(next.id) + '">Siguiente lección</a>' : '<a class="b3 big" href="#inicio">Volver al camino</a>', '<a class="b3 ghost" href="#inicio">Camino</a><a class="b3 ghost" href="#' + slug(l.id) + '/repaso">Repaso</a>');
  }
  if (st.t === "mission" || st.t === "bug" || st.t === "refactor") {
    const passed = state.pass[gidOf(l)];
    return foot(passed ? "ok" : "col", '<button class="b3 big' + (passed ? " good" : "") + '" id="nextBtn">' + (passed ? "Continuar" : "Seguir sin aprobar") + "</button>",
      passed ? '<div class="fb-msg"><span class="fb-ic">' + mascot("", "party") + "</span><div><b>¡Misión aprobada!</b><p>Tu código pasa las pruebas.</p></div></div>" : '<span class="foot-note">' + (st.t === "refactor" ? "Bonus de +" + REF_XP + " XP: no cambia tu nota. Puedes volver cuando quieras." : "La misión vale 7 de los 10 puntos de tu nota. Califícala antes de seguir.") + "</span>");
  }
  return foot("", '<button class="b3 big" id="nextBtn">Continuar</button>', P.i === 0 ? '<a class="b3 ghost" href="#' + slug(l.id) + '/repaso">' + IC.book.replace("<svg", '<svg width="18" height="18"') + "Lección completa</a>" : '<button class="b3 ghost" id="backBtn">Atrás</button>');
}
function viewStep() {
  const n = P.steps.length - 1, pct = Math.round(P.i / n * 100);
  return '<div class="ply-top"><a class="ply-x" href="#inicio" aria-label="Salir de la lección">' + IC.close + '</a><div class="ply-bar" role="progressbar" aria-label="Progreso de la lección" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + pct + '"><i style="width:' + pct + '%"></i></div><span class="ply-grade" title="Nota de la lección hasta ahora">' + IC.book.replace("<svg", '<svg width="16" height="16"') + fmtNota(lessonGrade(P.l).nota) + "</span></div>" +
    '<div class="ply s-' + P.steps[P.i].t + '" style="--sc:' + STEP[P.steps[P.i].t][1] + '"><div class="ply-in">' + stepBody() + '</div>' + "</div>" + footHtml();
}
function goStep(i) { location.hash = slug(P.l.id) + (i > 0 ? "/" + i : ""); }
function gradeBreakdown(gr) {
  const m = gr.passed ? (gr.viewed ? "aprobada después de ver la solución (vale la mitad)" : "aprobada con " + gr.best + " puntos") : gr.best ? "sin aprobar: cuenta la mitad de tu mejor intento (" + gr.best + ")" : "sin aprobar";
  return '<div class="card gradebox"><h3>Tu calificación: ' + (gr.nota >= 7 ? "aprobada ✓" : "por debajo de 7") + '</h3><ul class="xprules">' +
    "<li><b>" + fmtNota(gr.qPts) + "/3</b>Preguntas: " + gr.qOk + " de " + gr.qTotal + " correctas</li>" +
    "<li><b>" + fmtNota(gr.mPts) + "/7</b>Misión " + m + (gr.hintCost ? " · pistas −" + fmtNota(gr.hintCost) : "") + (gr.tryCost ? " · intentos −" + fmtNota(gr.tryCost) : "") + "</li></ul>" +
    (gr.nota < 10 ? '<p class="hint">Puedes volver a esta lección cuando quieras para subir tu nota.</p>' : "") + "</div>";
}
function finishLesson(l) {
  if (state.done[l.id]) return;
  const bx = xpOf(), bw = doneWeeks();
  state.done[l.id] = true; touch();
  api("done", { lang: LANG, lesson: l.id, value: true }).catch(() => {});
  confetti(); sfx("win"); celebrate(bx, bw);
}
function answer(l, qi, oi) {
  const bx = xpOf(), bw = doneWeeks();
  (state.answers[l.id] = state.answers[l.id] || {})[qi] = oi; touch();
  api("answer", { lang: LANG, lesson: l.id, q: qi, choice: oi }).catch(() => {});
  const ok = oi === qOf(l, qi).correct;
  sfx(ok ? "ok" : "bad");
  celebrate(bx, bw);
  return ok;
}

/* Sendero que une los nodos del camino (se calcula tras pintar) */
function drawTrails() {
  document.querySelectorAll(".path").forEach(p => {
    const svg = p.querySelector(".trail"), r0 = p.getBoundingClientRect(), nodes = [...p.querySelectorAll(".pnode")];
    const pts = nodes.map(n => { const r = n.getBoundingClientRect(); return [r.left + r.width / 2 - r0.left, r.top + r.height / 2 - r0.top, n.classList.contains("s-lock")]; });
    svg.setAttribute("viewBox", "0 0 " + r0.width + " " + r0.height); svg.setAttribute("width", r0.width); svg.setAttribute("height", r0.height);
    let h = "";
    for (let i = 1; i < pts.length; i++) {
      const [x1, y1] = pts[i - 1], [x2, y2, lock] = pts[i], my = (y1 + y2) / 2;
      h += '<path d="M' + x1 + " " + y1 + "C" + x1 + " " + my + " " + x2 + " " + my + " " + x2 + " " + y2 + '" class="' + (lock ? "tl-lock" : "tl-on") + '"/>';
    }
    svg.innerHTML = h;
  });
}
let rzT; addEventListener("resize", () => { clearTimeout(rzT); rzT = setTimeout(drawTrails, 150); });
if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => drawTrails());

/* ---------- Router ---------- */
function viewGrades() {
  const avg = courseAverage(), chip = { aprobada: "Aprobada", reprobada: "Por mejorar", pendiente: "Pendiente" };
  let h = '<div class="kicker">Curso de ' + esc(course.name) + '</div><h1>Mis calificaciones</h1>' +
    '<div class="tiles"><div class="tile" style="--tc:var(--accent);--tl:var(--on-accent);--tv:var(--accent-text)"><span>Promedio</span><b>' + (avg.n ? fmtNota(avg.avg) : "–") + '<small>/10</small></b></div>' +
    '<div class="tile" style="--tc:var(--good);--tl:#fff;--tv:var(--good)"><span>Aprobadas</span><b>' + avg.ok + "/" + course.lessons.length + '</b></div>' +
    '<div class="tile" style="--tc:var(--gold);--tl:#3b2600;--tv:var(--gold-text)"><span>Con nota</span><b>' + avg.n + "/" + course.lessons.length + "</b></div></div>" +
    '<p class="hint">Cada lección se califica sobre 10 y se aprueba con 7: <b>3 puntos</b> las preguntas y <b>7 puntos</b> la misión (según tu mejor intento; vale la mitad si no la apruebas o si viste la solución antes). La 2.ª pista resta 0,5 y la 3.ª resta 1; desde el 3.er intento fallido cada uno resta 0,25. La semana siguiente se abre con promedio ≥ 7, y el trofeo exige superar el desafío de la semana.</p>';
  course.weeks.forEach(w => {
    h += '<section class="block"><h2>Semana ' + w.n + " · " + esc(w.title) + '</h2><div class="gtable" role="table">' +
      '<div class="gr gh" role="row"><span role="columnheader">Lección</span><span role="columnheader">Preguntas</span><span role="columnheader">Misión</span><span role="columnheader">Nota</span></div>';
    course.lessons.filter(l => l.week === w.n).forEach(l => {
      const g = lessonGrade(l), pend = g.status === "pendiente";
      const mis = pend ? "–" : g.passed ? "Aprobada · " + g.best + (g.viewed ? ' <span class="tagv" title="Vio la solución antes de aprobar">solución vista</span>' : "") : g.best ? "Sin aprobar · " + g.best : "Sin aprobar";
      h += '<a class="gr ' + g.status + '" role="row" href="#' + slug(l.id) + '"><span role="cell"><b>' + l.id + "</b> " + esc(l.title) + '</span><span role="cell">' + (pend ? "–" : g.qOk + "/" + g.qTotal) +
        '</span><span role="cell">' + mis + '</span><span role="cell" class="gn"><b>' + (pend ? "–" : fmtNota(g.nota)) + '</b><small>' + chip[g.status] + "</small></span></a>";
    });
    const ch = challengeOf(w.n);
    if (ch) { const tried = ((state.attempts || {})[ch.id] || 0) > 0 || (state.best || {})[ch.id] > 0, won = challengeWon(ch);
      h += '<a class="gr ' + (won ? "aprobada" : tried ? "reprobada" : "pendiente") + '" role="row" href="#desafio-' + w.n + '"><span role="cell"><b>🏆 Desafío</b> ' + esc(ch.title) + '</span><span role="cell">Jefe final</span><span role="cell">' + (won ? "Superado" : tried ? "No superado" : "–") + '</span><span role="cell" class="gn"><b>' + (tried ? fmtNota(challengeNota(ch)) : "–") + "</b><small>mín. " + fmtNota(ch.min_grade || 8) + "</small></span></a>"; }
    h += "</div></section>";
  });
  return h;
}
/* ---------- Liga semanal (en la nube): ranking por XP con ascensos y descensos ---------- */
function viewLeague() {
  if (Cloud.mode !== "cloud") return '<div class="kicker">Competencia</div><h1>Liga semanal</h1><div class="wklock big">' + IC.trophy + "<div>La liga funciona en la <b>versión en línea</b> (con cuenta): compites cada semana con otros alumnos por XP, y los mejores suben de liga (Bronce → Plata → Oro → Diamante).</div></div>";
  setTimeout(loadLeague, 0);
  return '<div class="kicker">Competencia · se reinicia cada lunes</div><h1>Liga semanal</h1><div id="league"><p class="lead"><span class="spin"></span> Cargando tu liga…</p></div>' +
    '<p class="hint">El XP de la semana suma todos tus lenguajes. Los 3 primeros suben de liga y los 3 últimos bajan. Puedes cambiar tu apodo o dejar de participar.</p>';
}
let LEAGUE_JS = null;
function loadLeagueJs() {
  return LEAGUE_JS || (LEAGUE_JS = new Promise((ok, no) => { const sc = document.createElement("script"); sc.src = "/league.js"; sc.onload = ok; sc.onerror = () => { LEAGUE_JS = null; no(new Error("No pude cargar la liga")); }; document.head.appendChild(sc); }));
}
async function loadLeague() {
  const box = $("#league"); if (!box) return;
  try {
    const [data] = await Promise.all([Cloud.league(LANG), loadLeagueJs()]);
    if (!$("#league")) return;
    League.render(box, data, { onAlias: () => League.aliasForm(box, data.alias, async (alias, hidden) => { await Cloud.setAlias(alias, hidden); loadLeague(); }, { onCancel: loadLeague }) });
  } catch (e) {
    box.innerHTML = netErr(e) ? offlineWarn("Ver la liga", true) : '<div class="warn">No pude cargar la liga: ' + esc(e.message) + "</div>";
  }
}
function viewWeekLocked(n) {
  return '<div class="kicker">Semana ' + n + '</div><h1>Esta semana todavía está cerrada</h1><div class="wklock big">' + IC.lock + "<div>Necesitas un <b>promedio de 7</b> en la semana " + (n - 1) + " (ahora: <b>" + fmtNota(weekAvg(n - 1)) + "</b>). Las lecciones sin hacer cuentan 0. Repite las que tengan nota baja: tu mejor resultado es el que vale.</div></div>" +
    '<div class="actions"><a class="b3 big" href="#notas">Ver mis notas</a><a class="b3 ghost" href="#inicio">Volver al camino</a></div>';
}
/* ---------- Desafío de la semana: cronometrado, con intentos limitados y sin ayudas ---------- */
let CH = null, CH_TIMER = 0;
const chKey = c => "aprende.ch." + LANG + "." + c.id;
const chStart = c => { try { return +localStorage.getItem(chKey(c)) || 0; } catch (e) { return 0; } };
const chLeft = c => chStart(c) ? Math.max(0, chStart(c) + c.minutes * 60000 - Date.now()) : c.minutes * 60000;
function challengeInfo(c) {
  const used = (state.attempts || {})[c.id] || 0, left = Math.max(0, c.attempts - used), won = challengeWon(c);
  return '<div class="chinfo" id="chinfo"><span><b id="chclock">' + fmtClock(chLeft(c)) + "</b>tiempo</span><span><b>" + left + "/" + c.attempts + "</b>intentos</span><span><b>" + (used ? fmtNota(challengeNota(c)) : "–") + "</b>mejor nota</span><span><b>" + fmtNota(c.min_grade || 8) + "</b>para el trofeo</span>" +
    (won ? '<p class="okline">🏆 ¡Desafío superado! Trofeo desbloqueado.</p>' : left === 0 || (chStart(c) && !chLeft(c)) ? '<p class="badline">Sin intentos o sin tiempo. Puedes reiniciar el desafío desde cero para volver a intentarlo (tu mejor nota se conserva).</p><button class="btn small" id="chReset">Reiniciar el desafío</button>' : "") + "</div>";
}
const fmtClock = ms => { const t = Math.ceil(ms / 1000); return Math.floor(t / 60) + ":" + String(t % 60).padStart(2, "0"); };
function viewChallenge(n) {
  const c = challengeOf(n); CH = null;
  if (!c) return "<h1>Esta semana no tiene desafío</h1>";
  if (!weekOpen(n)) return viewWeekLocked(n);
  const ls = course.lessons.filter(l => l.week === n), pend = ls.filter(l => !state.done[l.id]).length;
  let h = '<div class="kicker">Semana ' + n + " · Desafío</div><h1>" + esc(c.title) + "</h1>";
  if (pend) return h + '<div class="wklock big">' + IC.lock + "<div>Completa las " + pend + " lección(es) que faltan de esta semana para abrir el desafío.</div></div>";
  if (!chStart(c)) return h + '<div class="card chrules"><h3>Reglas del jefe final</h3><ul class="xprules"><li><b>' + c.minutes + " min</b>El reloj corre desde que empiezas</li><li><b>" + c.attempts + "</b>Intentos de calificación</li><li><b>0</b>Pistas y soluciones: estás solo</li><li><b>≥ " + fmtNota(c.min_grade || 8) + "</b>Nota para ganar el trofeo y +50 XP</li></ul><p class=\"hint\">Prepárate: lee bien el enunciado, prueba casos borde y califica cuando estés seguro.</p><button class=\"b3 big\" id=\"chStart\" data-ch=\"" + n + '">Comenzar desafío</button></div>';
  const lesson = { id: c.id, week: n, challenge: c, solStdin: c.stdin || "", solOut: "", hints: [], code: "", quiz: [] };
  CH = { c, lesson };
  return h + challengeInfo(c) + '<div class="exercise"><p>' + md(c.statement) + "</p></div>" + editorHtml(lesson);
}
function startChallengeTimer() {
  clearInterval(CH_TIMER);
  CH_TIMER = setInterval(() => {
    const el = $("#chclock"); if (!CH || !el) return clearInterval(CH_TIMER);
    const ms = chLeft(CH.c); el.textContent = fmtClock(ms); el.classList.toggle("urgent", ms < 120000);
    if (!ms) { clearInterval(CH_TIMER); const g = $("#gradeBtn"); if (g) g.disabled = true; $("#chinfo").outerHTML = challengeInfo(CH.c); toast("¡Se acabó el tiempo!", "error"); }
  }, 1000);
}
function route() {
  const hash = location.hash.slice(1) || "inicio";
  let html;
  const m = hash.match(LESSON_RE);
  const lesson = m && byId(m[1] + "." + m[2]);
  const playing = !!lesson && m[3] !== "repaso";
  document.body.classList.toggle("playing", playing);
  if (lesson && !weekOpen(lesson.week)) { P = null; document.body.classList.remove("playing"); html = viewWeekLocked(lesson.week); }
  else if (lesson && !playing) { P = null; html = viewLesson(lesson); }
  else if (lesson) {
    if (!P || P.l !== lesson) P = { l: lesson, steps: buildSteps(lesson), i: 0, sel: null, startXp: xpOf() };
    P.i = Math.min(Math.max(0, parseInt(m[3], 10) || 0), P.steps.length - 1); P.sel = null;
    if (P.steps[P.i].t === "end") finishLesson(lesson);
    if (P.steps[P.i].t === "bug") markSolutionViewed(lesson, "El código saboteado es casi la solución: como aún no apruebas la misión, valdrá la mitad.");
    html = viewStep();
  } else {
    P = null;
    if (hash === "preparacion") html = viewSetup();
    else if (hash === "idiomas") html = viewLangs();
    else if (hash === "trofeos") html = viewTrophies();
    else if (hash === "notas") html = viewGrades();
    else if (hash === "liga") html = viewLeague();
    else if (/^desafio-\d+$/.test(hash)) html = viewChallenge(+hash.split("-")[1]);
    else html = viewHome();
  }
  $("#page").innerHTML = html;
  if (lesson && weekOpen(lesson.week)) initEditor(lesson);
  if (CH) { initEditor(CH.lesson); startChallengeTimer(); }
  renderChrome();
  drawTrails();
  setMenu(false);
  window.scrollTo(0, 0);
}

function curLesson() { const mm = location.hash.slice(1).match(LESSON_RE); return mm && byId(mm[1] + "." + mm[2]); }
function rerender(l) { const y = window.scrollY; $("#page").innerHTML = viewLesson(l); initEditor(l); window.scrollTo(0, y); renderChrome(); }
function rerenderStep() { $(".ply-in").innerHTML = stepBody(); $("#foot").outerHTML = footHtml(); renderHud(); }
document.addEventListener("click", e => {
  const copy = e.target.closest(".copy");
  if (copy) {
    const txt = copy.dataset.copy;
    const ok = () => { copy.textContent = "Copiado"; setTimeout(() => copy.textContent = "Copiar", 1400); };
    try { navigator.clipboard.writeText(txt).then(ok, () => {}); } catch (err) {}
    return;
  }
  if (e.target.closest("#chStart")) {
    const c = challengeOf(+e.target.closest("#chStart").dataset.ch);
    try { localStorage.setItem(chKey(c), String(Date.now())); } catch (err) {}
    sfx("tap"); route(); return;
  }
  if (e.target.closest("#chReset")) {   // vuelve a empezar: nuevo tiempo; los intentos se cuentan desde el servidor
    const c = CH && CH.c; if (!c) return;
    try { localStorage.removeItem(chKey(c)); } catch (err) {}
    state.attempts[c.id] = 0; route(); return;
  }
  if (e.target.closest("#hintBtn")) {
    const l = curLesson() || (P && P.l), seen = hintsSeen(l);
    if (seen >= l.hints.length) return;
    (state.answers[l.id] = state.answers[l.id] || {})[HINT_Q] = seen + 1;
    api("answer", { lang: LANG, lesson: l.id, q: HINT_Q, choice: seen + 1 }).catch(() => {});
    sfx("tap"); $("#hintsbox").outerHTML = hintsHtml(l); renderChrome();
    return;
  }
  if (e.target.closest("#bugBtn")) {
    const l = curLesson() || (P && P.l), ta = $("#edTa");
    ta.value = l.sabotage.code; ta.dispatchEvent(new Event("input"));
    markSolutionViewed(l, "El código saboteado es casi la solución: como aún no apruebas la misión, valdrá la mitad.");
    $("#ed").scrollIntoView({ behavior: "smooth", block: "center" }); ta.focus();
    toast("Código saboteado cargado. ¡A cazar!", "info");
    return;
  }
  const opt = e.target.closest(".opt");
  if (opt && !opt.disabled) {
    const q = opt.closest(".q"), l = curLesson(), qi = q.dataset.pq ? PREDICT_Q : q.dataset.iq ? INCIDENT_Q : q.dataset.dq ? DECIDE_Q : +q.dataset.q, oi = +opt.dataset.o;
    if (P && opt.closest(".ply")) {   // en la lección: primero se elige, luego se comprueba
      P.sel = oi; sfx("tap");
      q.querySelectorAll(".opt").forEach(b => { const on = +b.dataset.o === oi; b.classList.toggle("sel", on); b.setAttribute("aria-pressed", String(on)); });
      const cb = $("#checkBtn"); if (cb) cb.disabled = false;
      return;
    }
    const ok = answer(l, qi, oi);
    rerender(l);
    if (!ok) toast("Sin XP esta vez. Lee la explicación y sigue.", "info");
    return;
  }
  if (e.target.closest("#checkBtn")) { const [qi] = stepQ(P.steps[P.i]); answer(P.l, qi, P.sel); P.sel = null; rerenderStep(); return; }
  if (e.target.closest("#nextBtn") || e.target.closest("#skipBtn")) { sfx("step"); goStep(P.i + 1); return; }
  if (e.target.closest("#backBtn")) { goStep(P.i - 1); return; }
  const gb = e.target.closest("[data-goal]");
  if (gb) { LS.set("goal", +gb.dataset.goal); sfx("tap"); renderChrome(); const dl = $("#goalDlg"); if (dl.open) dl.innerHTML = goalCard() + '<form method="dialog" style="margin-top:14px;text-align:right"><button class="b3">Listo</button></form>'; if (!P && (location.hash.slice(1) || "inicio") === "inicio") route(); return; }
  if (e.target.closest("#goalBtn")) { const dl = $("#goalDlg"); dl.innerHTML = goalCard() + '<form method="dialog" style="margin-top:14px;text-align:right"><button class="b3">Listo</button></form>'; if (dl.showModal) dl.showModal(); return; }
  if (e.target.closest("#sndBtn")) { LS.set("mute", !LS.get("mute", false)); applyPrefs(); sfx("tap"); return; }
  if (e.target.closest("#themeBtn")) { LS.set("theme", isDark() ? "light" : "dark"); applyPrefs(); return; }
  if (e.target.id === "doneBtn") {
    const l = curLesson(), bx = xpOf(), bw = doneWeeks();
    state.done[l.id] = !state.done[l.id];
    if (state.done[l.id]) { touch(); confetti(); sfx("win"); }
    api("done", { lang: LANG, lesson: l.id, value: !!state.done[l.id] }).catch(() => {});
    rerender(l);
    if (state.done[l.id]) celebrate(bx, bw);
    return;
  }
  if (e.target.id === "wipeBtn") {
    const b = e.target;
    if (b.dataset.sure !== "1") { b.dataset.sure = "1"; b.textContent = "¿Seguro? Pulsa otra vez para borrar todo"; return; }
    api("reset", { lang: LANG, confirm: "REINICIAR" }).then(boot).catch(err => toast("No se pudo reiniciar: " + err.message, "error"));
    return;
  }
  const lb = e.target.closest(".lang[data-lang]");
  if (lb && !lb.disabled) { const dl = $("#langDlg"); if (dl.open) dl.close(); sfx("tap"); switchLang(lb.dataset.lang); return; }
  if (e.target.closest("#langBtn")) { const dl = $("#langDlg"); if (dl.showModal) dl.showModal(); return; }
  if (e.target.closest("#menuBtn") || e.target.closest("#sideBtn")) { setMenu(!$("#side").classList.contains("open")); return; }
  if (e.target.id === "scrim") setMenu(false);
});
document.addEventListener("keydown", e => {
  if (e.key === "Escape" && $("#side").classList.contains("open")) { setMenu(false); return; }
  if (!P || e.ctrlKey || e.metaKey || e.altKey || /^(TEXTAREA|INPUT|SELECT)$/.test(e.target.tagName)) return;
  if (/^[1-4]$/.test(e.key)) { const b = document.querySelectorAll(".ply .opt")[+e.key - 1]; if (b && !b.disabled) b.click(); return; }
  if (e.key === "Enter" && !/^(BUTTON|A|SUMMARY)$/.test(e.target.tagName)) { const b = $("#checkBtn:not(:disabled)") || $("#nextBtn"); if (b) { e.preventDefault(); b.click(); } }
});
window.addEventListener("hashchange", route);
document.addEventListener("toggle", e => {   // abrir "Ver una solución" antes de aprobar baja la nota de la misión a la mitad
  const d = e.target; if (d.classList && d.classList.contains("solview") && d.open) markSolutionViewed(curLesson() || (P && P.l));
}, true);
setInterval(() => { if (course) renderHud(); }, 60000);   // la vida que regresa se ve sin recargar
const COURSES = {}; let HEALTH_P = null, INIT = null, PREFS_OK = false;

/* ---------- Cuenta (modo nube): entrar / registrarse ---------- */
function showAuth(note) {
  let a = $("#auth"); if (a) a.remove();
  a = document.createElement("div"); a.id = "auth"; a.className = "auth";
  let reg = false;
  const draw = () => {
    a.innerHTML = '<form class="auth-card" novalidate><div class="auth-brand"><img src="img/bilsop-mark.png" alt="" width="44" height="44"><div><b>Aprende <span style="color:var(--accent-text)">código</span></b><small>by Bilsop</small></div></div>' +
      '<div class="auth-tabs" role="tablist"><button type="button" role="tab" data-t="in" aria-selected="' + !reg + '">Entrar</button><button type="button" role="tab" data-t="up" aria-selected="' + reg + '">Crear cuenta</button></div>' +
      (reg ? '<label for="aName">Tu nombre</label><input id="aName" autocomplete="name" maxlength="60">' : "") +
      '<label for="aMail">Correo</label><input id="aMail" type="email" autocomplete="email" inputmode="email" required>' +
      '<label for="aPass">Contraseña</label><input id="aPass" type="password" autocomplete="' + (reg ? "new-password" : "current-password") + '" minlength="8" required>' +
      '<p class="auth-err" id="aErr" role="alert">' + esc(note || "") + '</p><button class="b3 big" id="aGo">' + (reg ? "Crear mi cuenta" : "Entrar") + '</button>' +
      '<p class="auth-note">' + (reg ? "Mínimo 8 caracteres. " : "") + "Tu progreso se guarda en tu cuenta y también funciona sin conexión.</p></form>";
    note = "";
  };
  draw(); document.body.appendChild(a);
  a.addEventListener("click", e => { const t = e.target.closest("[data-t]"); if (t) { reg = t.dataset.t === "up"; draw(); $("#aMail", a).focus(); } });
  a.addEventListener("submit", async e => {
    e.preventDefault();
    const mail = $("#aMail", a).value.trim(), pass = $("#aPass", a).value, name = reg ? $("#aName", a).value.trim() : "", err = $("#aErr", a), go = $("#aGo", a);
    if (!/^\S+@\S+\.\S+$/.test(mail)) { err.textContent = "Escribe un correo válido."; return; }
    if (pass.length < (reg ? 8 : 1)) { err.textContent = reg ? "La contraseña necesita al menos 8 caracteres." : "Escribe tu contraseña."; return; }
    go.disabled = true; go.textContent = "Un momento…"; err.textContent = "";
    try { reg ? await Cloud.register(mail, pass, name || mail.split("@")[0]) : await Cloud.login(mail, pass); a.remove(); boot(); }
    catch (x) {
      err.textContent = netErr(x) ? "Sin conexión: la primera vez necesitas internet para entrar." : x.status === 401 ? "Correo o contraseña incorrectos." : x.status === 409 ? "Ese correo ya tiene cuenta. Prueba a entrar." : x.message || "No pude entrar.";
      go.disabled = false; go.textContent = reg ? "Crear mi cuenta" : "Entrar";
    }
  });
  setTimeout(() => { const f = $("#aMail", a); if (f) f.focus(); }, 50);
}
function renderNet(st, pend) {
  const n = $("#net"); if (!n) return;
  const was = n.dataset.st; n.dataset.st = st;
  const show = Cloud.mode === "cloud" && (st === "offline" || st === "sync");
  n.className = "net" + (show ? " show " + st : "");
  n.lastChild.textContent = st === "sync" ? "Sincronizando…" : "Sin conexión" + (pend ? " · " + pend + " por enviar" : "");
  n.title = st === "sync" ? "Enviando tus cambios a la nube" : "Sigues aprendiendo: tus cambios se guardan aquí y se envían al volver la conexión";
  // (sin aviso al sincronizar: pasa tras cada respuesta y solo era ruido; el indicador solo aparece si hay un problema)
}
Cloud.onStatus(renderNet);
window.addEventListener("cloud-auth-lost", () => { PREFS_OK = false; showAuth("Tu sesión terminó. Entra de nuevo."); });
document.addEventListener("click", async e => {
  if (!e.target.closest("#outBtn")) return;
  await Cloud.logout(); PREFS = {}; PREFS_OK = false; course = null; Object.keys(COURSES).forEach(k => delete COURSES[k]);
  showAuth();
});
if ("serviceWorker" in navigator) addEventListener("load", () => navigator.serviceWorker.register("/sw.js").catch(() => {}));

async function boot() {
  await (INIT = INIT || Cloud.init());
  if (!Cloud.authed) { showAuth(); return; }
  if (!PREFS_OK) { await loadPrefs(); PREFS_OK = true; }
  applyPrefs(); renderNet(Cloud.status, Cloud.pending);
  try {
    // Rápido al cambiar de lenguaje: health se pide una sola vez y cada curso se guarda en memoria al abrirlo.
    const h = HEALTH.languages ? HEALTH : await (HEALTH_P = HEALTH_P || api("health").catch(e => { HEALTH_P = null; throw e; }));
    if (!(h.languages || []).some(l => l.id === LANG && l.ready)) { LANG = "java"; localStorage.removeItem("aprende.lang"); }
    const [c, st] = await Promise.all([COURSES[LANG] || (COURSES[LANG] = api("course?lang=" + LANG).catch(e => { delete COURSES[LANG]; throw e; })), api("state?lang=" + LANG)]);
    HEALTH = h; course = c;
    RANKS = c.ranks; KW_CI = !!c.keywordsCaseInsensitive;
    KW = new Set(c.keywords.split(/\s+/).map(k => KW_CI ? k.toLowerCase() : k));
    COMMENT = c.comment || "\\/\\/[^\\n]*|\\/\\*[\\s\\S]*?\\*\\/";
    document.title = "Aprende código · " + c.name + " desde cero";
    grading = false; P = null; applyAccent();
    state = { done: st.done, answers: st.answers, drafts: st.drafts, results: st.results, pass: st.passed, attempts: st.attempts, best: st.best, days: st.days };
  } catch (e) {
    $("#page").innerHTML = Cloud.mode === "cloud" ? '<h1>Sin conexión</h1><p class="lead">Aún no tengo una copia de este curso en tu dispositivo. Conéctate a internet una vez y quedará disponible sin conexión.</p>'
      : '<h1>No encuentro el servidor</h1><p class="lead">Esta página necesita el programa corriendo en tu computadora. Abre de nuevo <code>iniciar.bat</code> (Windows) o <code>iniciar.sh</code> (Mac y Linux) y recarga.</p>';
    return;
  }
  renderLangs(); route();
}
boot().then(() => (window.requestIdleCallback || setTimeout)(() => { if (course) loadRunners(); }));

/* ---------- Pilares de criterio técnico (docs/GUIA_PILARES.md) ---------- */
function pieceTag(l) {
  const p = l.piece; if (!p || !course.project) return "";
  return '<div class="piece' + (state.pass[l.id] ? " on" : "") + '"><b>🧩 Pieza del proyecto · ' + esc(p.layer) + ":</b> " + esc(p.name) + "<span>" + md(p.why) + "</span></div>";
}
function projectCard() {
  const pr = course && course.project; if (!pr) return "";
  const ls = course.lessons.filter(l => l.piece), got = ls.filter(l => state.pass[l.id]).length;
  return '<div class="card projcard"><h3>🧩 ' + esc(pr.name) + '</h3><p class="xpt">' + md(pr.goal) + '</p><div class="xpbar"><i style="width:' + (ls.length ? got / ls.length * 100 : 0) + '%"></i></div><span class="xpt">' + got + " de " + ls.length + " piezas · cada misión aprobada enciende una</span>" +
    pr.layers.map(ly => { const ps = ls.filter(l => l.piece.layer === ly); return ps.length ? '<div class="layer"><b>' + esc(ly) + "</b>" + ps.map(l => '<a href="#' + slug(l.id) + '" class="pc' + (state.pass[l.id] ? " on" : "") + '" title="' + esc(l.piece.name) + " (lección " + l.id + ')">' + esc(l.id) + "</a>").join("") + "</div>" : ""; }).join("") + "</div>";
}
function incidentBody(l, ans, sel, review) {
  const x = l.incident, chosen = ans[INCIDENT_Q];
  return '<div class="callout bug" style="margin:0 0 12px"><b class="h"><i>!</i>Reporte</b>' + md(x.story) + "</div>" +
    '<div class="codebox"><div class="out" style="border-top:0"><div class="codebar"><span>Registro del error</span></div><pre>' + esc(x.log) + "</pre></div></div>" + codeBox(x.code, course.file) +
    '<div class="q" data-iq="1"><p class="t">¿Cuál es la causa raíz?</p>' + optsHtml(x.options, chosen, x.correct, sel, false, false, LANG + l.id + "i") + (review && chosen != null ? fbLine(chosen === x.correct, l.id + "i", x.why) : "") + "</div>";
}
function decideBody(l, ans, sel, review) {
  const x = l.decide, chosen = ans[DECIDE_Q];
  return (x.code ? codeBox(x.code, course.file) : "") + '<div class="q" data-dq="1"><p class="t">' + md(x.q) + "</p>" + optsHtml(x.options, chosen, x.correct, sel, false, false, LANG + l.id + "d") + (review && chosen != null ? fbLine(chosen === x.correct, l.id + "d", x.why) : "") + "</div>";
}
function refactorIntro(l, review) {
  const r = l.refactor;
  return '<div class="callout fact" style="margin:0"><b class="h"><i>★</i>Funciona, pero da miedo tocarlo</b>' + md(r.story) + "</div>" +
    (r.smells.length ? '<p class="t" style="margin:12px 0 4px"><b>Olores que notó el equipo:</b></p><ul class="ideas">' + r.smells.map(x => "<li>" + md(x) + "</li>").join("") + "</ul>" : "") +
    '<p class="t" style="margin:12px 0 4px"><b>Para aprobar:</b> las pruebas de la misión deben seguir pasando (no rompas el comportamiento) y además:</p><ul class="ideas">' + r.goals.map(x => "<li>" + md(x) + "</li>").join("") + "</ul>" +
    '<p class="hint">' + (review ? "Hazlo en el modo lección (último paso)." : "El código original ya está en el editor. Sin solución ni pistas: tú decides cómo limpiarlo.") + "</p>";
}
function pillarsReview(l, ans) {
  let h = "";
  if (l.decide) h += '<section class="block"><h2>Criterio técnico<span class="pill">+10 XP</span></h2>' + decideBody(l, ans, null, true) + "</section>";
  if (l.incident) h += '<section class="block"><h2>Incidente en producción<span class="pill">+10 XP</span></h2>' + incidentBody(l, ans, null, true) + "</section>";
  if (l.refactor) h += '<section class="block"><h2>Código limpio<span class="pill">+' + REF_XP + " XP</span></h2>" + refactorIntro(l, true) + "</section>";
  return h;
}
