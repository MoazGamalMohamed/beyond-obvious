// main.js: Lecture 23, list of the board pages in their order
import { play } from 'play'; import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s1b } from './s1b.js'; import { s2 } from './s2.js'; import { s3 } from './s3.js'; import { poster } from './cover.js'; import { A, M } from 'board'; import { tags } from './kit.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1, ...s1b, ...s2, ...s3], { poster, over: tags([['002', 'w13', A`السياج`, A`كِفاف فيرمي`, M`\mathrm{Fermi\ contour}`, 1070, 460]]) });
