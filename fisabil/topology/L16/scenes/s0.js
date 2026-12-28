// s0.js: lines 001-009: a lattice of light in Zurich, the shake in a circle and the drift to the side, four pages of 1988, the toy, the fountain and the goat, two questions, the five steps
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rng, rrect, clip } from 'board';
import { page, wr, pop, fade, road, goat, cross, tick, blend, shade, linT, w, since, src, grad, view, honey, patch, place, heart, hexa, sym, tri, fount3, water, basin, kat, horseshoe, glow, card, guard, plotBox, S3, UPF, DNF, AA, BB, NEUT } from './kit.js';
const HOT = '#ff6a52';
// light wells: a warm spot at every atom place of the honeycomb
export const wells = (X, Y, S, H, a = 1) => { const P = place(X, Y, S); alpha(a, () => { honey(X, Y, S, H, { r: 0, c: ['#7a4038', '#7a4038', '#7a4038'], w: S * .09, a: (i, j, k) => k === 'a' || k === 'b' ? 0 : .8 }); for (const [i, j] of H) { const [x, y] = P(i, j); for (const v of [y, y - S]) { glow(x, v, S * .42, S * .42, .95, '255,96,70'); dot(x, v, S * .1, '#ffd9b8', { a: .9 }); } } }); };
const lamp = (x, y, r) => { const g = B.g; g.save(); g.translate(x, y); g.rotate(r); rrect(-58, -30, 116, 60, 10, '#55656e', { s: '#1b262c', w: 4 }); rrect(48, -15, 24, 30, 5, '#9fb0b8'); dot(-28, 0, 9, HOT); g.restore(); }, mirror = (x, y, r) => { const g = B.g; g.save(); g.translate(x, y); g.rotate(r); rrect(-9, -52, 18, 104, 5, '#cfe0e8', { s: '#5f727c', w: 4 }); g.restore(); };
const beam = (x0, y0, x1, y1, wd, a) => { const n = Math.hypot(x1 - x0, y1 - y0) || 1, u = [(y1 - y0) / n * wd, -(x1 - x0) / n * wd], G = grad(x0 + u[0], y0 + u[1], x0 - u[0], y0 - u[1], [0, .2, .35, .5, .65, .8, 1].map(v => [v, `rgba(255,106,82,${(.42 * a * Math.exp(-(((v - .5) / .19) ** 2))).toFixed(3)})`])); poly([[x0 + u[0], y0 + u[1]], [x1 + u[0], y1 + u[1]], [x1 - u[0], y1 - u[1]], [x0 - u[0], y0 - u[1]]], G); };
export const whirl = (x, y, r, f, dir, o = {}) => { const c = o.c || K.c, wd = o.w ?? 7, h = f + dir * PI / 2, e = [x + r * Math.cos(f), y - r * Math.sin(f)]; line(Array.from({ length: 45 }, (_, i) => { const g = f - dir * (4.6 * (1 - i / 44)); return [x + r * Math.cos(g), y - r * Math.sin(g)]; }), { c, w: wd, a: o.a ?? 1 }); arrow(e[0] - 4 * Math.cos(h), e[1] + 4 * Math.sin(h), e[0] + wd * 4 * Math.cos(h), e[1] - wd * 4 * Math.sin(h), { c, w: wd, h: wd * 3.8, a: o.a ?? 1 }); };        // an arrow that turns: dir = 1 counter-clockwise
// ---- 001: walls of light ----
const zurich = () => {
  const t = B.T; page(0, null); const X = 610, Y = 640, S = 92, L = fade('001', 'w7', .8), H = patch(X - 330, X + 330, Y - 290, Y + 250, X, Y, S), P = place(X, Y, S), b = ss(0, .7, since('001', 'w7'));
  lamp(150, 590, 0); mirror(1085, 590, 0); lamp(610, 1010, -PI / 2); mirror(610, 205, PI / 2); beam(215, 590, 215 + 860 * b, 590, 250, 1); beam(610, 945, 610, 945 - 725 * b, 290, 1); clip(230, 215, 850, 735, () => wells(X, Y, S, H, L));
  const k = fade('001', 'w14', .6), R = rng(40); H.forEach(([i, j], n) => { for (const m of [0, 1]) { const f = R() * TAU, e = R(), [x, y] = P(i, j); if (e < .7) kat(x + 9 * Math.cos(f + t * (5 + 3 * e)), y - m * S + 9 * Math.sin(1.3 * f + t * (6 - 2 * e)), 19, k); } });
  wr(A`زيورخ`, 1850, 350, 104, '001', 'w2', { c: K.s }); wr(M`2014`, 1500, 350, 104, '001', 'w3', { al: 'r', c: K.s }); wr(A`Optical lattice`, 1850, 572, 50, '001', 'w9', { al: 'r', c: K.c }); wr(A`شبيكة من ضوء الليزر`, 1850, 500, 80, '001', 'w7', { c: '#ff9d86' }); wr(A`ذرّات بوتاسيوم`, 1850, 640, 80, '001', 'w15', { c: '#8fe6b8' }); wr(M`{}^{40}\mathrm{K}`, 1350, 640, 86, '001', 'w16', { al: 'r', c: '#8fe6b8' }); wr(A`شحنة الذرّة:`, 1850, 800, 84, '001', 'w17', {}); wr(M`0`, 1395, 806, 120, '001', 'w19', { al: 'r', c: K.y });
  const m = fade('001', 'w22', .5); if (m > 0) alpha(m, () => { horseshoe(1450, 935, .92, PI); cross(1450, 930, 150, q('001', 'w22', .6)); }); wr(A`لا يديرها`, 1850, 960, 84, '001', 'w22', { c: K.r });
};
// ---- 002-003: the shake and the drift ----
const drift = () => {
  const t = B.T, two = on('003'), X = 600, Y = 640, S = 62, tw = w('002', 9), dir = two ? (t < w('003', 1) + .9 ? 1 : -1) : 1, k = t < tw ? 0 : two ? 1 : ss(0, .6, t - tw), turn = two ? 1 - Math.abs(1 - 2 * cl((t - w('003', 1)) / 1.8)) : 0, amp = 17 * k * (1 - turn * .999), f = dir * (t - tw) * 5.2, dx = amp * Math.cos(f), dy = -amp * Math.sin(f); page(0, null);
  clip(80, 170, 1040, 870, () => { wells(X + dx, Y + dy, S, patch(X - 540, X + 540, Y - 480, Y + 420, X, Y, S), 1); B.g.fillStyle = 'rgba(12,24,30,.28)'; B.g.fillRect(80, 170, 1040, 870); });
  const start = [600, 930], path = (u, m) => [start[0] + m * 330 * io(u) ** 1.35, start[1] - 560 * u * (1 - .26 * Math.abs(m) * u)], seg = (a, b, m, c) => { const u = linT(a, b); return { u, p: path(u, m), draw: () => { if (u > 0) line(Array.from({ length: 41 }, (_, i) => path(i / 40 * u, m)), { c, w: 8, dash: [18, 14], a: .9 }); } }; };
  const a = seg(w('002', 1), w('002', 7) + .5, 0, K.w), b = seg(w('002', 20) - .7, at('002', 'e') + .3, 1, K.y), c = seg(w('003', 3) - .6, w('003', 6) + .6, -1, K.y); a.draw(); if (b.u > 0) alpha(two ? .45 : 1, b.draw); if (two) c.draw();
  const back = ss(w('002', 8), w('002', 9) + .3, t), fz = ss(at('003') - .1, at('003') + .8, t), pos = two ? (c.u > 0 ? c.p : [lerp(path(1, 1)[0], start[0], fz), lerp(path(1, 1)[1], start[1], fz)]) : b.u > 0 ? b.p : [lerp(a.p[0], start[0], back), lerp(a.p[1], start[1], back)]; const cx = pos[0] + dx * .6, cy = pos[1] + dy * .6, R = rng(7);
  glow(cx, cy, 92, 92, .8, '110,240,170'); for (let i = 0; i < 26; i++) { const r = 58 * Math.sqrt(R()), h = R() * TAU + t * (.6 + R()); kat(cx + r * Math.cos(h), cy + r * Math.sin(h), 12); }
  arrow(130, 960, 130, 700, { c: K.o, w: 13, h: 40, p: q('002', 'w1', .6) }); put(A`دفع`, 200, 850, 62, { al: 'l', c: K.o, p: q('002', 'w1', .5) });
  if (k > 0) { const x = 985, y = 305; dot(x, y, 104, '#0d1a21', { a: .82 * k }); whirl(x, y, 66, f, dir, { a: k, w: 9 }); }
  const o = two ? .32 : 1; wr(A`دفعوها إلى الأمام`, 1850, 360, 78, '002', 'w1', { a: o }); wr(A`وهزّوا الشبيكة في دائرة`, 1850, 500, 78, '002', 'w9', { c: K.c, a: two ? .7 : 1 }); wr(M`4\times 10^{3}`, 1850, 640, 96, '002', 'w14', { al: 'r', c: K.c, a: two ? .7 : 1 }); wr(A`مرّة في الثانية`, 1560, 632, 70, '002', 'w17', { c: K.c, a: two ? .7 : 1 });
  if (!two) wr(A`فانساقت إلى الجانب!`, 1850, 850, 96, '002', 'w20', { c: K.y }); else { wr(A`نعكسها فينعكس الجانب`, 1850, 790, 78, '003', 'w1', { c: K.y }); wr(A`انحناء بيري`, 1850, 920, 92, '003', 'w16', { c: K.g }); wr(A`كيف صنعه الاهتزاز؟`, 1850, 1040, 78, '003', 'w18', { c: K.y }); }
};
// ---- 004-005: four pages of 1988 ----
export const SHEET = (() => { const L = []; for (let i = -4; i <= 4; i++) for (let j = -4; j <= 4; j++) if (Math.abs(i + j) <= 2 && Math.abs(i - j) <= 5) L.push([i, j]); return L; })();
const paper = () => {
  const t = B.T, two = on('005'); page(0, null); card('hal', 600, 340, 850, fade('004', 'w9', .7), { rot: 0, sweep: q('004', 'w20', 1.6) });
  const a = fade('005', 'w1', .7), v = ss(0, 1.6, since('005', 'w12')); if (a > 0) alpha(a, () => { const V = view(600, 850, 66, .32 + .16 * Math.sin(t * .22), .52, .012); fount3(V, SHEET, 1, 1.5 * v, { z: 1.7 }); });
  const o = two ? .5 : 1; wr(A`قبل التجربة`, 1850, 350, 72, '004', 'w5', { c: K.s, a: o }); wr(M`1988`, 1850, 480, 116, '004', 'w12', { al: 'r', c: K.s, a: o }); wr(A`دنكن هالدين`, 1850, 610, 96, '004', 'w18', { a: two ? .8 : 1 });
  if (!two) { wr(A`أربع صفحات`, 1850, 760, 88, '004', 'w22', { c: K.y }); return; }
  wr(A`مجال يصعد وينزل`, 1850, 760, 84, '005', 'w13', { c: UPF }); wr(A`والمحصّلة {m|0}`, 1850, 880, 88, '005', 'w20', { c: UPF }); wr(A`ومع ذلك: هضبة هول!`, 1850, 1015, 88, '005', 'w29', { c: K.y });
};
// ---- 006: the toy ----
const medal = (x, y, r, s) => { if (s <= 0) return; group(x, y, s, () => { poly([[-60, -r - 118], [-14, -r - 118], [26, -r + 24], [-20, -r + 24]], '#2f6fb0'); poly([[60, -r - 118], [14, -r - 118], [-26, -r + 24], [20, -r + 24]], '#3f86cf'); dot(0, 0, r, '#a8741c'); dot(0, 0, r * .92, '#ffd45e'); ring(0, 0, r * .76, { c: '#b98426', w: 5 }); num('2016', 0, r * .19, r * .56, { al: 'c', c: '#5a3c08' }); }); };
const toy = () => {
  const t = B.T, g = B.g; page(0, null); const s = pop('006', 'w3', .55), u = .5 + .5 * Math.sin(t * .9), X = 560 + 60 * Math.sin(t * .9), Y = 840; card('nob', 600, 350, 900, fade('006', 'w5', .7), { rot: 0, sweep: q('006', 'w11', 1.2) });
  if (s > 0) group(X, Y, Math.min(1.05, s), () => { line([[330, 60], [430, 20], [520 - 60 * Math.sin(t * .9), -30]], { c: '#c9a26b', w: 7 }); ring(532 - 60 * Math.sin(t * .9), -36, 18, { c: '#e8c48f', w: 7 }); rrect(-330, 40, 660, 44, 14, '#c9773a', { s: '#6d3b17', w: 5 }); for (const x of [-230, 230]) { dot(x, 100, 54, '#2f6fb0'); dot(x, 100, 40, '#4f94d8'); for (let i = 0; i < 4; i++) { const f = i * PI / 2 - (X / 54); line([[x, 100], [x + 38 * Math.cos(f), 100 + 38 * Math.sin(f)]], { c: '#ffd45e', w: 7 }); } dot(x, 100, 10, '#ffd45e'); } const V = view(0, 6, 66, .5, .5, .01); fount3(V, SHEET.filter(([i, j]) => Math.abs(i - j) <= 4 && Math.abs(i + j) <= 1), 1, 1.35, { z: 1.7 }); });
  wr(A`«لعبة»`, 1850, 370, 128, '006', 'w3', { c: K.y }); wr(A`والغرافين يومها`, 1850, 540, 80, '006', 'w7', {}); wr(A`خيال علميّ`, 1850, 670, 104, '006', 'w12', { c: K.c }); medal(1420, 905, 88, pop('006', 'w16', .5)); wr(A`نوبل`, 1850, 890, 104, '006', 'w17', { c: K.y });
};
// ---- 007: the fountain ----
const fountain = () => {
  const t = B.T; page(0, null); const X = 500, Y = 900, go = io(linT(w('007', 14), w('007', 19) + .3)), wet = ss(0, .8, since('007', 'w20')), up = ss(0, 1.6, since('007', 'w1')); line([[80, 975], [1130, 975]], { c: '#4c6a5a', w: 12 }); water(X, Y, 560, 330, up); basin(X, Y, 330);
  const a = fade('007', 'w4', .5), b = fade('007', 'w7', .5); arrow(X, 640, X, 640 - 210 * a, { c: K.w, w: 17, h: 52, a }); for (const m of [-1, 1]) arrow(X + m * 300, 560, X + m * 325, 560 + 200 * b, { c: K.w, w: 13, h: 42, a: b });
  const gx = lerp(1230, 905, go), sh = wet > .4 ? 4 * Math.sin(t * 34) * Math.exp(-((t - w('007', 21)) % 1.6) * 2) : 0; goat(gx + sh, 915, 2.05, -1, go < 1 ? t * 9 : 0, { still: go >= 1, head: wet * .22, nod: 3 * wet }); if (go > .75) { const r = rng(5); for (let i = 0; i < 18; i++) { const u = (t * (1.1 + .5 * r()) + r()) % 1, x = gx - 95 + 170 * r(); dot(x, 740 + 190 * u, 4 + 2 * r(), '#a9e0fa', { a: (1 - u) * ss(.75, 1, go) }); if (wet > 0) dot(gx - 70 + 140 * r(), 930 + 40 * u, 4, '#7fc9ee', { a: (1 - u) * wet }); } }
  wr(A`يصعد في الوسط`, 1850, 370, 84, '007', 'w4', { c: K.c }); wr(A`وينزل حوله`, 1850, 500, 84, '007', 'w7', { c: K.c }); wr(A`المحصّلة {m|0}`, 1850, 660, 104, '007', 'w12', { c: K.y }); wr(A`والعنزة؟`, 1850, 830, 88, '007', 'w14', {}); wr(A`مبتلّة!`, 1850, 990, 116, '007', 'w21', { c: K.c });
};
// ---- 008: two questions ----
const two = () => {
  const t = B.T, a = fade('008', 'w4', .6), b = fade('008', 'w11', .6), h = on('008', 'w11'); page(0, null); wr(A`سؤالا اليوم`, 1850, 220, 100, '008', 'w1', { c: K.y });
  alpha(a * (h ? .55 : 1), () => { const V = view(330, 480, 52, .4 + .12 * Math.sin(t * .3), .5, .012); fount3(V, SHEET.filter(([i, j]) => Math.abs(i - j) <= 4), 1, 1.4, { z: 1.6 }); const p = q('008', 'w6', .8); line([[720, 560], [830, 560], [830, 420], [1010, 420]], { c: K.y, w: 12, p }); line([[700, 610], [1040, 610]], { c: K.s, w: 4 }); }); wr(A`كيف تظهر هضبة هول،`, 1850, 410, 78, '008', 'w4', { a: h ? .6 : 1 }); wr(A`ومحصّلة المجال {m|0}؟`, 1850, 530, 78, '008', 'w8', { c: UPF, a: h ? .6 : 1 });
  alpha(b, () => { const f = t * 5, dx = 12 * Math.cos(f), dy = -12 * Math.sin(f), H = patch(120, 560, 720, 1040, 340, 880, 50); clip(100, 700, 500, 340, () => wells(340 + dx, 880 + dy, 50, H, 1)); whirl(690, 870, 50, f, 1, { w: 8 }); const m = fade('008', 'w17', .5); alpha(m, () => { horseshoe(930, 850, 1.05, PI); cross(930, 850, 150, q('008', 'w17', .6)); }); });
  wr(A`وكيف يفعل الاهتزاز`, 1850, 800, 78, '008', 'w11', {}); wr(A`فعل المغناطيس؟`, 1850, 930, 88, '008', 'w16', { c: K.c });
};
// ---- 009: the road ----
const lobe = (s, n, c) => poly(Array.from({ length: 31 }, (_, i) => [(-1 + i / 30) * 92 * 1 + (s > 0 ? 92 : 0), -n * 58 * Math.sin(PI * i / 30)]), c);
const path = () => {
  const t = B.T; page(0, null); road('009', A`الطريق`, ['w4', 'w11', 'w16', 'w20', 'w24'], [
    () => guard(-14, 34, .36),
    () => { hexa(0, 0, 82, '#cdbb8c'); for (const [a, b] of [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0]]) { const P = i => [82 * Math.sin(-i * PI / 3), -82 * Math.cos(-i * PI / 3)]; line([P(a), P(b)], { c: '#8a7a55', w: 7 }); } tri(0, 0, 82, 0, { c: '#7a3fb8', w: 7, h: 22, in: .1 }); sym(0, 0, 17, true, { c: '#7a3fb8' }); },
    () => { for (const [s, n, c] of [[-1, 1, '#c26a2c'], [-1, -1, '#c26a2c'], [1, 1, '#2f7fa8'], [1, -1, '#2f7fa8']]) lobe(s, n, c); line([[-100, 0], [100, 0]], { c: '#8a7a55', w: 4 }); line([[0, -78], [0, 78]], { c: '#8a7a55', w: 4 }); num('1', 46, 14, 46, { al: 'c', c: '#fff' }); num('−1', -50, 14, 46, { al: 'c', c: '#fff' }); },
    () => { rrect(-88, -52, 176, 116, 16, '#8fb4c2'); const f = (t * .35) % 1, P = [[-96, 72], [96, 72], [96, -60], [-96, -60], [-96, 72]], Lg = [192, 132, 192, 132], n = 648; let u = f * n, i = 0; while (u > Lg[i]) { u -= Lg[i]; i++; } const x = lerp(P[i][0], P[i + 1][0], u / Lg[i]), y = lerp(P[i][1], P[i + 1][1], u / Lg[i]); line(P, { c: '#b2402f', w: 8 }); dot(x, y, 15, '#22303a'); },
    () => { poly([[-18, -74], [18, -74], [18, -22], [62, 66], [-62, 66], [-18, -22]], '#cfe3ea'); poly([[-34, 10], [34, 10], [62, 66], [-62, 66]], '#5cc8ea'); rrect(-26, -84, 52, 14, 4, '#8a9aa2'); for (let i = 0; i < 4; i++) dot(-24 + i * 16, 48 - ((t * 24 + i * 19) % 44), 5, '#e8f8ff'); }], [A`أيّ تناظر يجعل العدد صفرًا؟`, A`الطريق المختصر`, A`مخطّط الأطوار`, A`الحافّة`, A`المختبر`]);
};
export const s0 = [{ n: 'zurich', from: '001', f: zurich }, { n: 'drift', from: '002', f: drift }, { n: 'paper', from: '004', f: paper }, { n: 'toy', from: '006', f: toy }, { n: 'fountain', from: '007', f: fountain }, { n: 'two', from: '008', f: two }, { n: 'path', from: '009', f: path }];
