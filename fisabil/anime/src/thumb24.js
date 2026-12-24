// case 24, the picture people click on: a dark room, a thread of light, and a whole street hanging from the ceiling
import { makeKit } from './kit24.js'; import { props24 } from './props24.js'; import * as A from './c24a.js'; import * as B from './c24b.js'; import * as C from './c24c.js'; import * as D from './c24d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep24/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props24(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, lin, rad, INK, at, pic24, ha24, line, circ, el, poly, path13: path, rr } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#1c4650', '#081418'); g.fillRect(0, 0, W, H);
    path(g, g => { g.moveTo(54, 300); g.lineTo(820, 20); g.lineTo(820, 800); g.closePath(); }, lin(g, 60, 0, 820, 0, 'rgba(255,240,160,.75)', 'rgba(255,240,170,.16)'), 0);
    at(g, 1370, 400, 1, .03, g => { pic24(g, 0, 0, 1080, 760, t, { inv: 1, r: 26, lw: 22, man: .5 }); });
    g.fillStyle = rad(g, 60, 300, 10, 260, 'rgba(255,250,200,1)', 'rgba(255,230,140,0)'); g.fillRect(0, 0, W, H); circ(g, 60, 300, 34, '#fffbe0', 13);
    ha24(g, 520, 500, 1.55, t, { talk: .6, look: [.8, -.6], brow: -.7, hands: [[-190, 90], [205, -120]] });
  });
  st.ov(g => { E.text(g, 'من قلب الدنيا؟', 960, 935, 240, { rot: -.02, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[64, INK], [30, '#8a3416']] }); }); return st.cv.toDataURL('image/jpeg', q); };
