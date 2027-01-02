import TL from 'timeline'; import FULL from 'full';
const show = Object.fromEntries(FULL.lines.map(l => [l[0], l[3].replace(/\u064b/g, '').split(' ')]));
export const DUR = TL.dur, S = i => TL.lines[i].s, E = i => TL.lines[i].e;
// start of the first word of line i that contains str (n = which of them)
export const at = (i, str, n = 0) => { let k = -1; for (let j = 0; j < show[i].length; j++) if (show[i][j].includes(str) && n-- === 0) { k = j; break; } if (k < 0) throw new Error(`line ${i} has no word ${str}`); return TL.lines[i].w[k][0]; };
