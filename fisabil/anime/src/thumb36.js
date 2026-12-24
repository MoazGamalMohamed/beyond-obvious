// case 36, the picture people click on: Abbas falls backwards out of the sky, behind him the outline of the thing that is missing; the stork captain has seen everything
import { makeKit } from './kit36.js'; import { props36 } from './props36.js'; import * as A from './c36a.js'; import * as B from './c36b.js'; import * as C from './c36c.js'; import * as D from './c36d.js'; import * as F from './c36e.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep36/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props36(k); for (const m of [A, B, C, D, F]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, glow19: glow, rr, ab36: ab, lq36: lq, fea36: fea, cloud, fillBg, rays, hill36: hill } = k; const t = 2.2; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#2e9cb0', '#fdf0c8'); rays(g, 760, 420, .3, ['rgba(255,248,210,.3)', 'rgba(0,0,0,0)'], 16, 0); glow(g, 760, 430, 760, '255,240,190', .55); if (cloud) { cloud(g, 180, 130, 1.1, '#fffaf0'); cloud(g, 1250, 110, .9, '#fffaf0'); }
    ab(g, 750, 290, .97, t, { talk: 1, rot: -.1, fl: .5, legs: 0, look: [.1, .7], brow: -1, wide: 1, lid: 0 });
    g.save(); g.setLineDash([34, 24]); g.beginPath(); g.moveTo(760, 580); g.lineTo(560, 690); g.quadraticCurveTo(800, 800, 1000, 650); g.closePath(); g.lineJoin = 'round'; g.lineWidth = 36; g.strokeStyle = INK; g.stroke(); g.lineWidth = 19; g.strokeStyle = '#ffd24a'; g.fillStyle = 'rgba(255,248,220,.6)'; g.fill(); g.stroke(); g.restore();
    lq(g, 1660, 470, .84, t, { talk: .5, dir: -1, look: [.8, .3], wide: .5, lid: 0 });
    for (const [x, y, r] of [[420, 690, .5], [1290, 700, -.7], [230, 640, -.4]]) fea(g, x, y, 130, 44, r, x % 40 ? '#b87c48' : '#96643a');
    g.beginPath(); g.moveTo(-60, 1200); g.lineTo(-60, 830); g.quadraticCurveTo(960, 760, 1980, 830); g.lineTo(1980, 1200); g.closePath(); g.fillStyle = '#2a4a24'; g.fill();
    E.text(g, 'من أفسد الهبوط؟', 960, 925, 200, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
