// kit.js: Lecture 9 (a secret key from qubits, BB84). The logic chain and the drawings that only this lecture needs: a listener with headphones, a picture made of bits, a photon with its polarization and its direction, a list of bits, the curve of the greatest knowledge.
// Everything the course shares is in engine/qc.js and engine/ball.js; plates, links, wires and the road with eight signs come from Lecture 6, the satellite town and the telephone from Lecture 8.
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, group, rrect, num, cl, lerp, ss, rng, TAU, PI } from 'board';
import { A0, A1, DETC, photon } from 'qc'; import { plate, ENT } from '../../Q06/scenes/kit.js';
export * from 'qc'; export { ball, aim, name3, proj, S2, dotp, spin3 } from 'ball'; export { laptop } from '../../Q05/scenes/kit.js'; export { link, plate, road8, ENT, wires, cnot, station, coin2, WIRE, K0, K1, KP } from '../../Q06/scenes/kit.js'; export { city } from '../../Q08/scenes/kit.js';
export const CHAIN = [A`المفتاح`, A`أربع حالات`, A`المتنصّت`, A`كم يعرف؟`, A`نكشفه`, A`نصنع المفتاح`, A`الأجهزة`, A`الاختبار`]; setChain(CHAIN);
export const WORDS = [A`*سجلّ الديون`, A`السداد`, A`الثاني`, A`الأوّل`, M`|+\rangle`, M`|-\rangle`];       // words that the drawings of earlier lectures write: prep.py finds only the words that stand in the files of this lecture
// colours of this lecture: the sender orange, the receiver blue, the listener violet, an error red, the key yellow, what agrees green; the digits cyan and pink as always
export const C1 = K.o, C2 = '#8fb7ff', EVE = K.p, KEY = K.y, BAD = K.r, KPM = [M`|+\rangle`, M`|-\rangle`], ZX = [M`z`, M`x`];
export const dg = v => v ? A1 : A0, SQ = M`\Rd{Q}`, SD = M`\Pu{D}`, SV = M`\Gr{V}`, XOR = M`\oplus`;
// ---------- the listener: a violet ball with headphones ----------
export const ear = (x, y, r, o = {}) => alpha(o.a ?? 1, () => { const g = B.g, G = g.createRadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r), [a, b] = o.look || [0, 0]; G.addColorStop(0, '#ecdcff'); G.addColorStop(.45, '#a67be0'); G.addColorStop(1, '#4d2f80'); g.fillStyle = G; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); for (const k of [-1, 1]) { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x + k * r * .32 + a * r * .1, y - r * .05 + b * r * .1, r * .2, r * .25, 0, 0, TAU); g.fill(); dot(x + k * r * .32 + a * r * .2, y - r * .03 + b * r * .17, r * .105, '#1a0f2c'); } arc(x, y, r * 1.12, PI * .06, PI * .94, { c: '#dfe7ea', w: r * .16 }); for (const k of [-1, 1]) rrect(x + k * r * 1.08 - r * .19, y - r * .34, r * .38, r * .68, r * .14, '#2c3942', { s: '#dfe7ea', w: r * .07 }); });
// ---------- a photon with the direction of its field: d = 0 for z, 1 for x; v = the bit; the colour is the colour of the bit ----------
export const ANG = [[0, 90], [45, 135]];
export const pol = (x, y, L, d, v, o = {}) => alpha(o.a ?? 1, () => { const a = ANG[d][v] * PI / 180, c = o.c || dg(v); for (const e of [-1, 1]) arrow(x, y, x + e * L * Math.cos(a), y - e * L * Math.sin(a), { c, w: o.w ?? L * .13, h: o.h ?? L * .42 }); if (o.ph ?? 1) photon(x, y, { r: L * .24 }); });
// the letter of a direction on a small round plate
export const dirP = (x, y, r, d, c, o = {}) => alpha(o.a ?? 1, () => { dot(x, y, r, '#14262f'); ring(x, y, r, { c, w: r * .13 }); put(ZX[d], x, y + r * .36, r * 1.5, { al: 'c', c }); });
// ---------- a list of bits ----------
export const bits = (x, y, s, d, o = {}) => d.forEach((v, i) => { const a = (o.a ?? 1) * (o.on ? o.on(i) : 1); if (a > 0) num(v, x + s * i, y, s * 1.35, { al: 'c', c: (o.c && o.c(i)) || dg(v), a }); });
// ---------- a picture made of bits: P(i, j) = 0 or 1 ----------
export const NP = 24; const rk = rng(909), kk = Array.from({ length: NP * NP }, () => rk() < .5 ? 0 : 1);
export const PIC1 = (i, j) => { const x = i - 11.5, y = j - 11.5; return Math.hypot(x, y) < 10 && Math.hypot(x - 4.6, y + 2.2) > 8 && x < 8.2 ? 1 : 0; };          // a crescent
export const PIC2 = (i, j) => { const x = Math.abs(i - 16), y = j; return y >= 5 && y < 10 && x < y - 4 || y >= 10 && y < 16 && x < 4 && !(x < 1 && y > 12) ? 1 : 0; };        // a house
export const KEYP = (i, j) => kk[j * NP + i], xor = (f, g) => (i, j) => f(i, j) ^ g(i, j);
export const pic = (x, y, W, f, o = {}) => alpha(o.a ?? 1, () => { const s = W / NP, c = o.c || '#f4f1e6'; rrect(x - 8, y - 8, W + 16, W + 16, 8, '#05090c', { s: o.s || '#8ea3ae', w: 5 }); B.g.fillStyle = c; for (let j = 0; j < NP; j++) for (let i = 0; i < NP; i++) if (f(i, j)) B.g.fillRect(x + i * s + .5, y + j * s + .5, s - .5, s - .5); });
// ---------- a lock ----------
export const lock = (x, y, s, o = {}) => alpha(o.a ?? 1, () => group(x, y, s, () => { arc(0, -10, 40, 0, PI, { c: '#dfe7ea', w: 16 }); rrect(-62, -12, 124, 100, 16, o.c || '#c98a1c', { s: '#ffe2a0', w: 5 }); dot(0, 30, 13, '#22303a'); line([[0, 34], [0, 60]], { c: '#22303a', w: 10 }); }));
// a key
export const keyI = (x, y, s, o = {}) => alpha(o.a ?? 1, () => group(x, y, s, () => { ring(-52, 0, 32, { c: o.c || KEY, w: 17 }); line([[-20, 0], [86, 0]], { c: o.c || KEY, w: 17 }); for (const [u, h] of [[50, 34], [80, 42]]) line([[u, 0], [u, h]], { c: o.c || KEY, w: 15 }); }));
// a small satellite; a telescope on the ground
export const sat = (x, y, s, o = {}) => alpha(o.a ?? 1, () => group(x, y, s, () => { rrect(-46, -40, 92, 80, 8, '#c98a1c', { s: '#ffd98a', w: 5 }); for (const e of [-1, 1]) { rrect(e * 122 - 66, -30, 132, 60, 4, '#1b3f8f', { s: '#8fb7ff', w: 4 }); for (let i = -1; i < 2; i++) line([[e * 122 + i * 33, -30], [e * 122 + i * 33, 30]], { c: '#8fb7ff', w: 2 }); } poly([[-20, 40], [20, 40], [28, 64], [-28, 64]], '#dfe7ea'); }));
export const dome = (x, y, s, o = {}) => alpha(o.a ?? 1, () => group(x, y, s, () => { rrect(-70, 0, 140, 74, 4, '#8f8a7d'); poly(Array.from({ length: 25 }, (_, i) => [-74 * Math.cos(i / 24 * PI), -74 * Math.sin(i / 24 * PI)]), '#f4f6f7'); poly([[-14, -73], [14, -73], [12, 0], [-12, 0]], '#1a2027'); line([[0, -20], [0, -92]], { c: o.c || C2, w: 13 }); }));
// sender, listener and receiver on one line; X = their places
export const SX3 = [170, 520, 880];
export const trio = (y, o = {}) => { const [a, b, c] = o.X || SX3; sat(a, y, o.s ?? .62, { a: o.a0 ?? 1 }); dome(c, y - 4, (o.s ?? .62) * 1.35, { a: o.a2 ?? 1 }); if ((o.e ?? 0) > 0) ear(b, y, 52 * (o.s ?? .62) / .62, { a: o.e, look: o.look || [-1, 0] }); };
// ---------- the plane of knowledge and error: x = Q from 0 to 1/2, y = p from 1/2 to 1 ----------
export const best = Q => .5 + Math.sqrt(Math.max(0, Q * (1 - Q))), h2 = q => q <= 0 || q >= 1 ? 0 : -q * Math.log2(q) - (1 - q) * Math.log2(1 - q);
export const curve = (P, f, a, b, o = {}, n = 120) => line(Array.from({ length: n + 1 }, (_, i) => { const u = a + (b - a) * (i / n) ** (o.pw ?? 1); return [P.x(u), P.y(f(u))]; }), { c: K.y, w: 9, ...o });
