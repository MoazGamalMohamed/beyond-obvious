// kit.js: what the pages of all lectures share: page head (logic chain + goal), writing on a cue, the goat's walk, small characters
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, rng, n1, back, num } from 'board';
export const N = m => B.D[m.k][m.s].g.length;
// write m at (x,y) when line id reaches share f
export const wr = (m, x, y, z, id, f = 0, o = {}) => put(m, x, y, z, { ...o, p: q(id, f, o.d ?? cl(N(m) * .06, .45, 2.4), u => u) * (o.p ?? 1) });
export const pop = (id, f = 0, d = .5) => back(lin(0, d, B.T - at(id, f)));
export const fade = (id, f = 0, d = .5) => ss(0, d, B.T - at(id, f));
let CH = []; export const setChain = c => { CH = c; };                    // the logic chain of the lecture, one short phrase a step
export function page(n, goal, o = {}) {                             // n = step of the logic chain that is lit
  B.board(); let x = 1850; const z = 37; CH.forEach((m, i) => { const w = B.wd(m, z), c = i === n ? K.y : i < n ? K.w : K.d; put(m, x, 56, z, { c, a: i === n ? 1 : i < n ? .62 : 1 }); x -= w + 20; if (i < CH.length - 1) { arrow(x, 45, x - 34, 45, { c: i < n ? K.s : K.d, w: 2.5, h: 11, a: i < n ? .8 : 1 }); x -= 54; } });
  line([[70, 82], [1850, 82]], { c: K.d, w: 1.5, a: .7 });
  if (goal) { const p = o.goalAt ? q(...o.goalAt, .9, u => u) : 1; if (p > 0) { target(1832, 134, 15, p); put(goal, 1800, 150, 56, { p, c: K.w }); } }
}
export const target = (x, y, r, p = 1) => { ring(x, y, r, { c: K.y, w: 3, p }); dot(x, y, r * .38 * cl(p * 2 - 1), K.y); };
export const term = (ar, en, x, y, z, id, f, o = {}) => { const [x0] = wr(ar, x, y, z, id, f, { c: o.c || K.y }); wr(en, x0 - z * .45, y, z * .92, o.id2 || id, o.f2 ?? f + .2, { c: o.c2 || K.c, al: 'r' }); };
export const tick = (x, y, s, p = 1, c = K.g) => line([[x - s * .5, y], [x - s * .12, y + s * .4], [x + s * .6, y - s * .5]], { c, w: s * .2, p });
export const cross = (x, y, s, p = 1, c = K.r) => { line([[x - s * .45, y - s * .45], [x + s * .45, y + s * .45]], { c, w: s * .2, p: cl(p * 2) }); line([[x + s * .45, y - s * .45], [x - s * .45, y + s * .45]], { c, w: s * .2, p: cl(p * 2 - 1) }); };

// ---------- the walk of the goat: closed path, two turns round the pole, with steps back ----------
export const walk = u => { const f = 2 * TAU * u + .95 * Math.sin(3 * TAU * u + .4) - .95 * Math.sin(.4) - .43, r = 1.68 + .42 * Math.cos(2 * TAU * u + 1) + .24 * Math.sin(5 * TAU * u); return [r * Math.cos(f), r * Math.sin(f), r, f]; };
export const path = (f, a, b, n, X, Y, s) => Array.from({ length: n + 1 }, (_, i) => { const p = f(lerp(a, b, i / n)); return [X + p[0] * s, Y - p[1] * s]; });
export const plane = (X, Y, hw, hh, o = {}) => { const p = o.p ?? 1, c = o.c || K.d; arrow(X - hw, Y, X + hw, Y, { c, w: 2.5, h: 14, p }); arrow(X, Y + hh, X, Y - hh, { c, w: 2.5, h: 14, p }); if (o.lab !== false) alpha(ss(.7, 1, p), () => { put(M`x`, X + hw - 6, Y + 40, 38, { c: K.s, al: 'c' }); put(M`y`, X + 26, Y - hh + 22, 38, { c: K.s, al: 'c' }); }); };
export const pole = (x, y, s = 1) => { dot(x, y, 15 * s, '#7a5334'); dot(x, y, 11 * s, '#b98452'); dot(x - 3 * s, y - 3 * s, 4 * s, '#e0b07c'); };

