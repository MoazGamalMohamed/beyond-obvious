// case 8, the picture people click on: Mendeleev slams RESERVED on an empty chair while the elements stare, Yaqzan points at the gap
import { makeKit } from './kit8.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import { tools7 } from './tools7.js'; import { tools8 } from './tools8.js'; import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep8/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); tools(k); tools6(k); tools7(k); tools8(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, D, act, shot3, lin, rad, INK, hide, clear, sKey, sRim, elm, seat } = k; const t = 1.2; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#1f8a88', '#0a2a38'); g.fillRect(0, 0, W, H); k.rays(g, 960, 430, t, ['rgba(255,214,120,.22)', 'rgba(0,0,0,0)'], 18, .2);
    [['Na', 180, 200, 100], ['S', 560, 130, 84], ['Cl', 1370, 130, 90], ['Au', 1760, 210, 104]].forEach(([kd, x, y, r]) => elm(g, x, y, r, t, kd, { limbs: 0, look: [x < 960 ? .8 : -.8, .7], mood: 'scared' }));
    seat(g, 960, 820, 1.72, { col: '#e0602a', c2: '#a83a14', t, glow: 1.2 }); k.qm(g, 960, 330, 1.5, '#ffd23e'); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.6; sRim.color.set('#ffe08a'); sRim.intensity = 2.8;
  for (let i = 0; i < 2; i++) act(D, f, t, { x: 0, z: 0, ry: -.42, lk: [-1.1, 1.3, 2.2], r: [-.5, 1.42, .4, HAND.point], rp: [-1, -.6, 0], l: [.3, 1.0, .06, HAND.fist], lp: [1, 0, -.6], f: { angry: .3, happy: .3, noblink: 1 } });
  shot3(cam(23, [0, 1.42, 2.75], [0, 1.4, 0], .04), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: 610, dy: 70, sh: 1 });
  hide(); for (let i = 0; i < 2; i++) act(Y, f, t, { x: 0, z: 0, ry: .42, lk: [1.1, 1.4, 2.2], l: [.46, 1.42, .5, HAND.point], lp: [.6, -1, -.2], r: [-.3, 1.0, -.05, HAND.fist], rp: [-1, .1, -.8], f: { happy: .2, surprised: .7, aa: .6, noblink: 1 } });
  shot3(cam(23, [.12, 1.34, 2.7], [.16, 1.35, 0], -.04), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: -610, dy: 90, sh: 1 });
  st.ov(g => { E.text(g, 'أين الغائبون؟', 960, 930, 270, { rot: -.03, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[60, INK], [28, '#c8402a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
