// s4.js: lines 401-421, what jumped: the stiffness, a zero that crosses the field and wipes out one turn, the value just below the border, the line of Cornell, where 2 and pi come from, the same fall in the computer
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, axes, TAU, PI, num, clip, group, rng, back } from 'board';
import { hang, wr, pop, fade, page, term, tick, cross, under, note, aw, field, zero, spin, heat, reel, plane, spanC, curl } from './kit.js'; import { card } from 'card'; import { blend, TM, metal, RP, COLD, debt } from 'parts'; import { UL, FILM, rho, HE, layerIcon } from './s0.js';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), P4 = 4;

const what = () => {                                                      // 401
  page(P4, A`نريد: أن نعرف ما الذي قفز`); const a = axes(190, 230, 900, 660, [0, 1.6, 0, 4.6], { p: q('401', -.06, .5) }), Tc = .95; alpha(fade('401', -.04), () => put(A`درجة الحرارة`, 1090, 965, 58, { c: K.s }));
  const P = [[a.X(1.57), a.Y(0)], [a.X(Tc), a.Y(0)]]; for (let j = 0; j <= 50; j++) { const T = lerp(Tc, .02, j / 50); P.push([a.X(T), a.Y(rho(Tc, T))]); } line(P, { c: K.c, w: 8, p: q('401', 0, 1.3) });
  const k = q('401', 'w9', .5); if (k > 0) { const x = a.X(Tc), y0 = a.Y(0), y1 = a.Y(UL * Tc); line([[x, y0], [x, lerp(y0, y1, k)]], { c: K.y, w: 17, glow: 1.6 }); if (k >= 1) arrow(1270, 600, x + 40, 600, { c: K.y, w: 7, h: 28, p: q('401', 'w10', .5) }); }
  wr(A`هذا المقدار`, 1850, 560, 104, '401', 'w7', { c: K.y }); wr(A`ما هو؟`, 1850, 730, 140, '401', 'w10', { c: K.y });
};

// ---- 402: hold one end, twist the other ----
const NX = 13, NY = 7, S = 84, FX = 640, FY = 560, X0 = FX - (NX - 1) / 2 * S, X1 = FX + (NX - 1) / 2 * S;
const grips = (a, turn = 0) => alpha(a, () => [X0, X1].forEach((x, i) => { B.rrect(x - 36, FY - NY / 2 * S - 8, 72, NY * S + 16, 16, '#26363f', { s: '#93a6b0', w: 4 }); for (const y of [FY - NY / 2 * S - 34, FY + NY / 2 * S + 34]) { dot(x, y, 25, '#93a6b0'); dot(x, y, 19, '#4d606a'); const c = i ? turn : 0; line([[x - 15 * Math.cos(c), y + 15 * Math.sin(c)], [x + 15 * Math.cos(c), y - 15 * Math.sin(c)]], { c: '#dfe8ec', w: 5 }); } }));
const TW = M`\tfrac12\,\Gr{J_s}\,\Y{\alpha}^{2}`;
const twist = () => {
  const t = B.T; page(P4, null); const pull = io(linT(w('402', 5), w('402', 7) + .3)), push = on('402', 'w8') ? Math.exp(-(t - w('402', 8)) * .55) * Math.sin((t - w('402', 8)) * 7) * .13 : 0, more = io(linT(w('4021', 11), w('4021', 13))) * (.62 + .38 * Math.cos(Math.max(0, t - w('4021', 13)) * 1.6)), al = 1.45 * pull * (1 - .10 * ss(w('402', 8), w('402', 9), t)) + push * pull + .42 * more;
  grips(fade('402', 'w1', .4), al); alpha(fade('402', -.05), () => field(FX, FY, NX, NY, S, (x, y) => PI / 2 - al * (x / (NX - 1) + .5), { c: (x, y, i) => i === 0 || i === NX - 1 ? K.y : K.c, w: 7, h: 24 }));
  const cx = X1, cy = FY - NY / 2 * S - 34; if (pull > 0) arc(cx, cy, 62, PI / 2, PI / 2 - al, { c: K.y, w: 7 }); if (pull > .05) put(M`\alpha`, cx + 78, cy - 26, 66, { c: K.y, a: pull }); const rz = q('402', 'w8', .4); if (rz > 0) curl(X1 + 10, FY, 150 + 34 * more, -.62 - .16 * more, -.62 - .16 * more + (1.24 + .32 * more) * rz);
  wr(A`الحقل يقاوم`, 1850, 300, 88, '402', 'w8', { c: K.o }); { const [x1] = wr(A`طاقة الليّ:`, 1850, 480, 70, '4021', 0, { c: K.w }), X = x1 - 34 - B.wd(TW, 84); wr(TW, X, 480, 84, '4021', 'w3', { d: 1.6 }); hang(TW, X, 480, 84, [4, 5], A`زاوية الليّ`, '4021', 'w4', { c: K.y, up: 1, dy: 30, z: 44, dx: -20 }); hang(TW, X, 480, 84, [2, 3], A`الصلابة`, '4021', 'w8', { c: K.g, dy: 50, z: 44, dx: -20 }); } note(A`في حقل مربّع`, 1850, 570, '4021', 'w2', { z: 50 });
  if (on('4021', 'w9')) { const L = 330 + 120 * more, X = 1850, Y = 985, n = 11, a = q('4021', 'w9', .5); alpha(a, () => { line([[X, Y - 52], [X, Y + 52]], { c: K.s, w: 10 }); line([[X, Y], [X - 40, Y], ...Array.from({ length: 2 * n }, (_, i) => [X - 40 - (i + .5) * L / (2 * n), Y + (i % 2 ? 30 : -30)]), [X - 40 - L, Y], [X - 80 - L, Y]], { c: K.o, w: 6 }); dot(X - 104 - L, Y, 26, '#7f97a3'); arrow(X - 140 - L, Y, X - 200 - L - 60 * more, Y, { c: K.y, w: 8, h: 26 }); }); }
  { const [x1] = wr(A`الصلابة {m|\Gr{J_s}}`, 1850, 760, 100, '402', 'w12', { c: K.y }); void x1; } wr(A`stiffness`, 1850, 880, 88, '9402', 0, { al: 'r', c: K.c });
};

