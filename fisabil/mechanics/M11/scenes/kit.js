// kit.js: Lecture 11 of analytical mechanics (the nucleus that nobody saw). Colours with a fixed meaning, the logic chain, the paths of the simulation, the circle of the velocity with its two tangents
import * as B from 'board'; import { setChain } from 'kit'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba, clip } from 'board';
export * from 'kit'; import { plotBox as PB, sg } from 'plots'; export { sg }; export { debt, TM, ball, shade } from 'parts'; export const F = SIM.scatter;
export { tip, pivot, over, cap, veil, bl, BLO, BLC, sheetLedger } from '../../M03/scenes/kit.js'; export { spring, pick, sunny, earthF } from '../../M06/scenes/kit.js';
setChain([A`رمية واحدة`, A`بلا تصويب`, A`ذرّتان`, A`الاختبار`, A`نصف القطر`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: velocity cyan, impact parameter and angular momentum green, scattering angle yellow, the length d orange, a force red, potential energy purple, area pink; nucleus red-gold, alpha particle blue-white ----------
export const CR = K.c, CB = K.g, CT = K.y, CD = K.o, CF = K.r, CU = K.p, CA = '#ff9fc6', NU = ['#ffe2c2', '#e0603a', '#6a1f12'], AL = ['#f2fdff', '#5cc8f2', '#15506a'], AU = '#e6bf4a';
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
export const ar = (p, d, l, o) => arrow(p[0], p[1], p[0] + d[0] * l, p[1] + d[1] * l, { w: 11, h: 34, ...o });
export const dash = { c: '#8fb4c9', w: 5, dash: [16, 12] };
// ---------- paths of the program: 31 shots, b from -3 to 3 in steps of .2 (lengths in units of d); s = way along the path, 0 = nearest point ----------
const Q = F.one.paths.map(([x, y]) => { let m = 0, r0 = 1e9; x.forEach((u, i) => { const r = Math.hypot(u, y[i]); if (r < r0) { r0 = r; m = i; } }); const s = [0]; for (let i = 1; i < x.length; i++) s.push(s[i - 1] + Math.hypot(x[i] - x[i - 1], y[i] - y[i - 1])); return { x, y, s: s.map(v => v - s[m]), r0 }; });
export const iB = b => Math.round((b + 3) / .2), path = i => Q[i];
export const onS = (i, s) => { const q = Q[i]; let a = 0, b = q.s.length - 1; if (s <= q.s[0]) return [q.x[0], q.y[0]]; if (s >= q.s[b]) return [q.x[b], q.y[b]]; while (b - a > 1) { const m = (a + b) >> 1; q.s[m] > s ? b = m : a = m; } const u = (s - q.s[a]) / (q.s[b] - q.s[a]); return [lerp(q.x[a], q.x[b], u), lerp(q.y[a], q.y[b], u)]; };
export const trace = (i, s0, s1, f, o) => { if (s1 <= s0) return; const n = Math.max(2, Math.ceil((s1 - s0) * 14)); line(Array.from({ length: n + 1 }, (_, k) => f(onS(i, lerp(s0, s1, k / n)))), o); };
export const onP = (X, Y, s) => p => [X + s * p[0], Y - s * p[1]];
export const nuc = (x, y, r = 24) => bl2(x, y, r, NU), alp = (x, y, r = 15) => bl2(x, y, r, AL);
const bl2 = (x, y, r, c) => { const g = B.g, d = g.createRadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r); d.addColorStop(0, c[0]); d.addColorStop(.55, c[1]); d.addColorStop(1, c[2]); g.save(); g.fillStyle = d; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); g.restore(); };
// ---------- the velocity plane: origin O, far speed = length V (pixels), deflection th (radians, turned upwards): first arrow to the right, circle that both arrows touch ----------
export const tang = (O, V, th) => { const r = V * Math.tan(th / 2); return { r, c: [O[0] + V, O[1] - r], a: [O[0] + V, O[1]], b: [O[0] + V * Math.cos(th), O[1] - V * Math.sin(th)], on: u => { const f = -PI / 2 - u * (PI - th); return [O[0] + V + r * Math.cos(f), O[1] - r - r * Math.sin(f)]; } }; };   // on(0) = first tip, on(1) = last tip, the short way through the near side
export const theta = b => 2 * Math.atan(1 / (2 * b));
// a frame with axes: X, Y = places on the page, curve draws points [x, y]
export const plotBox = (x0, y0, W, H, xr, yr, o) => { const P = PB(x0, y0, W, H, xr, yr); P.frame(o || {}); return { ...P, X: P.x, Y: P.y, curve: (p, u) => clip(x0, y0, W, H, () => line(p.map(([a, b]) => [P.x(a), P.y(b)]), u)) }; };
// numbers spread evenly and always the same (for drawings only)
export const rnds = s => () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
// an open axis on logarithmic scales: o.xt, o.yt = exponents; X(log10), Y(log10)
export const logBox = (x0, y0, W, H, xr, yr, xt, yt, z = 58) => { const P = PB(x0, y0, W, H, xr, yr); P.frame({}); xt.forEach(([e, s]) => { line([[P.x(e), y0 + H], [P.x(e), y0 + H - 18]], { c: '#9fb4bf', w: 3 }); num(s, P.x(e), y0 + H + z, z, { al: 'c', c: K.s }); }); yt.forEach(e => { line([[x0, P.y(e)], [x0 + 18, P.y(e)]], { c: '#9fb4bf', w: 3 }); num('10', x0 - 46, P.y(e) + 18, z, { al: 'r', c: K.s }); num(String(e), x0 - 42, P.y(e) - 10, z * .66, { al: 'l', c: K.s }); }); return { ...P, X: P.x, Y: P.y, curve: (p, u) => clip(x0, y0, W, H, () => line(p.map(([a, b]) => [P.x(a), P.y(b)]), u)) }; };
