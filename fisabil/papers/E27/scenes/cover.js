// cover.js: the balance with hot and cold tea
import * as B from 'board'; import { A, lab } from 'board'; import { I, dark, balance, cup } from './kit.js';
export const poster = () => { dark(); balance(960, 330, .95, .15, () => cup(0, -100, 1.1, 0), () => cup(0, -100, 1.1, 1)); lab(A`الشاي الساخن`, 960, 240, 190, { al: 'c', c: I.gold }); lab(A`أثقل!`, 1500, 1030, 230, { al: 'c', c: I.lite }); };
