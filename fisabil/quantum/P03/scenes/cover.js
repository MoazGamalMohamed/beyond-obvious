// cover.js: the cover of the third problem session: two cities, a fibre, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { land2 } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  land2({ cam: [-14.6, 3.4, 9.0], look: [-3.4, .4, -.6], fov: 40, st: 2, ph: i => [i / 14, .9] }); const g = B.g, d = g.createLinearGradient(620, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,14,0)'); d.addColorStop(.42, 'rgba(4,9,14,.70)'); d.addColorStop(1, 'rgba(4,9,14,.90)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`كيوبت ومفتاح وحساب`, 1850, 750, 100, { c: K.w }); put(A`بين مدينتين`, 1850, 875, 100, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرات {m|8} إلى {m|10}`, 1850, 1010, 58, { c: K.s }); });
};
