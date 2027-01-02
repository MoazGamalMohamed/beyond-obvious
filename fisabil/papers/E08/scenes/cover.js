// cover.js: a hand of light
import * as B from 'board'; import { A, lab } from 'board'; import { I, water, beam, lens, ball } from './kit.js';
export const poster = () => { water(); const F = x => x < 620 ? 270 : Math.max(10, 270 * Math.abs(x - 1180) / 560); beam(0, 1920, 600, F); lens(620, 600, 340, 100); ball(1180, 600, 110, { glow: 1.6 }); lab(A`ضوء يمسك الأشياء!`, 960, 245, 225, { al: 'c', c: I.gold }); lab(A`كيف؟`, 1660, 950, 220, { al: 'c', c: '#fff' }); };