// ---- 403-404: in helium the gradient is a velocity, so the stiffness is a mass that slides ----
const VS = M`\Gr{\mathbf v_s}=\frac{\hbar}{m}\,\Cy{\nabla\theta}`;
const speed = () => {
  const t = B.T; page(P4, null); [[.16, 300, A`تدرّج صغير: بطيء`, 1], [.52, 540, A`تدرّج كبير: سريع`, 4]].forEach(([k, y, m, f]) => { const a = fade('403', 'w' + f, .4); alpha(a, () => { for (let i = 0; i < 13; i++) aw(120 + i * 84, y, PI / 2 - k * i, 62, { w: 6, h: 22 }); const v = k * 460, x = 90 + ((t * v) % 1060); dot(x, y + 78, 13, '#eaf8ff', { glow: 2.4 }); arrow(x + 18, y + 78, x + 18 + k * 300, y + 78, { c: K.g, w: 8, h: 24 }); }); note(m, 1170, y - 66, '403', 'w' + (f + 1), { z: 48 }); });
  { const X = 1850 - B.wd(VS, 116); wr(VS, X, 380, 116, '403', 'w3', { d: 1.6 }); hang(VS, X, 380, 116, [3, 3], A`ثابت بلانك على {m|2\pi}`, '4031', 'w1', { c: K.p, up: 1, dy: 26, dx: -40 }); hang(VS, X, 380, 116, [4, 4], A`كتلة الذرّة`, '4031', 'w8', { c: K.o, dy: 60, dx: -50 }); hang(VS, X, 380, 116, [5, 6], A`التفاف الطور`, '4031', 'w12', { c: K.c, dy: 118 }); } note(A`{m|\Gr{\mathbf v_s}} : سرعة المائع الفائق`, 1850, 665, '403', 'w6', { z: 52, c: K.w });
  const a = fade('403', 'w7', .5); if (a > 0) { alpha(a, () => { const X = 470, Y = 840, R = 250, k = .36; metal(X, Y, R, k, 40, () => COLD); for (let i = 0; i < 12; i++) { const b = i / 12 * TAU + t * .9, p = RP(X, Y, R, k, b); dot(p[0], p[1], 7, '#eaf8ff', { glow: 2.2 }); } }); wr(A`تيّار الحلقة لا يتوقّف`, 1850, 850, 84, '403', 'w10', { c: K.y }); note(A`المحاضرة 1`, 1850, 930, '403', 'w10', { z: 48 }); }
};
const mass = () => {
  const t = B.T; page(P4, null); const E = 1850, F0 = M`\tfrac12\,\Gr{\rho_s}\,v_s^2`, x0 = 1020, z = 80, xe = x0 + B.wd(F0, z) + 22; wr(A`طاقة الحركة في المتر المربّع`, E, 230, 58, '4032', 'w3', { c: K.s });
  put(F0, x0, 390, z, { p: q('4032', 'w5', w('4032', 9) - w('4032', 5) + .3, u => u) }); put(M`=\tfrac12\,\Gr{\rho_s}\,\frac{\hbar^2}{m^2}\,|\nabla\theta|^2`, xe, 390, z, { p: q('4032', 'w10', 1.2, u => u) }); put(M`=\tfrac12\,\Y{J_s}\,|\nabla\theta|^2`, xe, 540, z, { p: q('4032', 'w14', .9, u => u) });
  wr(M`\Y{J_s}=\Gr{\rho_s}\,\frac{\hbar^2}{m^2}`, 1500, 758, 114, '404', 'w4', { d: 1.1, al: 'c' }); term(A`كثافة المائع الفائق {m|\Gr{\rho_s}}`, A`superfluid density`, E, 910, 58, '404', 'w16', { c: K.w, f2: 'w18' }); note(A`كيلوغرامات في المتر المربّع`, E, 988, '404', 'w8', { z: 48 });
  // the wall swings, one part of the film goes with it, the other stays where it is
  const a = fade('4032', -.05), sw = 62 * Math.sin(t * 2.6), X = 470, Y = 660; alpha(a, () => clip(60, 200, 850, 720, () => { B.rrect(X - 460 + sw, Y, 920, 150, 10, '#b06a3c'); for (let i = 0; i < 8; i++) line([[X - 420 + i * 120 + sw, Y + 20], [X - 470 + i * 120 + sw, Y + 130]], { c: '#8d4f28', w: 5 }); for (let i = -1; i < 17; i++) dot(X - 440 + i * 56 + sw, Y - 27, 25, '#2f83a8'); for (let r = 0; r < 3; r++) for (let i = -1; i < 17; i++) { const lv = Math.sin(i * 2.1 + r * 1.7 + t * 3) * 3; dot(X - 440 + i * 56 + (r % 2 ? 28 : 0), Y - 82 - r * 50 + lv, 25, '#9fe0fb'); } }));
  arrow(X - 60 + sw, Y + 200, X - 160 + sw, Y + 200, { c: K.o, w: 7, h: 24, a }); arrow(X + 60 + sw, Y + 200, X + 160 + sw, Y + 200, { c: K.o, w: 7, h: 24, a }); note(A`الجدار يتأرجح`, X, 940, '404', 'w10', { al: 'c', z: 58, c: K.o }); wr(A`وهذه لا تتحرّك معه`, X, 420, 66, '404', 'w7', { al: 'c', c: K.g });
};

