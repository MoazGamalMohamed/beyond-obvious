// FS-V «لو أكبر قرعة في العالم وزنها اتضاعف كل يوم؟» — the record pumpkin doubles its weight every day.
// Facts: heaviest pumpkin ever weighed: 1,431.5 kg (3,156 lb), Ron Wallace, Rhode Island, USA, Oct 2026 (Guinness
// World Records); at peak growth a giant pumpkin can gain up to ~30 lb (~14 kg) a day (Univ. of Minnesota Extension).
// Model: weight W = 1.43 t x 2^d; same shape, so diameter D = 1.9 m x 2^(d/3) (doubling the weight = x1.26 wider).
// Comparisons: car ~1.5 m tall; floor ~3 m; African elephant ~6 t; football pitch ~105 m long; Great Pyramid ~138 m
// today; Eiffel Tower ~330 m.
import { makeEpisode, AR, ARN, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { merged } from './mech.js';

let pk;
const PX = 10, PZ = 40, END = 23;
const D = d => 1.9 * Math.pow(2, d / 3);
const W = d => 1.43 * Math.pow(2, d);
function pShot(d, t) {
  const r = D(d), f = 1.9 * r + 12, sw = 0.06 * f * Math.sin(t * 0.35);
  return { p: [PX - 0.5 * f + sw, 0.3 * r + f * (0.22 + 0.38 * Math.min(1, r / 30)) + 0.8, PZ + 0.8 * f], look: [PX + 0.5, 0.4 * r + 0.2 * f, PZ - 0.15 * r], fov: 55, wob: 0.3 };
}
export default makeEpisode({
  title: 'لو أتقل قرعة في العالم اتضاعفت كل يوم؟',
  hook: 'ده شكل القرعة بعد ٢٣ يوم!',
  end: END, hookShot: 'HOOK', sound: 'crowd', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { HOOK: Object.assign(pShot(END, 0), { p2: pShot(END, 3).p }) }),
  stages: [
    [4.3, 8.0, 'P', 0, 0, 'النهارده: أتقل قرعة في العالم', 'أتقل قرعة اتوزنت: ١.٤ طن (أمريكا، ٢٠٢٦)'],
    [8.0, 11.5, 'P', 0, 3, 'وزنها بيتضاعف كل يوم!', 'القرعة العملاقة بتزيد لحد ١٤ كجم في اليوم'],
    [11.5, 15.0, 'P', 3, 8, 'بقت أعلى من العربية بكتير.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'P', 8, 13, 'أعلى من ٣ أدوار!', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'P', 13, 18, 'أتقل من ألف فيل!', 'الفيل الأفريقي حوالي ٦ طن'],
    [22.0, 26.0, 'P', 18, 21, 'أعرض من ملعب كورة!', 'ملعب الكورة طوله حوالي ١٠٥ م'],
    [26.0, 30.0, 'P', 21, 23, 'أعلى من الهرم الأكبر!', 'الهرم الأكبر حوالي ١٣٨ م'],
    [30.0, 38.0, 'HOOK', 23, 23, 'وأعلى من برج إيفل!', 'برج إيفل حوالي ٣٣٠ م'],
  ],
  num: d => D(d) < 10 ? AR(Math.round(D(d) * 10) / 10) + ' م' : ARN(D(d)) + ' م',
  lbl: 'عرض القرعة',
  stats: d => {
    const w = W(d), s = ['الوزن: ' + (w < 10 ? AR(Math.round(w * 10) / 10) : w < 1e6 ? ARN(w) : bigWords(Math.round(w))) + ' طن'];
    if (d >= 6) s.push('الجنينة اتقفلت');
    if (d >= 16) s.push('الشارع اتسد');
    return s;
  },
  ask: 'هتعمل بيها إيه؟',
  state: (d, t) => {
    const o = { walkSpeed: 1, people: d < 1 ? 1 : 0 };
    if (t >= 4.3 && t < 30.0) { o.shot = pShot(d, t); o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C;
    pk = new THREE.Group();
    // ribbed, slightly squat pumpkin body (radius 1), grooves darker
    const g = new THREE.SphereGeometry(1, 96, 48), pos = g.attributes.position, col = [], v = new THREE.Vector3();
    const base = new THREE.Color(0xff8a1c), deep = new THREE.Color(0xc4520a), c = new THREE.Color();
    for (let i = 0; i < pos.count; i++) {
      v.fromBufferAttribute(pos, i);
      const a = Math.atan2(v.z, v.x), rib = Math.pow(Math.abs(Math.cos(5 * a)), 0.6);   // 10 ribs
      const k = 0.9 + 0.1 * rib, top = Math.max(0, v.y);
      v.x *= k; v.z *= k; v.y *= 0.74 - 0.1 * top * top;                                   // squat, dimpled top
      pos.setXYZ(i, v.x, v.y, v.z);
      c.copy(deep).lerp(base, rib * 0.85 + 0.15); col.push(c.r, c.g, c.b);
    }
    g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals();
    const body = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, emissive: 0x3a1500, emissiveIntensity: 0.25 }));
    body.position.y = 0.72; body.castShadow = true; pk.add(body);
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.11, 0.34, 8), new THREE.MeshStandardMaterial({ color: 0x5b6b2a, roughness: 0.8, flatShading: true }));
    stem.position.set(0.02, 1.5, 0); stem.rotation.z = -0.25; pk.add(stem);
    // park trees between the camera path and the pumpkin go away (sunk below ground) so the day-0 view is clear
    for (const tr of C.trees) { const q = tr.g.position; if (q.z > 18 && q.z < 80 && q.x > PX - 45 && q.x < PX + 25) q.y = -80; }
    // for scale: a 1.7 m farmer and a 1.5 m tall car parked next to the pumpkin (they stay put; the pumpkin swallows them)
    const M = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, flatShading: true });
    const man = new THREE.Mesh(merged(C, [
      [new THREE.CylinderGeometry(0.08, 0.08, 0.8, 8), 0x2f4f8f, { p: [0, 0.4, 0.1] }], [new THREE.CylinderGeometry(0.08, 0.08, 0.8, 8), 0x2f4f8f, { p: [0, 0.4, -0.1] }],
      [new THREE.CylinderGeometry(0.2, 0.18, 0.6, 10), 0x2e9e5b, { p: [0, 1.1, 0] }],
      [new THREE.CylinderGeometry(0.05, 0.05, 0.6, 6), 0x2e9e5b, { p: [0, 1.15, 0.26], r: [0.5, 0, 0] }], [new THREE.CylinderGeometry(0.05, 0.05, 0.6, 6), 0x2e9e5b, { p: [0, 1.15, -0.26], r: [-0.5, 0, 0] }],
      [new THREE.SphereGeometry(0.14, 12, 10), 0xe0ac69, { p: [0, 1.56, 0] }],
      [new THREE.CylinderGeometry(0.3, 0.3, 0.03, 14), 0xe8c66a, { p: [0, 1.66, 0] }], [new THREE.CylinderGeometry(0.15, 0.17, 0.14, 12), 0xe8c66a, { p: [0, 1.74, 0] }],
    ]), M);
    man.position.set(PX - 2.4, 0, PZ + 1.2); man.rotation.y = 0.9; man.castShadow = true; C.scene.add(man);
    const car = new THREE.Mesh(merged(C, [
      [new THREE.BoxGeometry(4.2, 0.8, 1.8), 0xe53935, { p: [0, 0.65, 0] }], [new THREE.BoxGeometry(2.3, 0.65, 1.6), 0xe53935, { p: [-0.2, 1.17, 0] }],
      [new THREE.BoxGeometry(2.1, 0.5, 1.64), 0x9fd3ff, { p: [-0.2, 1.17, 0] }],
      ...[[1.3, 0.85], [1.3, -0.85], [-1.3, 0.85], [-1.3, -0.85]].map(([x, z]) => [new THREE.CylinderGeometry(0.35, 0.35, 0.25, 12), 0x222222, { p: [x, 0.35, z], r: [Math.PI / 2, 0, 0] }]),
    ]), M);
    car.position.set(PX + 3.6, 0, PZ + 0.6); car.rotation.y = 0.35; car.castShadow = true; C.scene.add(car);
    pk.position.set(PX, 0, PZ); pk.rotation.y = 0.4; C.scene.add(pk);
  },
  update(C, st) {
    const s = D(st.d) / 2;            // body radius 1 -> diameter 2
    pk.scale.setScalar(s);
    pk.rotation.z = 0.01 * Math.sin(st.t * 1.7);
  },
});
