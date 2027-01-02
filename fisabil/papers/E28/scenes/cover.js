// cover.js: the dish with the mould
import * as B from 'board'; import { A, lab, arrow } from 'board'; import { I, lab0, dish, glow } from './kit.js';
export const poster = () => { lab0(); glow(1300, 640, 480, 480, I.gold, .35); dish(1300, 640, 400, 1, 1); lab(A`لا ترمه!`, 430, 480, 230, { al: 'c', c: I.bad }); lab(A`أنقذ الملايين`, 480, 800, 170, { al: 'c', c: I.gold }); arrow(690, 560, 960, 540, { c: I.lite, w: 18, h: 54 }); };
