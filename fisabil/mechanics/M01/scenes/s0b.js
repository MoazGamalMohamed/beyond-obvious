// s0b.js: lines 015-019: the name of the course, what it gives, the road of the lecture, the tools and the ledger
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, alpha, group, num, rrect, rng, TAU, PI } from 'board';
import { wr, pop, fade, page, road, debt, bl, palm, plane2, cols, dial, yTrue, shade, CS, CT, CU, CE, R1, R2 } from './kit.js';
import { shot, flow, rnd, ST, Y0, cap, f1, dim, w } from './lab3d.js';
const linT = (a, b) => lin(a, b, B.T);
// ---- 015: the name ----
const title = () => {
  const t = B.T, u = linT(at('015') - .5, at('016')); shot({ tilt: PI / 6, ...flow(at('015') - .5, 1.5, 1.8, i => (rnd(i + 200) < .5 ? 1 : 2)), st: ST(.5, .4), cam: [lerp(-1.5, -.9, u), Y0 + 1.1, lerp(3.1, 3.3, u)], look: [.9, Y0 - .1, -.35], fov: 38 }); dim(.55);
  cap(f1('015', 7) * (1 - f1('015', 13, .4)), A`عُرف هذا العدد قبل التجربة بأكثر من مئة عام`, 960, 400, 84, { al: 'c' }); cap(f1('015', 9) * (1 - f1('015', 13, .4)), M`1834\quad\longrightarrow\quad1975`, 960, 610, 130, { al: 'c', c: K.y });
  cap(f1('015', 14), A`ميكانيكا تبدأ من عدد`, 1810, 300, 84); cap(f1('015', 17), A`بدل أن تبدأ من القوى`, 1810, 410, 76, { c: K.s }); cap(f1('015', 23), A`*الميكانيكا التحليليّة`, 1810, 690, 200, { c: K.y }); cap(f1('9015', 1, .5), M`\mathrm{Analytical\ mechanics}`, 1810, 860, 118, { al: 'r', c: K.c });
};
// ---- 016: from a falling ball to the planets ----
const PL = [[150, 5.0, 12, '#c9b6a0'], [235, 9.8, 19, '#f0c27a'], [325, 16, 20, '#5fb3e6'], [420, 30, 15, '#e0693f']];
const planets = () => {
  const t = B.T; page(-1, A`من هذا العدد تخرج قوانين الحركة`); const s = at('016'), X = 1380, yb = 840, u = ((t - s) * .42) % 1, r = rng(8); for (let i = 0; i <= 10; i++) bl(X + 300 - i * 46, yb - 420 * 4 * (i / 10) * (1 - i / 10), 15, .28 * fade('016', 'w9')); alpha(fade('016', 'w9'), () => { palm(X + 300, yb + 10, .72, { flip: 1 }); palm(X - 160, yb + 10, .72); bl(X + 300 - 460 * u, yb - 420 * 4 * u * (1 - u), 26); put(A`سقوط الكرة`, X + 70, 1010, 72, { al: 'c' }); });
  alpha(fade('016', 'w12'), () => { const cx = 520, cy = 560; for (let i = 0; i < 70; i++) dot(40 + r() * 960, 200 + r() * 720, 1 + 1.6 * r(), '#cfe3ea', { a: .15 + .35 * r() }); dot(cx, cy, 50, '#ffcf5a', { glow: 3.2 }); for (const [R, T, a, c] of PL) { const k = .62, P = Array.from({ length: 91 }, (_, i) => [cx + R * Math.cos(i / 90 * TAU), cy + k * R * Math.sin(i / 90 * TAU)]); line(P, { c: '#4b6572', w: 3 }); const f = -(t - s) * TAU / T * 1.6 + R; const x = cx + R * Math.cos(f), y = cy + k * R * Math.sin(f); const g = B.g, G = g.createRadialGradient(x - a * .3, y - a * .3, 1, x, y, a); G.addColorStop(0, '#fff'); G.addColorStop(.35, c); G.addColorStop(1, shade(c, .45)); g.fillStyle = G; g.beginPath(); g.arc(x, y, a, 0, TAU); g.fill(); } put(A`دوران الكواكب`, cx, 1010, 72, { al: 'c' }); });
};
// ---- 017-018: the road ----
const arcP = (k, c, W = 7) => line(Array.from({ length: 31 }, (_, i) => [-100 + i * 200 / 30, 50 - k * 4 * (i / 30) * (1 - i / 30)]), { c, w: W });
const I = [() => { rrect(-112, -50, 224, 100, 16, '#1b2a32', { s: '#22303a', w: 5 }); const v = (B.T * .7) % 1; num((-v).toFixed(2), 96, 24, 68, { al: 'r', c: K.y }); }, () => { arcP(50, '#8aa0aa'); arcP(128, '#8aa0aa'); arcP(92, '#c4402f', 10); dot(-100, 50, 10, '#22303a'); dot(100, 50, 10, '#22303a'); }, () => put(M`\ddot{y}=-g`, 0, 26, 74, { al: 'c', c: '#22303a' }), () => { line(Array.from({ length: 41 }, (_, i) => { const x = -1 + i / 20; return [x * 110, 42 - 90 * x * x]; }), { c: '#22303a', w: 8 }); dot(0, 30, 13, '#c4402f'); }, () => { const a = B.T * 2; for (const [x, f] of [[-58, a], [58, a * .7 + 1]]) { ring(x, 0, 46, { c: '#22303a', w: 5 }); arrow(x, 0, x + 40 * Math.cos(f), -40 * Math.sin(f), { c: '#b2402f', w: 8, h: 20 }); } }];
const way = () => { B.board(); road('017', A`طريقنا اليوم`, ['w5', 'w9', 'w15', ['018', 'w2'], ['018', 'w9']], I, [A`الفعل`, A`المقارنة`, A`البرهان`, A`المعنى`, A`الاختبار`], (x, y, u) => { const b = Math.abs(Math.sin(u * 46)); bl(x, y - 42 - 70 * b, 40); }, '018'); };
// ---- 019: the tools, the ledger ----
const tools = () => {
  page(-1, A`ما نحتاج إليه`); const t = B.T; [['w3', M`\dot{y}`, A`السرعة`, 1620, K.w], ['w4', M`\ddot{y}`, A`التسارع`, 1180, K.w], ['w6', M`\frac{\dd}{\dd t}`, A`المشتقّة`, 740, K.c], ['w7', M`\int\dd t`, A`التكامل`, 300, K.c]].forEach(([c, m, n, x, k]) => { wr(m, x, 430, 150, '019', c, { al: 'c', c: k }); wr(n, x, 680, 88, '019', c, { al: 'c' }); });
  debt(960, 890, fade('019', 'w16'), A`ما نستعيره بلا برهان`, 54);
};
export const scenes = [{ n: 'title', from: '015', f: title }, { n: 'planets', from: '016', f: planets }, { n: 'road', from: '017', f: way }, { n: 'tools', from: '019', f: tools }];
