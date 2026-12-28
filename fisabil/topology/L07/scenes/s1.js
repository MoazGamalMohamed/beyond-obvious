// s1.js: lines 101-106, a wall in a loop is walked twice, only the rim remains (Stokes), phase per area
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, rrect } from 'board';
import { wr, pop, fade, page, term, goat, under, clock, deg, pageK, roundR, dk, lower, ruled, RA, cm, cj, ca, curv, FC, KX, KY, NC } from './kit.js';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), D2R = 180 / PI;
// the crystal of the board with the knob at 2.6, a loop round a momentum where the curvature is strong; the references follow the first rule (first hand up)
const DEL = 2.6, X0 = PI - .4, X1 = PI + 1.6, Y0 = PI - 1.4, Y1 = PI + .6, st = (x, y) => { const r = ruled(lower(dk(x, y, DEL)), RA); return [r.a, r.b]; }, ov = (n, m) => { const a = cm(cj(n[0]), m[0]), b = cm(cj(n[1]), m[1]); return [a[0] + b[0], a[1] + b[1]]; };
const seg = (p, q1, n = 60) => { const S = [0]; let a = st(...p); for (let i = 1; i <= n; i++) { const b = st(lerp(p[0], q1[0], i / n), lerp(p[1], q1[1], i / n)); S.push(S[i - 1] - ca(ov(a, b))); a = b; } return S; };         // the phase collected on the way from p to q
const loop = (x0, x1, y0, y1) => { const C = [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]], L = [[0, C[0]]]; let s = 0; for (let i = 0; i < 4; i++) { const S = seg(C[i], C[i + 1]); S.slice(1).forEach((v, k) => L.push([s + v, [lerp(C[i][0], C[i + 1][0], (k + 1) / 60), lerp(C[i][1], C[i + 1][1], (k + 1) / 60)]])); s += S[60]; } return L; };
const XM = (X0 + X1) / 2; let W1, W2, WA; const walks = () => { if (!W1) { W1 = loop(X0, XM, Y0, Y1); W2 = loop(XM, X1, Y0, Y1); WA = loop(X0, X1, Y0, Y1); } return [W1, W2, WA]; };
export const flux = (x0, x1, y0, y1, n = 6) => { let s = 0; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) s += curv(lerp(x0, x1, (i + .5) / n), lerp(y0, y1, (j + .5) / n), DEL); return s * (x1 - x0) * (y1 - y0) / n / n; };
const P = pageK(500, 600, 780), LX = [110, 890], LY = [210, 990], at2 = (x, y) => [lerp(LX[0] + 70, LX[1] - 70, (x - X0) / (X1 - X0)), lerp(LY[1] - 70, LY[0] + 70, (y - Y0) / (Y1 - Y0))], BOX = [...at2(X0, Y1), ...at2(X1, Y0)];
const rectL = (c, W, o = {}) => line([[BOX[0], BOX[3]], [BOX[2], BOX[3]], [BOX[2], BOX[1]], [BOX[0], BOX[1]], [BOX[0], BOX[3]]], { c, w: W, ...o });
const wallX = (BOX[0] + BOX[2]) / 2;

