// kit.js: problem session 9. The spinning top that is pushed, the arrow of the state on a quarter circle, a bar of iron, magnets seen from above, the building of rooms, a bar with a wall, and the small pictures of the seven problems
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, line, dot, ring, arc, arrow, num, rrect, cl, lerp, alpha, poly, group, TAU, PI } from 'board'; import { use, INK } from 'session';
import { top3, view, win, twoHalves } from '../../engine/magnets.js'; import { wires } from '../../engine/bar.js';
export * from 'kit'; export * from 'plots'; export * from 'session'; export * from '../../engine/magnets.js'; export { lane, body, wires, run, way, stream, dial } from '../../engine/bar.js';
export const F_ = K.o, SIDE = K.y, JC = K.r, LC = '#1fd1a7', GAPC = K.p, UP = K.y, LOW = K.c;              // force, what goes to the side, exchange J, coupling lambda, coupling of the two faces, upper and lower side of the bar
// the top at the time s of its simulation (seconds); the lean is drawn four times larger; returns [view, tip, force 0..1]
export const topAt = (s, x = 560, y = 860, k = 300) => { const T = SIM.top, f = Math.min(T.length - 1.001, Math.max(0, s / .36 * (T.length - 1))), i = Math.floor(f), g = j => lerp(T[i][j], T[i + 1][j], f - i), n = [g(1) / 50 * 4, g(2) / 50 * 4], V = view(x, y, k, .75, .5, .02), u = [n[0], n[1], Math.sqrt(Math.max(.1, 1 - n[0] ** 2 - n[1] ** 2))], tip = top3(V, u, -B.T * 9, { H: 1.5 }); return { V, tip, F: g(3) / .1, y: g(2) }; };
// quarter circle of the arrow of the state: from the pole to the equator; th = its angle
export const quarter = (x, y, R, th, o = {}) => { line([[x, y], [x, y - R - 50]], { c: K.s, w: 5, dash: [16, 12] }); line([[x, y], [x + R + 60, y]], { c: K.s, w: 5, dash: [16, 12] }); arc(x, y, R, 0, PI / 2, { c: '#6f8995', w: 6 }); arrow(x, y, x + R * Math.sin(th), y - R * Math.cos(th), { c: K.c, w: 16, h: 50 }); if (th > .1) arc(x, y, 130, PI / 2 - th, PI / 2, { c: K.y, w: 9 }); if (o.lab !== 0 && th > .25) put(M`\theta`, x + 190 * Math.sin(th / 2), y - 190 * Math.cos(th / 2) + 20, 84, { al: 'c', c: K.y }); };
// a bar of iron; the current bends by the angle d (drawn larger)
export const iron = (x, y, W, H, d, o = {}) => { rrect(x, y, W, H, 14, '#59646d', { s: '#c3ccd2', w: 5 }); for (let i = 0; i < 3; i++) { const Y = y + H * (.42 + .2 * i), u = W * .84; arrow(x + W * .08, Y, x + W * .08 + u * Math.cos(d), Y - u * Math.sin(d), { c: K.c, w: 13, h: 42 }); } if (o.imp) for (let i = 0; i < o.imp; i++) { const p = (i * .618) % 1, q = (i * .7549 + .3) % 1; dot(x + 40 + (W - 80) * p, y + 34 + (H - 68) * q, 15, K.o); } };
// bar with a wall: X, Y, W, H; hot colours of wires
export const walled = (X, Y, W, H, o = {}) => { wires(X, Y, W, H, { z: 60, hot: o.hot, L: 80 }); twoHalves(X, Y, W, H, { rough: .8 }); };
use({
  titles: [A`جلسة المسائل التاسعة`, A`الخذروف`, A`إزاحة لها حدّ`, A`قضيب الحديد`, A`أيّ تناظر بقي؟`, A`كم طابقًا؟`, A`أبرد بكثير`, A`قاعدة الاثنين`, A`ثلاث عادات`],
  icons: [
    () => { poly([[0, 86], [-86, -8], [86, -8]], '#c65a3e'); rrect(-86, -34, 172, 28, 10, '#3f8fb0'); line([[0, -34], [0, -90]], { c: '#8a5a2a', w: 13 }); arrow(-140, -78, -26, -78, { c: '#c4470f', w: 12, h: 34 }); },
    () => { line(Array.from({ length: 40 }, (_, i) => [-130 + 6.6 * i, 74 - 130 * i / Math.hypot(i, 9)]), { c: '#1f7fa3', w: 13 }); line([[-130, -66], [140, -66]], { c: '#c4470f', w: 7, dash: [16, 12] }); },
    () => { rrect(-140, -44, 280, 96, 10, '#8d9aa5', { s: INK, w: 5 }); arrow(-116, 26, 116, -18, { c: '#c4470f', w: 14, h: 40 }); },
    () => { dot(-66, 0, 26, '#7b4bc0'); dot(66, 0, 26, '#7b4bc0'); arrow(-66, 66, -66, -76, { c: '#1f7fa3', w: 14, h: 40 }); arrow(66, -66, 66, 76, { c: '#c4470f', w: 14, h: 40 }); },
    () => { [72, 24, -24, -72].forEach((y, i) => { poly([[-100, y + 16], [-60, y - 10], [100, y - 10], [60, y + 16]], i % 2 ? '#d987ae' : '#d8c79c'); }); line([[-60, 80], [-60, -76]], { c: INK, w: 7 }); line([[60, 80], [60, -76]], { c: INK, w: 7 }); },
    () => { rrect(-22, -92, 44, 142, 22, '#ffffff', { s: INK, w: 6 }); dot(0, 58, 36, '#1f7fa3'); rrect(-9, 6, 18, 46, 6, '#1f7fa3'); for (let i = 0; i < 4; i++) line([[34, -66 + 28 * i], [60, -66 + 28 * i]], { c: INK, w: 6 }); },
    () => { rrect(-140, -62, 140, 124, 4, '#d9b75a'); rrect(0, -62, 140, 124, 4, '#5f8fb5'); line([[0, -76], [0, 76]], { c: INK, w: 10 }); num('2', 0, 34, 116, { al: 'c', c: INK }); }],
});
