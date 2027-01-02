// cover.js: the staircase that copies itself
import * as B from 'board'; import { A, put } from 'board'; import { I, desk, helix, rosa } from './kit.js';
export const poster = () => { desk(); helix(430, -30, 1120, 260, { ph: .6, d: 62, turn: 640, w: 30 }); put(A`كيف ينسخ`, 1290, 330, 230, { al: 'c', c: I.ink }); put(A`الخيط نفسه؟`, 1290, 610, 230, { al: 'c', c: I.red }); put(A`صفحة واحدة كشفت السرّ`, 1290, 920, 130, { al: 'c', c: I.vio }); };
