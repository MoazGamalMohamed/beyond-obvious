// kit.js: third problem session (Lectures 8 to 10). The head of a problem with the names of this session, the table of four amplitudes, the head of a list of results. The drawings come from the earlier sessions and from Lectures 8, 9 and 10.
import * as B from 'board'; import { K, M, A, put, line, dot, ring, rrect, alpha, group, num, PI } from 'board'; import { wr } from 'qc';
import { badge, TX } from '../../P01/scenes/kit.js'; import { TAB, htab, heads, quadT } from '../../P02/scenes/kit.js';
export * from '../../P02/scenes/kit.js';
export { row3, colX, copyM, city, phone, qb, BIT, CLAS, AL, BE, QM, PSIS, call, scaleF, FY, swing } from '../../Q08/scenes/kit.js'; export { ear, pol, dirP, bits, pic, lock, keyI, sat, EVE, KEY, dg, h2 } from '../../Q09/scenes/kit.js'; export { tof, cgate, circ, ttab, TOF, RES, GAR, XOR, EQ } from '../../Q10/scenes/kit.js';
export const TT = [null, A`آلة تنسخ {m|+} و{m|-}`, A`زوج غير الذي توقّعناه`, A`زوج فيه ضجيج`, A`ستّة أجزاء وذاكرة`, A`مفتاح استعملناه مرّتين`, A`متنصّت يقيس في {m|z} وحده`, A`ما طول المفتاح؟`, A`تبديل بشرط`, A`هل الحالتان متساويتان؟`, A`حساب طويل`];
export const pb = (n, i = -1) => { B.board(); badge(n, 1806, 54, 34); put(TT[n], 1754, n === 1 || n === 3 || n === 9 ? 86 : 74, n === 1 || n === 3 || n === 9 ? 46 : 52, { c: K.y }); TAB.forEach((m, k) => htab(TX(k), 26, 164, m, k === i ? 1 : k < i ? 2 : 0)); line([[66, 104], [1850, 104]], { c: K.d, w: 1.5, a: .7 }); };
export const gist = (n, id) => { pb(n, 3); wr(A`خلاصة المسألة`, 1840, 250, 104, id, 0, { c: K.y }); };
export const HF = M`\tfrac12`, MHF = M`-\tfrac12`, ISQ = M`\tfrac{1}{\sqrt2}`, Z0 = M`0`, XM = M`X`, ZM = M`Z`, PLUS = M`+`, NOI = '#b9a6d9', C1 = K.o, C2 = '#8fb7ff', PSI = M`\Y{|\psi\rangle}`;
// the table of the four amplitudes of two qubits
export const T4 = (a, o = {}, x = 600, y = 610, s = 240) => { if (o.hh !== 0) heads(x, y, s, o.hh ?? o.a ?? 1, 0, 62); quadT(x, y, s, a, { ly: .385, lz: .18, ...o }); };
// a small laboratory: a house with an antenna in the colour of its side
export const lab = (x, y, s, c, o = {}) => alpha(o.a ?? 1, () => group(x, y, s, () => { rrect(-86, -84, 172, 128, 10, '#24353e', { s: c, w: 8 }); line([[-104, -84], [0, -150], [104, -84]], { c, w: 9 }); for (const u of [-44, 44]) rrect(u - 22, -52, 44, 38, 4, '#ffd88a'); rrect(-18, -10, 36, 54, 4, '#0f1c23', { s: c, w: 4 }); }));
// 100 pairs in a grid, n of them are shown: 83 perfect ones (green line between the two dots), 17 noise (two grey dots without a line), in a mixed order; o = strength
export const share = (x, y, s, n, z = 0, a = 1) => alpha(a, () => { for (let i = 0; i < Math.min(n, 100); i++) { const X = x + s * (i % 10), Y = y + s * Math.floor(i / 10), f = (i * 37 + 11) % 100 < 83; if (f) line([[X - s * .22, Y], [X + s * .22, Y]], { c: K.g, w: s * .12 }); for (const e of [-1, 1]) dot(X + e * s * .24, Y, s * .13, f ? K.g : NOI); } });
// the gate of Fredkin: control yc, the places ya and yb are exchanged (crosses); without a control: an ordinary exchange
export const fred = (x, yc, ya, yb, o = {}) => alpha(o.a ?? 1, () => { const c = o.c || K.o, R = o.R ?? 34, wd = o.w ?? 10; line([[x, yc ?? ya], [x, yb]], { c, w: wd, p: o.p ?? 1 }); if (yc != null) dot(x, yc, R * .6, c, { glow: 1 + 2 * (o.hot ?? 0) }); for (const y of [ya, yb]) for (const e of [-1, 1]) line([[x - R * .7, y - e * R * .7], [x + R * .7, y + e * R * .7]], { c, w: wd }); });
// a machine that sends out one qubit in a state that we do not know
export const maker = (x, y, s, c, m, o = {}) => alpha(o.a ?? 1, () => group(x, y, s, () => { rrect(-90, -70, 180, 140, 18, '#2b4450', { s: c, w: 8 }); rrect(90, -24, 34, 48, 6, '#3f6272', { s: c, w: 5 }); if (m) put(m, 0, 30, 88, { al: 'c', c }); }));
