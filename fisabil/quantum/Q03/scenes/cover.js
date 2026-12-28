// cover.js: the cover of Lecture 3: the crystal of Grenoble in the dark, and over it the sphere that turns once about a slanted axis
import * as B from 'board'; import { K, A, M, put } from 'board'; import { hall } from './lab3d.js'; import { over, dim, ball, S2, spin3, name3, proj, ROT, A0, A1, OMC } from './kit.js'; import { WY } from './film.js';
const PI = Math.PI, N = S2(.62, .95), V0 = S2(1.50, 1.75);
export const poster = () => {
  hall({ cam: [-1.05, 1.15, 2.35], look: [.10, -.16, -.05], fov: 34, mag: 1, field: 1, ways: { ...WY, in: .9, f: .95, b: .95, A: .5, B: .8 }, hot: [.6, .5, .6] }); dim(.70); const g = B.g, d = g.createRadialGradient(600, 570, 80, 600, 570, 900); d.addColorStop(0, 'rgba(40,40,110,.55)'); d.addColorStop(1, 'rgba(3,7,11,.60)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  const v = spin3(V0, N, -.35); ball({ at: [590, 575], R: 395, az: .42, el: .27, disc: .35, dust: 1, bloom: .5, ex: 1.35, arrows: [{ v: N.map(c => 1.26 * c), c: ROT, w: 1.5 }, { v: N.map(c => -1.2 * c), c: ROT, w: 1.0 }, { v, tip: 1.6, w: 1.5 }], pts: [[v, K.y, .045, 1.6]], arcs: [{ f: u => spin3(V0, N, 2 * PI * u - .35), c: ROT, w: .034 }] });
  over(() => { put(M`\Pu{360^\circ}`, 965, 250, 150, { al: 'c' }); put(A`*البوّابات`, 1850, 330, 200, { c: K.y }); put(A`*دورانات`, 1850, 545, 200, { c: K.y }); put(M`\mathrm{gates\ are\ rotations}`, 1850, 700, 96, { al: 'r', c: K.c }); put(A`دورة كاملة لا تكفي!`, 1850, 865, 112, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|3}`, 1850, 1005, 62, { c: K.s }); });
};
