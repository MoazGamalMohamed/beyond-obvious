// s4b.js: lines 410-413, the material wraps the lamp: the lantern with two chambers, one knob lifts it, the number at four heights, the measured jumps
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, rrect, group } from 'board'; import sim from 'sim';
import { wr, pop, fade, page, term, view, arrow3, curve3, add, len, knob, bulb, shell3, pageK, dk, card, blend, KX, KY, HA, HB, FC, EC, NC } from './kit.js'; import { linT, w } from './s3.js';
const AX = 1.25, UP = ['#5fb0cf', '#4b9bbb'], DN = ['#5fbf9a', '#4aa984'];                       // AX = strength of the sine terms: only the width of the lantern; the two chambers have their own colours
const lit = (c, d) => { const l = len(d); return blend(c, '#ffe9a8', Math.min(.8, .42 / (l * l + .22))); };      // walls near the lamp are brighter
// the surface d(k) with the corners of its mesh on the lines where the chambers touch: p = (kx + ky)/2, q = (kx - ky)/2, height d_z - del/2 = 2 cos p cos q
const FP = (del, ax) => (u, v) => { const p = -PI / 2 + u * TAU, q = -PI / 2 + v * PI; return dk(p + q, p - q, del, 1, ax); };
export const eight = (del, ax = AX) => [0, PI].map(y => Array.from({ length: 49 }, (_, i) => dk(-PI + i / 48 * TAU, y, del, 1, ax)));      // cut through the middle, d_y = 0: two circles that touch
export const lantern = (V, del, o = {}) => { const pr = o.p ?? 1, ax = o.ax ?? AX; if (pr <= 0) return; const mid = () => { if (o.cut !== 0) eight(del, ax).forEach(P => curve3(V, P, { col: '#f4fbff', w: 5, a: .8 * (o.cut ?? 1) })); if (o.mid) o.mid(); }, op = { a: o.a ?? .5, ab: o.ab ?? .92, amb: .5, mid }; if (pr < 1) { const F = (u, v) => dk((u - .5) * TAU, (v * pr - .5) * TAU, del, 1, ax), up = (u, v) => Math.cos((u - .5) * TAU) + Math.cos((v * pr - .5) * TAU) > 0; shell3(V, F, 48, Math.max(1, Math.round(48 * pr)), (u, v) => lit((up(u, v) ? UP : DN)[(Math.floor(u * 12) + Math.floor(v * pr * 12)) & 1], F(u, v)), { ...op, out: (u, v) => up(u, v) ? -1 : 1 }); } else { const F = FP(del, ax); shell3(V, F, 64, 32, (u, v) => lit((u < .5 ? UP : DN)[(Math.floor(u * 16) + Math.floor(v * 8)) & 1], F(u, v)), { ...op, out: u => u < .5 ? SG : -SG }); } };
const SG = 1;
// the same cut as a flat picture: two circles that touch, and the lamp; s = pixels for one unit of energy
export const outline = (x, y, s, del, o = {}) => { const a = o.a ?? 1; if (a <= 0) return; eight(del, o.ax ?? AX).forEach((P, i) => { const L = P.map(d => [x + d[0] * s, y - d[2] * s]); poly(L, (i ? DN : UP)[1], .5 * a); line(L, { c: i ? '#c9f3e0' : '#cfeefb', w: o.w ?? 5, a }); }); bulb(x, y, o.b ?? .5, a); };

// ---- 410: the tip of the energy arrow draws a surface ----
const drawn = () => {
  const t = B.T, P = pageK(400, 620, 560), sc = linT(w('410', 14), w('410', 21) + .5), V = view(1420, 480, 128, .55 + .10 * (t - at('410')), .26), del = -2; page(3, A`نريد: غطاء المادة`, { goalAt: ['410', 'w4'] }); const k = sc > 0 ? [Math.sin(sc * 80) * 2.9, (sc - .5) * TAU] : [2.2 * Math.sin(.9 * t), 1.9 * Math.sin(.63 * t + 1)], u = k[0] / TAU + .5, v = k[1] / TAU + .5, D = dk(k[0], k[1], del, 1, AX);
  P.back(); if (sc > 0) { const a = P.p(0, sc), b = P.p(1, 0); rrect(a[0], a[1], b[0] - a[0], b[1] - a[1], 0, DN[1], { a: .75 }); const R = [], n = 40; for (let i = 0; i <= n; i++) { const v = sc * i / n, h = .5 - Math.abs(v - .5); R.push(P.p(.5 - h, v)); } for (let i = n; i >= 0; i--) { const v = sc * i / n, h = .5 - Math.abs(v - .5); R.push(P.p(.5 + h, v)); } poly(R, UP[1], 1); } P.rim(); if (on('410', 'w6')) { const c = P.p(u, v); dot(c[0], c[1], 17, K.y); }
  const f = fade('410', 'w9', .4), L = V.p([0, 0, 0]); lantern(V, del, { p: sc, mid: () => bulb(L[0], L[1], 1.0, fade('410', 'w3', .4)) }); if (!(sc > 0)) bulb(L[0], L[1], 1.0, fade('410', 'w3', .4)); if (f > 0) { arrow3(V, [0, 0, 0], D, f, { foot: 1, c: EC, w: .34 }); const e = V.p(D); dot(e[0], e[1], 13, K.y, { a: f }); } wr(A`فانوس بحجرتين`, 1420, 1015, 104, '410', 'w20', { al: 'c', c: K.y });
};

