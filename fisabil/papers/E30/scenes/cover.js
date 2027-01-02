// cover.js: the stained code that still works
import * as B from 'board'; import { A, lab } from 'board'; import { I, night, qr } from './kit.js';
export const poster = () => { night(); qr(520, 560, 800, 1); lab(A`ملطّخ`, 1430, 360, 210, { al: 'c', c: I.bad }); lab(A`وما زال`, 1430, 620, 210, { al: 'c', c: I.lite }); lab(A`يعمل!`, 1430, 890, 250, { al: 'c', c: I.gold }); };
