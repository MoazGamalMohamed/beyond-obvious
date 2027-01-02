// cover.js: two black holes on the cloth of space
import * as B from 'board'; import { A, lab } from 'board'; import { I, space, pair } from './kit.js';
export const poster = () => { space(); pair(.35, 1.1, { amp: 30, cy: 640, a: .95, H: 340 }); lab(A`مرّت في جسمك!`, 960, 260, 210, { al: 'c', c: I.gold }); lab(A`صوت ثقبين أسودين`, 960, 1000, 175, { al: 'c', c: I.lite }); };
