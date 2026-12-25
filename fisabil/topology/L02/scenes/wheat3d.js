// wheat3d.js: film scenes in a field of wheat; the way every ear leans is the arrow of the lecture. Lines 102-104 (the arrow), 113-114 (waves), 201-202 (a crop circle: one whorl)
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, alpha, num, back, n1, TAU, PI } from 'board';
import * as L from 'film/lib.js'; import { wheat } from 'film/wheat.js'; import { goat } from 'film/goat.js'; import { Tube, ropeMat, wound, log } from 'film/rope.js'; const { THREE, V, C } = L;
let Z = null; const T = () => B.T, w = (id, n) => at(id, 'w' + n);
function build() { const sc = B.g.getTransform().a, f = new L.Film(sc), D = wheat(f), c = L.cam(35, 2500), g = goat(), po = log(.074, 1.22), ro = new Tube(170, 8, ropeMat()); D.s.add(g, po, ro.o); g.visible = po.visible = ro.o.visible = false; Z = { f, D, c, g, po, ro, sc }; }
const show = (o = {}) => { const { f, D, c } = Z, sd = V(...D.dir).normalize(), sp = c.position.clone().addScaledVector(sd, 900); const q0 = { fog: D.FOG, bloom: .15, vg: .40, sat: 1.12, con: .18, ex: .92, gr: .012, ...o }; if (q0.rays) q0.rays = { p: sp.toArray(), k: .35, c: 0xffd09a, rad: 2.2, far: 300, ...q0.rays }; f.hasP = false; B.g.drawImage(f.render(D.s, c, q0), 0, 0, 1920, 1080); };
const px = v => { const p = V(...v).project(Z.c); return [(p.x * .5 + .5) * 1920, (.5 - p.y * .5) * 1080, p.z]; };
const over = f => { const g = B.g; g.save(); g.shadowColor = 'rgba(6,14,20,.9)'; g.shadowBlur = 24 * g.getTransform().a; f(); f(); g.restore(); f(); };
// an arrow lying over the ears: from the ground point (x, z) along the angle a (board angle: 0 = to the right, turning towards -z)
const over3 = (x, z, a, l, o = {}) => { const h = o.h ?? .72, y = Z.D.h(x, z) + h, d = [Math.cos(a) * l / 2, -Math.sin(a) * l / 2], p = px([x - d[0], y, z - d[1]]), e = px([x + d[0], y, z + d[1]]), L2 = Math.hypot(e[0] - p[0], e[1] - p[1]); if (p[2] > 1 || e[2] > 1 || L2 < 6) return; arrow(p[0], p[1], e[0], e[1], { c: '#0d1a20', w: (o.w ?? 6) + 5, h: Math.min(34, L2 * .5) + 6, a: (o.a ?? 1) * .55 }); arrow(p[0], p[1], e[0], e[1], { c: o.c || K.c, w: o.w ?? 6, h: Math.min(34, L2 * .5), a: o.a ?? 1 }); };
const vec = (a, m) => [Math.cos(a) * m, -Math.sin(a) * m];

// ---- 102: every ear leans; the way it leans is the arrow ----
const TH = (x, z, t) => .28 + .42 * Math.sin(x * .55 + .7) * Math.cos(z * .42) + .25 * Math.sin(z * .9 - x * .3 + t * .25);
function s102() { const t = T(), { D, c } = Z, a = at('102') - .5, e = at('102', 'e'), k = io(lin(a, e, t)); D.lean((x, z) => vec(TH(x, z, t), .50 + .06 * Math.sin(t * 1.1 + x))); D.blow(t);
  L.aim(c, [lerp(-3.2, -.6, k), lerp(1.12, 1.95, k), lerp(4.6, 5.0, k)], [lerp(.6, .4, k), lerp(.95, .55, k), lerp(-3, -1.2, k)], 0, .015, t); c.fov = lerp(34, 40, k); show({ rays: { k: .45 }, dof: { f: lerp(3.4, 5.4, k), a: lerp(9, 3, k), m: 10 } });
  const u = lin(w('102', 8) - .2, e - .2, t); if (u > 0) over(() => { for (let i = -5; i <= 5; i++) for (let j = -5; j <= 2; j++) { const x = i * 1.05 + (j % 2) * .5, z = j * 1.05 - .6, d = Math.hypot(x - .2, z - 1) / 8, p = cl((u - d * .55) * 3); if (p > 0) over3(x, z, TH(x, z, t), .78 * back(p), { w: 7, a: .95 }); } }); }
export const scenes = [{ n: 'wheat3d', from: '102', f: () => { if (!Z || Z.sc !== B.g.getTransform().a) build(); s102(); } }];
