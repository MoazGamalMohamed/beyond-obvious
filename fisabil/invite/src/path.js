// Invitation Short 3 (quantum computing, Lecture 1): we block one way of the light, and the light arrives. Every frame is a function of the time alone.
import * as L from '../film/lib.js'; import { caption, word, pill, fonts, clamp, lerp, ss, lin, back, breaks } from './cap.js'; import TL from 'timeline';
breaks({ '10في': [5], '9وبه': [4] }); const { THREE, V, C, PI, TAU, io } = L; let f, g, cv, N;
const at = (i, q = 0) => { const l = TL.lines[i]; return typeof q === 'string' ? (q === 'e' ? l.e : l.w[+q.slice(1) - 1][0]) : lerp(l.s, l.e, q); };
const GOLD = 0xffc84a, CY = 0x4fd0ff, GC = '#ffd24a', CC = '#7fdcff';
// the table: source below, a half mirror B1, one mirror on each side, a half mirror B2, two exits. Right exit = bright when both ways are open, left exit = dark.
const B1 = [0, 1.7], B2 = [0, -1.7], ML = [-1.7, 0], MR = [1.7, 0], SO = [-1.25, 2.95], DL = [-1.35, -3.05], DR = [1.35, -3.05], Y0 = .42;
const seg2 = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u)], way = (M, u) => u < .5 ? seg2(B1, M, u * 2) : seg2(M, B2, u * 2 - 1);
const BL = .36;                                                          // place of the plate on the left way, as a share of the way
function build() {
  const s = new THREE.Scene(), c = L.cam(50, 200); s.background = C(0x07101f); s.fog = new THREE.Fog(0x07101f, 12, 26); s.environment = f.env(1); s.environmentIntensity = .8;
  const fl = new THREE.Mesh(new THREE.CircleGeometry(30, 80).rotateX(-PI / 2), new THREE.MeshStandardMaterial({ color: 0x14233c, roughness: .42, metalness: .35 })); fl.receiveShadow = true; s.add(fl);
  L.sun(s, 0xdfeaff, 2.0, [3, 9, 5], { sh: 6, ms: 1024 }); L.point(s, 0x35a8f0, 16, [-4, 3, 2]); L.point(s, 0xffa850, 14, [4, 3, -3]);
  const dark = L.phys(0x2b3a55, { metalness: .6, roughness: .3 }), glass = L.phys(0xa9e4ff, { transparent: true, opacity: .38, roughness: .05, metalness: .1 }), mir = L.phys(0xe8f0f6, { metalness: 1, roughness: .06 });
  const stand = (p, mat, w) => { L.mesh(new L.RoundedBoxGeometry(.3, .16, w + .16, 4, .05), dark, [p[0], .08, p[1]], { to: s }); return L.mesh(new L.RoundedBoxGeometry(.07, .74, w, 4, .03), mat, [p[0], .5, p[1]], { to: s }); };
  stand(B1, glass, .95); stand(B2, glass, .95); stand([ML[0] - .06, 0], mir, .85); stand([MR[0] + .06, 0], mir, .85);
  const gun = new THREE.Group(); L.mesh(new THREE.CylinderGeometry(.2, .24, .8, 40).rotateX(PI / 2), L.phys(0xe9eef4, { metalness: .5, roughness: .25 }), null, { to: gun }); L.mesh(new THREE.CylinderGeometry(.12, .12, .2, 30).rotateX(PI / 2), dark, [0, 0, -.45], { to: gun }); gun.position.set(SO[0] - .1, Y0, SO[1] + .1); gun.rotation.y = -PI / 4; s.add(gun);
  const det = p => { const G = new THREE.Group(); L.mesh(new THREE.CylinderGeometry(.4, .46, .3, 50), dark, [0, .15, 0], { to: G }); const m = L.mesh(new THREE.SphereGeometry(.34, 40, 26), L.phys(0x223048, { emissive: 0xffc84a, emissiveIntensity: 0, roughness: .2 }), [0, .42, 0], { to: G }); const li = L.point(s, 0xffc84a, 0, [p[0], 1.1, p[1]]); G.position.set(p[0], 0, p[1]); s.add(G); return { m, li }; }, dl = det(DL), dr = det(DR);
  const line = (a, b, col) => { const r = new L.Ribbon(60, col, { k: 1.1, core: .5 }); r.o.frustumCulled = false; s.add(r.o); return (a1, al, cp, w = .03) => { r.o.visible = al > .01; if (al > .01) r.set(i => [lerp(a[0], b[0], i), Y0, lerp(a[1], b[1], i), a1, al], w, cp); }; };
  const ln = { i: line(SO, B1, GOLD), l1: line(B1, ML, GOLD), l2: line(ML, B2, GOLD), r1: line(B1, MR, CY), r2: line(MR, B2, CY), ol: line(B2, DL, 0xffffff), or: line(B2, DR, 0xffffff) };
  const ball = Array.from({ length: 12 }, () => { const m = new THREE.Mesh(new THREE.SphereGeometry(.1, 24, 16), L.glow(0xffe2a0, 3)), h = new THREE.Sprite(new THREE.SpriteMaterial({ map: L.dotTex(), color: 0xffc84a, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); m.add(h); h.scale.setScalar(.9); s.add(m); return m; });
  const plate = L.mesh(new L.RoundedBoxGeometry(.16, .9, 1.0, 5, .05), L.phys(0xd8432f, { roughness: .35 }), [0, 0, 0], { to: s }); plate.rotation.y = -PI / 4; 
  N = { s, c, dl, dr, ln, ball, plate };
}
// what happens to the photons once the way is blocked: of every four, two stop at the plate, one leaves on each side
const FATE = ['L', 'X', 'R', 'X'], PER = .62, SP = 1.9;                  // one photon every PER, SP seconds of flight
const DI = .2, DB = .78;                                                 // shares of the flight: on the way in, then the two ways
// o: cam, to, fov, blk(t) = 0 open .. 1 the plate stands, tb = the time from which photons find the plate, ph = photons on, hl = light on the lines
function net(t, o) {
  const { s, c, dl, dr, ln, ball, plate } = N; L.aim(c, o.cam, o.to, 0, .01, t); c.fov = o.fov ?? 50; const cp = c.position, k = o.blk ?? 0, hl = o.hl ?? {}, a0 = .34;
  const pb = way(ML, BL); plate.visible = k > 0; plate.position.set(pb[0], lerp(4.2, .47, k), pb[1]); const shut = k >= 1;
  for (const q in ln) ln[q](1, clamp((q === 'l2' && shut ? .1 : a0) + .6 * (hl[q] ?? 0)), cp, .03 + .03 * (hl[q] ?? 0));
  let fl = 0, fr = 0, nL = 0, nR = 0; ball.forEach(b => b.visible = false); let bi = 0; const put = (p, a) => { if (a <= .02 || bi >= ball.length) return; const b = ball[bi++]; b.visible = true; b.position.set(p[0], Y0, p[1]); b.scale.setScalar(.6 + .55 * a); b.children[0].material.opacity = .9 * a; };
  if (o.ph !== 0) { const t0 = o.t0 ?? 0, n1 = Math.floor((t - t0) / PER); for (let n = Math.max(o.nmin ?? -4, n1 - 5); n <= n1; n++) { const ts = t0 + n * PER, u = (t - ts) / SP, hitT = ts + SP, sh = ts + SP * (DI + (DB - DI) * BL) > (o.tb ?? 1e9), fate = sh ? FATE[((n - (o.n0 ?? 0)) % 4 + 4) % 4] : 'R';
      if (u < DI) put(seg2(SO, B1, u / DI), 1); else if (u < DB) { const q = (u - DI) / (DB - DI); if (!sh || q < BL) put(way(ML, q), sh && fate === 'X' ? .9 : .62); if (!(sh && fate === 'X' && q > BL)) put(way(MR, q), .62); } else if (u < 1 && fate !== 'X') { const q = (u - DB) / (1 - DB); if (fate === 'L') put(seg2(B2, DL, q), .95); else put(seg2(B2, DR, q), .95); }
      if (t >= hitT && fate !== 'X') { const e = Math.exp(-(t - hitT) * 3.2); if (fate === 'L') fl = Math.max(fl, e); else fr = Math.max(fr, e); } } 
    if (o.cnt !== undefined) for (let n = o.nc ?? 0; n <= n1; n++) { const ts = t0 + n * PER, sh = ts + SP * (DI + (DB - DI) * BL) > (o.tb ?? 1e9), fate = sh ? FATE[((n - (o.n0 ?? 0)) % 4 + 4) % 4] : 'R'; if (t >= ts + SP) { if (fate === 'L') nL++; else if (fate === 'R') nR++; } } }
  if (o.mute) fl = 0; if (o.fl !== undefined) fl = Math.max(fl, o.fl); [[dl, fl], [dr, fr]].forEach(([d, e]) => { d.m.material.emissiveIntensity = 2.6 * e; d.li.intensity = 22 * e; });
  f.hasP = false; g.drawImage(f.render(s, c, { bloom: .32, vg: .45, sat: 1.1, con: .14, ex: 1.12, gr: .01, ...(o.r || {}) }), 0, 0, 1080, 1920);
  const p = V(); return { P: (x, y, z) => { p.set(x, y, z).project(c); return [(p.x * .5 + .5) * 1080, (.5 - p.y * .5) * 1920]; }, nL, nR, fl, fr };
}
const shade = (y0, y1, a = .6) => { const G = g.createLinearGradient(0, y0, 0, y1); G.addColorStop(0, `rgba(5,11,24,${a})`); G.addColorStop(1, 'rgba(5,11,24,0)'); g.fillStyle = G; g.fillRect(0, Math.min(y0, y1), 1080, Math.abs(y1 - y0)); };
const dim = a => { g.fillStyle = `rgba(6,12,26,${a})`; g.fillRect(0, 0, 1080, 1920); };
const num = (s, x, y, size, o = {}) => word(g, String(s), x, y, size, { font: '"BL"', w: 800, ltr: 1, ...o });
function arrow(x0, y0, x1, y1, col, w = 26, a = 1) { const l = Math.hypot(x1 - x0, y1 - y0); if (l < 3) return; const h = Math.min(w * 2.6, l * .6), ux = (x1 - x0) / l, uy = (y1 - y0) / l; g.save(); g.globalAlpha = a; g.lineCap = 'round'; g.shadowColor = col; g.shadowBlur = 26; g.strokeStyle = g.fillStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1 - ux * h * .8, y1 - uy * h * .8); g.stroke(); g.beginPath(); g.moveTo(x1, y1); g.lineTo(x1 - ux * h - uy * h * .55, y1 - uy * h + ux * h * .55); g.lineTo(x1 - ux * h + uy * h * .55, y1 - uy * h - ux * h * .55); g.closePath(); g.fill(); g.restore(); }
const dial = (x, y, r, th, col, a = 1) => { g.save(); g.globalAlpha = a; g.fillStyle = 'rgba(8,18,36,.82)'; g.strokeStyle = 'rgba(190,220,255,.55)'; g.lineWidth = 6; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); g.stroke(); g.restore(); arrow(x - Math.cos(th) * r * .72, y + Math.sin(th) * r * .72, x + Math.cos(th) * r * .8, y - Math.sin(th) * r * .8, col, r * .17, a); };
// ================= shots =================
const S = [], shot = (a, fn) => S.push([a, fn]), CAM = [0, 8.4, 6.6], TO = [0, 0, -.6], HIT = SP;
shot(() => 0, t => {                                                     // 301 the plate falls, the dark lamp lights
  const e = at(302), w = at(301, 'w4'), k = lin(0, e, t), d = io(lin(.05, .42, t)); net(t, { cam: [.9 - .9 * k, 8.0 - .5 * k, 6.2 - .5 * k], to: [-.1, 0, -.95], mute: t < w, blk: d >= 1 ? 1 : .55 + .45 * d, t0: w - HIT, n0: 0, tb: -99, fl: t > w ? .55 + .25 * Math.sin(t * 9) : 0 });
  shade(0, 680); word(g, 'أغلقنا الطريق', 540, 300, 165); word(g, 'فوصل الضوء!', 540, 500, 175, { c: GC, k: back(lin(w - .08, w + .3, t)) });
});
shot(() => at(302) - .1, t => {                                          // 302 one grain at a time
  const a = at(302), e = at(303), k = lin(a, e, t), w = at(302, 'w7'); net(t, { cam: [-2.5 + .5 * k, 2.3, 5.9 - .3 * k], to: [-.55, .35, 2.0], fov: 42, t0: a - .1 }); shade(0, 660); word(g, 'أصغر ضوء', 540, 320, 180, { k: t < w - .1 ? back(lin(a + .5, a + .85, t)) : 0 }); word(g, 'فوتون', 540, 300, 210, { c: GC, k: back(lin(w - .08, w + .28, t)) }); word(g, 'photon', 540, 480, 86, { font: '"BL"', w: 700, ltr: 1, c: '#bfe6ff', a: ss(w + .1, w + .4, t) });
});
shot(() => at(303) - .1, t => {                                          // 303 two ways, two exits
  const a = at(303), w = at(303, 'w3'), x = at(303, 'w6'), k = lin(a, at(304), t), h = ss(w - .1, w + .3, t) * (1 - ss(x - .2, x, t)), q = ss(x - .15, x + .25, t), r = net(t, { cam: [.5 - .5 * k, lerp(7.6, CAM[1], k), CAM[2]], to: TO, t0: a - .6, hl: { l1: h, l2: h, r1: h, r2: h, ol: q, or: q } }); shade(0, 620);
  const one = (s, P, c, kk) => num(s, P[0], P[1], 130, { c, k: kk }); if (q < .5) { one('1', r.P(-1.05, .4, .6), GC, back(lin(w - .1, w + .25, t))); one('2', r.P(1.05, .4, .6), CC, back(lin(w + .15, w + .5, t))); } word(g, q < .5 ? 'طريقان' : 'مخرجان', 540, 330, 180, { k: back(lin(q < .5 ? w - .1 : x - .05, q < .5 ? w + .25 : x + .3, t)) });
});
const lamps = (r, kl, kr, o = {}) => { const L1 = r.P(DL[0], 1.05, DL[1]), R1 = r.P(DR[0], 1.05, DR[1]); num(r.nL, L1[0], L1[1] - 40, 150, { c: r.nL ? GC : '#ff8a70', k: kl }); num(r.nR, R1[0], R1[1] - 40, 150, { c: '#fff', k: kr }); };
shot(() => at(304) - .1, t => {                                          // 304 both ways open: nothing ever comes out on the left
  const a = at(304), w = at(304, 'w3'), k = lin(a, at(305), t), r = net(t, { cam: [-.25 * k, CAM[1] - .5 * k, CAM[2] - .3 * k], to: TO, t0: a - 2.6, cnt: 1, nc: 1 }); shade(0, 560); word(g, 'الطريقان مفتوحان', 540, 230, 130, { k: back(lin(a, a + .3, t)) }); lamps(r, back(lin(w - .1, w + .2, t)), back(lin(a + .2, a + .5, t)));
  if (t > w) { const p = r.P(DL[0], .4, DL[1]); g.save(); g.strokeStyle = '#ff6a50'; g.lineWidth = 12; g.beginPath(); g.ellipse(p[0], p[1], 128, 104, 0, 0, TAU * lin(w, w + .4, t)); g.stroke(); g.restore(); }
});
shot(() => at(305) - .1, t => {                                          // 305 the plate goes in: the dark exit lights
  const a = at(305), w = at(305, 'w4'), k = lin(a, at(306), t), d = io(lin(a - .05, a + .4, t)), r = net(t, { cam: [-.25 - .1 * k, CAM[1] - .5 - .7 * k, CAM[2] - .3 - .5 * k], to: [-.1 * k, 0, -.6 - .1 * k], blk: d, t0: w - HIT - 4 * PER, n0: 0, tb: -99, cnt: 1, nc: 4, fl: 0 }); shade(0, 560); word(g, 'نغلق طريقًا', 540, 230, 150, { k: back(lin(a, a + .3, t)) }); lamps(r, 1, 0);
});
shot(() => at(306) - .1, t => {                                          // 306 how?
  const a = at(306), w = at(306, 'w4'), k = lin(a, at(307), t), r = net(t, { cam: [-2.4 + .5 * k, 3.6, -.1 + 1.5 * (1 - k)], to: [-1.25, .45, -2.6], fov: 48, blk: 1, t0: a - 1.4, n0: 1, tb: -99, fl: .5 + .3 * Math.sin(t * 7) }); shade(0, 680); word(g, 'كيف يظهر الضوء', 540, 290, 140, { k: back(lin(a, a + .3, t)) }); word(g, 'وطريقه مغلق؟', 540, 470, 140, { c: '#ff9a80', k: back(lin(w, w + .3, t)) });
});
shot(() => at(307) - .1, t => {                                          // 307 every way carries a number, drawn as an arrow that turns with the distance
  const a = at(307), w = at(307, 'w5'), x = at(307, 'w6'), e = at(308), k = lin(a, e, t), u = io(lin(x - .5, e - .1, t)), r = net(t, { cam: [.3 - .6 * k, 8.1, 6.5], to: TO, ph: 0, hl: { l1: .8, l2: .8, r1: .8, r2: .8 } }); shade(0, 680);
  const pl = way(ML, lerp(.1, .86, u)), pr = way(MR, lerp(.1, .86, u)), q = back(lin(x - .75, x - .4, t)); if (q > 0) { const A = r.P(pl[0], .6, pl[1]), B = r.P(pr[0], .6, pr[1]); dial(...A, 96 * q, PI / 2 - u * TAU * 2, GC); dial(...B, 96 * q, PI / 2 - u * TAU * 2.5, CC); }
  word(g, 'السعة', 540, 290, 190, { c: GC, k: back(lin(w - .08, w + .28, t)) }); word(g, 'amplitude', 540, 465, 92, { font: '"BL"', w: 700, ltr: 1, c: '#bfe6ff', a: ss(w + .15, w + .45, t) });
});
const CX = 540, CY0 = 960;
shot(() => at(308) - .1, t => {                                          // 308 at the dark exit the two arrows are opposite: nothing is left
  const a = at(308), w = at(308, 'w7'), x = at(308, 'w8'), k = lin(a, at(309), t); net(t, { cam: [-1.5, 3.6 - .3 * k, .4], to: [-1.2, .4, -2.5], fov: 48, ph: 0 }); dim(.5); const en = io(lin(a + .1, a + .9, t)), c = io(lin(x, x + 1.1, t)), len = 330 * (1 - c), y1 = CY0 - 90, y2 = CY0 + 90;
  word(g, c < 1 ? 'متعاكسان' : 'لا ضوء هنا', 540, 330, 170, { c: c < 1 ? '#fff' : '#ff8a70', k: c < 1 ? back(lin(w - .1, w + .25, t)) : 1 }); if (c < 1) { const ya = lerp(y1, CY0, c), yb = lerp(y2, CY0, c), off = (1 - en) * 900; arrow(CX - len - off, ya, CX + len - off, ya, GC, 46); arrow(CX + len + off, yb, CX - len + off, yb, CC, 46); } num('0', CX, CY0, 420, { c: '#ff8a70', k: back(lin(x + .95, x + 1.3, t)) });
});
shot(() => at(309) - .1, t => {                                          // 309 block one: one arrow stays, the light arrives
  const a = at(309), w = at(309, 'w3'), n = at(309, 'w6'), x = at(309, 'w9'), lit = t > x - .05; 
  if (!lit) { net(t, { cam: [-1.5, 3.4, .4], to: [-1.2, .4, -2.5], fov: 48, ph: 0 }); dim(.5); const s = lin(a + .15, a + .5, t), sh = 10 * Math.sin(t * 60) * bell(t, a + .5); arrow(CX - 330, CY0 - 90 + 90 * s, CX + 330, CY0 - 90 + 90 * s, GC, 46, 1 - s); arrow(CX + 330, CY0 + 90 - 90 * ss(w - .3, w + .1, t) + sh, CX - 330, CY0 + 90 - 90 * ss(w - .3, w + .1, t) + sh, CC, 46); word(g, 'يبقى سهم واحد', 540, 330, 155, { k: back(lin(w - .1, w + .25, t)) }); return; }
  const k = lin(x, at(310), t), r = net(t, { cam: [-.5 * (1 - k), 7.6 - .4 * k, 6.0], to: [-.1, 0, -.95], blk: 1, t0: x - HIT, n0: 0, tb: -99, fl: .55 + .3 * Math.sin(t * 9) }); shade(0, 660); word(g, 'يصل الضوء!', 540, 300, 180, { c: GC, k: back(lin(x - .05, x + .3, t)) }); word(g, 'فوتون من كل أربعة', 540, 480, 104, { k: back(lin(x + .3, x + .6, t)) });
});
const bell = (t, a) => Math.exp(-(((t - a) / .2) ** 2)), HITS = (() => { const r = L.rng(5), o = []; while (o.length < 1500) { const u = r(); if (r() < .5 + .5 * Math.cos(u * TAU * 2.5)) o.push(u); } return o; })();
shot(() => at(310) - .1, t => {                                          // 310 the measured fringes, one photon after another
  const a = at(310), e = at(311), k = lin(a, e, t), G = g.createLinearGradient(0, 0, 0, 1920); G.addColorStop(0, '#0c1a33'); G.addColorStop(1, '#060d1c'); g.fillStyle = G; g.fillRect(0, 0, 1080, 1920); const X0 = 130, X1 = 980, Y = 1180, n = Math.floor(HITS.length * Math.pow(io(lin(a + .1, e - .7, t)), 1.3)) + 6, B = 34, c = new Array(B).fill(0); for (let i = 0; i < n; i++) c[Math.floor(HITS[i] * B)]++; const hs = 480 / Math.max(6, 1.08 * HITS.length * 2 / B * Math.max(.12, n / HITS.length)), bw = (X1 - X0) / B;
  g.fillStyle = GC; c.forEach((v, i) => { g.globalAlpha = .9; g.beginPath(); g.roundRect(X0 + i * bw + 2, Y - Math.min(510, v * hs), bw - 4, Math.min(510, v * hs) + .1, 5); g.fill(); }); g.globalAlpha = 1; const h = HITS[n - 1]; g.fillStyle = '#fff'; g.shadowColor = GC; g.shadowBlur = 40; g.beginPath(); const fy = (t * 3.2) % 1; g.arc(X0 + h * (X1 - X0), lerp(560, Y - 30, fy * fy), 15, 0, TAU); g.fill(); g.shadowBlur = 0; g.strokeStyle = '#dbe9ff'; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath(); g.moveTo(X0 - 20, Y + 4); g.lineTo(X1 + 20, Y + 4); g.moveTo(X0 - 20, Y + 4); g.lineTo(X0 - 20, 620); g.stroke();
  word(g, 'طول أحد الطريقين', 540, Y + 62, 58, { font: '"BB"', w: 700, c: '#cfe2ff', lw: 8 }); word(g, 'محاكاة', 900, 600, 54, { font: '"BB"', w: 700, c: '#9fb4d4', lw: 8 }); word(g, 'عدد الفوتونات', 68, 900, 54, { font: '"BB"', w: 700, c: '#cfe2ff', lw: 8, rot: -PI / 2 }); word(g, 'فوتون بعد فوتون', 540, 260, 150, { k: back(lin(a + .05, a + .4, t)) }); word(g, 'قرب باريس، 1986', 540, 430, 100, { w: 700, c: CC, k: back(lin(at(310, 'w5') - .1, at(310, 'w5') + .25, t)) }); 
});
const grover = m => { const n = 8, th = Math.asin(1 / Math.sqrt(n)), q = (2 * m + 1) * th; return [Math.sin(q), Math.cos(q) / Math.sqrt(n - 1)]; };
shot(() => at(311) - .1, t => {                                          // 311 the same trick in a quantum computer: eight answers, two rounds (Grover), amplitudes computed
  const a = at(311), w = at(311, 'w5'), x = at(311, 'w8'), G = g.createLinearGradient(0, 0, 0, 1920); G.addColorStop(0, '#0c1a33'); G.addColorStop(1, '#060d1c'); g.fillStyle = G; g.fillRect(0, 0, 1080, 1920); const m = io(lin(w - .1, w + .5, t)) + io(lin(x - .35, x + .35, t)), A = (() => { const i = Math.min(1, Math.floor(m)), p = grover(i), q = grover(i + 1), u = m - i; return p.map((v, j) => lerp(v, q[j], u)); })(), OK = 5, Y = 1150;
  for (let i = 0; i < 8; i++) { const X = 1080 - (118 + i * 120.5), v = i === OK ? A[0] : A[1], en = back(lin(a + i * .04, a + .35 + i * .04, t)); arrow(X, Y, X, Y - 540 * v * en, i === OK ? '#8ff0a8' : m > .3 ? '#8d9fbe' : CC, 32); num(i.toString(2).padStart(3, '0'), X, Y + 52, 50, { c: i === OK ? '#8ff0a8' : '#cfe2ff', lw: 8 }); } g.strokeStyle = '#dbe9ff'; g.lineWidth = 6; g.beginPath(); g.moveTo(50, Y + 8); g.lineTo(1030, Y + 8); g.stroke();
  word(g, t < x - .1 ? 'الحاسوب الكمي' : 'الجواب الصحيح', 540, 290, 160, { c: t < x - .1 ? '#fff' : '#8ff0a8', k: back(lin(t < x - .1 ? a + .1 : x - .1, t < x - .1 ? a + .45 : x + .25, t)) });
});
shot(() => at(312) - .1, t => {                                          // 312 the invitation, back to the first picture
  const a = at(312), w = at(312, 'w5'), k = lin(a, TL.dur, t); net(t, { cam: [1.6 - .7 * k, 7.2 + 1.0 * k, 6.1], to: [-.1, 0, -1.0], blk: ss(w, w + .5, t) >= 1 ? .55 : 0, t0: a - 1.5, tb: 1e9 }); shade(0, 700, .75); word(g, 'كيوبت', 540, 290, 200, { c: GC, k: back(lin(at(312, 'w4') - .1, at(312, 'w4') + .25, t)) }); pill(g, 'المحاضرة 1: الحوسبة الكمية', 540, 500, 66, { k: back(lin(w, w + .4, t)) });
});
export async function init(sc = 1, fb) { await fonts(fb); cv = document.getElementById('c'); cv.width = 1080 * sc; cv.height = 1920 * sc; g = cv.getContext('2d'); g.setTransform(sc, 0, 0, sc, 0, 0); f = new L.Film(sc); build(); return TL.dur; }
export function frame(t, ql = .93) { let k = 0; S.forEach((x, i) => { if (t >= x[0]()) k = i; }); g.globalAlpha = 1; S[k][1](t); const ls = Object.values(TL.lines), l = ls.find((l, i) => t >= l.s - .08 && t < (ls[i + 1] ? Math.min(ls[i + 1].s - .08, l.e + .5) : TL.dur)); if (l) { const G = g.createLinearGradient(0, 1240, 0, 1920); G.addColorStop(0, 'rgba(5,14,24,0)'); G.addColorStop(.25, 'rgba(5,14,24,.5)'); G.addColorStop(1, 'rgba(5,14,24,.6)'); g.fillStyle = G; g.fillRect(0, 1240, 1080, 680); caption(g, l, t); } return cv.toDataURL('image/jpeg', ql); }
