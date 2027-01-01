// cover.js: a star that leans, and the partner nobody sees
import * as B from 'board'; import { A, lab, line } from 'board'; import { I, sky, star, planet, ell, T1 } from './kit.js';
export const poster = () => { sky('#3a2a70'); ell(960, 560, 620, 190, I.line, 7); star(820, 530, 200, 0, { face: 1 }); planet(1500, 650, 110, { sun: -2.9 }); lab(A`النجم يرقص… مع من؟`, 960, 230, 220, { al: 'c', c: I.gold }); T1(A`أوّل كوكب حول شمس أخرى`, 960, 980, 170, I.planet); };
