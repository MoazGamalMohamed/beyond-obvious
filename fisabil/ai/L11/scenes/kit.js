// kit.js: Lecture 11's logic chain, its colours (inputs, yes, light on = blue; no, dark = orange; first hidden neuron = violet, second = green; last neuron, line, answer = gold; bad = red) and the drawings its pages share
import * as B from 'board'; import { setChain, wr, pop, fade } from 'kit'; import { K, M, A, q, on, at, put, line, arrow, dot, ring, rrect, poly, alpha, group, lerp, cl, num, clip } from 'board'; import SIM from 'sim';
export * from 'kit'; export { SIM };
export { BAD, OK, PAPER, INK, w, X, plot, digit, code } from '../../L05/scenes/kit.js';
export { person, bulb } from '../../L01/scenes/kit.js';
export { curve } from '../../L04/scenes/kit.js';
import { plot } from '../../L05/scenes/kit.js'; import { person, bulb } from '../../L01/scenes/kit.js';
setChain([A`الطبقة المخفيّة`, A`دالّة التنشيط`, A`التقريب الشامل`, A`العرض والعمق`, A`الشبكة تتعلّم`]);
export const IN = K.c, YES = K.c, NO = K.o, H1 = K.p, H2 = K.g, OUT = K.y, ER = K.r, re = s => Math.max(0, s), SW = [[0, 0], [1, 0], [0, 1], [1, 1]];
// an underlined heading, used instead of a frame
export const head = (m, x, y, z, k, c = K.y, h = 270) => { if (k > 0) alpha(cl(k), () => { put(m, x, y, z, { al: 'c', c }); line([[x - h, y + 40], [x + h, y + 40]], { c, w: 6 }); }); };
export const panel = (x, y, W, H, c = K.d, w = 4) => rrect(x - W / 2, y - H / 2, W, H, 26, '#122730', { s: c, w });
// a wall switch: u = 1 up, 0 down
export const sw = (x, y, s, u, o = {}) => group(x, y, s, () => { rrect(-44, -64, 88, 128, 14, '#e9ece8', { s: '#8ea3ae', w: 4 }); rrect(-20, -36, 40, 72, 8, '#b9c5c6'); rrect(-16, lerp(2, -34, u), 32, 32, 6, u > .5 ? IN : '#5b6d77'); });
// a house stair with a switch below, a switch above and the lamp between; a, b = the two switches 0..1
export const stairs = (x, y, s, a, b, o = {}) => group(x, y, s, () => { const lit = Math.abs(a - b), n = 7, W = 74, H = 52; rrect(-470, -400, 940, 800, 20, lit > .5 ? '#31434a' : '#16222a'); if (lit > .02) { const g = B.g, G = g.createRadialGradient(0, -285, 10, 0, -285, 620); G.addColorStop(0, `rgba(255,226,122,${.42 * lit})`); G.addColorStop(1, 'rgba(255,226,122,0)'); g.fillStyle = G; g.fillRect(-470, -400, 940, 800); }
  const P = [[-280, 330]]; for (let i = 0; i < n; i++) { P.push([-280 + i * W, 330 - (i + 1) * H], [-280 + (i + 1) * W, 330 - (i + 1) * H]); } const top = 330 - n * H; P.push([470, top], [470, 400], [-280, 400]); poly(P, lit > .5 ? '#a47444' : '#4a3a2a'); poly([[-470, 330], [-280, 330], [-280, 400], [-470, 400]], lit > .5 ? '#8a5f36' : '#3d3023'); line([[0, -400], [0, -345]], { c: '#8ea3ae', w: 6 }); bulb(0, -285, 1.05, lit); sw(-390, 150, .95, a); sw(395, -160, .95, b); if (o.man) person(-280 + W * (o.man - .5), 330 - o.man * H - 88, .95, '#3f7ac0', { hair: '#2e2621', skin: '#2e2621' }); });
// layered network: C = list of columns of [x, [y ..], colour, radius]; e(i, a, b) = how far an edge is there, k(i, a) = how far a neuron is there
export const web = (C, o = {}) => { const e = o.e || (() => 1), k = o.k || (() => 1); C.forEach(([x, Y, , r], i) => { if (i + 1 >= C.length) return; const [x2, Y2, , r2] = C[i + 1]; Y.forEach((y, a) => Y2.forEach((y2, b) => { const p = cl(e(i, a, b)); if (p > 0) { const L = Math.hypot(x2 - x, y2 - y), u = (x2 - x) / L, v = (y2 - y) / L; line([[x + u * r, y + v * r], [x2 - u * r2, y2 - v * r2]], { c: o.ec ? o.ec(i, a, b) : K.s, w: o.w ?? 6, p }); } })); }); C.forEach(([x, Y, c, r], i) => Y.forEach((y, a) => { const p = k(i, a), co = Array.isArray(c) ? c[a] : c; if (p > 0) { dot(x, y, r * p, '#1b3a46'); ring(x, y, r * p, { c: co, w: 7 }); } })); };
// the kink itself inside a neuron
export const kink = (x, y, s, c, p = 1) => { if (p > 0) line([[x - 34 * s, y + 14 * s], [x, y + 14 * s], [x + 28 * s, y - 24 * s]], { c, w: 7 * s, p }); };
// plane of the two switches, or of the two questions
export const plane = (x, y, S, r, lx, ly, o = {}) => { const F = plot(x, y, S, S, r, { gx: o.g || [[0, M`0`], [1, M`1`]], gy: o.g || [[0, M`0`], [1, M`1`]], z: 50 }); put(lx, x + S + 56, y + S + 20, 64, { al: 'c', c: o.cx || IN }); put(ly, x + 30, y - 22, 64, { al: 'r', c: o.cy || IN }); return F; };
// one hidden layer on the plane: the sum of the last neuron at (u, v); th = weights, biases, output weights, output bias
export const sumNet = (th, n, u, v) => { let s = th[4 * n]; for (let i = 0; i < n; i++) s += th[3 * n + i] * re(th[2 * i] * u + th[2 * i + 1] * v + th[2 * n + i]); return s; };
const MEM = {}; export const field = (F, n) => { const N = 64, key = n; if (!MEM[key]) { const th = SIM.nets[n].th; MEM[key] = Array.from({ length: N * N }, (_, i) => 1 / (1 + Math.exp(-sumNet(th, n, F.r[0] + (i % N + .5) / N * (F.r[1] - F.r[0]), F.r[3] - (Math.floor(i / N) + .5) / N * (F.r[3] - F.r[2]))))); } const g = B.g, a = F.W / N, b = F.H / N; MEM[key].forEach((p, i) => { g.fillStyle = p > .5 ? `rgba(92,200,234,${.1 + .45 * (2 * p - 1)})` : `rgba(255,171,94,${.06 + .28 * (1 - 2 * p)})`; g.fillRect(F.x + (i % N) * a, F.y + Math.floor(i / N) * b, a + .6, b + .6); }); };
export const ringPts = (F, p = 1, r = 10) => SIM.X.forEach(([u, v], i) => { const k = cl(p * 60 - (i % 60)); if (k > 0) dot(F.X(u), F.Y(v), r * k, SIM.y[i] ? YES : NO); });
export const tent = x => x < .5 ? 2 * x : 2 - 2 * x, tents = (x, k) => { for (let i = 0; i < k; i++) x = tent(x); return x; };
export const target = x => Math.sin(Math.PI * x);
export const built = (n, u, m = n) => { const [t, a] = SIM.fit[n]; let s = target(-1); for (let i = 0; i < m && i < n; i++) s += a[i] * re(u - t[i]); return s; };
