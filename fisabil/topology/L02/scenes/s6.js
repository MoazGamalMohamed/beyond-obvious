// s6.js: lines 601-623, the whole board: three ideas with their pictures, the ledger, three questions from memory, three papers, the files, the next lecture
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, poly, alpha, axes, TAU, PI, num, group, rng, back } from 'board';
import { wr, pop, fade, page, tick, note, field, zero, vtx, heat } from './kit.js'; import { card } from 'card'; import { blend, TM, dossier } from 'parts';
import { UL } from './s0.js'; import { dancer, clasp } from './s3.js'; import { DATA } from './s4.js'; import { plate5, thread } from './s5.js';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), P6 = 9;

// ---- 601-608: the whole board ----
const STEM = (() => { const r = rng(12); return Array.from({ length: 15 }, (_, i) => [-280 + i * 40 + 12 * (r() - .5), .82 + .3 * r()]); })();
const ears = (y, s = 1) => STEM.forEach(([x, h]) => {                      // wheat with one long wave running through it
  const g = B.g, H = 330 * h * s, a = .30 * Math.sin(x * .0115 - B.T * 1.7), P = Array.from({ length: 13 }, (_, i) => { const u = i / 12; return [x + H * u * Math.sin(a * u), y - H * u * Math.cos(a * u)]; }); line(P, { c: '#a87b33', w: 8 });
  for (let k = 0; k < 6; k++) { const [x0, y0] = P[12 - k]; for (const d of [-1, 1]) { g.save(); g.translate(x0, y0); g.rotate(a + d * .5); g.fillStyle = k % 2 ? '#e8bd55' : '#f3cf72'; g.beginPath(); g.ellipse(d * 11, 0, 9, 22, 0, 0, TAU); g.fill(); g.restore(); } } });
const swirl6 = (s, nx = 5, ny = 5) => { field(0, 0, nx, ny, s, (x, y) => vtx(x, y) + PI / 2, { l: (x, y) => s * .74 * ss(.05, .9, Math.hypot(x, y)), w: s * .085, h: s * .3 }); zero(0, 0, s * .26); };
const couple = u => {                                                     // two dancers; u = 0 hand in hand, u = 1 each on its own
  const t = B.T, r = 118, a = t * .7 * (1 - u) + .3, d = lerp(r * 1.16, r * 1.9, u), P = [1, -1].map(k => [k * d * Math.cos(a), -k * d * .6 * Math.sin(a) * (1 - .5 * u)]); P.forEach(([x, y], m) => { const n = m ? -1 : 1, reach = lerp(1, .42, u); dancer(x, y, r, n, n * t * 1.5, x * (1 - reach), y * (1 - reach) - 40 * u * n, { side: n }); }); if (u <= 0) clasp(0, 0, r, a); };
