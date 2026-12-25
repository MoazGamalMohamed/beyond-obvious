// s1.js: step 1, where does a whole number come from? (lines 101-158; the goat in the meadow, 102-111, is in goat3d.js)
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, axes, TAU, PI, num, clip, group, rng, n1, spot, mix2 } from 'board';
import { wr, pop, fade, page, term, tick, cross, walk, path, plane, pole, goat, electron, target, strike, strikeG, under, note } from './kit.js';
const X0 = 500, Y0 = 620, S = 172, G1 = A`نريد: عددًا صحيحًا من أشياء متّصلة`, G2 = A`نريد: {m|\Y{\dd\varphi}} من الموقع والخطوة وحدهما`, G3 = A`نبرهن: عدد اللفّ {m|\Y{W}} عدد صحيح دائمًا`;
const curve = (a, b, o) => line(path(walk, a, b, Math.ceil(420 * Math.abs(b - a)) + 2, X0, Y0, S), { c: K.c, w: 5, ...o });
const arrowTo = (u, o = {}) => { const p = walk(u); arrow(X0, Y0, X0 + p[0] * S, Y0 - p[1] * S, { c: K.w, w: 6, h: 24, ...o }); return p; };
const head = (u, r = 11) => { const p = walk(u); dot(X0 + p[0] * S, Y0 - p[1] * S, r, K.c, { glow: 3 }); };
const linT = (a, b) => lin(a, b, B.T);

const goal1 = () => {                                                     // 101: continuous against whole
  page(1, null); wr(A`ماذا نريد الآن؟`, 960, 300, 110, '101', 0, { al: 'c', c: K.y }); wr(A`عددًا صحيحًا يولد من أشياء متّصلة`, 960, 460, 92, '101', .35, { al: 'c' });
  const p = fade('101', .5), t = B.T; alpha(p, () => { line([[1080, 700], [1760, 700]], { c: K.c, w: 5 }); dot(1420 + 300 * Math.sin(t * 1.3), 700, 17, K.c, { glow: 3 }); put(A`متّصل: يتغيّر بأيّ مقدار، مهما صغر`, 1760, 810, 50); for (let i = 0; i < 5; i++) { const x = 200 + i * 150; line([[x, 700], [x + 110, 700]], { c: K.s, w: 5 }); num(i, x + 55, 760, 46, { al: 'c', c: K.y }); } const k = Math.floor(t * .9) % 5, u = io(cl((t * .9 % 1) * 3)), k0 = (k + 4) % 5; dot(255 + 150 * lerp(k0, k, u), 680 - 90 * Math.sin(PI * u), 17, K.y, { glow: 3 }); put(A`صحيح: خطوة كاملة، أو لا شيء`, 860, 850, 50); });
};

