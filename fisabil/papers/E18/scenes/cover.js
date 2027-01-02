// cover.js: the gorilla on the stage, in the round light
import * as B from 'board'; import { A, lab } from 'board'; import { I, game, gorilla, stage, lamp, MID } from './kit.js';
export const poster = () => { game(MID, { move: 2, cur: 0 }); B.g.fillStyle = 'rgba(12,7,18,.18)'; B.g.fillRect(0, 0, 1920, 1080); gorilla(960, 1010, 1.25, 1, { th: 1 }); lab(A`عُدّوا التمريرات`, 960, 265, 180, { al: 'c', c: I.lite }); lab(A`هل سترونها؟`, 960, 1005, 180, { al: 'c', c: I.gold }); };
