// FS-V «لو السما مطرت موز؟» — bananas rain on the city; the layer rises 25 cm a day.
// Facts: botanically a banana is a berry (a strawberry is not); bananas contain potassium, a tiny part of which
// (potassium-40) is naturally radioactive, harmless; India grows the most bananas in the world (FAO).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops, top;
const H = d => 0.25 * d;
export default makeEpisode({
  title: 'لو السما مطرت موز؟',
  hook: 'ده شكل المدينة بعد ٨٠ يوم!',
  end: 80, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'علميًا الموز من التوت… والفراولة لأ!'],
    [8.0, 11.5, 'STREET', 0, 1.2, 'السما بتمطر موز!', 'الهند أكتر بلد بتزرع موز في العالم'],
    [11.5, 15.0, 'ROAD', 1.2, 6, 'العربيات بتتزحلق على القشر.', 'الموز فيه بوتاسيوم مشع شوية… بس مفيش أي خطر'],
    [15.0, 18.5, 'FACADE', 6, 20, 'الموز وصل الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت سبت فاكهة!', ''],
    [22.0, 26.0, 'AER_MID', 45, 70, 'بحر أصفر عمقه ٦ أدوار.', ''],
    [26.0, 30.0, 'AER_MID', 70, 80, 'والقرود جاية من كل حتة.', ''],
    [30.0, 38.0, 'AER_LOW', 80, 80, 'محتاجين لبن كتير للميلك شيك!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الموز في الشارع',
  stats: d => { const s = [d < 1 ? 'الناس بتلم موز' : 'الناس طلعت فوق']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 20) s.push('سعر الموز صفر'); return s; },
  ask: 'بتحب الموز أصفر ولا بنقط سودا؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, Y = 0xffd23f, B = 0x5d4037, G = 0x9ccc65;
    const geo = merged(C, [
      [new THREE.TorusGeometry(0.07, 0.017, 7, 12, 1.9), Y, { r: [0, 0, 0.6], s: [1, 1, 1.15] }],
      [new THREE.CylinderGeometry(0.006, 0.008, 0.025, 5), G, { p: [0.068 * Math.cos(2.5), 0.068 * Math.sin(2.5), 0], r: [0, 0, 2.5 + 1.57] }],
      [new THREE.SphereGeometry(0.008, 5, 4), B, { p: [0.07 * Math.cos(0.6), 0.07 * Math.sin(0.6), 0] }],
    ]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.45, emissive: 0x332600, emissiveIntensity: 0.4, flatShading: true });
    drops = rain(C, { N: 900, box: 40, height: 40, speed: 9, size: 2.6, geo, mat });
    top = loose(C, { N: 2400, geo, mat, size: 1.8, bob: 0.005, spin: 0 });
    pile = fill(C, { color: 0xffffff, rough: 0.45, amp: 0.1, wl: 0.25, speed: 0.3,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#c9a227'; g.fillRect(0, 0, n, n); const R = C.rng(6);
        g.lineCap = 'round';
        for (let i = 0; i < 220; i++) { const x = R() * n, y = R() * n, a = R() * 6.3;
          g.strokeStyle = '#a5841a'; g.lineWidth = 10; g.beginPath(); g.arc(x + 1.5, y + 2, 16, a, a + 1.8); g.stroke();
          g.strokeStyle = R() < 0.1 ? '#c6e36a' : '#ffd84a'; g.lineWidth = 8; g.beginPath(); g.arc(x, y, 16, a, a + 1.8); g.stroke();
          g.strokeStyle = '#fff3a8'; g.lineWidth = 2; g.beginPath(); g.arc(x, y, 14, a + 0.2, a + 1.5); g.stroke();
          g.fillStyle = '#4e342e'; g.beginPath(); g.arc(x + Math.cos(a) * 16, y + Math.sin(a) * 16, 2.5, 0, 6.3); g.fill(); } }), rep: 260 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.08 : 0, st.t);
    drops.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1);
    top.set(h + 0.03, st.t, h > 0.03);
  },
});