// ---------- small characters, drawn from a few shapes ----------
export function goat(x, y, s, dir = 1, ph = 0, o = {}) {               // side view; ph = phase of the steps
  const g = B.g; g.save(); g.translate(x, y); g.scale(s * dir, s); if (o.rot) g.rotate(o.rot * dir); const L = (x0, k, c) => { const a = Math.sin(ph + k) * .5 * (o.still ? 0 : 1); g.strokeStyle = c; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, 8); g.lineTo(x0 + Math.sin(a) * 15, 20); g.lineTo(x0 + Math.sin(a) * 24, 36 - Math.max(0, Math.cos(ph + k)) * (o.still ? 0 : 6)); g.stroke(); g.strokeStyle = '#3b332e'; g.lineWidth = 8; g.beginPath(); g.moveTo(x0 + Math.sin(a) * 24, 35 - Math.max(0, Math.cos(ph + k)) * (o.still ? 0 : 6)); g.lineTo(x0 + Math.sin(a) * 24 + 2, 38 - Math.max(0, Math.cos(ph + k)) * (o.still ? 0 : 6)); g.stroke(); };
  L(-17, 2, '#cfc8ba'); L(17, 4.2, '#cfc8ba'); const E = (a, b, c, d, r, col) => { g.fillStyle = col; g.beginPath(); g.ellipse(a, b, c, d, r, 0, TAU); g.fill(); };
  E(0, 0, 32, 18, 0, '#e9e3d6'); E(-4, 6, 26, 11, 0, '#d9d2c3'); E(-14, -5, 11, 7, .3, '#8a6a4c'); g.strokeStyle = '#e9e3d6'; g.lineWidth = 7; g.beginPath(); g.moveTo(-29, -7); g.lineTo(-38, -17 + Math.sin(ph * 1.7) * 2); g.stroke();
  L(-20, 0, '#efe9dd'); L(20, 3.3, '#efe9dd'); g.fillStyle = '#e9e3d6'; g.beginPath(); g.moveTo(18, -8); g.quadraticCurveTo(26, -30, 36, -34); g.lineTo(45, -22); g.quadraticCurveTo(34, -10, 30, 8); g.fill();
  const nod = (o.nod ?? 0); g.translate(41, -31 + nod); g.rotate(.12 + (o.head ?? 0)); g.strokeStyle = '#6f5a45'; g.lineWidth = 5; g.beginPath(); g.moveTo(-3, -9); g.quadraticCurveTo(-8, -27, -24, -25); g.stroke(); g.lineWidth = 3; g.beginPath(); g.moveTo(2, -9); g.quadraticCurveTo(1, -28, -14, -31); g.stroke();
  E(-9, -3, 9, 4, .5, '#cbbfae'); E(4, 0, 15, 10, .28, '#f1ecdf'); E(15, 5, 8, 6.5, .2, '#e6d3c4'); E(4, -3, 2.6, 3, 0, '#2a221d'); E(5, -4, .9, 1, 0, '#fff'); E(19, 4, 1.3, 1, 0, '#5a4640'); g.strokeStyle = '#cfc4b2'; g.lineWidth = 4; g.beginPath(); g.moveTo(11, 11); g.quadraticCurveTo(12, 19, 8, 22); g.stroke(); g.restore();
}
export function electron(x, y, r, o = {}) {                              // blue ball with eyes; o.look [-1..1, -1..1], o.scarf = wind, o.lift = how far the wind lifts its end
  const g = B.g, G = g.createRadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r); G.addColorStop(0, '#bfeaff'); G.addColorStop(.45, '#46b2e0'); G.addColorStop(1, '#14658f'); if (o.a != null) { g.save(); g.globalAlpha *= o.a; }
  if (o.scarf != null) { const w = o.scarf, t = B.T * 9 + x; g.strokeStyle = '#ff7a5c'; g.lineWidth = r * .32; g.lineCap = 'round'; g.beginPath(); g.moveTo(x, y + r * .75); g.quadraticCurveTo(x + r * .9 * w, y + r * (.8 - .3 * (o.lift || 0)) + Math.sin(t) * r * .15, x + r * 1.9 * w, y + r * (.55 - 1.3 * (o.lift || 0)) + Math.sin(t + 1) * r * .3); g.stroke(); }
  g.fillStyle = G; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); if (r > 9) { const [a, b] = o.look || [0, 0]; for (const k of [-1, 1]) { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x + k * r * .3 + a * r * .12, y - r * .08 + b * r * .1, r * .21, r * .27 * (o.blink ?? 1), 0, 0, TAU); g.fill(); g.fillStyle = '#0b2030'; g.beginPath(); g.arc(x + k * r * .3 + a * r * .22, y - r * .06 + b * r * .18, r * .11, 0, TAU); g.fill(); } } else { g.fillStyle = '#eaf8ff'; g.fillRect(x - r * .5, y - r * .12, r, r * .24); }
  if (o.a != null) g.restore();
}

