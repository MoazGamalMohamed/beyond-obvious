// kit.js: Lecture 8 of analytical mechanics (a charge in a magnetic field, canonical momentum). Colours with a fixed meaning, the logic chain, arrows of the vector potential, numbers of the simulations
import * as B from 'board'; import { setChain } from 'kit'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export const F = SIM.magnet;
export { tip, pivot, over, cap, veil, bl, BLO, BLC, sheetLedger } from '../../M03/scenes/kit.js'; export { spring, pick, sunny, earthF } from '../../M06/scenes/kit.js'; import { pick } from '../../M06/scenes/kit.js'; import { bl, BLC } from '../../M03/scenes/kit.js';
setChain([A`لاغرانجيّ الشحنة`, A`الزخم الباقي`, A`نختار ونقيس`, A`زخم مخزون`, A`درع الأرض`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: m v cyan, the vector potential and e A pink, the magnetic field and its flux green, canonical momentum white, L and the action yellow, T orange, U purple, a force red ----------
export const CT = K.o, CU = K.p, CP = K.c, CA = '#ff9fc6', CB = K.g, CQ = K.w, CL = K.y, CF = K.r, CE = ['#e2faff', '#2f9fc4', '#13495c'], CPOS = ['#ffe0d8', '#d9492f', '#6d1f12'];
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), EN = { al: 'r', c: K.c };
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
export const ar = (p, d, l, o) => arrow(p[0], p[1], p[0] + d[0] * l, p[1] + d[1] * l, { w: 11, h: 34, ...o });
// a field that points out of the page: points in small circles
export const outF = (x0, y0, nx, ny, dx, dy = dx, a = 1, r = 15) => alpha(a, () => { for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { ring(x0 + i * dx, y0 + j * dy, r, { c: '#4f9a68', w: 4 }); dot(x0 + i * dx, y0 + j * dy, r * .34, '#4f9a68'); } });
// arrows of the vector potential on a grid: f(x, y) gives the arrow in pixels (y upwards) at the place (x, y) measured from the middle
export const vecs = (cx, cy, nx, ny, d, f, o = {}) => alpha(o.a ?? 1, () => { for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { const x = (i - (nx - 1) / 2) * d, y = (j - (ny - 1) / 2) * d, v = f(x, y), l = Math.hypot(...v); if (l > 7) arrow(cx + x - v[0] / 2, cy - y + v[1] / 2, cx + x + v[0] / 2, cy - y - v[1] / 2, { c: o.c || CA, w: o.w ?? 7, h: Math.min(o.h ?? 24, l * .5) }); else dot(cx + x, cy - y, 4, o.c || CA); } });
// a small wheel with paddles, turned by the angle a
export const wheel = (x, y, r, a, c = '#ffe3a8') => { for (let i = 0; i < 6; i++) { const b = a + i * TAU / 6; line([[x, y], [x + r * Math.cos(b), y - r * Math.sin(b)]], { c, w: r * .11 }); line([[x + r * .78 * Math.cos(b - .14), y - r * .78 * Math.sin(b - .14)], [x + r * 1.02 * Math.cos(b), y - r * 1.02 * Math.sin(b)]], { c, w: r * .2 }); } ring(x, y, r * .55, { c, w: r * .07 }); dot(x, y, r * .16, '#6a4a1c'); };
// the electron on its circle at the time s (radius 1, centre (0, 1.4), one turn in 2 pi): x, y and the two parts of the momentum along x
export const orbit = s => { const a = s; return [Math.cos(a), 1.4 + Math.sin(a), -Math.sin(a), Math.cos(a)]; };
// the wave on the grid: picture number k (0..1 of the run) for the flux 0 or 1/2, drawn into the box x, y, W, H
const WV = F.wave, CAN = {}; const pal = v => v < .5 ? [8 + 40 * v, 20 + 150 * v, 34 + 260 * v] : [28 + 430 * (v - .5), 95 + 300 * (v - .5), 164 + 170 * (v - .5)];
export const waveP = (key, k, x, y, W, H) => { const L = WV[key], i = Math.round(cl(k) * (L.length - 1)), id = key + i; if (!CAN[id]) { const c = document.createElement('canvas'); c.width = WV.w; c.height = WV.h; const g = c.getContext('2d'), I = g.createImageData(WV.w, WV.h), S = atob(L[i]); for (let n = 0; n < S.length; n++) { const q = pal(S.charCodeAt(n) / 255); I.data[4 * n] = q[0]; I.data[4 * n + 1] = q[1]; I.data[4 * n + 2] = q[2]; I.data[4 * n + 3] = 255; } g.putImageData(I, 0, 0); CAN[id] = c; } const g = B.g; g.save(); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(CAN[id], x, y, W, H); g.restore(); };
// a closed road: points of a bean-shaped loop around (x, y)
export const bean = (x, y, r, n = 160) => Array.from({ length: n + 1 }, (_, i) => { const a = i * TAU / n; return [x + r * (1 + .22 * Math.cos(2 * a) + .1 * Math.sin(3 * a)) * Math.cos(a), y - r * (.86 + .1 * Math.cos(3 * a)) * Math.sin(a)]; });
// the long way back of the light shown as dial: a small clock with one hand
export const clock = (x, y, r, a, c) => { dot(x, y, r, '#14303d'); ring(x, y, r, { c, w: 6 }); for (let i = 0; i < 12; i++) { const b = i * TAU / 12; line([[x + r * .84 * Math.cos(b), y + r * .84 * Math.sin(b)], [x + r * .94 * Math.cos(b), y + r * .94 * Math.sin(b)]], { c: K.s, w: 4 }); } arrow(x, y, x + r * .78 * Math.cos(a), y - r * .78 * Math.sin(a), { c, w: r * .1, h: r * .32 }); dot(x, y, r * .09, c); };
