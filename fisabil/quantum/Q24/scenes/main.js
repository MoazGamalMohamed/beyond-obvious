// main.js: Lecture 24, list of the pages in their order
import { play } from 'play'; import { setChain, CHAIN } from './kit.js';
import { scenes as film } from './film.js'; import { scenes as s1 } from './s1.js'; import { scenes as s2 } from './s2.js'; import { scenes as s3 } from './s3.js'; import { scenes as s4 } from './s4.js'; import { scenes as s5 } from './s5.js'; import { scenes as s6 } from './s6.js'; import { scenes as s7 } from './s7.js'; import { scenes as s8 } from './s8.js'; import { scenes as s9 } from './s9.js'; import { scenes as s10 } from './s10.js'; import { poster } from './cover.js';
setChain(CHAIN);                                                                    // again: the drawings of earlier lectures bring the chains of their own lectures with them
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...film, ...s1, ...s2, ...s3, ...s4, ...s5, ...s6, ...s7, ...s8, ...s9, ...s10], { poster });
