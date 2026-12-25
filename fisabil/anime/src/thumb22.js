// case 22, the picture people click on: on one pan the shocked Earth, on the other a grain of sand; the shy scientist hides behind his curtain
import { makeKit } from './kit22.js'; import { props22 } from './props22.js'; import * as A from './c22a.js'; import * as B from './c22b.js'; import * as C from './c22c.js'; import * as D from './c22d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep22/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props22(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, lin, rad, INK, rays, at, earth21, cav22, wire22, sand22, rr, line, circ, el, poly } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#1f7f80', '#f2b45a'); g.fillRect(0, 0, W, H); rays(g, 1290, 400, t, ['rgba(255,250,210,.3)', 'rgba(0,0,0,0)'], 20, 0); g.fillStyle = rad(g, 1290, 420, 60, 760, 'rgba(255,240,180,.75)', 'rgba(255,220,140,0)'); g.fillRect(0, 0, W, H);
    // the shy man looks around the curtain
    cav22(g, 470, 420, 1.5, t, { talk: 0, look: [.95, .1], wide: .7, brow: -.6, lid: 0, hands: [[-124, 180], [150, 168]] });
    const cu = 330; g.save(); g.beginPath(); g.moveTo(-20, -20); g.lineTo(cu, -20); for (let y = 0; y <= 1100; y += 40) g.lineTo(cu + 22 * Math.sin(y * .018), y); g.lineTo(-20, 1100); g.closePath(); g.fillStyle = lin(g, 0, 0, cu, 0, '#0f5a4c', '#1f8f74'); g.fill(); g.lineWidth = 16; g.strokeStyle = INK; g.stroke(); g.clip();
    for (let i = 0; i < 5; i++) { g.lineWidth = 12; g.strokeStyle = 'rgba(8,50,44,.55)'; g.beginPath(); for (let y = -20; y <= 1100; y += 40) g.lineTo(40 + i * 66 + 14 * Math.sin(y * .018 + i), y); g.stroke(); } g.restore();
    // a balance with its pans on top of the beam: the Earth and a grain of sand
    rr(g, 1150, 800, 320, 60, 20, '#e8b03c', 17); rr(g, 1290, 660, 44, 150, 12, '#e8b03c', 16); const bm = [[985, 646], [1640, 676]]; line(g, bm, INK, 60); line(g, bm, '#ffd76a', 32); circ(g, 1312, 661, 40, '#fff0b8', 15);
    for (const [x, y, w] of [[985, 646, 150], [1640, 676, 210]]) { rr(g, x - 18, y - 70, 36, 78, 8, '#e8b03c', 13); g.beginPath(); g.ellipse(x, y - 116, w, 60, 0, 0, Math.PI); g.closePath(); g.fillStyle = '#e8b03c'; g.fill(); g.lineWidth = 16; g.strokeStyle = INK; g.stroke(); }
    earth21(g, 1640, 312, .84, t, { talk: .9, look: [-.95, .3], wide: 1, lid: 0, brow: -.8, cloud: 0 });
    at(g, 985, 460, .66, 0, g => sand22(g, 0, 0, 1, t, {}));
  });
  st.ov(g => { E.text(g, 'وزن الأرض بهمسة!', 960, 920, 215, { rot: -.02, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[64, INK], [30, '#1f6a6a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
