// case 5, the picture people click on: a planet pulled by something in the dark, and the pencil that points at it
import { makeKit } from './kit5.js'; import { tools } from './tools5.js'; import * as E from './engine.js'; import * as A from './c5a.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep5/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); tools(k); A.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, act, shot3, rays, lin, rad, INK, hide, clear, sKey, sRim, rr, line, pla, hid, rope, road } = k; const t = 1.2; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#0a1440', '#1a2f7a', '#2a5a9a'); g.fillRect(0, 0, W, H); rays(g, 1330, 380, .1, ['rgba(120,170,255,.20)', 'rgba(120,170,255,0)'], 16, .22); const R = k.rng ? k.rng(5) : (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })(); for (let i = 0; i < 120; i++) { g.beginPath(); g.arc(W * R(), 900 * R(), 2 + 4 * R(), 0, 7); g.fillStyle = `rgba(255,250,220,${.4 + .6 * R()})`; g.fill(); }
    g.save(); g.setLineDash([44, 34]); g.lineWidth = 14; g.strokeStyle = 'rgba(255,225,130,.8)'; g.beginPath(); g.ellipse(960, 1240, 1300, 900, 0, 0, 7); g.stroke(); g.restore();
    rope(g, [960, 380], [1330, 330], 40, t, {}); pla(g, 800, 370, 200, t, { kind: 'ura', mood: 'scared', look: [.9, -.2], run: 0, limbs: 1, glow: .8, rot: .16 }); hid(g, 1420, 330, 225, t, { look: [-.8, .3], mood: 'smug', a: 1, hands: [[-1.1, .1], null] }); });
  sKey.color.set('#fff6e0'); sKey.intensity = 2.6; sRim.color.set('#9ac8ff'); sRim.intensity = 2.4;
  for (let i = 0; i < 2; i++) { act(k.LV, f, t, { x: 0, z: 0, ry: .4, lk: [1.2, 1.9, 1.6], f: { happy: .4, surprised: .2, aa: .35, noblink: 1 }, l: [.46, 1.40, .4, HAND.point], lp: [.7, -1, -.1], r: [-.3, .98, 0, HAND.fist], rp: [-1, .1, -.8] }); }
  shot3(cam(24, [.1, 1.36, 2.7], [.14, 1.36, 0], -.05), { alpha: 1, ink: 0, bl: .12, vg: 0 }); st.sticker('#fff', 16, { dx: -680, dy: 130, sh: 1 });
  st.ov(g => { E.text(g, 'من يشدّ الكوكب؟', 1010, 925, 230, { rot: -.03, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[60, INK], [28, '#c8402a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
