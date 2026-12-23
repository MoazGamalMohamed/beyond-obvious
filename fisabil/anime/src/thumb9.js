// case 9, the picture people click on: the monkey slurps the last strings, the bald oud cries, Yaqzan points at the culprit
import { makeKit } from './kit9.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import { tools7 } from './tools7.js'; import { tools8 } from './tools8.js'; import { tools9 } from './tools9.js'; import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep9/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); tools(k); tools6(k); tools7(k); tools8(k); tools9(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, act, shot3, lin, INK, hide, clear, sKey, sRim, monkey, oud, line } = k; const t = 2.1; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#1f8a88', '#0a2a38'); g.fillRect(0, 0, W, H); k.rays(g, 1010, 420, t, ['rgba(255,214,120,.24)', 'rgba(0,0,0,0)'], 18, .2);
    oud(g, 380, 430, 1.5, t, { sad: 1, tears: 1, lid: 0, wide: 1, look: [.8, .1], rot: -.12, legs: 0, brow: -.6 });
    monkey(g, 1010, 470, 1.62, t, { chew: 1, look: [.8, .1], wide: .5, hands: [[-128, 60], [128, 60]], sit: 1 });
    const M = []; for (let i = 0; i < 5; i++) { const P = []; for (let j = 0; j <= 40; j++) { const v = j / 40; P.push([1010 + (i - 2) * (7 + 62 * v ** .7) + 17 * Math.sin(v * 9 + i * 1.9) * v ** .5, 512 + 300 * v]); } M.push(P); } M.forEach(P => line(g, P, INK, 30)); M.forEach(P => line(g, P, '#fff3d4', 15)); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.6; sRim.color.set('#ffe08a'); sRim.intensity = 2.8;
  for (let i = 0; i < 2; i++) act(Y, f, t, { x: 0, z: 0, ry: -.45, lk: [-1.2, 1.3, 2.2], r: [-.5, 1.4, .44, HAND.point], rp: [-1, -.6, 0], l: [.3, 1.0, .02, HAND.fist], lp: [1, 0, -.7], f: { surprised: .7, aa: .5, noblink: 1 } });
  shot3(cam(23, [.0, 1.36, 2.7], [0, 1.36, 0], .04), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: 745, dy: 95, sh: 1 });
  st.ov(g => { E.text(g, 'من أكل الأوتار؟', 960, 930, 250, { rot: -.03, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[58, INK], [27, '#c8402a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
