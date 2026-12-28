// s1.js: lines 101-117, a cat that nobody turns: two halves, their stubbornness, the two stages, the plane of shapes, twelve balls and Newton
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rng, n1, back, rrect, clip, rgba } from 'board';
import { wr, pop, fade, page, term, tick, cross, under, view, cat3, cat12, chair3, dial, still94, card, blend, clock, FR, BK, AR } from './kit.js'; import { plotBox } from 'plots';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), CS = SIM.cat, DEG = 180 / PI;
export const AT = u => { const i = cl(u, 0, 1) * (CS.t.length - 1), j = Math.min(CS.t.length - 2, Math.floor(i)), f = i - j, g = k => lerp(CS[k][j], CS[k][j + 1], f); return { aF: g('aF'), aB: g('aB'), psi: g('psi'), f: g('f') }; };            // the simulated cat at the share u of its two loops
const pose = s => ({ aF: PI + s.aF, aB: PI + s.aB, eF: cl((.75 - s.f) / .5), eB: cl((s.f - .25) / .5) });                                                      // feet up at the beginning; legs from the share f

// ---- 101: a body turns and nobody turns it ----
const G0 = A`نريد: كيف يدور جسم، ولا أحد يُديره؟`;
const ask = () => { const t = B.T, u = lin(w('101', 6), at('101', 'e') + .6, t); page(0, G0, { goalAt: ['101', 'w4'] }); const s = AT(io(u) * .5); cat3(view(960, 620, 285, -.42, .16), { ...pose(s), sway: .4 * Math.sin(t * 2) }); };

// ---- 102: two halves and a back that can be twisted ----
const halves = () => {
  const t = B.T; page(0, G0); const tw = on('102', 'w8') ? 1.0 * Math.sin((t - w('102', 8)) * 2.4) : 0; cat3(view(960, 640, 285, -.42, .16), { aF: tw * .5, aB: -tw * .5, eF: 1, eB: 1 }); const p = q('102', 'w3', .6), r = q('102', 'w5', .6); wr(A`النصف الأماميّ`, 1360, 270, 96, '102', 'w3', { al: 'c', c: FR }); arrow(1330, 300, 1225, 440, { c: FR, w: 8, h: 32, p }); wr(A`النصف الخلفيّ`, 560, 270, 96, '102', 'w5', { al: 'c', c: BK }); arrow(590, 300, 690, 440, { c: BK, w: 8, h: 32, p: r });
  const z = q('102', 'w8', .7); if (z > 0) { for (const [x, d] of [[1060, 1], [860, -1]]) { const P = Array.from({ length: 26 }, (_, i) => { const f = lerp(-1.25, 1.25, i / 25) * d; return [x + 34 * Math.cos(f), 612 - 168 * Math.sin(f)]; }); line(P.slice(0, 1 + Math.round(25 * z)), { c: K.w, w: 8 }); if (z >= 1) arrow(...P[23], ...P[25].map((v, i) => v + (P[25][i] - P[23][i]) * 1.4), { c: K.w, w: 8, h: 30 }); } } wr(A`ظهر ينفتل`, 960, 1045, 96, '102', 'w8', { al: 'c' });
};

// ---- 103: the stubbornness, on a swivel chair ----
const chair = () => {
  const t = B.T; page(0, A`نريد: ما الذي يقاوم الدوران؟`); const t0 = at('103') - .5, e = s => { const a = ss(w('103', 7) - .1, w('103', 9), s), b = ss(w('103', 11) - .1, w('103', 13), s), c = ss(w('103', 15), w('103', 16), s), d = ss(w('103', 18), w('103', 18) + .6, s); return 1 - a + b - c + d; }; let ang = 0; const n = 90; for (let i = 0; i < n; i++) { const s = lerp(t0, t, (i + .5) / n); ang += 2.1 / (.22 + .78 * e(s) ** 2) * (t - t0) / n; } const E = cl(e(t));
  chair3(view(560, 960, 330, .2, .22), -.9 - ang, E); const p = fade('103', 'w2'), I = .22 + .78 * E * E, Y = 900, H = 470; alpha(p, () => { rrect(1130, Y - H, 130, H, 10, 'rgba(8,18,24,.55)', { s: '#9fb4bf', w: 4 }); rrect(1136, Y - H * I * .94, 118, H * I * .94, 6, K.o); put(A`عزم القصور`, 1195, Y + 84, 66, { al: 'c', c: K.o }); rrect(1530, Y - H, 130, H, 10, 'rgba(8,18,24,.55)', { s: '#9fb4bf', w: 4 }); rrect(1536, Y - H * .94 * .22 / I, 118, H * .94 * .22 / I, 6, K.c); put(A`سرعة الدوران`, 1595, Y + 84, 66, { al: 'c', c: K.c }); });
  term(A`عزم القصور الذاتيّ`, M`\mathrm{moment\ of\ inertia}\ \ I`, 1850, 285, 84, '103', 'w22', { id2: '9103', f2: 0, c: K.o });
};

