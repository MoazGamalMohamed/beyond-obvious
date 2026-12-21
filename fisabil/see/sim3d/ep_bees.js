// FS-V «لو النحل اتضاعف كل يوم؟» — 2 honeybees in the park today, twice as many every day; wax combs climb the walls.
// Facts: a honeybee colony has about 20,000-80,000 bees in summer; a forager "dances" (waggle dance) to tell the others
// where the flowers are (Karl von Frisch, Nobel Prize 1973); one worker makes only about 1/12 of a teaspoon of honey in
// her whole life (US National Honey Board).
import { makeEpisode, bigWords, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { merged, canvasTex } from './mech.js';

let bees, dots, S = [], honey, T0 = [-20, 40];
const NB = 30000, N = d => 2 * Math.pow(2, d), COMB = d => clamp((d - 17.5) / 6.5) * 90;
function beeGeo(C) {
  const { THREE } = C, Y = 0xffc61a, K = 0x1a1208, W = 0xe8f4ff;
  return merged(C, [
    [new THREE.SphereGeometry(0.008, 8, 6), Y, { s: [1.5, 1, 1] }],
    [new THREE.SphereGeometry(0.0082, 8, 6), K, { p: [-0.004, 0, 0], s: [0.35, 1, 1] }],
    [new THREE.SphereGeometry(0.0082, 8, 6), K, { p: [-0.009, 0, 0], s: [0.3, 0.9, 0.9] }],
    [new THREE.SphereGeometry(0.006, 6, 5), K, { p: [0.011, 0.001, 0] }],
    [new THREE.SphereGeometry(0.007, 6, 4), W, { p: [-0.001, 0.008, 0.006], s: [1.2, 0.2, 0.8] }],
    [new THREE.SphereGeometry(0.007, 6, 4), W, { p: [-0.001, 0.008, -0.006], s: [1.2, 0.2, 0.8] }],
  ]);
}
export default makeEpisode({
  title: 'لو النحل اتضاعف كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٤ يوم!',
  end: 24, hookShot: 'AER_LOW', sound: 'bees', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { BEE1: { p: [-19.6, 1.05, 40.5], p2: [-19.7, 1.02, 40.4], look: [-20, 0.95, 40], fov: 45, wob: 0.004 } }),
  stages: [
    [4.3, 8.0, 'BEE1', 0, 0, 'النهارده: ٢ نحلة في الجنينة', 'النحلة بترقص عشان تقول لصحابها فين الورد'],
    [8.0, 11.5, 'PARK', 0, 10, 'كل يوم العدد بيتضاعف…', ''],
    [11.5, 15.0, 'STREET', 10, 15, 'النحل بقى زي السحابة.', 'الخلية الواحدة فيها من ٢٠ لـ ٨٠ ألف نحلة'],
    [15.0, 18.5, 'AER_LOW', 15, 18, 'المدينة كلها بتزن.', ''],
    [18.5, 22.0, 'FACADE', 18, 21, 'شمع العسل بيغطي الحيطان!', ''],
    [22.0, 26.0, 'AER_MID', 21, 24, 'ملايين النحل!', ''],
    [26.0, 30.0, 'FACADE', 24, 24, 'المدينة بقت خلية عملاقة.', 'النحلة في عمرها كله بتعمل أقل من ١٠ من معلقة عسل'],
    [30.0, 38.0, 'AER_LOW', 24, 24, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد النحل',
  stats: d => { const s = ['خلايا: ' + bigWords(Math.max(0, Math.floor(N(d) / 50000)))]; if (d >= 15) s.push('الناس جوه البيوت'); if (d >= 18) s.push('العسل بيسيل من الحيطان'); return s; },
  ask: 'بتحب العسل ولا بتخاف من النحل؟',
  state: d => ({ people: d < 12 ? 1 : 0 }),
  init(C) {
    const { THREE } = C, R = C.rng(17);
    bees = new THREE.InstancedMesh(beeGeo(C), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, emissive: 0x331a00, emissiveIntensity: 0.3 }), NB);
    bees.frustumCulled = false; C.scene.add(bees);
    for (let i = 0; i < NB; i++) S.push([R(), R(), R(), R(), R()]);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NB * 3), 3));
    dots = new THREE.Points(g, new THREE.PointsMaterial({ color: 0x3a2a05, size: 3, sizeAttenuation: false, transparent: true, opacity: 0.85, depthWrite: false }));
    dots.frustumCulled = false; C.scene.add(dots);
    // honeycomb wax: reuse the climbing-cover boxes of every building with a hexagon texture
    const tex = canvasTex(C, 256, (g, n) => { g.fillStyle = '#c98a00'; g.fillRect(0, 0, n, n);
      const r = 16, w = r * Math.sqrt(3);
      for (let y = -1; y < n / (1.5 * r) + 1; y++) for (let x = -1; x < n / w + 1; x++) { const cx = x * w + (y % 2) * w / 2, cy = y * 1.5 * r;
        g.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI / 6 + k * Math.PI / 3; g.lineTo(cx + (r - 2) * Math.cos(a), cy + (r - 2) * Math.sin(a)); } g.closePath();
        const gr = g.createRadialGradient(cx - 4, cy - 4, 1, cx, cy, r); gr.addColorStop(0, '#ffe680'); gr.addColorStop(1, '#f2a900'); g.fillStyle = gr; g.fill(); } });
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.colorSpace = THREE.SRGBColorSpace;
    honey = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.35, metalness: 0.05, emissive: 0x3a2400, emissiveIntensity: 0.3 });
    for (const v of C.vines) v.m.material = honey;
    const fl = new THREE.Group(); const pm = new THREE.MeshStandardMaterial({ color: 0xff6fa8, flatShading: true });
    for (let k = 0; k < 6; k++) { const p = new THREE.Mesh(new THREE.SphereGeometry(0.035, 8, 6), pm); p.scale.set(1, 0.35, 0.6); p.position.set(Math.cos(k) * 0.04, 0, Math.sin(k) * 0.04); p.rotation.y = -k; fl.add(p); }
    const c0 = new THREE.Mesh(new THREE.SphereGeometry(0.022, 8, 6), new THREE.MeshStandardMaterial({ color: 0xffd21f })); fl.add(c0);
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.005, 0.006, 0.9, 5), new THREE.MeshStandardMaterial({ color: 0x3d8b3d })); stem.position.y = -0.45; fl.add(stem);
    fl.position.set(T0[0] + 0.05, 0.92, T0[1] - 0.05); C.scene.add(fl);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = Math.min(NB, Math.round(N(d)));
    const sp = clamp(Math.log2(Math.max(1, N(d) / 2)) / 22), rad = 0.22 + 120 * sp * sp, top = 0.25 + 60 * sp * sp, sc = 1 + 2.5 * sp * sp * sp;
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
    for (let i = 0; i < NB; i++) {
      if (i >= n) { m4.makeScale(0, 0, 0); bees.setMatrixAt(i, m4); continue; }
      const r = S[i], a = r[0] * 6.283 + t * (0.4 + r[3]), rr = rad * Math.sqrt(r[1]);
      v.set(T0[0] + Math.cos(a) * rr + 0.1 * Math.sin(t * 7 + i), 0.9 + r[2] * top + 0.05 * Math.sin(t * 9 + i), T0[1] - sp * 50 + Math.sin(a) * rr * 0.8);
      q.setFromAxisAngle(up, -a - Math.PI / 2); m4.compose(v, q, s.setScalar(sc * (0.9 + 0.2 * r[4]))); bees.setMatrixAt(i, m4);
      const P = dots.geometry.attributes.position.array; P[i * 3] = v.x; P[i * 3 + 1] = v.y; P[i * 3 + 2] = v.z;
    }
    bees.instanceMatrix.needsUpdate = true;
    dots.geometry.attributes.position.needsUpdate = true; dots.geometry.setDrawRange(0, n); dots.material.opacity = 0.85 * clamp((N(d) - 3000) / 20000);
    const H = COMB(d);
    for (const v2 of C.vines) { const vh = Math.min(v2.h + 0.4, H * (0.6 + 0.4 * ((v2.h * 7) % 1)));
      v2.m.visible = vh > 0.3; v2.m.scale.y = Math.max(0.001, vh); v2.m.position.y = vh / 2; honey.map.repeat.set(3, 3); }
  },
});
