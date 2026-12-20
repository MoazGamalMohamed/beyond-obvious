// FS-V «لو الهرم الأكبر طلع في نص مدينتك؟» — the Great Pyramid rises 7 m a day in the middle of the city.
// Facts (Britannica; Supreme Council of Antiquities): ~2.3 million blocks averaging ~2.5 t; base ~230 m a side;
// originally ~146.6 m tall; it was cased in polished white limestone; built over roughly 20 years; it stayed the
// tallest human-made structure for about 3,800 years. Comparisons: football pitch ~105 m; floor ~3 m; Statue of
// Liberty with pedestal ~93 m.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

const HT = 146.6, BASE = 230, NC = 40, PX = 0, PZ = 40;
const Hd = d => Math.min(HT, 7 * d);
const BLOCKS = d => 2.3e6 * (1 - Math.pow(1 - Hd(d) / HT, 3));
let courses = [], casing;
export default makeEpisode({
  title: 'لو الهرم الأكبر طلع في نص مدينتك؟',
  hook: 'ده شكل مدينتك بعد ٢١ يوم!',
  end: 21, hookShot: 'PY0', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    PY0: { p: [-300, 150, -300], p2: [-275, 140, -275], look: [0, 45, 30], fov: 48 },
    PY1: { p: [-228, 2.5, 2], p2: [-205, 2.5, 2], look: [0, 30, 40], fov: 60 },
    PY2: { p: [320, 110, -240], p2: [290, 100, -215], look: [0, 50, 40], fov: 48 },
    PY3: { p: [228, 2.5, -2], p2: [205, 2.5, -2], look: [0, 45, 40], fov: 62 },
  }),
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: جنينة عادية', 'الهرم الأكبر فيه حوالي ٢.٣ مليون حجر'],
    [8.0, 11.5, 'PY2', 0, 3, 'الهرم بيطلع ٧ متر كل يوم!', 'قاعدته ٢٣٠ م… أعرض من ملعبين كورة'],
    [11.5, 15.0, 'PY1', 3, 7, 'بلع الشارع والعمارات!', 'الحجر الواحد في المتوسط حوالي ٢.٥ طن'],
    [15.0, 18.5, 'PY3', 7, 11, 'أعلى من عمارة ١٥ دور!', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'PY0', 11, 15, 'أعلى من كل العمارات اللي حواليه!', 'العمارة العادية هنا ١٠ لـ ٤٠ م'],
    [22.0, 26.0, 'PY1', 15, 19, 'أعلى من تمثال الحرية!', 'التمثال بالقاعدة حوالي ٩٣ م'],
    [26.0, 30.0, 'PY2', 19, 21, 'ولبس الكسوة البيضا!', 'زمان الهرم كان متغطي بحجر جيري أبيض ناعم'],
    [30.0, 38.0, 'PY0', 21, 21, 'اتبنى في حوالي ٢٠ سنة… هنا في ٣ أسابيع.', 'فضل أعلى مبنى في العالم حوالي ٣٨٠٠ سنة'],
  ],
  num: d => AR(Math.round(Hd(d))) + ' م',
  lbl: 'ارتفاع الهرم',
  stats: d => ['عدد الأحجار: ' + bigWords(Math.round(BLOCKS(d) / 1000) * 1000), d > 0 ? 'الشارع اتقفل' : 'الشارع مفتوح'],
  ask: 'زرت الأهرامات قبل كده؟',
  state: d => ({ people: d < 3 ? 1 : 0.3 }),
  init(C) {
    const { THREE } = C;
    const tex = canvasTex(C, 256, (g, n) => { g.fillStyle = '#d8b77a'; g.fillRect(0, 0, n, n); const R = C.rng(2);
      for (let r = 0; r < 8; r++) { let x = (r % 2) * 16; while (x < n) { const w = 24 + R() * 14;
        g.fillStyle = `hsl(${36 + R() * 6},${40 + R() * 12}%,${58 + R() * 10}%)`; g.fillRect(x + 1, r * 32 + 1, w - 2, 30); x += w; } } });
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.colorSpace = THREE.SRGBColorSpace;
    const ch = HT / NC;
    for (let i = 0; i < NC; i++) {
      const w = BASE * (1 - (i + 0.5) / NC), t = tex.clone(); t.needsUpdate = true; t.repeat.set(w / 8, ch / 8 * 2);
      const m = new THREE.Mesh(new THREE.BoxGeometry(w, ch, w), new THREE.MeshStandardMaterial({ map: t, roughness: 0.95 }));
      m.position.set(PX, ch * (i + 0.5), PZ); m.castShadow = m.receiveShadow = true; C.scene.add(m); courses.push(m);
    }
    const cg = new THREE.ConeGeometry(BASE / Math.SQRT2, HT, 4, 1); cg.rotateY(Math.PI / 4);
    casing = new THREE.Mesh(cg, new THREE.MeshStandardMaterial({ color: 0xf3ead6, roughness: 0.35, transparent: true, opacity: 0 }));
    casing.position.set(PX, HT / 2, PZ); casing.castShadow = true; C.scene.add(casing);
  },
  update(C, st) {
    const h = Hd(st.d), ch = HT / NC, gone = st.d > 0.02, c = Math.max(0, Math.min(1, (st.d - 19.3) / 1.2));
    const inside = (x, z, r = 0) => Math.abs(x - PX) < BASE / 2 + r && Math.abs(z - PZ) < BASE / 2 + r;
    C.buildings.forEach(b => { const o = gone && inside(b.x, b.z, Math.max(b.w, b.d) / 2); b.m.visible = !o; });
    C.vines.forEach(v => { if (gone && inside(v.m.position.x, v.m.position.z)) v.m.visible = false; });
    C.trees.forEach(t => { if (gone && inside(t.g.position.x, t.g.position.z, 3)) t.g.visible = false; });
    C.cars.forEach(g => { g.visible = !(gone && inside(g.position.x, g.position.z, 3)); });
    C.people.forEach(q => { if (gone && inside(q.g.position.x, q.g.position.z, 2)) q.g.visible = false; });
    courses.forEach((m, i) => {
      const k = Math.max(0, Math.min(1, (h - i * ch) / ch));
      m.visible = k > 0 && c < 1; m.scale.y = Math.max(0.001, k); m.position.y = ch * i + ch * k / 2;
    });
    casing.visible = c > 0; casing.material.opacity = c; casing.material.transparent = c < 1;
  },
});
