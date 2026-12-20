// FS-V «لو النملة طولها اتضاعف كل يوم؟» — a 5 mm ant doubles its length every day.
// Facts: ants can carry roughly 10-50 times their own weight; insects breathe through small holes (spiracles) and
// tubes (tracheae), which is why giant insects can't work today; ~300 million years ago, with more oxygen in the air,
// the griffinfly Meganeura had wings ~70 cm across.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { ant, antWalk } from './mech.js';

const L = d => 0.005 * Math.pow(2, d);              // ant length (m)
const NA = 9, Z0 = 3.6;
let ants = [], box;
const leadX = (d, t) => -70 + Math.min(1.2 * L(d), 2.5) * t;       // the lead ant walks east along the lane
function antShot(d, t, far = 1) {
  const l = L(d), x = leadX(d, t);
  return { p: [x - 2.6 * l * far - 0.02, 0.9 * l * far + 0.012, Z0 + 2.6 * l * far + 0.02], look: [x + 0.4 * l, 0.012 + 1.0 * l, Z0], fov: 55, wob: Math.min(1, l * 0.2) };
}
const fmt = l => l < 0.01 ? 'نص سنتي' : l < 1 ? AR(Math.round(l * 100)) + ' سم' : AR(+l.toFixed(l < 10 ? 1 : 0)) + ' م';
export default makeEpisode({
  title: 'لو النملة طولها اتضاعف كل يوم؟',
  hook: 'ده شكل الشارع بعد ١٢ يوم!',
  end: 12, hookShot: 'HOOK', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { HOOK: { p: [-150, 30, 70], p2: [-140, 28, 62], look: [-95, 9, 0], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'A', 0, 0, 'النهارده: نملة طولها نص سنتي', 'النملة بتشيل ١٠ لـ ٥٠ مرة قد وزنها'],
    [8.0, 11.5, 'A', 0, 4, 'كل يوم طولها بيتضاعف…', ''],
    [11.5, 15.0, 'A', 4, 6, 'بقت قد القطة!', 'القطة طولها حوالي ٤٠ سم'],
    [15.0, 18.5, 'A', 6, 8, 'بقت أطول من طفل!', 'طفل ٧ سنين حوالي ١٢٠ سم'],
    [18.5, 22.0, 'A', 8, 10, 'أطول من العربية… وشايلة عربية!', 'العربية طولها ٤ م'],
    [22.0, 26.0, 'HOOK', 10, 12, 'نملة قد عمارة ٦ أدوار!', ''],
    [26.0, 30.0, 'HOOK', 12, 12, 'بس في الحقيقة… مش هتعرف تتنفس!', 'النمل بيتنفس من فتحات صغيرة في جسمه'],
    [30.0, 38.0, 'HOOK', 12, 12, 'من ٣٠٠ مليون سنة: يعسوب جناحه ٧٠ سم!', 'وقتها الهوا كان فيه أكسجين أكتر'],
  ],
  num: d => fmt(L(d)),
  lbl: 'طول النملة',
  stats: d => {
    const l = L(d), s = [];
    if (l < 0.03) s.push('محدش واخد باله منها');
    else if (l < 0.3) s.push('الناس بدأت تتفرج');
    else s.push('الناس بتجري!');
    if (d >= 9) s.push('شايلة عربية على ضهرها');
    return s;
  },
  ask: 'كنت هتعمل إيه لو قابلتها؟',
  state: (d, t) => {
    const o = { people: d < 7 ? 1 : 0.2, walkSpeed: d > 6 ? 2.5 : 1 };
    if (t >= 4.3 && t < 22.0) { o.shot = antShot(d, t); o.k = 0; }
    if (t < 3.0 || t >= 22.0) { const l = L(d), x = leadX(d, t); o.shot = { p: [x + 2.3 * l, 0.42 * l, Z0 + 0.9 * l], look: [x - 0.5 * l, 0.55 * l, Z0 - 0.2 * l], fov: 62 }; o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C;
    C.camera.near = 0.004; C.camera.far = 3000;
    for (let i = 0; i < NA; i++) { const a = ant(C, i % 3 === 1 ? 0x6b2a12 : 0x2a1a12); C.scene.add(a.g); ants.push(a); }
    box = new THREE.Group();                         // the car the lead ant carries (same look as the parked ones)
    const b = new THREE.Mesh(new THREE.BoxGeometry(4.2, 0.9, 1.8), new THREE.MeshStandardMaterial({ color: 0x1e88e5, roughness: 0.5 })); b.position.y = 0.75; box.add(b);
    const cab = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.7, 1.6), new THREE.MeshStandardMaterial({ color: 0xcfe8ff, roughness: 0.2 })); cab.position.set(-0.2, 1.5, 0); box.add(cab);
    for (const [dx, dz] of [[-1.4, 0.9], [1.4, 0.9], [-1.4, -0.9], [1.4, -0.9]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.3, 10), new THREE.MeshStandardMaterial({ color: 0x222222 })); w.rotation.x = Math.PI / 2; w.position.set(dx, 0.38, dz); box.add(w); }
    box.traverse(o => { if (o.isMesh) o.castShadow = true; }); C.scene.add(box);
  },
  update(C, st) {
    const l = L(st.d), x0 = leadX(st.d, st.t);
    ants.forEach((a, i) => {
      const x = x0 - i * 1.6 * l, z = Z0 + 0.25 * l * Math.sin(i * 1.7 + st.t * 0.8);
      a.g.position.set(x, 0.012, z); a.g.scale.setScalar(l); a.g.rotation.y = -0.2 * Math.cos(i * 1.7 + st.t * 0.8) * 0.25;
      antWalk(a, st.t + i * 0.3, 1);
    });
    box.visible = st.d >= 9;
    const s = Math.min(1, l / 5.12) * 0.95;          // the carried car keeps its true size (4.2 m)
    box.position.set(x0 + 0.05 * l, 0.012 + 0.5 * l, Z0); box.scale.setScalar(s / 0.95); box.rotation.z = 0.04 * Math.sin(st.t * 4);
  },
});
