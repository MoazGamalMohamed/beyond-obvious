// cover.js: the cover of the ninth problem session: the row of ions, ten problems
import * as B from 'board'; import { K, A, M, put } from 'board'; import { ions } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  ions({ cam: [-5.6, 2.3, 4.7], look: [1.9, .5, 0], fov: 42, d: .95, h: .9, i: .4, bad: i => i === 4 ? 1 : 0 }); const g = B.g, d = g.createLinearGradient(760, 0, 1920, 0); d.addColorStop(0, 'rgba(6,5,8,0)'); d.addColorStop(.36, 'rgba(6,5,8,.84)'); d.addColorStop(1, 'rgba(6,5,8,.94)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*عشر مسائل`, 1850, 310, 200, { c: K.y }); put(A`محلولة خطوة خطوة`, 1850, 460, 112, { c: K.y }); put(M`\mathrm{ten\ solved\ problems}`, 1850, 590, 82, { al: 'r', c: K.c }); put(A`أيّ شفرة نختار؟`, 1850, 740, 96, { c: K.w }); put(A`ومتى تضرّ؟`, 1850, 890, 96, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} مسائل المحاضرتين {m|24} و{m|25}`, 1850, 1010, 56, { c: K.s }); });
};
