// case 28, the picture people click on: a cold cup and a boiling cup race for the ice
import { makeKit } from './kit28.js'; import { props28 } from './props28.js'; import * as A from './c28a.js'; import * as B from './c28b.js'; import * as C from './c28c.js'; import * as D from './c28d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep28/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props28(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, fillBg, glow19: glow, rr, cup28: cup, sign28: sign, line, rays } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#1f7f8f', '#0b3442'); rays(g, 480, 420, t, ['rgba(215,250,255,.22)', 'rgba(0,0,0,0)'], 16, .2); glow(g, 480, 420, 560, '200,248,255', .4);
    g.save(); g.beginPath(); g.moveTo(1040, -20); g.lineTo(W + 20, -20); g.lineTo(W + 20, H + 20); g.lineTo(880, H + 20); g.closePath(); g.clip(); fillBg(g, '#f0903c', '#7a2c14'); rays(g, 1440, 420, t, ['rgba(255,240,170,.28)', 'rgba(0,0,0,0)'], 16, .1); glow(g, 1440, 420, 560, '255,226,140', .5); g.restore();
    line(g, [[1040, -20], [880, H + 20]], '#fff6e2', 20);
    sign(g, 158, 470, 1.22, 35, { rot: -.08 }); sign(g, 1762, 470, 1.22, 100, { rot: .08 });
    cup(g, 500, 850, 1.72, t, { kind: 'C', talk: .5, look: [.9, -.1], wide: .6, lid: .02, brow: .22, hands: [[-200, -238, 'hold'], [215, -300]] });
    cup(g, 1430, 850, 1.72, t, { kind: 'H', talk: .4, d: 100, sweat: 1, look: [-.7, 0], wide: .3, hands: [[-200, -330], [194, -238, 'hold']] });
    rr(g, -40, 790, W + 80, 400, 0, '#1a1420', 0);
    E.text(g, 'من يتجمّد أوّلًا؟', 960, 925, 255, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
