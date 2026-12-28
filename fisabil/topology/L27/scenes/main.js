// main.js: all pages of Lecture 27 in their order
import { play } from 'play';
import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s1b } from './s1b.js'; import { s2 } from './s2.js'; import { s3 } from './s3.js'; import { s4 } from './s4.js'; import { s4b } from './s4b.js'; import { s5 } from './s5.js'; import { s5b } from './s5b.js'; import { s6 } from './s6.js'; import { poster } from './cover.js'; import { A, M } from 'board'; import { tags } from './kit.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1, ...s1b, ...s2, ...s3, ...s4, ...s4b, ...s5, ...s5b, ...s6], { poster, over: tags([
  ['110', 'w7', A`الجسر`, A`الاقتران`, M`\mathrm{Coupling}`, 640, 984],
]) });
