// FS-V «لو الأرض تحت مدينتك بقت زي الجيلي؟» — every day the shaking turns the wet sand under the city a bit more to
// liquid (soil liquefaction), and one apartment block leans 4 degrees more, as one piece.
// Physics: loose sand full of water is held up by grain-to-grain contacts; shaking squeezes the water, its pressure
// rises, the grains float apart and the ground flows like a thick liquid. Heavy things sink and tip over, light hollow
// things (manholes, buried tanks) float UP, and sandy water spurts out as "sand boils".
// Facts: 1964 Niigata earthquake (M7.5): the Kawagishi-cho apartment blocks tipped over almost whole, one by about
// 80 degrees (U. Washington liquefaction pages; Wikipedia "1964 Niigata earthquake"; Seed & Idriss 1967). Manholes
// floated up out of the streets in the 2004 Chuetsu (Niigata) earthquake (JSCE/PWRI reports). The Leaning Tower of
// Pisa leans about 4 degrees (after the 1990-2001 works). Here the lean is 4 degrees per day (what-if).
import { makeEpisode, AR, clamp, seg } from './story.js';
import { SHOTS } from './shots.js';

const TH = d => Math.min(80, 4 * d);                         // lean, degrees
let hero, piv, holes = [], boils = [], wet = [];
export default makeEpisode({
  title: 'لو الأرض تحت مدينتك بقت زي الجيلي؟',
  hook: 'دي عمارتك بعد ٢٠ يوم!',
  end: 20, hookShot: 'SIDE', sound: 'rumble', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    FRONT: { p: [-38, 1.7, 7], p2: [-32, 1.8, 6.5], look: [0, 9, -16], fov: 58, wob: 0.04 },
    SIDE: { p: [58, 3, 3.5], p2: [52, 3.2, 3.5], look: [0, 9, -7], fov: 58, wob: 0.04 },
    LOWR: { p: [-24, 1.4, 0.5], p2: [-20, 1.4, 0.5], look: [10, -0.4, 0], fov: 50, wob: 0.05 },
    PARKB: { p: [-14, 8, 44], p2: [-10, 7.6, 42], look: [-8, 3, 8], fov: 55, wob: 0.03 },
    HIGH: { p: [50, 42, 55], p2: [42, 40, 50], look: [0, 4, -6], fov: 55, wob: 0.02 },
  }),
  stages: [
    [4.3, 8.0, 'FRONT', 0, 0, 'النهارده: العمارة واقفة… والأرض ثابتة.', 'تحت المدينة رمل مليان مية'],
    [8.0, 11.5, 'SIDE', 1, 2, 'مالت قد برج بيزا!', 'برج بيزا مايل حوالي ٤ درجات'],
    [11.5, 15.0, 'LOWR', 2, 5, 'مع كل هزة الرمل بيبقى زي الجيلي…', 'ده اسمه تميع التربة'],
    [15.0, 18.5, 'LOWR', 5, 8, 'غطيان المجاري طلعت لفوق!', 'حصل فعلا في زلزال نيجاتا ٢٠٠٤'],
    [18.5, 22.0, 'PARKB', 8, 12, 'نافورات رمل طالعة من الأرض!', 'المية بتزق الرمل لفوق'],
    [22.0, 26.0, 'SIDE', 12, 16, 'مالت أكتر من ٤٥ درجة… ومتكسرتش!', ''],
    [26.0, 30.0, 'HIGH', 16, 20, 'زي عماير نيجاتا في زلزال ١٩٦٤!', 'عمارة هناك مالت حوالي ٨٠ درجة'],
    [30.0, 38.0, 'SIDE', 20, 20, 'نامت على جنبها… حتة واحدة!', ''],
  ],
  num: d => AR(Math.round(TH(d))) + '°',
  lbl: 'ميل العمارة',
  stats: d => { const s = ['الأرض بتهتز كل يوم']; if (d >= 1) s.push('مايلة قد برج بيزا'); if (d >= 5) s.push('غطيان المجاري طلعت'); if (d >= 8) s.push('نافورات رمل'); return s; },
  ask: 'تفتكر بيتك مبني على رمل ولا صخر؟',
  askSub: 'اكتبها في الكومنت… وتابع عشان «لو» الجاية',
  state: d => ({ people: 0.7, walkSpeed: 0.3 }),
  init(C) {
    const { THREE } = C;
    // the hero: the front-row block nearest x = 0 that is 12-26 m tall
    const cand = C.buildings.filter(b => b.z > -32 && b.z < -10 && b.h > 12 && b.h < 26).sort((a, b) => Math.abs(a.x) - Math.abs(b.x));
    hero = cand[0];
    piv = new THREE.Group(); piv.position.set(hero.x, 0, hero.z + hero.d / 2); C.scene.add(piv);
    C.scene.remove(hero.m); hero.m.position.set(0, hero.h / 2, -hero.d / 2); piv.add(hero.m);
    // manholes: iron lids on shafts that float up out of the road
    const lid = new THREE.MeshStandardMaterial({ color: 0x3b3f46, roughness: 0.6, metalness: 0.4 }), shaft = new THREE.MeshStandardMaterial({ color: 0x8d8a83, roughness: 0.95 });
    for (const [x, z] of [[-12, 1.6], [-6, -2.0], [2, 2.2], [9, -1.6], [18, 1.8]]) {
      const g = new THREE.Group(), s = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.62, 2, 20), shaft), l = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 0.12, 24), lid);
      s.position.y = -1; l.position.y = 0.06; g.add(s, l); g.position.set(x, 0, z); g.rotation.z = 0.05 * (x % 3); C.scene.add(g); holes.push(g);
    }
    // sand boils: low sand cones with a ring of muddy water, in the park and on the sidewalk
    const sand = new THREE.MeshStandardMaterial({ color: 0xd9b77a, roughness: 1 }), mud = new THREE.MeshStandardMaterial({ color: 0x6e6a5c, roughness: 0.15, metalness: 0.1, transparent: true, opacity: 0.85 });
    const R = C.rng(41);
    for (let i = 0; i < 40; i++) {
      const x = -28 + R() * 40, z = i < 6 ? 10 + R() * 1.4 : 16 + R() * 18, r = 1.1 + R() * 1.4;
      const g = new THREE.Group(), cone = new THREE.Mesh(new THREE.ConeGeometry(r, r * 0.8, 18), sand), pool = new THREE.Mesh(new THREE.CircleGeometry(r * 2.2, 24), mud);
      cone.position.y = r * 0.4; pool.rotation.x = -Math.PI / 2; pool.position.y = 0.32 + (i < 6 ? 0.16 : 0.02);
      g.add(pool, cone); g.position.set(x, -0.3, z); g.userData = { t0: 6 + R() * 2 }; C.scene.add(g); boils.push(g);
    }
    for (const tr of C.trees) if (tr.g.position.z > 14 && tr.g.position.z < 46 && Math.abs(tr.g.position.x + 10) < 22) tr.g.visible = false;
    // the wet, darker ground: road, sidewalks and park slowly shine with water
    C.scene.traverse(o => { if (o.isMesh && o.geometry.type === 'PlaneGeometry' && (o.geometry.parameters.width === 1400)) { o.material = o.material.clone(); wet.push([o.material, o.material.color.clone()]); } });
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t;
    const th = TH(d) * Math.PI / 180, sink = 2.2 * clamp(d / 16);
    piv.rotation.x = th; piv.position.y = -sink;
    // manholes rise 0 → 1 m between day 2 and day 5, then stay up
    holes.forEach((g, i) => { g.position.y = 1.3 * clamp((d - 2 - 0.3 * i / 5) / 3) * (1 - 0.1 * (i % 2)); });
    // sand boils grow from their day; they bubble
    for (const g of boils) { const k = clamp((d - g.userData.t0) / 2); g.visible = k > 0.01; g.scale.setScalar(Math.max(0.01, k) * (1 + 0.04 * Math.sin(t * 6 + g.position.x))); }
    const w = clamp(d / 10);
    for (const [m, c0] of wet) { m.color.copy(c0).multiplyScalar(1 - 0.3 * w); m.roughness = 1 - 0.7 * w; }
    // cars sink into the soft road; none under the falling block
    const cp = C.camera.position;
    for (const c of C.cars) {
      if (Math.abs(c.position.x - hero.x) < hero.w / 2 + 4 || Math.hypot(c.position.x - cp.x, c.position.z - cp.z) < 18) { c.visible = false; continue; }
      c.position.y = -0.6 * clamp((d - 3) / 8); c.rotation.z = 0.06 * clamp((d - 3) / 8) * Math.sin(c.position.x);
    }
    for (const p of C.people) if (Math.abs(p.g.position.x - hero.x) < hero.w / 2 + 6 || Math.hypot(p.g.position.x - cp.x, p.g.position.z - cp.z) < 8) p.g.visible = false;
  },
});
