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
setChain([A`فوتون يسلك طريقين`, A`السعة سهم`, A`حالة الكيوبت`, A`نجمع ثمّ نربّع`, A`إلى الكرة`]);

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
