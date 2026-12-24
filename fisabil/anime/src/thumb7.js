// case 7, the picture people click on: the Light runs off with ten minutes in his arms, and two hands reach for him
import { makeKit } from './kit7.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import { tools7 } from './tools7.js'; import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep7/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); tools(k); tools6(k); tools7(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, R, act, shot3, lin, rad, INK, hide, clear, sKey, sRim, line } = k; const t = 1.2; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, W, H, '#1a1230', '#0e4a6a', '#e8803a'); g.fillRect(0, 0, W, H); k.works(g, t, { al: .5 }); for (let i = 0; i < 16; i++) { const y = 60 + i * 62; line(g, [[-20, y], [300 + 260 * Math.sin(i * 2.3) ** 2, y]], 'rgba(255,240,170,.35)', 12); }
    k.jup(g, 330, 190, 150, t, { face: 0 }); [[560, 190], [470, 420], [720, 120], [640, 330]].forEach(([x, y], i) => k.tok(g, x, y, 54 - i * 4, t, { eyes: 1, rot: -.3 + .2 * i }));
    k.lt(g, 985, 380, 1.5, t, { run: 1, m: .5, look: [-.7, -.1], mood: 'smug', hands: [[-120, -90], [150, -70]] }); [[830, 235], [1190, 250]].forEach(([x, y], i) => k.tok(g, x, y, 72, t, { eyes: 1, rot: .2 - .4 * i, look: [-.5, 0] })); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.6; sRim.color.set('#ffe08a'); sRim.intensity = 2.8;
  for (let i = 0; i < 2; i++) act(Y, f, t, { x: 0, z: 0, ry: .42, lk: [1.1, 1.6, 2.2], l: [.46, 1.5, .5, HAND.open], lp: [.6, -1, -.2], r: [-.3, 1.0, -.05, HAND.fist], rp: [-1, .1, -.8], sp: [.14, .1, -.04], f: { happy: .3, surprised: .4, aa: .55, noblink: 1 } });
  shot3(cam(23, [.12, 1.34, 2.7], [.16, 1.35, 0], -.05), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: -600, dy: 90, sh: 1 });
  hide(); for (let i = 0; i < 2; i++) act(R, f, t, { x: 0, z: 0, ry: -.3, lk: [-1, 1.5, 2], f: { happy: .7, aa: .45, noblink: 1 }, r: [-.46, 1.42, .4, HAND.point], rp: [-1, -.6, 0], l: [.3, 1.0, .06, HAND.fist], lp: [1, 0, -.6] });
  shot3(cam(24, [0, 1.42, 2.75], [0, 1.42, 0], .05), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: 640, dy: 60, sh: 1 });
  st.ov(g => { E.text(g, 'سرق الدقائق!', 960, 930, 260, { rot: -.03, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[60, INK], [28, '#c8402a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
