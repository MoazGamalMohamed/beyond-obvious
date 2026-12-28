// cover.js: the cover of the fourth problem session: the row of ions, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { trap } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  trap({ cam: [2.9, 1.3, 4.9], look: [1.35, .12, 0], fov: 38, v: i => [1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1][i] }); const g = B.g, d = g.createLinearGradient(620, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.45, 'rgba(4,9,18,.72)'); d.addColorStop(1, 'rgba(4,9,18,.90)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`بوّابات وحالات وسرعة`, 1850, 750, 100, { c: K.w }); put(A`في حاسوب كمّيّ بعيد`, 1850, 875, 100, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرات {m|11} إلى {m|13}`, 1850, 1010, 58, { c: K.s }); });
};
