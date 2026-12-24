// case 34, the picture people click on: the shocked needle has turned by herself; the current hides at the edge and looks away innocently; soft rings between them
import { makeKit } from './kit34.js'; import { props34 } from './props34.js'; import * as A from './c34a.js'; import * as B from './c34b.js'; import * as C from './c34c.js'; import * as D from './c34d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep34/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props34(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, glow19: glow, rr, ndl34: ndl, cur34: cur, wire34: wire, rings34: rings, fillBg, rays } = k; const t = 1.3; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#2f8a86', '#0b2c36'); rays(g, 620, 400, .3, ['rgba(255,236,170,.16)', 'rgba(0,0,0,0)'], 16, 0); glow(g, 1500, 360, 760, '255,196,90', .5);
    wire(g, [[1500, -60], [1500, 1140]], t, { on: 1, w: 60, n: 9 }); for (let i = 0; i < 3; i++) rings(g, 1500, 200 + i * 250, 520, t, { q: 1, dir: -1, n: 3, sq: .26, lw: 16, a: .85 }); wire(g, [[1500, -60], [1500, 1140]], t, { on: 1, w: 60, n: 9 });
    cur(g, 1490, 390, 1.5, t, { talk: 0, lid: .15, look: [.9, -.7], brow: -.5, hands: [[-240, 70], [230, 70]] });
    ndl(g, 600, 420, 1.62, t, { talk: 1, a: 1.2, lid: 0, wide: 1, brow: -.8, look: [.7, 0], hands: [[-270, -130], [270, -130]] });
    rr(g, -40, 812, W + 80, 400, 0, '#0a1c24', 0);
    E.text(g, 'من حرّك الإبرة؟', 960, 918, 200, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
