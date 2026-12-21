// FS-V «لو حبوب اللقاح غطت مدينتك؟» — spring pollen that never washes away: first a yellow film on every car (as pine
// pollen really does each spring), then a 5 cm layer more every day.
// Facts: pine pollen coats cars and streets yellow each spring in pine regions (e.g. the US South, Japan, Korea);
// a single ragweed plant can release up to ~1 billion pollen grains (ACAAI); pollen allergy (hay fever) affects
// roughly 10-30% of adults worldwide (World Allergy Organization). A pollen grain is ~10-100 micrometres.
// Stage checks (layer = 5 cm x d, surface drawn 0.1 m higher than the layer start): d7 35 cm (sidewalk kerb 30 cm), d10 50 cm (cars sinking), d24 1.2 m (only car
// roofs, ~1.5 m, still show), d30 1.5 m.
import { makeEpisode, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { fill, canvasTex } from './mech.js';
import { glowTex } from './aprkit.js';

const CM = d => 5 * d;
let layer, puffs, tint = [], YEL;
export default makeEpisode({
  title: 'لو حبوب اللقاح غطت مدينتك؟',
  hook: 'دي مدينتك… بعد ٣٠ يوم!',
  end: 30, hookShot: 'AER_LOW', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    CAR: { p: [-14, 2.4, 13], p2: [-12, 2.3, 12], look: [-4, 0.8, 4], fov: 52, wob: 0.15 },
    CAR2: { p: [12, 2.6, -15], p2: [10, 2.5, -14], look: [0, 0.8, -3], fov: 52, wob: 0.15 },
  }),
  stages: [
    [4.3, 8.0, 'CAR', 0, 0, 'النهارده: تراب أصفر على العربيات.', 'ده لقاح الصنوبر… بيحصل كل ربيع'],
    [8.0, 11.5, 'PARK', 0, 2, 'كل يوم ٥ سنتي لقاح زيادة.', 'نبتة واحدة ممكن تطلع مليار حبة لقاح'],
    [11.5, 15.0, 'ROAD', 2, 6, 'الشوارع كلها بقت صفرا.', ''],
    [15.0, 18.5, 'STREET', 7, 10, 'الرصيف اختفى.', ''],
    [18.5, 22.0, 'CAR', 10, 16, 'العربيات بتغرق في الأصفر.', 'حبة اللقاح أصغر من حبة الرمل'],
    [22.0, 26.0, 'WIDE', 16, 24, 'الحساسية في كل حتة!', 'ناس كتير عندها حساسية من اللقاح'],
    [26.0, 30.0, 'CAR2', 24, 28, 'مش باين غير سقف العربيات.', ''],
    [30.0, 38.0, 'AER_MID', 28, 30, 'المدينة بقت صحرا صفرا!', ''],
  ],
  num: d => (CM(d) < 1 ? 'طبقة رفيعة' : AR(Math.round(CM(d))) + ' سم'),
  lbl: 'سمك اللقاح',
  ask: 'تطلع من البيت ولا تستخبى؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: d > 12 ? 0.15 : 0.6, walkSpeed: d > 6 ? 0.4 : 1 }),
  init(C) {
    const { THREE } = C, R = C.rng(23); YEL = new THREE.Color(0xf2cf3a);
    layer = fill(C, { color: 0xf0c832, rough: 1, amp: 0.04, wl: 0.3, speed: 0.1,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#f0c832'; g.fillRect(0, 0, n, n); const r = C.rng(4);
        for (let i = 0; i < 2600; i++) { g.fillStyle = ['#ffe27a', '#d9a91c', '#f7d34a', '#c99a12'][i % 4]; g.fillRect(r() * n, r() * n, 2, 2); } }), rep: 300 });
    // the film: every non-textured surface (cars, roofs, road, sidewalks, trees) turns yellow first
    C.scene.traverse(o => { if (!o.isMesh || !o.material) return; for (const m of [].concat(o.material)) { if (m.map || !m.color || tint.find(x => x.m === m)) continue; tint.push({ m, c0: m.color.clone() }); } });
    // pollen puffs drifting off the trees
    const P = []; for (let i = 0; i < 7000; i++) { const tr = C.trees[Math.floor(R() * C.trees.length)].g.position; P.push(tr.x + (R() - 0.5) * 30, 2 + R() * 22, tr.z + (R() - 0.5) * 30); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3));
    puffs = new THREE.Points(g, new THREE.PointsMaterial({ map: glowTex(C, 'rgba(255,220,80,0.9)', 'rgba(255,210,60,0)', 32), size: 1.1, sizeAttenuation: true, transparent: true, depthWrite: false, opacity: 0.8 }));
    C.scene.add(puffs);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, k = clamp(0.65 + d / 4) * 0.75;
    for (const x of tint) x.m.color.copy(x.c0).lerp(YEL, x.m === layer.mesh.material ? 0 : k);
    layer.set(CM(d) / 100 + (d > 0.4 ? 0.1 : -1), st.t);
    puffs.position.set(Math.sin(st.t * 0.3) * 3, Math.sin(st.t * 0.5) * 1.5, st.t * 0.8 % 6);
    C.scene.fog.color.lerp(new THREE.Color(0xf3e3a0), 0.35); C.scene.background = C.scene.fog.color;
  },
});
