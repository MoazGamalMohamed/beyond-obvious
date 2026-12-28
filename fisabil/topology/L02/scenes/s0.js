// s0.js: lines 001-002 and 008-017, the zero moves into the metal, a jump that knows only the temperature, a proof that there is no order, and the road of the lecture
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, axes, TAU, PI, num, group, rng, back } from 'board';
import { wr, pop, fade, page, target, term, tick, cross, under, note, aw, field, zero, vtx, heat, reel, showReel, tag, goat } from './kit.js'; import { card } from 'card'; import { hand, blend, RP } from 'parts';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);
const bare = (goal, id) => { B.board(); if (goal) { target(1832, 104, 15, q(id, 0, .5)); wr(goal, 1800, 120, 60, id, .02); } };

// a flat piece of metal at a slant: outer radius R, hole r, k = flatness (1 = seen from above), h = thickness
const plate = (X, Y, R, r, k, h) => {
  const g = B.g, el = (a, dy) => { g.moveTo(X + a, Y + dy); g.ellipse(X, Y + dy, a, a * k, 0, 0, TAU); }; g.save(); g.fillStyle = '#17404f'; g.beginPath(); el(R, h); g.fill(); g.fillRect(X - R, Y, 2 * R, h);
  if (r > 2) { g.save(); g.beginPath(); el(r, 0); g.clip(); g.fillStyle = '#132129'; g.fillRect(X - r, Y - r, 2 * r, 2 * r + h); g.fillStyle = '#23607a'; g.beginPath(); g.rect(X - r - 4, Y - r - 4, 2 * r + 8, 2 * r + 8 + h); el(r, h); g.fill('evenodd'); g.restore(); }
  const G = g.createLinearGradient(X - R, Y - R * k, X + R * .7, Y + R * k); G.addColorStop(0, '#86cfec'); G.addColorStop(.45, '#4aa0c6'); G.addColorStop(1, '#2f7898'); g.fillStyle = G; g.beginPath(); el(R, 0); if (r > .5) el(r, 0); g.fill('evenodd'); g.strokeStyle = 'rgba(220,245,255,.55)'; g.lineWidth = 3; g.beginPath(); el(R - 1.5, 0); if (r > 4) el(r + 1.5, 0); g.stroke(); g.restore();
};
const ring0 = () => {                                                     // 001-002: the ring of the last meeting; then its hole closes round the zero
  const t = B.T; B.board(); const u = io(linT(w('002', 4), w('002', 8) + .3)), X = lerp(640, 960, u), Y = lerp(560, 480, u), k = lerp(.44, .93, u), R = lerp(500, 390, u), r = lerp(300, 0, u), h = lerp(58, 26, u); plate(X, Y, R, r, k, h);
  if (u < .5) for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + t * .55, p = RP(X, Y, lerp(462, 350, u), k, a); dot(p[0], p[1], 8, '#eaf8ff', { glow: 2.4, a: 1 - 2 * u }); }
  [[lerp(392, 330, u), 24, 86], [235, 17, 80], [145, 11, 72], [62, 5, 54]].forEach(([rj, n, l], j) => { const a0 = j ? ss(rj - 24, rj - 74, r) : 1; if (a0 > 0) alpha(a0, () => { for (let i = 0; i < n; i++) { const a = i / n * TAU + .1 * j, p = RP(X, Y, rj, k, a); hand(p[0], p[1], a + PI / 2 * u, l * (.6 + .4 * a0), 5); } }); });
  zero(X, Y + lerp(14, 0, u), 24, { p: pop('001', 'w9', .5) * (1 + .12 * Math.sin(t * 3) * u) });
  alpha(1 - fade('002', 0, .5), () => { wr(A`عدد يحمي التيّار`, 1850, 420, 96, '001', 'w5', { c: K.y }); wr(A`الصفر في الثقب،`, 1850, 580, 82, '001', 'w9', { c: K.r }); wr(A`خارج المعدن`, 1850, 700, 82, '001', 'w12', { c: K.r }); });
  wr(A`ماذا لو ظهر الصفر في قلب المادّة نفسها؟`, 960, 1010, 96, '002', 'w3', { al: 'c' });
};

