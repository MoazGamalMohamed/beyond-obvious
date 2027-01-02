// kit.js: Lecture 2 of analytical mechanics (the fastest ramp). Colours with a fixed meaning, the logic chain, the plane of the ramps (x to the side, y downwards), small drawings that several pages share
import * as B from 'board'; import { setChain, wr } from 'kit'; import { ball as sphere } from 'parts'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export { SIM };
setChain([A`الزمن`, A`المعادلة`, A`أسرع منحدر`, A`الاختبار`, A`الأصغر؟`]);        // the five steps; page(n) lights the step we are on
// ---------- colours ----------
export const CD = K.c, CM = '#ff9fc6', CS = K.y, CE = K.g, CT = K.o, CU = K.p;             // depth y, slope y', the sum (time, action), variation, kinetic and potential energy
export const CL = '#ffd24a', CC = '#ff9fc6', CY = '#7fdcf5', SL = SIM.slide, RA = SL.ramps, TH1 = SL.theta1, RW = SL.r;      // the three ramps of the race: line, arc, cycloid
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), EN = { al: 'r', c: K.c };
export const bl = (x, y, r = 26, a = 1, c = ['#ffd0b8', '#c8401f', '#7d2412']) => { if (a > 0) alpha(a, () => { sphere(x, y, r, c[0], c[1]); ring(x, y, r, { c: c[2], w: Math.max(1.5, r * .06), a: .7 }); }); };
export const BLY = ['#fff3c4', '#d99a12', '#7a5506'], BLP = ['#ffe3ee', '#d8557f', '#7c2242'], BLC = ['#e2faff', '#2f9fc4', '#13495c'];
// ---------- the plane of a ramp: (x0, y0) = start, s = pixels per metre ----------
export const ramp = (x0, y0, s, o = {}) => {
  const X = x => x0 + s * x, Y = y => y0 + s * y, c = '#9fb4bf', z = o.z ?? 54, A1 = o.A ?? SL.A, B1 = o.B ?? SL.B;
  const frame = (p = 1) => { if (p <= 0) return; arrow(x0 - 10, y0, X(A1) + 110, y0, { c, w: 4, h: 22, p }); arrow(x0, y0 - 10, x0, Y(o.ym ?? B1) + 70, { c, w: 4, h: 22, p }); alpha(ss(.6, 1, p), () => { put(M`x`, X(A1) + 124, y0 + 18, z * 1.15, { c: K.s }); put(M`\Cy{y}`, x0 - 24, Y(o.ym ?? B1) + 70, z * 1.15, { al: 'r' }); }); };
  const ends = (a = 1) => alpha(a, () => { dot(X(0), Y(0), o.r ?? 17, K.g); dot(X(A1), Y(B1), o.r ?? 17, K.r); });
  const curve = (P, q = {}) => line(P.map(([a, b]) => [X(a), Y(b)]), { c: K.w, w: 8, ...q });
  return { X, Y, frame, ends, curve, s };
};
export const cyc = (th, r = RW) => [r * (th - Math.sin(th)), r * (1 - Math.cos(th))], cycP = (a, b, r = RW, n = 80) => Array.from({ length: n + 1 }, (_, i) => cyc(lerp(a, b, i / n), r));
export const SH = { line: RA.line.shape, circle: RA.circle.shape, cycloid: RA.cycloid.shape, deep: RA.deep.shape }, TS = { line: RA.line.T, circle: RA.circle.T, cycloid: RA.cycloid.T };
// place of a ball t seconds after the start (from the simulation of the race)
export const pos = (R, t, dt = SL.dt) => { const P = R.pos, k = cl(t / dt, 0, P.length - 1), i = Math.min(P.length - 2, Math.floor(k)), f = k - i; if (t >= R.T) return R.end || [SL.A, SL.B]; return [lerp(P[i][0], P[i + 1][0], f), lerp(P[i][1], P[i + 1][1], f)]; };
export const wob = (k, ph = 0) => { const P = []; for (let i = 0; i <= 60; i++) { const u = i / 60; P.push([SL.A * u, Math.max(.0, SL.B * Math.pow(u, .55 + .3 * Math.sin(k * 2.1 + ph)) + .17 * Math.sin(PI * u) * Math.sin(3 * u * 2 + k * 1.7 + ph))]); } return P; };
// the rolling wheel: under the line y = 0, turned by th; its mark draws the cycloid
export const wheel = (f, th, o = {}) => { const a = o.a ?? 1, r = o.r ?? RW; if (a <= 0) return; alpha(a, () => { const cx = f.X(r * th), cy = f.Y(r), R = r * f.s, g = B.g, G = g.createRadialGradient(cx - R * .3, cy - R * .3, R * .1, cx, cy, R); G.addColorStop(0, 'rgba(70,120,140,.5)'); G.addColorStop(1, 'rgba(24,52,64,.55)'); g.fillStyle = G; g.beginPath(); g.arc(cx, cy, R, 0, TAU); g.fill(); ring(cx, cy, R, { c: '#cfe3ea', w: Math.max(5, R * .035) }); for (let i = 0; i < 6; i++) { const q = -th + i * TAU / 6; line([[cx, cy], [cx + R * Math.sin(q), cy - R * Math.cos(q)]], { c: '#6f8894', w: 3 }); } dot(cx, cy, 9, '#cfe3ea'); const [x, y] = cyc(th, r); line([[cx, cy], [f.X(x), f.Y(y)]], { c: K.y, w: 7 }); dot(f.X(x), f.Y(y), 15, K.y); }); };
// words over a film picture
export const over = f => { const g = B.g; g.save(); g.shadowColor = 'rgba(2,6,10,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
export const cap = (a, m, x, y, z, o = {}) => { if (a > 0) over(() => put(m, x, y, z, { ...o, p: 1, a })); };
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
export const veil = (a, y0 = 640) => { if (a <= 0) return; const g = B.g, d = g.createLinearGradient(0, y0, 0, 1080); d.addColorStop(0, 'rgba(4,8,12,0)'); d.addColorStop(.6, `rgba(4,8,12,${.62 * a})`); d.addColorStop(1, `rgba(4,8,12,${.88 * a})`); g.fillStyle = d; g.fillRect(0, y0, 1920, 1080 - y0); };
export const dim = a => { if (a > 0) { B.g.fillStyle = `rgba(4,9,13,${a})`; B.g.fillRect(0, 0, 1920, 1080); } };
// time on a chain of straight pieces, from rest at depth 0 (exact on every piece); P = [[x, y] ...] in metres
export const timeOf = (P, g = SL.g) => { let t = 0; for (let i = 1; i < P.length; i++) { const a = Math.sqrt(Math.max(0, 2 * g * P[i - 1][1])), b = Math.sqrt(Math.max(0, 2 * g * P[i][1])), l = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); t += 2 * l / Math.max(1e-6, a + b); } return t; };
