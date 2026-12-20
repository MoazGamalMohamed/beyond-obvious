// FS-V «لو السما مطرت بيتزا؟» — pizzas rain on the city; the layer rises 25 cm a day.
// Facts: the largest pizza on record covered ~1,296 m2 (Los Angeles, 2023, Guinness World Records); pizza Margherita
// is linked to Naples (1889 story of Queen Margherita); a slice of pizza is roughly a quarter of a person's daily salt.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops, top;
const H = d => 0.25 * d;
export default makeEpisode({
  title: 'لو السما مطرت بيتزا؟',
  hook: 'ده شكل المدينة بعد ٨٠ يوم!',
  end: 80, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'أكبر بيتزا اتعملت مساحتها حوالي ١٣٠٠ متر مربع'],
    [8.0, 11.5, 'STREET', 0, 1.2, 'السما بتمطر بيتزا!', 'يعني قد ٥ ملاعب تنس!'],
    [11.5, 15.0, 'ROAD', 1.2, 6, 'العربيات غرقت في الجبنة.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 6, 20, 'البيتزا وصلت الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت فرن عملاق!', 'بيتزا مارجريتا اتسمت على اسم ملكة إيطاليا'],
    [22.0, 26.0, 'AER_MID', 45, 70, 'بحر جبنة وصلصة.', ''],
    [26.0, 30.0, 'AER_MID', 70, 80, 'وريحة البيتزا في كل حتة.', ''],
    [30.0, 38.0, 'AER_LOW', 80, 80, 'محتاجين مية ساقعة كتير!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع البيتزا في الشارع',
  stats: d => { const s = [d < 1 ? 'الناس بتاكل' : 'الناس شبعت وطلعت فوق']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 20) s.push('محلات البيتزا قفلت'); return s; },
  ask: 'بيتزا بالجبنة بس ولا بكل حاجة؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C;
    const slice = () => { const parts = [[new THREE.CylinderGeometry(0.09, 0.09, 0.012, 3, 1, false, 0, Math.PI / 3), 0xffc94a, {}],
      [new THREE.CylinderGeometry(0.093, 0.093, 0.02, 6, 1, false, 0, Math.PI / 3), 0xd18a3a, { p: [0, -0.004, 0] }]];
      for (const [x, z] of [[0.03, 0.03], [0.055, 0.015], [0.045, 0.05]]) parts.push([new THREE.CylinderGeometry(0.01, 0.01, 0.006, 8), 0xc62828, { p: [x, 0.008, z] }]);
      parts.push([new THREE.BoxGeometry(0.008, 0.005, 0.008), 0x2e7d32, { p: [0.04, 0.01, 0.035] }]);
      return merged(C, parts); };
    const geo = slice();
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, emissive: 0x2a1500, emissiveIntensity: 0.35 });
    drops = [rain(C, { N: 800, box: 40, height: 40, speed: 9, size: 2.8, geo, mat, seed: 21 })];
    top = [loose(C, { N: 2200, geo, mat, seed: 111, size: 2.0, bob: 0.0, spin: 0 })];
    pile = fill(C, { color: 0xffffff, rough: 0.5, amp: 0.08, wl: 0.25, speed: 0.15,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#f2b23c'; g.fillRect(0, 0, n, n); const R = C.rng(8);
        for (let i = 0; i < 60; i++) { const x = R() * n, y = R() * n, a = R() * 6.3;
          g.fillStyle = '#c97f2e'; g.beginPath(); g.moveTo(x, y); g.arc(x, y, 30, a, a + 1.05); g.closePath(); g.fill();
          g.fillStyle = '#ffd25e'; g.beginPath(); g.moveTo(x, y); g.arc(x, y, 25, a + 0.05, a + 1.0); g.closePath(); g.fill(); }
        for (let i = 0; i < 380; i++) { const x = R() * n, y = R() * n; g.fillStyle = '#c62828'; g.beginPath(); g.arc(x, y, 3.6, 0, 6.3); g.fill(); g.fillStyle = 'rgba(0,0,0,0.15)'; g.beginPath(); g.arc(x + 1, y + 1, 1, 0, 6.3); g.fill(); }
        for (let i = 0; i < 300; i++) { g.fillStyle = R() < 0.5 ? '#2e7d32' : '#fff5d6'; g.fillRect(R() * n, R() * n, 2.5, 2); } }), rep: 200 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.08 : 0, st.t);
    drops.forEach(r => r.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1));
    top.forEach(r => r.set(h + 0.05, st.t, h > 0.03));
  },
});
