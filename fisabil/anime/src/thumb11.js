// case 11, the picture people click on: the famous photograph with an empty name plate; Rosalind points at it, the little star of the thread leans out, the three medals hang on the other side
import { makeKit } from './kit11.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import { tools7 } from './tools7.js'; import { tools8 } from './tools8.js'; import { tools11 } from './tools11.js'; import * as A from './c11a.js'; import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep11/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); tools(k); tools6(k); tools7(k); tools8(k); tools11(k); A.build(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Fr, act, shot3, lin, INK, hide, clear, sKey, sRim, rr, circ, xray, man, medal, khayt, spot, line } = k; const t = 2.1; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#1f8f8a', '#0a2c3c'); g.fillRect(0, 0, W, H); k.rays(g, 1040, 400, t, ['rgba(255,240,190,.22)', 'rgba(0,0,0,0)'], 18, .2);
    // the three winners and their medals, half behind the picture
    [[1500, 470, { ...k.WLK, hair: '#6a4424', glasses: 0 }], [1780, 520, k.CRK]].forEach(([x, y, m], i) => { man(g, x, y, 1.05, t, { ...m, look: [-.8, -.1], sd: i }); medal(g, x, y + 300, .82, t + i); });
    // the photograph, framed; the name plate is empty
    g.save(); g.translate(1060, 400); g.rotate(-.04); rr(g, -330, -350, 660, 800, 18, '#8a4a2a', 22); rr(g, -292, -312, 584, 600, 8, '#ffd977', 13); xray(g, 0, -12, 246, { frame: 0 }); rr(g, -262, 312, 524, 104, 14, '#f0b13c', 14); E.text(g, '؟', 0, 376, 92, { fill: '#4a2214', st: null }); g.restore(); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.6; sRim.color.set('#ffe08a'); sRim.intensity = 2.8;
  for (let i = 0; i < 2; i++) act(Fr, f, t, { x: -.62, z: 0, ry: .35, lk: [.2, 1.44, 3], r: [-.26, 1.06, .1, HAND.fist], rp: [-1, 0, 0], l: [.42, 1.36, .34, HAND.point], lp: [1, -.6, 0], f: { angry: .55, surprised: .15, noblink: 1 } });
  shot3(cam(23, [0, 1.38, 2.7], [0, 1.36, 0], .02), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { sh: 1 });
  st.ov(g => { E.text(g, 'صورتها، وجائزتهم!', 960, 935, 232, { rot: -.025, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[58, INK], [27, '#c8402a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
