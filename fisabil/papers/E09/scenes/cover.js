// cover.js: four keys, one cell goes back
import * as B from 'board'; import { A, put } from 'board'; import { I, kitchen, cell, key } from './kit.js';
export const poster = () => { kitchen(); cell(430, 560, 1.7, 'skin'); cell(1490, 560, 2.1, 'start', { face: 1 }); for (let i = 0; i < 4; i++) key(960, 380 + 110 * i, 1.1, 0, I.gold); put(A`خليّة تعود إلى البداية!`, 960, 265, 180, { al: 'c', c: I.ink }); put(A`بوصفة من {m|4} أشياء`, 960, 942, 165, { al: 'c', c: I.bad }); };
