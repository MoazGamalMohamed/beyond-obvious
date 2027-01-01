// cover.js: the picture of the video: the thin line of clay between the dinosaur and nothing, the stone above
import * as B from 'board'; import { A, put, rrect } from 'board';
import { I, paper, rex, stone } from './kit.js';
export const poster = q => { paper(); rrect(0, 640, 1920, 440, 0, '#cfc19a'); rrect(0, 560, 1920, 84, 0, I.clay, { s: I.ink, w: 8 }); rex(1490, 850, 1.22); stone(1180, 300, 1.75, { fire: 1 }); put(A`سنتيمتر`, 480, 310, 235, { al: 'c', c: I.clay }); put(A`واحد!`, 480, 520, 210, { al: 'c', c: I.ink }); put(A`قتل الديناصورات؟`, 560, 890, 168, { al: 'c', c: I.bad }); };
