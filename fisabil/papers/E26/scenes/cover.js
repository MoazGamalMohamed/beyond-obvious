// cover.js: Henry, the sea horse and an empty place on the shelf
import * as B from 'board'; import { A, lab, rrect } from 'board'; import { I, room, shelf, sea, henry, glow } from './kit.js';
export const poster = () => { room(); shelf(1180, 330, 620, 470, 2, 9, i => (i < 17 ? 1 : 0)); glow(620, 600, 300, 300, I.gold, .35); henry(620, 620, 2.9); sea(230, 590, 1.2, { pen: 1 }); lab(A`كلّ يوم عنده`, 960, 245, 190, { al: 'c', c: I.lite }); lab(A`أوّل يوم!`, 960, 1030, 220, { al: 'c', c: I.gold }); };
