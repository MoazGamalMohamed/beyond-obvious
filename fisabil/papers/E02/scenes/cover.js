// cover.js: the picture of the video: a roll of tape lifts one gold layer of atoms from a block of graphite
import * as B from 'board'; import { A, put } from 'board';
import { I, paper, roll, sheet3 } from './kit.js';
export const poster = q => { paper(); for (let i = 0; i < 5; i++) sheet3(560, 985 - 50 * i, 74, 7, 2, { yaw: .16, tilt: .34 }); roll(1540, 330, 1.35, 1330); sheet3(560, 610, 74, 7, 2, { yaw: .16, tilt: .34, c: I.gold, c2: '#b8841a', hi: '#ffe9ae', lift: (a, b) => .035 * a * a * .5 }); put(A`أرقّ مادّة`, 640, 240, 240, { al: 'c', c: I.ink }); put(A`في العالم`, 640, 435, 180, { al: 'c', c: I.gold }); put(A`بشريط`, 1520, 800, 250, { al: 'c', c: I.bad }); put(A`لاصق؟`, 1480, 1010, 250, { al: 'c', c: I.bad }); };
