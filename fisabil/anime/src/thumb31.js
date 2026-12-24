// case 31, the picture people click on: a sweet melts in a shirt pocket, it is horrified, and an invisible wave tiptoes past
import { makeKit } from './kit31.js'; import { props31 } from './props31.js'; import * as A from './c31a.js'; import * as B from './c31b.js'; import * as C from './c31c.js'; import * as D from './c31d.js';
import * as E from './engine.js';
const { W, H } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep31/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); props31(k); for (const m of [A, B, C, D]) m.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, INK, glow19: glow, rr, rays, wave31: wave, candy31: candy, fillBg, circ } = k; const t = 2.2; k.hide(); k.clear();
  st.ov(g => { fillBg(g, '#1f6a72', '#0e2c38'); rays(g, 1180, 420, t, ['rgba(150,230,216,.2)', 'rgba(0,0,0,0)'], 16, .25); glow(g, 1180, 420, 720, '255,170,70', .6);
    k.man31(g, 1560, 400, 1.75, t, { kind: 'S', talk: 0, wide: .8, brow: -.6, look: [-.9, .1], hands: [[-215, 60], [220, 300]] });
    wave(g, 360, 300, 1.35, t, { a: .92, len: 1000, amp: 66, look: [.8, .2], brow: .35, laugh: 1, hands: [[-150, 130], null] });
    candy(g, 930, 430, 2.05, t, { talk: .9, melt: .85, wide: .9, brow: -.8, look: [-.7, -.1], hands: [[-190, -20], [170, 60]] });
    rr(g, -40, 812, W + 80, 400, 0, '#0e1a20', 0);
    E.text(g, 'من أذابني؟', 960, 918, 214, { rot: -.015, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[66, INK], [30, '#8a3416']] }); });
  return st.cv.toDataURL('image/jpeg', q); };
