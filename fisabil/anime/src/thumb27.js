// case 27, the picture people click on: a man climbs out of a phone and waves
import { makeKit } from './kit27.js'; import { props27 } from './props27.js'; import * as A from './c27a.js'; import * as B from './c27b.js'; import * as C from './c27c.js'; import * as D from './c27d.js';
import * as E from './engine.js';
const { W, H, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep27/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props27(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, fillBg, rays, glow19: glow, rr, kh27, eye2, mouth, at, circ, icon27 } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#2f9a94', '#0c3a44'); rays(g, 180, 1500, t, ['rgba(255,236,170,.16)', 'rgba(0,0,0,0)'], 30, .25); glow(g, 960, 700, 820, '255,226,140', .4);
    ['calc', 'map', 'find', 'video'].forEach((n, i) => icon27(g, n, [240, 420, 1520, 1700][i], [190, 520, 520, 190][i], 210, [-.12, .1, -.1, .12][i]));
    at(g, 960, 0, 1, 0, g => { rr(g, -330, 30, 660, 1200, 90, '#1f6a72', 26); rr(g, -280, 90, 560, 1080, 44, '#ffe9b0', 17); glow(g, 0, 640, 380, '255,250,225', .8); });
    g.save(); g.beginPath(); g.rect(-100, -100, W + 200, 860); g.clip(); kh27(g, 960, 1050, 2.2, t, { look: [0, .1], wide: .5, hands: [[-176, -300], [170, -400]], talk: .5 }); g.restore();
    rr(g, 640, 740, 640, 400, 30, '#f0b45a', 17);
    E.text(g, 'من يسكن هاتفك؟', 960, 905, 235, { rot: -.02, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
