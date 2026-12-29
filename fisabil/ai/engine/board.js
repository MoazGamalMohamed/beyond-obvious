// board.js: the lecture board. Everything is a pure function of time t, so any frame can be drawn alone.
// Writing (formulas M`..`, Arabic A`..`) comes as glyph outlines from prep.py and is written stroke by stroke in reading order.
export const W = 1920, H = 1080, PI = Math.PI, TAU = 2 * PI;
export const K = { bg: '#0e181e', w: '#f4f1e6', y: '#ffd24a', c: '#5cc8ea', r: '#ff6a5c', g: '#86d98f', s: '#8ea3ae', p: '#c7a2ff', o: '#ffab5e', d: '#40545f', k: '#1a2830' };
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, u) => a + (b - a) * u, mix2 = (p, q, u) => [lerp(p[0], q[0], u), lerp(p[1], q[1], u)];
export const ss = (a, b, x) => { const u = cl((x - a) / (b - a || 1e-9)); return u * u * (3 - 2 * u); }, lin = (a, b, x) => cl((x - a) / (b - a || 1e-9));
export const io = u => { u = cl(u); return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; }, back = (u, s = 1.7) => { u = cl(u); return u ? 1 + (s + 1) * Math.pow(u - 1, 3) + s * Math.pow(u - 1, 2) : 0; };
export const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const h1 = n => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
export const n1 = (x, k = 0) => { x += k * 57.3; const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(h1(i), h1(i + 1), u) * 2 - 1; };
export const rgba = (c, a) => { const n = parseInt(c.slice(1), 16); return `rgba(${n >> 16},${n >> 8 & 255},${n & 255},${a})`; };

// ---------- context (swappable, so that a scene can be drawn on a layer of its own) ----------
export let g = null, T = 0, D = null, TL = null;                    // 2D context, time, written outlines, timeline
export const use = c => { const o = g; g = c; return o; }, setT = t => { T = t; }, setData = (d, tl) => { D = d; TL = tl; };
export const alpha = (a, f) => { if (a <= 0) return; const o = g.globalAlpha; g.globalAlpha = o * cl(a); f(); g.globalAlpha = o; };
export const at = (id, f = 0) => { const l = TL.lines[+id]; if (!l) throw new Error('no line ' + id); if (typeof f === 'string') return f === 'e' ? l.e : l.w[Math.min(+f.slice(1), l.w.length) - 1][0]; return l.s + (l.e - l.s) * f; };
export const q = (id, f = 0, d = .8, ez = io) => ez(lin(0, d, T - at(id, f)));                 // progress 0..1 that starts when line id is at share f (or at word 'w3')
export const on = (id, f = 0) => T >= at(id, f);
export const during = (a, b) => T >= at(a) && T < at(b, 'e');

