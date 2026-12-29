// session.js: what every problem session shares: the head of a page with the four steps of the method, a solution written line by line, the pause ring, cards with small pictures of the problems,
// and the pages that begin and end a session. use({ titles, icons }) is called once in the kit.js of a session: titles = opening, the problems, the end; icons = one small drawing a problem (about 330 x 200 round 0, 0, on paper)
import * as B from 'board'; import { K, M, A, put, line, dot, ring, arrow, num, rrect, lin, cl, ss, lerp, io, at, on, q, group, alpha, clip, poly, back, TAU, PI, wd } from 'board'; import { target, wr, tick, pop, fade } from 'kit';
export const INK = '#22303a', PAPER = '#efe5c8', WOOD = '#8a6a4c';
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);
let S = { titles: [], icons: [] }; export const use = o => { S = o; };
const TAB = [A`ما نعرف`, A`ما نريد`, A`نحلّ`, A`نشكّ`], last = () => S.icons.length + 1;
export const badge = (n, x, y, r) => { dot(x, y, r, K.y); num(n, x, y + r * .62, r * 1.75, { al: 'c', c: K.k }); };
export const pg = (step, n, goal, o = {}) => {                                  // step 0..3 = tab that is lit, -1 = none, 4 = all done; n = number of the problem, 0 and last = opening and end
  B.board(); const p = n > 0 && n < last(); if (p) badge(n, 1822, 45, 27); put(S.titles[n], p ? 1776 : 1850, 62, 50, { c: K.y });
  TAB.forEach((m, i) => { const x = 70 + (3 - i) * 200, lit = i === step, done = i < step; rrect(x, 17, 186, 54, 14, lit ? K.y : done ? '#2b3f3a' : null, { s: lit ? K.y : done ? '#7f9b7c' : K.d, w: 3 }); put(m, x + 93, 58, 42, { al: 'c', c: lit ? K.k : done ? '#cfe3c8' : K.s }); });
  line([[70, 88], [1850, 88]], { c: K.d, w: 1.5, a: .7 }); if (goal) { target(1832, 138, 15, 1); put(goal, 1800, 154, 56, { c: K.w, ...o }); }
};
// a line of the solution: the formula (left) and what we do, in words (right)
export const row = (y, m, txt, id, f, o = {}) => { if (m) wr(m, o.x ?? 110, y, o.z ?? 92, id, f, { d: o.d, c: o.mc }); if (txt) wr(txt, 1850, y + (o.dy ?? 0), o.tz ?? 78, o.id2 || id, o.f2 ?? f, { c: o.c || K.s }); };
export const answer = (m, x, y, z, id, f, o = {}) => { wr(m, x, y, z, id, f, { c: K.y, ...o }); const W = wd(m, z), X = o.al === 'c' ? x - W / 2 : o.al === 'r' ? x - W : x, p = lin(.5, 1.1, B.T - at(id, f)); line([[X, y + z * (o.u ?? .42)], [X + W, y + z * (o.u ?? .42)]], { c: K.y, w: 6, p }); };
// the pause after a question: a ring that runs empty in the four seconds of silence
export const think = (id, x = 170, y = 945) => { const e = at(id, 'e'), t = B.T, a = ss(e - .4, e, t) * (1 - ss(e + 4, e + 4.4, t)); if (a <= 0) return; alpha(a, () => { ring(x, y, 80, { c: K.d, w: 9 }); ring(x, y, 80, { c: K.y, w: 11, a0: -PI / 2, p: 1 - lin(e, e + 4, t) }); rrect(x - 30, y - 34, 20, 68, 5, K.y); rrect(x + 10, y - 34, 20, 68, 5, K.y); put(A`أوقفوا الفيديو، وحاولوا`, x + 112, y + 22, 66, { al: 'l', c: K.y }); }); };
export const screen = (x, y, W, H, f) => { rrect(x - W * .14, y + H / 2 + 14, W * .28, 46, 6, '#4d5d66'); rrect(x - W * .26, y + H / 2 + 54, W * .52, 20, 8, '#6b7d87'); rrect(x - W / 2 - 20, y - H / 2 - 20, W + 40, H + 40, 18, '#2a363d', { s: '#8b9aa3', w: 5 }); rrect(x - W / 2, y - H / 2, W, H, 8, '#0b1f26'); if (f) clip(x - W / 2, y - H / 2, W, H, f); };
export const sheet = (x, y, W, H, o = {}) => rrect(x - W / 2, y - H / 2, W, H, o.r ?? 18, PAPER, { s: o.s || WOOD, w: 6 });
export const card = (k, x, y, s, o = {}) => { if (s <= 0) return; group(x, y, s, () => { rrect(-200, -165, 400, 330, 22, PAPER, { s: o.hot ? K.y : WOOD, w: o.hot ? 10 : 6 }); group(0, -36, 1, S.icons[k]); put(S.titles[k + 1], 0, 136, 48, { al: 'c', c: INK }); badge(k + 1, 168, -132, 34); }); };
// ---- the pages that begin and end a session ----
const PLACE = k => S.icons.length === 6 ? [1550 - (k % 3) * 590, k < 3 ? 420 : 838] : k < 4 ? [1668 - k * 472, 420] : [1432 - (k - 4) * 472, 838];
export const cards = (s, o = {}) => { for (let k = 0; k < S.icons.length; k++) { const [x, y] = PLACE(k); card(k, x, y, s(k), { hot: o.hot === k }); } };
export const opening = (goal, id, cue) => { pg(-1, 0, goal); const t = B.T, a = Math.min(at(id, cue), at(id, 'w2')) - .2; cards(k => 1.08 * back(lin(0, .5, t - a - k * .42))); };
const DO = [() => { for (let i = 0; i < 3; i++) { line([[-60, -46 + i * 46], [70, -46 + i * 46]], { c: '#8a6a4c', w: 9 }); dot(98, -46 + i * 46, 11, '#1f7fa3'); } },
  () => { ring(0, 0, 76, { c: '#c0392b', w: 13 }); ring(0, 0, 42, { c: '#c0392b', w: 11 }); dot(0, 0, 15, '#c0392b'); },
  () => { const g = B.g; for (let i = 0; i < 3; i++) line([[-90, -34 + i * 40], [30 - i * 34, -34 + i * 40]], { c: '#8a6a4c', w: 8 }); g.save(); g.translate(20, 34); g.rotate(-.9); rrect(0, -13, 104, 26, 4, '#e0a92e'); rrect(104, -13, 20, 26, 6, '#c9543c'); poly([[0, -13], [0, 13], [-32, 0]], '#f0d9b0'); poly([[-20, -5], [-20, 5], [-32, 0]], INK); g.restore(); },
  () => { ring(-14, -12, 58, { c: INK, w: 13 }); line([[28, 32], [82, 84]], { c: INK, w: 20 }); put(M`?`, -14, 22, 104, { al: 'c', c: '#c0392b' }); }];
