import { THREE, W, H, TAU, C, ctx, clamp, lerp, lin, ease, back, sm, env, rnd, back2, draw3, proj, txt, duo, pill, tag, glow, line, disc, vignette, callout, look, rr, mix3 } from 'core'; import { instrument } from 'app'; import { S, E, at } from './clock.js'; import { eyepiece, fig1 } from './s0.js';
let I, cam; export const ins = () => I ??= instrument(); export const camI = () => cam ??= new THREE.PerspectiveCamera(30, W / H, .1, 300);
// flying alpha particles in the beam: positions along the path at time t. hit = share that is thrown aside
export function beam(t, c, { n = 26, a = 1, x0 = 2.45, x1 = 0, sp = 5, far = -1.55, y0 = 0 } = {}) {
  for (let i = 0; i < n; i++) { const L = x0 - far, q = ((t * sp / L + i / n + rnd(i, 4) * .03) % 1), x = x0 - q * L; if (x < x1 - 99) continue; const y = (rnd(i, 5) - .5) * .12 * (1 + (x0 - x) * .15), z = (rnd(i, 6) - .5) * .12, P = proj([x, y + y0, z], c); glow(P[0], P[1], 20, C.alpha, .9 * a); disc(P[0], P[1], 2.6, `rgba(255,244,214,${a})`); }
}
// what is there at a given moment of the building
const T0 = {};
function parts(t) {
  const o = ins(), v = (x, on) => { x.visible = on; }, drop = (x, tt, h = 9) => { const k = sm(t, tt, tt + .7); x.visible = k > 0; x.position.y = (1 - back(k)) * h; };
  v(o.foilAg, false); o.foil.visible = true; const t103 = at(103, 'صندوق') - .2, t104 = at(104, 'رقاقة') - .3, t105 = at(105, 'شاشة') - .2, t106 = at(106, 'مجهر') - .5, t107 = S(107) - .15, t108 = at(108, 'الصندوق') - .4;
  drop(o.src, at(101, 'الأنبوب') - .5, 7); o.srcG.material.opacity = .85 * sm(t, at(101, 'غاز'), at(101, 'غاز') + .6) * (.85 + .15 * Math.sin(t * 9));
  drop(o.lead, t103); drop(o.frame, t104, 6); drop(o.foil, t104, 6); drop(o.tube, t104 - .1, -9); const sc = sm(t, t105, t105 + .7); o.screen.visible = sc > 0; o.screen.position.x = -(1 - back(sc)) * 9; const m = sm(t, t106, t106 + .8); o.scope.visible = m > 0; o.scope.position.x = -(1 - ease(m)) * 14;
  for (const [x, d, h] of [[o.plat, 0, -8], [o.cone, .12, -8], [o.base, .24, -8]]) { const k = sm(t, t107 + d, t107 + d + .7); x.visible = k > 0; x.position.y = (1 - back(k)) * h; }
  drop(o.box, t108 - .9, 10); drop(o.lid, t108 - .2, 10); v(o.boxN, false); v(o.leadN, false); o.zns.emissiveIntensity = .1; o.flash.material.opacity = 0; o.S.children[0].visible = t > t107 - .1;
  return { t103, t104, t105, t106, t107, t108 };
}
export const swing = t => { const a = at(107, 'يتحركان') - .2, b = at(107, 'زاوية') + .6; return t < a ? 0 : t < b ? 150 * ease(lin(t, a, b)) ** 1 : 150 * (1 - sm(t, b + .1, b + 1.2)); };
// 4: the drawing becomes the instrument
export function morph(t) {
  const o = ins(); for (const k of ['src', 'lead', 'frame', 'foil', 'tube', 'screen', 'scope', 'plat', 'cone', 'base', 'box', 'lid']) { o[k].visible = true; o[k].position.set(0, 0, 0); } o.foilAg.visible = o.boxN.visible = o.leadN.visible = false; o.S.children[0].visible = true; o.srcG.material.opacity = .7; o.zns.emissiveIntensity = .1; o.flash.material.opacity = 0; o.turn(0); o.dark(0);
  const a = S(4), k = sm(t, a + .9, E(4) + .9), c = look(camI(), mix3([-.76, -4.36, 62], [-13, 9, 27], k), mix3([-.76, -4.36, 0], [-1, -2.6, 0], k), lerp(16.8, 32, k)); back2('#2b3a4c', '#0a121c'); draw3(o.S, c, {}); vignette(.5);
  const f = 1 - sm(t, a, a + 1); if (f > 0) { const g = ctx(); g.save(); g.globalAlpha = f; g.fillStyle = '#f5ecd6'; g.fillRect(0, 0, W, H); fig1(W / 2 + 45, 540 - 190, 2.5875, 1, false); g.restore(); }
  txt('هانس غايغر وإرنست مارسدن، 1913', W / 2, 985, 46, { a: sm(t, a + 1.4, a + 1.9), sh: 18, c: C.gold });
}
function earth(x, y, r, t, t0, a) {          // a particle that circles the Earth, in true time
  const g = ctx(); g.save(); g.globalAlpha *= a; rr(x - 300, y - 300, 600, 660, 26, 'rgba(6,14,24,.86)', 'rgba(255,255,255,.18)', 2); const G = g.createRadialGradient(x - r * .4, y - r * .4, r * .1, x, y, r); G.addColorStop(0, '#7fd0ff'); G.addColorStop(.6, '#2273b8'); G.addColorStop(1, '#0b2f57'); disc(x, y, r, G); g.save(); g.beginPath(); g.arc(x, y, r, 0, TAU); g.clip();
  g.fillStyle = '#4fae6b'; const sh = -((t * 14) % (r * 4)); const pol = (q, X) => { g.beginPath(); q.forEach(([u, v], i) => g[i ? 'lineTo' : 'moveTo'](x + X + u * r, y + v * r)); g.closePath(); g.fill(); };
  for (const off of [0, r * 4]) { pol([[-.28, -.5], [.05, -.58], [.3, -.46], [.42, -.28], [.62, -.12], [.45, .05], [.36, .42], [.16, .72], [.04, .5], [0, .1], [-.3, .04], [-.4, -.2]], r * .6 + sh + off); pol([[-.2, -.85], [.9, -.8], [1.1, -.45], [.7, -.2], [.45, -.4], [0, -.58]], r * 1.1 + sh + off); pol([[-.5, -.7], [.2, -.75], [0, -.3], [-.2, -.1], [.1, .1], [.05, .5], [-.12, .8], [-.25, .3], [-.35, -.1]], r * 3 + sh + off); } g.restore();
  const R = r * 1.42, ph = (t - t0) / 1.95 * TAU, n = Math.max(0, Math.floor((t - t0) / 1.95)); disc(x, y, R, null, 'rgba(255,184,74,.3)', 3); for (let i = 0; i < 26; i++) { const q = ph - i * .035 - Math.PI / 2; if (ph - i * .035 < 0) continue; glow(x + R * Math.cos(q), y + R * Math.sin(q), 26 * (1 - i / 28), C.alpha, .7 * (1 - i / 26)); } const q = ph - Math.PI / 2; if (ph > 0) disc(x + R * Math.cos(q), y + R * Math.sin(q), 8, '#fff3d6'); txt('دورة كاملة كلّ ثانيتين تقريبًا', x, y + 312, 36, { c: C.gold }); g.restore();
}
function hair(x, y, a, k) {      // hair and foil side by side, to scale: 70 and 0.63 micrometres
  const g = ctx(); g.save(); g.globalAlpha *= a; rr(x - 330, y - 300, 660, 640, 26, 'rgba(6,14,24,.88)', 'rgba(255,255,255,.18)', 2); const w = 333, G = g.createLinearGradient(x + 130 - w / 2, 0, x + 130 + w / 2, 0); G.addColorStop(0, '#2c1a10'); G.addColorStop(.35, '#8a5a35'); G.addColorStop(.55, '#b07a4c'); G.addColorStop(1, '#24150c'); g.save(); g.beginPath(); g.rect(x - 330, y - 200, 660, 400); g.clip(); g.fillStyle = G; g.fillRect(x + 130 - w / 2, y - 200, w, 400); for (let i = 0; i < 9; i++) line([[x + 130 - w / 2, y - 190 + i * 48], [x + 130, y - 170 + i * 48 + 10 * rnd(i)], [x + 130 + w / 2, y - 190 + i * 48]], 'rgba(20,10,5,.45)', 3); g.restore();
  g.fillStyle = C.gold; g.fillRect(x - 200, y - 200, 3, 400 * k); glow(x - 198.5, y, 90, C.gold, .35 * k); txt('شعرة', x + 130, y - 250, 40); txt('الرقاقة', x - 200, y - 250, 40, { c: C.gold }); txt('70 ميكرومترًا', x + 130, y + 236, 32, { c: C.dim }); txt('0.6 ميكرومتر', x - 200, y + 236, 32, { c: C.dim }); txt('بالمقياس نفسه', x, y + 300, 34, { c: C.gold }); g.restore();
}
const CAM = [[101, [1.2, 1.8, 7.5], [2.3, .1, 0], 30], [103, [-.5, 3.2, 11], [1.7, 0, 0], 30], [104, [-2.5, 2.2, 10], [.6, 0, 0], 30], [105, [1.2, 2.6, 11.5], [-.6, .1, 0], 30], [106, [-5, 4.6, 24], [-3.4, .1, 0], 30], [107, [-8, 17, 29], [-1, -3.4, 0], 31], [108, [-9, 15, 27], [-.6, -2.6, 0], 31]];
export function build(t) {
  const o = ins(), T = parts(t); o.dark(0); o.turn(swing(t)); let p = CAM[0]; let P = p[1], Qq = p[2], f = p[3]; for (let i = 1; i < CAM.length; i++) { const k = sm(t, S(CAM[i][0]) - .7, S(CAM[i][0]) + .7); if (k > 0) { P = mix3(P, CAM[i][1], k); Qq = mix3(Qq, CAM[i][2], k); f = lerp(f, CAM[i][3], k); } } P = [P[0] + .5 * Math.sin(t * .35), P[1] + .2 * Math.sin(t * .27), P[2]];
  const c = look(camI(), P, Qq, f); back2('#2b3a4c', '#0a121c', W * .5, H * .45);
  const fl = t > at(105, 'ومضة') ? [0, .9, 1.7, 2.3].map(d => at(105, 'ومضة') + d) : []; let fa = 0; for (const x of fl) if (t >= x && t < x + .5) fa = Math.exp(-(t - x) * 6); o.flash.material.opacity = fa; o.flash.position.set(-1.5, .12 * Math.sin(Math.floor(t * 1.1) * 9), .1); draw3(o.S, c, {}); vignette(.45); const g = ctx();
  const q = (x, y, z) => proj([x, y, z], c);
  // 101: particles leave the tube on every side
  if (t > at(101, 'يطلق') - .1 && t < T.t103 + .9) { const a = env(t, at(101, 'يطلق') - .1, T.t103 + .9), src = q(2.5, 0, 0); for (let i = 0; i < 40; i++) { const ph = (t * .75 + rnd(i, 9)) % 1, an = TAU * rnd(i, 8) + Math.floor(t * .75 + rnd(i, 9)) * 2.4, r = 60 + ph * 950, x = src[0] + r * Math.cos(an), y = src[1] + r * Math.sin(an) * .9; line([[x, y], [x - 34 * Math.cos(an), y - 31 * Math.sin(an)]], C.alpha, 4, { a: a * (1 - ph) * .8 }); glow(x, y, 24, C.alpha, a * (1 - ph)); } }
  const la = (t0, t1) => env(t, t0, t1, .5, .35);
  callout(q(2.5, .42, .1), [q(2.5, .42, .1)[0] - 330, 200], 'غاز الرادون المشعّ', 'radon gas', la(at(101, 'الرادون') - .5, S(102) - .3)); const w = la(at(101, 'ألفا') - .5, S(102) - .1); duo('جسيمات ألفا، شحنتها موجبة', 'alpha particles', W / 2, 930, 54, { a: w, c: C.alpha });
  const ea = la(at(102, 'عشرين') - .5, T.t103 - .1); if (ea) { earth(1500, 480, 150, t, at(102, 'دارت') - .3, ea); duo('حتّى 20,000 كيلومتر في الثانية', 'up to 20,000 km/s', 560, 930, 52, { a: ea, c: C.alpha }); }
  // 103: the beam
  const bt = at(103, 'حزمة') - .3, stop = t > T.t105 + .5 ? -1.55 : -9; if (t > bt && t < T.t107) { beam(t, c, { a: sm(t, bt, bt + .6), far: stop, n: stop < -2 ? 46 : 26 }); } callout(q(2.9, 1.15, 0), [q(2.9, 1.15, 0)[0] + 150, 190], 'صندوق من الرصاص', 'lead box', la(T.t103 + .4, S(104) - .4)); duo('حزمة ضيّقة', 'narrow beam', q(.2, 0, 0)[0], q(.2, 0, 0)[1] + 120, 46, { a: la(bt + .3, S(104) - .4), c: C.alpha });
  const ga = la(T.t104 + .5, S(105) - .2); callout(q(0, .62, 0), [q(0, .62, 0)[0] + 120, 190], 'رقاقة الذهب', 'gold foil', ga); const ha = la(at(104, 'شعرة') - .4, S(105) - .2); if (ha) hair(430, 560, ha, sm(t, at(104, 'شعرة') - .2, at(104, 'شعرة') + .6));
  callout(q(-1.6, -.5, 0), [q(-1.6, -.5, 0)[0] - 170, 880], 'شاشة كبريتيد الزنك', 'zinc sulfide screen', la(at(105, 'كبريتيد') - .3, S(106) - .3)); callout(q(-8, .7, 0), [q(-8, .7, 0)[0] + 40, 190], 'المجهر', 'microscope', la(T.t106 + .5, S(107) - .4)); if (t > S(106)) { const a = la(at(106, 'يكبر') - .4, S(107) - .4); if (a) eyepiece(1600, 700, 210, t, fl.concat([0, .5, 1, 1.5, 2, 2.6].map(d => at(106, 'يكبر') + d)).map((x, i) => [x, .6 * (rnd(i, 31) - .5), .6 * (rnd(i, 32) - .5)]), { a }); }
  // 107: the angle
  const aa = la(at(107, 'ثابتان') + .5, S(108) - .2), d = swing(t); if (aa) { const arc = []; for (let i = 0; i <= 40; i++) { const u = d * i / 40 * Math.PI / 180; arc.push(q(-5.4 * Math.cos(u), .1, 5.4 * Math.sin(u))); } line(arc, C.cyan, 7, { a: aa }); line([q(0, 0, 0), q(-6.3, .1, 0)], C.alpha, 3, { a: aa * .8, dash: [14, 12] }); const u = d / 2 * Math.PI / 180, m = q(-3.9 * Math.cos(u), .1, 3.9 * Math.sin(u)); if (d > 14) txt(Math.round(d) + '°', m[0], m[1], 62, { a: aa, c: C.cyan, sh: 20, out: 8, dir: 'ltr', wt: 900 }); duo('زاوية الانحراف', 'scattering angle φ', 1560, 170, 54, { a: aa, c: C.cyan }); txt('0° = مرّ في خطّ مستقيم', 1560, 290, 38, { a: aa }); }
  // 108: the air leaves
  const v0 = at(108, 'نخرج') + .2, va = la(v0 - .3, E(108) + .7); if (va) { const go = lin(t, v0 + .5, v0 + 3.2); for (let i = 0; i < 90; i++) { const th = TAU * rnd(i, 41), r = 3.7 * Math.sqrt(rnd(i, 42)), y = -2.4 + 4.9 * rnd(i, 43), k = clamp(go * 1.7 - rnd(i, 44) * .7), ps = k < .5 ? [lerp(r * Math.cos(th), 0, ease(k * 2)), lerp(y, -.9, ease(k * 2)), lerp(r * Math.sin(th), .2, ease(k * 2))] : [0, lerp(-.9, -8, (k - .5) * 2), .4]; const z = q(ps[0] + .05 * Math.sin(t * 7 + i), ps[1] + .05 * Math.cos(t * 6 + i), ps[2]); disc(z[0], z[1], 6, '#9fd4ff', null, 0, va * (k > .97 ? 0 : .75)); } duo('نُخرج الهواء', 'vacuum', 1560, 190, 56, { a: va, c: '#9fd4ff' }); }
  tag('draw');
}
