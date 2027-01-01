// cover.js: the string folds itself, the bird of paper looks on
import * as B from 'board'; import { A } from 'board'; import { I, fold, shape, beads, bird, T1 } from './kit.js';
export const poster = () => { fold(); beads(shape(0, 1, { wig: 0 }), 560, 640, 1.75); bird(1480, 620, 2.3); T1(A`لغز عمره {m|50} عامًا`, 960, 250, 230, I.ink); T1(A`حلّه برنامج!`, 1400, 1010, 170, I.teal); };
