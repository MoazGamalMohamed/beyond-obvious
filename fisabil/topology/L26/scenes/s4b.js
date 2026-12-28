// s4b.js: lines 410-414: four halves in 36 rooms driven by gates, what the computer finds for four braids, the trembling hand, and the arrow that comes home while the braid stays wound
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, cl, lerp, io, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rrect } from 'board';
import { page, wr, pop, fade, cross, tick, linT, w, since, glow, src, view, ball3, arrow3, lampOf, bloch, turning, trailOf, app, rotA, braid, middle, strands, hand3, rooms, seats, blend, SC, PLUS, MINUS, PAIR, EX, EY, EZ, AZ, EL, TM } from './kit.js';
import { Q } from './s4.js';
const G1 = A`نريد: أن نترك الأنصاف تتحرّك وحدها`, G2 = A`نريد: يدًا ترتجف`, G3 = A`نريد: هل لكلّ ضفيرة متّجه مختلف؟`;
// ---- 410 ----
const machine = () => {
  page(3, G1, { goalAt: ['410', 'w3'] }); const T = SIM.two, m = T.open.length, a = fade('410', 'w3', .5), u = cl(linT(w('410', 8), w('410', 16) + .5)), X = 960, Y = 800, s = 57; if (!on('410', 'w3')) { put(A`نسأل الحاسوب`, 960, 600, 150 * pop('410', 'w1', .4), { al: 'c', c: K.c }); return; }
  rooms(T, u * (m - 1), X, Y, s, { a }); seats(T, u * (m - 1), X, Y, s).forEach(([x, y], i) => { const up = y < Y - 40; num(String(i + 1), up ? x - 74 : x, up ? y + 26 : Y + 118, 80, { al: 'c', c: SC[i], a: fade('410', 'w6', .5) }); });
  num('36', 1850, 330, 100, { al: 'r', c: K.y, a }); put(A`غرفة`, 1715, 325, 88, { al: 'r', a }); const f = fade('410', 'w6', .4); num('4', 1850, 465, 100, { al: 'r', c: K.y, a: f }); put(A`أنصاف`, 1715, 460, 88, { al: 'r', a: f });
  wr(M`\ii\hbar\,\frac{\partial\psi}{\partial t}=H(t)\,\psi`, 110, 400, 104, '410', 'w12', {}); wr(A`بلا ضفائر منّا!`, 960, 1050, 88, '410', 'w17', { al: 'c', c: K.y });
};
// ---- 411: four braids: the arrow that the computer finds (gold) and the arrow of the rule (white, dashed) ----
const four = () => {
  page(3, G1); const L = [['2', [2], 1660, 'w1'], ['22', [2, 2], 1195, 'w5'], ['12', [1, 2], 725, 'w8'], ['21', [2, 1], 260, 'w10']]; for (const [k, W, X, c] of L) { const a = fade('411', c, .5); if (a <= 0) continue; const v = SIM.braid[k]; bloch(X, 490, 172, v, { a, names: 0 }); strands(middle(braid(W, 4), 4), X, 950, 58, 235, { p: q('411', c, 1.2), w: 19, a }); }
  if (on('411', 'w5')) { const a = fade('411', 'w6', .4); lampOf(1195 - 46, 262, .38, 1, { a }); lampOf(1195 + 46, 262, .38, 1, { a }); } const f = fade('411', 'w12', .5); if (f > 0) { put(M`\neq`, 492, 520, 120, { al: 'c', c: K.y, a: fade('411', 'w10', .4) }); put(A`الفرق بين الحاسوب والقاعدة: أقلّ من {m|\ 1/200}`, 960, 1045, 80, { al: 'c', c: K.g, a: f }); }
};
// ---- 412: sixty dances with a trembling hand ----
const tremble = () => {
  const t = B.T; page(3, G2, { goalAt: ['412', 'w2'] }); const H = SIM.hand, n = H.braid.length, a = fade('412', 'w2', .5), b = fade('412', 'w11', .5), m1 = Math.floor(n * cl(linT(w('412', 5), w('412', 10) + .6))), m2 = Math.floor(n * cl(linT(w('412', 18), w('412', 27)))), sh = 9 * Math.sin(t * 17) * (on('412', 'w4') ? 1 : 0), R = 268, Y = 655;
  const fan = (X, D, m, al, c) => { if (al <= 0) return; const V = view(X, Y, R, 1.15, .16, 0); alpha(al, () => { ball3(V, [0, 0, 0], 1, { back: () => { for (let i = 0; i < m; i++) { const h = D[i] * PI / 180, p = V.p([0, Math.sin(h), Math.cos(h)]), o = V.p([0, 0, 0]); line([[o[0], o[1]], [p[0], p[1]]], { c, w: 5, a: .55 }); dot(p[0], p[1], 9, c, {}); } } }); }); };
  fan(480, H.braid.map(e => 90 + e), m1, a, K.y); fan(1420, H.arrow, m2, b, '#ff9a7a'); put(A`بتّ الضفيرة`, 480, 1022, 88, { al: 'c', c: K.y, a }); put(A`البتّ العاديّ`, 1420, 1022, 88, { al: 'c', c: '#ff9a7a', a: b });
  const e2 = fade('412', 'w26', .4), e1 = fade('412', 'w32', .4); put(M`30^{\circ}`, 1420, 345, 130, { al: 'c', c: '#ff9a7a', a: e2 }); put(M`<0.1^{\circ}`, 480, 345, 130, { al: 'c', c: K.y, a: e1 }); if (a > 0) { num(String(Math.max(m1, m2)), 950, 720, 130, { al: 'c', c: '#fff', a }); put(A`رقصة`, 950, 830, 84, { al: 'c', c: K.s, a }); hand3(960 + sh, 560 + sh * .6, .62, 1, { a }); }
};
// ---- 413, 414: four exchanges of 2 and 3 ----
const W4 = [2, 2, 2, 2], F4 = middle(braid(W4, 4), 4);
const fourTimes = () => {
  page(3, G3, { goalAt: ['413', 'w5'] }); const a = fade('413', 'w2', .5); strands(F4, 520, 1010, 150, 760, { p: cl(linT(w('413', 2), w('413', 6) + .4)), w: 38, a }); const b = fade('413', 'w7', .4), V = bloch(1390, 660, 270, null, { a: b, names: 0 }); if (V && b > 0) put(M`?`, 1390, 730, 220, { al: 'c', c: K.y, a: b }); put(A`أين المتّجه؟`, 1390, 330, 96, { al: 'c', c: K.y, a: b }); put(A`وهل تنحلّ الضفيرة؟`, 1390, 1035, 92, { al: 'c', c: '#ffcf6e', a: fade('413', 'w10', .4) }); TM(960, 640, at('413', 'e'), at('414', 0) - .2);
};
const home = () => {
  const t = B.T; page(3, G3); const T0 = w('414', 1) - .1, W = [[EX, -4 * Q, T0, w('414', 4) + .4]], P = turning(W, t); strands(F4, 520, 1010, 150, 760, { w: 38 }); bloch(1390, 620, 270, app(P, EZ), { names: 0, trail: trailOf(W, t, EZ, 60) }); wr(A`عاد المتّجه إلى مكانه`, 1390, 290, 84, '414', 'w1', { al: 'c', c: K.y }); if (on('414', 'w5')) glow(520, 630, 420, 460, .25 * fade('414', 'w5', .5), '255,207,110'); wr(A`والضفيرة ما زالت ملفوفة!`, 1390, 990, 84, '414', 'w5', { al: 'c', c: '#ffcf6e' });
};
const memory = () => {
  page(3, G3); strands(F4, 520, 1010, 150, 760, { w: 38, c: SC.map(c => blend(c, '#1a323c', .55)) }); wr(A`ضفائر مختلفة`, 1390, 400, 112, '414', 'w9', { al: 'c' }); wr(A`والمتّجه واحد!`, 1390, 570, 112, '414', 'w12', { al: 'c', c: MINUS }); wr(A`هل نصل إلى كلّ اتّجاه؟`, 1390, 820, 112, '414', 'w15', { al: 'c', c: K.y });
};
export const s4b = [{ n: 'machine', from: '410', f: machine }, { n: 'four', from: '411', f: four }, { n: 'tremble', from: '412', f: tremble }, { n: 'fourTimes', from: '413', f: fourTimes }, { n: 'home', from: '414', f: home }, { n: 'memory', from: '414', cue: 'w9', f: memory }];