export const steps = (goal, id, cues, y = 560, s = 1) => { const n = cues.filter(c => on(id, c)).length - 1; pg(n, 0, goal); cues.forEach((c, i) => { const p = pop(id, c, .5), x = 1650 - i * 460; if (p <= 0) return; group(x, y, p * s, () => { sheet(0, 0, 390, 390, { s: i === n ? K.y : WOOD }); group(0, -52, 1.25, DO[i]); put(TAB[i], 0, 158, 80, { al: 'c', c: INK }); }); if (i < 3 && on(id, cues[i + 1])) arrow(x - 205, y, x - 255, y, { c: K.y, w: 8, h: 28 }); }); };
export const done = (goal, id) => { pg(4, last(), goal); cards(() => 1.08); for (let k = 0; k < S.icons.length; k++) { const [x, y] = PLACE(k); tick(x - 150, y - 100, 84, lin(0, .4, B.T - at(id) + .1 - k * .28)); } };
// habits: three cards; H = [[line, name, drawing, [[text, line of the board 0 or 1, cue, colour], ..]], ..]
export const habits = (goal, H) => { let n = 0; H.forEach((h, i) => { if (i && on(h[0], -.02)) n = i; }); pg(4, last(), goal);
  H.forEach(([id, name, pic], i) => { const s = pop(id, 'w1', .5), x = 1560 - i * 600; if (s <= 0) return; alpha(i < n ? .6 : 1, () => group(x, 470, s, () => { sheet(0, 0, 520, 480, { s: i === n ? K.y : WOOD }); group(0, -40, 1, pic); put(name, 0, 196, 84, { al: 'c', c: INK }); })); });
  H[n][3].forEach(([m, k, cue, c]) => wr(m, 1850, 850 + k * 140, 88, H[n][0], cue, { c })); };
// the notebook with n more problems; words = three texts [text, cue, colour]
export const notebook = (goal, id, n, words, from = 4) => { pg(4, last(), goal); const s = pop(id, 'w1', .6); if (s > 0) group(620, 640, s, () => { rrect(-470, -300, 940, 600, 26, '#7a4a2a'); rrect(-448, -282, 442, 564, 10, PAPER); rrect(6, -282, 442, 564, 10, PAPER); line([[0, -282], [0, 282]], { c: '#5a3520', w: 10 });
  const R = Math.ceil(n / 2); for (let k = 0; k < n; k++) { const x = k % 2 ? -227 : 227, h = 564 / R, y = -282 + h * (Math.floor(k / 2) + .5), z = Math.min(1, h / 282), p = pop(id, 'w' + (from + k * .5 | 0), .4); if (p > 0) group(x, y, z, () => { dot(160, -82, 30, K.y); num(k + 1, 160, -63, 52, { al: 'c', c: K.k }); for (let i = 0; i < 4; i++) line([[110, -82 + i * 42], [-180 + (i * 53) % 90, -82 + i * 42]], { c: '#8a6a4c', w: 7 }); tick(-130, 74, 54, q(id, 'e', .5)); }); } });
  words.forEach(([m, cue, c], i) => wr(m, 1850, 480 + i * 160, [112, 104, 92][i], id, cue, { c })); };
// how a pause is used (last page of every opening): the ring empties while the line is spoken; cues of the three texts
export const pausePage = (goal, id, cues) => { pg(4, 0, goal); const p = pop(id, cues[0], .6), run = lin(at(id, cues[1]), at(id, 'e') + .8, B.T); if (p > 0) group(470, 600, p, () => { ring(0, 0, 232, { c: K.d, w: 22 }); ring(0, 0, 232, { c: K.y, w: 26, a0: -PI / 2, p: 1 - run }); rrect(-86, -96, 58, 192, 12, K.y); rrect(28, -96, 58, 192, 12, K.y); }); wr(A`بعد كلّ سؤال`, 1850, 420, 110, id, cues[0], { c: K.s }); wr(A`أوقفوا الفيديو`, 1850, 610, 128, id, cues[1], { c: K.y }); wr(A`وحاولوا وحدكم`, 1850, 800, 128, id, cues[2]); };
