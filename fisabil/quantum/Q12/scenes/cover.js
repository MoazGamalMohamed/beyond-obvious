// cover.js: the cover of Lecture 12: six atoms on the surface of light
import * as B from 'board'; import { K, A, M, put } from 'board'; import { lattice } from './lab3d.js'; import { over } from './kit.js'; import { photo } from './film.js';
export const poster = () => {
  lattice({ b: .32, atoms: photo(2), cloud: () => .35, cam: [-3.2, 1.5, 5.0], look: [1.7, .1, 0], fov: 38 }); const g = B.g, d = g.createLinearGradient(560, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.5, 'rgba(4,9,18,.72)'); d.addColorStop(1, 'rgba(4,9,18,.90)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*الكلّ معلوم`, 1840, 290, 190, { c: K.y }); put(A`*والجزء عشوائيّ`, 1850, 555, 190, { c: K.y }); put(M`\mathrm{density\ matrix}`, 1840, 710, 100, { al: 'r', c: K.c }); put(A`كيف يختفي التراكب؟`, 1812, 870, 88, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|12}`, 1850, 1020, 62, { c: K.s }); });
};
