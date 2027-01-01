// cover.js: two buttons, one word
import * as B from 'board'; import { A, lab } from 'board'; import { I, stage, button } from './kit.js';
export const poster = () => { stage(); lab(A`كلمة واحدة`, 960, 270, 250, { al: 'c', c: I.gold }); button(1400, 590, 700, 360, A`ينجو {m|200}`, I.one, { z: 180 }); button(520, 590, 700, 360, A`يموت {m|400}`, I.two, { z: 180 }); lab(A`ستغيّر قراركم!`, 960, 970, 190, { al: 'c', c: I.lite }); };
