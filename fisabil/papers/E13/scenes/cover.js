// cover.js: one cell that says you are here
import * as B from 'board'; import { A, lab } from 'board'; import { I, dark, floor, rat, spot, pin, cell } from './kit.js';
export const poster = () => { dark(); floor(1300, 575, 980, 570); spot(1000, 720, 230, I.amb, .9); rat(1130, 660, 1.5, 2.6); pin(980, 720, 1.9); cell(380, 590, 1.5, .8); lab(A`خليّة تقول: أنت هنا!`, 960, 222, 195, { al: 'c', c: I.amb }); lab(A`خريطة في الدماغ`, 700, 1000, 140, { al: 'c', c: I.lite }); };