// ---- 104: what one half gains the other half loses ----
const zero = () => {
  const t = B.T; page(0, A`نريد: ماذا يعني أن لا أحد يُديرها؟`); const u = on('104', 'w5') ? .5 - .5 * Math.cos((t - w('104', 5)) * 1.5) : 0, psi = 1.9 * u; cat3(view(960, 520, 235, -.42, .16), { aF: PI + .75 * psi, aB: PI - .25 * psi, eF: 0, eB: 1 }); const a = fade('104', 'w5'), b = fade('104', 'w11'); dial(1640, 480, 135, .75 * psi, FR, { a }); wr(A`الأمام`, 1640, 700, 76, '104', 'w7', { al: 'c', c: FR }); dial(280, 480, 135, -.25 * psi, BK, { a: b }); wr(A`الخلف`, 280, 700, 76, '104', 'w12', { al: 'c', c: BK });
  wr(M`\Or{I_F}\,\dd\Or{\alpha_F}=-\,\Sl{I_B}\,\dd\Sl{\alpha_B}`, 960, 900, 118, '104', 'w15', { al: 'c' }); wr(A`الزخم الزاويّ صفر`, 1850, 1035, 72, '104', 'w22', {}); wr(M`\mathrm{angular\ momentum}=0`, 1240, 1035, 68, '9104', 0, { al: 'r', c: K.c });
};

// ---- 105-108: the trick in two stages ----

const state = t => {                                                                                            // twist psi, legs, and the two angles, step by step as the voice says it; share of the front .75 with its legs in, .25 with its legs out
  const S = (id, a, b, d = 0) => ss(w(id, a) - .1, w(id, b) + d, t); if (t < at('106') - .45) { const x = S('105', 2, 7, .3), psi = 2.2 * x; return { psi, eF: 0, eB: 1, aF: .75 * psi, aB: -.25 * psi }; }
  const fIn = S('106', 1, 3), bOut = 1, tw = S('106', 8, 12), sw = S('107', 2, 6), un = S('107', 8, 12); const eF = 1 - fIn + sw, eB = bOut - sw + S('108', 6, 9), psi = PI * (tw - un), aF = .75 * PI * tw - .25 * PI * un; return { psi, eF, eB, aF, aB: aF - psi };
};
const step = (n, m, y, id, f, z = 80) => { const k = pop(id, f, .4); if (k > 0) group(1812, y - 26, k, () => { ring(0, 0, 38, { c: K.y, w: 5 }); num(n, 0, 22, 62, { al: 'c', c: K.y }); }); wr(m, 1745, y, z, id, f, {}); };
const trick = () => {
  const t = B.T, s = state(t), two = on('106', -.05), fin = on('108', -.02); page(0, on('108', -.02) ? A`نريد: ماذا بقي بعد الحلقة؟` : A`نريد: كيف تدور، والزخم الزاويّ صفر؟`); cat3(view(1120, 560, 262, -.42, .16), { aF: PI + s.aF, aB: PI + s.aB, eF: s.eF, eB: s.eB, sway: .2 * Math.sin(t * 2.2) }); dial(270, 400, 140, s.aF, FR); put(A`الأمام`, 470, 425, 84, { al: 'l', c: FR }); dial(270, 740, 140, s.aB, BK); put(A`الخلف`, 470, 765, 84, { al: 'l', c: BK });
  if (!two) { wr(A`قصور أقلّ: يدور كثيرًا`, 1850, 1000, 80, '105', 'w4', { c: FR }); wr(A`قصور أكبر: يرجع قليلًا`, 960, 1000, 80, '105', 'w10', { c: BK }); }
  else if (!on('107', -.03)) { step(1, A`ضُمّي الأماميّتين ومُدّي الخلفيّتين`, 272, '106', 'w1', 66); step(2, A`افتلي ظهرك`, 1010, '106', 'w8'); }
  else if (!fin) { step(3, A`اعكسي الأرجل`, 278, '107', 'w2'); step(4, A`فُكّي الفتل`, 1010, '107', 'w8'); }
  else { wr(A`الظهر كما كان`, 1850, 265, 84, '108', 'w1', { c: K.s }); wr(A`والأرجل كما كانت`, 1180, 265, 84, '108', 'w6', { c: K.s }); wr(A`والقطّة كلّها دارت!`, 1120, 1010, 116, '108', 'w10', { al: 'c', c: K.y }); }
};

