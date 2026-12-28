// kit.js: Lecture 11's logic chain and the drawings its pages share: the flat sheet in the field, the ladder with its seats, the staircase, pictures of waves, the train
import * as B from 'board'; import SIM from 'sim';
import { setChain, electron } from 'kit'; import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, clip, rng } from 'board';
import { blend } from 'parts';
export * from 'kit'; export * from 'space'; export * from 'chain'; export { clock, knob, table, cell, ball, shade, blend, TM, dossier, debt } from 'parts'; export { card, photo, ratio } from 'card'; export { plotBox, sg } from 'plots';
setChain([A`قوّة من الجانب`, A`سلّم من المستويات`, A`المقاعد`, A`كم مستوى امتلأ؟`, A`الخطّ يبقى مستقيمًا`]);
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), EL = '#5cc8ea', FLD = K.p, EF = K.g;          // colours: electrons and their waves, magnetic field, electric field
export const src = (m, x, y, p, z = 42) => put(m, x, y, z, { al: 'c', c: K.s, a: p });
export const seq = (x, y, z, L) => { for (const [m, p] of L) { put(m, x, y, z, { al: 'l', p }); x += B.wd(m, z) + z * .16; } return x; };          // pieces of one formula, each with its own moment
export const grad = (x0, y0, x1, y1, S) => { const G = B.g.createLinearGradient(x0, y0, x1, y1); S.forEach(([a, c]) => G.addColorStop(a, c)); return G; };
export const sky = (S, y0 = 0, y1 = 1080) => { B.g.fillStyle = grad(0, y0, 0, y1, S); B.g.fillRect(0, y0, 1920, y1 - y0); };

// ---------- the sheet from above; the field comes out of it towards us: rings with a dot ----------
export const out = (x, y, s = 1, a = 1) => { ring(x, y, 13 * s, { c: FLD, w: 3.2 * s, a }); dot(x, y, 4.2 * s, FLD, { a }); };
export const field = (x0, y0, W, H, d, a = .7, s = 1) => { if (a <= 0) return; const nx = Math.max(1, Math.round(W / d)), ny = Math.max(1, Math.round(H / d)); for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) out(x0 + (i + .5) * W / nx, y0 + (j + .5) * H / ny, s, a); };
export const sheet = (x0, y0, W, H, o = {}) => { rrect(x0, y0, W, H, o.r ?? 14, o.c ?? '#183844', { s: o.s ?? '#5d8ea1', w: o.w ?? 4, a: o.a ?? 1 }); if (o.f !== 0) field(x0, y0, W, H, o.d ?? 110, (o.fa ?? .5) * (o.a ?? 1), o.fs ?? 1); };
export const wave = (x, y, r, a = 1) => { const g = B.g, G = g.createRadialGradient(x, y, 0, x, y, r * 1.9); G.addColorStop(0, `rgba(150,225,255,${.95 * a})`); G.addColorStop(.35, `rgba(92,200,234,${.7 * a})`); G.addColorStop(.7, `rgba(92,200,234,${.22 * a})`); G.addColorStop(1, 'rgba(92,200,234,0)'); g.fillStyle = G; g.beginPath(); g.arc(x, y, r * 1.9, 0, TAU); g.fill(); };
// a path of the simulation: P = [[x, y] ...], u = 0..1 share of its time; returns the point
export const along = (P, u) => { const f = cl(u) * (P.length - 1), i = Math.min(P.length - 2, Math.floor(f)); return [lerp(P[i][0], P[i + 1][0], f - i), lerp(P[i][1], P[i + 1][1], f - i)]; };

// ---------- pictures of a wave: n frames of m x m bytes; k may lie between two frames ----------
const PIC = {}, RAMP = [[0, [9, 22, 30]], [.25, [18, 72, 98]], [.55, [54, 160, 200]], [.8, [150, 224, 245]], [1, [250, 252, 240]]];
const tone = v => { for (let i = 1; i < RAMP.length; i++) if (v <= RAMP[i][0]) { const u = (v - RAMP[i - 1][0]) / (RAMP[i][0] - RAMP[i - 1][0]); return RAMP[i - 1][1].map((c, j) => lerp(c, RAMP[i][1][j], u)); } return RAMP[4][1]; };
const LUT = Array.from({ length: 256 }, (_, i) => tone(i / 255));
export const picture = (name, k, x, y, W, a = 1, zoom = 1) => { const S = SIM[name]; if (a <= 0) return; const P = PIC[name] ??= atob(S.d), n = S.m * S.m; k = cl(k, 0, S.n - 1); const i = Math.min(S.n - 2, Math.floor(k)), u = k - i, c = PIC.cv ??= Object.assign(document.createElement('canvas'), { width: 96, height: 96 }), h = c.getContext('2d'), I = h.createImageData(S.m, S.m);
  for (let p = 0; p < n; p++) { const v = LUT[Math.round(lerp(P.charCodeAt(i * n + p), P.charCodeAt((i + 1) * n + p), u))]; I.data.set([v[0], v[1], v[2], 255], 4 * p); } h.putImageData(I, 0, 0); alpha(a, () => { B.g.imageSmoothingEnabled = true; B.g.imageSmoothingQuality = 'high'; const e = S.m * (1 - 1 / zoom) / 2; B.g.drawImage(c, e, e, S.m / zoom, S.m / zoom, x, y, W, W); }); };
