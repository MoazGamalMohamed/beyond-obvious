// FS-V «لو النافورة طلعت أعلى الضعف كل يوم؟» — the park fountain's jet doubles in height every day.
// Physics: a jet reaching height H leaves the nozzle at v = sqrt(2 g H) (ignoring air drag) and each drop flies for
// 2v/g seconds; drawn here with real ballistic paths. Facts: the tallest fountain is King Fahd's Fountain in Jeddah,
// ~312 m (Guinness World Records); a 10-storey building is ~30 m; trees here ~6-7 m; the city's tallest tower 168 m.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

const FX = -20, FZ = 40, G = 9.81, NP = 9000;
const H = d => 0.5 * Math.pow(2, d);
let drops, pS = [], basin, pool, mist, bow, core;
export default makeEpisode({
  title: 'لو النافورة طلعت أعلى الضعف كل يوم؟',
  hook: 'ده شكل الجنينة بعد ١٠ أيام!',
  end: 10, hookShot: 'FT_FAR', sound: 'water', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    FT_CLOSE: { p: [-15.5, 1.7, 45.5], p2: [-16, 1.7, 45], look: [-20, 0.9, 40], fov: 52 },
    FT_PARK: { p: [-6, 2.5, 60], p2: [-8, 2.5, 57], look: [-20, 3.5, 40], fov: 55 },
    FT_UP: { p: [-2, 2, 66], p2: [-4, 2, 64], look: [-20, 14, 40], fov: 66 },
    FT_UP2: { p: [-2, 2, 66], p2: [-4, 2, 64], look: [-20, 60, 40], fov: 70 },
    FT_MID: { p: [-230, 30, 75], p2: [-205, 30, 70], look: [-20, 60, 40], fov: 55 },
    FT_FAR: { p: [-560, 110, 190], p2: [-520, 108, 175], look: [-20, 200, 40], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'FT_CLOSE', 0, 0, 'النهارده: نافورة صغيرة في الجنينة', 'المية بتطلع لفوق… والجاذبية بترجّعها'],
    [8.0, 11.5, 'FT_PARK', 0, 4, 'كل يوم بتطلع أعلى الضعف…', ''],
    [11.5, 15.0, 'FT_UP', 4, 6, 'أعلى من الشجر!', ''],
    [15.0, 18.5, 'FT_MID', 6, 8, 'أعلى من عمارة ١٠ أدوار!', 'عشان تطلع أعلى… لازم المية تخرج أسرع'],
    [18.5, 22.0, 'FT_MID', 8, 9, 'أعلى من أغلب العماير!', ''],
    [22.0, 26.0, 'FT_FAR', 9, 10, 'أعلى من أطول برج في المدينة!', ''],
    [26.0, 30.0, 'FT_UP2', 10, 10, 'أعلى من أطول نافورة في العالم!', 'نافورة الملك فهد في جدة: حوالي ٣١٢ م'],
    [30.0, 38.0, 'FT_FAR', 10, 10, 'وكل ده بدأ بنص متر.', ''],
  ],
  num: d => H(d) < 1 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.round(H(d))) + ' م',
  lbl: 'ارتفاع النافورة',
  stats: d => {
    const v = Math.sqrt(2 * G * H(d)) * 3.6;
    const s = ['سرعة المية: ' + AR(Math.round(v)) + ' كم/س'];
    if (d >= 6) s.push('رذاذ على الجنينة كلها');
    if (d >= 7) s.push('قوس قزح كل يوم');
    return s;
  },
  ask: 'لو وقفت تحتها… تفتكر هتتبل قد إيه؟',
  state: d => ({ people: 1 }),
  init(C) {
    const { THREE } = C, R = C.rng(101);
    basin = new THREE.Mesh(new THREE.TorusGeometry(2.2, 0.28, 8, 40), new THREE.MeshStandardMaterial({ color: 0xd9d2c3, roughness: 0.8 }));
    basin.rotation.x = Math.PI / 2; basin.position.set(FX, 0.3, FZ); basin.castShadow = true; C.scene.add(basin);
    pool = new THREE.Mesh(new THREE.CircleGeometry(2.2, 40), new THREE.MeshStandardMaterial({ color: 0x3fa9d6, roughness: 0.15, metalness: 0.1 }));
    pool.rotation.x = -Math.PI / 2; pool.position.set(FX, 0.32, FZ); C.scene.add(pool);
    const nz = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.2, 0.5, 10), new THREE.MeshStandardMaterial({ color: 0x9aa3ad, metalness: 0.6, roughness: 0.3 }));
    nz.position.set(FX, 0.45, FZ); C.scene.add(nz);
    // clear the lines of sight from the park cameras to the fountain (trees elsewhere stay for scale)
    const cams = [[-15.5, 45.5], [-6, 60], [-8, 57], [-2, 66], [-4, 64]];
    for (const t of C.trees) { const x = t.g.position.x, z = t.g.position.z;
      if (Math.hypot(x - FX, z - FZ) < 5) { t.g.position.y = -80; continue; }
      for (const [cx, cz] of cams) { const dx = FX - cx, dz = FZ - cz, L2 = dx * dx + dz * dz, u = ((x - cx) * dx + (z - cz) * dz) / L2;
        if (u > 0 && u < 1.1 && Math.hypot(cx + u * dx - x, cz + u * dz - z) < 5) { t.g.position.y = -80; break; } } }
    const dot = canvasTex(C, 64, g => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
      gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.4, 'rgba(225,245,255,0.7)'); gr.addColorStop(1, 'rgba(200,235,255,0)');
      g.fillStyle = gr; g.fillRect(0, 0, 64, 64); });
    const gg = new THREE.BufferGeometry(); gg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NP * 3), 3));
    drops = new THREE.Points(gg, new THREE.PointsMaterial({ map: dot, size: 0.12, transparent: true, depthWrite: false, color: 0xe8f7ff }));
    drops.frustumCulled = false; C.scene.add(drops);
    for (let i = 0; i < NP; i++) pS.push([R(), R(), R(), R()]);
    core = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 1, 1, 16, 1, true), new THREE.MeshStandardMaterial({ color: 0xeaf8ff, transparent: true, opacity: 0.75, roughness: 0.2, emissive: 0x6f8fa8, depthWrite: false }));
    C.scene.add(core);
    mist = new THREE.Sprite(new THREE.SpriteMaterial({ map: dot, color: 0xf2fbff, transparent: true, depthWrite: false, opacity: 0 })); C.scene.add(mist);
    // a rainbow in the spray: concentric coloured bands (seen with the Sun behind the viewer)
    const rb = canvasTex(C, 512, (g, n) => { g.clearRect(0, 0, n, n);
      const cols = ['#ff3b30', '#ff9500', '#ffcc00', '#34c759', '#32ade6', '#5856d6', '#af52de'];
      cols.forEach((c, i) => { g.strokeStyle = c; g.globalAlpha = 0.55; g.lineWidth = n * 0.018; g.beginPath(); g.arc(n / 2, n / 2, n * (0.46 - i * 0.018), Math.PI, 2 * Math.PI); g.stroke(); }); });
    bow = new THREE.Sprite(new THREE.SpriteMaterial({ map: rb, transparent: true, depthWrite: false, opacity: 0, fog: false })); C.scene.add(bow);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, h = H(d), v0 = Math.sqrt(2 * G * h), T = 2 * v0 / G;
    const P = drops.geometry.attributes.position.array, spread = 0.035 + 0.02 * Math.min(1, d / 8);
    for (let i = 0; i < NP; i++) {
      const r = pS[i], tau = ((t + r[0] * T) % T + T) % T;
      const vy = v0 * (0.92 + 0.08 * r[1]), a = r[2] * 6.283, vh = v0 * spread * (0.3 + r[3]);
      const y = 0.6 + vy * tau - G * tau * tau / 2;
      P[i * 3] = FX + Math.cos(a) * vh * tau; P[i * 3 + 1] = Math.max(0.33, y); P[i * 3 + 2] = FZ + Math.sin(a) * vh * tau;
    }
    drops.geometry.attributes.position.needsUpdate = true;
    drops.material.size = 0.1 + 0.03 * h;
    const rw = 0.06 + 0.004 * h; core.scale.set(rw, h * 0.97, rw); core.position.set(FX, 0.6 + h * 0.97 / 2, FZ);
    const m = Math.min(1, Math.max(0, (d - 5) / 3));
    mist.position.set(FX, h * 0.75, FZ); mist.scale.set(h * 0.6, h * 0.9, 1); mist.material.opacity = 0.45 * m;
    const b = Math.min(1, Math.max(0, (d - 6.5) / 1));
    const cam = C.camera.position, dir = new THREE.Vector3(FX - cam.x, 0, FZ - cam.z).normalize();
    bow.position.set(FX - dir.x * h * 0.1, h * 0.12, FZ - dir.z * h * 0.1); bow.scale.set(h * 0.9, h * 0.9, 1); bow.material.opacity = 0.8 * b;
  },
});