// ---- 405-406: one zero crosses the twisted field ----
// theta(x, y) of a +1 vortex at height y0 (0..H, in steps) in a field of width L and height H; both ends held upright, no current through the upper and lower edge (mirror images)
// the turn between the ends is 1 below the vortex and 0 above it, whatever y0 is; y0 = H: one full turn everywhere, y0 = 0: no turn left
const HF = NY, XV = .5, argS = (a, b) => Math.atan2(Math.cosh(a) * Math.sin(b), Math.sinh(a) * Math.cos(b)), thI = (x, y, y0) => { const k = PI / (2 * HF); return PI / 2 + TAU * (y0 / HF) * x / (NX - 1) + argS(k * (x - XV), k * (y - y0)) - argS(k * (x - XV), k * (y + y0)); };
const wr1 = d => d - TAU * Math.round(d / TAU), thV = (x, y, y0) => { const h = (NX - 1) / 2, u = x / (NX - 1) + .5; return thI(x, y, y0) - wr1(thI(-h, y, y0) - PI / 2) * (1 - u) - wr1(thI(h, y, y0) - PI / 2) * u; };      // the last few degrees at the held ends (the mirror formula is for a field that is long to both sides)
export const row = (y0, n = 400) => Array.from({ length: n + 1 }, (_, i) => { const x = (i / n - .5) * (NX - 1), y = HF / 2, d = Math.hypot(x - XV, y - y0), f = y0 >= HF ? 1 : d / Math.sqrt(d * d + .3), a = thV(x, y, y0); return [f * Math.cos(a), f * Math.sin(a)]; });
const crossing = () => {
  const t = B.T, two = t >= at('406') - .15, wound = two ? io(linT(at('406') - .15, w('406', 5))) : io(linT(at('405') - .1, w('405', 7))), a0 = w('405', 8), a1 = at('405', 'e') - .1, mid = w('406', 14), b0 = w('406', 9), H = HF; let u = two ? lin(b0, 2 * mid - b0, t) : lin(a0, a1, t); const y0 = H * (1 - (u < .5 ? 2 * u * u : 1 - 2 * (1 - u) ** 2)), go = u > 0;
  page(P4, null); grips(1, go ? 0 : TAU * wound); const Yp = y => FY + (H / 2 - y) * S, hid = two && u >= 1 ? 1 : 0;
  if (two) B.rrect(X0 - 30, FY - S / 2 + 2, X1 - X0 + 60, S - 4, 12, '#1c4453', { a: q('406', 'w3', .4) });
  field(FX, FY, NX, NY, S, (x, y) => go ? thV(x, y + H / 2, y0) : PI / 2 + TAU * wound * (x / (NX - 1) + .5), { l: (x, y) => S * .76 * (go && u < 1 ? ss(.05, .85, Math.hypot(x - XV, y + H / 2 - y0)) : 1), c: (x, y, i) => i === 0 || i === NX - 1 ? K.y : K.c, w: 7, h: 24 });
  if (go && u < 1) { const zx = FX + XV * S, zy = Yp(y0); line([[X0 - 30, zy], [X1 + 30, zy]], { c: K.r, w: 3, dash: [12, 12], a: .6 }); zero(zx, zy, 21); }
  // turns between the two ends, above and below the zero
  const lx = X1 + 92, cnt = (v, y) => num(v, lx, y + 26, 84, { al: 'c', c: v === '1' ? K.y : K.s }); if (!go) { if (wound >= 1 || t > w('405', 7)) cnt('1', FY); } else if (u >= 1) cnt('0', FY); else { if (H - y0 > .9) cnt('0', (Yp(H) + Yp(y0)) / 2); if (y0 > .9) cnt('1', (Yp(y0) + Yp(0)) / 2); }
  if (!two) { wr(A`لفّة كاملة`, 1850, 330, 92, '405', 'w6', { c: K.y }); wr(A`دوّامة واحدة تعبر`, 1850, 540, 80, '405', 'w9', { c: K.r }); wr(A`فتمحو اللفّة`, 1850, 750, 96, '405', 'w12', { c: K.w }); }
  else {                                                                  // the arrows of the marked row, all drawn from one point: the closed curve of Lecture 1
    const X = 1580, Y = 520, R = 200, p = q('406', 'w3', .6); alpha(p, () => { plane(X, Y, 262, 262, { lab: false }); const C = go ? row(y0) : Array.from({ length: 401 }, (_, i) => { const a = PI / 2 + TAU * wound * i / 400; return [Math.cos(a), Math.sin(a)]; }); line(C.map(([a, b]) => [X + a * R, Y - b * R]), { c: K.c, w: 7 }); if (!go || y0 >= H) dot(X, Y, 11, K.r); else dot(X, Y, 11, K.r, { glow: 1.6 + 3 * Math.exp(-(((t - mid) / .35) ** 2)) }); });
    note(A`أسهم الصفّ الأوسط، من نقطة واحدة`, 1850, 215, '406', 'w4', { z: 46 }); if (on('406', 'w9')) { const [x1] = wr(A`عدد اللفّات:`, 1760, 890, 76, '406', 'w9'); num(t < mid ? '1' : '0', x1 - 34, 890, 104, { al: 'r', c: K.y }); }
    wr(A`لا يتغيّر اللفّ إلّا إذا عبر الصفر`, FX, 985, 84, '406', 'w10', { al: 'c', c: K.y });
  }
};
// ---- 407: many of them ----
let RW = null; const MX = 19, MY = 9, MS = 64, I0 = 3, J0 = 12, many = () => {                                           // the ends are free again: arrows of the simulation at k_BT = 1.2 J, a window with zeros of both signs
  const t = B.T; page(P4, null); RW ||= reel(SIM.warm); const k0 = Math.round((RW.F - 1) * .9), F = Math.min(RW.F - 1.001, lin(at('407') - .6, at('408') + .4, t) * (RW.F - 1 - k0) + k0), k = Math.floor(F), f = F - k, x0 = FX + 24 - (MX - 1) / 2 * MS, y0 = FY + (MY - 1) / 2 * MS; B.rrect(x0 - MS * .7, y0 - (MY - .3) * MS - MS * .3, (MX + .4) * MS, (MY + .4) * MS, 14, '#132830', { s: K.d, w: 3 });
  for (let j = 0; j < MY; j++) for (let i = 0; i < MX; i++) { const a = RW.th(k, I0 + i, J0 + j), b = a + f * wr1(RW.th(k + 1, I0 + i, J0 + j) - a); aw(x0 + i * MS, y0 - j * MS, b, MS * .74, { w: 5.5, h: 19 }); }
  RW.zeros(k).forEach(([x, y, n]) => { if (x > I0 && x < I0 + MX - 1 && y > J0 && y < J0 + MY - 1) dot(x0 + (x - I0) * MS, y0 - (y - J0) * MS, 16, n > 0 ? K.y : K.c, { glow: 1.8 }); });
  wr(A`ضاع الليّ كلّه`, 1850, 420, 96, '407', 'w6', { c: K.r }); wr(M`J_s=0`, 1850, 660, 160, '407', 'w10', { al: 'r', c: K.r }); wr(A`فوق الحدّ`, 1850, 800, 80, '407', 'w12', { c: K.w });
};

