// case 29, the picture people click on: a bee trembles in the dark, and her track turns into a map
import { makeKit } from './kit29.js'; import { props29 } from './props29.js'; import * as A from './c29a.js'; import * as B from './c29b.js'; import * as C from './c29c.js'; import * as D from './c29d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep29/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props29(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, fillBg, glow19: glow, rr, line, rays, comb29: comb, field29: field, bee29: bee, dt29: dt, circ } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { comb(g, { light: .42, lx: 1350, ly: 420, lr: 760 }); glow(g, 1340, 420, 620, '255,214,120', .6);
    g.save(); g.beginPath(); g.moveTo(-20, -20); g.lineTo(760, -20); g.lineTo(620, H + 20); g.lineTo(-20, H + 20); g.closePath(); g.clip(); field(g, t); g.restore(); line(g, [[760, -20], [620, H + 20]], '#fff6e2', 20);
    const P = []; for (let i = 0; i <= 26; i++) P.push([1150 - i * 36, 560 - i * 13 + (i % 2 ? 46 : -46)]); line(g, P, INK, 58); line(g, P, '#ffe14a', 32);
    circ(g, 215, 215, 128, 'rgba(255,246,218,.5)', 12, '#fff6da'); dt(g, 215, 215, 2.1);
    for (const q of [-1, 1]) for (let i = 1; i < 3; i++) line(g, [[1370 + q * (330 + 60 * i), 420], [1370 + q * (360 + 60 * i), 520], [1370 + q * (330 + 60 * i), 620]], `rgba(255,242,192,${1 - .3 * i})`, 22);
    bee(g, 1370, 1020, 1.72, t, { kind: 'N', num: 7, talk: .9, look: [-.7, -.1], wide: .3, brow: -.12, hands: [[-230, -330], [230, -390]] });
    rr(g, -40, 800, W + 80, 400, 0, '#5a2410', 0); line(g, [[-20, 800], [W + 20, 800]], '#ffb82e', 14);
    E.text(g, 'خريطة سرّية!', 960, 930, 265, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
