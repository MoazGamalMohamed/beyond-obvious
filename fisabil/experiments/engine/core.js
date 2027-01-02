// core.js : one 2D canvas (1920x1080) on which a three.js picture is laid first and text and graphs are drawn on top. Everything is a pure function of the time t.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
export { THREE };
export const W = 1920, H = 1080, TAU = Math.PI * 2;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k;
export const lin = (t, a, b) => clamp((t - a) / (b - a)), ease = x => { x = clamp(x); return x * x * (3 - 2 * x); }, sm = (t, a, b) => ease(lin(t, a, b));
export const back = x => { x = clamp(x); const c = 1.5; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
export const env = (t, a, b, i = .4, o = .4) => Math.min(sm(t, a, a + i), 1 - sm(t, b - o, b));          // in and out again
export const rnd = (n, k = 0) => { let h = Math.imul(Math.floor(n * 1000) ^ 0x9e3779b9, 0x85ebca6b) ^ Math.imul(k + 77, 0xc2b2ae35); h = Math.imul(h ^ h >>> 15, 0x2c1b3c6d); h = Math.imul(h ^ h >>> 12, 0x297a2d39); return ((h ^ h >>> 15) >>> 0) / 4294967296; };
export const mix3 = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
export const C = { ink: '#08121f', text: '#f3efe4', dim: '#9fb0c2', gold: '#ffc94d', cyan: '#5fd6ff', zns: '#8dffb0', red: '#ff6b57', alpha: '#ffb84a', silver: '#d6dee8' };

let g, cv, gl, pm, scale = 1, lastKey = '';
export const ctx = () => g;
export function init(s = 1) {
  scale = s; cv = document.getElementById('c'); cv.width = W * s; cv.height = H * s; g = cv.getContext('2d', { alpha: false }); g.direction = 'rtl';
  gl = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: true }); gl.setPixelRatio(1); gl.setSize(W * s, H * s, false); gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFSoftShadowMap;
  gl.toneMapping = THREE.ACESFilmicToneMapping; gl.outputColorSpace = THREE.SRGBColorSpace; pm = new THREE.PMREMGenerator(gl);
}
let roomTex; export const room = () => roomTex ??= pm.fromScene(new RoomEnvironment(), .03).texture;
export const gldom = () => gl.domElement;
// draw3(scene, cam, key): the 3D picture goes on the canvas. With the same key as last time the old picture is used again (a still camera costs nothing)
export function draw3(sc, cam, { key = '', expo = 1, a = 1, x = 0, y = 0, w = W, h = H } = {}) {
  if (!key || key !== lastKey) { gl.toneMappingExposure = expo; if (cam.isPerspectiveCamera) { cam.aspect = w / h; cam.updateProjectionMatrix(); } gl.setScissorTest(w !== W || h !== H); const s = scale; gl.setViewport(0, (H - h) * s, w * s, h * s); gl.setScissor(0, (H - h) * s, w * s, h * s); gl.clear(); gl.render(sc, cam); lastKey = key; }
  g.save(); g.globalAlpha = a; g.drawImage(gl.domElement, 0, 0, w * scale, h * scale, x, y, w, h); g.restore();
}
export const begin = () => { g.setTransform(scale, 0, 0, scale, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.shadowBlur = 0; g.direction = 'rtl'; };
export const fill = c => { g.fillStyle = c; g.fillRect(0, 0, W, H); };
export const jpg = q => cv.toDataURL('image/jpeg', q);

// ---------- text
export const F = (px, wt = 700) => `${wt} ${px}px Cairo, sans-serif`;
// numbers like 10²⁴: the font's small raised digits differ in size, so the power is drawn as small normal digits
const SUP = /[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]/, UPS = '⁰¹²³⁴⁵⁶⁷⁸⁹⁻', DNS = '0123456789−';
function power(s, x, y, px, o) {
  const P = s.split(/([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)/).filter(Boolean).map(p => SUP.test(p) ? { s: [...p].map(c => DNS[UPS.indexOf(c)]).join(''), px: px * .6, dy: -px * .36 } : { s: p, px, dy: 0 });
  g.save(); for (const p of P) { g.font = o.font ? `${o.wt} ${p.px}px ${o.font}` : F(p.px, o.wt); p.w = g.measureText(p.s).width; } g.restore();
  const w = P.reduce((q, p) => q + p.w, 0); let u = x - (o.al === 'center' ? w / 2 : o.al === 'right' ? w : 0); for (const p of P) { txt(p.s, u, y + p.dy, p.px, { ...o, al: 'left', dir: 'ltr' }); u += p.w; } return w;
}
export function txt(s, x, y, px, { c = C.text, a = 1, wt = 700, al = 'center', font, sh = 0, out = 0, dir = 'rtl', base = 'middle' } = {}) {
  if (a <= 0) return 0; if (SUP.test(s) && !/[\u0600-\u06ff]/.test(s)) return power(String(s).replace(/[\u2066\u2069]/g, ''), x, y, px, { c, a, wt, al, font, sh, out, base }); if (dir === 'rtl') s = String(s).replace(/[\d.,]+[°%]/g, m => '\u2066' + m + '\u2069');          // the sign stays on the right of its number
  g.save(); g.direction = dir; g.globalAlpha *= a; g.font = font ? `${wt} ${px}px ${font}` : F(px, wt); g.textAlign = al; g.textBaseline = base;
  if (sh) { g.shadowColor = 'rgba(0,0,0,.85)'; g.shadowBlur = sh; } if (out) { g.strokeStyle = 'rgba(4,10,18,.9)'; g.lineWidth = out; g.lineJoin = 'round'; g.strokeText(s, x, y); } g.fillStyle = c; g.fillText(s, x, y); const w = g.measureText(s).width; g.restore(); return w;
}
// two-language label: Arabic over its English name
export const duo = (ar, en, x, y, px, o = {}) => { txt(ar, x, y, px, { sh: 14, ...o }); if (en) txt(en, x, y + px * .92, px * .56, { sh: 12, ...o, c: o.ec ?? C.dim, dir: 'ltr', wt: 600 }); };
export function rr(x, y, w, h, r, f, st, lw = 2) { g.beginPath(); g.roundRect(x, y, w, h, r); if (f) { g.fillStyle = f; g.fill(); } if (st) { g.strokeStyle = st; g.lineWidth = lw; g.stroke(); } }
export function pill(s, x, y, px, { c = C.ink, bg = C.gold, a = 1, st } = {}) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.font = F(px, 800); const w = g.measureText(s).width + px * 1.3, h = px * 1.75; rr(x - w / 2, y - h / 2, w, h, h / 2, bg, st); g.restore(); txt(s, x, y + px * .06, px, { c, a, wt: 800 }); }
// tag: says what the picture is (real measurement, simulation, drawing)
export function tag(kind, a = 1, year = 1913) {
  const T = { real: ['قياس حقيقيّ', `measured data, ${year}`, C.gold], sim: ['محاكاة', 'simulation', C.cyan], draw: ['رسم توضيحيّ', 'illustration', '#c9b8ff'] }[kind]; if (a <= 0) return;
  g.save(); g.globalAlpha *= a; rr(54, 50, 330, 74, 14, 'rgba(6,14,24,.72)', T[2], 2.5); g.fillStyle = T[2]; g.beginPath(); g.arc(86, 87, 8, 0, TAU); g.fill(); txt(T[0], 112, 76, 27, { al: 'left', c: T[2], wt: 800 }); txt(T[1], 112, 105, 18, { al: 'left', dir: 'ltr', c: C.dim, wt: 600 }); g.restore();
}
export function glow(x, y, r, col, a = 1) { if (col.length === 4) col = col.replace(/[^#]/g, '$&$&'); if (a <= 0 || r <= 0) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha *= Math.min(1, a); const G = g.createRadialGradient(x, y, 0, x, y, r); G.addColorStop(0, col); G.addColorStop(.25, col + '88'); G.addColorStop(1, col + '00'); g.fillStyle = G; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
export function line(pts, c, w, { a = 1, k = 1, dash } = {}) { if (a <= 0 || pts.length < 2) return; g.save(); g.globalAlpha *= a; g.strokeStyle = c; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; if (dash) g.setLineDash(dash); g.beginPath(); k = Math.max(0, Math.min(1, k)); const n = (pts.length - 1) * k; g.moveTo(...pts[0]); for (let i = 1; i <= Math.floor(n); i++) g.lineTo(...pts[i]); const j = Math.floor(n), f = n - j; if (f > 0 && j + 1 < pts.length) g.lineTo(lerp(pts[j][0], pts[j + 1][0], f), lerp(pts[j][1], pts[j + 1][1], f)); g.stroke(); g.restore(); }
export function sweep(t, x, y, w, h, c = '#9fd0ff', a = .22, v = .31) { const u = x + w * (1.3 * ((t * v) % 1) - .15), G = g.createLinearGradient(u - 130, 0, u + 130, 0); g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.globalCompositeOperation = 'lighter'; g.globalAlpha *= a; G.addColorStop(0, c + '00'); G.addColorStop(.5, c); G.addColorStop(1, c + '00'); g.fillStyle = G; g.fillRect(u - 130, y, 260, h); g.restore(); }
export function disc(x, y, r, f, st, lw = 2, a = 1) { g.save(); g.globalAlpha *= a; g.beginPath(); g.arc(x, y, Math.max(0, r), 0, TAU); if (f) { g.fillStyle = f; g.fill(); } if (st) { g.strokeStyle = st; g.lineWidth = lw; g.stroke(); } g.restore(); }
export function vignette(k = .55) { const G = g.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, H * 1.05); G.addColorStop(0, 'rgba(0,0,0,0)'); G.addColorStop(1, `rgba(0,0,0,${k})`); g.fillStyle = G; g.fillRect(0, 0, W, H); }
export const back2 = (c1 = '#13263a', c2 = '#060c15', x = W / 2, y = H * .42) => { const G = g.createRadialGradient(x, y, 50, x, y, W * .68); G.addColorStop(0, c1); G.addColorStop(1, c2); g.fillStyle = G; g.fillRect(0, 0, W, H); };
const v = new THREE.Vector3(); export const proj = (p, cam, x = 0, y = 0, w = W, h = H) => { cam.updateMatrixWorld(); v.set(...p).project(cam); return [x + (v.x + 1) / 2 * w, y + (1 - v.y) / 2 * h]; };
// pointer line from a 3D point to a label
export function callout(p, q, ar, en, a, { c = C.text, px = 38, al } = {}) { if (a <= 0) return; const k = ease(a); line([p, [lerp(p[0], q[0], k), lerp(p[1], q[1], k)]], 'rgba(255,255,255,.75)', 2.5, { a }); disc(p[0], p[1], 6, C.gold, null, 0, a); const r = q[0] >= p[0]; duo(ar, en, q[0] + (r ? 14 : -14), q[1] - px * .25, px, { a: lin(a, .4, 1), c, out: 7, al: al ?? (r ? 'left' : 'right') }); }

// ---------- 3D helpers
export const mat = (c, r = .5, m = 0, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: r, metalness: m, ...o });
export const mesh = (geo, m, p = [0, 0, 0], r = [0, 0, 0], sh = true) => { const o = new THREE.Mesh(geo, m); o.position.set(...p); o.rotation.set(...r); o.castShadow = o.receiveShadow = sh; return o; };
export const cyl = (r, h, m, p, rot, n = 64, r2 = r) => mesh(new THREE.CylinderGeometry(r2, r, h, n), m, p, rot);
export const group = (...k) => { const o = new THREE.Group(); o.add(...k); return o; };
export const lathe = (pts, m, n = 96, a0 = 0, a1 = TAU) => mesh(new THREE.LatheGeometry((pts[0][1] > pts.at(-1)[1] ? pts.slice().reverse() : pts).map(p => new THREE.Vector2(...p)), n, a0, a1), m);
export function look(cam, p, q, fov) { cam.position.set(...p); cam.up.set(0, 1, 0); cam.lookAt(...q); if (fov) cam.fov = fov; cam.updateProjectionMatrix(); return cam; }
export function glowSprite(col, s, a = 1) { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), G = x.createRadialGradient(64, 64, 0, 64, 64, 64); G.addColorStop(0, '#fff'); G.addColorStop(.18, col); G.addColorStop(.5, col + '44'); G.addColorStop(1, col + '00'); x.fillStyle = G; x.fillRect(0, 0, 128, 128); const o = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: a, toneMapped: false })); o.scale.setScalar(s); return o; }
