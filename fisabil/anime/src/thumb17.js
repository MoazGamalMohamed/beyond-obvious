// case 17, the picture people click on: a frog dances on a dinner plate, sparks shoot out of it, and the detective cannot believe it
import { makeKit } from './kit17.js'; import { props17 } from './props17.js'; import * as A from './c17a.js'; import * as B from './c17b.js'; import * as C from './c17c.js'; import * as D from './c17d.js';
import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep17/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props17(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, act, shot3, lin, rad, INK, hide, clear, sKey, sRim, el, circ, zap, frog17, star8, rays, line } = k; const t = 2.1; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#1c7a80', '#062630'); g.fillRect(0, 0, W, H); rays(g, 1290, 500, t, ['rgba(255,232,150,.3)', 'rgba(0,0,0,0)'], 18, 0); g.fillStyle = rad(g, 1290, 470, 60, 760, 'rgba(255,226,130,.75)', 'rgba(255,200,90,0)'); g.fillRect(0, 0, W, H);
    for (const [p, q2, s] of [[[1560, 240], [1890, 60], 2], [[1620, 520], [1920, 560], 3], [[960, 520], [800, 200], 5]]) { const L = [...Array(9)].map((_, i) => { const v = i / 8, z = (i % 2 ? 1 : -1) * (i && i < 8 ? 34 + 13 * ((i * s) % 3) : 0), a = Math.atan2(q2[1] - p[1], q2[0] - p[0]) + 1.57; return [p[0] + (q2[0] - p[0]) * v + z * Math.cos(a), p[1] + (q2[1] - p[1]) * v + z * Math.sin(a)]; }); line(g, L, INK, 40); line(g, L, '#7af0e0', 24); line(g, L, '#f4fffb', 10); }
    el(g, 1290, 790, 520, 92, '#f8fcf6', 20); el(g, 1290, 782, 380, 58, null, 10, 0, '#4a9a94'); frog17(g, 1290, 455, 1.38, t, { pose: 'disco', talk: .9, happy: 1, lid: 0, wide: .3, sh: 0, look: [-.4, .1] }); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.3; sRim.color.set('#9af0e0'); sRim.intensity = 2.8;
  for (let i = 0; i < 2; i++) act(Y, f, t, { x: -.6, z: .15, ry: .42, lk: [.8, 1.4, 2.6], r: [-.3, 1.42, .2, HAND.open], rp: k.RP, l: [.26, 1.36, .28, HAND.open], lp: k.LP, f: { surprised: .8, Surprised: .8, oh: .55, noblink: 1 } });
  shot3(cam(24, [0, 1.38, 3], [0, 1.33, 0], .02), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { sh: 1 });
  st.ov(g => { E.text(g, 'ضفدع ميّت يرقص!', 960, 965, 215, { rot: -.025, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[62, INK], [29, '#c8402c']] }); }); return st.cv.toDataURL('image/jpeg', q); };
