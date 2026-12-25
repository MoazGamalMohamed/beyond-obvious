// case 26, the picture people click on: the horse with a number, and the whisper that runs into his ear from under a hat
import { makeKit } from './kit26.js'; import { props26 } from './props26.js'; import * as A from './c26a.js'; import * as B from './c26b.js'; import * as C from './c26c.js'; import * as D from './c26d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep26/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props26(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, hs, ost26, whis26, num26, card26, fillBg, rays, glow19: glow, line, circ } = k; const t = 2.1; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#e8923a', '#7a2c1a'); rays(g, 1180, 420, t, ['rgba(255,236,170,.26)', 'rgba(0,0,0,0)'], 16, .25); glow(g, 1180, 400, 620, '255,226,140', .4); });
  st.ov(g => { ost26(g, 330, 330, 1.5, t, { talk: 0, look: [.9, 0], brow: .1, hands: [[-150, 250], [215, 30]] }); });
  hs(t, { turn: 1.05, head: -.16, mouth: .55, look: [-.35, .1], lid: 0, brow: -.25, ears: .5 }, [17, [-.2, 1.74, 5.4], [-.2, 1.66, 0]], [.52, 0, Math.PI]);
  st.ov(g => { whis26(g, [560, 300], [830, 330], t, { n: 4, bow: -50, s: 1.25, al: .8 }); at2(g); E.text(g, 'من يهمس للحصان؟', 960, 935, 220, { rot: -.02, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[64, INK], [30, '#8a3416']] }); });
  function at2(g) { card26(g, 1600, 320, 1.05, 8, { rot: .06 }); k.heldArm(g, 1720, 480, 2300, 1000, { r: 66, sl: '#5a9a68', sk: '#ffc09a' }); }
  return st.cv.toDataURL('image/jpeg', q); };
