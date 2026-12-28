// s0.js: lines 001-011, the two riddles (Marey's cat of 1894, Tonomura's ring of 1986), the one answer, the electron of the last lecture, the road
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rng, n1, back, rrect, clip, rgba } from 'board';
import { wr, pop, fade, tick, cross, under, road, electron, view, cat3, filmstrip, still94, clock, ball, blend, shade, photo, ratio, card, ball3, arrow3, sph, curve3, patch3, EC, SC, AR, FX } from './kit.js'; import { metal } from 'parts';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);
const sky = (c0, c1, y1 = 1080) => { const g = B.g, G = g.createLinearGradient(0, 0, 0, y1); G.addColorStop(0, c0); G.addColorStop(1, c1); g.fillStyle = G; g.fillRect(0, 0, 1920, y1); };

// ---- 001-002: Paris 1894, the first pictures, the camera of Marey ----
const camera = (x, y, s, u) => group(x, y, s, () => {                                          // wooden box on three legs, a brass lens, a disc with one slit that turns behind the lens
  for (const k of [-1, 0, 1]) line([[k * 40, 150], [k * 150, 420]], { c: '#7a5334', w: 20 }); rrect(-170, -150, 340, 300, 16, '#8a5a33', { s: '#3d2716', w: 7 }); for (let i = 0; i < 4; i++) line([[-160, -100 + i * 66], [160, -100 + i * 66]], { c: '#74482a', w: 4 }); for (const [a, b] of [[-150, -130], [150, -130], [-150, 130], [150, 130]]) dot(a, b, 8, '#d9b45c');
  rrect(-268, -64, 104, 128, 12, '#c99a3f', { s: '#5e4414', w: 6 }); rrect(-296, -80, 34, 160, 10, '#e0b75a', { s: '#5e4414', w: 6 }); dot(60, -6, 118, '#1c2a31'); ring(60, -6, 118, { c: '#d9b45c', w: 8 }); const f = -u * TAU; poly([0, .16, .32].map(k => [60 + 112 * Math.cos(f + k), -6 + 112 * Math.sin(f + k)]).concat([[60 + 40 * Math.cos(f + .3), -6 + 40 * Math.sin(f + .3)], [60 + 40 * Math.cos(f), -6 + 40 * Math.sin(f)]]), '#ffe9a8'); dot(60, -6, 14, '#d9b45c'); line([[60, -6], [60 + 88 * Math.cos(f + 2), -6 + 88 * Math.sin(f + 2)]], { c: '#d9b45c', w: 9 }); });
const drop = () => {
  B.board(); const t = B.T, t1 = w('001', 15), i1 = t < t1 ? 0 : Math.min(3, 1 + Math.floor((t - t1) / .55)), cam = on('002', -.03), tk = w('002', 8), n = cam ? Math.min(18, 3 + Math.max(0, Math.floor((t - at('002')) / .34))) : i1; filmstrip(330, 560, 860, n, { a: fade('001', .0, .5) });
  if (!cam) { const f = fade('001', 'w7', .5), dy = t > w('001', 16) ? 620 * (t - w('001', 16)) ** 2 : 0; alpha(f, () => { clip(620, 0, 1300, 1080, () => cat3(view(1250, 650 + dy, 255, -.42, .16), { aF: PI, aB: PI, eF: 1, eB: 1, sway: .25 * Math.sin(t * 2), look: [0, .3] })); }); wr(A`باريس {m|1894}`, 1250, 175, 140, '001', 'w1', { al: 'c', c: K.y });
    if (dy < 40) { const p = q('001', 'w12', .7); arrow(1010, 815, 1010, 975, { c: K.w, w: 9, h: 34, p }); wr(A`ظهرها إلى الأرض`, 1070, 975, 84, '001', 'w12', { al: 'l' }); } }
  else { const u = Math.max(0, t - at('002')) / .34; camera(1330, 520, 1.25, u % 1); const k = Math.exp(-6 * (u % 1) * .34); if (n < 18) dot(948, 520, 60 + 70 * k, '#fff4cf', { a: .30 * k, glow: 1.6 }); wr(A`{m|\text{Marey}}`, 1330, 215, 120, '002', 'w6', { al: 'c', c: K.y }); wr(A`صورة بعد صورة`, 700, 1030, 84, '002', 'w8', { al: 'l' }); }
};

