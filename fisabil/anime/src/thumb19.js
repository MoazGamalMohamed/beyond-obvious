// case 19, the picture people click on: a dish as big as the picture, the mould in a gangster's hat with its hands up, the gold germs fleeing, and the detective behind his lens
import { makeKit } from './kit19.js'; import { props19 } from './props19.js'; import * as A from './c19a.js'; import * as B from './c19b.js'; import * as C from './c19c.js'; import * as D from './c19d.js';
import * as E from './engine.js';
const { W, H, cam, HAND } = E; const PI = Math.PI;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep19/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props19(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, act, shot3, lin, rad, INK, hide, clear, sKey, sRim, el, circ, rays, line, mould19, mini19, hat19, limb, at, spot } = k; const t = 2.1; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#1f8a6a', '#06241f'); g.fillRect(0, 0, W, H); rays(g, 1240, 430, t, ['rgba(210,255,200,.24)', 'rgba(0,0,0,0)'], 18, 0); g.fillStyle = rad(g, 1560, 300, 60, 900, 'rgba(255,236,160,.45)', 'rgba(255,200,90,0)'); g.fillRect(0, 0, W, H);
    // the dish, seen a little from above
    el(g, 1240, 760, 760, 200, '#dff4ea', 24); el(g, 1240, 742, 700, 170, rad(g, 1240, 742, 60, 700, '#fff0c0', '#f0c070'), 14);
    for (const [x, y, r, s] of [[620, 690, 84, 1], [720, 800, 92, 2], [1650, 742, 78, 3], [1800, 772, 96, 4]]) mini19(g, x, y, r, t, s, { scared: 1, look: x < 1240 ? 1 : -1 });
    mould19(g, 1240, 450, 1.72, t, { lid: .2, wide: .3, look: [-.9, .1], brow: .5, arms: [[-330, 30], [330, -40]] }); hat19(g, 1240, 176, 1.75, -.07); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.3; sRim.color.set('#9af0e0'); sRim.intensity = 2.8;
  for (let i = 0; i < 24; i++) { E.LIFE.on = true; E.LIFE.frame(f + i, t + i / 24, 0); act(Y, f + i, t + i / 24, { x: -.66, z: .2, ry: .42, lk: [.8, 1.42, 2.6], sp: [.08, 0, 0], r: [-.38, 1.14, .34, HAND.open], rp: k.RP, l: [.36, 1.18, .36, HAND.open], lp: k.LP, f: { surprised: .7, Surprised: 0, aa: .3, noblink: 1 } }); }
  shot3(cam(24, [0, 1.38, 3], [0, 1.33, 0], .02), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { sh: 1 });
  st.ov(g => { E.text(g, 'جريمة في صحن!', 960, 925, 240, { rot: -.025, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[64, INK], [30, '#c8402c']] }); }); return st.cv.toDataURL('image/jpeg', q); };
