// FS-V «لو السما مطرت آيس كريم؟» — ice-cream cones rain on the city; the layer rises 20 cm a day.
// Facts: the ice-cream cone became famous at the 1904 St. Louis World's Fair; up to about half the volume of
// cheap ice cream is whipped-in air ("overrun" up to 100 %); ice cream is served at about -12 °C.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops = [], tops = [];
const H = d => 0.2 * d;
const FLAV = [[0xff8fb3, 0xffd1e0], [0x8b5a3c, 0xb98563], [0xfff3d6, 0xffffff], [0x9be07a, 0xd2f5bf], [0x8fd3ff, 0xd6f0ff], [0xffb347, 0xffe0b3]];
export default makeEpisode({
  title: 'لو السما مطرت آيس كريم؟',
  hook: 'ده شكل المدينة بعد ١٠٠ يوم!',
  end: 100, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم حر عادي', 'الآيس كريم بيتقدم على حوالي ١٢ تحت الصفر'],
    [8.0, 11.5, 'STREET', 0, 1.5, 'السما بتمطر آيس كريم!', 'البسكوتة الكون اشتهرت سنة ١٩٠٤ في أمريكا'],
    [11.5, 15.0, 'ROAD', 1.5, 7, 'العربيات غرقت في الفراولة.', 'ممكن نص حجم الآيس كريم يكون هوا'],
    [15.0, 18.5, 'FACADE', 7, 20, 'الآيس كريم وصل الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت كاسة آيس كريم!', ''],
    [22.0, 26.0, 'AER_MID', 45, 75, 'بحر بكل الألوان.', ''],
    [26.0, 30.0, 'AER_MID', 75, 100, 'بس أطول العمارات باينة.', ''],
    [30.0, 38.0, 'AER_LOW', 100, 100, 'محتاجين معلقة كبيرة أوي!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الآيس كريم',
  stats: d => { const s = [d < 1 ? 'الأطفال بتجري' : 'الأطفال طلعوا فوق']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 20) s.push('الدنيا ساقعة جدًا'); return s; },
  ask: 'شوكولاتة ولا فراولة ولا فانيليا؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, CONE = 0xd99a4e, CD = 0xa86b2d;
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, emissive: 0x221510, emissiveIntensity: 0.35, flatShading: true });
    FLAV.forEach(([c, h], i) => {
      const geo = merged(C, [
        [new THREE.ConeGeometry(0.035, 0.11, 8), CONE, { p: [0, -0.055, 0], r: [Math.PI, 0, 0] }],
        [new THREE.TorusGeometry(0.034, 0.008, 5, 10), CD, { p: [0, 0.0, 0], r: [Math.PI / 2, 0, 0] }],
        [new THREE.SphereGeometry(0.042, 10, 8), c, { p: [0, 0.03, 0] }],
        [new THREE.SphereGeometry(0.016, 6, 5), h, { p: [-0.015, 0.058, 0.012] }],
        [new THREE.SphereGeometry(0.006, 5, 4), 0xd7263d, { p: [0, 0.075, 0] }],
      ]);
      drops.push(rain(C, { N: 180, box: 40, height: 40, speed: 8, size: 2.6, geo, mat, seed: 40 + i }));
      tops.push(loose(C, { N: 380, geo, mat, seed: 60 + i, size: 2.4, bob: 0.005, spin: 0.15 }));
    });
    pile = fill(C, { color: 0xffffff, rough: 0.55, amp: 0.12, wl: 0.5, speed: 0.2,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#ffe6ee'; g.fillRect(0, 0, n, n); const R = C.rng(12);
        const cols = ['#ff8fb3', '#8b5a3c', '#fff3d6', '#9be07a', '#8fd3ff', '#ffb347'];
        for (let i = 0; i < 160; i++) { const x = R() * n, y = R() * n, r = 10 + R() * 10, c = cols[i % 6];
          g.fillStyle = 'rgba(0,0,0,0.12)'; g.beginPath(); g.arc(x + 2, y + 3, r, 0, 6.3); g.fill();
          g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fill();
          g.fillStyle = 'rgba(255,255,255,0.55)'; g.beginPath(); g.arc(x - r * 0.35, y - r * 0.35, r * 0.3, 0, 6.3); g.fill(); }
        for (let i = 0; i < 400; i++) { g.fillStyle = ['#ff3b6b', '#ffd23f', '#3bceac', '#6a4cff', '#ffffff'][i % 5]; g.fillRect(R() * n, R() * n, 3, 1.4); } }), rep: 130 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.08 : 0, st.t);
    drops.forEach(r => r.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1));
    tops.forEach(r => r.set(h + 0.12, st.t, h > 0.03));
  },
});
