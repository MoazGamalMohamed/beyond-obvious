// cover.js: Vera, a galaxy and the hand that we cannot see
import * as B from 'board'; import { A, lab } from 'board'; import { I, night, galaxy, hand, vera, glow } from './kit.js';
export const poster = () => { night(); glow(1180, 520, 760, 600, I.dark, .9); hand(800, 700, 1.3, '#5a44b8', 1); hand(1620, 700, 1.3, '#5a44b8', -1); galaxy(1210, 530, 430, {}); vera(330, 700, 2.9); lab(A`من يمسك المجرّة؟`, 1060, 262, 180, { al: 'c', c: I.gold }); lab(A`يد لا يراها أحد`, 1200, 1010, 165, { al: 'c', c: I.lite }); };