// ---- 003: the whole series, from right to left ----
const strips = () => {
  B.board(); const t = B.T, W = 1500, x0 = 960 - W / 2, H1 = W / ratio('strip1'), H2 = W / ratio('strip2'), y1 = 118, y2 = y1 + H1 + 22, a = fade('003', .0, .5), u = q('003', 'w1', 1.6, x => x); alpha(a, () => { rrect(x0 - 12, y1 - 12, W + 24, H1 + 24, 8, '#dfe5e2'); rrect(x0 - 12, y2 - 12, W + 24, H2 + 24, 8, '#dfe5e2'); photo('strip1', 0, 0, 1, 1, x0, y1, W, H1); photo('strip2', 0, 0, 1, 1, x0, y2, W, H2); });
  arrow(1700, 66, 220, 66, { c: K.y, w: 9, h: 40, p: q('003', 'w6', 1.8) }); const c1 = [832, 768, 699].map(x => x0 + (x - 190.3) / 668.7 * W), p = q('003', 'w11', .8), z = q('003', 'w19', .8); line([[c1[2] - 82, y1 + 150], [x0 + W - 6, y1 + 150], [x0 + W - 6, y1 + H1 - 60], [c1[2] - 82, y1 + H1 - 60], [c1[2] - 82, y1 + 150]], { c: K.c, w: 7, p }); { const x = x0 + (232 - 195) / 668 * W; line([[x - 74, y2 + H2 * .40], [x + 84, y2 + H2 * .40], [x + 84, y2 + H2 - 12], [x - 74, y2 + H2 - 12], [x - 74, y2 + H2 * .40]], { c: K.y, w: 7, p: z }); }
  const L = (m, x, y, id, f, c) => { const k = q(id, f, .6, v => v); if (k > 0) { rrect(x - B.wd(m, 74) / 2 - 24, y - 70, B.wd(m, 74) + 48, 98, 14, 'rgba(14,24,30,.86)', { a: cl(k * 3) }); put(m, x, y, 74, { al: 'c', c, p: k }); } }; L(A`لا تدور`, c1[1], y1 + H1 - 82, '003', 'w12', K.c); L(A`على أرجلها!`, x0 + 1060, y2 + H2 - 46, '003', 'w20', K.y);
};

// ---- 004: the joke of Nature ----
const offended = () => {
  B.board(); const t = B.T, l = q('004', 'w4', .5) > .5 ? 1 : 0; cat3(view(560, 600, 300, -1.02 + .10 * Math.sin(t * .8), .12), { aF: 0, aB: 0, eF: .86, eB: .86, lid: l, mouth: l ? 'sad' : '', sway: .7 * Math.sin(t * 3.1), look: [.4, .1] }); wr(A`مجلّة {m|\text{Nature}}`, 1390, 190, 110, '004', 'w2', { al: 'c', c: K.y }); card('dignity', 1370, 375, 900, fade('004', 'w4', .4), { rot: 0, sweep: q('004', 'w6', 3.2, u => u) });
  wr(A`كبرياء مجروح`, 1390, 660, 128, '004', 'w6', { al: 'c' }); wr(A`لا تهتمّ بالبحث العلميّ!`, 1390, 830, 100, '004', 'w11', { al: 'c', c: K.s });
};

