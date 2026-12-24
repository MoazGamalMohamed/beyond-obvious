// case 16, the picture people click on: a small girl with a hammer, and an eye as big as she is, awake inside the rock
import { makeKit } from './kit16.js'; import { props16 } from './props16.js'; import * as A from './c16a.js'; import * as B from './c16b.js'; import * as C from './c16c.js'; import * as D from './c16d.js';
import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep16/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props16(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Mr, mary, shot3, lin, rad, INK, hide, clear, sKey, sRim, path13, ich, poly, line, circ } = k; const t = 2.1; hide(); clear(); k.bronze(false);
  const hole = g => { g.moveTo(640, 1130); g.lineTo(600, 800); g.lineTo(700, 640); g.lineTo(610, 470); g.lineTo(760, 330); g.lineTo(730, 170); g.lineTo(930, 120); g.lineTo(1040, 30); g.lineTo(1290, 80); g.lineTo(1480, 20); g.lineTo(1690, 110); g.lineTo(1960, 60); g.lineTo(1960, 1130); g.closePath(); };
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#8fa6ac', '#4a626c'); g.fillRect(0, 0, W, H); for (let i = 0; i < 8; i++) path13(g, g => { const Y = 40 + i * 145; g.moveTo(-40, Y); for (let u = -40; u <= 1980; u += 60) g.lineTo(u, Y + 14 * Math.sin(u / 170 + i * 1.4)); }, null, i % 2 ? 46 : 30, i % 2 ? '#e8d8b0' : '#6f8892');
    path13(g, hole, '#0c3440', 26); g.save(); g.beginPath(); hole(g); g.clip(); g.fillStyle = rad(g, 1180, 400, 40, 900, 'rgba(70,190,180,.75)', 'rgba(8,36,46,0)'); g.fillRect(0, 0, W, H); ich(g, 1745, 455, 1.32, t, { talk: .9, look: [-.8, .25], wide: 1, lid: 0, sw: 0 }); g.restore();
    for (const [a, b, c, d] of [[610, 470, 470, 420], [470, 420, 380, 470], [600, 800, 480, 850], [730, 170, 600, 90], [600, 90, 520, 110]]) line(g, [[a, b], [c, d]], INK, 16); k.ham16(g, 158, 205, 1.05, -.1); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.8; sRim.color.set('#9af0e0'); sRim.intensity = 2.8;
  for (let i = 0; i < 2; i++) mary(f, t, { x: -.8, z: .1, ry: .5, lk: [1, 1.5, 2.4], r: [-.3, 1.36, .2, HAND.grip], rp: k.RP, l: [.17, 1.02, .3, HAND.open], lp: k.LP, f: { surprised: .8, Surprised: .8, oh: .55, noblink: 1 } });
  shot3(cam(27, [0, 1.12, 3], [0, 1.07, 0], .02), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { sh: 1 });
  st.ov(g => { E.text(g, 'من النائم في الجبل؟', 960, 945, 205, { rot: -.025, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[62, INK], [29, '#c8402c']] }); }); return st.cv.toDataURL('image/jpeg', q); };
