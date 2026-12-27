// more.js: the page that goes deeper: what the machine writes at six moments of its training, with the same dice every time (L24/results/big.json, "write", first text of each step)
// "after" = the page that each one follows
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, rrect, alpha, group } from 'board';
import { wr, pop, fade, page, X, PAPER, INK, QU, KE, VA, BAD, ID, LES, EXA, TAB, die } from './kit.js';
const R = [[M`0`, A`غؤرأنثرظآإشدإإيافئدؤخ ىوع`, '215', 'w1', BAD], [M`30`, A`ك رونهرا اشد إيافيدؤا توعوه`, '215', 'w5', TAB], [M`300`, A`كورونهرا الدمنيافيدجا توعوه`, '215', 'w12', TAB], [M`1600`, A`كما نهر فإندلنت فيدجو تحريس بأن حكومة`, '216', 'w1', LES], [M`3600`, A`كما نشر في دمشق فيدجي تحرير بأن حركة`, '216', 'w7', VA]];
const same = () => { page(1, null); const t = B.T; if (!on('215', -.02)) { [1, 5, 2, 6, 3].forEach((n, i) => { const k = pop('214', 'w4', i * .12); if (k > 0) group(1500 - i * 270, 520, Math.min(k, 1.05), () => die(0, 0, 1.5, n, .3 * Math.sin(i * 2.1) + .5 * (1 - cl(k)))); }); wr(A`النرد نفسه كلّ مرّة`, 960, 260, 120, '214', 'w4', { al: 'c' }); wr(A`لا يتغيّر إلّا ما تعلّمت`, 960, 860, 120, '214', 'w9', { al: 'c', c: EXA }); return; }
  wr(A`الخطوات`, 1790, 175, 58, '215', 0, { al: 'c', c: ID }); wr(A`ماذا كتبت`, 960, 175, 58, '215', 0, { al: 'c', c: ID });
  R.forEach(([n, m, id, f, c], i) => { const k = pop(id, f), y = 270 + i * 160; if (k <= 0) return; group(960, y, Math.min(k, 1.03), () => { rrect(-900, -62, 1640, 124, 12, PAPER, { s: c, w: 7 }); }); wr(n, 1792, y + 24, 66, id, f, { al: 'c', c }); put(m, 1670, y + 26, 74, { c: INK, p: q(id, f, 1.8, v => v) }); });
  const k = q('216', 'w14', .8); if (k > 0) line([[1670, 952], [1670 - k * B.wd(A`كما نشر في دمشق`, 74), 952]], { c: '#1d7a46', w: 8 }); };
export const more = [{ n: 'same', from: '214', f: same, after: 'stairs' }];