// ---- 005: nobody turns it ----
const nobody = () => {
  const t = B.T, g = B.g; sky('#17303c', '#29505c'); g.fillStyle = '#31583f'; g.fillRect(0, 960, 1920, 120); const r = rng(5); for (let i = 0; i < 150; i++) { const x = r() * 1920, h = 14 + 26 * r(); line([[x, 962], [x + 8 * (r() - .5), 962 - h]], { c: '#4d8a5c', w: 4 }); }
  const bob = 14 * Math.sin(t * 1.6); cat3(view(960, 480 + bob, 250, -.42, .16), { aF: PI, aB: PI, eF: 1, eB: 1, sway: .5 * Math.sin(t * 2.2), look: [0, -.2] }); const a = q('005', 'w5', .7), b = q('005', 'w7', .7); arrow(760, 948, 760, 760, { c: K.s, w: 10, h: 40, p: a }); arrow(1130, 948, 1130, 760, { c: K.s, w: 10, h: 40, p: a }); cross(945, 860, 130, q('005', 'w6', .6)); wr(A`لا أرض تدفعها`, 960, 1050, 88, '005', 'w4', { al: 'c' });
  for (let i = 0; i < 3; i++) { const y = 400 + i * 90, s = (t * .5 + i * .37) % 1; if (b > 0) line(Array.from({ length: 24 }, (_, j) => { const u = j / 23; return [130 + 260 * u + 60 * s, y + 12 * Math.sin(u * 7 + t * 4)]; }), { c: '#cfe8f1', w: 6, a: .75 * b * Math.sin(PI * s) + .1 }); } wr(A`ولا الريح`, 260, 760, 88, '005', 'w7', { al: 'c' }); cross(270, 500, 130, q('005', 'w9', .6)); wr(A`من لا يدور،`, 1850, 170, 92, '005', 'w12', {}); wr(A`لا يبدأ وحده`, 1850, 285, 92, '005', 'w15', {}); wr(A`فمن أدارها؟`, 390, 210, 150, '005', 'w19', { al: 'c', c: K.y });
};

// ---- 006: the ring, ten times smaller than a hair ----
export const donut = (x, y, R, o = {}) => {                                                      // ring seen from above; the field runs inside its body
  const g = B.g, r = R * .46, a = o.a ?? 1; alpha(a, () => { const G = g.createRadialGradient(x, y, r, x, y, R); G.addColorStop(0, '#42606f'); G.addColorStop(.5, '#8fb2c4'); G.addColorStop(1, '#3a5563'); g.fillStyle = G; g.beginPath(); g.arc(x, y, R, 0, TAU); g.arc(x, y, r, 0, TAU, true); g.fill(); ring(x, y, R, { c: '#dbeaf0', w: Math.max(1.5, R * .012) }); ring(x, y, r, { c: '#dbeaf0', w: Math.max(1.5, R * .012) });
    if (o.B > 0) { const m = (R + r) / 2, d = (R - r) * .27; g.fillStyle = '#4a2f6e'; g.globalAlpha *= o.B; g.beginPath(); g.arc(x, y, m + d, 0, TAU); g.arc(x, y, m - d, 0, TAU, true); g.fill(); for (let i = 0; i < 9; i++) { const f = i / 9 * TAU + (o.run ?? 0), P = Array.from({ length: 8 }, (_, j) => [x + m * Math.cos(f + j * .055), y - m * Math.sin(f + j * .055)]); line(P.slice(0, 7), { c: FX, w: R * .034 }); arrow(...P[5], x + m * Math.cos(f + .47), y - m * Math.sin(f + .47), { c: FX, w: R * .034, h: R * .09 }); } } });
};
const small = () => {
  B.board(); const t = B.T, z0 = io(linT(w('006', 12) - .1, w('006', 15) + .2)), z1 = io(linT(w('006', 18) - .7, w('006', 19) + .2)), k = Math.exp(lerp(Math.log(300), Math.log(34), z0 - z1)), hx = 1130, W = 2 * k * 10, sh = z0 - z1, g = B.g, X = lerp(960, 560, sh), Y = 590;
  if (sh > .01) { const x1 = X + k + lerp(900, 130, sh), G = g.createLinearGradient(x1, 0, x1 + W, 0); G.addColorStop(0, '#1d120b'); G.addColorStop(.35, '#7a5334'); G.addColorStop(.5, '#a87c50'); G.addColorStop(1, '#1d120b'); alpha(cl(sh * 1.5), () => { g.fillStyle = G; g.fillRect(x1, 0, W, 1080); const r = rng(3); for (let i = 0; i < 46; i++) { const y = r() * 1080, s = r() * .8, l = .2 + .3 * r(); line(Array.from({ length: 9 }, (_, j) => [x1 + W * (s * .9 + .05 + l * .6 * j / 8), y + 34 * Math.sin(j / 8 * PI) + 9 * n1(j, i)]), { c: '#2c1c10', w: 4, a: .45 }); } }); const p = q('006', 'w14', .6); if (sh > .9) { arrow(x1 + W / 2 - 20, 200, x1 + 8, 200, { c: K.w, w: 6, h: 26, p }); arrow(x1 + W / 2 + 20, 200, x1 + W - 8, 200, { c: K.w, w: 6, h: 26, p }); wr(A`عرض الشعرة`, x1 + W / 2, 150, 84, '006', 'w14', { al: 'c' }); } }
  donut(X, Y, k * pop('006', 'w2', .5), { B: fade('006', 'w18', .7), run: t * .5 }); if (sh > .9) { ring(X, Y, 62, { c: K.y, w: 5, p: q('006', 'w14', .6) }); wr(A`{m|10} مرّات`, X, Y + 200, 104, '006', 'w16', { al: 'c', c: K.y }); }
  if (!on('006', 'w12')) wr(A`اليابان {m|1986}`, 960, 190, 140, '006', 'w4', { al: 'c', c: K.y }); if (on('006', 'w18')) { wr(A`المجال محبوس`, 960, 200, 120, '006', 'w18', { al: 'c', c: FX }); wr(A`لا يخرج منها`, 960, 1020, 92, '006', 'w21', { al: 'c' }); }
};