// ---- 408-410: the value just below the border ----
const JT = () => SIM.flow, below = () => {
  const t = B.T; page(P4, A`نريد: الصلابة تحت الحدّ مباشرة`); const f = JT(), Tc = f.Tc, a = axes(200, 260, 860, 620, [0, 1.75, 0, 1.12], { p: q('408', -.06, .5), yt: [[1, M`J`]], z: 52 }), pi2 = 2 / PI; alpha(fade('408', -.04), () => { put(A`درجة الحرارة`, 1060, 1015, 54, { c: K.s }); put(M`J_s`, 214, 238, 60, { c: K.y, al: 'l' }); put(M`T_c`, a.X(Tc), a.Y(0) + 66, 58, { al: 'c' }); });
  const dn = q('408', 'w2', .7); line([[a.X(1.74), a.Y(0) - 4], [a.X(Tc), a.Y(0) - 4]], { c: K.y, w: 9, p: dn }); alpha(q('408', 'w2', .5), () => { put(A`فوق الحدّ`, a.X((Tc + 1.75) / 2), a.Y(.09), 46, { al: 'c', c: K.w }); });
  const gl = q('409', 'w4', 1.0); line([[a.X(0), a.Y(0)], [a.X(1.72), a.Y(pi2 * 1.72)]], { c: K.g, w: 6, p: gl }); if (gl > 0) put(M`\pi J_s=2k_BT`, a.X(.07), a.Y(.55), 58, { c: K.g, p: q('409', 'w5', .7) });
  const jp = q('409', 'w11', .9); if (jp > 0) { const x = a.X(Tc), y1 = a.Y(pi2 * Tc); line([[x, y1], [x, lerp(y1, a.Y(0), jp)]], { c: K.y, w: 15, glow: 1.5 }); dot(x, y1, 15, K.y, { glow: 2.4 }); }
  const cv = q('410', 'w2', 1.6); if (cv > 0) { const P = []; f.T.forEach((T, i) => { if (T < Tc) P.push([a.X(T), a.Y(f.Js[i])]); }); P.push([a.X(Tc), a.Y(pi2 * Tc)]); line(P, { c: K.y, w: 9, p: cv }); line([[a.X(0), a.Y(1)], [a.X(1.74), a.Y(1)]], { c: K.s, w: 3, dash: [14, 12], p: cv }); const e = pop('410', 'w9', .5); if (e > 0) { arrow(a.X(1.18), a.Y(1.0) + 3, a.X(1.18), a.Y(.915), { c: K.c, w: 6, h: 16 }); } }
  // right column
  const out = 1 - ss(at('409') - .4, at('409'), t); if (out > 0) alpha(out, () => { wr(A`الصلابة صفر`, 1850, 330, 84, '408', 'w3', { c: K.w }); wr(A`وتحته؟`, 1850, 470, 104, '408', 'w7', { c: K.y }); wr(M`\big(\Or{\pi J}-\Rd{2k_BT}\big)`, 1850, 730, 120, '408', 'w9', { al: 'r', d: .9 }); });
  if (on('409', -.03)) { wr(M`\Or{\pi J_s}=\Rd{2k_BT_c}`, 1850, 330, 104, '409', 'w4', { al: 'r', d: 1.6 }); wr(M`\Y{J_s(T_c^-)}=\frac{2}{\pi}\,k_BT_c`, 1850, 560, 104, '409', 'w10', { al: 'r', d: 1.3 }); note(A`{m|T_c^-} : تحت الحدّ مباشرة`, 1850, 700, '409', 'w12', { z: 48 }); }
  if (on('410', -.03)) { wr(A`{m|J} : بين جارين`, 1850, 815, 60, '410', 'w1', { c: K.s }); wr(A`{m|\Y{J_s}} : ما نقيسه من بعيد`, 1850, 905, 60, '410', 'w5'); note(A`الأزواج تُضعفها، والحساب في الملفّ المكتوب`, 1850, 990, '410', 'w10', { z: 46, c: K.c }); }
};

