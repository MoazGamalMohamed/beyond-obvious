// FS-V «لو السما مطرت دببة جيلي؟» — gummy bears rain on the city; the layer rises 20 cm a day.
// Facts: the gummy bear was invented in 1922 by Hans Riegel in Bonn, Germany; one maker alone produces ~100 million
// gummy bears a day; the chewiness comes from gelatin.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops = [], tops = [];
const H = d => 0.2 * d;
const FLAV = [[0xff2e4d, 0], [0xffd60a, 0], [0x37d67a, 0], [0xff8c1a, 0], [0xffffff, 0], [0xb15cff, 0]];
export default makeEpisode({
  title: 'لو السما مطرت دببة جيلي؟',
  hook: 'ده شكل المدينة بعد ١٠٠ يوم!',
  end: 100, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'دبدوب الجيلي اتخترع سنة ١٩٢٢ في ألمانيا'],
    [8.0, 11.5, 'STREET', 0, 1.5, 'السما بتمطر دببة جيلي!', 'مصنع واحد بس بيعمل حوالي ١٠٠ مليون دبدوب في اليوم'],
    [11.5, 15.0, 'ROAD', 1.5, 7, 'العربيات لزقت في الجيلي.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 7, 20, 'الجيلي وصل الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت كيس حلويات!', ''],
    [22.0, 26.0, 'AER_MID', 45, 75, 'بحر بكل الألوان.', ''],
    [26.0, 30.0, 'AER_MID', 75, 100, 'بس أطول العمارات باينة.', ''],
    [30.0, 38.0, 'AER_LOW', 100, 100, 'محتاجين دكتور أسنان!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الجيلي',
  stats: d => { const s = [d < 1 ? 'الأطفال بتلم' : 'الأطفال طلعوا فوق']; if (d >= 2) s.push('الطرق لزقة'); if (d >= 20) s.push('كل حاجة ريحتها فراولة'); return s; },
  ask: 'أنهي لون دبدوب الأحلى؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, CONE = 0xd99a4e, CD = 0xa86b2d;
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, emissive: 0x221510, emissiveIntensity: 0.35, flatShading: true });
    const bearGeo = merged(C, [
      [new THREE.SphereGeometry(0.03, 10, 8), 0xffffff, { p: [0, 0.03, 0], s: [0.8, 1.1, 0.6] }],
      [new THREE.SphereGeometry(0.022, 10, 8), 0xffffff, { p: [0, 0.075, 0], s: [1, 0.9, 0.7] }],
      [new THREE.SphereGeometry(0.01, 6, 5), 0xffffff, { p: [0.015, 0.095, 0] }], [new THREE.SphereGeometry(0.01, 6, 5), 0xffffff, { p: [-0.015, 0.095, 0] }],
      [new THREE.SphereGeometry(0.011, 6, 5), 0xffffff, { p: [0.027, 0.045, 0] }], [new THREE.SphereGeometry(0.011, 6, 5), 0xffffff, { p: [-0.027, 0.045, 0] }],
      [new THREE.SphereGeometry(0.012, 6, 5), 0xffffff, { p: [0.015, 0.002, 0] }], [new THREE.SphereGeometry(0.012, 6, 5), 0xffffff, { p: [-0.015, 0.002, 0] }],
    ]);
    FLAV.forEach(([c], i) => {
      const m = new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.15, transmission: 0, transparent: true, opacity: 0.88, emissive: c, emissiveIntensity: 0.25, clearcoat: 1 });
      drops.push(rain(C, { N: 170, box: 40, height: 40, speed: 8, size: 2.6, geo: bearGeo, mat: m, seed: 40 + i }));
      tops.push(loose(C, { N: 380, geo: bearGeo, mat: m, seed: 60 + i, size: 2.4, bob: 0.005, spin: 0.15 }));
    });
    pile = fill(C, { color: 0xffffff, rough: 0.55, amp: 0.12, wl: 0.5, speed: 0.2,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#ffb0c0'; g.fillRect(0, 0, n, n); const R = C.rng(12);
        const cols = ['#ff2e4d', '#ffd60a', '#37d67a', '#ff8c1a', '#ffffff', '#b15cff'];
        for (let i = 0; i < 160; i++) { const x = R() * n, y = R() * n, r = 10 + R() * 10, c = cols[i % 6];
          g.fillStyle = 'rgba(0,0,0,0.12)'; g.beginPath(); g.arc(x + 2, y + 3, r, 0, 6.3); g.fill();
          g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fill();
          g.fillStyle = 'rgba(255,255,255,0.55)'; g.beginPath(); g.arc(x - r * 0.35, y - r * 0.35, r * 0.3, 0, 6.3); g.fill(); }
        }), rep: 150 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.08 : 0, st.t);
    drops.forEach(r => r.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1));
    tops.forEach(r => r.set(h + 0.12, st.t, h > 0.03));
  },
});