// ---- 008-011: the jump. Curves from the flow equations of step 4, scaled to films of five thicknesses; the line is 3.49e-9 g cm^-2 K^-1
const UL = 3.49, TCF = SIM.flow.Tc, FILM = [.42, .68, .95, 1.22, 1.5], rho = (Tc, T) => { if (T > Tc) return 0; const x = T / Tc * TCF, P = SIM.flow.T, J = SIM.flow.Js, top = 2 / PI * TCF; let i = P.findIndex(v => v >= x); if (i < 0) i = P.length - 1; if (i === 0) return UL * Tc * J[0] / top; const a = P[i - 1], b = Math.min(P[i], TCF), Jb = P[i] >= TCF ? top : J[i]; return UL * Tc * lerp(J[i - 1], Jb, cl((x - a) / (b - a))) / top; };
const HE = i => blend('#2f83a8', '#b4ecff', i / 4), XM = 1.8, YM = 7.4;
const film = (a, i, p, o = {}) => { if (p <= 0) return; const Tc = FILM[i], c = HE(i), P = [], x0 = XM * .985; const run = lerp(x0, .02, p); P.push([a.X(x0), a.Y(0)]); if (run >= Tc) P.push([a.X(run), a.Y(0)]); else { P.push([a.X(Tc), a.Y(0)]); for (let j = 0; j <= 60; j++) { const T = lerp(Tc, run, j / 60); P.push([a.X(T), a.Y(rho(Tc, T))]); } } line(P, { c, w: 7, ...o }); if (run < Tc) line([[a.X(Tc), a.Y(0)], [a.X(Tc), a.Y(UL * Tc)]], { c: o.hot ? K.y : c, w: o.hot ? lerp(7, 15, o.hot) : 7, glow: o.hot ? 1 : 0 }); };
const layerIcon = (x, y, i, a) => alpha(a, () => { B.rrect(x - 52, y, 104, 46, 4, '#b06a3c'); const h = 12 + i * 13; B.rrect(x - 52, y - h, 104, h, 3, HE(i)); });
const jump = () => {
  const t = B.T; B.board(); const a = axes(170, 210, 900, 700, [0, XM, 0, YM], { p: q('008', -.12, .6) }); alpha(fade('008', -.05), () => { put(A`درجة الحرارة`, 1070, 1012, 60, { c: K.s }); put(A`الهيليوم المنزلق`, 210, 180, 60, { al: 'l', c: K.s }); put(A`رسم توضيحيّ`, 170, 1006, 46, { al: 'l', c: K.s }); });
  const ex = q('008', 'w3', w('008', 7) + .3 - w('008', 3), u => u), dead = on('008', 'w8') ? q('008', 'w8', .4) : 0, TC = FILM[2], leap = w('008', 9);
  if (t < at('009')) { line(Array.from({ length: 70 }, (_, j) => { const T = lerp(TC, .02, j / 69 * ex); return [a.X(T), a.Y(4.6 * Math.sqrt(Math.max(0, 1 - (T / TC) ** 1.6)))]; }), { c: K.s, w: 6, dash: [18, 12], a: 1 - .65 * dead }); if (dead > 0) cross(a.X(.42), a.Y(3.9), 120, dead, K.r); }
  const p2 = t < leap - .7 ? 0 : t < leap ? lin(leap - .7, leap, t) * (XM * .985 - TC) / (XM * .985 - .02) : lerp((XM * .985 - TC) / (XM * .985 - .02) + .004, 1, io(lin(leap, leap + .8, t))); film(a, 2, p2, { hot: t < at('009') ? ss(leap, leap + .12, t) : 0 }); if (t > leap && t < leap + .7) dot(a.X(TC), a.Y(UL * TC), 14, '#fff3c4', { glow: 6 * (1 - lin(leap, leap + .7, t)) });
  const hot = on('009', 'w6') ? q('009', 'w6', .5) : 0; [3, 4, 1, 0].forEach((i, n) => film(a, i, on('009') ? lin(w('009', 1) + n * .42, w('009', 1) + n * .42 + 1, t) : 0, { hot })); if (hot) film(a, 2, 1, { hot }); if (on('009', 'w9')) FILM.forEach((T, i) => { const k = pop('009', .82 + .03 * i, .4); poly([[a.X(T), a.Y(0) + 8], [a.X(T) - 13 * k, a.Y(0) + 32], [a.X(T) + 13 * k, a.Y(0) + 32]], K.o); });
  // right column
  if (t < at('009') + .4) alpha(1 - fade('009', -.05, .4), () => { card('strange', 1480, 330, 720, fade('008', .04), { sweep: q('008', 'w3', 1.6, u => u) }); note(A`من محاضرة نوبل لكوسترليتز، صفحة 89`, 1850, 480, '008', .1, { z: 46 }); const k = pop('008', 'w9', .35); if (k > 0) group(1480, 740, k, () => put(A`يقفز!`, 0, 0, 190, { al: 'c', c: K.y })); });
  if (on('009', 'w1') && t < at('011') - .3) { const out = 1 - ss(at('011') - .8, at('011') - .35, t); alpha(out, () => { FILM.forEach((_, i) => layerIcon(1200 + i * 135, 900, i, fade('009', .04 + i * .05, .3))); note(A`سُمك الهيليوم`, 1850, 1010, '009', 'w3', { z: 54, c: K.w }); });
    if (t < at('010') - .1) alpha(1 - ss(at('010') - .5, at('010') - .15, t), () => { wr(A`مقدار القفزة تغيّر`, 1850, 420, 84, '009', 'w6', { c: K.y }); wr(A`وموضعها تغيّر`, 1850, 560, 84, '009', 'w8', { c: K.o }); }); }
  if (on('010') && t < at('011') - .3) alpha(1 - ss(at('011') - .8, at('011') - .35, t), () => {
    const dv = io(linT(w('010', 6), w('010', 9))), y0 = 780, S = 62; FILM.forEach((T, i) => { const h = lerp(UL * T, UL, dv) * S * q('010', .1 + .03 * i, .5); B.rrect(1200 + i * 135 - 44, y0 - h, 88, h, 4, K.y); }); if (on('010', 'w10')) { const y = y0 - UL * S; line([[1120, y], [1830, y]], { c: K.g, w: 7, p: q('010', 'w10', .7) }); }
    wr(A`مقدار القفزة`, 1850, 230, 84, '010', 'w3', { c: K.y }); const k = q('010', 'w4', .4); line([[1530, 268], [1850, 268]], { c: K.w, w: 5, p: k }); wr(A`درجة حرارة القفزة`, 1850, 350, 84, '010', 'w6', { c: K.o }); wr(A`لا يتغيّر`, 1375, 298, 92, '010', 'w11', { c: K.g });
  });
  if (on('011', -.03)) { const lk = q('011', 'w4', 1.1); line([[a.X(0), a.Y(0)], [a.X(1.74), a.Y(UL * 1.74)]], { c: K.g, w: 8, p: lk }); FILM.forEach((T, i) => { const k = pop('011', .03 + i * .03, .45); dot(a.X(T), a.Y(UL * T), 17 * k, K.y, { glow: 2.2 }); });
    wr(A`كلّ النقاط على خطّ واحد`, 1850, 300, 82, '011', 'w1', { c: K.g }); wr(A`وميل الخطّ لا يتعلّق:`, 1850, 500, 76, '011', 'w6'); [[A`بعدد الذرّات`, 'w10', 640], [A`ولا بما يحملها`, 'w13', 780]].forEach(([m, c, y]) => { wr(m, 1720, y, 76, '011', c, { c: K.s }); cross(1800, y - 24, 62, q('011', c, .5)); }); }
};
const nobel = () => {                                                     // 012: the measured points and the sentence that tells when they were drawn
  B.board(); card('fig3', 600, 560, 940, fade('012', -.05), { rot: 0 }); card('before', 1490, 330, 700, fade('012', 'w2'), { sweep: q('012', 'w4', 2, u => u) }); note(A`من محاضرة نوبل لكوسترليتز، صفحة 94`, 1850, 480, '012', 'w2', { z: 46 }); wr(A`النقاط أوّلًا،`, 1850, 690, 96, '012', 'w5', { c: K.y }); wr(A`ثمّ عرفا الخطّ`, 1850, 830, 96, '012', 'w8', { c: K.g });
};