// ---- 411-413: in the language of helium ----
const FM = M`\frac{\rho_s(T_c^-)}{T_c}=\frac{m^2}{\hbar^2}\cdot\frac{2k_B}{\pi}=8\pi\,\Rd{k_B}\left(\frac{\Gr{m}}{\Pu{h}}\right)^{2}`;
const helium = () => {
  const t = B.T; page(P4, A`نريد: القفزة بلغة الهيليوم`); const Z = 104, FX0 = 960 - B.wd(FM, Z) / 2, FY0 = 450; put(FM, FX0, FY0, Z, { p: q('411', 'w4', 4.6, u => u) }); note(A`{m|J_s=\rho_s\,\hbar^2/m^2} ، {m|\hbar=h/2\pi}`, 1850, 240, '411', 'w1', { z: 48 });
  if (on('411', 'w4')) { const l = 1 - ss(at('412') - .6, at('412') - .1, t); if (l > 0) alpha(l, () => { note(A`كثافة المائع الفائق`, 610, 640, '411', 'w4', { z: 60, c: K.w }); note(A`مقسومة على درجة حرارة القفزة`, 610, 730, '411', 'w7', { z: 60, c: K.w }); }); }
  if (on('412', -.03)) alpha(1 - fade('413', -.03, .4), () => {
    const scan = linT(w('412', 1), w('412', 5)); if (scan > 0 && scan < 1) { const x = lerp(FX0, FX0 + B.wd(FM, Z), io(scan)); alpha(ss(0, .1, scan) * (1 - ss(.9, 1, scan)), () => { B.rrect(x - 80, FY0 - 170, 160, 230, 20, 'rgba(255,210,74,.10)', { s: K.y, w: 4 }); }); }
    [[A`السُّمك`, 'w3', 'w4', 330, () => layerIcon(330, 700, 3, 1)], [A`السطح`, 'w8', 'w10', 760, () => { B.rrect(700, 690, 120, 56, 6, '#b06a3c'); line([[700, 690], [820, 690]], { c: '#e09a63', w: 6 }); }]].forEach(([m, a, b, x, f]) => { const k = pop('412', a, .45); if (k <= 0) return; group(x, 720, Math.min(1.4, k * 1.4), () => { B.g.translate(-x, -720); f(); }); wr(m, x, 900, 76, '412', a, { al: 'c', c: K.s }); cross(x, 720, 190, q('412', b, .5)); });
    [['#86d98f', 'w15', A`كتلة الذرّة`, 1790, 660, K.g], ['#ff6a5c', 'w17', A`ثابت بولتزمان`, 1790, 760, K.r], ['#c7a2ff', 'w17', A`ثابت بلانك`, 1790, 860, K.p]].forEach(([c, wd, m, x, y, col], j) => { const d = j === 2 ? .35 : 0, p = lin(w('412', +wd.slice(1)) + d, w('412', +wd.slice(1)) + d + .5, t); if (p <= 0) return; const b = spanC(FM, FX0, FY0, Z, c); ring((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, Math.max(b[2] - b[0], b[3] - b[1]) * .62 + 7, { c: col, w: 5, p }); put(m, x, y, 72, { p, c: col }); });
  });
  if (on('413', -.02)) { const v = q('413', 'w1', 1.1); const u = q('4131', -.05, .6); put(M`=3.49\times10^{-8}\ \mathrm{kg\,m^{-2}\,K^{-1}}`, 960, 700, 104, { al: 'c', p: v, c: K.y }); if (u < 1) alpha(1 - u, () => { FILM.forEach((_, i) => layerIcon(520 + i * 220, 880, i, fade('413', .30 + i * .05, .3))); line([[430, 950], [1490, 950]], { c: K.g, w: 8, p: q('413', 'w7', 1) }); });
    if (u > 0) alpha(u, () => { put(A`{m|35\ \mu\mathrm{g}} في المتر المربّع، عن كلّ درجة`, 1850, 850, 66, { p: q('4131', 'w5', 1.6, k => k) }); B.rrect(130, 960, 860, 52, 8, '#b06a3c'); for (let i = 0; i < 15; i++) { const f = [0, 2, 3, 5, 7, 8, 11, 13].includes(i), k = pop('4131', .05 + i * .02, .35); if (k > 0) { if (f) dot(162 + i * 57, 932, 26 * k, '#9fe0fb'); else ring(162 + i * 57, 932, 24 * k, { c: K.s, w: 3, dash: [7, 8] }); } } put(A`أقلّ من طبقة واحدة من الذرّات`, 1850, 975, 66, { p: q('4131', 'w14', .9, k => k), c: K.y }); }); }
};

// ---- 414-415: the points of 1978 (read from figure 3 of the Nobel lecture, to about 0.01 K and 0.03 units) and the line of the theory; T_c in K, rho_s in 1e-8 kg m^-2 ----
const DATA = [
  { c: K.y, f: 'dot', p: [[.326, .87], [.346, 1.15], [.351, 1.42], [.387, 1.53], [.467, 1.58], [.497, 1.85], [.519, 1.74], [.54, 2.02], [.539, 1.42], [.587, 1.89], [.6, 1.93], [.604, 1.85], [.591, 1.81], [.697, 2.63], [.829, 2.73], [.877, 3.79], [.889, 3.41], [.911, 2.73], [.927, 2.86], [.89, 3.13], [.914, 3.16], [.886, 3], [.9, 3.06], [.91, 3.08], [.911, 2.94], [.899, 2.97], [1.081, 4.42], [1.079, 4.04], [1.08, 3.89], [1.096, 3.89], [1.107, 3.94], [1.179, 4.23], [1.206, 4.29], [1.599, 5.05], [.316, 1.45], [.367, 1.28], [.719, 2.78], [1.23, 5]] },
  { c: K.c, f: 'ring', p: [[1.671, 5.83], [1.721, 6.34], [.456, 1.15], [.68, 2.45], [.972, 3.45], [1.042, 3.69], [1.158, 3.93], [1.33, 4.86], [.846, 3.89], [.834, 3.36], [.799, 2.91], [.75, 2.55], [1.048, 3.42], [1.121, 3.77], [1.15, 3.77], [1.189, 4.4], [1.212, 4.21], [1.31, 4.05], [1.41, 4.35], [1.495, 4.76], [1.512, 4.71], [1.59, 5.53], [1.776, 5.7], [1.845, 6.01]] }];
const data = () => {
  const t = B.T; page(P4, null); const a = axes(210, 200, 960, 730, [0, 2, 0, 7.5], { p: q('414', -.05, .5), z: 44, xt: [[0, M`0`], [.5, M`0.5`], [1, M`1`], [1.5, M`1.5`], [2, M`2`]], yt: [[2, M`2`], [4, M`4`], [6, M`6`]] });
  alpha(fade('414', -.03), () => { put(A`درجة حرارة القفزة {m|T_c\ (\mathrm{K})}`, 1170, 1035, 50, { c: K.s }); put(M`\rho_s(T_c^-)\ \ (10^{-8}\ \mathrm{kg\,m^{-2}})`, 214, 172, 50, { c: K.s }); });
  const ln = q('414', 'w4', 1.2); line([[a.X(0), a.Y(0)], [a.X(2), a.Y(2 * UL)]], { c: K.g, w: 8, p: ln }); const t0 = w('414', 1), all = DATA.flatMap((D, k) => D.p.map(p => [p, D, k])).sort((u, v) => u[0][0] - v[0][0]);
  all.forEach(([[x, y], D], i) => { const k = back(lin(t0 + i * .028, t0 + i * .028 + .35, t)); if (k <= 0) return; if (D.f === 'dot') dot(a.X(x), a.Y(y), 11 * k, D.c); else ring(a.X(x), a.Y(y), 10 * k, { c: D.c, w: 4 }); });
  const c0 = on('415', -.04) ? 1 - ss(at('415') - .35, at('415'), t) : 1; if (c0 > 0) alpha(c0, () => { const L = q('414', 'w2', .4); alpha(L, () => { dot(1822, 288, 12, K.y); ring(1822, 372, 11, { c: K.c, w: 4 }); }); wr(A`الأسطوانة التي تلتوي`, 1785, 304, 56, '414', 'w2', { c: K.w }); wr(A`طرق أخرى`, 1785, 388, 56, '414', 'w3', { c: K.w }); note(A`من الشكل 3 في محاضرة نوبل لكوسترليتز`, 1850, 470, '414', 'w3', { z: 42 }); wr(M`\Gr{\rho_s=8\pi k_B\left(\tfrac{m}{h}\right)^{2}T_c}`, 1850, 660, 68, '414', 'w5', { al: 'r' }); wr(A`لا عدد نضبطه بأيدينا`, 1850, 830, 74, '414', 'w7', { c: K.g }); });
  if (on('415', -.03)) { card('either', 1520, 360, 610, fade('415', -.03), { sweep: q('415', 'w3', w('415', 11) - w('415', 3) + .4, u => u) }); note(A`محاضرة نوبل، صفحتا 93 و94`, 1850, 560, '415', 'w2', { z: 44 }); wr(A`والنقاط على الخطّ`, 1850, 760, 92, '415', 'w12', { c: K.y }); }
};

// ---- 416-417: where the number comes from ----
const origin = () => {
  const t = B.T; page(P4, A`نريد: من أين جاء العدد؟`); const late = ss(at('417') - .3, at('417') + .2, t), F1 = M`\frac{J_s(T_c^-)}{k_BT_c}=\frac{\Y{2}}{\Cy{\pi}}`; put(F1, 960, 420, 146, { al: 'c', p: q('416', 0, 1.6, u => u) });
  alpha(1 - .999 * late, () => {
    const p = fade('416', 'w7', .4), X = 1480, Y = 740, sp = linT(w('416', 7), w('416', 11) + .5); alpha(p, () => { ring(X, Y, 128, { c: K.d, w: 3 }); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU, k = ss(a / TAU - .02, a / TAU + .05, sp * 1.05); aw(X + 128 * Math.cos(a), Y - 128 * Math.sin(a), a + PI / 2, 58 * k, { w: 7, h: 24, c: K.c }); } zero(X, Y, 15); arc(X, Y, 62, 0, TAU * sp * .94, { c: K.y, w: 6 }); }); wr(A`{m|\Cy{\pi}} من لفّة السهم`, 1480, 1000, 72, '416', 'w7', { al: 'c' });
    const p2 = fade('416', 'w12', .4), x0 = 330, y0 = 610, D = 260; alpha(p2, () => { for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) { const k = lin(0, 1, linT(w('416', 12), w('416', 15) + .3) * 8 - (i + j) * .55); if (k > 0) B.rrect(x0 + i * D / 6 + 3, y0 + j * D / 6 + 3, D / 6 - 6, D / 6 - 6, 4, '#2a5f73', { a: k }); } arrow(x0 - 22, y0 + D, x0 - 22, y0, { c: K.y, w: 7, h: 24, p: q('416', 'w13', .5) }); arrow(x0, y0 + D + 22, x0 + D, y0 + D + 22, { c: K.y, w: 7, h: 24, p: q('416', 'w14', .5) }); }); wr(A`{m|\Y{2}} من بُعدي الحقل`, 460, 1000, 72, '416', 'w12', { al: 'c' });
  });
  if (late > 0) alpha(late, () => { wr(A`لا شيء من المادّة نفسها`, 960, 640, 84, '417', 'w1', { al: 'c', c: K.w }); const [x1] = wr(A`طاقة دوّامة عددها {m|\Y{n}}:`, 1560, 810, 70, '417', 'w7', { c: K.s }); wr(M`\pi J\,\Y{n}^{2}\,\ln(L/a)`, x1 - 40, 810, 84, '417', 'w7', { al: 'r' }); wr(A`وأصغر عدد صحيح {m|\Y{n=1}} ، فهو يضبط القفزة`, 960, 960, 84, '417', 'w8', { al: 'c', c: K.y }); });
};

