// cover.js: the cover of Lecture 6: two ions in the trap under the laser pulse
import * as B from 'board'; import { K, A, M, put } from 'board'; import { trap } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  trap({ cam: [.62, 1.95, 1.30], look: [.30, 0, .08], fov: 33, v: [0, 0], light: 1, pulse: .9, beam: 1 }); const g = B.g, d = g.createLinearGradient(640, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.5, 'rgba(4,9,18,.66)'); d.addColorStop(1, 'rgba(4,9,18,.84)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*نصنع التشابك`, 1850, 420, 220, { c: K.y }); put(M`\mathrm{making\ entanglement}`, 1850, 590, 90, { al: 'r', c: K.c }); put(A`نبضة واحدة تربط أيونين`, 1850, 770, 116, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|6}`, 1850, 1005, 62, { c: K.s }); });
};
