import { init as I0, begin, jpg, fill, sm, W, H, ctx } from 'core'; import { S, E, at, DUR } from './clock.js'; import * as a from './s0.js'; import * as b from './s1.js'; import * as d from './s2.js'; import * as p from './s4.js'; import * as c from './s5.js'; import * as m from './s6.js';
export const dur = DUR; const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
// [start, picture, fade in from dark (0 = hard cut)]
const SH = [[0, a.hook, 0], [gap(1, 2), a.hours, 0], [gap(2, 3), a.thread, .25], [S(90) - .35, a.paper, .25], [gap(90, 101, .9), b.resist, .2], [gap(101, 102), b.cool, 0], [gap(102, 103), b.predict, .25], [S(201) - .25, b.distill, .2], [gap(201, 202), b.seven, .25], [gap(202, 203), b.ohm, .2], [gap(203, 204), b.vessel, .25], [gap(204, 205), d.descend, .2], [gap(207, 301), p.notebook, .25], [gap(301, 302), p.check, .2], [gap(302, 303), p.points, .25], [gap(304, 305, .7), p.vanish, 0], [gap(305, 401), c.doubt, .25], [gap(401, 402), c.idea, .25], [gap(402, 403), c.copper, 0], [gap(403, 404), c.watch, .15], [gap(404, 405), c.name, 0], [gap(405, 406), c.pairs, .25], [gap(406, 501), m.sleep, .25], [gap(501, 502), m.inside, 0], [gap(502, 503), m.keep, 0], [gap(503, 504), m.slices, .25], [gap(504, 601), m.nothing, .25], [gap(601, 602), m.next, .25]];
export const cover = () => { begin(); a.cover(); return jpg(.93); };
export const shots = SH.map(s => [s[0], s[1].name]);
export const ready = async () => { await Promise.all(['700 40px Cairo', '800 40px Cairo', '900 40px Cairo', '600 40px Cairo'].flatMap(f => [document.fonts.load(f, 'قياس'), document.fonts.load(f, 'abc 123')]).concat(document.fonts.load('500 40px Caveat', 'Kwik'))); };
export const init = s => I0(s);
export function frame(t, q = .93) {
  begin(); let k = 0; while (k + 1 < SH.length && t >= SH[k + 1][0]) k++; const [t0, f, fi] = SH[k]; fill('#050a12'); ctx().save(); f(t); ctx().restore(); begin(); const nx = SH[k + 1], A = fi ? 1 - sm(t, t0, t0 + fi) : 0, B = nx && nx[2] ? sm(t, nx[0] - nx[2], nx[0]) : 0, D = Math.max(A, B, sm(t, DUR - .8, DUR)); if (D > 0) { ctx().globalAlpha = D; fill('#04080e'); } return q ? jpg(q) : null;
}