// ---------- writing ----------
const P2 = [], LEN = []; const pth = i => { if (!P2[i]) { let s = D.P[i]; if (s[0] === 'A') s = s.slice(1); P2[i] = new Path2D(s); const e = document.createElementNS('http://www.w3.org/2000/svg', 'path'); e.setAttribute('d', s); LEN[i] = e.getTotalLength(); } return P2[i]; };
const flip = i => D.P[i][0] === 'A';                                 // font outlines have y upwards
export const spy = { on: 0, L: [], mute: 0 };                        // layout.js: the box of everything that is written, in picture coordinates; mute = draw without writing (over.js)
const watch = (it, x, y, z, o) => { let b = [1e9, 1e9, -1e9, -1e9]; const m = g.getTransform(), S = m.a && g.canvas.width / W; for (const q of it.g) { const r = D.B[q[0]], s = q[4] * z, f = flip(q[0]) ? -1 : 1, X = x + q[1] * z, Y = y + q[2] * z; for (const [u, v] of [[r[0], r[1]], [r[2], r[1]], [r[0], r[3]], [r[2], r[3]]]) { const a = X + u * s, c = Y + f * v * s, A = (m.a * a + m.c * c + m.e) / S, C = (m.b * a + m.d * c + m.f) / S; b = [Math.min(b[0], A), Math.min(b[1], C), Math.max(b[2], A), Math.max(b[3], C)]; } } spy.L.push([it, b, g.globalAlpha * (o.a ?? 1), o.p ?? 1, spy.key && [spy.key[0], spy.key[1], spy.key[2] / S, spy.key[3] / S]]); };
export function ink(it, x, y, z, o = {}) { if (spy.mute) return; if (spy.on && (o.p ?? 1) > 0 && it.g.length) watch(it, x, y, z, o);                            // it = item, x y = start of the baseline, z = size of one em in px
  const p = o.p ?? 1; if (p <= 0) return; const G = it.g, n = G.length, lag = Math.max(2.5, n * .18), old = g.globalAlpha, a0 = old * cl(o.a ?? 1); if (a0 <= 0) return;
  for (let i = 0; i < n + it.r.length; i++) {
    const R = i >= n ? it.r[i - n] : null; let u; if (p >= 1) u = 1; else { const k = R ? firstRight(it, R) : i; u = cl((p * (n + lag) - k) / lag); } if (u <= 0) continue;
    if (R) { g.globalAlpha = a0; g.fillStyle = R[4] || o.c || K.w; g.fillRect(x + R[0] * z, y + R[1] * z, R[2] * z * io(u), Math.max(1.6, R[3] * z)); continue; }
    const q = G[i], c = (!o.mono && q[3]) || o.c || K.w, s = q[4] * z; g.save(); g.translate(x + q[1] * z, y + q[2] * z); g.scale(s, flip(q[0]) ? -s : s); const P = pth(q[0]);
    if (u < 1) { const L = LEN[q[0]]; g.globalAlpha = a0; g.strokeStyle = c; g.lineWidth = 1.7 / s; g.lineJoin = 'round'; const m = cl(u / .72); g.setLineDash([L * m, L]); g.stroke(P); g.setLineDash([]); g.globalAlpha = a0 * ss(.45, 1, u); } else g.globalAlpha = a0;
    g.fillStyle = c; g.fill(P); if (o.b) { g.strokeStyle = c; g.lineWidth = o.b / s; g.lineJoin = 'round'; g.stroke(P); } g.restore();
  } g.globalAlpha = old;
}
const firstRight = (it, R) => { let k = 0; it.g.forEach((q, i) => { if (q[1] < R[0] + .02) k = i; }); return k; };
const get = (k, s) => { const it = D[k][s]; if (!it) throw new Error('not prepared: ' + k + ' ' + s); return it; };
export const M = s => ({ k: 'M', s: s.raw[0] }), A = s => ({ k: 'A', s: s.raw[0] });
// place of glyph i of a formula put at x,y with size z (for circles, underlines, strokes through a term)
export const spot = (m, x, y, z, i) => { const q = get(m.k, m.s).g[i]; return [x + q[1] * z, y + q[2] * z]; };
// box [x0, y0, x1, y1] round the glyphs i..j of a formula put at x,y (y downwards)
export const span = (m, x, y, z, i, j = i) => { const G = get(m.k, m.s).g; if (i < 0) i += G.length; let b = [1e9, 1e9, -1e9, -1e9]; for (let k = i; k <= (j < 0 ? G.length + j : j); k++) { const q = G[k], r = D.B[q[0]], s = q[4] * z, f = flip(q[0]) ? -1 : 1, X = x + q[1] * z, Y = y + q[2] * z; b = [Math.min(b[0], X + r[0] * s), Math.min(b[1], Y + Math.min(f * r[1], f * r[3]) * s), Math.max(b[2], X + r[2] * s), Math.max(b[3], Y + Math.max(f * r[1], f * r[3]) * s)]; } return b; };
export const wd = (m, z) => get(m.k, m.s).w * z;
// put(m, x, y, size, {p: progress, al: 'l'|'c'|'r', c: colour, a: alpha}); Arabic starts at the right by default
let SZ = {}; export const setSizes = t => { SZ = t; };                 // sizes.json of a lecture (made by grow.js): small writing that has room is written larger
export function put(m, x, y, z, o = {}) { const ky = m.k + '|' + m.s + '|' + Math.round(z); z = SZ[ky] ?? z; if (spy.on) { const T = g.getTransform(); spy.key = [ky, z, T.a * x + T.c * y + T.e, T.b * x + T.d * y + T.f]; } const r = put_(m, x, y, z, o); spy.key = null; return r; }
function put_(m, x, y, z, o) { const it = get(m.k, m.s), al = o.al ?? (m.k === 'A' ? 'r' : 'l'), w = it.w * z; const X = al === 'l' ? x : al === 'c' ? x - w / 2 : x - w; ink(it, X, y, z, o); return [X, X + w]; }
// a label that may lie on lines: a dark rim is drawn first, so the lines stop before the letters
export function lab(m, x, y, z, o = {}) { put(m, x, y, z, { ...o, c: '#111e25', mono: 1, b: o.rim ?? 16 }); return put(m, x, y, z, o); }
// a number that changes: digits taken from the formula font
const DG = {}; export const digits = { '0': 0 };
export function num(s, x, y, z, o = {}) { s = String(s).replace(/-/g, '−'); let w = 0; const it = [...s].map(ch => { const m = ch === '−' ? NUMS.minus : NUMS[ch]; const i = get('M', m.s); return i; }); const gap = .02; it.forEach(i => { w += i.w + gap; }); let X = (o.al ?? 'l') === 'l' ? x : o.al === 'c' ? x - w * z / 2 : x - w * z; it.forEach(i => { ink(i, X, y, z, o); X += (i.w + gap) * z; }); return w * z; }
export const NUMS = { '0': M`0`, '1': M`1`, '2': M`2`, '3': M`3`, '4': M`4`, '5': M`5`, '6': M`6`, '7': M`7`, '8': M`8`, '9': M`9`, '.': M`.`, minus: M`-`, '+': M`+`, '%': M`\%` };

