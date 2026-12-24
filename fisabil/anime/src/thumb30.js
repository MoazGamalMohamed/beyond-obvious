// case 30, the picture people click on: a piece of meat in a spy's hat hangs over a street of old Baghdad; a man with a notebook looks up at it
import { makeKit } from './kit30.js'; import { props30 } from './props30.js'; import * as A from './c30a.js'; import * as B from './c30b.js'; import * as C from './c30c.js'; import * as D from './c30d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep30/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props30(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, glow19: glow, rr, line, rays, street30: street, meat30: meat, rz30: rz, flies30: flies } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { street(g, t, { seed: 21 }); g.fillStyle = 'rgba(20,40,60,.28)'; g.fillRect(-20, -20, W + 40, H + 40); rays(g, 1230, 560, t, ['rgba(255,236,160,.22)', 'rgba(0,0,0,0)'], 16, .25); glow(g, 1230, 600, 640, '255,226,140', .55);
    flies(g, 1230, 380, 7, 620, t, 1.7);
    rz(g, 400, 1130, 2.25, t, { look: [.9, -.5], wide: .6, brow: -.25, note: 0, hands: [[-120, -190], [215, -330]] });
    meat(g, 1250, 60, 1.75, t, { string: 200, spec: 1, hat: 1, laugh: 0, hands: [[-215, 345], [235, 90]], sw: .06, look: [-.6, .1] });
    rr(g, -40, 812, W + 80, 400, 0, '#1a1420', 0);
    E.text(g, 'هذا اللحم جاسوس!', 960, 936, 232, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[62, INK], [28, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
