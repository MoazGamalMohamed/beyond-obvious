import { THREE, W, H, TAU, C, ctx, clamp, lerp, lin, ease, sm, env, rnd, back2, draw3, proj, txt, duo, pill, tag, glow, line, disc, vignette, callout, mat, mesh, cyl, group, lathe, look, room, glowSprite, rr, fill } from 'core'; import { S, E, at } from './clock.js';
// ---- the shell and the tissue
let A; function shell() {
  if (A) return A; const sc = new THREE.Scene(); sc.environment = room(); sc.environmentIntensity = .5; const cam = new THREE.PerspectiveCamera(34, W / H, .1, 200);
  const sh = group(lathe([[0, -3.1], [.9, -3.1], [.98, -3], [.98, .6], [.94, 1.3], [.8, 2.2], [.56, 3.05], [.27, 3.7], [.2, 3.85]], mat('#5d6a52', .36, .85)), lathe([[.985, -2.75], [1.06, -2.7], [1.06, -2.2], [.985, -2.15]], mat('#d9873e', .25, 1)), lathe([[.2, 3.8], [.24, 3.86], [.17, 4.2], [0, 4.32]], mat('#d6b25e', .2, 1)), lathe([[.995, .2], [1, .26], [1, .5], [.99, .56]], mat('#e9c02f', .5, .2))); sh.rotation.z = Math.PI / 2; const shg = group(sh); sc.add(shg);          // nose towards -x
  const geo = new THREE.PlaneGeometry(6.4, 6.4, 70, 70), tm = new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: .95, side: THREE.DoubleSide, sheen: .6, transmission: 0 }); const tis = new THREE.Mesh(geo, tm); tis.rotation.y = Math.PI / 2; tis.castShadow = tis.receiveShadow = true; sc.add(tis);
  const wood = mat('#9a6a3c', .6); const fr = group(cyl(.09, 8, wood, [0, 3.35, 0], [Math.PI / 2, 0, 0]), cyl(.12, 8.2, wood, [0, -.5, -4], [0, 0, 0]), cyl(.12, 8.2, wood, [0, -.5, 4], [0, 0, 0])); for (const z of [-2.4, 0, 2.4]) fr.add(mesh(new THREE.BoxGeometry(.22, .5, .2), mat('#d8a869', .6), [0, 3.25, z])); sc.add(fr);
  sc.add(mesh(new THREE.CircleGeometry(70, 64), mat('#1c2733', .42, .1, { clearcoat: .4, clearcoatRoughness: .3 }), [0, -4.6, 0], [-Math.PI / 2, 0, 0])); sc.fog = new THREE.Fog('#0a1420', 26, 64); sc.background = new THREE.Color('#0a1420');
  const k = new THREE.SpotLight('#ffe2b8', 2600, 90, .6, .8, 1.7); k.position.set(10, 17, 12); k.castShadow = true; k.shadow.mapSize.set(1024, 1024); k.shadow.normalBias = .04; const r = new THREE.SpotLight('#5d9dff', 1700, 90, .9, .9, 1.7); r.position.set(-14, 9, -12); sc.add(k, r, k.target, r.target);
  return A = { sc, cam, shg, geo, tis, base: geo.attributes.position.array.slice() };
}
const hit = () => at(1, 'منديل') + .55;
export function open(t) {
  const o = shell(), h = hit(), ret = at(1, 'ارتدت') + .05, g = ctx();
  // the shell creeps in slow motion, touches, stops, and comes back
  let x = t < h ? lerp(7.2, 0, lin(t, 0, h) ** .85) : t < ret ? -1.0 * ease(lin(t, h, h + .5)) : lerp(-1.0, 26, lin(t, ret, ret + 1.5) ** 1.7); const nose = 4.3; o.shg.position.set(x + nose - .25, .1, 0); o.shg.rotation.x = t * 2.2;
  const dent = t < h ? .05 : t < ret ? 1.0 * ease(lin(t, h, h + .5)) + .05 : 1.05 * Math.exp(-(t - ret) * 2.4) * Math.cos((t - ret) * 11), p = o.geo.attributes.position, b = o.base;
  for (let i = 0; i < p.count; i++) { const u = b[i * 3], v = b[i * 3 + 1], q = Math.hypot(u, v - .1), pin = clamp((3.2 - v) / 2.2), w = .1 * Math.sin(u * 2.1 + t * 1.7) * pin + .05 * Math.sin(u * 5 + v * 2.3) * pin; p.setZ(i, (w - dent * Math.exp(-q * q / 2.1) * 1.15 - (t > h ? .25 * Math.sin(q * 4 - (t - h) * 9) * Math.exp(-(t - h) * 1.6) * Math.exp(-q * .3) : 0) * pin)); } p.needsUpdate = true; o.geo.computeVertexNormals();
  const c = look(o.cam, [lerp(8.5, 6.2, sm(t, 0, h)) + 3 * sm(t, ret, ret + 1.4), 2.4, lerp(17, 14.5, sm(t, 0, h))], [lerp(2.8, 1.2, sm(t, 0, h)) + 2 * sm(t, ret, ret + 1.2), -1, 0], 37); draw3(o.sc, c); vignette(.5);
  if (t > ret && t < ret + .9) for (let i = 0; i < 16; i++) { const y = H * (.2 + .6 * rnd(i, 3)), x0 = W * (.45 + .25 * rnd(i, 5)) + (t - ret) * 900; line([[x0, y], [x0 + 260, y]], '#ffffff', 2 + 3 * rnd(i, 7), { a: .35 * (1 - lin(t, ret, ret + .9)) }); }
  const a1 = 1 - sm(t, h + .2, h + .5); txt('قذيفة ضخمة… نحو منديل من الورق!', W / 2, 985, 84, { a: a1, wt: 900, sh: 26, out: 12 }); const a2 = sm(t, ret, ret + .25); txt('فارتدّت إلى الخلف', W / 2, 985, 92, { a: a2, wt: 900, c: C.gold, sh: 26, out: 12 });
  tag('draw', sm(t, .9, 1.4));
}
// ---- the same picture, told about the real experiment: gold foil and a particle
let Q; function foil() {
  if (Q) return Q; const sc = new THREE.Scene(); sc.environment = room(); sc.environmentIntensity = .45; sc.background = new THREE.Color('#060d17'); const geo = new THREE.PlaneGeometry(6.4, 6.4, 60, 60), p = geo.attributes.position; for (let i = 0; i < p.count; i++) { const u = p.getX(i), v = p.getY(i); p.setZ(i, .07 * Math.sin(u * 1.3 + v * .5) + .025 * Math.sin(v * 1.9 - u * .8) + .012 * Math.sin(u * 3.7 + v * 1.1) + .008 * Math.sin(u * .9 - v * 4.3)); } geo.computeVertexNormals();
  const f = new THREE.Mesh(geo, mat('#ffc83d', .2, 1, { side: THREE.DoubleSide, emissive: '#4a2d00', emissiveIntensity: .5 })); f.rotation.y = Math.PI / 2; sc.add(f); const wood = mat('#9a6a3c', .6), fr = group(cyl(.09, 8, wood, [0, 3.35, 0], [Math.PI / 2, 0, 0]), cyl(.12, 8.2, wood, [0, -.5, -4]), cyl(.12, 8.2, wood, [0, -.5, 4])); for (const z of [-2.4, 0, 2.4]) fr.add(mesh(new THREE.BoxGeometry(.22, .5, .2), mat('#d8a869', .6), [0, 3.25, z])); sc.add(fr);
  const k = new THREE.SpotLight('#ffe2b8', 2200, 90, .6, .8, 1.7); k.position.set(12, 14, 14); const r = new THREE.SpotLight('#5d9dff', 1500, 90, .9, .9, 1.7); r.position.set(-14, 9, -12); sc.add(mesh(new THREE.CircleGeometry(70, 64), mat('#1c2733', .42, .1, { clearcoat: .4, clearcoatRoughness: .3 }), [0, -4.6, 0], [-Math.PI / 2, 0, 0])); sc.fog = new THREE.Fog('#0a1420', 26, 64); sc.background = new THREE.Color('#0a1420'); k.castShadow = true; k.shadow.mapSize.set(1024, 1024); f.castShadow = true; sc.add(k, r, k.target, r.target); return Q = { sc, cam: new THREE.PerspectiveCamera(34, W / H, .1, 200) };
}
export function quote(t) {
  const o = foil(), c = look(o.cam, [6.2, 2.4, 14.5], [1.2, -1, 0], 37); draw3(o.sc, c, { key: 'foil' }); vignette(.5); const g = ctx();
  const ph = ((t - S(2)) / 1.9) % 1, n = Math.floor((t - S(2)) / 1.9), back = n % 3 === 1, K = .45, x = ph < K ? lerp(13, .1, ph / K) : back ? lerp(.1, 15, (ph - K) / (1 - K)) : lerp(.1, -16, (ph - K) / (1 - K)), y = back && ph > K ? .1 + (ph - K) * 5 : .1, dir = ph < K || !back ? 1 : -1;
  const sh = sm(t, at(2, 'القذيفة'), at(2, 'القذيفة') + .5); const P = proj([x, y, 0], c); const tail = []; for (let i = 0; i <= 12; i++) tail.push(proj([x + dir * i * .28, back && ph > K ? Math.max(.1, y - i * .1) : y, 0], c)); for (let i = 12; i; i--) line([tail[i], tail[i - 1]], C.alpha, 9 * (1 - i / 13), { a: (1 - i / 13) * .8 }); glow(P[0], P[1], 90, C.alpha, 1); disc(P[0], P[1], 11, '#fff3d6'); if (Math.abs(ph - K) < .06) glow(...proj([0, .1, 0], c), 160, '#fff0c0', 1 - Math.abs(ph - K) / .06);
  const f = at(2, 'المنديل'); duo('إرنست رذرفورد', 'Ernest Rutherford', W * .79, 200, 64, { a: env(t, at(2, 'إرنست') - .1, f - .1), sh: 18 });
  const q = proj([0, -1.5, 2.6], c); callout(q, [560, 960], 'رقاقة من الذهب', 'gold foil', lin(t, at(2, 'رقاقة'), at(2, 'رقاقة') + .5), { px: 48 }); pill('القذيفة: جسيم أصغر من الذرّة', W * .76, 930, 46, { a: sh });
  tag('draw');
}
// ---- counting in the dark: the eyepiece, the flashes, the tallies
export function eyepiece(x, y, r, t, fl, { a = 1, bg = 1 } = {}) {      // fl = [[time, u, v], ...] flashes seen through the microscope
  const g = ctx(); g.save(); g.globalAlpha *= a; disc(x, y, r + 26, '#0c0f14', '#3a4048', 5); disc(x, y, r + 10, '#05070a', '#1b2027', 4); g.beginPath(); g.arc(x, y, r, 0, TAU); g.clip(); const G = g.createRadialGradient(x, y, r * .1, x, y, r); G.addColorStop(0, `rgba(20,46,36,${bg})`); G.addColorStop(1, '#020504'); g.fillStyle = G; g.fillRect(x - r, y - r, 2 * r, 2 * r);
  for (let i = 0; i < 90; i++) { const q = TAU * rnd(i, 21), d = r * Math.sqrt(rnd(i, 22)); disc(x + d * Math.cos(q), y + d * Math.sin(q), 1 + 1.6 * rnd(i, 23), `rgba(120,220,170,${.05 + .08 * rnd(i, 24)})`); }
  for (const [ft, u, v] of fl) { const d = t - ft; if (d < 0 || d > .6) continue; const k = Math.exp(-d * 6.5) * Math.min(1, d / .03); glow(x + u * r, y + v * r, r * .3, C.zns, k); disc(x + u * r, y + v * r, r * .018 * (1 + k), `rgba(240,255,245,${k})`); }
  line([[x - r, y], [x + r, y]], 'rgba(150,230,190,.18)', 1.5); line([[x, y - r], [x, y + r]], 'rgba(150,230,190,.18)', 1.5); g.restore();
}
const DOTS = Array.from({ length: 400 }, (_, i) => { const q = TAU * rnd(i, 1), d = .8 * Math.sqrt(rnd(i, 2)); return [i * .17 + .12 * rnd(i, 3), d * Math.cos(q), d * Math.sin(q)]; });
export function dark(t) {
  const a = S(3), n = at(3, 'أكثر'), g = ctx(); back2('#0a1714', '#010304', 640, 540); eyepiece(640, 520, 380, t, DOTS.map(d => [a + .5 + d[0], d[1], d[2]]), {});
  const k = at(3, 'هانس'); duo('هانس غايغر', 'Hans Geiger', 1180, 190, 54, { a: sm(t, k, k + .4), al: 'left' }); const m = at(3, 'وإرنست'); duo('إرنست مارسدن', 'Ernest Marsden', 1180, 320, 54, { a: sm(t, m, m + .4), al: 'left' });
  const z = sm(t, n, n + .5), c0 = at(3, 'يعدان'), cnt = Math.floor(clamp((t - c0) / .17, 0, 75)); g.save(); g.globalAlpha = 1 - z * .93; for (let i = 0; i < cnt; i++) { const gr = Math.floor(i / 5), c = gr % 5, r = Math.floor(gr / 5), x = 1790 - c * 128, y = 470 + r * 108, j = i % 5; if (j < 4) line([[x - j * 20, y], [x - j * 20 + 4, y + 66]], '#cfe9da', 5, { a: .9 }); else line([[x + 14, y + 52], [x - 76, y + 14]], C.zns, 5); }
  g.restore(); if (z) { txt('أكثر من', 1480, 505, 54, { a: z }); txt('100,000', 1480, 625, 150, { a: z, c: C.zns, wt: 900, dir: 'ltr', sh: 30 }); txt('ومضة عُدَّت بالعين', 1480, 750, 50, { a: z }); }
}
// ---- the paper, set in type again, with the drawing of the instrument (drawn again after Fig. 1)
export function fig1(x, y, s, a = 1, lab = true) {
  const g = ctx(); g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(s, s); g.strokeStyle = g.fillStyle = '#1d1a16'; g.lineWidth = 2.2; const hat = (px, py, w, h, d = 1) => { g.save(); g.beginPath(); g.rect(px, py, w, h); g.clip(); g.lineWidth = 1.3; for (let i = -h; i < w + h; i += 7) { g.beginPath(); g.moveTo(px + i, py + (d > 0 ? h : 0)); g.lineTo(px + i + h, py + (d > 0 ? 0 : h)); g.stroke(); } g.restore(); g.strokeRect(px, py, w, h); };
  hat(-136, -128, 272, 17); g.fillRect(-156, -110, 62, 10); g.fillRect(94, -110, 62, 10); g.fillRect(-98, -102, 12, 40); g.fillRect(-98, 10, 12, 40); g.fillRect(86, -102, 12, 152); g.fillRect(-148, -62, 62, 10); g.fillRect(-148, 2, 62, 9); g.fillRect(-98, 40, 80, 10); g.fillRect(22, 40, 76, 10);
  g.strokeRect(-250, -46, 176, 40); g.strokeRect(-74, -40, 30, 28); g.beginPath(); g.arc(-62, -26, 14, -1.2, 1.2); g.stroke(); hat(-215, 54, 180, 20, -1); hat(-15 + 30, 54, 180, 20, -1); hat(-45, 60, 28, 124, -1); hat(16, 60, 28, 124, -1); hat(-62, 96, 14, 158); hat(48, 96, 14, 158); hat(-112, 256, 216, 30); g.lineWidth = 2.4; for (const q of [-76, 62]) { g.beginPath(); g.moveTo(q - 16, 286); g.lineTo(q, 326); g.lineTo(q + 16, 286); g.stroke(); }
  g.fillStyle = '#f5ecd6'; g.fillRect(-10, 4, 20, 286); g.strokeRect(-10, 4, 15, 282); g.beginPath(); g.moveTo(-10, 286); g.quadraticCurveTo(-8, 304, 14, 304); g.lineTo(160, 304); g.moveTo(5, 282); g.quadraticCurveTo(6, 292, 18, 292); g.lineTo(160, 292); g.stroke(); g.fillStyle = '#1d1a16'; g.fillRect(-2, -60, 3.5, 64); hat(22, -52, 34, 78); hat(6, 10, 50, 16); g.fillStyle = '#f5ecd6'; g.fillRect(20, -32, 24, 10); g.fillStyle = '#1d1a16'; g.fillRect(38, -42, 4, 30);
  if (lab) for (const [s1, lx, ly] of [['P', 0, -142], ['B', 112, -24], ['F', -2, -72], ['M', -170, -26], ['S', -34, -24], ['D', 14, -44], ['R', 70, -24], ['A', -228, 66], ['C', -78, 130], ['T', 20, 220], ['L', -126, 272]]) txt(s1, lx, ly, 19, { font: 'Georgia, serif', c: '#1d1a16', dir: 'ltr', wt: 400 });
  g.restore();
}
export function paper(t) {
  const a = S(90) - .35, g = ctx(); back2('#3a2a1c', '#120b07'); const z = sm(t, E(90) + .7, E(90) + 2.3), k = sm(t, a, a + .7), px = W / 2 - 430 * (1 - z * 0), pw = 860, sc = lerp(1, 2.25, z); g.save(); g.translate(W / 2, H / 2); g.scale(sc, sc); g.translate(0, lerp(0, -100, z)); g.translate(0, (1 - k) * 700); g.rotate((1 - k) * .08 - .012 * (1 - z)); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 50; g.fillStyle = '#f5ecd6'; g.fillRect(-430, -500, pw, 1120); g.shadowBlur = 0;
  const T = (s, y, p, o = {}) => txt(s, 0, y, p, { font: 'Georgia, "Liberation Serif", serif', c: '#1d1a16', dir: 'ltr', wt: 400, ...o }); T('PHILOSOPHICAL MAGAZINE', -430, 34, { wt: 700 }); T('Sixth Series, Vol. 25, April 1913', -390, 22); line([[-360, -362], [360, -362]], '#1d1a16', 1.5); T('LXI. The Laws of Deflexion of α Particles', -310, 36, { wt: 700 }); T('through Large Angles', -264, 36, { wt: 700 }); T('By Dr. H. Geiger and E. Marsden', -212, 26); line([[-60, -176], [60, -176]], '#1d1a16', 1.2); T('Fig. 1.', -130, 22); fig1(20, 80, 1.15);  g.restore(); vignette(.5);
  txt('الورقة الأصليّة، 1913', 1660, 120, 44, { a: env(t, a + .6, E(90) + .7), c: C.gold, sh: 16 });
}