// ---- 007: the wave of electrons, through the hole and outside ----
const beam = () => {
  B.board(); const t = B.T, g = B.g, X = 960, Y = 610, R = 245, k = .30, v = 330, N = 7, rows = [[-400, 0], [-322, 0], [-62, 1], [22, 1], [322, 0], [402, 0]], t0 = at('007'), front = x => line(Array.from({ length: 30 }, (_, i) => [x + 5 * Math.sin(i * .9 + t * 2), Y - 470 + i * 33]), { c: K.c, w: 3, a: .28 });
  for (let i = 0; i < 16; i++) { const x = ((t * v * .5 + i * 130) % 2080) - 80; if (x < (t - t0) * v * 1.2) front(x); }
  const body = far => rows.forEach(([dy, hole], j) => { const s = at('007', hole ? 'w5' : 'w10') - .2; for (let i = 0; i < N; i++) { const x = ((t * v + i * 290 + j * 97) % 2030) - 60; if (t < s + (x + 60) / v * .55) continue; if ((x < X) === far) electron(x, Y + dy + 6 * Math.sin(t * 3 + i + j), 25, { look: [1, 0] }); } });
  const T = f => { g.save(); g.translate(X, Y); g.rotate(-PI / 2); f(); g.restore(); };                                       // the ring stands upright; its far half first, then the electrons in the hole, then the near half
  T(() => metal(0, 0, R, k, 92, () => '#7fa3b5', { half: 0 })); body(true); body(false); T(() => metal(0, 0, R, k, 92, () => '#7fa3b5', { half: 1 }));
  wr(A`في الثقب`, 1850, 775, 92, '007', 'w7', { c: K.c }); wr(A`وخارج الحلقة`, 1850, 440, 92, '007', 'w10', { c: K.c }); const p = fade('007', 'w13', .5); if (p > 0) { rrect(330, 26, 1000, 122, 18, 'rgba(14,24,30,.88)', { a: p }); wr(A`لا أحد يلمس المجال`, 830, 122, 104, '007', 'w13', { al: 'c', c: K.y }); }
};

