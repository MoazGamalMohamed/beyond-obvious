// cover.js: the cover of Lecture 2: the Frankfurt laboratory in the dark, and over it the sphere with one state
import * as B from 'board'; import { K, A, M, put, dot } from 'board'; import { shot } from './lab3d.js'; import { over, dim, ball, S2, slerp, THC, PHC, name3, A0, A1 } from './kit.js'; import { spots } from './film.js';
const PI = Math.PI;
export const poster = () => {
  shot({ cam: [5.05, .74, 1.75], look: [1.70, .10, -.10], fov: 34, two: 1, th: 1.05, ring: 1, stop: 1, plate: spots(1.05), ex: 1.5 }); dim(.76); const g = B.g, d = g.createRadialGradient(600, 570, 80, 600, 570, 900); d.addColorStop(0, 'rgba(20,70,95,.55)'); d.addColorStop(1, 'rgba(3,7,11,.55)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  const v = S2(.98, 1.05); ball({ at: [600, 575], R: 400, az: .42, el: .27, disc: .45, dust: 1, bloom: .5, ex: 1.35, arrows: [{ v, tip: 1.6, w: 1.5 }], pts: [[v, K.y, .045, 1.6]], shadow: { v, p: 1 }, arcs: [{ f: u => S2(.98 * u, 1.05, 1.01), c: THC, w: .030 }, { f: u => S2(PI / 2, 1.05 * u, 1.01), c: PHC, w: .030 }] });
  name3(M`|0\rangle`, [0, 0, 1], 110, { c: A0, d: 74, dx: 84, dy: 26 }); name3(M`|1\rangle`, [0, 0, -1], 110, { c: A1, d: 60, dx: 84, dy: -10 });
  over(() => { put(A`*كرة بلوخ`, 1850, 400, 250, { c: K.y }); put(M`\mathrm{Bloch\ sphere}`, 1850, 612, 140, { al: 'r', c: K.c }); put(A`أين تقع حالة الكيوبت؟`, 1850, 812, 112, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|2}`, 1850, 985, 66, { c: K.s }); });
};