const whole = () => {
  page(P6, null); const t = B.T, Y = [290, 560, 830], id = ['602', '604', '606'], me = ['603', '605', '607'], end = on('608', -.03);
  const sw = fade('601', .02) * (1 - fade('602', -.05)); if (sw > 0) { const u = linT(at('601', .1), at('601', 'e')) * 2, y = lerp(Y[0], Y[1], ss(.1, .9, u)) + (Y[2] - Y[1]) * ss(1.1, 1.9, u); B.rrect(70, y - 128, 1828, 252, 22, B.rgba(K.y, .09 * sw), { s: B.rgba(K.y, .5 * sw), w: 3 }); }
  Y.forEach((y, i) => { const a = fade('601', .01 + .07 * i); alpha(a * (on(id[i]) ? 1 : .5), () => { group(1712, y - 8, .33, () => [() => ears(280), () => swirl6(126), () => couple(io(linT(w('606', 5), w('606', 5) + 1.4)))][i]()); num(i + 1, 1866, y + 18, 60, { al: 'c', c: K.s }); }); if (i < 2) line([[80, y + 135], [1850, y + 135]], { c: K.d, w: 2, p: q('601', .1, 1) }); });
  wr(A`الأمواج تفسد النظام، ولا تصنع القفزة`, 1585, 262, 76, '602', 'w2', { c: K.y }); wr(A`الدوّامة صفر لا يمحوه المشط`, 1585, 532, 76, '604', 'w2', { c: K.y }); wr(A`عند الحدّ تفترق الأزواج`, 1585, 802, 76, '606', 'w2', { c: K.y });
  wr(M`\langle\cos\delta\rangle\sim\Big(\frac{a}{r}\Big)^{\Y{\eta}}`, 110, 312, 72, '602', 'w8', { d: 1.2 }); wr(M`\Or{\pi J\,\ln\frac{L}{a}}-\Rd{T}\cdot\Rd{2k_B\,\ln\frac{L}{a}}`, 110, 582, 58, '604', 'w7', { d: 1.6 }); wr(M`J_s(T_c^-)=\frac{2}{\pi}\,k_BT_c`, 110, 852, 66, '606', 'w4', { d: 1.2 });
  wr(A`الموجة الطويلة قليلة الطاقة، فيصل الخبر وقد تغيّر`, 1585, 378, 52, '603', 'w3', { c: K.g }); wr(A`الحجم لا يحسم المعركة، الحرارة وحدها تحسمها`, 1585, 648, 58, '605', 'w3', { c: K.g }); wr(A`الدوّامة الحرّة تمحو الالتفاف، فتسقط الصلابة`, 1585, 918, 58, '607', 'w3', { c: K.g });
  if (end) wr(A`أطوار لا يميّزها النظام، بل ما تفعله الأصفار`, 960, 1036, 76, '608', 'w4', { al: 'c', c: K.w });
};

// ---- 609-610: the ledger ----
const ledger = () => {
  page(P6, null); const g = B.g, k = q('609', 0, .6); g.save(); g.globalAlpha *= k; g.translate(960, 580); g.rotate(-.012); g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 30; B.rrect(-790, -430, 1580, 880, 20, '#efe5c8'); g.shadowColor = 'transparent'; for (let i = 0; i < 7; i++) line([[-740, -190 + i * 104], [740, -190 + i * 104]], { c: '#c9b98c', w: 2 }); line([[-330, -430], [-330, 450]], { c: '#d98a7a', w: 3 }); for (let i = 0; i < 17; i++) dot(-740 + i * 92.5, -430, 11, '#101c23');
  put(A`*سجلّ الديون`, 740, -290, 92, { c: '#b2402f' }); put(A`السداد`, -430, -290, 66, { c: '#6b5b34' }); const row = i => -190 + 104 * (i + .72), paid = q('609', 'w7', .8), L = [[A`المقاومة تحمل عددًا صحيحًا`, A`المحاضرة 13`], [A`الهضبة مسطّحة`, A`المحاضرة 12`], [A`الحدّ الحادّ يوصل التيّار`, A`المحاضرة 9`], [A`الأزواج تتقاسم موجة واحدة`, A`المحاضرة 25`], [A`لا يسير التيّار في عمق المعدن`, A`المحاضرة 2`]];
  L.forEach(([a, b], i) => { const p5 = i === 4 && paid > 0; put(a, 740, row(i), 62, { c: p5 ? '#8a7d5c' : '#22303a' }); put(b, -400, row(i), 58, { c: p5 ? '#8a7d5c' : '#b2402f' }); }); if (paid > 0) line([[752, row(4) - 16], [752 - 690 * paid, row(4) - 22]], { c: '#2f8f4e', w: 6 });
  put(A`ما يحدّد حجم قلب الدوّامة`, 740, row(5), 62, { c: '#22303a', p: q('610', 'w4', 1.6, u => u) }); put(A`المحاضرة 25`, -400, row(5), 58, { c: '#b2402f', p: q('610', 'w10', .9, u => u) });
  const z = pop('609', 'w10', .45); if (z > 0) { g.save(); g.translate(-150, row(4) - 22); g.rotate(-.13); g.scale(2 - Math.min(z, 1), 2 - Math.min(z, 1)); g.globalAlpha *= Math.min(1, z); B.rrect(-118, -50, 236, 92, 12, null, { s: '#2f8f4e', w: 8 }); put(A`سُدّد`, 0, 20, 70, { al: 'c', c: '#2f8f4e' }); g.restore(); } g.restore();
};

