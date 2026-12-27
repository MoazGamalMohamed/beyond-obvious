// case 3, the picture people click on: a masked suspect caught at the moment the mask comes off, and the letter behind it
import { makeKit } from './kit3.js'; import * as E from './engine.js'; import * as LT from './let.js';
const { W, H, cam, HAND } = E;
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep3/' + tl)).json(); window.K0 = await makeKit(sc, TL); return { shots: [[0, 1]] }; };
window.shoot = (f, q) => { const k = K0, { st, Y, KD, act, tayf, shot3, rays, lin, rad, INK, hide, clear, sKey, sRim } = k; const t = 1.2; hide(); clear();
  st.ov(g => { g.fillStyle = lin(g, 0, 0, 0, H, '#063a5a', '#0c7a86', '#1fb0a0'); g.fillRect(0, 0, W, H); rays(g, 960, 430, .16, ['rgba(255,214,120,.30)', 'rgba(255,214,120,0)'], 14, .2); g.fillStyle = rad(g, 960, 430, 60, 720, 'rgba(255,236,160,1)', 'rgba(255,190,70,0)'); g.fillRect(0, 0, W, H);
    // the other suspects wait in the dark
    [['ب', 330, 560, 1.0], ['ن', 1590, 560, 1.0], ['م', 640, 470, .86], ['ل', 1285, 470, .86]].forEach(([c, x, y, s], i) => { g.save(); g.filter = 'brightness(.62) saturate(1.1)'; LT.suspect(g, c, x, y, s, t + i, { ph: i, cl: '#1d5a7a' }); g.restore(); }); });
  st.ov(g => { LT.suspect(g, 'ح', 960, 800, 1.86, t, { un: .3, mk: { fly: .24, dir: 1.05, rot: .25 }, mood: 'scared', look: [-.6, -.1], cl: '#e0562a', dir: 1, lt: { col: '#ffb52e' } }); });
  sKey.color.set('#ffffff'); sKey.intensity = 2.3; sRim.color.set('#ffd9a0'); sRim.intensity = 2;
  for (let i = 0; i < 2; i++) { act(Y, f, t, { x: 0, z: 0, ry: .42, lk: [1.1, 1.52, 2.2], l: [.44, 1.42, .5, HAND.point], lp: [.6, -1, -.2], r: [-.3, .96, -.05, HAND.fist], rp: [-1, .1, -.8], sp: [.12, .1, -.04], f: { happy: .38, surprised: .3, aa: .4, noblink: 1 } }); Y.settle(18); }
  shot3(cam(23, [.12, 1.32, 2.6], [.16, 1.33, 0], -.04), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: -560, dy: 70, sh: 1 });
  hide(); for (let i = 0; i < 2; i++) { act(KD, f, t, { x: 0, z: 0, ry: -.12, lk: [-.75, 1.55, 2], f: { surprised: .9, happy: .3, aa: .6, noblink: 1 }, r: [-.44, 1.42, .3, HAND.point], rp: [-1, -.6, 0], l: [.34, 1.3, .3, HAND.open], lp: [1, -.6, 0] }); KD.settle && KD.settle(18); }
  shot3(cam(24, [-.02, 1.38, 2.7], [-.02, 1.38, 0], .04), { alpha: 1, ink: 0, bl: .15, vg: 0 }); st.sticker('#fff', 16, { dx: 610, dy: 60, sh: 1 });
  st.ov(g => { E.text(g, 'من خلف القناع؟', 960, 935, 250, { rot: -.03, grad: ['#fff7b0', '#ffd21a', '#ff9a1a'], st: [[60, INK], [28, '#d8392e']] }); }); return st.cv.toDataURL('image/jpeg', q); };
