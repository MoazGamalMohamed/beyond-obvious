// case 33, the picture people click on: the wind blows, everything flies away, only one sleepy cloud among the stars does not move; the globe is shocked
import { makeKit } from './kit33.js'; import { props33 } from './props33.js'; import * as A from './c33a.js'; import * as B from './c33b.js'; import * as C from './c33c.js'; import * as D from './c33d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep33/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props33(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, glow19: glow, rr, gal33: gal, glo33: glo, nsky33: nsky, puff33: puff, circ, at, line, star8 } = k; const t = 2.2; k.hide(); k.clear();
  st.ov(g => { nsky(g, t, 5, {}); glow(g, 1330, 390, 620, '150,190,240', .16);
    for (const [y, x, l] of [[120, 640, 330], [250, 820, 200], [560, 700, 330], [690, 900, 260], [100, 1500, 300], [660, 1500, 330]]) line(g, [[x, y], [x + l * .5, y - 16], [x + l, y + 4]], 'rgba(230,242,255,.85)', 17);
    gal(g, 1330, 390, 1.3, t, { talk: 0, m: 0, lid: .5, look: [-.5, .2] });
    circ(g, 1330, 390, 366, null, 24, '#ffd04a');
    glo(g, 440, 420, 1.38, t, { talk: .9, wide: .9, brow: -.6, lid: 0, look: [.8, -.1], stand: 0, hands: [[-330, -60], [340, -90]] });
    rr(g, -40, 812, W + 80, 400, 0, '#0c1428', 0);
    E.text(g, 'من أوقف الغيمة؟', 960, 918, 196, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
