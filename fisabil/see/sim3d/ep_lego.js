// FS-V «لو السما مطرت ليجو؟» — LEGO bricks rain on the city; the layer rises 20 cm a day.
// Facts: six 2x4 LEGO bricks can be combined in 915,103,765 ways (LEGO / Søren Eilers, 2005); a single 2x2 brick can
// carry the weight of ~375,000 bricks stacked on it, a tower ~3.5 km tall (Open University test for BBC, 2012).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops = [], tops = [];
const H = d => 0.2 * d;
const FLAV = [[0xe3000b, 0], [0xffcd03, 0], [0x00a650, 0], [0x006cb7, 0], [0xffffff, 0], [0xff7f00, 0]];
export default makeEpisode({
  title: 'لو السما مطرت ليجو؟',
  hook: 'ده شكل المدينة بعد ١٠٠ يوم!',
  end: 100, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', '٦ قطع ليجو بس تتركب بـ ٩١٥ مليون طريقة!'],
    [8.0, 11.5, 'STREET', 0, 1.5, 'السما بتمطر ليجو!', 'قطعة واحدة تشيل وزن برج ليجو طوله ٣.٥ كم'],
    [11.5, 15.0, 'ROAD', 1.5, 7, 'العربيات بتغرق في الليجو.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 7, 20, 'الليجو وصل الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت علبة ليجو!', ''],
    [22.0, 26.0, 'AER_MID', 45, 75, 'بحر بكل الألوان.', ''],
    [26.0, 30.0, 'AER_MID', 75, 100, 'بس أطول العمارات باينة.', ''],
    [30.0, 38.0, 'AER_LOW', 100, 100, 'إوعى تمشي حافي!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الليجو',
  stats: d => { const s = [d < 1 ? 'الأطفال بتلم' : 'الأطفال بيبنوا']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 20) s.push('أكبر علبة ليجو في التاريخ'); return s; },
  ask: 'هتبني إيه الأول؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, CONE = 0xd99a4e, CD = 0xa86b2d;
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, emissive: 0x221510, emissiveIntensity: 0.35, flatShading: true });
    // a 2x4 brick (exaggerated x3 so it reads on screen, like the other rains)
    const bearGeo = merged(C, [
      [new THREE.BoxGeometry(0.096, 0.035, 0.048), 0xffffff, { p: [0, 0.0175, 0] }],
      ...[-0.036, -0.012, 0.012, 0.036].flatMap(x => [-0.012, 0.012].map(z => [new THREE.CylinderGeometry(0.0072, 0.0072, 0.0068, 12), 0xffffff, { p: [x, 0.0384, z] }])),
    ]);
    FLAV.forEach(([c], i) => {
      const m = new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.25, emissive: c, emissiveIntensity: 0.18, clearcoat: 0.8 });
      drops.push(rain(C, { N: 170, box: 40, height: 40, speed: 8, size: 2.6, geo: bearGeo, mat: m, seed: 40 + i }));
      tops.push(loose(C, { N: 380, geo: bearGeo, mat: m, seed: 60 + i, size: 2.4, bob: 0.005, spin: 0.15 }));
    });
    pile = fill(C, { color: 0xffffff, rough: 0.55, amp: 0.12, wl: 0.5, speed: 0.2,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#333'; g.fillRect(0, 0, n, n); const R = C.rng(12);
        const cols = ['#e3000b', '#ffcd03', '#00a650', '#006cb7', '#ffffff', '#ff7f00'];
        for (let i = 0; i < 140; i++) { const x = R() * n, y = R() * n, a = R() * 3.14, c = cols[i % 6], w = 30, hh = 15;
          g.save(); g.translate(x, y); g.rotate(a);
          g.fillStyle = 'rgba(0,0,0,0.25)'; g.fillRect(-w / 2 + 2, -hh / 2 + 3, w, hh);
          g.fillStyle = c; g.fillRect(-w / 2, -hh / 2, w, hh);
          g.fillStyle = 'rgba(255,255,255,0.35)';
          for (const sx of [-11, -4, 4, 11]) for (const sy of [-4, 4]) { g.beginPath(); g.arc(sx, sy, 2.4, 0, 6.3); g.fill(); }
          g.restore(); }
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