// ---- 109: Marey read it in his pictures ----
const marey = () => {
  page(0, A`نريد: أن نقرأ هذا في صور {m|\text{Marey}}`); const a = fade('109', .02), b = fade('109', 'w17'); [[1620, 4, a], [1200, 9, b]].forEach(([x, i, k]) => { if (k > 0) alpha(k, () => { rrect(x - 178, 186, 356, 760, 10, '#0b0f11', { s: '#2c3a42', w: 3 }); still94(i, x, 566, 740); }); }); wr(A`أوّلًا`, 1620, 1030, 84, '109', 'w8', { al: 'c', c: K.y }); wr(A`ثمّ`, 1200, 1030, 84, '109', 'w17', { al: 'c', c: K.y });
  card('marey', 510, 330, 830, fade('109', 'w3', .5), { rot: 0, sweep: q('109', 'w10', 4.2, u => u) }); wr(A`الأماميّتان مضمومتان`, 940, 610, 84, '109', 'w10', { c: FR }); wr(A`والخلفيّتان ممدودتان`, 940, 730, 84, '109', 'w15', { c: BK }); wr(A`ثمّ ينعكس الوضع`, 940, 860, 84, '109', 'w17', {}); put(A`{m|\text{Nature 51, 81 (1894)}}`, 940, 1010, 46, { c: K.s, a });
};

// ---- 110-111: one line of mathematics ----
const maths = () => {
  const t = B.T; page(0, A`نريد: كم درجةً تدور؟`); const u = .5 - .5 * Math.cos(Math.max(0, t - at('110')) * 1.1), psi = 1.8 * u; cat3(view(390, 480, 165, -.42, .16), { aF: PI + .75 * psi, aB: PI - .25 * psi, eF: 0, eB: 1 });
  wr(A`زاوية الفتل`, 1850, 292, 86, '110', 'w4', {}); wr(M`\psi=\Or{\alpha_F}-\Sl{\alpha_B}`, 860, 292, 100, '110', 'w5', { al: 'l' }); wr(A`حصّة الأمام`, 1850, 512, 86, '110', 'w7', {}); wr(M`f=\dfrac{\Sl{I_B}}{\Or{I_F}+\Sl{I_B}}`, 860, 512, 100, '110', 'w10', { al: 'l' });
  wr(M`\Or{I_F}\,\dd\Or{\alpha_F}+\Sl{I_B}\left(\dd\Or{\alpha_F}-\dd\psi\right)=0`, 960, 760, 84, '111', 'w1', { al: 'c', c: K.s }); wr(M`\dd\Or{\alpha_F}=f\,\dd\psi`, 960, 935, 150, '111', 'w4', { al: 'c' }); wr(A`في كلّ خطوة`, 1850, 1030, 84, '111', 'w11', { c: K.y });
};

