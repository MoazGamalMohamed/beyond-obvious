// kit.js: Lecture 1 (quantum computing, الكيوبت). The logic chain of the lecture and the drawings its pages share:
// the single-photon Mach-Zehnder apparatus (a source, two beam splitters, two mirrors, two detectors),
// the photon as a packet of light, amplitudes as arrows (phasors) that add then are squared, probability bars, and a first glimpse of the sphere.
import * as B from 'board';
import { setChain } from 'kit';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, clip, rgba } from 'board';
export * from 'kit';
export { plotBox, sg } from 'plots';
export { card } from 'card';

// the five logical steps, one short phrase each; page(n) lights the step we are on
setChain([A`الاحتمال لا يكفي`, A`السعة سهم`, A`حالة الكيوبت`, A`البوّابة والتداخل`, A`الامتحان`]);

// colours with a fixed meaning through the lecture
export const PH = K.y;            // the photon / its light
export const A0 = K.c;            // amplitude of path 0 (the lower arm, |0>)
export const A1 = '#ff9fc6';      // amplitude of path 1 (the left arm, |1>)
export const PATHC = '#7f97a4';   // the glass pipes of the apparatus
export const PHC = K.o;           // a phase put in one arm
export const DETC = K.g;          // a detector that clicks

export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);
export const right = (m, x, z) => x - B.wd(m, z), mid = (m, x, z) => x - B.wd(m, z) / 2;
export const src = (m, x, y, p, z = 42) => put(m, x, y, z, { al: 'c', c: K.s, a: p });   // a reference or a small grey note, centred

// ---------- the Mach-Zehnder apparatus ----------
// a square loop. Light enters from the left and meets the first splitter B1 at the lower-left corner.
// one arm runs along the bottom (path 0), one up the left side (path 1); two mirrors fold them to the
// upper-right corner B2 (the second splitter); two detectors leave B2 upward (D0) and to the right (D1).
export const MZ = { S: [150, 772], B1: [430, 772], M1: [980, 772], M2: [430, 300], B2: [980, 300], D0: [980, 128], D1: [1172, 300] };

// the point a fraction u (0..1) of the way along a list of corner points
export const along = (pts, u) => {
  let L = 0; const d = []; for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); d.push(l); L += l; }
  let e = cl(u) * L; for (let i = 1; i < pts.length; i++) { if (e <= d[i - 1] || i === pts.length - 1) { const t = cl(e / (d[i - 1] || 1)); return [lerp(pts[i - 1][0], pts[i][0], t), lerp(pts[i - 1][1], pts[i][1], t)]; } e -= d[i - 1]; }
  return pts[pts.length - 1];
};
// the routes a photon can take, as corner points
export const route = {
  in: [MZ.S, MZ.B1], a0: [MZ.B1, MZ.M1, MZ.B2], a1: [MZ.B1, MZ.M2, MZ.B2], o0: [MZ.B2, MZ.D0], o1: [MZ.B2, MZ.D1],
};

// a 45-degree bar (a splitter or a mirror) centred at x,y; kind '/' or '\'; glass = half-silvered (cyan), else a full mirror
const bar = (x, y, kind, glass, a = 1, hot = 0) => {
  const r = 46, s = kind === '/' ? -1 : 1, ax = x - r * .707, ay = y - s * r * .707, bx = x + r * .707, by = y + s * r * .707;
  alpha(a, () => {
    if (glass) { line([[ax, ay], [bx, by]], { c: '#17323d', w: 22 }); line([[ax, ay], [bx, by]], { c: hot ? '#8fe0f0' : '#6fb9cf', w: 13, a: .9 }); line([[ax, ay], [bx, by]], { c: '#dff6fb', w: 3, a: .7 }); }
    else { line([[ax, ay], [bx, by]], { c: '#0d1a21', w: 20 }); line([[ax, ay], [bx, by]], { c: '#cdd9df', w: 11 }); for (let i = -2; i <= 2; i++) { const cx = x + i * 15 * .707, cy = y + s * i * 15 * .707; line([[cx, cy], [cx - s * 12 * .707, cy - 12 * .707]], { c: '#60737d', w: 3 }); } }
  });
};
export const splitter = (x, y, kind, o = {}) => bar(x, y, kind, 1, o.a ?? 1, o.hot ?? 0);
export const mirror = (x, y, kind, o = {}) => bar(x, y, kind, 0, o.a ?? 1);