const define = () => {                                                    // 112-116
  page(1, G1); plane(X0, Y0, 420, 400); const u = .03 + .07 * ss(at('114'), at('115', .1), B.T), t1 = at('115', .1), t2 = at('115', 'e'), all = linT(t1, t2);
  curve(0, 1, { a: .28, w: 3, dash: [2, 12] }); if (all > 0) curve(0, all); const v = all > 0 ? all : u; if (!all) curve(0, u); const p = arrowTo(v); pole(X0, Y0); head(v);
  const f = p[3] % TAU, k = 1 - ss(0, .06, all); alpha(fade('112', .6) * k, () => { arc(X0, Y0, 78, 0, f, { c: K.y, w: 4 }); put(M`\varphi`, X0 + 112 * Math.cos(f / 2), Y0 - 112 * Math.sin(f / 2) + 14, 58, { c: K.y, al: 'c' }); }); alpha(fade('112', .3) * k, () => put(M`r`, X0 + p[0] * S * .55 - 30 * Math.sin(f), Y0 - p[1] * S * .55 - 30 * Math.cos(f) + 6, 58, { al: 'c' }));
  if (on('114') && all < .06) { const w0 = walk(.03)[3]; poly([[X0, Y0], ...Array.from({ length: 20 }, (_, i) => { const a = lerp(w0, p[3], i / 19); return [X0 + 150 * Math.cos(a), Y0 - 150 * Math.sin(a)]; })], K.y, .22 * k); }
  wr(M`x=r\cos\Y{\varphi}`, 1130, 300, 78, '113', .35); wr(M`y=r\sin\Y{\varphi}`, 1130, 400, 78, '113', .7);
  wr(M`\dd\varphi`, 1130, 540, 84, '114', .4, { c: K.y }); note(A`ما دار السهم في خطوة واحدة`, 1840, 538, '114', .5);
  const m = M`\Y{W}=\frac{1}{2\pi}\oint\dd\varphi`; wr(m, 1130, 760, 118, '115', .3, { d: 2.4 }); term(A`عدد اللفّ`, A`winding number`, 1840, 950, 78, '116', .1, { id2: '9116', f2: 0 });
  if (on('116', .4)) { const b = B.span(m, 1130, 760, 118, 5); ring((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 62, { c: K.r, w: 5, p: q('116', .4, .7) }); wr(A`الطريق مغلق`, 1876, 612, 52, '116', .6, { c: K.r }); }
};

const ambig = () => {                                                     // 117-122: the angle is ambiguous, its change is not
  page(1, G1); plane(X0, Y0, 420, 400); const w0 = .35; let f, u;
  if (!on('119')) { u = 0; f = .9 + TAU * io(linT(at('118', .42), at('118', .95))); const x = X0 + 290 * Math.cos(f), y = Y0 - 290 * Math.sin(f); arrow(X0, Y0, x, y, { c: K.w, w: 6, h: 24 }); arc(X0, Y0, 78, 0, f, { c: K.y, w: 4 }); if (f > .95) arc(X0, Y0, 100 + 6 * f, .9, f, { c: K.o, w: 4 }); pole(X0, Y0); dot(x, y, 11, K.c, { glow: 3 }); put(M`\varphi`, X0 + 130 * Math.cos(.45), Y0 - 130 * Math.sin(.45) + 14, 58, { c: K.y, al: 'c' }); }
  else { u = lerp(.0, 1, linT(at('119'), at('121', .3))); curve(0, 1, { a: .28, w: 3, dash: [2, 12] }); curve(0, u); arrowTo(u); pole(X0, Y0); const p = walk(u); goat(X0 + p[0] * S, Y0 - p[1] * S - 24, 1.25, Math.cos(p[3]) > 0 ? -1 : 1, u * 140); line([[X0 + 16, Y0], [X0 + 410, Y0]], { c: K.r, w: 5, dash: [16, 12], p: q('119', .15) }); alpha(fade('119', .3), () => { put(M`0`, X0 + 385, Y0 - 22, 50, { c: K.r, al: 'c' }); put(M`2\pi`, X0 + 385, Y0 + 92, 50, { c: K.r, al: 'c' }); }); }
  wr(A`ثغرة`, 1840, 270, 80, '117', .5, { c: K.r }); wr(M`\varphi\quad\text{\Sl{=}}\quad\varphi+2\pi`, 1130, 300, 76, '118', .5, { c: K.y }); note(A`زاويتان، وسهم واحد`, 1840, 380, '118', .75);
  if (on('119', .1)) { const { X, Y } = axes(1190, 460, 620, 330, [0, 1, 0, TAU], { p: q('119', .1), yt: [[0, M`0`], [TAU, M`2\pi`]] }); put(M`\varphi`, 1168, 640, 54, { al: 'r', c: K.y, p: q('119', .2) }); put(A`على طول الطريق`, 1810, 840, 40, { c: K.s, p: q('119', .2) }); let seg = [], prev = null; for (let i = 0; i <= 500; i++) { const v = i / 500; if (v > u) break; const a = ((walk(v)[3] % TAU) + TAU) % TAU; if (prev != null && Math.abs(a - prev) > PI) { line(seg, { c: K.y, w: 5 }); line([seg[seg.length - 1], [X(v), Y(a)]], { c: K.r, w: 3, dash: [5, 9] }); if (on('120')) alpha(fade('120', .3), () => ring(X(v), Y(PI), 30, { c: K.r, w: 4 })); seg = []; } seg.push([X(v), Y(a)]); prev = a; } line(seg, { c: K.y, w: 5 }); }
  const y = 930; wr(M`\varphi`, 1140, y, 84, '121', .1, { c: K.y }); wr(A`غير محدَّدة`, 1410, y, 60, '121', .25); cross(1440, y - 20, 40, q('121', .4, .5)); wr(M`\dd\varphi`, 1560, y, 84, '121', .5, { c: K.y }); wr(A`محدَّد`, 1790, y, 60, '121', .65); tick(1830, y - 20, 40, q('121', .8, .4));
};

const derive = () => {                                                    // 123-129
  page(1, G2); const z = 57, X = 940, OX = 170, OY = 930, R = 620, f0 = .72, df = .3, R1 = 700, k = q('123', .1, 1.2);
  const P = [OX + R * Math.cos(f0), OY - R * Math.sin(f0)], Q = [OX + R1 * Math.cos(f0 + df), OY - R1 * Math.sin(f0 + df)];
  plane(OX, OY, 90, 90, { lab: false }); arrow(OX, OY, 860, OY, { c: K.d, w: 2.5 }); arrow(OX, OY, OX, 270, { c: K.d, w: 2.5 });
  if (on('129')) poly([[OX, OY], P, Q], K.y, .28 * fade('129', .3)); arrow(OX, OY, ...P, { w: 6, h: 24 }); arc(OX, OY, 100, 0, f0, { c: K.y, w: 4 }); put(M`\varphi`, OX + 138, OY - 36, 54, { c: K.y, al: 'c' }); put(M`r`, OX + 300, OY - 300, 56, { al: 'c' }); pole(OX, OY); dot(...P, 10, K.c, { glow: 3 });
  const E = [P[0] + (R1 - R) * Math.cos(f0) * 1.5, P[1] - (R1 - R) * Math.sin(f0) * 1.5]; line([P, Q], { c: K.c, w: 6, p: k }); dot(...Q, 10 * cl(k * 3 - 2), K.c, { glow: 3 }); alpha(k * .5, () => line([[OX, OY], Q], { c: K.w, w: 3, dash: [10, 10] })); alpha(k, () => { line([[P[0], P[1]], [Q[0], P[1]]], { c: K.s, w: 3, dash: [6, 8] }); line([[Q[0], P[1]], Q], { c: K.s, w: 3, dash: [6, 8] }); put(M`\dd x`, (P[0] + Q[0]) / 2, P[1] + 46, 44, { al: 'c', c: K.s }); put(M`\dd y`, Q[0] - 16, (P[1] + Q[1]) / 2 + 12, 44, { al: 'r', c: K.s }); });
  if (on('124') && !on('129')) { const a = q('124', .05, .8), b = q('124', .3, .8); arrow(...P, ...E, { c: K.s, w: 6, h: 20, p: a }); alpha(a, () => put(A`إطالة`, E[0] + 120, E[1] + 40, 46, { c: K.s })); const e = [P[0] - R * df * Math.sin(f0) * .95, P[1] - R * df * Math.cos(f0) * .95]; arrow(...P, ...e, { c: K.y, w: 6, h: 20, p: b }); alpha(b, () => put(A`دوران`, e[0] - 24, e[1] + 6, 46, { c: K.y })); }
  put(M`x=r\cos\varphi`, X, 252, 54, { c: K.s }); put(M`y=r\sin\varphi`, X + 420, 252, 54, { c: K.s });
  wr(M`\dd x=\cos\varphi\,\Sl{\dd r}-r\sin\varphi\,\Y{\dd\varphi}`, X, 360, z, '123', .4); wr(M`\dd y=\sin\varphi\,\Sl{\dd r}+r\cos\varphi\,\Y{\dd\varphi}`, X, 446, z, '123', .75);
  const e1 = M`x\,\dd y=\Sl{r\cos\varphi\sin\varphi\,\dd r}+r^2\cos^2\varphi\,\Y{\dd\varphi}`, e2 = M`y\,\dd x=\Sl{r\sin\varphi\cos\varphi\,\dd r}-r^2\sin^2\varphi\,\Y{\dd\varphi}`; wr(e1, X, 566, z, '125', .1, { d: 1.8 }); wr(e2, X, 652, z, '125', .5, { d: 1.8 });
  strikeG(e1, X, 566, z, 4, 14, q('126', .1, .5)); strikeG(e2, X, 652, z, 4, 14, q('126', .25, .5)); wr(M`x\,\dd y-y\,\dd x=r^2\,\Y{\dd\varphi}`, X, 770, z + 6, '126', .45); note(M`(\cos^2\varphi+\sin^2\varphi=1)`, 1850, 770, '126', .7, { z: 38, al: 'r' });
  const m = M`\Y{\dd\varphi}=\frac{x\,\dd y-y\,\dd x}{\Rd{r^2}}`; wr(m, X, 930, 88, '127', .25, { d: 2 }); under(X - 6, X + B.wd(m, 88) + 10, 1026, q('127', .8)); note(A`لا زاوية هنا`, 1850, 900, '128', .15, { c: K.g, z: 54 }); tick(1720, 970, 48, q('128', .7, .4));
  if (on('129')) { wr(M`=\tfrac12\,(x\,\dd y-y\,\dd x)`, 190, 370, 54, '129', .45, { c: K.y }); note(A`مساحة المثلّث`, 470, 290, '129', .4, { z: 54, c: K.y }); }
};
const tree = (x, y, s) => { const g = B.g; g.save(); g.translate(x, y); g.scale(s, s); g.strokeStyle = '#6b4c34'; g.lineCap = 'round'; const b = (P, w) => { g.lineWidth = w; g.beginPath(); g.moveTo(P[0], P[1]); g.quadraticCurveTo(P[2], P[3], P[4], P[5]); g.stroke(); }; b([0, 0, -10, -110, 0, -190], 34); b([0, -150, -90, -200, -190, -215], 18); b([0, -170, 80, -230, 180, -250], 18); b([0, -190, -10, -270, -30, -330], 16); const r = rng(4); for (let i = 0; i < 90; i++) { const a = r() * TAU, d = Math.sqrt(r()), X = Math.cos(a) * d * 270 - 5, Y = -320 + Math.sin(a) * d * 120; g.fillStyle = ['#2f6b45', '#3c8054', '#4f9a62', '#28593b'][i % 4]; g.beginPath(); g.ellipse(X, Y, 44 + r() * 26, 26 + r() * 16, r() * 3, 0, TAU); g.fill(); } g.restore(); };

const gap = () => {                                                       // 130-132
  page(1, G2); plane(X0, Y0, 420, 400); curve(0, 1); const u = .1 + .25 * io(linT(at('130'), at('132'))), rm = 1.02; let mi = 9, mu = 0; for (let i = 0; i < 600; i++) { const r = walk(i / 600)[2]; if (r < mi) { mi = r; mu = i / 600; } }
  const g2 = on('132'); if (!g2) arrowTo(u); else { const p = walk(mu), k = q('132', .55, .8); alpha(fade('132', .5), () => { ring(X0, Y0, mi * S, { c: K.r, w: 4, dash: [10, 10] }); }); arrow(X0, Y0, X0 + p[0] * S, Y0 - p[1] * S, { c: K.r, w: 7, h: 22, p: k }); alpha(k, () => put(M`\Delta`, X0 + p[0] * S * .5 + 34, Y0 - p[1] * S * .5 - 8, 60, { c: K.r, al: 'c' })); } pole(X0, Y0);
  if (on('131') && !on('132', .4)) { const a = fade('131', .25) * (1 - fade('132', .2)); alpha(a, () => { goat(X0, Y0 - 36, 1.1, 1, 0, { still: 1, nod: Math.sin(B.T * 3) * 2 }); cross(X0 + 100, Y0 - 90, 60, q('131', .4, .5)); tree(1580, 1010, .95); goat(1420, 760, .95, -1, 0, { still: 1, nod: Math.sin(B.T * 2) * 3 }); goat(1725, 730, 1.05, 1, 0, { still: 1, nod: Math.sin(B.T * 2.3 + 1) * 3 }); goat(1560, 640, .9, 1, 0, { still: 1, nod: Math.sin(B.T * 1.7 + 2) * 3 }); }); }
  const m0 = M`\Y{\dd\varphi}=\frac{x\,\dd y-y\,\dd x}{\Rd{r^2}}`, b0 = B.span(m0, 1130, 330, 92, -2 + B.D.M[m0.s].g.length, -1); put(m0, 1130, 330, 92); ring((b0[0] + b0[2]) / 2, (b0[1] + b0[3]) / 2, 50, { c: K.r, w: 5, p: q('130', .1, .7) }); if (!on('132', .1)) { alpha(1 - fade('131', 0, .4) * 0, () => wr(M`r\neq0`, 1130, 520, 92, '130', .6, { c: K.r })); }
  else { put(M`r\neq0`, 1130, 520, 92, { c: K.r }); term(A`الفجوة`, A`gap`, 1840, 700, 100, '132', .75, { c: K.r, id2: '9132', f2: 0 }); wr(M`\Delta=\min_{t}\;r(t)`, 1130, 860, 84, '132', .85); note(A`أقصر مسافة بين المنحنى والصفر`, 1840, 960, '132', .9); }
};

const complex = () => {                                                   // 133-135
  page(1, G1); plane(X0, Y0, 420, 400); const u = lerp(.1, 1.1, linT(at('134'), at('135', .8))); curve(0, 1); arrowTo(u % 1); pole(X0, Y0); head(u % 1); const p = walk(u % 1); put(M`z`, X0 + p[0] * S * 1.13, Y0 - p[1] * S * 1.13 + 12, 66, { al: 'c', c: K.c });
  wr(M`z=x+\ii y=r\,\ee^{\ii\Y{\varphi}}`, 1080, 320, 86, '133', .25); note(A`عدد مركّب complex number`, 1850, 230, '133', .2, { c: K.c, z: 48 });
  wr(M`\frac{\dd z}{z}=\frac{\dd r}{r}+\ii\,\Y{\dd\varphi}`, 1080, 510, 92, '134', .1, { d: 1.8 }); note(A`إطالة`, 1450, 630, '134', .5, { z: 50 }); note(A`دوران`, 1640, 630, '134', .8, { z: 50, c: K.y });
  wr(M`\oint\frac{\dd r}{r}=0`, 1080, 740, 66, '135', .3, { c: K.s }); note(A`يعود الطول كما كان`, 1840, 740, '135', .35); const m = M`\Y{W}=\frac{1}{2\pi\ii}\oint\frac{\dd z}{z}`; wr(m, 1080, 930, 100, '135', .65, { d: 2 }); under(1070, 1090 + B.wd(m, 100), 1034, q('135', .95));
};

const proof = () => {                                                     // 136-144
  page(1, G3); const X = 120, z = 74, R = 1850; note(M`\Y{W}=\frac{1}{2\pi\ii}\oint\frac{\dd z}{z},\qquad z(t),\quad 0\le t\le 2\pi`, X, 178, '136', .1, { z: 44 });
  wr(M`G(t)=\int_0^{t}\frac{\dot z}{z}\,\dd t'`, X, 326, z, '138', .3, { d: 1.8 }); note(A`كلّ ما تراكم حتّى اللحظة {w|t}`, R, 326, '138', .55, { z: 52 });
  wr(M`z(t)\overset{?}{=}z(0)\,\ee^{G(t)}`, X, 466, z, '139', .5, { d: 1.6 }); note(A`يجب أن يوصلنا إلى موقعنا`, R, 466, '139', .6, { z: 52 });
  wr(M`\frac{\dd}{\dd t}\Bigl[z\,\ee^{-G}\Bigr]=\dot z\,\ee^{-G}-z\,\frac{\dot z}{z}\,\ee^{-G}=\Rd{0}`, X, 606, z, '140', .1, { d: 3 }); note(A`حدّان متساويان`, R, 606, '140', .7, { z: 52 });
  wr(M`z(t)\,\ee^{-G(t)}=z(0)`, X, 748, z, '142', .1, { d: 1.4 }); note(A`لا يتغيّر على الطريق كلّه`, R, 748, '141', .55, { z: 52 });
  wr(M`z(2\pi)=z(0)\neq0\;\Rightarrow\;\ee^{G(2\pi)}=1`, X, 872, z, '143', .25, { d: 2 }); note(A`الطريق مغلق`, R, 872, '143', .5, { z: 60, c: K.r });
  const m = M`G(2\pi)=2\pi\ii\,\Y{W},\qquad\Y{W}=0,\pm1,\pm2,\ldots`; wr(m, X, 1004, z + 4, '144', .5, { d: 2 }); under(X - 10, X + B.wd(m, z + 4) + 10, 1036, q('144', .95));
  if (on('144', .9)) tick(1800, 985, 64, q('144', .95, .5));
};

const idea1 = () => {                                                     // 145-147
  page(1, G3); const e = ss(at('146', .55), at('146', .8), B.T), op = lerp(.68, 1, e), X = 960, Y = 520, s = 118, f = u => { const a = TAU * u - .4, r = 2 + .35 * Math.cos(3 * a) + .22 * Math.sin(2 * a); return [r * Math.cos(a) * 1.35, r * Math.sin(a)]; };
  line(path(f, 0, op, 240, X, Y, s), { c: K.c, w: 7 }); pole(X, Y, 1.2); const a = f(0), b = f(op); dot(X + a[0] * s, Y - a[1] * s, 13, K.y, { glow: 3 }); dot(X + b[0] * s, Y - b[1] * s, 13, K.y, { glow: 3 });
  const v = (Math.atan2(b[1], b[0]) - Math.atan2(a[1], a[0]) + TAU * 2) % TAU / TAU || 1; num(e >= 1 ? '1' : v.toFixed(2), X, Y + 130, e >= 1 ? 130 : 84, { al: 'c', c: e >= 1 ? K.y : K.s }); note(A`مفتوح: كسر`, 1700, 420, '146', .1, { z: 60 }); wr(A`مغلق: عدد صحيح`, 520, 420, 60, '146', .8, { c: K.y });
  wr(A`*الإغلاق يصنع العدد الصحيح`, 960, 950, 118, '147', .4, { al: 'c', c: K.y }); 
};

const walkSim = () => {                                                   // 148-150: the goat walks, the sum is drawn
  page(1, null); const a = at('148', .35), b = at('150', 'w7'), u = linT(a, b); plane(X0, Y0 - 20, 420, 420, { lab: false }); group(0, -20, 1, () => { curve(0, 1, { a: .2, w: 3, dash: [2, 12] }); if (u > 0) curve(0, u); arrowTo(u, { c: K.w, w: 4, h: 18 }); pole(X0, Y0); const p = walk(u), p1 = walk(Math.min(1, u + .003)); goat(X0 + p[0] * S, Y0 - p[1] * S - 16, 1, p1[0] - p[0] >= 0 ? 1 : -1, u * 190, { still: u <= 0 || u >= 1 }); });
  const { X, Y } = axes(1120, 250, 720, 620, [0, 1, -.5, 2.6], { yt: [[0, M`0`], [1, M`1`], [2, M`2`]], xt: [[0, M`0`], [1, M`2\pi`]], z: 44 }); [0, 1, 2].forEach(v => line([[X(0), Y(v)], [X(1), Y(v)]], { c: K.d, w: 2, dash: [8, 10] })); put(M`t`, 1480, 916, 48, { al: 'c', c: K.s }); put(A`المجموع حتّى اللحظة {w|t}`, 1840, 215, 50, { c: K.s });
  const f0 = walk(0)[3], P = []; for (let i = 0; i <= 500 * u; i++) { const v = i / 500; P.push([X(v), Y((walk(v)[3] - f0) / TAU)]); } line(P, { c: K.y, w: 6 }); if (P.length) dot(...P[P.length - 1], 10, K.y, { glow: 3 }); const w = (walk(u)[3] - f0) / TAU; num(u >= 1 ? '2' : w.toFixed(2), 1180, 340, u >= 1 ? 110 : 80, { c: K.y }); if (u >= 1) ring(X(1), Y(2), 30, { c: K.y, w: 5, p: q('150', 'w7', .6) });
};

const count = () => {                                                     // 151-154: how the computer counts
  page(1, null); const n = 36, Z = Array.from({ length: n }, (_, i) => walk(i / n)), P = Z.map(p => [X0 + p[0] * S, Y0 - p[1] * S]); plane(X0, Y0, 420, 400, { lab: false }); curve(0, 1, { a: .25, w: 3 }); P.forEach((p, i) => dot(...p, 9 * pop('151', .4 + .5 * i / n, .3), K.c)); pole(X0, Y0);
  if (on('152')) { const j = Math.min(n - 1, Math.floor(linT(at('152'), at('153', .5)) * n)), a = Z[j], b = Z[(j + 1) % n]; for (let i = 0; i < j; i++) line([P[i], P[i + 1]], { c: K.c, w: 5 }); arrow(X0, Y0, ...P[j], { w: 4, h: 16, c: K.s }); arrow(X0, Y0, ...P[(j + 1) % n], { w: 5, h: 18 }); const d = Math.atan2(b[1] * a[0] - b[0] * a[1], a[0] * b[0] + a[1] * b[1]); poly([[X0, Y0], ...Array.from({ length: 9 }, (_, i) => [X0 + 170 * Math.cos(a[3] + d * i / 8), Y0 - 170 * Math.sin(a[3] + d * i / 8)])], K.y, .5); dot(...P[j], 11, K.y); dot(...P[(j + 1) % n], 11, K.y); }
  wr(A`نقاط على المنحنى`, 1840, 260, 54, '151', .6); wr(M`z_1,\;z_2,\;\ldots,\;z_N`, 1100, 262, 62, '151', .7, { c: K.c });
  const m = M`\Y{W}=\frac{1}{2\pi}\sum_{j}\arg\frac{z_{j+1}}{z_j}`; wr(m, 1100, 440, 86, '152', .15, { d: 2.4 }); note(A`زاوية صغيرة بين جارتين`, 1840, 590, '152', .6, { c: K.y });
  const y = 760, z = 74, T3 = [M`\frac{z_2}{z_1}`, M`\frac{z_3}{z_2}`, M`\frac{z_4}{z_3}`, M`\cdots`, M`\frac{z_1}{z_N}`]; let x = 1100; T3.forEach((m, i) => { wr(m, x, y, z, '154', .05 + i * .06, { d: .6 }); if (i < 3 || i === 4) { const k = i === 4 ? 4 : i; if (i > 0) strike(x - 4, x + 62, y + 34, 40, q('154', .45 + .07 * k, .35)); if (i < 4) strike(x - 4, x + 62, y - 52, 40, q('154', .48 + .07 * (k + 1), .35), i === 2 ? K.r : K.r); } x += i === 3 ? 110 : 118; }); wr(M`=\;1`, x + 10, y, z + 10, '154', .88, { c: K.y });
  strike(1100 - 4, 1100 + 62, y + 34, 40, q('154', .8, .35)); strike(1100 + 118 * 3 + 110 - 4, 1100 + 118 * 3 + 110 + 62, y - 52, 40, q('154', .8, .35)); wr(A`المجموع دورات كاملة دائمًا`, 1840, 930, 58, '154', .92); wr(A`وهو {m|\Y{W}} ما دامت كلّ زاوية أصغر من نصف دورة`, 1840, 1010, 46, '154', 'e', { c: K.s });
};

const Q1 = u => { const a = TAU * u, r = 1.25 + .3 * Math.cos(5 * a) + .16 * Math.sin(3 * a); return [r * Math.cos(a), r * Math.sin(a)]; }, Q2 = u => { const a = TAU * u; return [.62 * Math.cos(2 * a) + .95 * Math.cos(a) + .95, .62 * Math.sin(2 * a) + .95 * Math.sin(a) + .5]; }, Q3 = u => { const a = -TAU * u; return [1.05 * Math.cos(2 * a) + .6 * Math.cos(a), 1.05 * Math.sin(2 * a) + .6 * Math.sin(a)]; };
const quiz = () => {                                                      // 155-156
  page(1, null); wr(A`كم عدد اللفّ حول النقطة؟`, 960, 240, 80, '155', .1, { al: 'c', c: K.y }); const run = B.T * .12 % 1, s = 170, y = 580;
  [[Q1, 1580, M`1`, '156', .06, -.0], [Q2, 960, M`0`, '156', .24, -.0], [Q3, 340, M`-2`, '156', .62, 0]].forEach(([f, x, m, id, fr], i) => { const ox = i === 1 ? -170 : 0, oy = i === 1 ? 110 : 0; line(path(f, 0, 1, 300, x + ox, y + oy, s), { c: K.c, w: 6, p: q('155', .2 + .1 * i, 1.2) }); alpha(fade('155', .5), () => { for (let k = 0; k < 3; k++) { const u = (run + k / 3) % 1, a = f(u), b = f(u + .004), an = Math.atan2(-(b[1] - a[1]), b[0] - a[0]), X = x + ox + a[0] * s, Y = y + oy - a[1] * s; poly([[X + 20 * Math.cos(an), Y + 20 * Math.sin(an)], [X + 17 * Math.cos(an + 2.4), Y + 17 * Math.sin(an + 2.4)], [X + 17 * Math.cos(an - 2.4), Y + 17 * Math.sin(an - 2.4)]], K.w); } }); pole(x + ox, y + oy); wr(m, x, 1000, 130, id, fr, { al: 'c', c: K.y, d: .7 }); });
  const a = at('155', 'e'), b = at('156') - .3; if (B.T > a && B.T < b) { const p = lin(a, b, B.T); ring(960, 950, 46, { c: K.d, w: 7 }); line(Array.from({ length: 60 }, (_, i) => { const u = i / 59 * (1 - p); return [960 + 46 * Math.sin(TAU * u), 950 - 46 * Math.cos(TAU * u)]; }), { c: K.y, w: 7 }); }
  note(A`يدور مع عقارب الساعة`, 520, 860, '156', .8, { c: K.s }); note(A`النقطة خارجه`, 1080, 860, '156', .35, { c: K.s });
};

const bridge = () => {                                                    // 157-158
  page(1, null); const k = ss(at('157', .55), at('157', 'e'), B.T), r = rng(3), C6 = Array.from({ length: 14 }, () => [r() - .5, r() * TAU]), X = 960, Y = 560, s = 270; const f = u => { const a = TAU * u; let d = 0; C6.forEach(([c, p], i) => { d += c * Math.cos((i + 2) * a + p + B.T * .9 * (i % 2 ? 1 : -1)) * .2; }); const R = 1 + d * k; return [R * Math.cos(a), R * Math.sin(a)]; };
  line(path(f, 0, 1, 400, X, Y, s), { c: K.c, w: 7 }); pole(X, Y, 1.2); num('1', X, Y + 120, 120, { al: 'c', c: K.y }); wr(A`هل يصمد أمام الشوائب؟`, 960, 975, 96, '158', .1, { al: 'c' }); };

export const scenes = [{ n: 'goal1', from: '101', f: goal1 }, { n: 'define', from: '112', f: define }, { n: 'ambig', from: '117', f: ambig }, { n: 'derive', from: '123', f: derive }, { n: 'gap', from: '130', f: gap }, { n: 'complex', from: '133', f: complex }, { n: 'proof', from: '136', f: proof }, { n: 'idea1', from: '145', f: idea1 }, { n: 'walk', from: '148', f: walkSim }, { n: 'count', from: '151', f: count }, { n: 'quiz', from: '155', f: quiz }, { n: 'bridge', from: '157', f: bridge }];
