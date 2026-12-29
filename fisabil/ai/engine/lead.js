// lead.js: the aim of a passage, written in the middle of a board that would stay empty until its first drawing.
// T = {page: [[writing, line, word], ..., [line, word]]}: a fourth entry moves the writing to that x; the last entry is the word at which the drawing begins; the writing has faded out by then
import { K, alpha, at, ss } from 'board'; import * as B from 'board'; import { wr } from 'kit'; import { fit } from './endkit.js';
export const lead = (S, T) => { for (const n in T) if (!S.some(p => p.n === n)) throw new Error('no page ' + n);
  return S.map(p => { const r = T[p.n]; if (!r) return p; const w = r.slice(0, -1), [oi, ow] = r[r.length - 1], y0 = 610 - (w.length - 1) * 95;
    return { ...p, f: t => { p.f(t); const e = at(oi, 'w' + ow); if (B.T < e) alpha(1 - ss(e - .45, e - .05, B.T), () => w.forEach(([m, id, k, x], i) => wr(m, x ?? 960, y0 + i * 190, fit(m, 118, x ? 800 : 1640), id, 'w' + k, { al: 'c', c: i ? K.w : K.y }))); } }; }); };
