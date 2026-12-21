// FS-V «لو السراب رسم مدينة في السما؟» — every day the air layers over the city get more different in temperature,
// and the mirage gets stronger: first fake "water" on the road, then a floating upside-down city in the sky.
// Physics: light bends towards colder, denser air. Hot air next to a hot road bends sky light up into your eye: the
// road looks wet (inferior mirage). Warm air ABOVE cold air bends light down: far objects appear lifted, stretched and
// often upside down above the horizon (superior mirage, Fata Morgana). The name comes from Morgan le Fay (Fata
// Morgana in Italian), first used for the mirages over the Strait of Messina; such mirages are a likely origin of
// "Flying Dutchman" ghost-ship tales. Mirages are real optics and can be photographed (e.g. Young, "An introduction
// to mirages", SDSU). Here the temperature difference between the layers is 5 + 1.5 d degrees (what-if).
import { makeEpisode, AR, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { skyEnv } from './mech.js';

const DT = d => 5 + 1.5 * d;
let ghostI, ghostU, road, env, gm = [], pool, refl = [];
function ghost(C) {
  const g = C.world.clone(true);
  g.traverse(o => { if (o.isMesh && (o.geometry.type === 'PlaneGeometry' || o.geometry.type === 'ShapeGeometry')) { o.visible = false; return; } if (o.isMesh) { const ms = [].concat(o.material).map(m => { const c = m.clone(); c.transparent = true; c.opacity = 0; c.depthWrite = false; c.fog = false; gm.push(c); return c; }); o.material = Array.isArray(o.material) ? ms : ms[0]; o.castShadow = false; } });
  g.visible = false; C.scene.add(g); return g;
}
export default makeEpisode({
  title: 'لو السراب رسم مدينة في السما؟',
  hook: 'دي سما مدينتك… بعد ٢٠ يوم!',
  end: 20, hookShot: 'FAR', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    FAR: { p: [-40, 200, 300], p2: [-30, 200, 290], look: [0, 230, -900], fov: 50 },
    RDF: { p: [-160, 1.5, -3.2], p2: [-156, 1.5, -3.2], look: [100, 12, -1], fov: 18, wob: 0.02 },
    FAR2: { p: [150, 190, 280], p2: [140, 191, 272], look: [0, 235, -900], fov: 46 },
  }),
  stages: [
    [4.3, 8.0, 'RDF', 0, 0, 'النهارده: آخر الشارع شكله مبلول!', 'هوا سخن جنب الأسفلت بيلوي الضوء'],
    [8.0, 11.5, 'RDF', 0, 3, 'زي بركة مية… ومفيش مية خالص.', ''],
    [11.5, 15.0, 'FAR', 6, 9, 'ودلوقتي مدينة مقلوبة في السما!', 'هوا سخن فوق هوا بارد بيرفع الصورة لفوق'],
    [15.0, 18.5, 'FAR', 10, 13, 'العماير بقت أطول… ومتمططة.', ''],
    [18.5, 22.0, 'FAR2', 13, 15, 'ده اسمه فاتا مورجانا.', 'الاسم جاي من حكاية الساحرة مورجانا'],
    [22.0, 26.0, 'FAR', 15, 17, 'الصورة بتترعش… وبتتغير كل دقيقة!', 'حكايات السفينة الشبح يمكن أصلها سراب'],
    [26.0, 30.0, 'FAR2', 17, 19, 'السراب حقيقي… والكاميرا بتصوره!', ''],
    [30.0, 38.0, 'FAR', 19, 20, 'مدينتين… واحدة منهم مش موجودة!', ''],
  ],
  num: d => AR(Math.round(DT(d))) + '°',
  lbl: 'فرق الحرارة بين طبقتين الهوا',
  ask: 'شفت سراب قبل كده؟ فين؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: 0.6 }),
  init(C) {
    env = skyEnv(C, 0xbfe4ff, 0xbfe4ff);
    C.scene.traverse(o => { if (o.isMesh && o.geometry.type === 'PlaneGeometry' && o.geometry.parameters.width === 1400 && o.geometry.parameters.height === 14) road = o; });
    road.material = road.material.clone(); road.material.envMap = env;
    ghostI = ghost(C); ghostU = ghost(C);
    // the fake "water" down the road: sky colour, soft near edge, with upside-down "reflections" of the far cars
    const { THREE } = C, cv = document.createElement('canvas'); cv.width = 512; cv.height = 64; const g = cv.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 512, 0); gr.addColorStop(0, 'rgba(170,215,255,0)'); gr.addColorStop(0.12, 'rgba(110,180,250,1)'); gr.addColorStop(1, 'rgba(170,215,255,1)');
    g.fillStyle = gr; g.fillRect(0, 0, 512, 64); g.fillStyle = 'rgba(235,248,255,0.8)'; for (let i = 0; i < 26; i++) { const u = 70 + i * 17 + 5 * Math.sin(i * 7.3); g.fillRect(u, 0, 2 + (i % 3), 64); } g.globalCompositeOperation = 'destination-in'; const g2 = g.createLinearGradient(0, 0, 0, 64); g2.addColorStop(0, 'rgba(0,0,0,0)'); g2.addColorStop(0.2, 'rgba(0,0,0,1)'); g2.addColorStop(0.8, 'rgba(0,0,0,1)'); g2.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = g2; g.fillRect(0, 0, 512, 64);
    const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace;
    pool = new THREE.Mesh(new THREE.PlaneGeometry(230, 21), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false, fog: false, polygonOffset: true, polygonOffsetFactor: -4 }));
    pool.rotation.x = -Math.PI / 2; pool.position.set(-20, 0.32, 0); pool.renderOrder = 2; C.scene.add(pool);
    for (const c of C.cars) if (c.position.x > 30 && c.position.x < 112 && Math.abs(c.position.z) < 7) {
      const r = c.clone(true); r.scale.y = -c.scale.y; r.position.y = 0.64 - c.position.y;
      r.traverse(o => { if (o.isMesh) { o.material = [].concat(o.material).map(m => { const k = m.clone(); k.transparent = true; k.opacity = 0; k.depthWrite = false; refl.push(k); return k; }); if (o.material.length === 1) o.material = o.material[0]; o.castShadow = false; o.renderOrder = 3; } });
      C.scene.add(r);
    }
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t;
    // road mirage: the far road reflects the sky (strong at grazing angles, i.e. from the street-level shot)
    const wet = clamp(0.5 + d / 4);
    road.material.envMapIntensity = 0.3 * wet;
    pool.material.opacity = (0.9 + 0.1 * clamp(d / 3)) * (0.92 + 0.08 * Math.sin(t * 4)); pool.position.x = -20 + 2 * Math.sin(t * 1.7);
    for (const k of refl) k.opacity = 0.8 * wet * (0.85 + 0.15 * Math.sin(t * 5));
    for (const c of C.cars) if (c.position.x < 30 && c.position.x > -200 && Math.abs(c.position.z) < 7) c.visible = false;
    // sky mirage: an upside-down, stretched copy of the city floating over the real one, plus an upright copy above it
    const m = clamp((d - 5) / 3), k = 1 + 0.07 * Math.max(0, d - 9);
    ghostI.visible = m > 0.01; ghostU.visible = d > 9.5;
    const base = 200, hi = 170 * 1.2 * k;
    ghostI.position.set(0, base + hi, -1000); ghostI.scale.set(1, -k * 1.2, 1);
    ghostU.position.set(0, base + hi + 6, -1000); ghostU.scale.set(1, k * 0.7, 1);
    const shimmer = 0.85 + 0.15 * Math.sin(t * 3.1);
    for (const mt of gm) mt.opacity = 0.42 * m * shimmer;
    const hz = new THREE.Color(0xd9ecff).lerp(new THREE.Color(0xf6e7c8), clamp(d / 12) * 0.6);
    C.scene.fog.color.copy(hz); C.scene.background = hz.clone().lerp(new THREE.Color(0x9fd3ff), 0.45);
  },
});
