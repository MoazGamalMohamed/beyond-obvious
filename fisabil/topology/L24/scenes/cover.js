// cover.js: the cover of the video (engine/poster.js): the magician's two glasses and the tube under the lifted cloth
import * as B from 'board'; import { K, A, put } from 'board'; import { trick } from './kit.js';
export function poster(o = {}) { trick(960, 560, 1.2, { l: 1, r: .1, lift: .6, run: 1 }); if (!o.bare) put(A`من ملأ الكأس؟`, 1862, 200, 190, { al: 'r', c: K.y }); }