// ---- 611-616: three questions, answered from memory ----
const WV = (() => { const r = rng(5); return Array.from({ length: 7 }, (_, i) => { const kx = [.18, .1, .34, -.27, .52, .4, -.6][i], ky = [.12, .3, -.2, .33, .14, -.5, .3][i]; return [kx, ky, r() * TAU, .20 / Math.hypot(kx, ky), .5 + r()]; }); })();
const soft6 = (x, y) => WV.reduce((s, [a, b, f, c, v]) => s + c * Math.sin(a * x + b * y + f + v * B.T * .8), 0);
const recall = () => {
  page(P6, null); const t = B.T, k = on('615', -.03) ? 2 : on('613', -.03) ? 1 : 0; wr(A`من الذاكرة`, 1850, 190, 84, '611', .05, { c: K.y }); [0, 1, 2].forEach(i => dot(1540 - i * 50, 172, 13, i === k ? K.y : i < k ? K.g : K.d));
  if (k === 0) {                                                            // the same waves, colder and warmer: the picture changes smoothly, no border anywhere
    const u = .5 - .5 * Math.cos((t - at('611')) * .62), am = lerp(.32, 1.25, u); alpha(fade('611', -.03), () => { field(600, 590, 11, 8, 88, (x, y) => PI / 2 + am * soft6(x, y), { c: blend(K.c, K.o, u * .85) }); heat(1130, 900, 560, .12 + .72 * u); }); wr(A`لماذا لا تصنع الأمواج القفز؟`, 1850, 420, 70, '611', 'w4'); TM(1500, 570, at('611', 'e'), at('612')); wr(A`تفسد النظام في البرد وفي الحرّ`, 1850, 640, 60, '612', 'w2', { c: K.g }); wr(A`ليس عندها حدّ فاصل`, 1850, 770, 74, '612', 'w8', { c: K.y }); }
  else if (k === 1) { const a = axes(170, 230, 850, 700, [0, 2, 0, 7.5], { p: q('613', -.05, .5) }); alpha(fade('613', -.03), () => { put(M`T_c`, 1020, 1000, 60, { c: K.s, al: 'r' }); put(M`\rho_s`, 174, 200, 60, { c: K.s }); }); line([[a.X(0), a.Y(0)], [a.X(2), a.Y(2 * UL)]], { c: K.g, w: 8, p: q('613', 'w6', 1) }); DATA.flatMap(D => D.p.map(p => [p, D])).sort((u, v) => u[0][0] - v[0][0]).forEach(([[x, y], D], i) => { const s = back(lin(0, .3, t - at('613') - i * .02)); if (s > 0) { if (D.f === 'dot') dot(a.X(x), a.Y(y), 10 * s, D.c); else ring(a.X(x), a.Y(y), 9 * s, { c: D.c, w: 4 }); } });
    wr(A`لماذا تقع الأغشية كلّها على خطّ واحد؟`, 1850, 400, 58, '613', 'w1'); TM(1500, 550, at('613', 'e'), at('614')); wr(M`\big(\Or{\pi J}-\Rd{2k_BT}\big)\,\ln\frac{L}{a}`, 1850, 640, 80, '614', 'w2', { al: 'r', d: 1.4 }); wr(A`لا شيء إلّا الصلابة والحرارة`, 1850, 790, 62, '614', 'w5', { c: K.g }); wr(A`والباقي أعداد من الهندسة`, 1850, 890, 62, '614', 'w9', { c: K.y }); }
  else { plate5(560, 800, 760, 200, 90, fade('615', -.05)); [[640, 702], [410, 742], [850, 736]].forEach(([x, y], i) => thread(x, y, 0, io(linT(w('615', 3) + i * .35, w('615', 3) + 1 + i * .35)), { up: 340 })); wr(A`لماذا يدخل المجال في خيوط متساوية؟`, 1850, 400, 62, '615', 'w1'); TM(1500, 550, at('615', 'e'), at('616')); wr(A`السهم يدور حول الخيط`, 1850, 640, 70, '616', 'w2', { c: K.g }); wr(A`عددًا صحيحًا من المرّات`, 1850, 762, 70, '616', 'w6', { c: K.y }); wr(M`\Pu{\Phi}=\Y{n}\,\frac{h}{2e}`, 1850, 930, 96, '616', 'w7', { al: 'r' }); }
};

