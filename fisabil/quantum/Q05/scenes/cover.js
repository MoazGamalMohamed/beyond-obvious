// cover.js: the cover of Lecture 5: Geneva at night with the two fibres, and the table of the four amplitudes
import * as B from 'board'; import { K, A, M, put, alpha } from 'board'; import { map } from './lab3d.js'; import { over, tab, PAIR } from './kit.js';
export const poster = () => {
  map({ cam: [-3.6, 13.6, 12.6], look: [2.6, 0, .3], fov: 38, cl: .8, fib: 1, fk: 1.0, fw: .085, ph: [.62, .55], pz: 1.35, pin: 1.3 }); const g = B.g, d = g.createLinearGradient(640, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.5, 'rgba(4,9,18,.66)'); d.addColorStop(1, 'rgba(4,9,18,.84)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*كيوبتان`, 1850, 330, 230, { c: K.y }); put(A`*وأربع سعات`, 1850, 560, 190, { c: K.y }); put(M`\mathrm{two\ qubits,\ four\ amplitudes}`, 1850, 705, 78, { al: 'r', c: K.c }); put(A`وحده لا يتداخل، ومعًا يتداخلان!`, 1850, 865, 96, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|5}`, 1850, 1005, 62, { c: K.s }); });
};
