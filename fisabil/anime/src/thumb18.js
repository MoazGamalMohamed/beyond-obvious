// case 18, the picture people click on: a copper elephant with a tower, a thief's hand gone with half of the hour, and the detective who cannot believe it
import { makeKit } from './kit18.js'; import { props18 } from './props18.js'; import * as A from './c18a.js'; import * as B from './c18b.js'; import * as C from './c18c.js'; import * as D from './c18d.js';
import * as E from './engine.js';
const { W, H, cam, HAND } = E; const PI = Math.PI;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep18/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props18(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, act, shot3, lin, rad, INK, hide, clear, sKey, sRim, el, circ, rays, line, zc, hour18, limb, path13, at } = k; const t = 2.1; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#1c7a80', '#062630'); g.fillRect(0, 0, W, H); rays(g, 1120, 430, t, ['rgba(255,232,150,.28)', 'rgba(0,0,0,0)'], 18, 0); g.fillStyle = rad(g, 1120, 430, 60, 820, 'rgba(255,214,120,.8)', 'rgba(255,170,80,0)'); g.fillRect(0, 0, W, H);
    zc(g, 40, -560, 1.02, t, { talk: .5, lid: 0, wide: .5, look: [.9, .1], bird: 1, hand: 1, dr: 0, ball: 0 }, 1010, 420);
    // the stolen half runs away in a gloved hand
    hour18(g, 1590, 420, 235, t, { a0: -PI / 2, a1: PI / 2, rot: .5, face: { x: 84, y: -60, look: [-1, .2], e: .6, sad: 1, lid: 0, gap: 1.35, wide: .6 } });
    limb(g, [[2080, 1000], [1910, 850], [1762, 716]], '#22384a', 120); el(g, 1740, 694, 92, 74, '#f0b83c', 20, .6); for (let i = 0; i < 4; i++) limb(g, [[1704 - i * 4, 642 + i * 34], [1628 - i * 4, 630 + i * 38]], '#f0b83c', 38); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.3; sRim.color.set('#9af0e0'); sRim.intensity = 2.8;
  for (let i = 0; i < 24; i++) { E.LIFE.on = true; E.LIFE.frame(f + i, t + i / 24, 0); act(Y, f + i, t + i / 24, { x: -.68, z: .15, ry: .42, lk: [.8, 1.4, 2.6], r: [-.38, 1.16, .34, HAND.open], rp: k.RP, l: [.38, 1.18, .36, HAND.open], lp: k.LP, f: { surprised: .75, Surprised: 0, aa: .3, noblink: 1 } }); }
  shot3(cam(24, [0, 1.38, 3], [0, 1.33, 0], .02), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { sh: 1 });
  st.ov(g => { E.text(g, 'سرقوا نصف ساعة!', 960, 965, 220, { rot: -.025, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[62, INK], [29, '#c8402c']] }); }); return st.cv.toDataURL('image/jpeg', q); };
