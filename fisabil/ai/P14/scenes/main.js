// main.js: problem video 14, list of the board pages in their order
import { play } from 'play'; import { lead } from '../../engine/lead.js'; import { leads } from './lead.js'; import { setSizes } from 'board'; import sizes from './sizes.json'; setSizes(sizes);
import './kit.js'; import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s2 } from './s2.js'; import { s3 } from './s3.js'; import { s4 } from './s4.js'; import { s5 } from './s5.js'; import { s6 } from './s6.js'; import { s7 } from './s7.js'; import { poster } from './cover.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play(lead([...s0, ...s1, ...s2, ...s3, ...s4, ...s5, ...s6, ...s7], leads), { poster });
