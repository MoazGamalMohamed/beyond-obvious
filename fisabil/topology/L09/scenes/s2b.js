// s2b.js: lines 209-216: the other end pulls the level out of the middle, the guard is sent away, the ten dots of Sydney, their current, a question
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip, wd, rng } from 'board';
import { page, wr, pop, fade, term, tick, cross, hang, atom, bridge, street, wall, roof, clock, plotBox, card, ratio, electron, sentry, glow, TM, IN, OUT, HC, AA, BB, WOOD, RS, gapBox, handOf, mute, bars, linT, w, seq, src } from './kit.js'; import { G2 } from './s2.js';
const X5 = (x0, a) => j => [x0 + (j + .28) * a, x0 + (j + .72) * a], R2 = '#ffb35c', GL = A`نريد: حالة الحافّة في المختبر`;
// ---- 209: the first one who can: the other resident ----
const twins = (n, x0, a, y, r, H, o = {}) => { const X = X5(x0, a); street(x0, a, n, y, { s1: .5, s2: 1, r: 27, w: 38, up: 60, dn: 64, roofs: 0 }); const m = o.m ?? 0; for (let j = 0; j < n; j++) { const h = H * r ** j, g = H * r ** (n - 1 - j); rrect(X(j)[0] - 24, y - 48 - h, 48, h, 4, RS); rrect(X(j)[1] - 24, y - 48 - g, 48, g, 4, R2); } if (m > 0) { const f = u => Math.pow(r, u); for (const s of [0, 1]) line(Array.from({ length: 60 }, (_, i) => { const u = i / 59 * (n - 1); return [s ? X(n - 1)[1] - u * a : X(0)[0] + u * a, y - 60 - H * f(u)]; }), { c: s ? R2 : RS, w: 6, p: m }); } };
const split = () => {
  page(1, G2); const t = B.T, m = q('209', 'w14', 1.1), u = io(linT(w('209', 19), w('209', 22) + .3)); twins(5, 100, 214, 830, .52, 300, { m }); const Y = gapBox(1290, 330, 540, 560, [], { mid: 1 }), d = .30 * u; for (const s of [1, -1]) line([[1350, Y(s * d + (1 - u) * s * .028)], [1770, Y(s * d + (1 - u) * s * .028)]], { c: s > 0 ? RS : R2, w: 13, glow: 1 }); if (u > .3) for (const s of [1, -1]) arrow(1560, Y(0), 1560, Y(s * d) + s * 14, { c: K.w, w: 8, h: 24, p: cl(u * 1.6 - .5) });
  wr(A`حالة الطرف الآخر`, 1140, 345, 108, '209', 'w9', { c: R2 }); wr(A`يلتقي الذيلان`, 640, 1030, 108, '209', 'w14', { al: 'c', c: K.y }); wr(A`واحد يصعد، وواحد ينزل`, 1850, 1030, 84, '209', 'w19', {});
};
// ---- 210: how far apart ----
const Fs = M`E=\pm\,\Pu{t_2}\,(1-\Gr{r}^2)\,\Gr{r}^{N}`;
const amount = () => {
  page(1, G2); const t = B.T, X = 150, Y = 440, z = 158; wr(Fs, X, Y, z, '210', .03, { al: 'l', d: 2.4 }); hang(Fs, X, Y, z, [5, 9], A`احتمال البيت الأوّل`, '210', 'w2', { c: K.w, dy: 78 }); hang(Fs, X, Y, z, [12, 12], A`عدد البيوت`, '210', 'w5', { c: K.y, up: 1, dy: 60 }); hang(Fs, X, Y, z, OUT, A`الجسر الخارجيّ`, '210', 'w3', { c: OUT, dy: 78 });
  const n0 = linT(w('210', 5), w('210', 12) + .2), P = plotBox(250, 660, 780, 300, [2, 12.4], [0, .2]); alpha(fade('210', 'w5', .5), () => { P.frame({}); for (let N = 3; N <= 12; N++) { const s = cl(n0 * 10 - (N - 3)), h = .75 * .5 ** N * 2; if (s > 0) { line([[P.x(N), P.y(.1 - h / 2)], [P.x(N), P.y(.1 + h / 2)]], { c: K.s, w: 4 }); for (const k of [-1, 1]) dot(P.x(N), P.y(.1 + k * h / 2), 12, k > 0 ? RS : R2); if (N % 3 === 0) num(String(N), P.x(N), P.y0 + P.H + 64, 58, { al: 'c', c: K.s }); } } put(M`E`, P.x0 + 24, P.y0 + 66, 72, { al: 'l', c: K.s, a: 0 }); put(M`\frac{E}{\Pu{t_2}}`, P.x0 - 100, P.y0 + 190, 74, { al: 'r', c: K.s }); num('0', P.x0 - 18, P.y(.1) + 18, 52, { al: 'r', c: K.s }); num('0.1', P.x0 - 18, P.y(.2) + 36, 52, { al: 'r', c: K.s }); for (const v of [.1]) line([[P.x0, P.y(v)], [P.x0 + P.W, P.y(v)]], { c: K.s, w: 2, a: .5 }); put(M`N`, P.x(11), P.y0 + P.H + 70, 74, { al: 'c', c: K.y }); });
  const k = q('210', 'w13', .8); wr(A`{m|N=30}`, 1850, 700, 118, '210', 'w13', { c: K.y }); put(M`E\approx 7\times10^{-10}\,\Pu{t_2}`, 1850, 860, 96, { al: 'r', p: q('210', 'w16', .8) }); wr(A`أقلّ من جزء من مليار!`, 1850, 1010, 88, '210', 'w17', { c: RS });
};
// ---- 211: the second one: whoever sends the guard away ----
const shift = () => {
  page(1, G2); const t = B.T, go = io(linT(w('211', 2), w('211', 4) + .5)), u = io(linT(w('211', 4), w('211', 11) + .2)), a = 300, x0 = 100, y = 830, n = 3, X = X5(x0, a); street(x0, a, n, y, { s1: .42, s2: 1, r: 34, w: 46, up: 90, dn: 80, roofs: 0 }); if (u > 0) for (let j = 0; j < n; j++) { const [x] = X(j); rrect(x - 42, y - 60 * u, 84, 60 * u + 38, 8, '#d9b03c'); atom(x, y - 60 * u, 34, 0); }
  alpha(1 - go * .999, () => sentry(330 + 700 * go * 0 - 420 * go, 660, 1.35, { look: -1, walk: go > 0 ? t * 9 : 0 })); const b = Math.sqrt(.36 + .16 * u * u), Y = gapBox(1200, 320, 600, 580, [], { mid: 1 }), e = .42 * u; line([[1260, Y(e)], [1740, Y(e)]], { c: RS, w: 15, glow: 1 }); if (u > .2) arrow(1690, Y(0), 1690, Y(e) + 16, { c: K.w, w: 8, h: 26, p: cl(u * 1.4) }); { const v = q('211', 'w15', .5); if (v > 0) { line([[1260, Y(-e)], [1740, Y(-e)]], { c: K.s, w: 6, dash: [14, 14], a: .8 }); cross(1500, Y(-e), 74, v); } }
  wr(A`نرفع طاقة الأولى`, 1040, 440, 92, '211', 'w4', { c: K.y }); wr(A`التناظر يثبّت الطاقة في الوسط`, 1850, 1030, 80, '211', 'w16', { c: K.y });
};
// ---- 212: ten dots of phosphorus in silicon ----
const sydney = () => {
  page(1, GL); const t = B.T, a = fade('212', 'w3', .6), b = fade('212', 'w21', .6), c = fade('212', 'w29', .6); card('sydney', 1500, 420, 660, a, { rot: .01, sweep: q('212', 'w9', 1.2) }); src(M`\text{Kiczynski et al.}`, 1500, 580, a, 46); src(M`\text{Nature 606, 694 (2022)}`, 1500, 644, a, 46); card('twinA', 590, 470, 1000, b, {}); card('twinB', 590, 800, 1000, c, {});
  wr(A`عشر بقع من الفوسفور`, 1850, 780, 88, '212', 'w11', {}); wr(A`لكلّ بقعة شريك`, 590, 316, 84, '212', 'w25', { al: 'c', c: K.g }); wr(A`عند كلّ طرف بقعة وحيدة`, 590, 1032, 72, '212', 'w31', { al: 'c', c: RS });
};
// ---- 213: the current through them ----
const flow = () => {
  page(1, GL); const a = fade('213', 'w5', .5), b = fade('213', 'w13', .5); card('flowA', 480, 645, 540, a, {}); card('flowB', 1280, 610, 760, b, {}); wr(A`لا تيّار عند الوسط`, 480, 1020, 88, '213', 'w8', { al: 'c' }); wr(A`تيّار عند الوسط نفسه!`, 1280, 930, 92, '213', 'w15', { al: 'c', c: RS }); wr(A`التوأم الأوّل`, 480, 330, 84, '213', 'w5', { al: 'c', c: K.g }); wr(A`التوأم الثاني`, 1280, 330, 84, '213', 'w13', { al: 'c', c: RS }); wr(A`قمّتان: الإلكترونات تتنافر`, 1280, 1048, 80, '213', 'w19', { al: 'c', c: K.y });
};
// ---- 214-215: a question ----
const quiz = () => {
  page(1, A`سؤال`); const t = B.T, an = on('215', -.02), a = 330, x0 = 90, y = 760, n = 5, X = X5(x0, a), k = pop('214', 'w3', .5); street(x0, a, n, y, { s1: .42, s2: 1, r: 38, w: 50, up: 90, dn: 96, rh: 88 }); if (k > 0) for (let j = 0; j < n; j++) { const x = X(j)[1]; B.g.save(); rrect(x - 40 * k, y - 40 * k, 80 * k, 80 * k, 16, '#7ad0a0', { s: '#2f7f56', w: 6 }); B.g.restore(); } for (let j = 0; j < n; j++) { rrect(X(j)[0] - 26, y - 100 - 200 * .3 ** j, 52, 200 * .3 ** j, 4, RS); }
  wr(A`الذرّات الثانية من عنصر مختلف`, 1850, 400, 96, '214', 'w3', {}); if (!an) { wr(A`وحالة الطرف الأوّل؟`, 1850, 990, 108, '214', 'w9', { c: RS }); const u = cl((t - at('214', 'e')) / 4); if (u > 0) arc(250, 960, 76, PI / 2, PI / 2 - TAU * (1 - u), { c: K.y, w: 14 }); }
  else { wr(A`لا تتحرّك!`, 90, 420, 132, '215', 'w1', { al: 'l', c: RS }); wr(A`سعاتها هناك صفر`, 1850, 990, 84, '215', 'w5', { c: BB }); const g = fade('215', 'w11', .6); if (g > 0) { for (let j = 0; j < n; j++) { const h = 200 * .3 ** (n - 1 - j) * g; rrect(X(j)[1] - 26, y - 100 - h - 0, 52, h, 4, R2); } wr(A`الثانية تتحرّك معها`, 700, 990, 92, '215', 'w17', { al: 'c', c: R2 }); } }
};
// ---- 216: must he exist? ----
const ask = () => { page(1, G2); const Y = gapBox(230, 300, 620, 640, [[0, 1, 0]], { mid: 1 }); wr(A`لماذا طاقتها صفر`, 1850, 420, 108, '216', 'w2', {}); tick(1290, 400, 80, q('216', 'w4', .5)); wr(A`لماذا لا بدّ من وجودها؟`, 1850, 800, 112, '216', 'w8', { c: K.y }); };
export const s2b = [{ n: 'split', from: '209', f: split }, { n: 'amount', from: '210', f: amount }, { n: 'shift', from: '211', f: shift }, { n: 'sydney', from: '212', f: sydney }, { n: 'flow', from: '213', f: flow }, { n: 'quiz2', from: '214', f: quiz }, { n: 'ask2', from: '216', f: ask }];
