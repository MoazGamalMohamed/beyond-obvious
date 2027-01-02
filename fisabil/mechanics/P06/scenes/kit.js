// kit.js: problem session 6 (Lectures 14 and 15). Colours with a fixed meaning, the chain of the ten problems, the scale with a limit that every problem uses, numbers of the tests
import * as B from 'board'; import { setChain, wr, page, fade } from 'kit'; import SIM from 'sim'; import { plotBox as PB } from 'plots';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, q, TAU, PI, rrect, group, clip, num } from 'board';
export * from 'kit'; export { sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export { spring } from '../../M06/scenes/kit.js';
export { bl, BLO, BLC, over, cap, f1, veil, linT, w, EN, tip, pivot, pen, mark } from '../../M03/scenes/kit.js';
import { cap, f1, veil, w, linT } from '../../M03/scenes/kit.js'; import { TM } from 'parts'; import { spring } from '../../M06/scenes/kit.js';
setChain([A`الكيس`, A`المنشار`, A`قطرة الدم`, A`الحزمة`, A`النبض`, A`الصورة`, A`الهلام`, A`الطبقة`, A`الجدار`, A`الأذن`]);        // the ten problems; page(n) lights the one we are on
// ---------- colours as in Lectures 14 and 15: lean orange, jitter pink, size of the shake cyan, rhythm yellow, displacement green, stiffness purple, blocked red ----------
export const CT = K.o, CJ = '#ff9fc6', CA = K.c, CW = K.y, CU = K.g, CK = '#b58cff', CR = K.r, H = SIM.hospital;
export const tryIt = (id, nx, x = 300, y = 860, r = 1830) => { TM(x, y, at(id, 'e'), at(nx)); cap(lin(0, .4, B.T - at(id, 'e')), A`أوقفوا الفيديو وحاولوا`, r, 1020, 84, { c: K.y }); };
export const gist = (n, id, a, b, pic, g1 = 0, g2 = 'w9') => { page(n, null); put(A`خلاصة المسألة`, 1800, 260, 76, { c: K.s, p: q(id, 0, .7) }); rrect(1850, 330, 10, 460, 5, K.y, { a: fade(id, 0) }); wr(a, 1790, 470, 104, id, g1, { c: K.y }); if (b) wr(b, 1790, 670, 92, id, g2); alpha(fade(id, 0), () => pic && pic()); };
export const caps = (L, x = 1830, y = 980) => L.forEach(([id, n, m, z = 120, c], i) => { const nx = L[i + 1], out = nx ? f1(nx[0], nx[1], .2) : 0; cap(f1(id, n) * (1 - out), m, x, y, z, c ? { c } : {}); });
export const tab = (a, u) => { const x = cl(u) * (a.length - 1), i = Math.min(a.length - 2, Math.floor(x)); return lerp(a[i], a[i + 1], x - i); };
export const plotBox = (x0, y0, W, H, xr, yr, o) => { const Q = PB(x0, y0, W, H, xr, yr); Q.frame(o || {}); return { ...Q, curve: (p, c, u = 1, wd = 8) => clip(x0, y0, W, H, () => { const n = Math.max(2, Math.ceil(cl(u) * p.length)); if (u > 0) line(p.slice(0, n).map(([a, b]) => [Q.x(a), Q.y(b)]), { c, w: wd }); }) }; };
export const zip = (a, b) => a.map((x, i) => [x, b[i]]), fn = (a, b, n, f) => Array.from({ length: n + 1 }, (_, i) => { const x = lerp(a, b, i / n); return [x, f(x)]; });
export const enl = (id, m, x, y, z = 84) => cap(f1(id, 0), m, x, y, z, { al: 'c', c: K.s });      // the English name, while it is spoken
// the scale of the ratio: a line from 0 to 2 with a mark at the limit 1; v = value now, lab = what lies on both sides. This picture comes back in every problem
export const scale1 = (x, y, W, v, a = 1, o = {}) => { const X = u => x + W * u / (o.max ?? 2), lim = o.lim ?? 1; alpha(a, () => { rrect(x, y - 9, X(lim) - x, 18, 9, o.c0 ?? K.g, { a: .85 }); rrect(X(lim), y - 9, x + W - X(lim), 18, 9, o.c1 ?? K.r, { a: .85 }); line([[X(lim), y - 44], [X(lim), y + 44]], { c: K.w, w: 8 }); put(o.lm ?? M`1`, X(lim), y + 118, 76, { al: 'c' }); if (v !== null && v !== undefined) { const p = X(cl(v, 0, o.max ?? 2)); poly([[p, y - 22], [p - 30, y - 74], [p + 30, y - 74]], K.y); } }); return X; };
// ---------- flat drawings ----------
// a row of balls: n places from x0 with step d, heights h(i), radius, colour
export const row = (x0, y, d, n, h, r = 22, c = CU, o = {}) => { for (let i = 0; i < n - 1; i++) line([[x0 + i * d, y - h(i)], [x0 + (i + 1) * d, y - h(i + 1)]], { c: o.lc ?? '#7b8a92', w: 5 }); for (let i = 0; i < n; i++) dot(x0 + i * d, y - h(i), typeof r === 'function' ? r(i) : r, typeof c === 'function' ? c(i) : c); };
// heavy plates with rubber between them: displacements d(i) in pixels
export const wallB = (x0, y, n, step, d, o = {}) => { const h = o.h ?? 330, W = o.W ?? 46; for (let i = 0; i < n; i++) { const X = x0 + i * step + d(i); if (i < n - 1) { const Y = x0 + (i + 1) * step + d(i + 1); rrect(X + W / 2, y - h * .42, Y - X - W, h * .84, 6, '#4d6a5c'); for (const k of [-.28, 0, .28]) spring([X + W / 2 + 2, y + k * h], [Y - W / 2 - 2, y + k * h], 4, 13, '#9ad0ae', 5); } rrect(X - W / 2, y - h / 2, W, h, 8, o.c?.(i) ?? '#9fb0b9'); } };
// the head of an ultrasound machine seen from the side
export const probeB = (x, y, s, o = {}) => { rrect(x - 70 * s, y - 250 * s, 140 * s, 190 * s, 30 * s, '#dfe6ea'); poly([[x - 70 * s, y - 90 * s], [x + 70 * s, y - 90 * s], [x + 110 * s, y - 20 * s], [x - 110 * s, y - 20 * s]], '#c3ced4'); rrect(x - 112 * s, y - 24 * s, 224 * s, 26 * s, 8 * s, o.c ?? '#3b88b5'); line([[x, y - 250 * s], [x, y - 330 * s]], { c: '#56646c', w: 20 * s }); };