// ---- 411: one knob lifts the lantern ----
const levels = (x, y, del, s, a) => { if (a <= 0) return; const u = del * s / 2; line([[x - 130, y - u], [x + 130, y - u]], { c: HA, w: 12, a }); line([[x - 130, y + u], [x + 130, y + u]], { c: HB, w: 12, a }); if (Math.abs(u) > 24) { const q = Math.sign(u); arrow(x, y, x, y - u + q * 10, { c: EC, w: 7, h: 22, a }); arrow(x, y, x, y + u - q * 10, { c: EC, w: 7, h: 22, a }); } };
const lift = () => {
  const t = B.T, g = linT(w('411', 5), w('411', 7)), del = -2 + 2.6 * Math.sin(1.25 * (t - w('411', 5))) * g, V = view(470, 560, 100, .55 + .10 * (t - at('410')), .26), L = V.p([0, 0, 0]); page(3, A`نريد: أين تقع نقطة التلامس؟`); lantern(V, del, { mid: () => bulb(L[0], L[1], 1.0) }); wr(A`واقف لا يتحرّك`, 1850, 330, 92, '411', 'w2', { c: '#ffe28a' }); knob(1640, 600, 118, del / 5, { a: fade('411', 'w8', .4) }); put(M`\Or{\delta}`, 1640, 840, 130, { al: 'c', p: q('411', 'w15', .5) }); levels(1200, 590, del, 62, fade('411', 'w10', .5)); wr(A`مستويا الذرّة`, 1200, 860, 80, '411', 'w12', { al: 'c' });
};

// ---- 412: four heights, four numbers ----
const ST = [[-5, 0, 'w1'], [-2, -1, 'w5'], [2, 1, 'w10'], [5, 0, 'w15']];
const four = () => {
  const t = B.T, m = i => w('412', +ST[i][2].slice(1)); let del = -5; for (let i = 1; i < 4; i++) del = lerp(del, ST[i][0], io(lin(m(i) - .35, m(i) + .75, t))); const V = view(440, 610, 92, .55 + .10 * (t - at('410')), .26), L = V.p([0, 0, 0]); page(3, A`نريد: أين تقع نقطة التلامس؟`); lantern(V, del, { mid: () => bulb(L[0], L[1], 1.05) }); if (Math.abs(del) > 4.02) bulb(L[0], L[1], 1.05);
  put(M`\Or{\delta}`, 1330, 250, 84, { al: 'c' }); put(M`\Y{C}`, 1680, 250, 84, { al: 'c' }); line([[960, 285], [1820, 285]], { c: '#5f8ea1', w: 4 }); ST.forEach(([d, C], i) => { const a = fade('412', ST[i][2], .4), y = 385 + i * 185; if (a <= 0) return; outline(1080, y + 22 * d / 4, 22, d, { a, w: 4, b: .42 }); put(d < 0 ? (d === -5 ? M`-5` : M`-2`) : (d === 5 ? M`+5` : M`+2`), 1330, y + 34, 96, { al: 'c', a }); const p = pop('412', i === 0 ? 'w4' : i === 1 ? 'w8' : i === 2 ? 'w13' : 'w18', .35); if (p > 0) put(C < 0 ? M`-1` : C > 0 ? M`+1` : M`0`, 1680, y + 40, 124 * Math.min(1.1, p), { al: 'c', c: C ? K.y : K.w }); });
};

// ---- 413: the number of the article jumps at the same places ----
const jump = () => {
  const t = B.T, X = 640, Y = 560, Wc = 1100, h = Wc * 750 / 1372, x0 = X - Wc / 2, y0 = Y - h / 2, px = d => x0 + 115 + (d + 1.2) / 2.4 * 955, pyc = c => y0 + 22 + (2 - c) * 148.7; page(3, A`نريد: أن نقرأ القياس`); card('yjump', X, Y, Wc, fade('413', -.02, .5), { rot: 0 }); wr(A`{m|\text{Yi et al. 2023}}`, x0 + 6, 940, 44, '413', .02, { al: 'l', c: K.s });
  const S = [[w('413', 3), -1.15], [w('413', 6), -1.0], [w('413', 7) + .2, -.72], [w('413', 8), -.5], [w('413', 10), -.08], [w('413', 11), .08], [w('413', 13), .5], [w('413', 14), 1.0], [w('413', 15), 1.15]]; let d = -1.15; for (let i = 1; i < S.length; i++) d = lerp(d, S[i][1], lin(S[i - 1][0], S[i][0], t)); if (t > w('413', 15)) d = 0; const c = Math.abs(d) > .72 ? 0 : d < 0 ? -1 : 1, A0 = fade('413', 'w3', .4);
  if (t < w('413', 15)) { ring(px(d), pyc(c), 30, { c: '#e2562f', w: 9, a: A0 }); if (on('413', 'w6')) put(c < 0 ? M`-1` : c > 0 ? M`+1` : M`0`, 1540, 520, 260, { al: 'c', c: c ? K.y : K.w }); } else { const a = q('413', 'w18', .7); arrow(px(0), pyc(-1) - 6, px(0), lerp(pyc(-1) - 8, pyc(1) + 6, a), { c: '#e2562f', w: 12, h: 38 }); const p = pop('413', 'w20', .4); if (p > 0) num('2', px(0) + 46, pyc(0) + 20, 130 * Math.min(1.1, p), { al: 'l', c: '#c8421f' }); const u = linT(w('413', 21), w('413', 26)), dl = lerp(-2.4, 2.4, io(u)); outline(1540, 560, 78, dl, { a: fade('413', 'w21', .4), b: 1.1, w: 7 }); wr(A`يعبر الحجرتين`, 1540, 985, 100, '413', 'w23', { al: 'c', c: K.y }); }
};
export const s4b = [{ n: 'drawn', from: '410', f: drawn }, { n: 'lift', from: '411', f: lift }, { n: 'four', from: '412', f: four }, { n: 'jump', from: '413', f: jump }];