// a round picture from a profile f(r), r = 0 ... rm, values 0 ... 1
export const round = (x, y, R, rm, f, a = 1) => { const G = B.g.createRadialGradient(x, y, 0, x, y, R); for (let i = 0; i <= 48; i++) { const v = LUT[Math.round(255 * cl(f(i / 48 * rm)))]; G.addColorStop(i / 48, `rgba(${v.map(Math.round).join(',')},${a})`); } B.g.fillStyle = G; B.g.beginPath(); B.g.arc(x, y, R, 0, TAU); B.g.fill(); };
export const words16 = o => { const s = atob(o.d), k = (o.hi - o.lo) / 65535; return i => o.lo + k * (s.charCodeAt(2 * i) + 256 * s.charCodeAt(2 * i + 1)); };

// ---------- the ladder: steps n = 0, 1, 2 ... seen from the front; every step has `seats` seats; fill = number of electrons, from below ----------
export const seatX = (x0, W, seats, k) => x0 + (k + .5) * W / seats;
export const plank = (x0, y, W, o = {}) => { const p = o.p ?? 1; if (p <= 0) return; rrect(x0, y, W * p, 16, 5, o.c ?? '#c9a26b', { a: o.a ?? 1 }); rrect(x0, y + 11, W * p, 5, 2, '#7a5334', { a: o.a ?? 1 }); };
export const cup = (x, y, s = 1, a = 1) => line([[x - 21 * s, y - 25 * s], [x - 17 * s, y - 3], [x + 17 * s, y - 3], [x + 21 * s, y - 25 * s]], { c: '#e8d3a6', w: 4.5 * s, a });
export const ladder = (x0, W, y0, dy, n, seats, o = {}) => { const s = o.s ?? Math.min(1, W / seats / 52), f = o.fill ?? 0; for (let j = 0; j < n; j++) { const y = y0 - j * dy, p = o.p ? o.p(j) : 1; plank(x0, y, W, { p }); if (p < .98) continue; for (let k = 0; k < seats; k++) { const x = seatX(x0, W, seats, k), i = j * seats + k, e = cl(f - i); if (o.cups !== 0) cup(x, y, s, o.ca ?? .85); if (e > 0) electron(x, y - 24 * s - 90 * (1 - io(e)), 20 * s * (o.es ?? 1), { look: o.look ?? [0, 0] }); } } };

// ---------- the staircase (stairs.py: a sheet with dirt) and the old line of Hall ----------
const ST = SIM.stairs.mid; export const stair = v => { const i = cl(v * 14 - 1, -1, ST.length - 1), k = Math.floor(i), a = k < 0 ? 0 : ST[k], b = ST[Math.min(ST.length - 1, k + 1)]; return lerp(a, b, i - k); };       // Hall conductance (e^2 / h) at v electrons per seat: the middle value of the sheets
export const curveP = (f, a, b, n = 160) => Array.from({ length: n + 1 }, (_, i) => f(lerp(a, b, i / n)));

// ---------- the train that travels with the speed E / B; u = its way in pixels ----------
export const train = (x, y, s, o = {}) => alpha(o.a ?? 1, () => group(x, y, s, () => { const W = o.W ?? 760, H = o.H ?? 330; rrect(-W / 2, -H, W, H, 34, '#b8463a', { s: '#6d2119', w: 7 }); rrect(-W / 2 + 26, -H + 34, W - 52, H - 128, 18, o.win ?? '#0f2630', { s: '#f3d9a0', w: 7 }); rrect(-W / 2, -78, W, 20, 0, '#f3d9a0');
  for (const k of [-.36, -.18, .18, .36]) { const X = k * W, r = 34, ph = (o.ph ?? 0) / r; dot(X, 6, r, '#23292d'); dot(X, 6, r * .62, '#8d989d'); for (let j = 0; j < 3; j++) line([[X - r * .55 * Math.cos(ph + j * PI / 3), 6 - r * .55 * Math.sin(ph + j * PI / 3)], [X + r * .55 * Math.cos(ph + j * PI / 3), 6 + r * .55 * Math.sin(ph + j * PI / 3)]], { c: '#23292d', w: 5 }); } }));
export const rails = (y, u = 0) => { for (let i = -1; i < 34; i++) rrect(((i * 62 - u) % 2046 + 2046) % 2046 - 62, y + 10, 34, 18, 3, '#6d5238'); line([[0, y + 6], [1920, y + 6]], { c: '#aeb8bd', w: 8 }); };
