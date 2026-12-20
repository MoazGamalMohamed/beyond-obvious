// FS-V «لو الشفق القطبي وصل لمدينتك؟» — a solar storm grows every night and the aurora spreads further south.
// Facts: auroras happen when charged particles from the Sun hit the upper atmosphere; green light comes from oxygen at
// ~100-200 km, red from oxygen higher up, blue/purple from nitrogen (NOAA SWPC / NASA). In the 1859 Carrington storm
// auroras were seen as far south as Panama and telegraph systems failed (NOAA NESDIS).
// Model: the aurora's southern edge moves from 67°N (Arctic Circle) to 9°N (Panama) over 20 nights:
// lat(d) = 67 - 2.9 d. The city stands at ~30°N, so the glow appears low in the north, then overhead, then south.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

let curtains = [], lit = [], stars;
const lat = d => 67 - 2.9 * d;
const zEdge = d => -260 - (lat(d) - 30) * 95;          // scene z of the aurora's southern edge (north = -z)
export default makeEpisode({
  title: 'لو الشفق القطبي وصل لمدينتك؟',
  hook: 'ده شكل السما بعد ٢٠ ليلة!',
  end: 20, hookShot: 'SKY', sound: 'wind', reveal: 22.0,
  day: d => 'الليلة ' + AR(Math.floor(d + 1e-6)),
  shots: Object.assign({}, SHOTS, {
    SKY: { p: [-40, 70, 150], p2: [-30, 72, 140], look: [0, 200, -700], fov: 70 },
    SKY2: { p: [90, 130, 210], p2: [78, 126, 198], look: [0, 260, -800], fov: 66 },
    UPV: { p: [-20, 12, 56], p2: [-16, 12.5, 54], look: [-8, 170, -40], fov: 80 },
  }),
  stages: [
    [4.3, 8.0, 'SKY', 0, 0, 'الليلة: سما عادية', 'الشفق القطبي بيظهر عادة جنب القطب'],
    [8.0, 11.5, 'SKY2', 0, 5, 'العاصفة الشمسية بتكبر كل ليلة…', 'الشفق: جزيئات من الشمس بتخبط في الهوا'],
    [11.5, 15.0, 'SKY', 5, 8, 'وهج أحمر في الشمال!', 'الأحمر من الأكسجين على ارتفاع عالي'],
    [15.0, 18.5, 'SKY2', 8, 13, 'ستاير خضرا بترقص في السما!', 'الأخضر من الأكسجين على ارتفاع ١٠٠ لـ ٢٠٠ كم'],
    [18.5, 22.0, 'SKY', 13, 15, 'الشفق فوق راسنا بالظبط!', ''],
    [22.0, 26.0, 'SKY2', 15, 18, 'والسما كلها بتنور!', 'البنفسجي والأزرق من النيتروجين'],
    [26.0, 30.0, 'SKY2', 18, 20, 'رايح ناحية خط الاستوا!', 'في عاصفة ١٨٥٩ الشفق اتشاف لحد بنما'],
    [30.0, 38.0, 'SKY', 20, 20, 'أقوى عاصفة… زي ١٨٥٩', 'ساعتها خطوط التلغراف اتعطلت'],
  ],
  num: d => AR(Math.round(lat(d))) + '° شمال',
  lbl: 'الشفق باين لحد خط عرض',
  stats: d => {
    const s = [lat(d) > 47 ? 'السما هادية' : 'الناس طالعة تتفرج'];
    if (d >= 8) s.push('الكل بيصور بالموبايل');
    if (d >= 15) s.push('الأقمار الصناعية في خطر');
    return s;
  },
  ask: 'نفسك تشوف الشفق بعينك؟',
  state: d => ({ people: 0.5 }),
  init(C) {
    const { THREE } = C, R = C.rng(7);
    const n = 2000, sp = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const th = R() * 6.283, ph = Math.acos(R() * 0.95), r = 2500;
      sp[i * 3] = r * Math.sin(ph) * Math.cos(th); sp[i * 3 + 1] = r * Math.cos(ph); sp[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(sp, 3));
    stars = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 2, sizeAttenuation: false, fog: false, transparent: true })); C.scene.add(stars);
    const L = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
      for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.4) { g2.fillStyle = R() < 0.7 ? '#ffd27a' : '#fff1c9'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
    L.wrapS = L.wrapT = THREE.RepeatWrapping; L.colorSpace = THREE.SRGBColorSpace;
    for (const b of C.buildings) for (const k of [0, 4]) {
      const m = b.m.material[k], t = L.clone(); t.needsUpdate = true;
      const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
      m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 0.8; m.needsUpdate = true; lit.push(m);
    }
    // curtain texture: vertical rays; colour along height = purple fringe at the bottom, green body, red top
    const tex = canvasTex(C, 512, (g2, s) => {
      const gr = g2.createLinearGradient(0, s, 0, 0);
      gr.addColorStop(0.0, 'rgba(170,60,255,0.0)'); gr.addColorStop(0.03, 'rgba(170,60,255,0.9)'); gr.addColorStop(0.09, 'rgba(20,255,110,1)');
      gr.addColorStop(0.4, 'rgba(10,200,90,0.6)'); gr.addColorStop(0.62, 'rgba(255,30,70,0.45)'); gr.addColorStop(1, 'rgba(255,20,60,0)');
      g2.fillStyle = gr;
      for (let x = 0; x < s; x++) { g2.globalAlpha = 0.3 + 0.7 * Math.pow(Math.abs(Math.sin(x * 0.11) * Math.sin(x * 0.037 + 1)), 0.6); g2.fillRect(x, 0, 1, s); }
    });
    tex.wrapS = THREE.RepeatWrapping; tex.repeat.set(3, 1);
    for (let k = 0; k < 5; k++) {
      const geo = new THREE.PlaneGeometry(2400, 1, 160, 1);
      const mat = new THREE.MeshBasicMaterial({ map: tex.clone(), transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false });
      mat.map.needsUpdate = true; mat.map.repeat.set(3 + k * 0.7, 1);
      const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; C.scene.add(m);
      curtains.push({ m, base: geo.attributes.position.array.slice(), k, ph: R() * 6.28 });
    }
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t;
    C.camera.far = 9000; C.camera.updateProjectionMatrix();
    const pow = Math.max(0, Math.min(1, (d - 3) / 10));
    C.sun.intensity = 0.05; C.hemi.intensity = 0.35 + 0.35 * pow; C.hemi.color.set(0x6f86c9).lerp(new THREE.Color(0x7affb0), pow * 0.6);
    const sky = new THREE.Color(0x060a18).lerp(new THREE.Color(0x0a2418), pow * 0.7);
    C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 250; C.scene.fog.far = 2200;
    stars.material.opacity = 1 - 0.5 * pow;
    const ze = zEdge(d), vis = Math.max(0, Math.min(1, (62 - lat(d)) / 10));
    curtains.forEach(c => {
      const z0 = ze - c.k * 900, P = c.m.geometry.attributes.position.array;
      for (let i = 0; i < P.length; i += 3) {
        const x = c.base[i], top = c.base[i + 1] > 0;
        const wav = 160 * Math.sin(x * 0.0021 + c.ph + t * 0.25) + 60 * Math.sin(x * 0.006 + t * 0.6 + c.k);
        P[i] = x; P[i + 2] = z0 + wav;
        P[i + 1] = top ? 1100 + 300 * Math.sin(x * 0.003 + c.k) : 260 + 40 * Math.sin(x * 0.01 + t * 0.8);
      }
      c.m.geometry.attributes.position.needsUpdate = true;
      c.m.material.map.offset.x = (t * 0.02 * (c.k % 2 ? 1 : -1) + c.ph) % 1;
      const shimmer = 0.75 + 0.25 * Math.sin(t * 1.7 + c.k * 2);
      c.m.material.opacity = vis * Math.min(1, 0.4 + 0.8 * pow) * shimmer * (c.k === 0 ? 0.85 : 0.6);
      c.m.material.color.set(0xff2a50).lerp(new THREE.Color(0x9affc4), Math.max(0, Math.min(1, (46 - lat(d)) / 8)));
      c.m.visible = lat(d) - c.k * 4 < 72;
    });
  },
});
