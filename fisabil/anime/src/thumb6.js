// case 6, the picture people click on: a door in a heart, someone peeps out of it, and the doctor who knocked
import { makeKit } from './kit6.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep6/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); tools(k); tools6(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, F, act, tayf, shot3, rays, lin, rad, INK, hide, clear, sKey, sRim, line } = k; const t = 1.17; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#0a4a5a', '#12707a', '#e08a3a'); g.fillRect(0, 0, W, H); rays(g, 830, 470, .1, ['rgba(255,225,140,.30)', 'rgba(255,225,140,0)'], 16, .22); g.fillStyle = rad(g, 830, 470, 60, 800, 'rgba(255,230,150,.95)', 'rgba(255,170,80,0)'); g.fillRect(0, 0, W, H); k.hw(g, 800, 470, 1.42, t, { face: 0 }); k.door(g, 790, 520, 1.42, 1, t, { rot: -.03 }); });
  sKey.color.set('#fff3dc'); sKey.intensity = 2.5; sRim.color.set('#ffd28a'); sRim.intensity = 2.4;
  hide(); tayf(f, t, { pos: [0, 0, 0], ry: .12, sc: 1, m: ['shock'], open: .85, lids: 1.15, pupil: .14, eyes: [[.3, 0], [.3, 0]], arms: [[-2.4, 0, .5], [-1.2, 0, -.9]] });
  shot3(cam(24, [0, .42, 2.25], [0, .36, 0], .03), { alpha: 1, ink: 0, bl: .12, vg: 0 }); st.sticker('#fff', 14, { dx: -170, dy: 0, sh: 1 });
  hide(); for (let i = 0; i < 2; i++) act(F, f, t, { x: 0, z: 0, ry: -.38, lk: [-1.1, 1.45, 2], f: { surprised: .55, happy: .35, aa: .4, noblink: 1 }, r: [-.46, 1.46, .4, HAND.fist], rp: [-1, -.6, 0], l: [.32, 1.0, .1, HAND.fist], lp: [1, 0, -.6] });
  shot3(cam(24, [0, 1.42, 2.65], [0, 1.40, 0], .04), { alpha: 1, ink: 0, bl: .12, vg: 0 }); st.sticker('#fff', 16, { dx: 600, dy: 40, sh: 1 });
  st.ov(g => { E.text(g, 'باب في قلبك!', 900, 930, 260, { rot: -.03, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[60, INK], [28, '#1a5a6a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
