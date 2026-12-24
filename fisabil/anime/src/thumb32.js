// case 32, the picture people click on: a spotted kernel looks at its own spots, and the jumper leaps out of the cob behind it
import { makeKit } from './kit32.js'; import { props32 } from './props32.js'; import * as A from './c32a.js'; import * as B from './c32b.js'; import * as C from './c32c.js'; import * as D from './c32d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep32/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props32(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, glow19: glow, rr, rays, ker32: ker, jmp32: jmp, cob32: cob, fillBg, circ, at, line } = k; const t = 2.2; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#1f7a74', '#0c2c34'); rays(g, 1250, 380, t, ['rgba(255,236,170,.2)', 'rgba(0,0,0,0)'], 16, .25); glow(g, 1250, 380, 760, '255,200,90', .6);
    at(g, 1330, 640, 1.75, -.12, g => cob(g, 0, 0, 1, t, { sp: .9, husk: 0 }));
    for (const [x0, y0, x1, y1] of [[1290, 560, 1330, 420], [1400, 540, 1450, 430], [1510, 560, 1580, 450]]) line(g, [[x0, y0], [x1, y1]], '#fff0b8', 20);
    jmp(g, 1440, 270, 1.75, t, { talk: 0, mode: 'jump', j: 1, laugh: 1, look: [-.7, .2], hands: [[-200, -90], [200, -120]] });
    ker(g, 520, 440, 1.75, t, { talk: .8, wide: .8, brow: -.6, look: [.7, -.4], sp: 1, seed: 1, hands: [[-240, 10], [250, -70]] });
    rr(g, -40, 812, W + 80, 400, 0, '#0e1a20', 0);
    E.text(g, 'من رشّ الذرة؟', 960, 918, 200, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