// a detector: a box with a round lens facing `dir` ([dx,dy]); it glows green and shows a ring when `lit`
export const det = (x, y, dir, o = {}) => {
  const a = o.a ?? 1, lit = o.lit ?? 0; if (a <= 0) return; const [dx, dy] = dir;
  alpha(a, () => {
    const bx = x - dx * 20, by = y - dy * 20; rrect(bx - 34, by - 34, 68, 68, 8, lit ? '#1d4a2b' : '#20323b', { s: lit ? DETC : '#61808e', w: 4 });
    dot(x + dx * 8, y + dy * 8, 15, lit ? DETC : '#3a5560'); if (lit) { dot(x + dx * 8, y + dy * 8, 15, DETC, { glow: 2.6, a }); for (let i = 0; i < 3; i++) arc(x + dx * 8, y + dy * 8, 26 + i * 12, -.6, .6, { c: DETC, w: 3, a: a * (1 - i * .3) }); }
  });
};

// the photon: a bright packet with a short wave inside, optional faint trail
export const photon = (x, y, o = {}) => {
  const r = o.r ?? 15, a = o.a ?? 1, c = o.c ?? PH; if (a <= 0) return;
  alpha(a, () => { dot(x, y, r, c, { glow: 2.8 }); dot(x, y, r * .5, '#fffbe6'); const wv = []; for (let i = -r; i <= r; i++) wv.push([x + i, y - r * .32 * Math.sin(i / r * TAU)]); line(wv, { c: '#fffbe6', w: 2.4, a: .8 }); });
};

// an amplitude as an arrow from (x,y): length `len`, angle `ang` (0 = to the right, grows anticlockwise); optional faint unit ring behind it
export const phasor = (x, y, ang, len, o = {}) => {
  const a = o.a ?? 1, c = o.c ?? A0; if (a <= 0 || len <= 0) return;
  if (o.ring) ring(x, y, o.ring, { c: '#3a5560', w: 2.5, a: a * .7 });
  arrow(x, y, x + len * Math.cos(ang), y - len * Math.sin(ang), { c, w: o.w ?? 7, h: o.h ?? 18, a });
};

// a probability bar: a column of height `p` (0..1) times H, filled to its colour, with a thin frame and its value on top
export const probBar = (x, y, wdt, H, p, o = {}) => {
  const a = o.a ?? 1, c = o.c ?? A0; if (a <= 0) return;
  alpha(a, () => { rrect(x, y - H, wdt, H, 6, 'rgba(8,18,24,.5)', { s: '#5f7883', w: 3 }); const h = H * cl(p); rrect(x, y - h, wdt, h, 6, rgba(c, .85)); if (o.cap) put(o.cap, x + wdt / 2, y + 52, 46, { al: 'c', c: K.w }); });
};

