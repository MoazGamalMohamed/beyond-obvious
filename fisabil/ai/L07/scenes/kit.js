// kit.js: Lecture 7's logic chain, its colours (measured = blue, the line and what it predicts = gold, parameters = orange, error = red) and the drawings its pages share: Hubble's plot, springs, a galaxy, a telescope
import * as B from 'board'; import { setChain, wr, pop, fade } from 'kit'; import { K, M, A, q, on, put, line, arrow, dot, ring, rrect, poly, alpha, group, lerp, cl, num, clip } from 'board'; import SIM from 'sim';
export * from 'kit'; export { SIM };
export { BAD, OK, PAPER, INK, w, X, code, plot } from '../../L05/scenes/kit.js';
export { person, say } from '../../L01/scenes/kit.js';
export { mat, curve, fogland } from '../../L04/scenes/kit.js';
import { plot } from '../../L05/scenes/kit.js';
setChain([A`ثلاثة عناصر`, A`اختيار الخسارة`, A`الحلّ`, A`بيانات هابل`, A`هل نثق بالخطّ؟`, A`الخطأ النظاميّ`]);
export const DA = K.c, LI = K.y, KN = K.o, ER = K.r;
export const HUB = SIM.hub.map(h => [h[1], h[2]]), BEST = [SIM.w, SIM.b], VM = 373.125, RM = .911375;
// Hubble's plot: distance in 10^6 parsecs, velocity in km/s; o.n = how many points are there, o.lab = names of the axes
export const GX = [[0, M`0`], [.5, M`0.5`], [1, M`1`], [1.5, M`1.5`], [2, M`2`]], GY = [[0, M`0`], [500, M`500`], [1000, M`1000`]];
export const hub = (x, y, W, H, o = {}) => { const F = plot(x, y, W, H, [-.08, 2.2, -400, 1300], { gx: o.bare ? [] : GX, gy: o.bare ? [] : GY, z: o.z ?? 48, p: o.p ?? 1 }); if (o.lab !== 0 && !o.bare) { put(A`البعد {m|\Cy{r}} (مليون فرسخ فلكيّ)`, x + W / 2, y + H + 128, 54, { al: 'c', c: K.s, p: o.p ?? 1 }); put(A`السرعة {m|\Cy{v}} (كم في الثانية)`, x, y - 26, 54, { al: 'l', c: K.s, p: o.p ?? 1 }); }
  const n = o.n ?? 24; HUB.forEach(([a, b], i) => { const k = cl(n - i); if (k > 0) dot(F.X(a), F.Y(b), (o.r ?? 13) * k, o.c || DA, { a: o.a ?? 1 }); }); return F; };
export const fitline = (F, w, b, o = {}) => clip(F.x, F.y, F.W, F.H, () => line([[F.X(F.r[0]), F.Y(w * F.r[0] + b)], [F.X(F.r[1]), F.Y(w * F.r[1] + b)]], { c: LI, w: 9, ...o }));
export const spring = (x, y0, y1, o = {}) => { const n = 9, d = y1 - y0, s = o.s ?? 13; if (Math.abs(d) < 4) return; line([[x, y0], ...Array.from({ length: n * 2 }, (_, i) => [x + (i % 2 ? s : -s), y0 + d * (.1 + .8 * (i + .5) / (n * 2))]), [x, y1]], { c: o.c || ER, w: o.w ?? 5, a: o.a ?? 1 }); };
export const errs = (F, P, w, b, p = 1, o = {}) => P.forEach(([x, y]) => p > 0 && line([[F.X(x), F.Y(y)], [F.X(x), lerp(F.Y(y), F.Y(w * x + b), cl(p))]], { c: ER, w: 5, ...o }));
export const panel = (x, y, W, H, c = K.d, w = 4) => rrect(x - W / 2, y - H / 2, W, H, 26, '#122730', { s: c, w });
// a spiral galaxy seen at an angle; z = turn, c = colour of its light
export const galaxy = (x, y, s, z, c, a = 1) => { if (a <= 0) return; alpha(a, () => { const g = B.g; g.save(); g.translate(x, y); g.rotate(z); g.scale(s, s * .5); const G = g.createRadialGradient(0, 0, 2, 0, 0, 100); G.addColorStop(0, B.rgba('#ffffff', .95)); G.addColorStop(.18, B.rgba(c, .75)); G.addColorStop(1, B.rgba(c, 0)); g.fillStyle = G; g.beginPath(); g.arc(0, 0, 100, 0, 7); g.fill(); for (const h of [0, Math.PI]) { g.strokeStyle = B.rgba(c, .75); g.lineWidth = 11; g.lineCap = 'round'; g.beginPath(); for (let i = 0; i <= 40; i++) { const t = i / 40 * 4.2, r = 16 + 18 * t; g[i ? 'lineTo' : 'moveTo'](r * Math.cos(t + h), r * Math.sin(t + h)); } g.stroke(); } g.restore(); }); };
export const stars = (n, seed, y1 = 900) => { const r = B.rng(seed); for (let i = 0; i < n; i++) dot(r() * 1920, 90 + r() * (y1 - 90), .8 + 2 * r(), '#dfe9ee', { a: .3 + .5 * r() }); };
// the dome on the mountain
export const dome = (x, y, s) => group(x, y, s, () => { poly([[-900, 330], [-420, 90], [-170, 40], [170, 40], [460, 110], [980, 330]], '#1d3a44'); rrect(-150, -60, 300, 110, 6, '#5f7480'); const g = B.g; g.fillStyle = '#aebcc2'; g.beginPath(); g.arc(0, -60, 165, Math.PI, 0); g.fill(); g.save(); g.translate(0, -60); g.rotate(-.5); g.fillStyle = '#101c23'; g.fillRect(-24, -166, 48, 150); g.fillStyle = '#7d8f98'; g.fillRect(-13, -205, 26, 170); g.restore(); rrect(-165, -66, 330, 16, 4, '#7d8f98'); });
