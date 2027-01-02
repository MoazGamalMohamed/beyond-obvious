// cover.js: a human, a machine, and the question
import * as B from 'board'; import { A, lab } from 'board'; import { I, wall, human, mach } from './kit.js';
export const poster = () => { wall('#5a2f5e', '#1a1020'); human(430, 680, 3.5); mach(1470, 640, 1.5); lab(A`؟`, 950, 820, 620, { al: 'c', c: I.amb }); lab(A`إنسان أم آلة؟`, 960, 265, 220, { al: 'c', c: I.lite }); };
