// cover.js: the robot and the word it has to understand
import * as B from 'board'; import { A } from 'board'; import { I, room, robot, wc, thr, T1, WD } from './kit.js';
export const poster = () => { room(); thr([1480, 420], [560, 480], .6, I.cor, .8); robot(1480, 660, 1.75); wc(WD[3], 480, 430, 1.35, { W: 330, c: I.ind, still: 1 }); wc(A`الكوب`, 480, 700, 1.35, { W: 330, still: 1 }); T1(A`كيف تفهمك الآلة؟`, 960, 235, 190, I.cor); T1(A`غرفة الكلمات`, 800, 1010, 160, I.ink); };
