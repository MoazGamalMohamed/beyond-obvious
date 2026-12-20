// FS-V «لو كل إزازة بلاستيك في العالم اترمت في مدينتك؟» — every plastic bottle bought on Earth today lands here.
// Facts: about 1 million plastic bottles are bought every minute (Euromonitor, via The Guardian 2017) = ~1.4 billion
// a day; loosely piled, a 0.5 L bottle takes ~0.6 L of space -> ~840,000 m3 a day over this ~270,000 m2 city
// ~ 3 m a day; a plastic bottle may take ~450 years to break down (NOAA estimate).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops, top;
const H = d => 3 * d;
export default makeEpisode({
  title: 'لو كل إزازة بلاستيك في العالم اترمت في مدينتك؟',
  hook: 'ده شكل المدينة بعد ١٢ يوم!',
  end: 12, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: مدينة نضيفة', 'كل دقيقة الناس بتشتري حوالي مليون إزازة بلاستيك'],
    [8.0, 11.5, 'STREET', 0, 0.12, 'كل إزازة بتترمي… هنا!', 'يعني حوالي مليار و٤٠٠ مليون إزازة في اليوم'],
    [11.5, 15.0, 'ROAD', 0.12, 0.6, 'العربيات اختفت في ساعات.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 0.6, 3, 'كل يوم ٣ متر زيادة… دور كامل!', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 3, 7, 'في أسبوع المدينة غرقت.', ''],
    [22.0, 26.0, 'AER_MID', 7, 11, 'بحر بلاستيك فوق العمارات.', 'الإزازة ممكن تعيش حوالي ٤٥٠ سنة'],
    [26.0, 30.0, 'AER_MID', 11, 12, 'وده كله في ١٢ يوم بس.', ''],
    [30.0, 38.0, 'AER_LOW', 12, 12, 'والإزاز ده بيروح فين في الحقيقة؟', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع البلاستيك',
  stats: d => { const s = [d < 0.1 ? 'الناس ماشية عادي' : 'الناس طلعت فوق']; if (d >= 0.15) s.push('الطرق مقفولة'); if (d >= 3) s.push('كل يوم دور جديد'); return s; },
  ask: 'بتشرب كام إزازة في الأسبوع؟',
  askSub: 'اكتب الرقم في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d < 0.08 ? 1 : 0, walkSpeed: d > 0.02 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C;
    const mk = (body, cap) => merged(C, [
      [new THREE.CylinderGeometry(0.032, 0.032, 0.14, 10), body, { p: [0, 0, 0] }],
      [new THREE.CylinderGeometry(0.014, 0.032, 0.04, 10), body, { p: [0, 0.09, 0] }],
      [new THREE.CylinderGeometry(0.015, 0.015, 0.02, 8), cap, { p: [0, 0.12, 0] }],
      [new THREE.CylinderGeometry(0.0325, 0.0325, 0.05, 10), 0xffffff, { p: [0, -0.01, 0] }],
    ]);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.15, metalness: 0.1, emissive: 0x0c1a24, emissiveIntensity: 0.4, transparent: true, opacity: 0.9 });
    const kinds = [[0x9fd8ff, 0x1565c0], [0x9be7a0, 0x2e7d32], [0xe8f4ff, 0xd32f2f], [0x7fc8ff, 0xffffff]];
    drops = []; top = [];
    kinds.forEach(([b, c], i) => { const geo = mk(b, c);
      drops.push(rain(C, { N: 260, box: 40, height: 40, speed: 10, size: 2.6, geo, mat, seed: 30 + i }));
      top.push(loose(C, { N: 650, geo, mat, seed: 90 + i, size: 1.9, bob: 0.006, spin: 0.1 })); });
    pile = fill(C, { color: 0xffffff, rough: 0.2, amp: 0.1, wl: 0.3, speed: 0.3,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#5f8fb0'; g.fillRect(0, 0, n, n); const R = C.rng(6), cs = [['#bfe6ff', '#1565c0'], ['#bff0c2', '#2e7d32'], ['#f2f8ff', '#d32f2f'], ['#a9dbff', '#ffffff']];
        for (let i = 0; i < 260; i++) { const x = R() * n, y = R() * n, a = R() * 6.3, k = cs[i % 4];
          g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = k[0]; g.fillRect(-12, -4.5, 20, 9); g.beginPath(); g.moveTo(8, -4.5); g.lineTo(13, -2); g.lineTo(13, 2); g.lineTo(8, 4.5); g.fill();
          g.fillStyle = k[1]; g.fillRect(13, -2, 3, 4); g.fillStyle = '#ffffff'; g.fillRect(-6, -4.5, 6, 9); g.fillStyle = 'rgba(255,255,255,0.6)'; g.fillRect(-11, -3, 17, 1.5); g.restore(); } }), rep: 280 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.08 : 0, st.t);
    drops.forEach(r => r.set(st.d < 0.001 ? 0 : 0.7, st.t, h, 1));
    top.forEach(r => r.set(h + 0.03, st.t, h > 0.03));
  },
});