// ---- 101-104: the wall ----
const wall = () => {
  const t = B.T, id = on('104', -.02) ? 4 : on('103', -.02) ? 3 : on('102', -.02) ? 2 : 1, [A1, A2, AA] = walks(), tot = AA[240][0] * D2R; page(0, id === 1 ? A`نريد: مساهمة كلّ قطعة في الطور` : A`نريد: أن نقسم الحلقة`, id === 1 ? { goalAt: ['101', 'w11'] } : {});
  P.back(); alpha(.9, () => P.rim()); const f1 = 1 - fade('102', -.02, .4), CX = 1440;
  if (id === 1) alpha(f1, () => { const p = q('101', 'w4', 1.8), u = Math.min(1, p); rectL(K.w, 9, { p: u }); clock(CX, 520, 230, .95, tot / D2R * u, K.w, { a: fade('101', 'w4') }); arc(CX, 520, 150, PI / 2, PI / 2 + tot / D2R * u, { c: FC, w: 18 }); deg(Math.round(tot * u), CX, 900, 130, { c: FC, a: fade('101', 'w9') }); wr(A`طور الحلقة`, CX, 1020, 96, '101', 'w9', { al: 'c' }); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { const s = pop('101', .62 + .018 * (i + j * 4), .3), a = (BOX[2] - BOX[0]) / 4, b = (BOX[3] - BOX[1]) / 4; if (s > 0) { rrect(BOX[0] + i * a + 6, BOX[1] + j * b + 6, a - 12, b - 12, 10, 'rgba(134,217,143,.16)', { s: FC, w: 3 }); put(A`؟`, BOX[0] + (i + .5) * a, BOX[1] + (j + .5) * b + 30, 96 * Math.min(1, s), { al: 'c', c: FC }); } } });
  if (id > 1) {
    const a2 = fade('102', -.02, .4); rectL(K.w, 9, { a: a2 }); const wl = q('102', 'w9', .8); if (wl > 0) line([[wallX, BOX[3]], [wallX, BOX[1]]], { c: '#c98b3c', w: 26, p: wl }); if (wl > 0) line([[wallX, BOX[3]], [wallX, BOX[1]]], { c: '#8a5a24', w: 4, p: wl, dash: [22, 14] });
    const h = (i, c) => { const k = fade('102', 'w13', .35) * (1 - fade('103', -.02, .4)); if (k > 0) rrect(i ? wallX + 22 : BOX[0] + 14, BOX[1] + 14, wallX - BOX[0] - 36, BOX[3] - BOX[1] - 28, 14, null, { s: c, w: 10, a: k }); }; h(0, FC); h(1, '#7fd4a0'); if (id === 2) { num('1', (BOX[0] + wallX) / 2, 640, 170, { al: 'c', c: FC, p: q('102', 'w13', .4) }); num('2', (BOX[2] + wallX) / 2, 640, 170, { al: 'c', c: FC, p: q('102', 'w14', .4) }); }
    if (id >= 3) { const u1 = linT(w('103', 1), w('103', 4)), u2 = linT(w('103', 4) + .1, w('103', 8) + .1), side = [-34, 34];
      [[A1, u1, 0], [A2, u2, 1]].forEach(([L, u, k]) => { if (u <= 0) return; const n = Math.round(u * 240), Q = L.slice(0, n + 1).map(([, p]) => { const [x, y] = at2(...p), cx = k ? (wallX + BOX[2]) / 2 : (wallX + BOX[0]) / 2, cy = (BOX[1] + BOX[3]) / 2, e = 32; return [x + Math.sign(cx - x) * Math.min(e, Math.abs(cx - x)), y + Math.sign(cy - y) * Math.min(e, Math.abs(cy - y))]; }); line(Q, { c: FC, w: 8 }); const e = Q[Q.length - 1], f = Q[Math.max(0, Q.length - 3)]; if (u < 1) goat(e[0], e[1] - 40, 1.35, e[0] >= f[0] ? 1 : -1, u * 60); });
      const v1 = A1[Math.round(u1 * 240)][0] * D2R, v2 = A2[Math.round(u2 * 240)][0] * D2R, up = A1[120][0] - A1[60][0], arrU = q('103', 'w13', .6), arrD = q('103', 'w15', .6), off = id === 4 ? fade('104', 'w1', .8) : 0, ym = (BOX[1] + BOX[3]) / 2;
      alpha(1 - off, () => { arrow(wallX - 46, ym + 190, wallX - 46, ym - 190, { c: K.y, w: 15, h: 52, p: arrU }); arrow(wallX + 46, ym - 190, wallX + 46, ym + 190, { c: K.r, w: 15, h: 52, p: arrD }); });
      const Y1b = 330; put(M`\Gr{\gamma_1}`, 1180, Y1b, 120, { al: 'c', p: q('103', 'w1', .5) }); deg(Math.round(v1), 1420, Y1b, 120, { c: FC, al: 'c', a: fade('103', 'w1') }); put(M`\Gr{\gamma_2}`, 1180, Y1b + 160, 120, { al: 'c', p: q('103', 'w4', .5) }); deg(Math.round(v2), 1420, Y1b + 160, 120, { c: FC, al: 'c', a: fade('103', 'w4') });
      if (id === 3) { wr(A`على الجدار`, 1850, 680, 84, '103', 'w10', {}); const z = 120, a = fade('103', 'w13'), b = fade('103', 'w15'); arrow(1200, 860, 1200, 740, { c: K.y, w: 12, h: 40, p: arrU }); deg('+' + Math.round(up * D2R), 1400, 840, z, { c: K.y, a }); arrow(1200, 890, 1200, 1010, { c: K.r, w: 12, h: 40, p: arrD }); deg('-' + Math.round(up * D2R), 1400, 1000, z, { c: K.r, a: b }); }
      else { put(M`\Gr{\gamma}\;=\;\Gr{\gamma_1}+\Gr{\gamma_2}`, 1420, 740, 124, { al: 'c', p: q('104', 'w5', 1.4) }); deg(Math.round(tot), 1420, 920, 140, { c: FC, p: q('104', 'w9', .6) }); } }
  }
};

