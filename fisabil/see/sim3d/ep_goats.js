// FS-V «لو الماعز الجبلي اتضاعف كل يوم؟» — 2 Alpine ibex on a building wall today, twice as many every day.
// Facts: Alpine ibex climb the almost vertical face of the Cingino dam (Italy, ~50 m high) to lick salt and minerals
// from the stones (BBC Earth; National Geographic); a goat's hoof has a hard outer rim and a soft, grippy pad, which
// works like a climbing shoe (Smithsonian / Lewis & Clark NWR material on mountain goats); male ibex horns can reach
// about 1 m.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

const NG = 16384, N = d => 2 * Math.pow(2, d);
let goats, ledges, spots = [];
function goatGeo(C) {                                   // ibex ~1.1 m long, facing +x
  const { THREE } = C, W = 0xffffff, K = 0x2a2018, H = 0x8a7a62, L = 0xd8cdb8;
  const horn = s => [new THREE.TorusGeometry(0.22, 0.03, 5, 10, 2.2), H, { p: [0.34, 0.98, 0.07 * s], r: [0, 0, 1.1], s: [1, 1, 1] }];
  return merged(C, [
    [new THREE.BoxGeometry(0.75, 0.38, 0.32), W, { p: [0, 0.68, 0] }],
    [new THREE.BoxGeometry(0.2, 0.3, 0.18), W, { p: [0.4, 0.84, 0], r: [0, 0, -0.5] }],
    [new THREE.BoxGeometry(0.26, 0.17, 0.16), W, { p: [0.55, 0.95, 0] }],
    [new THREE.BoxGeometry(0.06, 0.1, 0.05), K, { p: [0.63, 0.84, 0] }],
    horn(1), horn(-1),
    [new THREE.SphereGeometry(0.022, 5, 4), K, { p: [0.62, 0.99, 0.08] }], [new THREE.SphereGeometry(0.022, 5, 4), K, { p: [0.62, 0.99, -0.08] }],
    [new THREE.BoxGeometry(0.12, 0.05, 0.03), W, { p: [0.48, 1.0, 0.1], r: [0.4, 0, 0] }], [new THREE.BoxGeometry(0.12, 0.05, 0.03), W, { p: [0.48, 1.0, -0.1], r: [-0.4, 0, 0] }],
    [new THREE.BoxGeometry(0.22, 0.12, 0.2), L, { p: [0.0, 0.5, 0] }],
    ...[[0.27, 0.1], [0.27, -0.1], [-0.27, 0.1], [-0.27, -0.1]].map(([x, z]) => [new THREE.BoxGeometry(0.07, 0.5, 0.07), W, { p: [x, 0.25, z] }]),
    ...[[0.27, 0.1], [0.27, -0.1], [-0.27, 0.1], [-0.27, -0.1]].map(([x, z]) => [new THREE.BoxGeometry(0.08, 0.06, 0.08), K, { p: [x, 0.03, z] }]),
    [new THREE.BoxGeometry(0.08, 0.1, 0.06), W, { p: [-0.4, 0.82, 0], r: [0, 0, 0.6] }],
  ]);
}
let pmax = [];
const top = d => { const n = Math.min(NG, Math.round(N(d))); return n > 0 && pmax.length ? pmax[n - 1] : 3; };
export default makeEpisode({
  title: 'لو الماعز الجبلي اتضاعف كل يوم؟',
  hook: 'ده شكل العماير بعد ١٣ يوم!',
  end: 13, hookShot: 'GT_WIDE', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    GT_WIDE: { p: [-30, 14, 52], p2: [-24, 13.5, 46], look: [-10, 22, -20], fov: 55 },
    GT_UP: { p: [-12, 3.2, 13], p2: [-10, 3.2, 12], look: [-14, 22, -16], fov: 66 },
  }),
  stages: [
    [4.3, 8.0, 'GT_HERO', 0, 0, 'النهارده: ٢ ماعز جبلي على حيطة العمارة!', 'حافره ليه حرف ناشف وبطانة طرية… زي جزمة التسلق'],
    [8.0, 11.5, 'GT_UP', 0, 6, 'كل يوم العدد بيتضاعف…', 'في إيطاليا بيتسلقوا سد شبه عمودي عشان يلحسوا الملح'],
    [11.5, 15.0, 'FACADE', 6, 9, 'الماعز بيطلع أعلى وأعلى!', ''],
    [15.0, 18.5, 'GT_WIDE', 9, 12, 'العماير بقت جبال!', ''],
    [18.5, 22.0, 'GT_UP', 12, 13, 'الحيطان زحمة على الآخر!', ''],
    [22.0, 26.0, 'AER_LOW', 13, 13, 'مفيش ولا شباك فاضي!', 'قرون الذكر ممكن توصل متر'],
    [26.0, 30.0, 'GT_WIDE', 13, 13, '١٦ ألف ماعز على الحيطان!', ''],
    [30.0, 38.0, 'AER_LOW', 13, 13, 'وكل ده بدأ باتنين.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الماعز',
  stats: d => ['أعلى ماعز: ' + AR(Math.round(top(d))) + ' م'],
  ask: 'تقدر تقف على حرف شباك زيهم؟',
  state: (d, t) => {
    const o = { people: 1 };
    if (t >= 4.3 && t < 8.0 && spots.length) { const s = spots[0], k = (t - 4.3) / 3.7;
      o.shot = { p: [s[0] + 3.2 - 0.4 * k, s[1] + 1.2, s[2] + 5.5 - 0.5 * k], look: [s[0] - 0.3, s[1] + 0.6, s[2]], fov: 52, wob: 0.06 }; o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C, R = C.rng(91);
    // ledges on the street-facing walls (+z faces) of the buildings near the centre, one per window bay, plus roofs
    for (const b of C.buildings) {
      if (Math.abs(b.x + 10) > 150 || b.z < -110) continue;
      const fz = b.z + b.d / 2 + 0.3;
      for (let y = 3; y < b.h - 0.5; y += 3) for (let x = b.x - b.w / 2 + 0.9; x < b.x + b.w / 2 - 0.6; x += 1.5)
        spots.push([x, y, fz, y + Math.abs(x + 10) * 0.06 + Math.abs(b.z) * 0.05 + R() * 3, 0]);
      for (let x = b.x - b.w / 2 + 1; x < b.x + b.w / 2 - 1; x += 2.2) spots.push([x, b.h, b.z + (R() - 0.5) * b.d * 0.6, b.h + Math.abs(x + 10) * 0.06 + Math.abs(b.z) * 0.05 + R() * 3, 1]);
    }
    spots.sort((a, b) => a[3] - b[3]);
    // the hero pair: a low ledge right in front
    const lo = spots.filter(s => s[4] === 0 && s[1] === 3 && Math.abs(s[0] + 14) < 12 && s[2] > -20);
    if (lo.length > 1) { const a = lo[0], i = spots.indexOf(a); spots.splice(i, 1); spots.unshift(a);
      const b2 = lo.find(s => s !== a && Math.abs(s[0] - a[0]) < 2.5 && s[1] === 3) || lo[1]; spots.splice(spots.indexOf(b2), 1); spots.splice(1, 0, b2); }
    spots.length = Math.min(spots.length, NG);
    while (spots.length < NG) spots.push(spots[spots.length % 500]);
    goats = new THREE.InstancedMesh(goatGeo(C), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85, flatShading: true }), NG);
    goats.castShadow = true; goats.frustumCulled = false; C.scene.add(goats);
    ledges = new THREE.InstancedMesh(new THREE.BoxGeometry(1.3, 0.12, 0.6), new THREE.MeshStandardMaterial({ color: 0xbdb5a6, roughness: 0.9 }), NG);
    ledges.frustumCulled = false; C.scene.add(ledges);
    const c = new THREE.Color(), PAL = [0xa58d6a, 0x8f7a5c, 0xb89f7a, 0x7d6a50];
    for (let i = 0; i < NG; i++) goats.setColorAt(i, c.setHex(PAL[Math.floor(R() * PAL.length)]));
    spots.forEach(s => s.push(R()));
    let m = 0; pmax = spots.map(s => (m = Math.max(m, s[1])));
  },
  update(C, st) {
    const { THREE } = C, n = Math.min(NG, Math.round(N(st.d))), t = st.t;
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1), up = new THREE.Vector3(0, 1, 0);
    for (let i = 0; i < NG; i++) {
      const s = spots[i];
      if (i >= n) { m4.makeScale(0, 0, 0); goats.setMatrixAt(i, m4); ledges.setMatrixAt(i, m4); continue; }
      const face = (s[5] < 0.5 ? 0 : Math.PI) + 0.15 * Math.sin(t * 0.7 + s[5] * 20);
      q.setFromAxisAngle(up, face);
      m4.compose(v.set(s[0], s[1] + 0.06, s[2] + (s[4] ? 0 : 0.0)), q, s1); goats.setMatrixAt(i, m4);
      if (s[4]) { m4.makeScale(0, 0, 0); } else { q.identity(); m4.compose(v.set(s[0], s[1], s[2]), q, s1); }
      ledges.setMatrixAt(i, m4);
    }
    goats.instanceMatrix.needsUpdate = ledges.instanceMatrix.needsUpdate = true;
  },
});
