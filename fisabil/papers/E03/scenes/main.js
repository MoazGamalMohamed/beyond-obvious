// main.js: «ورقة واحدة» 3, list of the pages in their order
import { play } from 'play'; import { scenes as s1 } from './s1.js';
import { scenes as s3 } from './s3.js';
import { poster } from './cover.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s1, ...s3], { poster });