// strike a term out: line through x0..x1 at height y
export const strike = (x0, x1, y, h, p, c = K.r) => line([[x0, y + h / 2], [x1, y - h / 2]], { c, w: 5, p });
export const strikeG = (m, x, y, z, i, j, p, c = K.r) => { const b = B.span(m, x, y, z, i, j), h = (b[3] - b[1]) * .3, Y = (b[1] + b[3]) / 2; line([[b[0] - 5, Y + h], [b[2] + 5, Y - h]], { c, w: 5, p }); };   // through the glyphs i..j
export const under = (x0, x1, y, p, c = K.y) => line([[x0, y], [x1, y]], { c, w: 5, p });
export const note = (m, x, y, id, f, o = {}) => wr(m, x, y, o.z ?? 46, id, f, { c: K.s, ...o });

// ---------- noisy circle of the experiment: z(t) = e^{it} + sum c_n e^{int}, n = -6..6, every c_n complex Gaussian; same model as sim/winding.py ----------
const gs = r => { const a = Math.sqrt(-2 * Math.log(1 - r())), b = TAU * r(); return [a * Math.cos(b), a * Math.sin(b)]; };
export const noiseSet = seed => { const r = rng(seed); return Array.from({ length: 13 }, () => gs(r).map(v => v / Math.sqrt(26))); };       // sigma = 1: mean square size of the noise is 1
export const noisy = (c, sg) => u => { const a = TAU * u; let x = Math.cos(a), y = Math.sin(a); c.forEach(([p, q], i) => { const n = i - 6, C = Math.cos(n * a), S = Math.sin(n * a); x += sg * (p * C - q * S); y += sg * (p * S + q * C); }); return [x, y]; };
export const measure = (f, n = 400) => { let L = 0, A2 = 0, W2 = 0, mi = 9, p = f(0); for (let i = 1; i <= n; i++) { const q = f(i / n); L += Math.hypot(q[0] - p[0], q[1] - p[1]); const k = p[0] * q[1] - p[1] * q[0]; A2 += k / 2; W2 += Math.atan2(k, p[0] * q[0] + p[1] * q[1]); mi = Math.min(mi, Math.hypot(...q)); p = q; } return { L, A: A2, W: W2 / TAU, min: mi }; };
export const drawC = (f, X, Y, s, o = {}, n = 360) => line(path(f, 0, o.p ?? 1, n, X, Y, s), { c: K.c, w: 6, ...o, p: 1 });
export function shepherd(x, y, s, o = {}) {                                  // seen from behind: cloak, head scarf, staff
  const g = B.g, w = Math.sin(o.ph ?? 0) * 3; g.save(); g.translate(x, y); g.scale(s * (o.dir ?? 1), s); g.strokeStyle = '#a9743f'; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath(); g.moveTo(27 + w, 40); g.lineTo(23 + w, -46); g.quadraticCurveTo(24 + w, -60, 35 + w, -56); g.stroke();
  g.fillStyle = '#4b372a'; g.fillRect(-11, 36 + Math.max(0, w), 9, 10); g.fillRect(3, 36 + Math.max(0, -w), 9, 10); g.fillStyle = '#c98b4b'; g.beginPath(); g.moveTo(-9, -26); g.quadraticCurveTo(-22, 0, -22, 40); g.quadraticCurveTo(0, 47, 22, 40); g.quadraticCurveTo(22, 0, 9, -26); g.fill(); g.strokeStyle = '#a86f35'; g.lineWidth = 3; for (const k of [-9, 2, 12]) { g.beginPath(); g.moveTo(k * .5, -14); g.quadraticCurveTo(k, 10, k * 1.15, 41); g.stroke(); }
  g.strokeStyle = '#c98b4b'; g.lineWidth = 9; g.beginPath(); g.moveTo(8, -14); g.lineTo(22 + w, -4); g.stroke(); g.fillStyle = '#f0e6d2'; g.beginPath(); g.ellipse(0, -36, 13, 14, 0, 0, TAU); g.fill(); g.beginPath(); g.moveTo(-13, -34); g.quadraticCurveTo(-17, -14, -11, -10); g.quadraticCurveTo(0, -4, 11, -10); g.quadraticCurveTo(17, -14, 13, -34); g.fill(); g.strokeStyle = '#2f2620'; g.lineWidth = 4; g.beginPath(); g.ellipse(0, -41, 12, 5, 0, 0, TAU); g.stroke(); g.restore();
}
export const idea = (n, m, id, f, y = 940) => { wr(m, 960, y, 118, id, f, { al: 'c', c: K.y }); };
export const forbid = (x, y, w, h, a = 1) => { alpha(a, () => B.clip(x, y, w, h, () => { for (let i = -h; i < w; i += 22) line([[x + i, y + h], [x + i + h, y]], { c: K.r, w: 3, a: .7 }); })); };