// ---- 418: the computer ----
const fall = () => {
  const t = B.T; page(P4, A`نريد: أن نرى السقوط في الحاسوب`); const Mc = SIM.mc; if (!Mc) return; const a = axes(200, 230, 1000, 720, [0, 1.5, 0, 1.05], { p: q('418', -.05, .5), z: 44, xt: [[0, M`0`], [.5, M`0.5`], [1, M`1`], [1.5, M`1.5`]], yt: [[0, M`0`], [.5, M`0.5`], [1, M`1`]] });
  alpha(fade('418', -.03), () => { put(M`k_BT/J`, 1200, 1050, 54, { al: 'r', c: K.s }); put(M`J_s/J`, 214, 205, 54, { c: K.s }); }); const n = Mc.L.length, t0 = w('418', 2), dt = (w('418', 10) - t0) / n, TK = .8929;
  line([[a.X(0), a.Y(0)], [a.X(1.5), a.Y(3 / PI)]], { c: K.g, w: 6, p: q('418', 0, 1) }); B.lab(M`\pi J_s=2k_BT`, a.X(.07), a.Y(.44), 56, { c: K.g, p: q('418', .02, .8) });
  Mc.L.forEach((L, i) => { const p = io(lin(t0 + i * dt, t0 + i * dt + 1.1, t)); if (p <= 0) return; const c = blend('#2c6f8c', '#e8fbff', i / (n - 1)), P = Mc.T.map((T, k) => [a.X(T), a.Y(Math.max(0, Mc.rho[i][k]))]); line(P, { c, w: 5, p }); if (p >= 1) P.forEach(q2 => dot(q2[0], q2[1], 7, c)); const y = 330 + i * 92; alpha(p, () => { line([[1300, y], [1400, y]], { c, w: 7 }); dot(1350, y, 9, c); put(M`L/a=`, 1430, y + 18, 60, { c: K.w }); num(L, 1430 + B.wd(M`L/a=`, 60) + 12, y + 18, 60, { c: K.w }); }); });
  const k = pop('418', 'w11', .5); if (k > 0) { dot(a.X(TK), a.Y(2 / PI * TK), 17 * k, K.y, { glow: 2.6 }); } wr(A`يقترب من الخطّ`, 1850, 790, 64, '418', 'w11', { c: K.y }); wr(M`k_BT_c=0.89\,J`, 1850, 890, 76, '4181', 'w3', { al: 'r', c: K.y });
  { const m = M`\frac{\pi J}{2}`, x = 1850 - B.wd(m, 60), p = q('4181', 'w6', .5); put(m, x, 1000, 60, { c: K.s, p }); line([[x - 14, 1034], [x + B.wd(m, 60) + 14, 938]], { c: K.r, w: 7, p: q('4181', 'w9', .5) }); if (on('4181', 'w10')) { const u = q('4181', 'w11', .9), X = a.X(TK), y1 = a.Y(1), y2 = a.Y(2 / PI * TK) - 22; arrow(X, y1, X, lerp(y1, y2, u), { c: K.o, w: 7, h: 24 }); line([[a.X(0), y1], [X, y1]], { c: K.o, w: 3, dash: [12, 10], p: q('4181', 'w10', .5) }); put(A`الأمواج والأزواج`, a.X(1.485), a.Y(.60), 50, { c: K.o, p: q('4181', 'w15', .8) }); put(A`أضعفت الصلابة`, a.X(1.485), a.Y(.515), 50, { c: K.o, p: q('4181', 'w14', .8) }); } }
};

