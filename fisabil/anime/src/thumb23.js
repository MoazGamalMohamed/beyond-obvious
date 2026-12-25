// case 23, the picture people click on: a woman with a golden ear trumpet listens to the open Earth, and a shining iron heart looks back at her
import { makeKit } from './kit23.js'; import { props23 } from './props23.js'; import * as A from './c23a.js'; import * as B from './c23b.js'; import * as C from './c23c.js'; import * as D from './c23d.js';
import * as E from './engine.js';
const { W, H } = E, PI = Math.PI;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep23/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props23(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, lin, rad, INK, rays, at, slice23, nuc23, inge23, line, circ, el, poly } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#14606a', '#0c2a3a'); g.fillRect(0, 0, W, H); rays(g, 1330, 420, t, ['rgba(255,236,170,.2)', 'rgba(0,0,0,0)'], 20, 0); g.fillStyle = rad(g, 1330, 420, 60, 820, 'rgba(255,214,120,.6)', 'rgba(255,200,110,0)'); g.fillRect(0, 0, W, H);
    slice23(g, 1360, 410, 500, t, { core: 1 }); g.fillStyle = rad(g, 1360, 410, 60, 420, 'rgba(255,250,200,.85)', 'rgba(255,230,140,0)'); g.fillRect(0, 0, W, H); nuc23(g, 1360, 410, 1.12, t, { talk: .75, look: [-.9, -.05], lid: 0, wide: .7, brow: -.7 });
    inge23(g, 440, 420, 1.62, t, { talk: .35, look: [.95, 0], wide: .9, lid: 0, brow: -.7, up: 1, hands: [[-170, 230], [205, 40]] });
    at(g, 790, 400, 1, .02, g => { poly(g, [[270, -190], [270, 190], [-70, 50], [-190, 36], [-190, -20], [-70, -44]], '#e8b03c', INK, 22); el(g, 270, 0, 56, 192, '#8a5a1c', 18); poly(g, [[-60, -26], [200, -120], [200, -80], [-60, -6]], 'rgba(255,246,190,.55)'); }); k.grip23(g, 772, 478, 1, 62, PI * 1.06);
  });
  st.ov(g => { E.text(g, 'سمعت قلب الأرض!', 960, 930, 225, { rot: -.02, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[64, INK], [30, '#8a3416']] }); }); return st.cv.toDataURL('image/jpeg', q); };