// ---- 013-014 ----
const proof = () => {
  const t = B.T; B.board(); const lose = io(linT(w('013', 8), w('013', 12) + .4)), qm = pop('014', 'w6', .5), sh = 0;
  // right: arrows that try to agree
  const X = 1400; wr(A`برهان`, X, 196, 96, '013', 'w6', { al: 'c', c: K.w }); alpha(fade('013', .08), () => field(X, 500, 7, 5, 104, (x, y, i, j) => { const r = rng(i * 7 + j * 31 + 5), a = r() * TAU, b = r() * TAU; return .5 + lose * (1.15 * Math.sin(x * .8 + t * .7 + 1) + .8 * Math.cos(y * .9 - t * .5) + .5 * Math.sin(t * (1 + r()) + a)) + .05 * Math.sin(t * 2 + b); }, { l: 80, w: 7, h: 25 }));
  term(A`النظام`, A`order`, 1850, 852, 66, '013', 'w9', { f2: 'w11' }); note(A`أن تتّفق الأسهم كلّها، مهما ابتعدت`, 1850, 930, '013', 'w9', { z: 52, c: K.w }); wr(A`لا يظهر أبدًا فوق الصفر المطلق`, 1850, 1020, 66, '013', 'w12', { c: K.o });
  // left: the jump
  alpha(on('014', -.03) ? 1 : .42 * fade('013', -.05), () => { const a = axes(150, 300, 560, 440, [0, 1.6, 0, 5], { p: 1 }); const Tc = .95, P = [[a.X(1.55), a.Y(0)], [a.X(Tc), a.Y(0)]]; for (let j = 0; j <= 40; j++) { const T = lerp(Tc, .02, j / 40); P.push([a.X(T), a.Y(rho(Tc, T))]); } line(P, { c: K.c, w: 7 }); line([[a.X(Tc), a.Y(0)], [a.X(Tc), a.Y(UL * Tc)]], { c: K.y, w: 14, glow: on('014', 'w8') ? 2 : 0 }); }); wr(A`تجربة: شيء قفز`, 430, 852, 66, '014', 'w1', { al: 'c' });
  if (qm > 0) group(840, 560, qm, () => put(A`؟`, 0, 60, 300, { al: 'c', c: K.y })); wr(A`فما الذي قفز؟`, 430, 985, 84, '014', 'w6', { al: 'c', c: K.y });
};