// ---- 008: the picture itself ----
const real86 = () => {
  B.board(); const S = .744, h = 900, wd = h * ratio('hitachi') * S, x0 = 70, y0 = 90, X = v => x0 + v / 549 * wd, Y = v => y0 + v / 361 * h, a = fade('008', .0, .5); alpha(a, () => { rrect(x0 - 12, y0 - 12, wd + 24, h + 24, 8, '#dfe5e2'); photo('hitachi', .0, 0, S, 1, x0, y0, wd, h); }); put(A`{m|\text{Tonomura 2006 (CC BY)}}`, x0, 1050, 34, { al: 'l', c: K.s, a });
  const p = q('008', 'w7', .7), r = q('008', 'w11', 1.0); for (const y of [153, 193]) { line([[X(240), Y(y - 10)], [X(320), Y(y - 10)], [X(320), Y(y + 11)], [X(240), Y(y + 11)], [X(240), Y(y - 10)]], { c: K.y, w: 6, p }); line([[X(238), Y(y)], [X(8), Y(y)]], { c: K.y, w: 5, p: r, dash: [22, 14] }); line([[X(322), Y(y)], [X(541), Y(y)]], { c: K.y, w: 5, p: r, dash: [22, 14] }); }
  wr(A`في الثقب: مضيء`, 1860, 330, 70, '008', 'w7', { c: K.y }); wr(A`Interference fringes`, 1870, 525, 42, '008', 'w4', { al: 'r', c: K.c }); wr(A`في الخارج: مظلم`, 1860, 440, 70, '008', 'w14', { c: K.w }); wr(A`كيف أثّر`, 1860, 680, 84, '008', 'w18', { c: K.c }); wr(A`في الإلكترون مجال`, 1860, 790, 76, '008', 'w20', { c: K.c }); wr(A`لم يلمسه؟`, 1860, 900, 84, '008', 'w23', { c: K.c });
};

// ---- 009: one answer: a closed loop, and a trace ----
const LP = (x, y, a, b) => u => [x + a * Math.cos(TAU * u + PI / 2) * (1 + .12 * Math.cos(3 * TAU * u)), y - b * Math.sin(TAU * u + PI / 2) * (1 + .10 * Math.sin(2 * TAU * u))];
const answer = () => {
  B.board(); const t = B.T, u = io(linT(w('009', 6), w('009', 12))), tr = pop('009', 'w14', .5); wr(A`جواب واحد`, 960, 190, 140, '009', 'w2', { al: 'c', c: K.y }); [[1400, 0], [520, 1]].forEach(([x, i]) => { const f = LP(x, 620, 350, 270), P = Array.from({ length: 121 }, (_, j) => f(j / 120 * u)); if (i === 0) cat3(view(x - 20, 620, 118, -.42, .16), { aF: PI + u * PI, aB: PI + u * PI, eF: 1, eB: 1 }); else donut(x, 620, 130, { B: 1, run: t * .5 }); if (u > 0) line(P, { c: K.w, w: 8 }); const s = f(0), e = f(u); dot(s[0], s[1], 17, K.s); dot(e[0], e[1], 20, K.w); if (tr > 0) group(s[0], s[1] - 6, tr, () => { ring(0, 0, 44, { c: AR, w: 8 }); arrow(0, 30, 0, -96, { c: K.s, w: 8, h: 30, a: .6 }); arrow(-20, 26, 84, -72, { c: AR, w: 12, h: 40 }); }); });
  wr(A`حلقة مغلقة`, 960, 1030, 104, '009', 'w6', { al: 'c' }); wr(A`وبقي أثر`, 960, 460, 104, '009', 'w14', { al: 'c', c: AR });
};

