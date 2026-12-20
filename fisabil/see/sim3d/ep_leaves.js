// FS-V «لو ورق الشجر فضل يقع ومحدش كنسه؟» — autumn leaves pile up 30 cm higher every day.
// Facts: a big mature oak can carry around 200,000 leaves (Woodland Trust); leaves turn yellow/red in autumn because
// the green chlorophyll breaks down and reveals the other pigments (carotenoids) underneath.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, canvasTex, loose, flakeColors } from './mech.js';

let pile, top;
const H = d => 0.3 * d;
const COLS = ['#e65100', '#ff8f00', '#fbc02d', '#d84315', '#b71c1c', '#8d6e63', '#f57f17'];
export default makeEpisode({
  title: 'لو ورق الشجر فضل يقع ومحدش كنسه؟',
  hook: 'ده شكل المدينة بعد ٨٠ يوم!',
  end: 80, hookShot: 'AER_LOW', shots: SHOTS, sound: 'wind', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: الخريف بدأ', 'شجرة البلوط الكبيرة عليها حوالي ٢٠٠ ألف ورقة'],
    [8.0, 11.5, 'STREET', 0, 1.5, 'الورق بيقع… ومحدش بيكنس.', 'الورق بيصفر لما الأخضر اللي فيه يتكسر'],
    [11.5, 15.0, 'ROAD', 1.5, 5, 'العربيات غطست في الورق.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 5, 12, 'الدور الأرضي اختفى.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 12, 30, 'المدينة بقت سجادة دهبي.', ''],
    [22.0, 26.0, 'AER_MID', 30, 60, 'كوم ورق عالي ٦ أدوار!', ''],
    [26.0, 30.0, 'AER_MID', 60, 80, 'بس أطول العمارات باينة.', ''],
    [30.0, 38.0, 'AER_LOW', 80, 80, 'مين هيكنس ده كله؟', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الورق في الشارع',
  stats: d => { const s = [d < 2 ? 'الناس بتلعب في الورق' : 'الناس طلعت فوق']; if (d >= 5) s.push('الطرق مقفولة'); if (d >= 30) s.push('الشجر نفسه اختفى'); return s; },
  ask: 'كنت هتنط في الورق من أنهي دور؟',
  state: d => ({ people: d < 2 ? 1 : 0, fall: 0.9, fallSpeed: 0.9, flutter: 2.5, flutterHz: 1.2, flakeSize: 0.6 }),
  init(C) {
    const { THREE } = C;
    flakeColors(C, [[0.9, 0.32, 0], [1, 0.56, 0], [0.98, 0.75, 0.18], [0.85, 0.26, 0.08], [0.72, 0.11, 0.11]]);
    pile = fill(C, { color: 0xffffff, rough: 0.9, amp: 0.15, wl: 0.12, speed: 0,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#a0521e'; g.fillRect(0, 0, n, n); const R = C.rng(7);
        for (let i = 0; i < 650; i++) { const x = R() * n, y = R() * n, a = R() * 6.3; g.fillStyle = COLS[i % COLS.length];
          g.save(); g.translate(x, y); g.rotate(a); g.beginPath(); g.ellipse(0, 0, 9, 4.5, 0, 0, 6.3); g.fill();
          g.strokeStyle = 'rgba(80,30,0,0.5)'; g.lineWidth = 1; g.beginPath(); g.moveTo(-9, 0); g.lineTo(9, 0); g.stroke(); g.restore(); } }), rep: 380 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
    const leaf = new THREE.PlaneGeometry(0.12, 0.07); leaf.rotateX(-Math.PI / 2);
    top = loose(C, { N: 2200, geo: leaf, size: 1, bob: 0.02, spin: 0.4,
      mat: new THREE.MeshStandardMaterial({ color: 0xffffff, side: THREE.DoubleSide, roughness: 0.8 }) });
    const c = new THREE.Color(); for (let i = 0; i < 2200; i++) top.im.setColorAt(i, c.set(COLS[i % COLS.length]));
  },
  update(C, st) { const h = H(st.d); pile.set(h > 0.03 ? h + 0.1 : 0, st.t); top.set(h + 0.02, st.t, h > 0.03); },
});
