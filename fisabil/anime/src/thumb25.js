// case 25, the picture people click on: the Sun herself presses the telegraph key; the operator holds the cut wire
import { makeKit } from './kit25.js'; import { props25 } from './props25.js'; import * as A from './c25a.js'; import * as B from './c25b.js'; import * as C from './c25c.js'; import * as D from './c25d.js';
import * as E from './engine.js'; import { openHand } from './hand.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep25/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props25(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, at, aur25, sunl25, oper25, tele24, line, circ, path13: path, fillBg, glow19: glow, limb } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#7a1e18', '#1c1018'); aur25(g, t, { kd: 'red', y1: 760, a: 1.5 });
    limb(g, [[1200, 470], [960, 480], [780, 545]], '#ffcf5a', 62);
    sunl25(g, 1400, 300, 1.42, t, { look: [-.7, .5], lid: .28, brow: .2, hands: [null, null] });
    at(g, 1080, 690, 1.0, 0, g => tele24(g, 0, 0, 1, t, { bat: 0, strip: 0 }));
    glow(g, 680, 710, 150, '255,240,170', .4); for (let i = 0; i < 9; i++) { const a = -Math.PI * (.08 + .84 * i / 8); line(g, [[690 + Math.cos(a) * 96, 700 + Math.sin(a) * 70], [690 + Math.cos(a) * 160, 700 + Math.sin(a) * 124]], '#fff2b0', 15); }
    openHand(g, 742, 566, 1.25, 1, '#ffcf5a', t, -2.25);
    oper25(g, 350, 300, 1.62, t, { talk: .8, wide: .9, lid: 0, brow: -1, look: [.9, .1], hands: [[-200, 40], [190, 30]] });
    for (const [x, y, c] of [[0, 366, '#c8562c'], [640, 352, '#e8b03c']]) { const e = x ? 1 : -1, X = 350 + e * 312; path(g, g => { g.moveTo(X, y); g.bezierCurveTo(X + e * 70, y + 40, X + e * 30, y + 110, X + e * 100, y + 150); }, null, 40); path(g, g => { g.moveTo(X, y); g.bezierCurveTo(X + e * 70, y + 40, X + e * 30, y + 110, X + e * 100, y + 150); }, null, 21, c); line(g, [[X, y], [X - e * 8, y - 50]], INK, 30); line(g, [[X, y], [X - e * 8, y - 50]], '#e8a04a', 15); }
  });
  st.ov(g => { E.text(g, 'المرسل المجهول', 960, 935, 235, { rot: -.02, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[64, INK], [30, '#8a3416']] }); }); return st.cv.toDataURL('image/jpeg', q); };
