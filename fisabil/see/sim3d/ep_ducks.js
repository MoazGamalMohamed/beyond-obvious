// FS-V «لو السما مطرت بط مطاط؟» — rubber ducks rain on the city; the layer rises 20 cm a day.
// Facts: in January 1992 a container with 28,800 floating bath toys (ducks, turtles, beavers, frogs) fell into the
// Pacific; they drifted for years and washed up around the world, helping oceanographer Curtis Ebbesmeyer map
// ocean currents. A rubber duck ~10 cm, floats because it is hollow and full of air.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops, top;
const H = d => 0.2 * d;
export default makeEpisode({
  title: 'لو السما مطرت بط مطاط؟',
  hook: 'ده شكل المدينة بعد ١٠٠ يوم!',
  end: 100, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'سنة ١٩٩٢: ٢٨ ألف لعبة بط وقعت في المحيط'],
    [8.0, 11.5, 'STREET', 0, 1.5, 'السما بتمطر بط!', 'البط ده فضل يعوم سنين ويوصل شطوط الدنيا'],
    [11.5, 15.0, 'ROAD', 1.5, 7, 'العربيات بتغرق في البط.', 'العلماء عرفوا منه طريق تيارات المحيط'],
    [15.0, 18.5, 'FACADE', 7, 20, 'البط وصل الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت بانيو عملاق!', ''],
    [22.0, 26.0, 'AER_MID', 45, 75, 'بحر أصفر… كله بط.', ''],
    [26.0, 30.0, 'AER_MID', 75, 100, 'بس أطول العمارات باينة.', ''],
    [30.0, 38.0, 'AER_LOW', 100, 100, 'كواك!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع البط في الشارع',
  stats: d => { const s = [d < 1 ? 'الناس بتلم بط' : 'الناس طلعت فوق']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 20) s.push('كل حاجة صفرا'); return s; },
  ask: 'كام بطة تقدر تشيل في إيدك؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, Y = 0xffd60a, O = 0xff8f00, K = 0x111111, W = 0xffffff;
    const geo = merged(C, [
      [new THREE.SphereGeometry(0.045, 12, 9), Y, { s: [1.3, 0.85, 1], p: [0, 0.035, 0] }],
      [new THREE.SphereGeometry(0.03, 12, 9), Y, { p: [0.04, 0.085, 0] }],
      [new THREE.ConeGeometry(0.012, 0.03, 6), O, { p: [0.075, 0.08, 0], r: [0, 0, -Math.PI / 2], s: [1, 1, 0.6] }],
      [new THREE.SphereGeometry(0.008, 6, 5), W, { p: [0.062, 0.095, 0.016] }], [new THREE.SphereGeometry(0.008, 6, 5), W, { p: [0.062, 0.095, -0.016] }],
      [new THREE.SphereGeometry(0.0045, 5, 4), K, { p: [0.068, 0.096, 0.017] }], [new THREE.SphereGeometry(0.0045, 5, 4), K, { p: [0.068, 0.096, -0.017] }],
      [new THREE.ConeGeometry(0.02, 0.04, 6), Y, { p: [-0.06, 0.06, 0], r: [0, 0, 1.0] }],
    ]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.3, emissive: 0x332200, emissiveIntensity: 0.4 });
    drops = rain(C, { N: 900, box: 40, height: 40, speed: 9, size: 2.5, geo, mat });
    top = loose(C, { N: 2400, geo, mat, size: 1.6, bob: 0.01, spin: 0.2 });
    pile = fill(C, { color: 0xffffff, rough: 0.35, amp: 0.08, wl: 0.3, speed: 0.4,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#e0a800'; g.fillRect(0, 0, n, n); const R = C.rng(9);
        for (let i = 0; i < 260; i++) { const x = R() * n, y = R() * n, a = R() < 0.5 ? 1 : -1;
          const gr = g.createRadialGradient(x - 3, y - 3, 1, x, y, 11); gr.addColorStop(0, '#fff7b0'); gr.addColorStop(1, '#ffc400'); g.fillStyle = gr;
          g.beginPath(); g.ellipse(x, y, 11, 8, 0, 0, 6.3); g.fill(); g.beginPath(); g.arc(x + a * 8, y - 6, 6, 0, 6.3); g.fill();
          g.fillStyle = '#ff8f00'; g.beginPath(); g.ellipse(x + a * 14, y - 6, 3.5, 2, 0, 0, 6.3); g.fill();
          g.fillStyle = '#111'; g.beginPath(); g.arc(x + a * 10, y - 8, 1.3, 0, 6.3); g.fill(); } }), rep: 300 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.1 : 0, st.t);
    drops.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1);
    top.set(h + 0.01, st.t, h > 0.03);
  },
});
