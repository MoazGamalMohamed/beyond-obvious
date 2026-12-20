// FS-V «لو السما مطرت فراولة؟» — strawberries rain on the city; the layer rises 20 cm a day.
// Facts: a strawberry carries ~200 "seeds" on the outside (each one is actually a tiny fruit, an achene); botanically
// a strawberry is not a true berry, while a banana is (Live Science; NC State University).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops = [], tops = [];
const H = d => 0.2 * d;
const FLAV = [[0xffffff, 0], [0xfff0f0, 0], [0xffe4e4, 0]];
export default makeEpisode({
  title: 'لو السما مطرت فراولة؟',
  hook: 'ده شكل المدينة بعد ١٠٠ يوم!',
  end: 100, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'الفراولة عليها حوالي ٢٠٠ بذرة من برة'],
    [8.0, 11.5, 'STREET', 0, 1.5, 'السما بتمطر فراولة!', 'وعلميًا الفراولة مش توت… بس الموز توت!'],
    [11.5, 15.0, 'ROAD', 1.5, 7, 'العربيات بتغرق في الفراولة.', 'العربية طولها ١.٥ م'],
    [15.0, 18.5, 'FACADE', 7, 20, 'الفراولة وصلت الدور التاني.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 45, 'المدينة بقت طبق فراولة!', ''],
    [22.0, 26.0, 'AER_MID', 45, 75, 'بحر أحمر عمقه ٣ أدوار.', ''],
    [26.0, 30.0, 'AER_MID', 75, 100, 'بس أطول العمارات باينة.', ''],
    [30.0, 38.0, 'AER_LOW', 100, 100, 'محتاجين كريمة كتير!', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الفراولة',
  stats: d => { const s = [d < 1 ? 'الناس بتلم فراولة' : 'الناس طلعت فوق']; if (d >= 2) s.push('الطرق مقفولة'); if (d >= 20) s.push('كل حاجة ريحتها فراولة'); return s; },
  ask: 'فراولة بالشوكولاتة ولا بالكريمة؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, CONE = 0xd99a4e, CD = 0xa86b2d;
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, emissive: 0x221510, emissiveIntensity: 0.35, flatShading: true });
    // strawberry ~3 cm (drawn x2.6 like the other rains): heart-shaped red body, yellow seeds, green leaves on top
    const body = new THREE.SphereGeometry(0.03, 16, 12), bp = body.attributes.position;
    for (let i = 0; i < bp.count; i++) { const y = bp.getY(i), k = y < 0 ? 1 + y / 0.03 * 0.55 : 1; bp.setX(i, bp.getX(i) * k); bp.setZ(i, bp.getZ(i) * k); bp.setY(i, y * 1.15); }
    body.computeVertexNormals();
    const seeds = []; const Rs = C.rng(77);
    for (let i = 0; i < 26; i++) { const a = Rs() * 6.28, y = -0.028 + Rs() * 0.05, k = y < 0 ? 1 + y / 0.0345 * 0.55 : 1, r = 0.0305 * k * Math.sqrt(Math.max(0, 1 - (y / 0.0345) ** 2));
      seeds.push([new THREE.SphereGeometry(0.0026, 4, 3), 0xffe066, { p: [Math.cos(a) * r, y, Math.sin(a) * r] }]); }
    const bearGeo = merged(C, [
      [body, 0xe8182c, { p: [0, 0.03, 0] }],
      ...seeds.map(([g, c, o]) => [g, c, { p: [o.p[0], o.p[1] + 0.03, o.p[2]] }]),
      ...[0, 1, 2, 3, 4].map(k => [new THREE.ConeGeometry(0.012, 0.03, 4), 0x2e9e3a, { p: [Math.cos(k * 1.26) * 0.012, 0.066, Math.sin(k * 1.26) * 0.012], r: [Math.sin(k * 1.26) * 1.3, 0, -Math.cos(k * 1.26) * 1.3] }]),
      [new THREE.CylinderGeometry(0.003, 0.003, 0.014, 5), 0x3c7a2a, { p: [0, 0.075, 0] }],
    ]);
    FLAV.forEach(([c], i) => {
      const m = new THREE.MeshPhysicalMaterial({ color: c, vertexColors: true, roughness: 0.35, emissive: 0x330000, emissiveIntensity: 0.3, clearcoat: 0.9 });
      drops.push(rain(C, { N: 340, box: 40, height: 40, speed: 8, size: 2.6, geo: bearGeo, mat: m, seed: 40 + i }));
      tops.push(loose(C, { N: 760, geo: bearGeo, mat: m, seed: 60 + i, size: 2.4, bob: 0.005, spin: 0.15 }));
    });
    pile = fill(C, { color: 0xffffff, rough: 0.55, amp: 0.12, wl: 0.5, speed: 0.2,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#8a0f1c'; g.fillRect(0, 0, n, n); const R = C.rng(12);
        for (let i = 0; i < 150; i++) { const x = R() * n, y = R() * n, r = 10 + R() * 8, a = R() * 6.3;
          g.save(); g.translate(x, y); g.rotate(a);
          g.fillStyle = 'rgba(0,0,0,0.18)'; g.beginPath(); g.ellipse(2, 3, r * 0.8, r, 0, 0, 6.3); g.fill();
          g.fillStyle = i % 3 ? '#e8182c' : '#d0102a'; g.beginPath(); g.ellipse(0, 0, r * 0.8, r, 0, 0, 6.3); g.fill();
          g.fillStyle = '#ffe066'; for (let k = 0; k < 7; k++) { g.fillRect((R() - 0.5) * r, (R() - 0.5) * r * 1.4, 1.6, 2.2); }
          g.fillStyle = '#2e9e3a'; g.beginPath(); g.ellipse(0, -r * 0.9, r * 0.6, r * 0.25, 0, 0, 6.3); g.fill(); g.restore(); }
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