// a first glimpse of the sphere (Lecture 2): a circle with its poles |0>,|1> and a state arrow at angles th, ph
export const bloch = (x, y, R, o = {}) => {
  const a = o.a ?? 1, th = o.th ?? .9, ph = o.ph ?? .5; if (a <= 0) return;
  alpha(a, () => {
    ring(x, y, R, { c: '#4a6570', w: 4 });
    const ell = []; for (let i = 0; i <= 60; i++) { const t = i / 60 * TAU; ell.push([x + R * Math.cos(t), y + R * .32 * Math.sin(t)]); } line(ell, { c: '#3a5560', w: 2.5, a: .8 });
    line([[x, y - R], [x, y + R]], { c: '#30454f', w: 2, dash: [8, 8] });
    dot(x, y - R, 7, K.w); dot(x, y + R, 7, K.w); put(M`|0\rangle`, x, y - R - 20, 46, { al: 'c', c: A0 }); put(M`|1\rangle`, x, y + R + 52, 46, { al: 'c', c: A1 });
    const sx = x + R * Math.sin(th) * Math.cos(ph) * 1, sy = y - R * Math.cos(th); arrow(x, y, sx, sy, { c: K.y, w: 6, h: 18 }); dot(sx, sy, 8, K.y, { glow: 2 });
  });
};