// ---- 419-420: question ----
const ask = () => {
  const t = B.T; page(P4, null); wr(A`سؤال`, 1850, 210, 100, '419', 0, { c: K.y }); const a = axes(200, 200, 900, 720, [0, 2, 0, 7.5], { p: q('419', 'w2', .5) }); alpha(fade('419', 'w2'), () => { put(A`درجة الحرارة`, 1100, 990, 54, { c: K.s }); put(A`الصلابة عند القفزة`, 214, 172, 54, { al: 'l', c: K.s }); }); const T1 = .7, R1 = UL * T1, k1 = pop('419', 'w5', .45), kA = q('420', 'w1', .9);
  if (k1 > 0) { alpha(cl(k1), () => { line([[a.X(T1), a.Y(0)], [a.X(T1), a.Y(R1)]], { c: K.y, w: 13 }); }); dot(a.X(T1), a.Y(R1), 16 * k1, K.y); } const h2 = q('419', 'w9', .7); if (h2 > 0) { line([[a.X(0), a.Y(2 * R1)], [a.X(2), a.Y(2 * R1)]], { c: K.c, w: 5, dash: [16, 14], p: h2 }); line([[a.X(0), a.Y(R1)], [a.X(T1), a.Y(R1)]], { c: K.s, w: 4, dash: [16, 14], p: h2 }); }
  wr(A`الأوّل: {m|J_s}`, 1850, 380, 84, '419', 'w5', { c: K.y }); wr(A`الثاني: {m|2J_s}`, 1850, 510, 84, '419', 'w9', { c: K.c }); wr(A`أين يقفز الثاني؟`, 1850, 680, 92, '419', 'w12', { c: K.w }); TM(1780, 830, at('419', 'e') + .1, at('420'));
  if (on('420')) { line([[a.X(0), a.Y(0)], [a.X(2), a.Y(2 * UL)]], { c: K.g, w: 7, p: kA }); const u = io(linT(w('420', 1) + .3, w('420', 4) + .2)); if (u > 0) { const x = a.X(lerp(T1, 2 * T1, u)), y = a.Y(lerp(R1, 2 * R1, u)); line([[x, a.Y(0)], [x, y]], { c: K.c, w: 13 }); dot(x, y, 16, K.c, { glow: 2.2 }); if (u >= 1) { put(M`T_c`, a.X(T1), a.Y(0) + 52, 56, { al: 'c', c: K.y }); put(M`2T_c`, a.X(2 * T1), a.Y(0) + 52, 56, { al: 'c', c: K.c }); } } wr(A`عند ضعف درجة الحرارة`, 1850, 820, 88, '420', 'w1', { c: K.g }); wr(A`{m|J_s/T_c} واحد`, 1850, 950, 84, '420', 'w5', { c: K.y }); }
};
const owe = () => {                                                       // 421
  const t = B.T; page(P4, null); const g = B.g, k = fade('421', -.05, .5); g.save(); g.globalAlpha *= k; g.translate(1180, 520); g.rotate(-.012); g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 30; B.rrect(-560, -260, 1200, 470, 20, '#efe5c8'); g.shadowColor = 'transparent'; for (let i = 0; i < 13; i++) dot(-515 + i * 92.5, -260, 11, '#101c23'); line([[-515, -90], [595, -90]], { c: '#c9b98c', w: 2 }); line([[-515, 60], [595, 60]], { c: '#c9b98c', w: 2 }); put(A`سجلّ الديون`, 590, -140, 88, { c: '#b2402f' }); put(A`لا يسير التيّار في عمق المعدن`, 590, 20, 68, { c: '#22303a', p: q('421', 'w3', 1.3, u => u) }); put(A`من المحاضرة 1`, 590, 150, 56, { c: '#6b5b34', p: q('421', 'w5', .8, u => u) }); g.restore();
  const p = pop('421', 'w7', .6); if (p > 0) { spin(270, 520, 130 * p, 1); zero(270, 520, 28, { p }); arrow(440, 520, 590, 520, { c: K.y, w: 8, h: 30, p: q('421', 'w9', .5) }); } wr(A`الدوّامة ستسدّده`, 960, 930, 100, '421', 'w7', { al: 'c', c: K.y });
};
export const s4 = [{ n: 'what', from: '401', f: what }, { n: 'twist', from: '402', f: twist }, { n: 'speed', from: '403', f: speed }, { n: 'mass', from: '4032', f: mass }, { n: 'cross', from: '405', f: crossing }, { n: 'many', from: '407', f: many }, { n: 'below', from: '408', f: below }, { n: 'helium', from: '411', f: helium }, { n: 'data', from: '414', f: data }, { n: 'origin', from: '416', f: origin }, { n: 'fall', from: '418', f: fall }, { n: 'ask', from: '419', f: ask }, { n: 'owe', from: '421', f: owe }];
export { DATA };
