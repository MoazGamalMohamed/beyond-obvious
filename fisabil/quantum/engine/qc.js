// qc.js: drawings that several lectures of the quantum computing course share (taken from Lecture 1): the interferometer seen from above, amplitudes as arrows and dials,
// bars of probability, the coin, the gate, the measuring device, a real clock, a compass needle, the state |psi>. Colours keep one meaning through the whole course.
import * as B from 'board';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, clip, rgba } from 'board';
export * from 'kit';
export { plotBox, sg } from 'plots';
export { chip, clock, debt, TM, ball as marble, shade, mri, knob } from 'parts';

export const PH = K.y;            // the photon and its light; the state (its arrow r on the sphere)
export const A0 = K.c;            // answer 0: amplitude alpha, path 0, needle up
export const A1 = '#ff9fc6';      // answer 1: amplitude beta, path 1, needle down
export const PHC = K.o;           // a phase: the angle between two arrows, phi on the sphere, the shadow on its floor
export const THC = K.p;           // the polar angle theta, which divides the probability
export const DETC = K.g;          // what asks and answers: the detector, the arrow n of the question

export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);
export const src = (m, x, y, p, z = 42) => put(m, x, y, z, { al: 'c', c: K.s, a: p });   // a reference or a small grey note, centred

// the point a fraction u (0..1) of the way along a list of corner points
export const along = (pts, u) => {
  let L = 0; const d = []; for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); d.push(l); L += l; }
  let e = cl(u) * L; for (let i = 1; i < pts.length; i++) { if (e <= d[i - 1] || i === pts.length - 1) { const t = cl(e / (d[i - 1] || 1)); return [lerp(pts[i - 1][0], pts[i][0], t), lerp(pts[i - 1][1], pts[i][1], t)]; } e -= d[i - 1]; }
  return pts[pts.length - 1];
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
// the interferometer seen from above, drawn round (0,0), about 1000 x 640. o.a, o.two (second splitter), o.phase (0..1 the box of the phase), o.block, o.l0 o.l1 (light at exits 0, 1), o.ph = [[route points, u, colour, alpha]...], o.names
export const MP = { S: [-560, 220], B1: [-300, 220], M1: [240, 220], M2: [-300, -190], B2: [240, -190], D0: [240, -340], D1: [430, -190] };
export const RT = { a0: ['B1', 'M1', 'B2'], a1: ['B1', 'M2', 'B2'], in: ['S', 'B1'], w00: ['S', 'B1', 'M1', 'B2', 'D0'], w01: ['S', 'B1', 'M1', 'B2', 'D1'], w10: ['S', 'B1', 'M2', 'B2', 'D0'], w11: ['S', 'B1', 'M2', 'B2', 'D1'] };
export const pts = k => (Array.isArray(k) ? k : RT[k]).map(q => MP[q]);
export const mzi = (x, y, s, o = {}) => { const a = o.a ?? 1; if (a <= 0) return; alpha(a, () => group(x, y, s, () => {
  const two = o.two ?? 1, G = (k, c, w = 7, al = 1) => line(pts(k), { c, w, a: al }); G('in', PH, 6, .55); G('a0', A0, 9, .85); G('a1', A1, 9, .85); if (two) { line([MP.B2, MP.D0], { c: PH, w: 6 + 5 * (o.l0 ?? 0), a: .2 + .7 * (o.l0 ?? .4) }); line([MP.B2, MP.D1], { c: PH, w: 6 + 5 * (o.l1 ?? 0), a: .2 + .7 * (o.l1 ?? .4) }); }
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
// a gate: a square with its letter; a device that answers 0 or 1
export const gate = (x, y, s, m, c = K.c, a = 1) => { if (a > 0) alpha(a, () => { rrect(x - s, y - s, 2 * s, 2 * s, 14, '#16303b', { s: c, w: 7 }); put(m, x, y + s * .42, s * 1.2, { al: 'c', c }); }); };
export const meter = (x, y, s, val, k = 1) => group(x, y, s, () => { rrect(-120, -84, 240, 168, 18, '#20323b', { s: '#8ea3ae', w: 6 }); rrect(-94, -60, 188, 120, 10, '#07130d'); if (val !== null && k > 0) num(val, 0, 38, 118, { al: 'c', c: K.g, a: k }); });
export const PSI = M`\Y{|\psi\rangle}=\Cy{\alpha}\,|0\rangle+\Pk{\beta}\,|1\rangle`;
// a clock on the wall that shows h hours (a real number) of twelve
export const wall = (x, y, r, h, o = {}) => { const g = B.g, G = g.createRadialGradient(x - r * .3, y - r * .4, r * .1, x, y, r * 1.1); G.addColorStop(0, '#fbf6e6'); G.addColorStop(1, '#d9cfb4'); g.save(); g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = r * .16; dot(x, y, r * 1.1, '#5b4632'); g.restore(); g.fillStyle = G; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); for (let i = 0; i < 60; i++) { const a = i / 60 * TAU, k = i % 5 ? .93 : .84; line([[x + r * k * Math.sin(a), y - r * k * Math.cos(a)], [x + r * .97 * Math.sin(a), y - r * .97 * Math.cos(a)]], { c: '#3a3024', w: r * (i % 5 ? .010 : .030) }); }
  const hd = (a, l, w) => line([[x - r * .12 * Math.sin(a), y + r * .12 * Math.cos(a)], [x + r * l * Math.sin(a), y - r * l * Math.cos(a)]], { c: o.c || '#2a2018', w }); hd(h / 12 * TAU, .52, r * .075); hd(h * TAU, .78, r * .045); dot(x, y, r * .06, '#b2402f'); };
// a compass needle: the bright half points along the mathematical angle a
export const needle = (x, y, l, a, o = {}) => { const c = Math.cos(a), s = -Math.sin(a), n = [-s, c], k = o.k ?? .17, P = (u, v) => [x + l * (u * c + v * k * n[0]), y + l * (u * s + v * k * n[1])]; alpha(o.a ?? 1, () => { if (o.glow) dot(x, y, l * .62, o.c || '#ff6a5c', { a: .16 * o.glow }); poly([P(1, 0), P(0, 1), P(0, 0)], B.rgba(o.c || '#ff6a5c', 1)); poly([P(1, 0), P(0, -1), P(0, 0)], o.c ? shade2(o.c, .72) : '#c9443a'); poly([P(-1, 0), P(0, 1), P(0, 0)], '#e9eef0'); poly([P(-1, 0), P(0, -1), P(0, 0)], '#b4c0c6'); dot(x, y, l * .075, '#26343c'); dot(x, y, l * .04, '#e8d9a8'); }); };
const shade2 = (c, k) => { const n = parseInt(c.slice(1), 16); return `rgb(${(n >> 16) * k | 0},${(n >> 8 & 255) * k | 0},${(n & 255) * k | 0})`; };
// a sheet of paper with the title of a work and its reference; mk = a marker drawn over the title
export const sheet = (x, y, W2, a, rot, jour, T1, T2, au, mk = 0) => { if (a <= 0) return; alpha(a, () => { const g = B.g; g.save(); g.translate(x, y); g.rotate(rot); g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 26; rrect(-W2 / 2, -142, W2, 272, 6, '#f7f4ea'); g.shadowColor = 'transparent'; put(jour, -W2 / 2 + 36, -98, 32, { c: '#6b6a60' }); line([[-W2 / 2 + 36, -78], [W2 / 2 - 36, -78]], { c: '#b9b4a2', w: 2 }); if (mk > 0) { const b = B.span(T1, -W2 / 2 + 36, -14, 38, 0, -1); g.fillStyle = 'rgba(255,214,74,.75)'; g.fillRect(b[0] - 6, -58, (b[2] - b[0] + 12) * mk, 62); } put(T1, -W2 / 2 + 36, -14, 38, { c: '#1a1a18' }); if (T2) put(T2, -W2 / 2 + 36, 40, 36, { c: '#1a1a18' }); put(au, -W2 / 2 + 36, 104, 32, { c: '#55544c' }); g.restore(); }); };
// ---------- writing over a film scene ----------
export const over = f => { const g = B.g; g.save(); g.shadowColor = 'rgba(2,6,10,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
export const cap = (a, m, x, y, z, o = {}) => { if (a > 0) over(() => put(m, x, y, z, { ...o, p: 1, a })); };
export const f1 = (id, n, d = .6, off = 0) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : w(id, n)) - off);
export const veil = (a, y0 = 640) => { if (a <= 0) return; const g = B.g, d = g.createLinearGradient(0, y0, 0, 1080); d.addColorStop(0, 'rgba(4,8,12,0)'); d.addColorStop(.6, `rgba(4,8,12,${.62 * a})`); d.addColorStop(1, `rgba(4,8,12,${.88 * a})`); g.fillStyle = d; g.fillRect(0, y0, 1920, 1080 - y0); };
export const dim = a => { if (a > 0) { B.g.fillStyle = `rgba(4,9,13,${a})`; B.g.fillRect(0, 0, 1920, 1080); } };
export const mix3 = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
export const EN = { al: 'r', c: K.c };                                                  // the English name: cyan, to the left of its Arabic name
