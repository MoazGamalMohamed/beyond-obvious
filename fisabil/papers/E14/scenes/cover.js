// cover.js: the bicycle is faster than the light
import * as B from 'board'; import { A, lab } from 'board'; import { I, track, bike, light } from './kit.js';
export const poster = () => { track(); bike(470, 690, 1.5, 1); light(1430, 780, 1.9, { tail: 220 }); lab(A`درّاجة تسبق الضوء!`, 960, 250, 240, { al: 'c', c: I.lite }); lab(A`{m|17} مترًا في الثانية`, 1220, 1035, 150, { al: 'c', c: I.gold }); };
