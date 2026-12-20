// FS-V «لو السما مطرت سمك؟» — fish rain on the city; the layer rises 10 cm a day.
// Facts: "animal rain" is a real, rare event: a waterspout sucks small fish or frogs out of a lake and drops them
// miles away; in Yoro, Honduras, people report a fish rain almost every year and hold a "Lluvia de Peces" festival.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops, top;
const H = d => 0.1 * d;
export default makeEpisode({
  title: 'لو السما مطرت سمك؟',
  hook: 'ده شكل المدينة بعد ١٠٠ يوم!',
  end: 100, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'مطر السمك حاجة حقيقية بتحصل نادرًا'],
    [8.0, 11.5, 'STREET', 0, 2, 'السما بتمطر سمك!', 'الإعصار المائي بيشفط السمك من البحيرة ويرميه بعيد'],
    [11.5, 15.0, 'ROAD', 2, 10, 'العربيات بتغرق في السمك.', 'في هندوراس بيعملوا مهرجان لمطر السمك كل سنة'],
    [15.0, 18.5, 'FACADE', 10, 35, 'السمك وصل الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 35, 60, 'المدينة بقت سوق سمك عملاق!', ''],
    [22.0, 26.0, 'AER_MID', 60, 85, 'بحر فضي… كله سمك.', ''],
    [26.0, 30.0, 'AER_MID', 85, 100, 'والقطط بقت أسعد قطط في الدنيا.', ''],
    [30.0, 38.0, 'AER_LOW', 100, 100, 'مين جعان؟', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع السمك في الشارع',
  stats: d => { const s = [d < 2 ? 'القطط فرحانة' : 'القطط مش مصدقة']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 10) s.push('الصيادين قاعدين في البيت'); return s; },
  ask: 'بتحب السمك مشوي ولا مقلي؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 2 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, S = 0xc9d6e3, B = 0x5c7fa3, O = 0xff9a3c, K = 0x111111, W = 0xffffff;
    const fishGeo = (body, back) => merged(C, [
      [new THREE.SphereGeometry(0.05, 12, 9), body, { s: [1.6, 0.75, 0.42], p: [0, 0.03, 0] }],
      [new THREE.SphereGeometry(0.04, 10, 7), back, { s: [1.6, 0.4, 0.38], p: [-0.005, 0.055, 0] }],
      [new THREE.ConeGeometry(0.035, 0.05, 4), back, { p: [-0.095, 0.03, 0], r: [0, 0, Math.PI / 2], s: [1, 1, 0.25] }],
      [new THREE.ConeGeometry(0.015, 0.03, 4), back, { p: [0, 0.085, 0], s: [1.6, 1, 0.25] }],
      [new THREE.SphereGeometry(0.011, 6, 5), W, { p: [0.055, 0.04, 0.018] }], [new THREE.SphereGeometry(0.011, 6, 5), W, { p: [0.055, 0.04, -0.018] }],
      [new THREE.SphereGeometry(0.006, 5, 4), K, { p: [0.06, 0.041, 0.024] }], [new THREE.SphereGeometry(0.006, 5, 4), K, { p: [0.06, 0.041, -0.024] }],
    ]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.25, metalness: 0.35, emissive: 0x1a2430, emissiveIntensity: 0.5 });
    drops = rain(C, { N: 900, box: 40, height: 40, speed: 9, size: 2.5, geo: fishGeo(S, B), mat });
    top = loose(C, { N: 1600, geo: fishGeo(S, B), mat, size: 1.8, bob: 0.02, spin: 0.6 });
    const top2 = loose(C, { N: 500, seed: 17, geo: fishGeo(O, 0xe8601c), mat, size: 1.8, bob: 0.02, spin: 0.6 }); top.b = top2;
    pile = fill(C, { color: 0xffffff, rough: 0.3, amp: 0.06, wl: 0.3, speed: 0.3,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#6f8aa6'; g.fillRect(0, 0, n, n); const R = C.rng(11);
        for (let i = 0; i < 230; i++) { const x = R() * n, y = R() * n, a = R() * 6.3, o = R() < 0.15;
          g.save(); g.translate(x, y); g.rotate(a);
          const gr = g.createLinearGradient(0, -6, 0, 6); gr.addColorStop(0, o ? '#e8601c' : '#5c7fa3'); gr.addColorStop(1, o ? '#ffc07a' : '#e6eef6'); g.fillStyle = gr;
          g.beginPath(); g.ellipse(0, 0, 15, 6, 0, 0, 6.3); g.fill();
          g.beginPath(); g.moveTo(-13, 0); g.lineTo(-22, -6); g.lineTo(-22, 6); g.fill();
          g.fillStyle = '#111'; g.beginPath(); g.arc(9, -1, 1.5, 0, 6.3); g.fill(); g.restore(); } }), rep: 280 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.05 : 0, st.t);
    drops.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1);
    top.set(h + 0.01, st.t, h > 0.03); top.b.set(h + 0.01, st.t, h > 0.03);
  },
});
