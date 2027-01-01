// cover.js: the picture of the video: the two heads after a week
import * as B from 'board'; import { K, M, A, put, lab, num, line, arrow } from 'board';
import { I, paper, head, have, book, quiz } from './kit.js';
export const poster = q => { paper(); head(1460, 420, 1.25, I.test, have(32)); head(460, 420, 1.25, I.read, have(14), { flip: 1 }); num(32, 1460, 1030, 340, { al: 'c', c: I.test }); num(14, 460, 1030, 340, { al: 'c', c: I.read }); quiz(1075, 530, 1.0); book(840, 540, .82); const g = B.g; put(A`الدرس نفسه`, 960, 230, 170, { al: 'c', c: I.ink }); put(A`بعد أسبوع`, 960, 960, 170, { al: 'c', c: I.gold }); };
