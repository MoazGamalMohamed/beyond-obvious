// cover.js: the guard sounds the alarm at the slip with the turned letter
import * as B from 'board'; import { A } from 'board'; import { I, water, guard, slip, T1 } from './kit.js';
export const poster = () => { water(); guard(330, 660, 1.8, 1); slip(1250, 560, 1.15, { n: 7, q: 1, a: -.05 }); T1(A`رفضتها 3 مجلّات`, 1250, 290, 190, I.red); T1(A`ثمّ نالت نوبل!`, 1250, 930, 220, I.ink); };