// ---- 015-016 ----
let R = null; const riddle = () => {
  const t = B.T; B.board(); R = R || reel(SIM.warm); if (!on('016', -.05)) {
    const u = .02 + .2 * linT(at('015') - .5, w('015', 5)) + .7 * io(linT(w('015', 5), w('015', 7) + .7)) + .06 * linT(w('015', 7) + .7, at('015', 'e') + .8), S = 820; alpha(fade('015', -.08), () => { showReel(R, u, 560, 560, S, { win: [12, 12, 18], c: blend('#5cc8ea', '#ffb28a', ss(.2, .8, u)) }); heat(1060, 900, 560, .15 + .75 * ss(.1, .95, u)); });
    wr(A`لغز اليوم`, 1850, 300, 124, '015', 'w3', { c: K.y }); wr(A`المادّة تتغيّر فجأة`, 1850, 520, 84, '015', 'w5'); wr(A`ولا يظهر فيها نظام`, 1850, 660, 84, '015', 'w8', { c: K.o }); return; }
  const g0 = linT(w('016', 5), w('016', 10) + .3); field(660, 560, 11, 8, 112, (x, y) => vtx(x, y) + PI / 2, { l: (x, y) => 84 * ss(0, .22, g0 * 1.25 - Math.hypot(x, y) / 7.4) * ss(.1, .9, Math.hypot(x, y)), w: 7.5, h: 27, c: K.w }); zero(660, 560, 30, { p: pop('016', 'w5', .5) * (1 + .1 * Math.sin(t * 3)) });
  wr(A`بطل الحلّ: الدوّامة`, 1850, 390, 96, '016', 'w1', { c: K.s }); wr(A`صفر واحد`, 1850, 580, 170, '016', 'w5', { c: K.r }); wr(A`تدور حوله الأسهم كلّها`, 1850, 760, 76, '016', 'w7');
};

