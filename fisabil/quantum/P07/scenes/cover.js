// cover.js: the cover of the seventh problem session: the chest with its key, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { chest } from '../../Q19/scenes/lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  chest({ cam: [-.6, 2.4, 7.6], look: [2.2, -.05, 0], fov: 40, open: i => i === 5 ? 1 : 0, key: [5, .36, 1] }); const g = B.g, d = g.createLinearGradient(760, 0, 1920, 0); d.addColorStop(0, 'rgba(6,5,8,0)'); d.addColorStop(.36, 'rgba(6,5,8,.84)'); d.addColorStop(1, 'rgba(6,5,8,.94)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`بحث لا يفشل أبدًا`, 1850, 750, 104, { c: K.w }); put(A`ومتاهة نضيع فيها`, 1850, 880, 104, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرتين {m|19} و{m|20}`, 1850, 1010, 56, { c: K.s }); });
};
