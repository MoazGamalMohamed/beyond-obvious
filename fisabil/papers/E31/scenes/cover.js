// cover.js: two cars that look alike, one is a lemon
import * as B from 'board'; import { A } from 'board'; import { I, lot, car, T1 } from './kit.js';
export const poster = () => { lot(700); car(1400, 690, 1.45, { q: 1 }); car(520, 690, 1.45, { q: 1, smoke: 0 }); T1(A`أيّهما الليمونة؟`, 960, 265, 185, I.red); T1(A`البائع وحده يعرف`, 960, 1000, 180, I.ink); };
