// cover.js: the picture of the video: the doctor and the cup
import * as B from 'board'; import { A, put, line, dot } from 'board';
import { I, paper, person, cup, bact } from './kit.js';
export const poster = q => { paper(); person(1380, 560, 2.15, { coat: 1, c: I.test }); const P = [[1260, 760], [1050, 850], [960, 720]]; line(P, { c: I.ink, w: 92 }); line(P, { c: '#fbfaf5', w: 78 }); dot(960, 700, 50, '#e8b98f'); cup(890, 610, 2.3, 1); for (let i = 0; i < 4; i++) line([[1010, 660 + 34 * i], [965, 664 + 34 * i]], { c: '#e8b98f', w: 30 }); put(A`شرب`, 390, 280, 290, { al: 'c', c: I.ink }); put(A`بكتيريا!`, 400, 590, 270, { al: 'c', c: I.bact }); put(A`لماذا؟`, 390, 950, 290, { al: 'c', c: I.bad }); };
