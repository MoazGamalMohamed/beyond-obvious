// main.js: Lecture 3, list of the pages in their order
import { play } from 'play';
import { scenes as sf } from './film.js'; import { scenes as s0 } from './s0.js'; import { scenes as s1 } from './s1.js'; import { scenes as s2 } from './s2.js'; import { scenes as s3 } from './s3.js'; import { scenes as s4 } from './s4.js'; import { scenes as s5, load } from './s5.js'; import { scenes as s6 } from './s6.js'; import { poster } from './cover.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...sf, ...s0, ...s1, ...s2, ...s3, ...s4, ...s5, ...s6], { poster, load });