// ---- 105: a thousand walls ----
const stokes = () => {
  const t = B.T, lv = [[at('105') - .5, 2], [w('105', 3), 3], [w('105', 5), 4], [w('105', 6) - .1, 6], [w('105', 6) + .45, 9], [w('105', 7) + .3, 12]], n = lv.filter(l => t >= l[0]).pop()[1], a = (BOX[2] - BOX[0]) / n, b = (BOX[3] - BOX[1]) / n, off = fade('105', 'w20', 1.0); page(0, A`نريد: أن نقسم الحلقة`); P.back(); alpha(.9, () => P.rim());
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const f = curv(lerp(X0, X1, (i + .5) / n), lerp(Y1, Y0, (j + .5) / n), DEL); rrect(BOX[0] + i * a, BOX[1] + j * b, a, b, 0, FC, { a: cl(.06 + .42 * f / 1.6, 0, .75) }); roundR(BOX[0] + i * a, BOX[1] + j * b, BOX[0] + (i + 1) * a, BOX[1] + (j + 1) * b, { c: '#dff7e2', w: Math.max(2, 7 - n * .4), e: Math.max(4, a * .08), h: Math.max(8, 30 - n * 1.9), a: .85 * (1 - off) }); }
  const tl = pop('105', 'w8', .4) * (1 - off); if (tl > 0) { const i = Math.floor(n * .3), j = Math.floor(n * .4); rrect(BOX[0] + i * a - 4, BOX[1] + j * b - 4, a + 8, b + 8, 4, null, { s: K.y, w: 9, a: cl(tl) }); } rectL(K.w, 9); if (off > 0) roundR(BOX[0], BOX[1], BOX[2], BOX[3], { c: K.y, w: 14, e: -16, h: 56, a: off });
  wr(A`بلاطة`, 1850, 360, 124, '105', 'w10', { c: K.y }); wr(A`مربّع صغير من صفحة الزخم`, 1850, 480, 66, '105', 'w10', { c: K.s }); put(M`\Gr{\gamma}\;=\;\sum_{\square}\,\Gr{\gamma_{\square}}`, 1430, 660, 112, { al: 'c', p: q('105', 'w11', 1.6) }); wr(A`لا تبقى إلا الحافة`, 1850, 905, 96, '105', 'w20', { c: K.y }); term(A`مبرهنة ستوكس`, M`\mathrm{Stokes'\ theorem}`, 1850, 1030, 72, '105', 'w25', { id2: '9105', f2: 0 });
};

// ---- 106: phase per area ----
const ratio6 = () => {
  const t = B.T, c = [PI + .35, PI - .3], u = io(linT(w('106', 2), w('106', 10))), s = 1.15 * Math.pow(.13, u), ph = flux(c[0] - s / 2, c[0] + s / 2, c[1] - s / 2, c[1] + s / 2, 10), ar = s * s, ph0 = flux(c[0] - .575, c[0] + .575, c[1] - .575, c[1] + .575, 10), F0 = curv(...c, DEL); page(0, A`نريد: الطور لكلّ وحدة مساحة`); P.back(); alpha(.9, () => P.rim());
  const S = 540 * s / 1.15, X = 500, Y = 600; rrect(X - S / 2, Y - S / 2, S, S, 0, FC, { a: .30 }); rrect(X - S / 2, Y - S / 2, S, S, 0, null, { s: K.w, w: 7 }); if (S > 90) roundR(X - S / 2, Y - S / 2, X + S / 2, Y + S / 2, { c: '#dff7e2', w: 9, e: 24, h: 34 });
  const bars = [[1770, A`الطور`, ph / ph0, FC, 'w4'], [1530, A`المساحة`, ar / 1.3225, K.w, 'w6'], [1290, A`النسبة`, ph / ar / F0 * .62, K.y, 'w8']], y0 = 560, h = 300; bars.forEach(([x, m, v, col, cue]) => { const k = fade('106', cue === 'w8' ? 'w8' : .01); if (k <= 0) return; alpha(k, () => { rrect(x - 62, y0 - h * Math.min(1.1, v), 124, h * Math.min(1.1, v), 4, col, { a: .85 }); line([[x - 95, y0], [x + 95, y0]], { c: K.s, w: 5 }); put(m, x, y0 + 80, 70, { al: 'c', c: col }); }); });
  put(M`\Gr{\mathcal{F}}\;=\;\dfrac{\Gr{\gamma_{\square}}}{\Delta\Cy{k_x}\,\Delta\Pk{k_y}}`, 1470, 800, 100, { al: 'c', p: q('106', 'w13', 1.5) }); term(A`انحناء بيري`, M`\mathrm{Berry\ curvature}`, 1850, 1035, 72, '106', 'w14', { c: FC, id2: '9106', f2: 0 });
};
export const s1a = [{ n: 'wall', from: '101', f: wall }, { n: 'stokes', from: '105', f: stokes }, { n: 'ratio6', from: '106', f: ratio6 }];
