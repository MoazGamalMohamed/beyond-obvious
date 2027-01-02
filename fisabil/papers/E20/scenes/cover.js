// cover.js: two robots, two cards
import * as B from 'board'; import { A, lab } from 'board'; import { I, felt, copy, bot, card, COL } from './kit.js';
export const poster = () => { felt(); copy(440, 640, 2.0); bot(1480, 640, 2.0, COL[2], { m: -1 }); card(840, 640, 1.15, 1, 1, -.08); card(1090, 640, 1.15, 0, 1, .08); lab(A`هل تثق به؟`, 960, 270, 210, { al: 'c', c: I.gold }); lab(A`أبسط برنامج فاز بالبطولة`, 960, 990, 150, { al: 'c', c: I.lite }); };
