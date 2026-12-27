// case 4, the picture people click on: a drawer bursts open in the dark, the stone inside has taken its own picture
import { makeKit, finish } from './kit4.js'; import * as E from './engine.js'; import * as A from './c4a.js'; import * as B from './c4b.js'; import * as D from './c4c.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep4/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); A.build(k); B.build(k); D.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, BQ, act, tayf, shot3, rays, lin, rad, INK, hide, clear, sKey, sRim, rr, line } = k; const t = 1.2; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#04102e', '#0a2a4a', '#123c50'); g.fillRect(0, 0, W, H); rays(g, 980, 560, .1, ['rgba(200,255,110,.26)', 'rgba(200,255,110,0)'], 16, .22); g.fillStyle = rad(g, 980, 540, 60, 760, 'rgba(225,255,150,.95)', 'rgba(140,230,110,0)'); g.fillRect(0, 0, W, H);
    /* the chest and its open drawer */ rr(g, 470, 700, 1020, 500, 26, '#7a4226', 20); for (const X of [0, 1]) line(g, [[500, 730 + X * 6], [1460, 730 + X * 6]], 'rgba(255,200,130,.25)', 6); rr(g, 540, 640, 880, 120, 14, '#1c0c1a', 18);
    k.pic(g, 1210, 330, 420, 1, .14, { frame: '#f0b13c' });
    k.ura(g, 860, 480, 178, t, { mood: 'grin', look: [.5, -.4], mask: 1, arms: 1 });
    rr(g, 500, 690, 960, 330, 22, '#a85e32', 20); rr(g, 548, 736, 864, 238, 16, null, 9, 'rgba(60,20,30,.5)'); k.circ ? k.circ(g, 980, 790, 34, '#f0b13c', 13) : 0; });
  sKey.color.set('#f4ffd8'); sKey.intensity = 2.2; sRim.color.set('#c8ff8a'); sRim.intensity = 3;
  for (let i = 0; i < 2; i++) { act(BQ, f, t, { x: 0, z: 0, ry: -.3, lk: [-.9, 1.5, 2], f: { surprised: 1, aa: .7, noblink: 1 }, r: [-.42, 1.5, .34, HAND.open], rp: [-1, -.4, .2], l: [.34, 1.52, .3, HAND.open], lp: [1, -.5, .2] }); BQ.settle && BQ.settle(18); }
  shot3(cam(24, [0, 1.40, 2.6], [0, 1.38, 0], .05), { alpha: 1, ink: 0, bl: .12, vg: 0 }); st.sticker('#fff', 16, { dx: 700, dy: 40, sh: 1 });
  hide(); tayf(f, t, { pos: [0, 0, 0], ry: .45, sc: 1, m: ['shock'], open: .9, lids: 1.15, pupil: .12, eyes: [[.3, .1], [.3, .1]], arms: [[-2.6, 0, .6], [-2.6, 0, -.6]] });
  shot3(cam(24, [0, .42, 2.15], [0, .36, 0], -.05), { alpha: 1, ink: 0, bl: .12, vg: 0 }); st.sticker('#fff', 16, { dx: -640, dy: -10, sh: 1 });
  st.ov(g => { E.text(g, 'صورة بلا كاميرا!', 960, 930, 225, { rot: -.03, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[60, INK], [28, '#c8402a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
