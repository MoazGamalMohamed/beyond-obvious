// torus3d.js: the configuration space of the double pendulum: a torus. The angle theta_1 runs along the large circle, theta_2 round the tube; one point = one position of the pendulum
import * as B from 'board'; import { TAU, PI, line, dot, K } from 'board'; import * as L from 'film/lib.js'; import { set, show, p2 } from 'film/stage.js';
const { THREE, C, mesh, phys } = L; const R0 = 1.5, R1 = .62;
export const TP = (a, b, k = 1) => { const r = R0 + R1 * k * Math.cos(b); return [r * Math.sin(a), R1 * k * Math.sin(b), r * Math.cos(a)]; };
const scene = () => set('m3torus', f => { const s = new THREE.Scene(), O = { s, c: L.cam(32, 60) }; s.background = C(0x101c23); s.environment = f.env(.9); L.sun(s, 0xfff0da, 2.4, [-4, 6, 5]); s.add(new THREE.HemisphereLight(0xbfdcec, 0x22303a, 1.3)); O.m = mesh(new THREE.TorusGeometry(R0, R1, 72, 200), phys(0x2b6f8c, { roughness: .28, clearcoat: 1 }), [0, 0, 0], { to: s, r: [PI / 2, 0, 0] }); return O; });
let cam = [0, 0, 5]; const seen = (a, b) => { const p = TP(a, b), n = [Math.cos(b) * Math.sin(a), Math.sin(b), Math.cos(b) * Math.cos(a)]; if (n[0] * (cam[0] - p[0]) + n[1] * (cam[1] - p[1]) + n[2] * (cam[2] - p[2]) <= 0) return false; for (let i = 1; i < 26; i++) { const u = i / 26, q = p.map((v, j) => v + (cam[j] - v) * u * .55 + n[j] * .03); const r = Math.hypot(q[0], q[2]) - R0; if (r * r + q[1] * q[1] < R1 * R1 * .97) return false; } return true; };
export const shotTorus = o => { cam = o.cam; show(scene(), o, { bloom: .2, ex: 1.2, sat: 1.1, con: .1, vg: .5 }); };
// a curve on the surface; hidden parts faint
export const onT = (P, o) => { for (let i = 1; i < P.length; i++) { const v = seen(...P[i]); line([p2(TP(...P[i - 1], 1.01)), p2(TP(...P[i], 1.01))], { ...o, a: (o.a ?? 1) * (v ? 1 : .34) * (o.fade ? i / P.length : 1) }); } };
export const atT = (a, b, r, c) => { const v = seen(a, b), [x, y] = p2(TP(a, b, 1.03)); dot(x, y, r, c, { a: v ? 1 : .35, glow: v ? 2.2 : 0 }); };
