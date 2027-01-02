// kit.js: Lecture 1 of analytical mechanics (the action). Colours with a fixed meaning, the logic chain, and the drawings that several pages share:
// the hand and the ball, the plane of paths (time to the right, height upwards), the bars of the two energies, the meter that adds them up.
import * as B from 'board'; import { setChain, wr } from 'kit'; import { ball as sphere } from 'parts';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, clip, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade, blend, hand } from 'parts';
setChain([A`الفعل`, A`المقارنة`, A`البرهان`, A`المعنى`, A`الاختبار`]);              // the five steps; page(n) lights the step we are on
// ---------- colours ----------
export const CT = K.o, CU = K.p, CS = K.y, CE = K.g;                                     // kinetic energy, potential energy, action, variation
export const R1 = '#ff9fc6', R2 = K.c, NE = '#cfe9ff', BL = '#ff7a5c';                    // road 1 (climbs first), road 2 (level first), neutron, ball
// ---------- the ball of the lecture: 0.24 kg, thrown up and caught after tau = 1 s; g = 10 m/s^2 ----------
export const MB = .24, G0 = 10, yTrue = t => 5 * t * (1 - t), vTrue = t => 5 * (1 - 2 * t), tri = h => t => 2 * h * Math.min(t, 1 - t);
export const T0 = t => .5 * MB * vTrue(t) ** 2, U0 = t => MB * G0 * yTrue(t), S0 = t => { const n = 200; let s = 0; for (let i = 0; i < n; i++) { const u = (i + .5) / n * t; s += (T0(u) - U0(u)) * t / n; } return s; };
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);
export const bl = (x, y, r = 30, a = 1) => { if (a > 0) alpha(a, () => { sphere(x, y, r, '#ffd0b8', '#c8401f'); ring(x, y, r, { c: '#7d2412', w: Math.max(1.5, r * .06), a: .7 }); }); };
// an open hand seen from the side, palm up; the ball rests at (x, y)
export const palm = (x, y, s = 1, o = {}) => group(x, y, s, () => {
  const g = B.g, f = o.flip ? -1 : 1; g.save(); g.scale(f, 1); const sk = g.createLinearGradient(0, 0, 0, 120); sk.addColorStop(0, '#f0c49a'); sk.addColorStop(1, '#b57c50'); g.lineJoin = 'round';
  g.fillStyle = '#2f6f93'; g.beginPath(); g.moveTo(-470, 92); g.lineTo(-205, 30); g.lineTo(-186, 128); g.lineTo(-470, 210); g.fill(); g.fillStyle = '#3f8ab3'; g.beginPath(); g.moveTo(-232, 30); g.lineTo(-190, 20); g.lineTo(-170, 124); g.lineTo(-212, 138); g.fill();
  g.fillStyle = sk; g.strokeStyle = '#7b4a2a'; g.lineWidth = 4; g.beginPath(); g.moveTo(-182, 30); g.bezierCurveTo(-140, 18, -110, 22, -86, 32); g.bezierCurveTo(-40, 50, 20, 52, 62, 38); g.bezierCurveTo(98, 24, 122, 2, 136, -26); g.bezierCurveTo(142, -42, 164, -40, 166, -20); g.bezierCurveTo(166, 14, 142, 54, 108, 82); g.bezierCurveTo(70, 112, 0, 124, -60, 122); g.bezierCurveTo(-110, 122, -150, 118, -168, 118); g.closePath(); g.fill(); g.stroke();
  g.strokeStyle = 'rgba(123,74,42,.55)'; g.lineWidth = 3; for (const [a, b, c, d] of [[60, 62, 128, 8], [46, 82, 118, 34], [20, 100, 84, 74]]) { g.beginPath(); g.moveTo(a, b); g.quadraticCurveTo((a + c) / 2 + 14, (b + d) / 2 + 12, c, d); g.stroke(); }
  if (o.back !== 1) { g.fillStyle = '#f3cba3'; g.strokeStyle = '#7b4a2a'; g.lineWidth = 4; g.beginPath(); g.moveTo(-128, 62); g.bezierCurveTo(-112, 20, -84, -8, -58, -26); g.bezierCurveTo(-42, -36, -26, -22, -36, -6); g.bezierCurveTo(-52, 18, -62, 40, -66, 66); g.bezierCurveTo(-78, 86, -116, 86, -128, 62); g.fill(); g.stroke(); }
  g.restore();
});
// ---------- the plane of paths: y = 0 lies at the height y0 of the picture, time runs from 0 to o.tm (1 s) ----------
export const plane2 = (x0, y0, W, H, ym, o = {}) => {
  const tm = o.tm ?? 1, X = t => x0 + W * t / tm, Y = v => y0 - H * v / ym, c = '#9fb4bf', z = o.z ?? 54;
  const frame = (p = 1) => { if (p <= 0) return; arrow(x0 - 10, y0, x0 + W + 74, y0, { c, w: 4, h: 22, p }); arrow(x0, y0 + 10, x0, y0 - H - 74, { c, w: 4, h: 22, p }); alpha(ss(.6, 1, p), () => { put(M`t`, x0 + W + 92, y0 + 18, z * 1.15, { c: K.s }); put(M`y`, x0 - 4, y0 - H - 92, z * 1.15, { al: 'c', c: K.s }); (o.xt || []).forEach(([v, m]) => { line([[X(v), y0 - 9], [X(v), y0 + 9]], { c, w: 4 }); put(m, X(v), y0 + z * 1.12, z, { al: 'c', c: K.s }); }); (o.yt || []).forEach(([v, m]) => { line([[x0 - 9, Y(v)], [x0 + 9, Y(v)]], { c, w: 4 }); put(m, x0 - 22, Y(v) + z * .32, z, { al: 'r', c: K.s }); }); }); };
  const pts = (f, a = 0, b = tm, n = 90) => Array.from({ length: n + 1 }, (_, i) => { const t = lerp(a, b, i / n); return [X(t), Y(f(t))]; });
  return { X, Y, frame, pts, curve: (f, q = {}) => line(pts(f, q.t0 ?? 0, q.t1 ?? tm, q.n ?? 90), { c: K.w, w: 7, ...q }) };
};
// T and U as two columns, L = T - U as the third one: upwards (green) where it adds, downwards (red) where it takes away. k = pixels per joule
export const cols = (x, y, T, U, k, o = {}) => { const W = o.w ?? 84, d = o.d ?? 128, a = o.a ?? 1; if (a <= 0) return; alpha(a, () => { const bar = (X, v, c) => { const h = Math.abs(v) * k; if (h > 1) rrect(X - W / 2, v > 0 ? y - h : y, W, h, 7, rgba(c, .88)); }; bar(x, T, CT); bar(x + d, U, CU); if (o.L !== 0) bar(x + 2 * d, (T - U) * (o.L ?? 1), T > U ? K.g : K.r); line([[x - W * .8, y], [x + (o.L === 0 ? 1 : 2) * d + W * .8, y]], { c: '#9fb4bf', w: 4 }); const z = o.z ?? 64; if (o.lab !== 0) { put(M`T`, x, y + z * 1.0, z, { al: 'c', c: CT }); put(M`U`, x + d, y + z * 1.0, z, { al: 'c', c: CU }); if (o.L !== 0) put(M`T-U`, x + 2 * d, T > U ? y + z * 1.0 : y - z * .42, z * .92, { al: 'c', c: T > U ? K.g : K.r }); } }); };
// a meter with digits, like the one in a taxi
export const meter = (x, y, s, v, o = {}) => { const a = o.a ?? 1; if (a > 0) alpha(a, () => group(x, y, s, () => { rrect(-250, -96, 500, 196, 26, '#1b2a32', { s: o.hot ? K.y : '#8ea3ae', w: 7 }); rrect(-216, -66, 432, 132, 12, '#080d10', { s: '#33454f', w: 4 }); num((v < 0 ? '-' : '') + Math.abs(v).toFixed(o.n ?? 2), 196, 42, 128, { al: 'r', c: o.c || K.y }); if (o.name) put(o.name, 0, -122, 66, { al: 'c', c: K.s }); if (o.unit) put(o.unit, 0, 172, 66, { al: 'c', c: K.s }); })); };
// an arrow on a dial (an amplitude): mathematical angle; L = length of the arrow in parts of the radius
export const dial = (x, y, r, L, ang, c, o = {}) => { const a = o.a ?? 1; if (a <= 0) return; alpha(a, () => { const g = B.g, G = g.createRadialGradient(x - r * .3, y - r * .35, r * .1, x, y, r); G.addColorStop(0, '#24485a'); G.addColorStop(1, '#122730'); g.fillStyle = G; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); ring(x, y, r, { c: o.rim || '#9fc6d5', w: Math.max(3, r * .04) }); for (let i = 0; i < 8; i++) { const k = i / 8 * TAU; line([[x + r * .9 * Math.cos(k), y + r * .9 * Math.sin(k)], [x + r * .97 * Math.cos(k), y + r * .97 * Math.sin(k)]], { c: '#9fc6d5', w: r * .025, a: .8 }); } const X = x + r * .84 * L * Math.cos(ang), Y = y - r * .84 * L * Math.sin(ang); arrow(x, y, X, Y, { c, w: Math.max(5, r * .085), h: Math.min(r * .32, r * .5 * L) }); dot(x, y, r * .06, c); }); };
// one arrow after the other: chain of [length, angle, colour]; returns the end
export const chain = (x, y, V, o = {}) => { for (const [l, a, c] of V) { const X = x + l * Math.cos(a), Y = y - l * Math.sin(a); if (l > 2) arrow(x, y, X, Y, { c, w: o.w ?? 10, h: Math.min(o.h ?? 32, l * .6), a: o.a ?? 1 }); x = X; y = Y; } return [x, y]; };
export const boxed = (x, y, W, H, c = '#9fb4bf', a = 1, fill = 'rgba(10,22,29,.72)') => { if (a > 0) alpha(a, () => rrect(x, y, W, H, 20, fill, { s: c, w: 4 })); };
