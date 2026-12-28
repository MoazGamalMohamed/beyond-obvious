// cover.js: the cover of the first problem session: the refrigerator, a chip at the bottom, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { fridge } from './fridge3d.js'; import { over } from './kit.js';
export const poster = () => {
  fridge({ cam: [2.55, -1.75, 6.9], look: [1.62, -2.72, 0], fov: 41, q: 1.5 }); const g = B.g, d = g.createLinearGradient(640, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,14,0)'); d.addColorStop(.42, 'rgba(4,9,14,.72)'); d.addColorStop(1, 'rgba(4,9,14,.90)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`لماذا نبرّد الكيوبت`, 1850, 750, 100, { c: K.w }); put(A`إلى {m|0.015\ \mathrm K}؟`, 1850, 875, 100, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرات {m|1} إلى {m|4}`, 1850, 1010, 58, { c: K.s }); });
};