// ---- 017: the road ----
const RD = u => [lerp(1950, -30, u), 850 + 46 * Math.sin(u * 8.5 + .6)], SG = [.125, .3125, .5, .6875, .875], CUE = ['w4', 'w8', 'w12', 'w19', 'w23'];
const ICON = [
  () => { for (let i = 0; i < 4; i++) for (let j = 0; j < 2; j++) aw(-87 + i * 58, -32 + j * 62, .5 + .5 * Math.sin(i * 1.1 + j + B.T * 1.2), 50, { c: '#1f7fa3', w: 6, h: 20 }); },
  () => { zero(74, -24, 19); tag(-52, -98, M`?`, { w: 90, s: .98, z: 72, c: '#ff9d43' }); },
  () => { heat(-34, 48, 128, .35 + .3 * Math.sin(B.T * 1.4)); zero(46, -8, 17); },
  () => { line([[-104, 62], [104, -62]], { c: '#2f8f4a', w: 7 }); [[-74, 38], [-34, 27], [6, -10], [44, -20], [82, -54]].forEach(p => dot(...p, 11, '#17404f')); },
  () => { B.rrect(-78, -62, 156, 118, 8, '#fffaf0', { s: '#b9a878', w: 4 }); line([[-54, -30], [54, -30]], { c: '#8d8468', w: 5 }); line([[-54, 0], [54, 0]], { c: '#8d8468', w: 5 }); line([[-66, 14], [66, -16]], { c: '#c0392b', w: 8, p: on('017', 'w23') ? q('017', 'w23', .5) : 0 }); }];
const CAP = [A`نكتب المادّة بالأسهم`, A`نحسب طاقة الدوّامة`, A`متى تكفي الحرارة؟`, A`نعود إلى الخطّ`, A`نسدّد دَينًا`];
const road = () => {
  const t = B.T; B.board(); const p = q('017', -.05, 1.2), P = Array.from({ length: 90 }, (_, i) => RD(i / 89 * p)); line(P, { c: '#4a3a2c', w: 92 }); line(P, { c: '#8a6f52', w: 80 }); line(P, { c: '#d9c9a0', w: 5, dash: [34, 30] });
  wr(A`الطريق خمس خطوات`, 1850, 190, 104, '017', 0, { c: K.y });
  SG.forEach((u, i) => { const [x, y] = RD(u), k = pop('017', CUE[i], .5), hot = k > 0 && (i === 4 || !on('017', CUE[i + 1])); const y0 = y - 380; if (k <= 0) return; line([[x, y - 36], [x, y0 + 110]], { c: '#6f5138', w: 16 }); group(x, y0, k, () => { B.rrect(-165, -128, 330, 262, 18, '#efe5c8', { s: hot ? K.y : '#8a6a4c', w: hot ? 9 : 6 }); group(0, -22, 1, ICON[i]); put(CAP[i], 0, 108, 50, { al: 'c', c: '#22303a' }); }); group(x + 150, y0 - 122, k, () => { dot(0, 0, 36, hot ? K.y : '#c9b98c'); num(i + 1, 0, 19, 56, { al: 'c', c: '#22303a' }); }); });
  const T = [at('017') - .3, ...CUE.map(c => at('017', c) + .25), at('017', 'e') + .6], U = [-.02, ...SG.map(u => u + .035), 1.06]; let i = 0; while (i < T.length - 2 && t > T[i + 1]) i++; const ug = lerp(U[i], U[i + 1], io(cl((t - T[i]) / (T[i + 1] - T[i])))), [gx, gy] = RD(ug); goat(gx, gy - 62, 1.9, -1, ug * 150);
};
export const s0a = [{ n: 'ring0', from: '001', f: ring0 }], s0b = [{ n: 'jump', from: '008', f: jump }, { n: 'nobel', from: '012', f: nobel }, { n: 'proof', from: '013', f: proof }, { n: 'riddle', from: '015', f: riddle }, { n: 'road', from: '017', f: road }];
export { UL, FILM, rho, HE, layerIcon };                                        // step 4 comes back to the same films
