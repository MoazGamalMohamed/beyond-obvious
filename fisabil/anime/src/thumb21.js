// case 21, the picture people click on: a mountain and a man on its head hold a measuring tape around the shocked Earth
import { makeKit } from './kit21.js'; import { props21 } from './props21.js'; import * as A from './c21a.js'; import * as B from './c21b.js'; import * as C from './c21c.js'; import * as D from './c21d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep21/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props21(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, lin, rad, INK, rays, at, earth21, mount21, bir21, tape21 } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#2aa0a8', '#ffd98a'); g.fillRect(0, 0, W, H); rays(g, 1330, 430, t, ['rgba(255,250,210,.4)', 'rgba(0,0,0,0)'], 20, 0); g.fillStyle = rad(g, 1330, 430, 60, 760, 'rgba(255,246,200,.8)', 'rgba(255,220,140,0)'); g.fillRect(0, 0, W, H);
    mount21(g, 420, 1010, .74, t, { look: [.9, -.3], lid: .1, wide: .4, hat: 0 });
    earth21(g, 1360, 420, 1.42, t, { look: [-.9, -.1], wide: .8, lid: 0, brow: -.6, cloud: 0 });
    const P = [...Array(31)].map((_, i) => { const a = Math.PI - .02 - i / 30 * (Math.PI - .04); return [1360 + 440 * Math.cos(a), 545 + 130 * Math.sin(a)]; }); P.unshift([574, 372], [612, 306], [722, 366], [834, 470]); tape21(g, P, 56);
    bir21(g, 440, 190, .84, t, { look: [.9, .3], wind: 1, legs: 0, hands: [[-150, 170], [205, 138, 'hold']] });
  });
  st.ov(g => { E.text(g, 'قاس الأرض وهو واقف!', 960, 950, 205, { rot: -.02, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[64, INK], [30, '#1f6a6a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
