// FS-V «لو الحلزونات اتضاعفت كل يوم؟» — 2 grove snails in the park today, twice as many every day.
// Facts: land snails rasp food with a radula, a ribbon-like tongue carrying thousands of tiny teeth (Natural History
// Museum London; Encyclopaedia Britannica "radula"); a garden snail crawls about 1 mm a second, so a whole day of
// non-stop crawling is only ~86 m (1 mm/s × 86,400 s); they glide on a film of mucus (slime) that leaves a shiny
// trail. The grove snail Cepaea nemoralis has yellow, pink or brown shells with dark bands (a textbook example of
// colour polymorphism, e.g. the Evolution MegaLab survey, Silvertown et al., PLoS ONE 2011).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { herd, merged } from './mech.js';

let hd, hb, tr, heroes = [], T0 = [-20, 40];
const NS = 65536, SC = 2.0;
const N = d => 2 * Math.pow(2, d);
function shellGeo(C) {                                 // shell: a coiled cone of shrinking rings, ~3.5 cm, white for tint
  const { THREE } = C, W = 0xffffff, K = 0x3a2416, parts = [];
  for (let k = 0; k < 14; k++) { const a = k * 0.62, r = 0.016 * Math.pow(0.9, k), R = 0.012 * Math.pow(0.9, k);
    parts.push([new THREE.SphereGeometry(r, 8, 6), k % 4 === 1 ? K : W, { p: [-0.004 + Math.cos(a) * R, 0.022 + Math.sin(a) * R, 0.004 * k / 14] }]); }
  parts.push([new THREE.SphereGeometry(0.019, 10, 8), W, { p: [-0.004, 0.022, -0.002], s: [1, 1, 0.75] }]);
  parts.push([new THREE.TorusGeometry(0.014, 0.0022, 4, 14), K, { p: [-0.004, 0.022, 0.012] }]);
  parts.push([new THREE.TorusGeometry(0.009, 0.0018, 4, 12), K, { p: [-0.004, 0.022, 0.0135] }]);
  return merged(C, parts);
}
function shellLow(C) {
  const { THREE } = C, W = 0xffffff, K = 0x3a2416;
  return merged(C, [[new THREE.SphereGeometry(0.019, 7, 5), W, { p: [-0.004, 0.022, 0], s: [1, 1, 0.8] }], [new THREE.TorusGeometry(0.0145, 0.0025, 3, 9), K, { p: [-0.004, 0.022, 0.011] }], [new THREE.TorusGeometry(0.0145, 0.0025, 3, 9), K, { p: [-0.004, 0.022, -0.011] }]]);
}
function bodyLow(C) {
  const { THREE } = C, B = 0xffffff;
  return merged(C, [[new THREE.CapsuleGeometry(0.008, 0.045, 2, 5), B, { p: [0.004, 0.006, 0], r: [0, 0, Math.PI / 2] }],
    [new THREE.CylinderGeometry(0.0018, 0.0022, 0.022, 3), B, { p: [0.036, 0.022, 0.004], r: [0.25, 0, -0.35] }], [new THREE.CylinderGeometry(0.0018, 0.0022, 0.022, 3), B, { p: [0.036, 0.022, -0.004], r: [-0.25, 0, -0.35] }]]);
}
function bodyGeo(C) {                                  // foot + head with two long eye stalks and two short feelers, facing +x
  const { THREE } = C, B = 0xffffff, K = 0x141414;
  return merged(C, [
    [new THREE.CapsuleGeometry(0.008, 0.045, 4, 8), B, { p: [0.004, 0.006, 0], r: [0, 0, Math.PI / 2], s: [1, 1, 1.1] }],
    [new THREE.SphereGeometry(0.0095, 8, 6), B, { p: [0.03, 0.011, 0] }],
    [new THREE.CylinderGeometry(0.0016, 0.0022, 0.022, 5), B, { p: [0.036, 0.025, 0.004], r: [0.25, 0, -0.35] }],
    [new THREE.CylinderGeometry(0.0016, 0.0022, 0.022, 5), B, { p: [0.036, 0.025, -0.004], r: [-0.25, 0, -0.35] }],
    [new THREE.SphereGeometry(0.0028, 6, 5), K, { p: [0.04, 0.036, 0.007] }], [new THREE.SphereGeometry(0.0028, 6, 5), K, { p: [0.04, 0.036, -0.007] }],
    [new THREE.CylinderGeometry(0.0012, 0.0016, 0.008, 4), B, { p: [0.039, 0.009, 0.005], r: [0.3, 0, -1.1] }],
    [new THREE.CylinderGeometry(0.0012, 0.0016, 0.008, 4), B, { p: [0.039, 0.009, -0.005], r: [-0.3, 0, -1.1] }],
  ]);
}
export default makeEpisode({
  title: 'لو الحلزونات اتضاعفت كل يوم؟',
  hook: 'ده شكل الجنينة بعد ١٥ يوم!',
  end: 15, hookShot: 'SN_GR', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    SN_GR: { p: [-17.2, 0.55, 43.2], p2: [-17.5, 0.55, 42.9], look: [-20, 0.0, 40], fov: 55, wob: 0.02 },
    SN_LOW: { p: [-15.5, 0.55, 44.5], p2: [-16.2, 0.5, 43.8], look: [-22, 0.05, 37], fov: 55, wob: 0.02 },
    SN_SW: { p: [-30, 0.9, 50], p2: [-29, 0.85, 49], look: [-22, 0.0, 41], fov: 55, wob: 0.02 },
  }),
  stages: [
    [4.3, 8.0, 'SN_GR', 0, 0, 'النهارده: ٢ حلزونة في الجنينة', 'على لسانها آلاف الأسنان الصغيرة!'],
    [8.0, 11.5, 'SN_GR', 0, 6, 'كل يوم العدد بيتضاعف…', 'بتمشي حوالي ١ ملي بس في الثانية'],
    [11.5, 15.0, 'SN_LOW', 6, 10, 'بقوا أكتر من ١٠٠!', ''],
    [15.0, 18.5, 'SN_LOW', 10, 13, 'الجنينة بتلمع من الريالة!', ''],
    [18.5, 22.0, 'SN_SW', 13, 14, 'مفيش مكان تحط رجلك!', 'بتزحلق على طبقة ريالة… وتسيب خط لامع'],
    [22.0, 26.0, 'SN_LOW', 14, 15, '٦٥ ألف حلزونة!', ''],
    [26.0, 30.0, 'SN_GR', 15, 15, 'ولسه ماشيين… بالراحة.', 'لو مشت يوم كامل من غير وقفة: حوالي ٨٦ متر بس'],
    [30.0, 38.0, 'SN_LOW', 15, 15, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الحلزونات',
  stats: d => ['سرعتها: ١ ملي في الثانية'],
  ask: 'تراهن على أنهي حلزونة توصل الأول؟',
  state: (d, t) => {
    const o = { people: 1 };
    if (t >= 4.3 && t < 11.5) { const [x, z] = T0, k = (t - 4.3) / 7.2; o.shot = { p: [x + 0.3 - 0.05 * k, 0.12, z + 0.24 - 0.04 * k], look: [x - 0.05, 0.04, z - 0.05], fov: 50, wob: 0.003 }; o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C;
    const opt = { N: NS, gap: 0.3, hop: 0.0, scale: SC, mix: 0.25, seed: 77 };
    hd = herd(C, Object.assign({ geo: shellLow(C), cols: [0xffd21f, 0xff8fa3, 0xc0702c, 0xffe766, 0xff6f86] }, opt));
    hb = herd(C, Object.assign({ geo: bodyLow(C), cols: [0xc9b79a, 0xbfae92, 0xd2c2a6] }, opt));
    for (const h of [hd, hb]) { h.P[0][2] = 0.9; h.P[1][2] = 2.2; h.P[1][0] = h.P[0][0] - 0.07; h.P[1][1] = h.P[0][1] - 0.05; }
    T0 = [hd.P[0][0], hd.P[0][1]];
    const shM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.35 }), boM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.3 });
    [[0xffd21f, 0xc9b79a], [0xff8fa3, 0xbfae92]].forEach(([cs, cb], j) => {
      const g = new THREE.Group(); const a = new THREE.Mesh(shellGeo(C), shM.clone()); a.material.color.setHex(cs); const b = new THREE.Mesh(bodyGeo(C), boM.clone()); b.material.color.setHex(cb);
      g.add(a, b); g.scale.setScalar(SC); C.scene.add(g); heroes.push(g); });
    const g = new THREE.PlaneGeometry(1, 0.012).translate(-0.5, 0, 0).rotateX(-Math.PI / 2);
    tr = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ color: 0xeef6ff, roughness: 0.05, metalness: 0.2, emissive: 0x7d8a99, transparent: true, opacity: 0.6, depthWrite: false }), NS);
    tr.frustumCulled = false; C.scene.add(tr);
  },
  update(C, st) {
    const { THREE } = C, n = Math.min(NS, Math.round(N(st.d))), t = st.t;
    const nr = C.camera.position.y < 1.5 ? 0.02 : 0.5; if (C.camera.near !== nr) { C.camera.near = nr; C.camera.updateProjectionMatrix(); }
    hd.set(n, t, 0.03); hb.set(n, t, 0.03);
    const Z0 = new THREE.Matrix4().makeScale(0, 0, 0);
    heroes.forEach((g, j) => { const p = hd.P[j]; g.position.set(p[0], 0.03, p[1]); g.rotation.y = p[2] + 0.3 * Math.sin(t * 0.5 + p[3] * 7); hd.im.setMatrixAt(j, Z0); hb.im.setMatrixAt(j, Z0); });
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), Z = new THREE.Matrix4().makeScale(0, 0, 0);
    for (let i = 0; i < NS; i++) {
      if (i >= n || i === 0) { tr.setMatrixAt(i, Z); continue; }
      const p = hd.P[i], yaw = p[2] + 0.3 * Math.sin(t * 0.5 + p[3] * 7), L = (0.08 + 0.17 * p[3]) * SC;
      m4.compose(v.set(p[0] - Math.cos(yaw) * 0.02 * SC, 0.036, p[1] + Math.sin(yaw) * 0.02 * SC), q.setFromAxisAngle(up, yaw), s.set(L, 1, SC)); tr.setMatrixAt(i, m4);
    }
    tr.instanceMatrix.needsUpdate = true;
  },
});
