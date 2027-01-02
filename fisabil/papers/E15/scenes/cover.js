// cover.js: the guard cuts the strand
import * as B from 'board'; import { A, lab } from 'board'; import { I, sea, guard, strand, virus, code, flash } from './kit.js';
export const poster = () => { sea(); const V = code(1); virus(1610, 420, 1.5); guard(560, 600, 1.7, { L: V, open: .06 }); strand(140, 940, [...code(9), ...V, ...code(11), ...code(12)], { wave: 0, cut: 8, gap: 34 }); flash(560, 900, 300, .25); lab(A`مقصّ يقصّ الجينات!`, 960, 212, 190, { al: 'c', c: I.gold }); lab(A`سرقناه من البكتيريا`, 1330, 800, 130, { al: 'c', c: I.lite }); };
