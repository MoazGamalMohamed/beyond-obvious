import { play } from 'play'; import { A, M } from 'board'; import { s0 } from './s0.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0], { poster: () => {} });
