// kit.js: problem session 2. Moments seen from above and in space, the triangles that count the coverings, and the small pictures of the seven problems
import * as B from 'board'; import { K, M, A, put, line, dot, ring, arrow, num, rrect, lin, cl, ss, lerp, alpha, group, poly, TAU, PI } from 'board'; import { use, INK } from 'session'; import { tint, sheet3, plate3, view, crs, dt } from 'space';
export * from 'kit'; export * from 'arrows'; export * from 'plots'; export * from 'space'; export * from 'session';
// one shape of moments: down in the middle; n = turns of the projection, end = tilt far away (0 up, PI/2 in the plane), R = radius of the change
export const SH = [[1, 0], [2, 0], [-1, 0], [1, PI / 2]];
export const mom = (x, y, [n, end], R = 1.2, tw = 0) => { const r = Math.hypot(x, y), b = PI + (end - PI) * Math.min(1, r / R), f = n * Math.atan2(y, x) + tw; return [Math.sin(b) * Math.cos(f), Math.sin(b) * Math.sin(f), Math.cos(b)]; };
export const DARK = z => z < -.35 ? '#c0392b' : z > .6 ? '#6d8b99' : '#1f7fa3';
// from above: arrows as long as the projection in the plane, a dot where a moment stands upright; S = width, N arrows a side, o.rot = 3 x 3 matrix that turns all moments
export const mul = (R, v) => R ? [0, 1, 2].map(i => R[i][0] * v[0] + R[i][1] * v[1] + R[i][2] * v[2]) : v;
export const flat = (X, Y, S, sh, o = {}) => { const N = o.N ?? 11, d = S / N, L = 1.24; if (o.bg !== 0) rrect(X - S / 2 - 8, Y - S / 2 - 8, S + 16, S + 16, 12, o.bg || '#122730', { s: o.hot ? K.y : K.d, w: o.hot ? 7 : 3 });
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = (i - (N - 1) / 2) / ((N - 1) / 2) * L, y = ((N - 1) / 2 - j) / ((N - 1) / 2) * L, m = mul(o.rot, mom(x, y, sh, 1.2, o.tw)), px = X + (i - (N - 1) / 2) * d, py = Y + (j - (N - 1) / 2) * d, l = Math.hypot(m[0], m[1]), c = o.dark ? DARK(m[2]) : tint(m[2]); if (l > .3) { const e = d * .46 * l; arrow(px - m[0] / l * e, py + m[1] / l * e, px + m[0] / l * e, py - m[1] / l * e, { c, w: Math.max(3, d * .13), h: d * .42 }); } else dot(px, py, d * .17, c); } };
export const sheetOf = (V, sh, o = {}) => { const n = o.n ?? 9, d = 2.6 / (n - 1); plate3(V, 1.62, 1.62, -.02, { h: .1, a: o.a ?? 1 }); sheet3(V, n, n, d, (x, y) => mom(x, y, sh, 1.2, o.tw ?? 0), o.L ?? .52, { z: .02, foot: 1, a: o.a ?? 1 }); };
// ---- the count: area of every small triangle on the ball, row after row ----
const area = (a, b, c) => 2 * Math.atan2(dt(a, crs(b, c)), 1 + dt(a, b) + dt(b, c) + dt(c, a));
export const COUNT = SH.map(sh => { const N = 40, P = Array.from({ length: N + 1 }, (_, j) => Array.from({ length: N + 1 }, (_, i) => mom(-1.24 + 2.48 * i / N, 1.24 - 2.48 * j / N, sh))), S = [0]; for (let j = 0; j < N; j++) { let s = 0; for (let i = 0; i < N; i++) { const a = P[j][i], b = P[j][i + 1], c = P[j + 1][i + 1], d = P[j + 1][i]; s += area(d, c, b) + area(d, b, a); } S.push(S[j] + s / (4 * PI)); } return S; });
export const turn = (a, b, c) => { const X = Math.cos(a), x = Math.sin(a), Y = Math.cos(b), y = Math.sin(b), Z = Math.cos(c), z = Math.sin(c); return [[Z * Y, Z * y * x - z * X, Z * y * X + z * x], [z * Y, z * y * x + Z * X, z * y * X - Z * x], [-y, Y * x, Y * X]]; };
export const pend = (x, y, l, a, o = {}) => { const X = x + l * Math.sin(a), Y = y - l * Math.cos(a); line([[x, y], [X, Y]], { c: o.c || K.s, w: o.w ?? 8 }); dot(x, y, 10, '#8a6a4c'); dot(X, Y, o.r ?? 24, o.b || K.o); };        // angle from the upright position
const W = (f, a, b, n) => Array.from({ length: n + 1 }, (_, i) => f(lerp(a, b, i / n)));
use({
  titles: [A`جلسة المسائل الثانية`, A`كم مرّة تغطّي الكرة؟`, A`حجم السكيرميون`, A`مجال ناشئ وزاوية`, A`اللولب بندول`, A`مصفوفة ومتّجه`, A`دورتان لنيوترون`, A`نقطة تصير نقطتين`, A`ثلاث عادات`],
  icons: [
    () => flat(0, 0, 196, SH[0], { N: 7, bg: 0, dark: 1 }),
    () => { line([[-140, 86], [140, 86]], { c: '#8a979c', w: 5 }); line([[-140, 86], [-140, -90]], { c: '#8a979c', w: 5 }); line(W(u => [lerp(-124, 134, u), 56 - 470 * (u - .5) ** 2], 0, 1, 40), { c: '#1f7fa3', w: 9 }); dot(5, 56, 14, '#c0392b'); },
    () => { ring(-70, 40, 40, { c: '#1f7fa3', w: 9 }); dot(-70, 40, 13, '#c0392b'); arrow(-22, 40, 122, 40, { c: '#b07a10', w: 11, h: 34 }); arrow(-70, -8, -64, -96, { c: '#1d6b45', w: 11, h: 34 }); },
    () => { for (let i = 0; i < 7; i++) { const a = i / 6 * TAU, x = -132 + i * 44; arrow(x - 30 * Math.sin(a), -28 + 30 * Math.cos(a), x + 30 * Math.sin(a), -28 - 30 * Math.cos(a), { c: DARK(Math.cos(a)), w: 8, h: 24 }); } line([[0, 34], [44, 82]], { c: INK, w: 6 }); dot(0, 34, 7, INK); dot(44, 82, 16, '#c0392b'); line([[-50, 34], [50, 34]], { c: '#8a6a4c', w: 8 }); },
    () => { for (const s of [-1, 1]) line([[s * 108, -84], [s * 134, -84], [s * 134, 84], [s * 108, 84]], { c: INK, w: 9 }); [['5', -62, -14], ['3', 62, -14], ['3', -62, 76]].forEach(([v, x, y]) => num(v, x, y, 88, { al: 'c', c: '#1f5f80' })); line([[22, 46], [44, 46]], { c: '#c0392b', w: 8 }); num('3', 74, 76, 88, { al: 'c', c: '#c0392b' }); },
    () => { rrect(-92, -92, 184, 44, 8, '#c9543c'); rrect(-92, 50, 184, 44, 8, '#3f74b0'); for (let i = -2; i <= 2; i++) line([[i * 36, -40], [i * 36, 42]], { c: '#7b4bc0', w: 4, dash: [9, 8] }); for (const [x, a] of [[-140, PI / 2], [0, -PI / 4], [140, PI / 2]]) { dot(x, 0, 20, '#6d7f88'); arrow(x - 38 * Math.cos(a), 38 * Math.sin(a), x + 38 * Math.cos(a), -38 * Math.sin(a), { c: '#1f7fa3', w: 8, h: 24 }); } },
    () => { dot(-96, 0, 26, '#c0392b'); arrow(-50, 0, 24, 0, { c: '#8a6a4c', w: 9, h: 30 }); for (const s of [-1, 1]) { dot(92, s * 46, 18, '#c0392b'); ring(92, s * 46, 36, { c: '#1f7fa3', w: 7 }); } }],
});
export const KETS = [M`|{\uparrow}\rangle`, M`|{\downarrow}\rangle`];                                    // the two names that the Bloch ball of Lecture 4 writes at its poles
