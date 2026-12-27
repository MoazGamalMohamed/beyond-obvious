// case 2, the picture people click on: the whole sky whispers, and a very shocked pigeon is accused
import { makeKit } from './kit2.js'; import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep2/' + tl)).json(); window.K0 = await makeKit(sc, TL); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, P, act, tayf, shoulder, shot3, rays, lin, rad, poly, INK, hide, clear, sKey, sRim } = k; const t = 1.2; hide(); clear();
  const arcs = (g, x, y, a, n, r0, c) => { for (let i = 0; i < n; i++) { g.strokeStyle = c; g.globalAlpha = 1 - i / n * .7; g.lineWidth = 20 - i * 2; g.lineCap = 'round'; g.beginPath(); g.arc(x, y, r0 + i * 52, a - .5, a + .5); g.stroke(); } g.globalAlpha = 1; };
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#0a2a9a', '#1a6ad0', '#3ad0d8'); g.fillRect(0, 0, W, H); rays(g, 1270, 600, .3, ['rgba(110,225,255,.30)', 'rgba(110,225,255,0)'], 14, .2); g.fillStyle = rad(g, 1270, 560, 40, 640, 'rgba(255,240,170,1)', 'rgba(255,190,70,0)'); g.fillRect(0, 0, W, H); arcs(g, 1900, 40, 2.45, 5, 120, '#fff6c8'); arcs(g, 700, 30, 1.2, 4, 90, '#fff6c8'); arcs(g, 1890, 980, 3.7, 4, 90, '#fff6c8'); });
  sKey.color.set('#fff2d8'); sKey.intensity = 2.5; sRim.color.set('#ff9a4a'); sRim.intensity = 2.6;
  P[0].pose(t, { pos: [.52, .74, 0], ry: -.42, sc: 4.6, up: 1.15, lids: .02, pupil: .62, look: [-.35, .05], bob: 0, coo: 1, head: [0, -.15, .06] }); shot3(cam(28, [0, 1.3, 3.2], [0, 1.3, 0]), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: 0, dy: 40, sh: 1 });
  hide(); for (let i = 0; i < 2; i++) { act(Y, f, t, { x: 0, z: 0, ry: .5, at: [1.4, 1.4, 1.2], l: [.44, 1.42, .5, HAND.point], lp: [.6, -1, -.2], r: [-.3, .96, -.05, HAND.fist], rp: [-1, .1, -.8], sp: [.12, .1, -.04], f: { angry: .7, happy: .25, noblink: 1 } }); Y.settle(18); }
  shot3(cam(23, [.12, 1.32, 2.6], [.16, 1.33, 0], -.04), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: -520, dy: 70, sh: 1 });
  hide(); tayf(f, t, { pos: [0, .9, 0], ry: -.55, sc: 1.75, m: ['shock'], open: .75, pupil: .14, arms: [[-2.4, 0, .5], [-2.4, 0, -.5]] }); shot3(cam(30, [0, 1.25, 3.2], [0, 1.25, 0], .05), { alpha: 1, ink: 0, bl: .1, vg: 0 }); st.sticker('#fff', 14, { dx: 700, dy: 130, sh: 1 });
  st.ov(g => { E.text(g, 'حمامة متهمة!', 1010, 905, 300, { rot: -.03, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[64, INK], [30, '#d8392e']] }); }); return st.cv.toDataURL('image/jpeg', q); };
