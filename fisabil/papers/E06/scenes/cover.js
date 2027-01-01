// cover.js: how many people between us
import * as B from 'board'; import { A, put } from 'board'; import { I, paper, net, SMALL, person } from './kit.js';
export const poster = () => { paper(); net(1390, 540, 430, SMALL, { wave: 2 }); person(1390, 570, 1.0, '#c48a12'); put(A`بينك وبين`, 480, 290, 190, { al: 'c', c: I.ink }); put(A`أيّ إنسان`, 480, 520, 230, { al: 'c', c: I.way }); put(A`{m|4} أشخاص؟`, 480, 790, 230, { al: 'c', c: I.bad }); };
