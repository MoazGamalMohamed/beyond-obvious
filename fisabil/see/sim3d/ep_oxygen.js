// FS-V «لو الأكسجين في الهوا زاد كل يوم؟» — oxygen in the air rises 1 point a day, from 21% to 35%.
// Facts: air today is ~21% oxygen, ~78% nitrogen. About 300 million years ago (Carboniferous) models put oxygen near
// 35% (R. Berner, Yale) and griffinflies like Meganeura reached ~75 cm wingspan, among the largest flying insects
// ever. A leading (debated) hypothesis links the giants to the oxygen, since insects breathe through tiny tubes
// (tracheae) by diffusion (Graham & Gans; Discover Magazine). More oxygen also makes things burn more easily.
// In the episode the dragonflies' wingspan follows the oxygen: 10 cm at 21% -> 75 cm at 35% (illustrating the idea).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

let im, S = [];
const NB = 90, CX = -20, CZ = 40;
const O2 = d => 21 + d;
const WS = d => 0.10 * Math.exp(Math.log(7.5) * d / 14);      // wingspan (m)
const hero = t => { const a = 0.3 * t; return [CX + 2 * Math.cos(a), 2.2 + 0.3 * Math.sin(1.1 * t), CZ + 2 * Math.sin(a), a]; };
function heroShot(d, t, side = 1) {
  const [x, y, z, a] = hero(t), k = 1.2 * WS(d) + 1.5;             // camera outside the circle, a bit below
  return { p: [x + Math.cos(a) * k * side + Math.sin(a) * 0.4 * k, y + 0.45 * k, z + Math.sin(a) * k * side - Math.cos(a) * 0.4 * k], look: [x, y + 0.42 * k, z], fov: 55 };
}
export default makeEpisode({
  title: 'لو الأكسجين في الهوا زاد كل يوم؟',
  hook: 'ده شكل الجنينة بعد ١٤ يوم!',
  end: 14, hookShot: 'FLY', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    FLY: { p: [-16, 2.0, 47.5], p2: [-17, 2.1, 46.5], look: [-20, 2.4, 40], fov: 60 },
    FLY2: { p: [-30, 4, 52], p2: [-28, 4.2, 50], look: [-20, 2.6, 40], fov: 58 },
  }),
  stages: [
    [4.3, 8.0, 'FLY', 0, 0, 'النهارده: الهوا فيه ٢١٪ أكسجين', 'وحوالي ٧٨٪ نيتروجين'],
    [8.0, 11.5, 'FLY2', 0, 4, 'الأكسجين بيزيد ١٪ كل يوم…', ''],
    [11.5, 15.0, 'FLY', 4, 8, 'اليعاسيب بدأت تكبر!', 'الحشرات بتتنفس من أنابيب صغيرة جوه جسمها'],
    [15.0, 18.5, 'FLY2', 8, 11, 'يعسوب أكبر من العصفورة!', 'جناح العصفورة حوالي ٢٣ سم'],
    [18.5, 22.0, 'FLY', 11, 14, 'زي الأرض من ٣٠٠ مليون سنة!', 'الأكسجين ساعتها كان حوالي ٣٥٪'],
    [22.0, 26.0, 'FLY2', 14, 14, 'يعسوب جناحه ٧٥ سم!', 'زي الميجانيورا: من أكبر الحشرات اللي طارت'],
    [26.0, 30.0, 'PARK', 14, 14, 'الجنينة مليانة يعاسيب عملاقة.', ''],
    [30.0, 38.0, 'FLY', 14, 14, 'بس الحرايق كانت هتبقى أسهل بكتير!', 'الأكسجين الزيادة بيخلي الحاجات تولع أسرع'],
  ],
  num: d => AR(Math.round(O2(d))) + '٪',
  lbl: 'نسبة الأكسجين في الهوا',
  stats: d => ['جناح اليعسوب: ' + AR(Math.round(WS(d) * 100)) + ' سم', d < 8 ? 'الناس بتتمشى' : 'الناس بتبص لفوق'],
  ask: 'تحب تشوف يعسوب جناحه ٧٥ سم؟',
  state: (d, t) => {
    const o = { people: 0.7 };
    if (t >= 4.3 && t < 30.0) { o.shot = heroShot(d, t, (t >= 11.5 && t < 15) || t >= 26 ? -1 : 1); o.k = 0; }
    if (t >= 30.0) { o.shot = heroShot(d, t, 1); o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C, R = C.rng(13);
    for (const tr of C.trees) { const q = tr.g.position; if (Math.hypot(q.x - CX, q.z - CZ) < 22) q.y = -80; }
    // dragonfly, wingspan 1 (scaled per frame), body along +x
    const wing = (x, z, len, w) => [new THREE.PlaneGeometry(w, len), 0xbfe6ff, { p: [x, 0.02, z * (len / 2 + 0.03)], r: [-Math.PI / 2, 0, z * 0.08] }];
    const geo = merged(C, [
      [new THREE.CylinderGeometry(0.03, 0.018, 0.62, 8), 0x19b8ff, { p: [-0.22, 0, 0], r: [0, 0, Math.PI / 2] }],
      [new THREE.SphereGeometry(0.055, 10, 8), 0x1590d8, { p: [0.06, 0, 0], s: [1.6, 1, 1] }],
      [new THREE.SphereGeometry(0.035, 10, 8), 0x35e07a, { p: [0.15, 0.01, 0.035] }], [new THREE.SphereGeometry(0.035, 10, 8), 0x35e07a, { p: [0.15, 0.01, -0.035] }],
      wing(0.08, 1, 0.47, 0.09), wing(0.08, -1, 0.47, 0.09), wing(-0.03, 1, 0.43, 0.085), wing(-0.03, -1, 0.43, 0.085),
    ]);
    im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.3, metalness: 0.2, transparent: true, opacity: 0.92, side: THREE.DoubleSide }), NB);
    im.frustumCulled = false; C.scene.add(im);
    for (let i = 0; i < NB; i++) S.push([R(), R(), R(), R(), R()]);
  },
  update(C, st) {
    const { THREE } = C, t = st.t, ws = WS(st.d), n = Math.round(10 + 80 * Math.min(1, st.d / 10));
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3();
    const area = 3.5 + 12 * Math.min(1, st.d / 12);
    for (let i = 0; i < NB; i++) {
      if (i >= n) { m4.makeScale(0, 0, 0); im.setMatrixAt(i, m4); continue; }
      if (i === 0) {                                               // the hero the camera follows
        const [x, y, z, a] = hero(t); v.set(x, y, z); e.set(0, -a - Math.PI / 2, 0); q.setFromEuler(e);
        sc.set(ws, ws, ws * (0.8 + 0.2 * Math.sin(t * 30))); m4.compose(v, q, sc); im.setMatrixAt(i, m4); continue;
      }
      const r = S[i], w = (0.25 + 0.35 * r[3]) * (r[4] < 0.5 ? 1 : -1), a = r[0] * 6.283 + t * w;
      const rr = (0.25 + 0.75 * r[1]) * area;
      v.set(CX + Math.cos(a) * rr, 1.0 + r[2] * (1.6 + 5 * ws) + 0.4 * Math.sin(t * 1.3 + i), CZ + Math.sin(a) * rr * 0.7);
      e.set(0.1 * Math.sin(t * 2 + i), -a - Math.sign(w) * Math.PI / 2, 0.05 * Math.sin(t * 5 + i)); q.setFromEuler(e);
      const flap = 0.8 + 0.2 * Math.sin(t * 30 + r[3] * 40);
      sc.set(ws, ws, ws * flap); m4.compose(v, q, sc); im.setMatrixAt(i, m4);
    }
    im.instanceMatrix.needsUpdate = true;
  },
});
