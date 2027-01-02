// cover.js: the Earth from below with the hole
import * as B from 'board'; import { A } from 'board'; import { I, ice, south, T1, man } from './kit.js';
export const poster = () => { ice(960, 0); south(1360, 560, 430, 1); T1(A`ثقب فوق الأرض`, 480, 330, 165, I.red); T1(A`يغلقه العالم`, 480, 620, 180, I.ink); T1(A`معًا!`, 480, 860, 210, I.oz); };
