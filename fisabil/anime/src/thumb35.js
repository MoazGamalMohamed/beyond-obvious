// case 35, the picture people click on: the brass ball is shocked, a stick falls by itself; the Earth at the edge looks away innocently and keeps turning
import { makeKit } from './kit35.js'; import { props35 } from './props35.js'; import * as A from './c35a.js'; import * as B from './c35b.js'; import * as C from './c35c.js'; import * as D from './c35d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep35/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props35(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, glow19: glow, rr, kb35: kb, ea35: ea, stick35: stick, fillBg, rays, poly } = k; const t = 2.2; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#d8703a', '#5a2018'); rays(g, 620, 420, .3, ['rgba(255,236,170,.2)', 'rgba(0,0,0,0)'], 16, 0); glow(g, 1500, 380, 760, '255,214,120', .45);
    ea(g, 1500, 400, 1.34, t, { talk: 0, lid: .2, brow: -.6, look: [.9, -.7], spin: 10, hands: [[-330, 60, 'op'], [330, 60, 'op']] });
    g.beginPath(); g.ellipse(1500, 610, 400, 100, 0, .2, Math.PI - .2); g.lineCap = 'round'; g.lineWidth = 46; g.strokeStyle = INK; g.stroke(); g.lineWidth = 24; g.strokeStyle = '#ffd24a'; g.stroke(); poly(g, [[1868, 690], [1924, 576], [1806, 624]], '#ffd24a', INK, 16);
    stick(g, 150, 830, 1.35, 0, '#3aa8a0'); stick(g, 990, 860, 1.25, .5, '#f0c050');
    kb(g, 560, 440, 1.55, t, { talk: 1, rot: .1, lid: 0, wide: 1, brow: -.9, look: [.7, 0], hands: [[-270, -90], [262, -150]] });
    rr(g, -40, 812, W + 80, 400, 0, '#2a0e18', 0);
    E.text(g, 'من غيّر طريق الكرة؟', 960, 918, 190, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