// ---- 112-114: the plane of shapes ----
const PB = plotBox(960, 235, 800, 640, [0, 4], [0, 1]), CX = 2.0, CY = .5, blob = u => { const f = PI - TAU * u; return [CX + 1.42 * Math.cos(f) * (1 + .10 * Math.sin(2 * f)), CY + .33 * Math.sin(f) * (1 + .13 * Math.cos(2 * f))]; }, BL = Array.from({ length: 161 }, (_, i) => blob(i / 160));
const ANG = (() => { const R = [0]; for (let i = 1; i < BL.length; i++) R.push(R[i - 1] + (BL[i][1] + BL[i - 1][1]) / 2 * (BL[i][0] - BL[i - 1][0])); return R; })();
const plane = () => {
  const t = B.T, no = on('114', -.02), back2 = on('114', 'w13'); page(0, no ? A`نريد: هل للسرعة دور؟` : A`نريد: أن نرى الجواب في صورة`); const a = fade('112', 'w3'); alpha(a, () => PB.frame({})); wr(A`الفتل {m|\psi}`, PB.x0 + PB.W, 975, 76, '112', 'w5', {}); arrow(PB.x0 + 330, 950, PB.x0 + 520, 950, { c: K.w, w: 6, h: 26, p: q('112', 'w6', .6) }); wr(A`الحصّة {m|f}`, PB.x0 - 30, 330, 76, '112', 'w8', {}); arrow(PB.x0 - 110, 560, PB.x0 - 110, 390, { c: K.w, w: 6, h: 26, p: q('112', 'w9', .6) });
  let u = no ? 1 : lin(w('112', 11), w('112', 17) - .1, t), run = u; const X = v => PB.x(v[0]), Y = v => PB.y(v[1]); if (no && !back2) { const T = t - w('114', 6), v = T < 0 ? 0 : T < 1.4 ? T / 1.4 : Math.min(1, (T - 1.4) / 4.2); run = v; } let pt = blob(cl(run)), ang = ANG[Math.round(cl(run) * 160)];
  if (!back2) { const f = fade('112', 'w17', .8); if (f > 0) poly(BL.map(v => [X(v), Y(v)]), K.g, .42 * f); const n = Math.round(u * 160); line(BL.slice(0, n + 1).map(v => [X(v), Y(v)]), { c: K.w, w: 8 }); for (const k of [40, 120]) if (n > k + 3) arrow(X(BL[k]), Y(BL[k]), X(BL[k + 3]), Y(BL[k + 3]), { c: K.w, w: 8, h: 38 }); if (f > 0) put(A`المساحة`, PB.x(2), PB.y(.47), 96, { al: 'c', c: K.g, a: f }); }
  else { const T = t - w('114', 14), v = .5 - .5 * Math.cos(PI * cl(T / 2.6) * 2), P = Array.from({ length: 41 }, (_, i) => [lerp(.6, 3.3, i / 40), .5 + .20 * Math.sin(i / 40 * 4)]), k = Math.round(v * 40); line(P.map(v => [X(v), Y(v)]), { c: K.w, w: 8 }); pt = P[k]; ang = 0; for (let i = 1; i <= k; i++) ang += (P[i][1] + P[i - 1][1]) / 2 * (P[i][0] - P[i - 1][0]); }
  if (on('112', 'w10')) dot(X(pt), Y(pt), 19, K.y); const show = on('112', 'w10') ? pt : [.6, .5], A0 = on('112', 'w10') ? ang : 0; cat3(view(370, 640, 158, -.42, .16), { aF: PI + A0, aB: PI + A0 - (show[0] - blob(0)[0]) * (on('112', 'w10') ? 1 : 0), eF: cl((.83 - show[1]) / .66), eB: cl((show[1] - .17) / .66) });
  if (!no) { wr(M`\Gr{\alpha}=\oint f\,\dd\psi`, 380, 330, 100, '113', 'w4', { al: 'c' }); wr(A`أدارتها حلقة!`, 400, 1010, 100, '113', 'w7', { al: 'c', c: K.y }); }
  else { wr(M`\Gr{\alpha}=\oint f\,\dd\psi`, 380, 330, 100, '113', 'w4', { al: 'c' }); wr(A`لا زمن في المعادلة`, 400, 930, 76, '114', 'w1', { al: 'c' }); wr(back2 ? A`لا مساحة، لا دوران` : A`أسرع أو تمهّل: الزاوية هي هي`, back2 ? 400 : 480, 1035, back2 ? 84 : 72, '114', back2 ? 'w18' : 'w6', { al: 'c', c: back2 ? K.r : K.c }); }
};

// ---- 115-116: the cat of twelve balls ----
const VN = view(660, 560, 152, -.72, .20), newton = () => {
  if (on('116', 'w6')) return bent(); const t = B.T, F = CS.film, t0 = at('115', 'w10') - .2, t1 = w('116', 5) + .2, u = lin(t0, t1, t), i = u * (F.length - 1), j = Math.min(F.length - 2, Math.floor(i)), f = i - j, P = F[j].map((v, k) => lerp(v, F[j + 1][k], f)), k = pop('115', 'w3', .6), s = AT(u); page(0, A`نريد: أن نختبر النتيجة بقانون نيوتن وحده`); if (k > 0) group(660 * (1 - k), 560 * (1 - k), k, () => cat12(VN, P));
  wr(A`{m|12} كرة`, 1850, 300, 92, '115', 'w5', {}); wr(A`العضلات نوابض`, 1850, 420, 92, '115', 'w8', { c: K.g }); wr(M`m\,\ddot{\boldsymbol r}=\boldsymbol F`, 1850, 560, 100, '115', 'w13', { al: 'r' }); const b = fade('115', 'w10'); dial(1330, 800, 150, s.aF, FR, { a: b }); dial(1690, 800, 150, s.aB, BK, { a: b }); alpha(b, () => { put(A`الأمام`, 1330, 1030, 76, { al: 'c', c: FR }); put(A`الخلف`, 1690, 1030, 76, { al: 'c', c: BK }); });
  if (on('116', 'w1')) { wr(A`حلقتان`, 250, 960, 92, '116', 'w1', { al: 'c' }); wr(M`180^\circ`, 660, 1010, 130, '116', 'w3', { al: 'c', c: K.y }); }
};
// ---- 116 (end): a real cat bends its back too ----
const bent = () => { const t = B.T; page(0, A`نريد: أن نختبر النتيجة بقانون نيوتن وحده`); alpha(fade('116', 'w6', .4), () => { [[1500, 2], [1130, 7], [760, 12], [390, 18]].forEach(([x, i], j) => { const k = pop('116', 'w' + [6, 7, 8, 11][j], .4); if (k > 0) group(x, 570, k, () => { rrect(-168, -372, 336, 744, 10, '#0b0f11', { s: '#2c3a42', w: 3 }); still94(i, 0, 0, 730); }); }); }); wr(A`القطّة الحقيقيّة تثني ظهرها: حلقة واحدة تكفي`, 960, 1050, 80, '116', 'w8', { al: 'c' }); };

