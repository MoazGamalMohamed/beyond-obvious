// case 20, the picture people click on: a small copper ball in the middle, horses straining on both sides, and the ball calmly smiling with the Nothing inside
import { makeKit } from './kit20.js'; import { props20 } from './props20.js'; import * as A from './c20a.js'; import * as B from './c20b.js'; import * as C from './c20c.js'; import * as D from './c20d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep20/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props20(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, lin, rad, INK, rays, line, circ, at, ball20, rope20 } = k; const horse = k.horse; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#ffb648', '#c8481e'); g.fillRect(0, 0, W, H); rays(g, 960, 430, t, ['rgba(255,240,190,.4)', 'rgba(0,0,0,0)'], 20, 0); g.fillStyle = rad(g, 960, 430, 60, 760, 'rgba(255,246,200,.8)', 'rgba(255,200,90,0)'); g.fillRect(0, 0, W, H);
    for (const d of [-1, 1]) at(g, 960, 0, [d, 1], 0, g => { rope20(g, [290, 400], [560, 690], t, { w: 46, trem: 1 }); horse(g, 395, 1010, 1.12, t, { stand: 0, brow: -.6, ribbon: 0, rot: -.08, ph: .7, lid: .1 }); });
    ball20(g, 960, 370, 1.05, t, { rot: 0 }); k.eye2(g, 960, 330, 62, t, { gap: 1.9, lid: .5, skin: '#c9773f', look: [.2, .1] }); g.lineCap = 'round'; g.beginPath(); g.arc(1045, 440, 60, .35, 2.1); g.lineWidth = 17; g.strokeStyle = INK; g.stroke();
  });
  st.ov(g => { E.text(g, 'كرة هزمت الخيول!', 960, 960, 225, { rot: -.02, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[64, INK], [30, '#c8402c']] }); }); return st.cv.toDataURL('image/jpeg', q); };
