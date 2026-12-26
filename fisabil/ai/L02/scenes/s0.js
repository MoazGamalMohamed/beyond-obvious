// s0.js: lines 001-017: the lemon without yellow, Maxwell's colour top of 1855, the colour that needs negative light, the machine that reads handwritten digits, three questions
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, TAU, PI, num, group, clip, back } from 'board';
import { wr, pop, fade, page, tick, cross, w, linT, RL, GL, BL, WG, YEL, TUR, BAD, OK, PAPER, INK, SIM, spec, rainbow, lamp, lemon, eye, digit, ref } from './kit.js'; import { card } from 'card';
const P = -1;
// ---- 001-005: the lemon on the screen, then through the magnifying glass ----
const inLemon = (x, y) => { const a = .35, X = x * Math.cos(a) - y * Math.sin(a), Y = x * Math.sin(a) + y * Math.cos(a); return (X / 142) ** 2 + (Y / 96) ** 2 < 1; };
const phone = () => {
  page(P, null); const t = B.T, z = ss(w('002', 1), at('003') + .1, t), PX = 520, PY = 600, day = 1 - z * .55;
  alpha(day, () => { rrect(PX - 235, 170, 470, 850, 58, '#0a0f12', { s: '#7d8f98', w: 8 }); rrect(PX - 210, 205, 420, 780, 30, '#f7f5ec'); rrect(PX - 60, 184, 120, 12, 6, '#2c3a42'); lemon(PX, PY, 1.18 * (1 + .012 * Math.sin(t * 1.6))); });
  if (!on('002', -.02)) { wr(A`لونها أصفر؟`, 1500, 560, 150, '001', 'w8', { al: 'c', c: YEL }); return; }
  // the glass moves over the lemon; the round window shows the lamps of the screen
  const gx = lerp(1000, 1380, z), gy = lerp(300, 580, z), R = lerp(120, 340, z), cw = lerp(30, 78, z); line([[PX + 30, PY], [gx - R * .9, gy - 40]], { c: K.s, w: 3, dash: [12, 10], a: z }); ring(PX + 30, PY, 30, { c: K.w, w: 5, a: z });
  const g = B.g; g.save(); g.beginPath(); g.arc(gx, gy, R, 0, TAU); g.clip(); g.fillStyle = '#05090b'; g.fillRect(gx - R, gy - R, 2 * R, 2 * R); const n = Math.ceil(R / cw) + 1, blue = .06; for (let j = -n; j <= n; j++) for (let i = -n; i <= n; i++) { const x = gx + i * cw, y = gy + j * cw, u = cw * .24, h = cw * .74; [[RL, 1], [GL, .9], [BL, blue]].forEach(([c, k], m) => { g.globalAlpha = .1 + .9 * k; g.fillStyle = m === 0 ? '#ff3b30' : m === 1 ? '#3ddc55' : '#3a6bff'; g.beginPath(); g.roundRect(x + (m - 1) * cw * .31 - u / 2, y - h / 2, u, h, cw * .06); g.fill(); }); } g.restore();
  ring(gx, gy, R, { c: '#cfd9de', w: 20 }); ring(gx, gy, R + 12, { c: '#5b6d77', w: 5 }); line([[gx + R * .74, gy + R * .74], [gx + R * 1.12, gy + R * 1.12]], { c: '#8a6a4c', w: 44 });
  if (on('003', 'w5')) { const L = [[A`أحمر`, RL, 'w6', 1], [A`أخضر`, GL, 'w7', 1], [A`أزرق`, BL, 'w8', on('004') ? .12 : 1]]; L.forEach(([m, c, f, k], i) => { const p = pop('003', f, .4); if (p > 0) { lamp(890, 235 + i * 125, .62 * p, c, k); } }); } 
  if (on('003', 'w9')) wr(A`ولا مصباح أصفر!`, 1330, 1030, 84, '003', 'w12', { c: YEL });
};
const who = () => { page(P, null); const t = B.T, k = fade('005', -.1); alpha(k, () => { lemon(960, 400, 1.55); }); wr(A`من يصنع الأصفر؟`, 960, 720, 150, '005', 'w1', { al: 'c', c: YEL }); const a = pop('005', 'w5', .4), b = pop('005', 'w7', .4); if (a > 0) group(1500, 880, a, () => { rrect(-50, -90, 100, 180, 16, '#0a0f12', { s: '#7d8f98', w: 6 }); rrect(-38, -70, 76, 136, 6, '#f7f5ec'); lemon(0, 0, .22); }); if (b > 0) eye(420, 880, .75 * b); };
// ---- 006-008: Maxwell and the colour top ----
const top = (x, y, s, sp, o = {}) => group(x, y, s, () => { const g = B.g, mix = ss(5, 14, sp), a = o.a ?? 0; line([[0, 0], [0, 235]], { c: '#8a6a4c', w: 20 }); poly([[-16, 228], [16, 228], [0, 268]], '#5b4130'); g.save(); g.scale(1, .42); const S = o.S, tot = S.reduce((u, v) => u + v[1], 0); let u = a; S.forEach(([c, v]) => { g.globalAlpha = 1; g.fillStyle = c; g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, 300, u, u + v / tot * TAU); g.closePath(); g.fill(); u += v / tot * TAU; }); g.globalAlpha = mix; g.fillStyle = o.mix; g.beginPath(); g.arc(0, 0, 300, 0, TAU); g.fill(); g.globalAlpha = 1; g.strokeStyle = '#d9c9a0'; g.lineWidth = 10; g.beginPath(); g.arc(0, 0, 303, 0, TAU); g.stroke(); g.restore(); line([[0, -8], [0, -190]], { c: '#8a6a4c', w: 20 }); dot(0, -195, 17, '#b98452'); });
const maxw = () => {
  page(P, null); const t = B.T, h = on('008', -.02), t0 = at('007', 'w5'), v = t < t0 ? .15 : 1, ang = (t < t0 ? t * .15 : t0 * .15 + (t - t0) * 2.2 + Math.min(12, (t - t0) ** 2)) , sp = h ? lerp(4, 16, ss(w('008', 1), w('008', 5), t)) : 1.5; const p = fade('006', 'w10', .8);
  wr(M`1855`, 1850, 330, 210, '006', 'w1', { al: 'r', c: K.y }); wr(A`جيمس كلارك ماكسويل`, 1850, 500, 108, '006', 'w10'); wr(A`عمره 23 سنة`, 1850, 620, 76, '006', 'w13', { c: K.s });
  alpha(fade('006', 'w6'), () => top(560, 560, 1.32, sp, { a: ang, S: [['#d8402c', 59], ['#1f9c5a', 41]], mix: '#b59a3c' })); wr(A`أقراص من الورق الملوّن`, 560, 1010, 66, '007', 'w8', { al: 'c', c: K.s });
  if (h) { const y = 860; const k = [pop('008', 'w8', .4), pop('008', 'w10', .4), pop('008', 'w13', .4)]; if (k[0] > 0) dot(1700, y, 74 * k[0], '#d8402c'); if (k[1] > 0) { put(M`+`, 1570, y + 34, 110, { al: 'c' }); dot(1440, y, 74 * k[1], '#1f9c5a'); } if (k[2] > 0) { arrow(1330, y, 1230, y, { c: K.w, w: 9, h: 32 }); dot(1120, y, 82 * k[2], '#b59a3c'); wr(A`قريب من الأصفر`, 1120, y + 160, 66, '008', 'w11', { al: 'c', c: YEL }); } }
};
// ---- 009-011: an equation whose terms are colours ----
const colours = () => {
  page(P, null); const t = B.T; wr(A`معادلة حدودها ألوان!`, 1850, 215, 104, '009', 'w6', { c: K.y }); card('eq1', 960, 395, 1500, q('010', -.05, .7), { sweep: q('010', 'w2', 1.4, v => v), rot: -.004 }); if (!on('010', 'w4')) return;
  const D = [['37', '#d8402c', A`أحمر`, 1660, 'w5', 'w8'], ['27', '#3558c9', A`أزرق`, 1280, 'w9', 'w12'], ['36', '#1f9c5a', A`أخضر`, 900, 'w13', 'w16']], y = 690; D.forEach(([n, c, m, x, f, f2], i) => { const k = pop('010', f, .4); if (k <= 0) return; num(n, x + 48, y + 34, 116 * k, { al: 'l', c: WG }); dot(x - 40, y, 62 * k, c); put(m, x - 20, y + 150, 64, { al: 'c', p: fade('010', f2) }); if (i < 2) put(M`+`, x - 172, y + 34, 90, { al: 'c', p: fade('010', D[i + 1][4]) }); });
  const e = pop('010', 'w17', .4); if (e > 0) { put(M`=`, 700, y + 34, 100, { al: 'c' }); num('100', 460, y + 34, 120, { al: 'l', c: WG }); dot(375, y, 62 * e, '#8c8f8f'); wr(A`رماديّ`, 440, y + 150, 64, '010', 'w19', { al: 'c' }); }
  wr(A`لون × عدد، ثمّ نجمع`, 1850, 990, 92, '011', 'w1'); wr(A`وهكذا تحسب الشبكات العصبيّة`, 90, 985, 70, '011', 'w10', { al: 'l', c: K.c }); if (!on('011')) wr(A`(الرماديّ: مزيج من الأبيض والأسود)`, 90, 985, 52, '010', 'w18', { al: 'l', c: K.s });
};
// ---- 012-013: the colour that needs negative light ----
const turq = () => {
  page(P, null); const t = B.T, X = nm => 180 + (nm - 420) / 270 * 1560; rainbow(180, 230, 1560, 170, 420, 690, { p: q('012', 'w1', 1.2) }); const k = pop('012', 'w5', .5); if (k > 0) { line([[X(500), 200], [X(500), 430]], { c: K.w, w: 9 }); ring(X(500), 315, 118 * k, { c: K.w, w: 9 }); wr(A`فيروزيّ نقيّ`, X(500), 535, 84, '012', 'w6', { al: 'c', c: TUR }); }
  const L = [[RL, 'أحمر'], [GL, 'أخضر'], [BL, 'أزرق']], neg = on('013', 'w4'); L.forEach(([c], i) => { const p = pop('012', .55 + i * .05, .4), x = 1500 - i * 250, v = neg ? (i === 0 ? 0 : .8) : .5 + .5 * Math.sin(t * 2.3 + i * 2); if (p > 0) lamp(x, 720, 1.25 * p, c, v); }); if (on('012', 'w14')) { put(M`\ne`, 720, 755, 150, { al: 'c', c: BAD, p: q('012', 'w16', .5) }); const m = pop('012', 'w11', .5); if (m > 0) { rrect(350, 625, 210 * m, 190 * m, 24, TUR); } }
  if (neg) { const p = pop('013', 'w7', .5); if (p > 0) { put(M`-`, 1500, 600, 170 * p, { al: 'c', c: BAD }); } wr(A`ضوء سالب؟`, 960, 1000, 150, '013', 'w10', { al: 'c', c: K.y }); }
};
// ---- 014-015: digits written by hand ----
const hands = () => {
  page(P, null); const t = B.T, S = 132, X0 = 140, Y0 = 215; SIM.grid.forEach((s, i) => { const c = i % 10, r = Math.floor(i / 10), k = back(cl((t - at('014', 'w5') + .3) * 2.2 - (c + r) * .16)); if (k <= 0) return; const x = X0 + (9 - c) * (S + 30), y = Y0 + r * (S - 4), z = (S - 16) * k; digit(s, x + S / 2 - z / 2, y + S / 2 - z / 2, z, { s: 0 }); });
  wr(A`كتبها 700 إنسان بأيديهم`, 1850, 1040, 78, '014', 'w8', { c: K.y }); wr(A`والسرّ: نخلط الصور كالألوان`, 80, 1040, 70, '015', 'w7', { al: 'l', c: K.c });
};
// ---- 016-017: the three questions ----
const plan = () => {
  page(P, null); const t = B.T, Q0 = [[A`ما هو المتّجه؟`, 'w5', 1560], [A`كم متّجهًا يكفي؟`, 'w9', 960], [A`كيف نقرأ صورة؟`, 'w16', 360]], y = 430; wr(A`ثلاثة أسئلة`, 1850, 205, 104, '016', 'w2', { c: K.y });
  Q0.forEach(([m, c, x], i) => { const k = pop('016', c, .5); if (k <= 0) return; group(x, y, k, () => { rrect(-265, -140, 530, 330, 26, '#17303b', { s: K.y, w: 5 }); num(i + 1, 180, -40, 96, { al: 'c', c: K.y }); put(m, 0, 140, 70, { al: 'c' }); if (i === 0) arrow(-150, 40, 40, -80, { c: RL, w: 13, h: 42 }); if (i === 1) [RL, GL, BL].forEach((q0, j) => lamp(-150 + j * 110, -30, .72, q0, .8)); if (i === 2) digit(SIM.seven, -150, -110, 150); }); });
  if (on('017')) { wr(M`+\quad\times`, 1560, 830, 130, '017', 'w8', { al: 'c' }); wr(M`a^2+b^2=c^2`, 960, 825, 100, '017', 'w10', { al: 'c', c: K.c }); const k = pop('017', 'w15', .5); if (k > 0) group(360, 795, k, () => { for (const j of [-1, 0, 1]) line([[-190, j * 70], [-50, j * 22]], { c: K.s, w: 7 }); dot(0, 0, 56, '#e8b93c'); arrow(62, 0, 170, 0, { c: K.w, w: 10, h: 32 }); }); wr(A`الجمع والضرب`, 1560, 960, 66, '017', 'w8', { al: 'c', c: K.s }); wr(A`فيثاغورس`, 960, 960, 66, '017', 'w10', { al: 'c', c: K.s }); wr(A`العَصَبون: يزن ويجمع`, 360, 960, 66, '017', 'w15', { al: 'c', c: K.s }); }
};
export const s0 = [{ n: 'phone', from: '001', f: phone }, { n: 'who', from: '005', f: who }, { n: 'maxw', from: '006', f: maxw }, { n: 'colours', from: '009', f: colours }, { n: 'turq', from: '012', f: turq }, { n: 'hands', from: '014', f: hands }, { n: 'plan', from: '016', f: plan }];
