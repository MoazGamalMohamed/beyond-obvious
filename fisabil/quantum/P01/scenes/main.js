// main.js: first problem session, list of the pages in their order
import { play } from 'play'; import { load } from './kit.js'; import { scenes as s0 } from './s0.js'; import { scenes as p1 } from './p1.js'; import { scenes as p2 } from './p2.js'; import { poster } from './cover.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...p1, ...p2], { poster, load });