// ---------- added for the long lecture ----------
export { chip, clock, debt, TM, ball, shade } from 'parts';
const seg2 = (P, o) => line(P, o);
// the interferometer seen from above, drawn round (0,0), about 1000 x 640. o.a, o.two (second splitter), o.phase (0..1 the box of the phase), o.block, o.l0 o.l1 (light at exits 0, 1), o.ph = [[route points, u, colour, alpha]...], o.names
export const MP = { S: [-560, 220], B1: [-300, 220], M1: [240, 220], M2: [-300, -190], B2: [240, -190], D0: [240, -340], D1: [430, -190] };
export const RT = { a0: ['B1', 'M1', 'B2'], a1: ['B1', 'M2', 'B2'], in: ['S', 'B1'], w00: ['S', 'B1', 'M1', 'B2', 'D0'], w01: ['S', 'B1', 'M1', 'B2', 'D1'], w10: ['S', 'B1', 'M2', 'B2', 'D0'], w11: ['S', 'B1', 'M2', 'B2', 'D1'] };
export const pts = k => (Array.isArray(k) ? k : RT[k]).map(q => MP[q]);
export const mzi = (x, y, s, o = {}) => { const a = o.a ?? 1; if (a <= 0) return; alpha(a, () => group(x, y, s, () => {
  const two = o.two ?? 1, G = (k, c, w = 7, al = 1) => seg2(pts(k), { c, w, a: al }); G('in', PH, 6, .55); G('a0', A0, 9, .85); G('a1', A1, 9, .85); if (two) { seg2([MP.B2, MP.D0], { c: PH, w: 6 + 5 * (o.l0 ?? 0), a: .2 + .7 * (o.l0 ?? .4) }); seg2([MP.B2, MP.D1], { c: PH, w: 6 + 5 * (o.l1 ?? 0), a: .2 + .7 * (o.l1 ?? .4) }); }
  rrect(-660, 172, 104, 96, 14, '#33434b', { s: '#8ea3ae', w: 5 }); dot(-582, 220, 15, '#ff9a3c', { glow: 2.6 }); splitter(...MP.B1, '/'); mirror(...MP.M1, '/'); mirror(...MP.M2, '/'); if (two) splitter(...MP.B2, '/');
  if (o.phase) { const v = o.phase; alpha(v, () => { rrect(-88, -236, 96, 92, 12, '#3a2a14', { s: K.o, w: 5 }); put(M`\varphi`, -40, -172, 74, { al: 'c', c: K.o }); }); }
  if (o.block) { const b = o.block; alpha(cl(b), () => rrect(-352, -30 - (1 - cl(b)) * 80, 104, 34, 8, '#c4402f', { s: '#ffb3a6', w: 4 })); }
  if (two) { det(MP.D0[0], MP.D0[1] - 14, [0, 1], { lit: o.l0 > .02 ? o.l0 : 0 }); det(MP.D1[0] + 14, MP.D1[1], [-1, 0], { lit: o.l1 > .02 ? o.l1 : 0 }); }
  (o.ph || []).forEach(([r, u, c, al]) => { if (u > 0 && u < 1) { const [X, Y] = along(pts(r), u); photon(X, Y, { r: 17, c: c || PH, a: al ?? 1 }); } });
  if (o.names) alpha(o.names, () => { num(0, -20, 300, 84, { al: 'c', c: A0 }); num(1, -366, 40, 84, { al: 'c', c: A1 }); }); if (o.exits) alpha(o.exits, () => { num(0, 318, -330, 76, { al: 'c', c: K.y }); num(1, 440, -96, 76, { al: 'c', c: K.y }); });
})); };
// an arrow from a point, mathematical angle; returns its end
export const vec = (x, y, len, ang, c, o = {}) => { const X = x + len * Math.cos(ang), Y = y - len * Math.sin(ang); if (len > 2 && (o.p ?? 1) > 0) arrow(x, y, X, Y, { c, w: o.w ?? 12, h: o.h ?? 38, p: o.p ?? 1, a: o.a ?? 1 }); return [X, Y]; };
// a dial with an arrow that starts to the right (mathematical angle), so it looks the same as on the complex plane
export const dial = (x, y, r, amp, ang, c, o = {}) => { const a = o.a ?? 1; if (a <= 0) return; alpha(a, () => { const g = B.g, G = g.createRadialGradient(x - r * .3, y - r * .35, r * .1, x, y, r); G.addColorStop(0, '#24485a'); G.addColorStop(1, '#122730'); g.fillStyle = G; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); ring(x, y, r, { c: '#9fc6d5', w: Math.max(3, r * .04) }); for (let i = 0; i < 8; i++) { const k = i / 8 * TAU; line([[x + r * .9 * Math.cos(k), y + r * .9 * Math.sin(k)], [x + r * .97 * Math.cos(k), y + r * .97 * Math.sin(k)]], { c: '#9fc6d5', w: r * .025, a: .8 }); } if (o.swp && Math.abs(ang) > .03) arc(x, y, r * .42, 0, ang, { c: PHC, w: r * .06 }); if (amp > .01) vec(x, y, r * .84 * amp, ang, c, { w: Math.max(5, r * .085), h: Math.min(r * .3, r * .5 * amp) }); dot(x, y, r * .06, c); }); };
export const barV = (x, y, wd, H, p, c, o = {}) => { alpha(o.a ?? 1, () => { rrect(x - wd / 2, y - H, wd, H, 10, 'rgba(6,14,19,.6)', { s: '#8ea3ae', w: 4 }); const h = (H - 8) * cl(p); if (h > 1) rrect(x - wd / 2 + 5, y - 4 - h, wd - 10, h, 7, c); if (o.cap) put(o.cap, x, y + (o.dy ?? 62), o.z ?? 54, { al: 'c', c: o.cc || K.w }); }); };
export const coin = (x, y, r, turn, o = {}) => { const c = Math.cos(turn), k = Math.max(.06, Math.abs(c)); alpha(o.a ?? 1, () => { const g = B.g; g.save(); g.translate(x, y); g.scale(k, 1); const G = g.createRadialGradient(-r * .3, -r * .4, r * .1, 0, 0, r); G.addColorStop(0, '#ffeeb0'); G.addColorStop(1, '#b3842c'); g.fillStyle = G; g.beginPath(); g.arc(0, 0, r, 0, TAU); g.fill(); g.restore(); if (k > .1) group(x, y, 1, () => { g.save(); g.scale(k, 1); ring(0, 0, r * .8, { c: '#8a6420', w: r * .05 }); num(c > 0 ? 0 : 1, 0, r * .36, r * 1.05, { al: 'c', c: '#5a3d10' }); g.restore(); }); }); };
export const box = (x, y, w, h, c = '#9fb4bf', a = 1, fill = 'rgba(10,22,29,.72)') => { if (a > 0) alpha(a, () => rrect(x, y, w, h, 20, fill, { s: c, w: 4 })); };
export const cl01 = cl;
