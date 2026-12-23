// case 13, the picture people click on: a closed flask full of worms, the fly behind it caught by the light, Yaqzan points at her
import { makeKit } from './kit13.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import { tools7 } from './tools7.js'; import { tools8 } from './tools8.js'; import { tools12 } from './tools12.js'; import { tools13 } from './tools13.js'; import * as A from './c13a.js'; import * as B2 from './c13b.js'; import * as C2 from './c13c.js'; import * as D2 from './c13d.js'; import * as E2 from './c13e.js'; import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep13/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); tools(k); tools6(k); tools7(k); tools8(k); tools12(k); tools13(k); for (const m of [A, B2, C2, D2, E2]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, act, shot3, lin, INK, hide, clear, sKey, sRim, rays, flask, fly2, poly, worm, at } = k; const t = 2.1; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#2f9a78', '#0c3a34'); g.fillRect(0, 0, W, H); rays(g, 1200, 460, t, ['rgba(255,244,190,.34)', 'rgba(0,0,0,0)'], 22, .2); poly(g, [[1500, -40], [1700, -40], [1960, 1100], [1240, 1100]], 'rgba(255,240,170,.28)');
    at(g, 1010, 520, 1.42, -.03, g => flask(g, 0, 0, 1, t, { kind: 0, worms: 9 })); fly2(g, 1610, 400, 2.5, t, { face: 1, look: [-.8, .1], m: .7 }); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.8; sRim.color.set('#ffe08a'); sRim.intensity = 2.8;
  for (let i = 0; i < 2; i++) act(Y, f, t, { x: -.98, z: 0, ry: .42, lk: [.6, 1.4, 3], r: [-1.16, 1.02, .16, HAND.fist], rp: [-1, 0, 0], l: [-.44, 1.5, .4, HAND.point], lp: [1, -.6, 0], f: { surprised: .5, noblink: 1 } });
  shot3(cam(23, [0, 1.34, 2.7], [0, 1.32, 0], .02), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { sh: 1 });
  st.ov(g => { E.text(g, 'من صنع الدود؟', 1130, 920, 270, { rot: -.025, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[62, INK], [29, '#1f6a54']] }); }); return st.cv.toDataURL('image/jpeg', q); };
