// FS-V «لو السما مطرت طماطم؟» — tomatoes rain on the city; the red layer rises 25 cm a day.
// Facts: La Tomatina, Buñol (Spain): every August about 120 tonnes of over-ripe tomatoes are thrown in about one hour;
// tomatoes are ~95 % water (USDA), botanically a fruit (a berry).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops, top;
const H = d => 0.25 * d;
export default makeEpisode({
  title: 'لو السما مطرت طماطم؟',
  hook: 'ده شكل المدينة بعد ٨٠ يوم!',
  end: 80, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'إسبانيا كل سنة: ١٢٠ طن طماطم بيترموا في ساعة!'],
    [8.0, 11.5, 'STREET', 0, 1.2, 'السما بتمطر طماطم!', 'الطماطم حوالي ٩٥٪ مية'],
    [11.5, 15.0, 'ROAD', 1.2, 6, 'العربيات غرقت في الصلصة.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 6, 20, 'الدور التاني بقى أحمر.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت طبق سلطة!', 'علميًا الطماطم فاكهة مش خضار'],
    [22.0, 26.0, 'AER_MID', 45, 70, 'بحر أحمر عمقه ٦ أدوار.', ''],
    [26.0, 30.0, 'AER_MID', 70, 80, 'وريحة الصلصة في كل حتة.', ''],
    [30.0, 38.0, 'AER_LOW', 80, 80, 'محتاجين مكرونة كتير!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الطماطم في الشارع',
  stats: d => { const s = [d < 1 ? 'الناس بتلم في شنط' : 'الناس طلعت فوق']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 20) s.push('سعر الطماطم صفر'); return s; },
  ask: 'كنت هتعمل بيها إيه؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, Rd = 0xe53935, G = 0x2e7d32;
    const geo = merged(C, [
      [new THREE.SphereGeometry(0.035, 14, 10), Rd, { s: [1, 0.85, 1] }],
      [new THREE.ConeGeometry(0.02, 0.006, 5), G, { p: [0, 0.03, 0] }],
      [new THREE.CylinderGeometry(0.003, 0.003, 0.012, 4), G, { p: [0, 0.036, 0] }],
    ]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.25, emissive: 0x330000, emissiveIntensity: 0.4 });
    drops = rain(C, { N: 900, box: 40, height: 40, speed: 11, size: 2.2, geo, mat });
    top = loose(C, { N: 2400, geo, mat, size: 1.4, bob: 0.005, spin: 0 });
    pile = fill(C, { color: 0xffffff, rough: 0.3, amp: 0.1, wl: 0.25, speed: 0.3,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#9e1b16'; g.fillRect(0, 0, n, n); const R = C.rng(5);
        for (let i = 0; i < 300; i++) { const x = R() * n, y = R() * n, r = 7 + R() * 4;
          const gr = g.createRadialGradient(x - 3, y - 3, 1, x, y, r); gr.addColorStop(0, '#ff8a80'); gr.addColorStop(0.4, '#e53935'); gr.addColorStop(1, '#b71c1c');
          g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fill(); g.fillStyle = '#2e7d32'; g.fillRect(x - 1.5, y - r * 0.75, 3, 3); } }), rep: 300 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.1 : 0, st.t);
    drops.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1);
    top.set(h + 0.01, st.t, h > 0.03);
  },
});
