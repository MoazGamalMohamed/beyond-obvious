// kit.js: Lecture 25 (Shor's nine-qubit code). The logic chain, groups of three qubits with a sign, the state of nine, rows of letters (stabilizers and errors).
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, arrow, dot, ring, arc, alpha, rrect, num, cl, lerp, ss, io, TAU, PI, rng } from 'board';
import SIM from 'sim';
import { PHI, L0, L1, HLP, TGT, BAD, GREY, PTS, qd, row, hq, a_, b_, PL, MI } from '../../Q24/scenes/kit.js'; export * from '../../Q24/scenes/kit.js'; export { SIM };
export const CHAIN = [A`شفرة في شفرة`, A`قلب البتّ`, A`قلب الطور`, A`أيّ خطأ`, A`المثبّتات`, A`المسافة`, A`الأصغر`, A`المختبر`, A`الاختبار`]; setChain(CHAIN);
// letters: X cyan, Z orange, Y yellow; the sign of a group: plus yellow, minus orange
export const LX = M`X`, LY = M`Y`, LZ = M`Z`, LI = M`I`, LH = M`H`, LC = { X: L0, Y: K.y, Z: PHI }, LG = { X: LX, Y: LY, Z: LZ };
export const sg = (x, y, r, s, o = {}) => alpha(o.a ?? 1, () => { const p = s === '+', c = p ? K.y : PHI; dot(x, y, r, p ? '#4a3d12' : '#4a2a12'); ring(x, y, r, { c, w: Math.max(4, r * .12) }); put(p ? PL : MI, x, y + r * .44, r * 1.5, { al: 'c', c }); });
// one group: a band, three qubits, and the sign of the group at the right
export const grp = (x, y, r, dx, s, o = {}) => alpha(o.a ?? 1, () => { rrect(x - r * 1.5, y - r * 1.5, 2 * dx + r * 3, r * 3, r * 1.1, 'rgba(120,170,190,.13)', { s: o.hot ? K.y : '#4c6673', w: o.hot ? 7 : 4 }); row(x, y, r, dx, o.v || [null, null, null], { c: o.v ? undefined : '#9fc4d4', hit: o.hit }); if (s) sg(x + 2 * dx + r * 2.75, y, o.sr ?? r * .82, s); });
export const nineg = (x, y, r, dx, dy, S, o = {}) => { for (let j = 0; j < 3; j++) grp(x, y + dy * j, r, dx, S && S[j], { a: (o.a ?? 1) * (o.ga ? o.ga[j] : 1), hit: o.hit && o.hit.slice(3 * j, 3 * j + 3), hot: o.hot && o.hot[j], v: o.v && o.v.slice(3 * j, 3 * j + 3) }); };
export const only = (i, a = 1) => Array.from({ length: 9 }, (_, k) => k === i ? a : 0);
// letters: a string such as 'XX.Z' in a row; '.' = nothing on this qubit
export const lets = (x, y, d, s, z, o = {}) => alpha(o.a ?? 1, () => [...s].forEach((c, i) => c === '.' ? dot(x + d * i, y, 6, '#4c6673') : put(LG[c], x + d * i, y + z * .34, z, { al: 'c', c: o.c ?? LC[c] })));
export const ST = ['ZZ.......', '.ZZ......', '...ZZ....', '....ZZ...', '......ZZ.', '.......ZZ', 'XXXXXX...', '...XXXXXX'];
export const nums = (x, y, d, n, z = 52, o = {}) => { for (let i = 0; i < n; i++) num(i + 1, x + d * i, y, z, { al: 'c', c: o.hot === i ? BAD : '#8fa6b0' }); };
export const stabs = (x, y, d, dy, z, o = {}) => ST.forEach((s, i) => { const a = cl((o.n ?? 8) - i); if (a <= 0) return; if (o.hot && o.hot[i]) rrect(x - d * .6, y + dy * i - dy * .46, d * 9.2, dy * .92, 14, 'rgba(255,107,107,.20)'); lets(x, y + dy * i, d, s, z, { a }); });