// ---- 617-619: three papers, the exact part of each ----
const papers = () => {
  page(P6, null); const t = B.T, k = on('619', -.03) ? 2 : on('618', -.03) ? 1 : 0; wr(A`أوراق اليوم`, 1850, 190, 84, '617', .02, { c: K.y });
  if (k === 0) { card('kt', 590, 400, 960, fade('617', 'w4'), { sweep: q('617', 'w5', 1.8, u => u) }); wr(A`القوس الذي كتبناه`, 1850, 340, 62, '617', 'w8'); wr(M`F=\big(\pi J-2k_BT\big)\,\ln\frac{L}{a}`, 1850, 480, 66, '617', 'w8', { al: 'r', c: K.y, d: 1.2 });
    card('ktnot', 590, 840, 960, fade('6171', -.03), { sweep: q('6171', 'w9', w('6171', 17) - w('6171', 9) + .3, u => u), rot: .008 }); wr(A`لا في الموصل الفائق:`, 1850, 700, 58, '6171', 'w10', { c: K.w }); wr(A`طاقة الدوّامة هناك محدودة`, 1850, 785, 54, '6172', 'w4', { c: K.g }); wr(A`ولا إذا تحرّر السهم:`, 1850, 900, 58, '6171', 'w14', { c: K.w }); wr(A`موعدنا المحاضرة 3`, 1850, 985, 54, '6172', 'w9', { c: K.y }); }
  else if (k === 1) { card('br', 620, 560, 1000, fade('618', -.03), { sweep: q('618', 'w5', 1.8, u => u) }); const a = axes(1290, 380, 540, 470, [0, 2, 0, 7.5], { p: q('618', -.03, .5) }); alpha(fade('618', 0), () => { put(M`T_c`, 1830, 915, 54, { al: 'r', c: K.s }); put(M`\rho_s`, 1294, 355, 54, { c: K.s }); }); line([[a.X(0), a.Y(0)], [a.X(2), a.Y(2 * UL)]], { c: K.g, w: 8, p: q('618', 'w5', 1) }); DATA.flatMap(D => D.p.map(p => [p, D])).forEach(([[x, y], D], i) => { const s = back(lin(0, .3, t - at('618') - x * .5)); if (s > 0) { if (D.f === 'dot') dot(a.X(x), a.Y(y), 7.5 * s, D.c); else ring(a.X(x), a.Y(y), 7 * s, { c: D.c, w: 3.5 }); } }); wr(A`الخطّ الذي بدأنا به`, 1560, 1000, 62, '618', 'w5', { al: 'c', c: K.y }); }
  else { card('split', 1330, 370, 1010, fade('619', 'w5'), { rot: 0 }); card('apart', 415, 600, 640, fade('619', 'w11', .6), { rot: 0 }); card('fringe', 1330, 730, 760, fade('619', 'w14', .6), { sweep: q('619', 'w14', 1, u => u), rot: 0 }); wr(A`غازان من ذرّات الروبيديوم، والأزواج تتفكّك مع الزمن`, 1850, 262, 46, '619', 'w4', { c: K.w }); note(A`التشوّه في الأهداب: دوّامة`, 1850, 1016, '619', 'w11', { z: 46, d: 1.1 }); const g = B.g; put(M`\mathrm{Sunami\ et\ al.,\ Science\ 382,\ 443\ (2023),\ accepted\ manuscript,\ CC\ BY}`, 95, 1052, 32, { c: K.s, p: fade('619', 0) }); }
};

// ---- 620: the files ----
const files = () => {
  page(P6, null); const t = B.T; dossier('620', { cues: ['w4', 'w6', 'w7'], names: [A`البراهين كلّها`, A`المحاكاة`, A`ستّ مسائل وحلولها`], n: 6,
    proof: () => { put(M`\pi J-2k_BT`, 0, -70, 48, { al: 'c', c: '#22303a' }); put(M`\nabla^2B=\frac{B}{\lambda^2}`, 0, 48, 50, { al: 'c', c: '#22303a' }); },
    screen: () => { const s = 38; field(0, 0, 7, 7, s, (x, y) => vtx(x, y, 1, -1.5, .5 + .4 * Math.sin(t)) + vtx(x, y, -1, 1.5, -.5 - .4 * Math.sin(t)), { l: s * .8, w: 4, h: 12 }); zero(-1.5 * s, -(.5 + .4 * Math.sin(t)) * s, 10); zero(1.5 * s, (.5 + .4 * Math.sin(t)) * s, 10); } });
};

