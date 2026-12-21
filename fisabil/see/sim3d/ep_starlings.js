// FS-V «لو سرب الزرزور اتضاعف كل يوم؟» — a starling murmuration over the street, twice as many birds every day.
// Facts: in a murmuration each starling follows only its ~6-7 nearest neighbours, whatever the distance (Ballerini et
// al., PNAS 105, 1232 (2008)); no leader steers the flock; in Denmark the huge spring flocks are called "sort sol",
// the black sun; starling droppings under big roosts are a real nuisance for cities.
// Flock volume: ~8 m3 per bird -> radius R = (6N / pi)^(1/3) (1 million birds -> ~124 m).
import { makeEpisode, bigWords, clamp } from './story.js';
import { SHOTS } from './shots.js';

const N = d => Math.round(100 * Math.pow(2, d)), M = 1640000, NV = 2500;
let pts, near, U, poo = [];
const RAD = n => Math.cbrt(6 * n / Math.PI);
function flockPos(i, t, R, cx, cy, cz, out) {
  const ux = U[i * 3], uy = U[i * 3 + 1], uz = U[i * 3 + 2];
  const sx = 1.6 + 0.6 * Math.sin(t * 0.37), sy = 0.55 + 0.25 * Math.sin(t * 0.51 + 1), sz = 0.9 + 0.4 * Math.cos(t * 0.29);
  const tw = 0.9 * Math.sin(t * 0.23) + 1.4 * Math.hypot(ux, uz);
  const a = t * 0.18 + tw, ca = Math.cos(a), sa = Math.sin(a);
  let x = ux * sx, y = uy * sy + 0.35 * Math.sin(ux * 3 + t * 0.9), z = uz * sz;
  out[0] = cx + R * (x * ca - z * sa); out[1] = cy + R * y; out[2] = cz + R * (x * sa + z * ca);
}
export default makeEpisode({
  title: 'لو سرب الزرزور اتضاعف كل يوم؟',
  hook: 'دي سما مدينتك… بعد ١٤ يوم!',
  end: 14, hookShot: 'SKY', sound: 'birds', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    SKY: { p: [-160, 40, 260], p2: [-140, 42, 240], look: [0, 120, -60], fov: 60 },
    WIDE2: { p: [-60, 10, 80], p2: [-52, 11, 74], look: [0, 45, -10], fov: 62 },
    CARS: { p: [-34, 4, 16], p2: [-30, 4.2, 15], look: [0, 26, -12], fov: 72 },
    SKY0: { p: [-30, 3, 40], p2: [-26, 3.4, 38], look: [0, 40, -10], fov: 60 },
  }),
  stages: [
    [4.3, 8.0, 'SKY0', 0, 0, 'النهارده: ١٠٠ زرزور فوق الشارع.', ''],
    [8.0, 11.5, 'SKY0', 0, 4, 'كل يوم السرب بيتضاعف.', ''],
    [11.5, 15.0, 'WIDE2', 4, 7, 'بيرسموا أشكال في السما.', ''],
    [15.0, 18.5, 'UP', 7, 10, 'محدش بيقودهم… كل واحد بيقلد جيرانه.', 'كل زرزور بيتابع حوالي ٧ جيران بس'],
    [18.5, 22.0, 'SKY', 10, 12, 'السما بقت ضلمة من الطيور!', 'في الدنمارك بيسموها الشمس السودة'],
    [22.0, 26.0, 'CARS', 12, 13, 'والفضلات نازلة على العربيات!', ''],
    [26.0, 30.0, 'WIDE2', 13, 13.6, 'مليون طير… ومفيش واحد بيخبط في التاني!', ''],
    [30.0, 38.0, 'SKY', 13.6, 14, 'سرب قد المدينة كلها!', ''],
  ],
  num: d => bigWords(N(d)),
  lbl: 'زرزور في السرب',
  ask: 'تحب تتفرج عليهم… ولا تهرب؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d > 11 ? 0.3 : 0.8 }),
  init(C) {
    const { THREE } = C, R = C.rng(61);
    U = new Float32Array(M * 3);
    for (let i = 0; i < M; i++) { let x, y, z; do { x = R() * 2 - 1; y = R() * 2 - 1; z = R() * 2 - 1; } while (x * x + y * y + z * z > 1); U.set([x, y, z], i * 3); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(M * 3), 3));
    pts = new THREE.Points(g, new THREE.PointsMaterial({ color: 0x1b1d2a, size: 0.55, sizeAttenuation: true, transparent: true, opacity: 0.9, depthWrite: false }));
    pts.frustumCulled = false; C.scene.add(pts);
    // the closest birds get wings (a flat V that flaps)
    const vg = new THREE.BufferGeometry(); vg.setAttribute('position', new THREE.Float32BufferAttribute([0, 0, 0.12, -0.38, 0.08, -0.02, 0, 0, -0.12, 0, 0, 0.12, 0.38, 0.08, -0.02, 0, 0, -0.12], 3)); vg.computeVertexNormals();
    for (const c of C.cars) for (let k = 0; k < 7; k++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.09 + R() * 0.07, 6, 4), new THREE.MeshBasicMaterial({ color: 0xf4f4ee }));
      m.scale.y = 0.35; m.position.set((R() - 0.5) * 1.6, 1.62, (R() - 0.5) * 3); c.add(m); poo.push(m); }
    near = new THREE.InstancedMesh(vg, new THREE.MeshBasicMaterial({ color: 0x232634, side: THREE.DoubleSide }), NV); near.frustumCulled = false; C.scene.add(near);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = Math.min(M, N(d)), Rr = Math.max(6, RAD(n));
    const cx = 10 * Math.sin(t * 0.2), cy = 22 + Rr * 0.75, cz = -10 + 8 * Math.cos(t * 0.17);
    const P = pts.geometry.attributes.position.array, o = [0, 0, 0];
    for (let i = 0; i < n; i++) { flockPos(i, t, Rr, cx, cy, cz, o); P[i * 3] = o[0]; P[i * 3 + 1] = o[1]; P[i * 3 + 2] = o[2]; }
    pts.geometry.setDrawRange(0, n); pts.geometry.attributes.position.needsUpdate = true;
    pts.material.size = 0.45 + 0.25 * clamp(C.camera.position.distanceTo(new THREE.Vector3(cx, cy, cz)) / 300);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s = new THREE.Vector3();
    const o2 = [0, 0, 0];
    for (let i = 0; i < NV; i++) {
      if (i >= n) { s.setScalar(0); v.set(0, -1e4, 0); m4.compose(v, q, s); near.setMatrixAt(i, m4); continue; }
      flockPos(i, t, Rr, cx, cy, cz, o); flockPos(i, t + 0.05, Rr, cx, cy, cz, o2);
      e.set(0.5 * Math.sin(t * 14 + i), Math.atan2(o2[0] - o[0], o2[2] - o[2]), 0); q.setFromEuler(e);
      s.set(1, 1 + 0.8 * Math.sin(t * 16 + i * 1.7), 1); v.set(o[0], o[1], o[2]); m4.compose(v, q, s); near.setMatrixAt(i, m4);
    }
    near.instanceMatrix.needsUpdate = true;
    for (const m of poo) m.visible = d > 11.5;
    const dark = clamp((d - 9.5) / 3) * 0.45;
    C.sun.intensity = 2.5 * (1 - dark); C.hemi.intensity = 1.1 * (1 - dark * 0.6);
    C.scene.background = C.scene.fog.color.clone().lerp(new THREE.Color(0xe8b48a), 0.35);
    C.scene.fog.color.copy(C.scene.background);
  },
});
