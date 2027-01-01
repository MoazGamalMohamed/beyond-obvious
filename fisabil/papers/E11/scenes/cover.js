// cover.js: two patients, one number
import * as B from 'board'; import { A, M, put } from 'board'; import { I, ward, woman, ills, tag } from './kit.js';
export const poster = () => { ward(); woman(1480, 690, 1.5, 's'); woman(440, 690, 1.5, 'h'); ills(1480, 340, 5, 1); ills(440, 340, 4, 1); tag(M`97`, 1480, 860, I.pc, 150, 260); tag(M`97`, 440, 860, I.pc, 150, 260); put(A`الرقم نفسه… والمرض ليس نفسه!`, 960, 210, 170, { al: 'c', c: I.ink }); put(A`كيف أخطأ الحاسوب؟`, 960, 620, 120, { al: 'c', c: I.bad }); };