// ---------- drawing ----------
export function line(P, o = {}) {                                     // P = [[x,y]...]; p draws only the first part of its length
  let p = o.p ?? 1; if (p <= 0 || P.length < 2) return; g.save(); g.strokeStyle = o.c || K.w; g.lineWidth = o.w ?? 4; g.lineJoin = g.lineCap = o.cap || 'round'; if (o.a != null) g.globalAlpha *= o.a; if (o.dash) g.setLineDash(o.dash); g.beginPath(); g.moveTo(...P[0]);
  if (p < 1) { let L = 0; const s = P.map((q, i) => i ? (L += Math.hypot(q[0] - P[i - 1][0], q[1] - P[i - 1][1])) : 0), e = L * p; for (let i = 1; i < P.length; i++) { if (s[i] <= e) g.lineTo(...P[i]); else { const u = (e - s[i - 1]) / (s[i] - s[i - 1] || 1); g.lineTo(...mix2(P[i - 1], P[i], u)); break; } } } else { for (let i = 1; i < P.length; i++) g.lineTo(...P[i]); if (o.close) g.closePath(); }
  if (o.glow) { g.save(); g.globalAlpha *= .22; g.lineWidth = (o.w ?? 4) * 3.4; g.stroke(); g.restore(); } if (o.fill && p >= 1) { g.fillStyle = o.fill; g.fill(); } g.stroke(); g.restore();
}
export function arrow(x0, y0, x1, y1, o = {}) { const p = o.p ?? 1; if (p <= 0) return; const X = lerp(x0, x1, p), Y = lerp(y0, y1, p), L = Math.hypot(X - x0, Y - y0), h = Math.min(o.h ?? 18, L * .6), a = Math.atan2(Y - y0, X - x0), w = o.w ?? 5; if (L < 1) return; line([[x0, y0], [X - Math.cos(a) * h * .8, Y - Math.sin(a) * h * .8]], { ...o, p: 1, cap: 'butt', w }); g.save(); if (o.a != null) g.globalAlpha *= o.a; g.fillStyle = o.c || K.w; g.beginPath(); g.moveTo(X, Y); g.lineTo(X - h * Math.cos(a - .42), Y - h * Math.sin(a - .42)); g.lineTo(X - h * Math.cos(a + .42), Y - h * Math.sin(a + .42)); g.fill(); g.restore(); }
export const dot = (x, y, r, c = K.w, o = {}) => { if (r <= 0) return; g.save(); if (o.a != null) g.globalAlpha *= o.a; if (o.glow) { const G = g.createRadialGradient(x, y, 0, x, y, r * o.glow); G.addColorStop(0, rgba(c, .55)); G.addColorStop(1, rgba(c, 0)); g.fillStyle = G; g.beginPath(); g.arc(x, y, r * o.glow, 0, TAU); g.fill(); } g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); g.restore(); };
export const ring = (x, y, r, o = {}) => line(Array.from({ length: 121 }, (_, i) => [x + r * Math.cos((o.a0 ?? 0) - i / 120 * (o.sw ?? TAU)), y + r * Math.sin((o.a0 ?? 0) - i / 120 * (o.sw ?? TAU))]), o);
export const arc = (x, y, r, a, b, o = {}) => { const n = Math.max(3, Math.ceil(Math.abs(b - a) * 14)); line(Array.from({ length: n + 1 }, (_, i) => { const t = lerp(a, b, i / n); return [x + r * Math.cos(t), y - r * Math.sin(t)]; }), o); };        // mathematical angle, y upwards
export const poly = (P, c, a = 1) => { g.save(); g.globalAlpha *= a; g.fillStyle = c; g.beginPath(); P.forEach((q, i) => i ? g.lineTo(...q) : g.moveTo(...q)); g.closePath(); g.fill(); g.restore(); };
export function rrect(x, y, w, h, r, c, o = {}) { g.save(); if (o.a != null) g.globalAlpha *= o.a; g.beginPath(); g.roundRect(x, y, w, h, r); if (c) { g.fillStyle = c; g.fill(); } if (o.s) { g.strokeStyle = o.s; g.lineWidth = o.w ?? 3; g.stroke(); } g.restore(); }
// plot frame: X(v), Y(v) map values to pixels
export function axes(x, y, w, h, r, o = {}) {
  const X = v => x + (v - r[0]) / (r[1] - r[0]) * w, Y = v => y + h - (v - r[2]) / (r[3] - r[2]) * h, p = o.p ?? 1, c = o.c || K.s;
  if (p > 0) { line([[x, y], [x, y + h], [x + w, y + h], [x + w, y], [x, y]], { c, w: 2.5, p }); alpha(ss(.6, 1, p), () => { (o.xt || []).forEach(([v, m]) => { line([[X(v), y + h], [X(v), y + h - 10]], { c, w: 2.5 }); m && put(m, X(v), y + h + 40, o.z ?? 32, { al: 'c', c: K.w }); }); (o.yt || []).forEach(([v, m]) => { line([[x, Y(v)], [x + 10, Y(v)]], { c, w: 2.5 }); m && put(m, x - 14, Y(v) + 11, o.z ?? 32, { al: 'r', c: K.w }); }); }); }
  return { X, Y };
}
export const clip = (x, y, w, h, f) => { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); f(); g.restore(); };
export const group = (x, y, s, f) => { g.save(); g.translate(x, y); g.scale(s, s); f(); g.restore(); };

// ---------- the slate ----------
let slate = null;
export function board() {
  if (!slate) { slate = document.createElement('canvas'); slate.width = g.canvas.width; slate.height = g.canvas.height; const c = slate.getContext('2d'), w = slate.width, h = slate.height, G = c.createRadialGradient(w * .5, h * .42, h * .1, w * .5, h * .5, h * 1.15); G.addColorStop(0, '#16262e'); G.addColorStop(.6, '#101c23'); G.addColorStop(1, '#0a1318'); c.fillStyle = G; c.fillRect(0, 0, w, h);
    const r = rng(7); c.lineCap = 'round'; for (let i = 0; i < 46; i++) { const x = r() * w, y = r() * h, l = (.1 + r() * .3) * w, a = -.25 + r() * .5; c.strokeStyle = `rgba(190,215,225,${.006 + r() * .009})`; c.lineWidth = (20 + r() * 90) * h / 1080; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + l * .5 * Math.cos(a), y + l * .5 * Math.sin(a) - 30, x + l * Math.cos(a), y + l * Math.sin(a)); c.stroke(); } }
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(slate, 0, 0); g.restore();
}
