// cover.js: the cover of the second problem session: the closed box, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { boxSet } from './box3d.js'; import { over } from './kit.js';
export const poster = () => {
  boxSet({ cam: [.35, 1.25, 4.5], look: [.80, .75, 0], fov: 36, press: .8, u: .02, d: [0, 0] }); const g = B.g, d = g.createLinearGradient(700, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,14,0)'); d.addColorStop(.42, 'rgba(4,9,14,.74)'); d.addColorStop(1, 'rgba(4,9,14,.92)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`كيف نكشف التشابك`, 1850, 750, 100, { c: K.w }); put(A`في جهاز مغلق؟`, 1850, 875, 100, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرات {m|5} إلى {m|7}`, 1850, 1010, 58, { c: K.s }); });
};
