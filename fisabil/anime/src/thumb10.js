// case 10, the picture people click on: two giant gloves carry Africa away, the little reptile cries after it, Yaqzan points
import { makeKit } from './kit10.js'; import { tools } from './tools5.js'; import { tools6 } from './tools6.js'; import { tools7 } from './tools7.js'; import { tools8 } from './tools8.js'; import { tools10 } from './tools10.js'; import * as E from './engine.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep10/' + tl)).json(); const k = window.K0 = await makeKit(sc, TL); tools(k); tools6(k); tools7(k); tools8(k); tools10(k); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, act, shot3, lin, INK, hide, clear, sKey, sRim, line, per, mezo, glove, cont, poly, circ } = k; const t = 2.1; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#1f9aa0', '#bfe8d8'); g.fillRect(0, 0, W, H); k.rays(g, 960, 330, t, ['rgba(255,255,230,.3)', 'rgba(0,0,0,0)'], 18, .2);
    g.fillStyle = '#12586c'; g.beginPath(); g.moveTo(-20, 700); for (let x = -20; x <= W + 40; x += 40) g.lineTo(x, 690 + 16 * Math.sin(x * .012)); g.lineTo(W + 40, H + 20); g.lineTo(-20, H + 20); g.closePath(); g.fill(); g.lineWidth = 15; g.strokeStyle = INK; g.stroke();
    // the hole it leaves in the sea
    g.save(); g.translate(960, 760); g.scale(.92, .28); g.setLineDash([46, 28]); g.beginPath(); g.ellipse(0, 0, 330, 220, 0, 0, 7); g.fillStyle = '#0a3850'; g.fill(); g.lineWidth = 20; g.strokeStyle = '#fff6d8'; g.stroke(); g.restore();
    per(g, 'AF', 960, 385, .92, t, { f: [4, -110, 68], lk: [-.7, .5], wide: 1, sad: 1, rot: .1 });
    for (const [a, b, c] of [[[560, -60], [590, 80], [712, 185]], [[1400, -60], [1350, 90], [1218, 205]]]) { line(g, [a, b, c], INK, 120); line(g, [a, b, c], '#2a2438', 88); glove(g, c[0], c[1], 84); }
    for (const [x, y] of [[900, 700], [980, 730], [1040, 690]]) k.el(g, x, y, 13, 26, '#d4f4f4', 7);
    mezo(g, 330, 520, 1.12, t, { f: undefined, sad: 1, tears: 1, look: [.7, -.5], wide: .4, hands: [[90, -60], [170, -30]] }); });
  sKey.color.set('#fff0c8'); sKey.intensity = 2.6; sRim.color.set('#ffe08a'); sRim.intensity = 2.8;
  for (let i = 0; i < 2; i++) act(Y, f, t, { x: 0, z: 0, ry: -.45, lk: [-1.2, 1.5, 2.2], r: [-.5, 1.46, .44, HAND.point], rp: [-1, -.6, 0], l: [.3, 1.0, .02, HAND.fist], lp: [1, 0, -.7], f: { surprised: .7, aa: .5, noblink: 1 } });
  shot3(cam(23, [.0, 1.36, 2.7], [0, 1.36, 0], .04), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: 720, dy: 70, sh: 1 });
  st.ov(g => { E.text(g, 'من سرق القارّة؟', 960, 930, 250, { rot: -.03, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[58, INK], [27, '#c8402a']] }); }); return st.cv.toDataURL('image/jpeg', q); };
