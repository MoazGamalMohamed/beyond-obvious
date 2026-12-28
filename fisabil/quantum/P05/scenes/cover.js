// cover.js: the cover of the fifth problem session: the three closed boxes, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { boxes } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  boxes({ cam: [2.6, 2.0, 7.4], look: [1.5, .55, 0], fov: 40, hot: () => .8, ball: k => [.92, .34, .75][k], res: () => 0x86d98f }); const g = B.g, d = g.createLinearGradient(620, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.45, 'rgba(4,9,18,.72)'); d.addColorStop(1, 'rgba(4,9,18,.90)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`سرّ وخطوة وزاوية`, 1850, 750, 104, { c: K.w }); put(A`في صناديق مغلقة`, 1850, 880, 104, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرات {m|14} إلى {m|16}`, 1850, 1010, 58, { c: K.s }); });
};