// ---- 010: the electron of the last lecture ----
const lastTime = () => {
  B.board(); const t = B.T, u = io(linT(w('010', 2), w('010', 9) + .2)), X = 1320, Y = 540, R = 285, f = PI + TAU * u; ring(X, Y, R, { c: K.c, w: 10, glow: 1 }); arc(X, Y, R + 34, PI, PI + TAU * u, { c: K.c, w: 5, a: .6 }); dot(X - R, Y, 16, K.s); electron(X + R * Math.cos(f), Y - R * Math.sin(f), 46, { look: [Math.sin(f), Math.cos(f)] }); put(A`حلقة الزخم`, X, Y + 24, 84, { al: 'c', c: K.c, a: fade('010', .02) }); if (u >= 1) tick(X - R - 100, Y, 80, q('010', 'w9', .5));
  const a = 2.05 * u; clock(500, 560, 250, 1, a, K.w, { a: fade('010', .02) }); const p = q('010', 'w12', .6); if (p > 0) { arrow(500, 560, 500, 560 - 215, { c: K.s, w: 10, h: 36, a: .7 * p }); arc(500, 560, 140, PI / 2, PI / 2 + a, { c: AR, w: 11, p }); } wr(A`عاد الزخم`, X, 1010, 96, '010', 'w7', { al: 'c', c: K.c }); wr(A`وطور سعته تغيّر`, 500, 960, 96, '010', 'w11', { al: 'c' });
};

// ---- 011: the road ----
const VB = () => view(0, 0, 78, .5, .35), OCT = Array.from({ length: 61 }, (_, i) => { const u = i / 60 * 3; return u < 1 ? sph(PI / 2 * u, -.95) : u < 2 ? sph(PI / 2, -.95 + (u - 1) * PI / 2) : sph(PI / 2 * (3 - u), -.95 + PI / 2); });
const ic = [
  () => { cat3(view(-6, 6, 60, -.42, .16), { aF: PI * .85 + .8 * Math.sin(B.T * 1.3), aB: PI, eF: 0, eB: 1 }); },
  () => { const f = B.T * .8; B.ring(0, 0, 78, { c: '#7c8b92', w: 3 }); const V = view(0, 14, 76, .3, .35); ball3(V, [0, 0, 0], 1, {}); arrow3(V, [0, 0, 0], sph(.8, f), 1.02, { foot: 1, c: EC, w: .5 }); arrow3(V, [0, 0, 0], sph(.95, f - .2), 1.02, { foot: 1, c: SC, w: .5 }); },
  () => { clock(-62, 0, 62, 1, -B.T * 1.6, K.w); line(Array.from({ length: 30 }, (_, i) => [22 + 86 * i / 29, 26 * Math.sin(i / 29 * 6.5)]), { c: '#2f7a48', w: 13 }); },
  () => { const V = VB(); ball3(V, [0, 0, 0], 1, {}); patch3(V, [0, 0, 0], OCT, sph(.96, -.95 + PI / 4), { c: AR, a: .8 }); curve3(V, OCT, { col: '#ffffff', w: 5 }); },
  () => { donut(0, 0, 74, { B: 1, run: B.T * .5 }); const P = Array.from({ length: 40 }, (_, i) => { const f = i / 39 * TAU; return [112 * Math.cos(f), 78 * Math.sin(f) * (1 + .06 * Math.cos(3 * f))]; }); line(P, { c: '#1c6d92', w: 6 }); }];
const way = () => { sky('#1b3742', '#2c5a52'); road('011', A`الطريق`, ['w6', 'w10', 'w16', 'w21', 'w27'], ic, [A`حلقة تُدير`, A`على مهل`, A`للطور جزءان`, A`نصف المساحة`, A`ما لم تلمسه`]); };
export const s0 = [{ n: 'drop', from: '001', f: drop }, { n: 'strips', from: '003', f: strips }, { n: 'offended', from: '004', f: offended }, { n: 'nobody', from: '005', f: nobody }, { n: 'small', from: '006', f: small }, { n: 'beam', from: '007', f: beam }, { n: 'real86', from: '008', f: real86 }, { n: 'answer', from: '009', f: answer }, { n: 'lastTime', from: '010', f: lastTime }, { n: 'way', from: '011', f: way }];
