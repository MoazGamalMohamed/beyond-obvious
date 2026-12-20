// FS-V «لو عباد الشمس طوله زاد متر كل يوم؟» — sunflowers sprout across the city and grow 1 m taller a day.
// Facts: tallest sunflower on record 9.17 m (Hans-Peter Schiffer, Germany, 2014, Guinness World Records); young
// sunflowers turn their heads to follow the Sun across the sky during the day (Atamian et al., Science 2016).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';

let flowers = [];
const Hf = d => 0.3 + d;
export default makeEpisode({
  title: 'لو عباد الشمس طوله زاد متر كل يوم؟',
  hook: 'ده شكل المدينة بعد ٦٠ يوم!',
  end: 60, hookShot: 'AER_MID', shots: Object.assign({}, SHOTS, { PARK: { p: [-12.4, 0.45, 50.6], p2: [-12.6, 0.45, 50.3], look: [-14, 0.5, 48], fov: 55, wob: 0.03 } }),
  sound: 'birds', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'PARK', 0, 0, 'النهارده: زرعة عباد شمس صغيرة', 'أطول عباد شمس اتسجل: ٩ م'],
    [8.0, 11.5, 'STREET', 0, 2, 'كل يوم متر زيادة…', 'وهو صغير بيلف وشه ورا الشمس طول اليوم'],
    [11.5, 15.0, 'ROAD', 2, 9, 'كسر الرقم القياسي!', ''],
    [15.0, 18.5, 'FACADE', 9, 20, 'بيبص في شبابيك الدور السادس.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 35, 'غابة صفرا فوق المدينة!', ''],
    [22.0, 26.0, 'AER_MID', 35, 50, 'وكلهم باصين ناحية الشمس.', ''],
    [26.0, 30.0, 'AER_HI', 50, 60, 'أطول من العمارات العالية.', ''],
    [30.0, 38.0, 'AER_MID', 60, 60, 'ولب لكل سكان المدينة!', 'القرص الكبير فيه أكتر من ألف بذرة'],
  ],
  num: d => Hf(d) < 0.995 ? AR(Math.round(Hf(d) * 100)) + ' سم' : AR(Math.floor(Hf(d) + 1e-6)) + ' م',
  lbl: 'طول عباد الشمس',
  stats: d => { const s = ['٦٠ زرعة في المدينة']; if (d >= 9) s.push('أطول من الرقم القياسي'); if (d >= 25) s.push('الشوارع في الضل'); return s; },
  ask: 'بتحب اللب أبيض ولا سوري؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 5 ? 1 : 0.4 }),
  init(C) {
    const { THREE } = C, R = C.rng(41);
    const spots = [[-14, 48], [-11, 51], [-17.5, 46], [-58, 9.5], [-46, 9.6], [-30, 9.4], [10, 1.5], [-2, -4.5], [-10, -11], [5, -6], [-40, 30], [5, 40], [30, 28], [-75, 45], [55, 50], [-30, -10]];
    for (let i = 0; i < 45; i++) spots.push([-240 + R() * 480, R() < 0.5 ? 14 + R() * 56 : -20 - R() * 160]);
    const stemM = new THREE.MeshStandardMaterial({ color: 0x4caf50, roughness: 0.7 }), leafM = new THREE.MeshStandardMaterial({ color: 0x388e3c, roughness: 0.7, side: THREE.DoubleSide, flatShading: true });
    const petalM = new THREE.MeshStandardMaterial({ color: 0xffc107, roughness: 0.6, emissive: 0x6a4a00, emissiveIntensity: 0.25, flatShading: true });
    const diskM = new THREE.MeshStandardMaterial({ color: 0x4e2a12, roughness: 0.95 });
    for (const [x, z] of spots) {
      const g = new THREE.Group();
      const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.04, 1, 8), stemM); stem.position.y = 0.5; g.add(stem);
      for (const [y, a] of [[0.35, 0], [0.55, 2.2], [0.75, 4.1]]) { const l = new THREE.Mesh(new THREE.CircleGeometry(0.09, 6), leafM); l.scale.set(1.4, 0.8, 1); l.position.set(Math.cos(a) * 0.09, y, Math.sin(a) * 0.09); l.rotation.set(-1.0, -a, 0); g.add(l); }
      const head = new THREE.Group(); C.scene.add(head);
      const disk = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.035, 20), diskM); disk.rotation.x = Math.PI / 2; head.add(disk);
      for (let k = 0; k < 18; k++) { const a = k / 18 * 6.283; const p = new THREE.Mesh(new THREE.ConeGeometry(0.035, 0.12, 4), petalM);
        p.position.set(Math.cos(a) * 0.15, Math.sin(a) * 0.15, 0); p.rotation.z = a - Math.PI / 2; p.scale.z = 0.3; head.add(p); }
      g.traverse(o => { if (o.isMesh) o.castShadow = true; }); head.traverse(o => { if (o.isMesh) o.castShadow = true; });
      g.position.set(x, 0, z); C.scene.add(g);
      flowers.push({ g, head, x, z, w: 0.85 + R() * 0.3, ph: R() * 6 });
    }
  },
  update(C, st) {
    const h = Hf(st.d), sunYaw = -0.75 + 0.3 * Math.sin(st.t * 0.12);   // heads face the Sun (south-west), drifting slowly
    for (const f of flowers) {
      const hh = h * f.w, wd = Math.max(1, hh * 0.55); f.g.scale.set(wd, hh, wd);
      f.head.scale.setScalar(wd); f.head.position.set(f.x, hh, f.z);
      f.head.rotation.set(-0.25, sunYaw + 0.08 * Math.sin(st.t * 0.8 + f.ph), 0);
      f.g.rotation.z = 0.015 * Math.sin(st.t * 0.7 + f.ph);
    }
  },
});
