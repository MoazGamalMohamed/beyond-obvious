// FS-V «لو المشروم طوله زاد متر كل يوم؟» — mushrooms pop up all over the city and grow 1 m taller a day.
// Facts: the largest known organism is a honey fungus (Armillaria) in Oregon's Malheur forest, ~9 km² underground
// (US Forest Service); a mushroom can pop up overnight because it mostly swells with water.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex, flakeColors } from './mech.js';

const SPOTS = [];
let shrooms = [];
const Hm = d => 0.08 + d;                            // mushroom height (m)
export default makeEpisode({
  title: 'لو المشروم طوله زاد متر كل يوم؟',
  hook: 'ده شكل المدينة بعد ٦٠ يوم!',
  end: 60, hookShot: 'AER_MID', shots: Object.assign({}, SHOTS, { PARK: { p: [-11, 0.45, 54.5], p2: [-11.3, 0.42, 54], look: [-12.3, 0.62, 48.5], fov: 55, wob: 0.05 } }), sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'PARK', 0, 0, 'النهارده: مشروم صغير في الجنينة', 'المشروم ممكن يطلع في ليلة واحدة'],
    [8.0, 11.5, 'STREET', 0, 1.5, 'كل يوم متر زيادة…', ''],
    [11.5, 15.0, 'ROAD', 1.5, 4, 'المشروم بقى مظلة للعربيات.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 4, 12, 'بقى قد البيوت.', 'بيت ٤ أدوار = ١٢ م'],
    [18.5, 22.0, 'AER_LOW', 12, 25, 'المدينة بقت غابة مشروم!', 'أكبر كائن حي في الدنيا: فطر في أمريكا مساحته ٩ كم²'],
    [22.0, 26.0, 'AER_MID', 25, 45, 'الشمس مبقتش بتوصل للشارع.', ''],
    [26.0, 30.0, 'AER_HI', 45, 60, 'أطول من العمارات العالية!', ''],
    [30.0, 38.0, 'AER_MID', 60, 60, 'والجراثيم طايرة في كل حتة…', ''],
  ],
  num: d => Hm(d) < 0.995 ? AR(Math.round(Hm(d) * 100)) + ' سم' : AR(Math.floor(Hm(d) + 1e-6)) + ' م',
  lbl: 'طول المشروم',
  stats: d => {
    const s = ['٦٠ مشرومة في المدينة'];
    if (d >= 2) s.push('العربيات تحت الضل');
    if (d >= 25) s.push('الشارع ضلمة طول اليوم');
    return s;
  },
  ask: 'كنت هتعمل بيه إيه؟',
  state: d => ({ people: d < 4 ? 1 : 0.3, fall: d > 20 ? 0.6 : 0, fallSpeed: 0.3, flutter: 3, flutterHz: 0.6, flakeSize: 0.4 }),
  init(C) {
    const { THREE } = C, R = C.rng(23);
    const spots = [[-12, 50], [-9, 53.5], [-15.5, 47.5], [-48, 5.6], [-50, -4], [10, 1.5], [-2, -4.5], [-10, -11], [5, -6], [-40, 30], [5, 40], [30, 28], [-75, 45], [55, 50], [-30, -10]];
    for (let i = 0; i < 50; i++) spots.push([-240 + R() * 480, R() < 0.5 ? 14 + R() * 56 : -20 - R() * 160]);
    const capCols = [['#e53935', '#ffffff'], ['#ff8f00', '#fff3c4'], ['#8e5bd6', '#f3e5ff'], ['#c97b3c', '#f4dcc0'], ['#d81b60', '#ffffff']];
    const tex = capCols.map(([a, b], k) => { const t = canvasTex(C, 128, (g, n) => {
      g.fillStyle = a; g.fillRect(0, 0, n, n); const r2 = C.rng(k + 1);
      for (let i = 0; i < 14; i++) { g.fillStyle = b; g.beginPath(); g.ellipse(r2() * n, r2() * n * 0.8, 5 + r2() * 7, 4 + r2() * 5, 0, 0, 6.3); g.fill(); } });
      t.colorSpace = THREE.SRGBColorSpace; return t; });
    const stemM = new THREE.MeshStandardMaterial({ color: 0xf6efe3, roughness: 0.9 }), gillM = new THREE.MeshStandardMaterial({ color: 0xe9d9bf, roughness: 1, side: THREE.DoubleSide });
    for (const [x, z] of spots) {
      const g = new THREE.Group(), k = Math.floor(R() * tex.length);
      const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.15, 1, 12), stemM); stem.position.y = 0.5; g.add(stem);
      const cap = new THREE.Mesh(new THREE.SphereGeometry(0.42, 22, 12, 0, 6.3, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ map: tex[k], roughness: 0.45 }));
      cap.position.y = 0.92; cap.scale.y = 0.75; g.add(cap);
      const gill = new THREE.Mesh(new THREE.CircleGeometry(0.42, 22), gillM); gill.rotation.x = Math.PI / 2; gill.position.y = 0.92; g.add(gill);
      g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
      g.position.set(x, 0, z); g.rotation.y = R() * 6; C.scene.add(g);
      shrooms.push({ g, w: 0.85 + R() * 0.3, ph: R() * 6 });
    }
    flakeColors(C, [[1, 0.95, 0.85], [0.95, 0.85, 0.7], [1, 1, 1]]);     // spores
  },
  update(C, st) {
    const h = Hm(st.d);
    for (const s of shrooms) {
      const hh = h * s.w, wob = 1 + 0.02 * Math.sin(st.t * 1.5 + s.ph);
      s.g.scale.set(hh * 0.9 * wob, hh, hh * 0.9 * wob);
    }
    if (st.d > 25) { C.sun.intensity = 2.5 * (1 - 0.3 * Math.min(1, (st.d - 25) / 20)); }
  },
});