// ---- 621-623: the arrow leaves the plane ----
const NX = 13, NY = 9, SX = 116, SY = 62, GX = 960, GY = 640, next = () => {
  page(P6, null); const t = B.T, g = B.g, k = fade('621', -.03), test = ss(w('621', 8), w('621', 10), t) * (1 - ss(at('622') - .3, at('622') + .3, t)), up = io(linT(w('622', 8), w('622', 11) + .2)), gone = io(linT(w('623', 1), w('623', 2) + .4)), out = 1 - ss(w('623', 9) - .2, w('623', 9) + .9, t), a0 = .10 * Math.sin(t * .5);
  wr(A`المحاضرة 3`, 1850, 190, 84, '621', .02, { c: K.y });
  alpha(k * Math.max(.16, out), () => {
    for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) {             // back row first; in the plane the arrows turn once round the centre, near the centre they rise out of it
      const x = i - (NX - 1) / 2, y = (NY - 1) / 2 - j, r = Math.hypot(x, y * .9), x0 = GX + x * SX + y * 10, y0 = GY - y * SY, ph = Math.atan2(y, x) + PI / 2 + a0; let sz = up * Math.exp(-((r / 1.7) ** 2)) + .55 * test * Math.sin(t * 2.6 - r * 1.1) * Math.exp(-((r / 5) ** 2)); if (r < .1) sz = up; const c = Math.sqrt(Math.max(0, 1 - sz * sz)), l = r < .1 ? up : 1, L = 96 * l; if (l < .03) continue;
      const dx = L * c * Math.cos(ph) * .5, dy = L * (c * Math.sin(ph) * .53 + sz * 1.15) * .5; g.fillStyle = 'rgba(0,0,0,.28)'; g.beginPath(); g.ellipse(x0, y0 + 5, 26, 9, 0, 0, TAU); g.fill(); const lift = Math.max(0, sz) * 40; if (Math.hypot(dx, dy) > 4) arrow(x0 - dx, y0 + dy - lift, x0 + dx, y0 - dy - lift, { c: blend(K.c, K.y, cl(sz)), w: 7 + 5 * cl(sz), h: Math.min(26, Math.hypot(dx, dy) * .9) + 10 * cl(sz) }); if (r < .1 && gone < 1) alpha(1 - gone, () => { for (const [R, q6] of [[26, K.r], [11, '#0e181e']]) { g.fillStyle = q6; g.beginPath(); g.ellipse(x0, y0 + 4, R, R * .5, 0, 0, TAU); g.fill(); } }); }
    const n1 = q('623', 'w4', 1.2); if (n1 > 0) { line(Array.from({ length: 121 }, (_, i) => { const a = i / 120 * TAU * n1; return [GX + 775 * Math.cos(a), GY - 312 * Math.sin(a)]; }), { c: K.y, w: 7 }); num(1, GX + 850, GY + 55, 150, { al: 'c', c: K.y, a: n1 }); }
  });
  wr(A`السكيرميون`, 1480, 190, 84, '622', 'w8', { c: K.w }); wr(A`skyrmion`, 1080, 190, 78, '622', 'w10', { c: K.c, al: 'r' }); if (on('623', 'w7')) alpha(out, () => wr(A`أين يذهب العدد؟`, 420, 300, 84, '623', 'w7', { al: 'c', c: K.y })); wr(A`إلى اللقاء`, 960, 660, 170, '623', 'w9', { al: 'c', c: K.y });
};
export const s6 = [{ n: 'whole', from: '601', f: whole }, { n: 'ledger', from: '609', f: ledger }, { n: 'recall', from: '611', f: recall }, { n: 'papers', from: '617', f: papers }, { n: 'files', from: '620', f: files }, { n: 'next', from: '621', f: next }];
