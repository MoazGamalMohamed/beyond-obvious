// case 37, the picture people click on: a doctor is about to drink a cup full of small green suspects; one of them already waves out of his belly, suitcase packed
import { makeKit } from './kit37.js'; import { props37 } from './props37.js'; import * as A from './c37a.js'; import * as B from './c37b.js'; import * as C from './c37c.js'; import * as D from './c37d.js'; import * as F from './c37e.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep37/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props37(k); for (const m of [A, B, C, D, F]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, glow19: glow, rr, mar37: mar, ge37: ge, mini37: mini, bk37: bk, fillBg, rays, circ, path13: path } = k; const t = 2.2; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#1f8a88', '#0e3c46'); rays(g, 640, 420, .3, ['rgba(255,240,180,.16)', 'rgba(0,0,0,0)'], 16, 0); glow(g, 1420, 400, 760, '255,220,120', .5);
    mar(g, 520, 400, 1.75, t, { talk: 1, wide: .6, lid: 0, brow: -1, look: [.8, .1], hands: [[-205, 150, 'op'], [208, 100, 'hold', g => { g.save(); g.scale(1 / 1.75, 1 / 1.75); bk(g, 126, -150, 1.25, 0, .8); [[-40, 62, .3], [44, 20, .28], [-26, -34, .26], [50, 112, .28]].forEach(([x, y, s], i) => mini(g, 126 + 1.25 * x, -150 + 1.25 * y, s, t, i)); g.restore(); }]] });
    ge(g, 1560, 420, 1.55, t, { talk: 0, laugh: 1, lid: .05, brow: -.4, look: [-.8, .1], hat: 1, bag: 1, hands: [[-195, 80, 'op'], [186, 100]] });
    rr(g, -40, 812, W + 80, 400, 0, '#0a2a30', 0);
    E.text(g, 'من جرح المعدة؟', 960, 918, 200, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