export function grain(x, y, r, o = {}) {                                      // an impurity: a rough stone cut in facets, with two narrow eyes; o.sad = it has lost, and is cracked
  const g = B.g, N = 9, R = [1, .87, 1.08, .92, 1.05, .85, 1.07, .9, .97], w = i => i / N * TAU - .3, P = R.map((k, i) => [r * k * Math.cos(w(i)), r * k * Math.sin(w(i))]), I = P.map(([a, b]) => [a * .5 - r * .08, b * .5 - r * .1]), rot = o.rot || 0;
  const face = (Q, k) => { const c = [0, 1, 2].map(i => Math.round(lerp([112, 58, 26][i], [244, 184, 118][i], cl(k)))); g.fillStyle = g.strokeStyle = `rgb(${c})`; g.lineWidth = 1.2; g.beginPath(); Q.forEach(q => g.lineTo(...q)); g.closePath(); g.fill(); g.stroke(); };
  g.save(); g.translate(x, y); g.rotate(rot); P.forEach((p, i) => { const k = (i + 1) % N, m = w(i + .5) + rot, l = .46 - .4 * (.55 * Math.cos(m) + .83 * Math.sin(m)); face([p, P[k], I[k], I[i]], l + (i % 2 ? .07 : -.05)); }); face(I, .72);
  for (const k of [-1, 1]) { const ex = k * r * .3, ey = -r * .1, s = o.sad ? -k : k; g.save(); g.beginPath(); g.moveTo(ex - r * .24, ey - r * (.02 + .13 * s)); g.lineTo(ex + r * .24, ey - r * (.02 - .13 * s)); g.lineTo(ex + r * .24, ey + r * .3); g.lineTo(ex - r * .24, ey + r * .3); g.clip(); g.fillStyle = '#fff'; g.beginPath(); g.ellipse(ex, ey, r * .2, r * .21, 0, 0, TAU); g.fill(); dot(ex - k * r * .06, ey + r * .06, r * .09, '#1b1512'); g.restore(); }
  if (o.sad) line([[r * .1, r * .95], [-r * .06, r * .62], [r * .12, r * .42], [0, r * .22]], { c: '#4a2410', w: r * .07 }); g.restore();
}
// box round the glyphs of a formula that are written in colour c
export const spanC = (m, x, y, z, c) => { let b = [1e9, 1e9, -1e9, -1e9]; B.D[m.k][m.s].g.forEach((q, i) => { if (q[3] !== c) return; const k = B.span(m, x, y, z, i); b = [Math.min(b[0], k[0]), Math.min(b[1], k[1]), Math.max(b[2], k[2]), Math.max(b[3], k[3])]; }); return b; };

// explain a letter: the glyphs `sel` of formula m ([i, j] or one of the colours) light up from cue f on, a bar lies under them (o.up: over them) and their name hangs on it.
// (x, y, z) as in put(), left end of the formula; o.to = [line, cue] where it goes away; o.dx, o.dy = where the name hangs
export const hang = (m, x, y, z, sel, name, id, f, o = {}) => {
  const p = q(id, f, .5), out = o.to ? 1 - ss(at(...o.to), at(...o.to) + .4, B.T) : 1; if (p <= 0 || out <= 0) return; const b = typeof sel === 'string' ? spanC(m, x, y, z, sel) : B.span(m, x, y, z, ...sel), c = o.c || K.y, s = o.up ? -1 : 1, yb = o.up ? b[1] - 13 : b[3] + 13, cx = (b[0] + b[2]) / 2, nx = cx + (o.dx ?? 0), zz = o.z ?? 46, ny = yb + s * (o.dy ?? 62), fresh = 1 - ss(1.2, 2.2, B.T - at(id, f));
  alpha(out, () => { B.rrect(b[0] - 10, b[1] - 9, b[2] - b[0] + 20, b[3] - b[1] + 18, 14, B.rgba(c, (.12 + .2 * fresh) * p)); line([[cx - (cx - b[0] + 4) * p, yb], [cx + (b[2] - cx + 4) * p, yb]], { c, w: 4 }); const e = o.up ? ny + 14 : ny - zz * .82; if (name && s * (e - yb) > 10) line([[cx, yb], [lerp(cx, nx, .8), e]], { c, w: 3, p: q(id, f, .5), a: .8 }); if (name) put(name, nx, ny + (o.up ? 0 : 0), zz, { al: 'c', c: o.nc || c, p: q(id, f, .7, u => u) }); });
};

