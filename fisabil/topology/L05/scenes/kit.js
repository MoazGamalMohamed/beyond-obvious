// kit.js: Lecture 5's logic chain and the drawings its pages share: valleys of light, atoms, the steady push, energy levels, the momentum ring, the band
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, TAU, PI, rrect, group, rgba } from 'board'; import { ball, clock } from 'parts';
export * from 'kit'; export * from 'space'; export { clock, knob, table, cell, ball, shade, blend, TM, guard, dossier } from 'parts';
setChain([A`صفّ من البندولات`, A`زاوية الخطوة`, A`الزخم حلقة`, A`ممتلئ أو ناقص`, A`متى يتساوى عازلان؟`]);
export const HC = K.w, AC = K.c, EC = K.o, TC = K.g, FC = K.p, NC = K.y;                 // colours: hand, step angle, energy, bridge, push, whole numbers
// a row of valleys: y = level of the middle, h = half depth, a = spacing, valley number 0 at x0; o.tilt = fall per valley
export const vy = (x, x0, y, h, a, tilt = 0) => y + h * Math.cos(TAU * (x - x0) / a) + tilt * (x - x0) / a;
export const valleys = (xa, xb, x0, y, h, a, o = {}) => { const P = [], n = Math.ceil((xb - xa) / 6); for (let i = 0; i <= n; i++) { const x = lerp(xa, xb, i / n); P.push([x, vy(x, x0, y, h, a, o.tilt)]); } if (o.fill) poly([...P, [xb, o.base ?? y + 140], [xa, o.base ?? y + 140]], o.fill, o.fa ?? 1); line(P, { c: o.c || '#ff9a8a', w: o.w ?? 7, p: o.p, a: o.a, glow: o.glow }); };
const eyes = (x, y, r, look = [0, 0], blink = 1) => { const g = B.g, [a, b] = look; for (const k of [-1, 1]) { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x + k * r * .3 + a * r * .12, y - r * .08 + b * r * .1, r * .21, r * .27 * blink, 0, 0, TAU); g.fill(); g.fillStyle = '#16222a'; g.beginPath(); g.arc(x + k * r * .3 + a * r * .22, y - r * .06 + b * r * .18, r * .11, 0, TAU); g.fill(); } };
export const caes = (x, y, r, o = {}) => { const a = o.a ?? 1; if (a <= 0 || r <= 0) return; alpha(a, () => { ball(x, y, r, o.c0 || '#f4fbff', o.c1 || '#7d9bb0'); if (o.look) eyes(x, y, r, o.look, o.blink); }); };          // an atom of caesium
export const copper = (x, y, r, a = 1) => alpha(a, () => ball(x, y, r, '#ffd9b8', '#a95a28'));
export const push = (x, y, l, o = {}) => { if (Math.abs(l) > 6) arrow(x, y, x + l, y, { c: FC, w: o.w ?? 12, h: o.h ?? 40, a: o.a, glow: o.glow, p: o.p }); };           // the steady push F
// one energy level: a bright bar, at (x, y), half width w
export const level = (x, y, w, o = {}) => line([[x - w, y], [x + w, y]], { c: o.c || EC, w: o.w ?? 6, a: o.a, p: o.p, glow: o.glow });
export const atomsOn = (n, f) => { for (let i = 0; i < n; i++) f(i); };
// a pendulum: pivot (x, y), string l, angle a (to the right positive); returns the place of its ball
export const pendulum = (x, y, l, a, r = 30, o = {}) => { const X = x + l * Math.sin(a), Y = y + l * Math.cos(a); line([[x, y], [X, Y]], { c: '#c9d6dc', w: o.w ?? 5 }); dot(x, y, 8, '#e9d3a6'); ball(X, Y, r, o.c0 || '#ffffff', o.c1 || '#3f8fb5'); return [X, Y]; };
export const beamP = (x0, x1, y) => { rrect(x0, y - 26, x1 - x0, 28, 8, '#8a6a4c', { s: '#5f4632', w: 3 }); };
export const spring = (x0, y0, x1, y1, o = {}) => { const n = o.n ?? 9, h = o.h ?? 13, L = Math.hypot(x1 - x0, y1 - y0), ux = (x1 - x0) / L, uy = (y1 - y0) / L, e = Math.min(18, L * .12), P = [[x0, y0], [x0 + ux * e, y0 + uy * e]]; for (let i = 0; i < 2 * n; i++) { const s = e + (L - 2 * e) * (i + .5) / (2 * n), k = i % 2 ? 1 : -1; P.push([x0 + ux * s - uy * h * k, y0 + uy * s + ux * h * k]); } P.push([x1 - ux * e, y1 - uy * e], [x1, y1]); line(P, { c: o.c || TC, w: o.w ?? 4, a: o.a, p: o.p }); };
// a row of wells with smooth walls: centres X, depth d (pixels), half width b; returns the curve
export const wellAt = (x, X, d, b) => X.reduce((s, c) => s + d / Math.cosh((x - c) / b) ** 4, 0);
export const wells = (xa, xb, y, X, d, b, o = {}) => { const n = Math.ceil((xb - xa) / 5), P = []; for (let i = 0; i <= n; i++) { const x = lerp(xa, xb, i / n); P.push([x, y + wellAt(x, X, d, b)]); } if (o.fill !== null) poly([...P, [xb, y + d + 60], [xa, y + d + 60]], o.fill || '#22343d', o.fa ?? .8); line(P, { c: o.c || '#9fb4bf', w: o.w ?? 6, p: o.p }); };
export const cloud = (x, y, rx, ry, a, c = '92,200,234') => { if (a <= 0) return; const g = B.g; g.save(); g.translate(x, y); g.scale(1, ry / rx); const G = g.createRadialGradient(0, 0, 0, 0, 0, rx); G.addColorStop(0, `rgba(${c},${a})`); G.addColorStop(.5, `rgba(${c},${a * .45})`); G.addColorStop(1, `rgba(${c},0)`); g.fillStyle = G; g.beginPath(); g.arc(0, 0, rx, 0, TAU); g.fill(); g.restore(); };
