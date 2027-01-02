// cover.js: two patients, one number
import * as B from 'board'; import { A, M, put } from 'board'; import { I, ward, woman, ills, tag } from './kit.js';
export const poster = () => { ward(); woman(1480, 730, 1.35, 's'); woman(440, 730, 1.35, 'h'); ills(1480, 352, 5, 1); ills(440, 352, 4, 1); tag(M`97`, 1480, 860, I.pc, 150, 260); tag(M`97`, 440, 860, I.pc, 150, 260); put(A`الرقم نفسه… والمرض ليس نفسه!`, 960, 232, 165, { al: 'c', c: I.ink }); put(A`كيف أخطأ الحاسوب؟`, 960, 660, 104, { al: 'c', c: I.bad }); };
