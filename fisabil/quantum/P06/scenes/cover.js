// cover.js: the cover of the sixth problem session: the small lock and its message, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { desk } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  desk({ cam: [3.4, 2.2, 8.6], look: [2.75, 1.25, 0], fov: 45, open: 0 }); const g = B.g, d = g.createLinearGradient(760, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.36, 'rgba(4,9,18,.82)'); d.addColorStop(1, 'rgba(4,9,18,.92)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`من حلقة البواقي`, 1850, 750, 104, { c: K.w }); put(A`إلى رسالة مقفلة`, 1850, 880, 104, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرتين {m|17} و{m|18}`, 1850, 1010, 56, { c: K.s }); });
};
