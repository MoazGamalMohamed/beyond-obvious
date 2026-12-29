// cover.js: the cover of the tenth problem session: the board of seven on the chip, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { chip } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  chip({ cam: [-5.6, 5.6, 7.0], look: [2.5, 0, .1], fov: 38, on: { 3: 1, 5: .85, 7: .7 } }); const g = B.g, d = g.createLinearGradient(760, 0, 1920, 0); d.addColorStop(0, 'rgba(6,5,8,0)'); d.addColorStop(.36, 'rgba(6,5,8,.84)'); d.addColorStop(1, 'rgba(6,5,8,.94)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`كم ترانزمونًا لنحفظ`, 1812, 740, 92, { c: K.w }); put(A`كيوبتًا يومًا كاملًا؟`, 1812, 890, 92, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرتين {m|26} و{m|27}`, 1850, 1010, 56, { c: K.s }); });
};