// ---- 117: thirty loops by dice ----
const PD = plotBox(1010, 290, 780, 620, [-35, 35], [-35, 35]);
const dice = () => {
  const t = B.T, R = CS.random, r = rng(11); page(0, A`نريد: هل تصحّ النتيجة لأيّ حلقة؟`); const a = fade('117', 'w8'); alpha(a, () => { PD.frame({ xt: [-30, 0, 30], yt: [-30, 0, 30], z: 48 }); }); wr(A`المساحة من الرسم {m|(^\circ)}`, 1790, 1045, 72, '117', 'w11', { c: K.g }); wr(A`الزاوية من نيوتن {m|(^\circ)}`, 1010, 262, 72, '117', 'w8', { al: 'l' }); line([[PD.x(-35), PD.y(-35)], [PD.x(35), PD.y(35)]], { c: K.g, w: 6, p: q('117', 'w16', .8) });
  R.forEach((v, i) => { const k = back(lin(0, .3, t - lerp(w('117', 11), w('117', 15) + .4, i / R.length))); if (k > 0) dot(PD.x(v[1] * DEG), PD.y(v[0] * DEG), 11 * k, K.w); });
  for (let i = 0; i < 6; i++) { const k = pop('117', 'w' + (2 + i % 3), .5), x = 250 + (i % 3) * 235, y = 420 + Math.floor(i / 3) * 290, c = Array.from({ length: 4 }, () => [r() * TAU, .10 + .25 * r()]); const P = Array.from({ length: 91 }, (_, j) => { const f = j / 90 * TAU; let R0 = 74; c.forEach(([p, m], n) => { R0 += 58 * m * Math.cos((n + 1) * f + p) / (n * .6 + 1); }); return [x + R0 * 1.12 * Math.cos(f), y - R0 * Math.sin(f)]; }); if (k > 0) alpha(cl(k), () => { rrect(x - 108, y - 122, 216, 244, 12, 'rgba(8,18,24,.55)', { s: K.d, w: 3 }); poly(P, K.g, .35); line(P, { c: K.w, w: 6 }); }); }
  const z = lin(w('117', 6) - .1, w('117', 7) + .9, t); if (z > 0) for (const [k, x0, x1, n] of [[1, -100, 330, 5], [2, -260, 600, 3]]) { const x = lerp(x0, x1, io(z)), y = 900 - 120 * Math.abs(Math.sin(z * 9 + k)) * (1 - z), f = (1 - z) * 9 * k; B.g.save(); B.g.translate(x, y); B.g.rotate(f); rrect(-50, -50, 100, 100, 18, '#f4f1e6', { s: '#0a1216', w: 4 }); for (const [px, py] of n === 5 ? [[-24, -24], [24, -24], [0, 0], [-24, 24], [24, 24]] : [[-24, -24], [0, 0], [24, 24]]) dot(px, py, 9, '#14242c'); B.g.restore(); } wr(A`{m|30} حلقة عشوائيّة`, 480, 1035, 80, '117', 'w2', { al: 'c' });
};
export const s1a = [{ n: 'ask', from: '101', f: ask }, { n: 'halves', from: '102', f: halves }, { n: 'chair', from: '103', f: chair }, { n: 'zero', from: '104', f: zero }, { n: 'trick', from: '105', f: trick }, { n: 'marey', from: '109', f: marey }, { n: 'maths', from: '110', f: maths }, { n: 'plane', from: '112', f: plane }, { n: 'newton', from: '115', f: newton }, { n: 'dice', from: '117', f: dice }];
export { bent };
