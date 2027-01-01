// main.js: «ورقة واحدة» 4, list of the pages in their order
import { play } from 'play'; import { scenes as s1 } from './s1.js';
import { scenes as s4 } from './s4.js';
import { poster } from './cover.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s1, ...s4], { poster });
