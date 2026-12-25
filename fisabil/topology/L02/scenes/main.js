// main.js: Lecture 2, list of the board pages in their order
import { play } from 'play';
import './kit.js'; import { scenes as sw } from './wheat3d.js';
export const { at, dur, init, draw, frame, layout, mute, list } = play([...sw]);
