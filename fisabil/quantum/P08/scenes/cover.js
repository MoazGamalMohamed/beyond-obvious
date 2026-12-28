// cover.js: the cover of the eighth problem session: the chip with five qubits, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { chip5 } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  chip5({ cam: [-1.6, 3.2, 6.6], look: [2.3, -.05, .1], fov: 40, g: () => 1, p: i => i === 1 || i === 2 ? .9 : .1, link: i => i === 1 ? 1 : 0 }); const g = B.g, d = g.createLinearGradient(760, 0, 1920, 0); d.addColorStop(0, 'rgba(6,5,8,0)'); d.addColorStop(.36, 'rgba(6,5,8,.84)'); d.addColorStop(1, 'rgba(6,5,8,.94)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`نصمّم كيوبتًا`, 1850, 740, 88, { c: K.w }); put(A`ونصلح أخطاءه`, 1850, 890, 88, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرات {m|21} و{m|22} و{m|23}`, 1850, 1010, 52, { c: K.s }); });
};