// ---------- the road of a lecture: five signs, the goat walks from one to the next ----------
const RD = u => [lerp(1950, -30, u), 850 + 46 * Math.sin(u * 8.5 + .6)], SG = [.125, .3125, .5, .6875, .875];
export const road = (id, title, cue, icon, cap) => {                    // cue = five cues of line `id`; icon = five drawings round 0,0 in about 210 x 170; cap = five captions
  const t = B.T, p = q(id, -.05, 1.2), P = Array.from({ length: 90 }, (_, i) => RD(i / 89 * p)); line(P, { c: '#4a3a2c', w: 92 }); line(P, { c: '#8a6f52', w: 80 }); line(P, { c: '#d9c9a0', w: 5, dash: [34, 30] }); wr(title, 1850, 190, 104, id, 0, { c: K.y });
  SG.forEach((u, i) => { const [x, y] = RD(u), y0 = y - 380, k = pop(id, cue[i], .5), hot = i === 4 || !on(id, cue[i + 1]); if (k <= 0) return; line([[x, y - 36], [x, y0 + 110]], { c: '#6f5138', w: 16 }); B.group(x, y0, k, () => { B.rrect(-165, -128, 330, 262, 18, '#efe5c8', { s: hot ? K.y : '#8a6a4c', w: hot ? 9 : 6 }); B.group(0, -22, 1, icon[i]); put(cap[i], 0, 108, 50, { al: 'c', c: '#22303a' }); }); B.group(x + 150, y0 - 122, k, () => { dot(0, 0, 36, hot ? K.y : '#c9b98c'); num(i + 1, 0, 19, 56, { al: 'c', c: '#22303a' }); }); });
  const T = [at(id) - .3, ...cue.map(c => at(id, c) + .25), at(id, 'e') + .6], U = [-.02, ...SG.map(u => u + .035), 1.06]; let i = 0; while (i < T.length - 2 && t > T[i + 1]) i++; const ug = lerp(U[i], U[i + 1], B.io(cl((t - T[i]) / (T[i + 1] - T[i])))), [gx, gy] = RD(ug); goat(gx, gy - 62, 1.9, -1, ug * 150);
};
// paper tags: a picture word = its standard name, the English name below, on top of the page. rows [line, cue, picture, standard name, English, x, y, {d: seconds, s: size}], (x, y) = middle of the tag
export const tags = L => t => L.forEach(([id, f, a, b, e, x, y, o = {}]) => {
  const u = t - at(id, f), d = o.d ?? 6.5, s = (o.s ?? 1) * back(lin(0, .45, u)) * (1 - ss(d - .35, d, u)); if (u <= 0 || u >= d || s <= .01) return;
  const z = 60, g = 22, eq = 40, w = B.wd(a, z) + B.wd(b, z) + eq + 2 * g, W = Math.max(w, B.wd(e, 48)) + 116, r = w / 2 - 14;
  B.group(x, y, s, () => { B.rrect(-W / 2 + 7, -80, W, 168, 18, 'rgba(0,0,0,.35)'); B.rrect(-W / 2, -88, W, 168, 18, '#efe6d0', { s: '#b9a778', w: 3 }); dot(W / 2 - 28, -4, 11, '#22303a'); ring(W / 2 - 28, -4, 14, { c: '#b9a778', w: 4 });
    put(a, r, -8, z, { c: '#b2402f' }); put(M`=`, r - B.wd(a, z) - g - eq / 2, -8, 52, { al: 'c', c: '#6b6248' }); put(b, r - B.wd(a, z) - 2 * g - eq, -8, z, { c: '#22303a' }); put(e, -14, 58, 48, { al: 'c', c: '#1f6f9c' }); });
});
