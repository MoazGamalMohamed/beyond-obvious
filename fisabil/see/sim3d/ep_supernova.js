// FS-V «لو نجم بيتلجوس انفجر النهارده؟» — the red supergiant in Orion's shoulder goes supernova; we watch a year.
// Facts: Betelgeuse is a red supergiant hundreds of times wider than the Sun, several hundred light-years away (far
// too far to harm us). Simulations by J. Goldberg & E. Bauer (UCSB, for A. Howell; MESA+STELLA, checked on SN 1987A):
// a Betelgeuse supernova would shine about as bright as the half Moon for ~3 months, stay visible in daylight for
// about a year, and at night for several years (Astronomy magazine; Sky & Telescope). Normal Betelgeuse ≈ mag +0.5;
// half Moon ≈ mag -10 → ~15,000 times brighter at the plateau. Orion star positions from the Yale Bright Star Catalogue.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

const ORI = [['Betelgeuse', 5.92, 7.4, 1.3], ['Rigel', 5.24, -8.2, 1.2], ['Bellatrix', 5.42, 6.35, 0.8], ['Saiph', 5.80, -9.67, 0.75],
  ['Alnitak', 5.68, -1.94, 0.8], ['Alnilam', 5.60, -1.20, 0.85], ['Mintaka', 5.53, -0.30, 0.75]];
const BRT = d => d <= 0 ? 1 : d < 12 ? Math.pow(15000, Math.min(1, d / 12)) : d < 100 ? 15000 * (1 - 0.3 * (d - 12) / 88)
  : d < 130 ? 10500 * Math.pow(0.15, (d - 100) / 30) : 1575 * Math.pow(0.2, (d - 130) / 235);
const fmt = b => b >= 1000 ? AR(Math.round(b / 1000)) + ' ألف' : AR(Math.round(b));
const NIGHT = [[0, 15.0], [18.5, 22.0], [26.0, 99]];              // stage windows (s) shown at night
const isNight = t => t < 3.0 || NIGHT.some(([a, b]) => t >= a && t < b);
let stars, orion = [], sn, glow, lit = [], dirS;
// tangent-plane layout around a centre 40 deg up in the south: east (higher RA) to the left, as seen facing south
const dir = (ra, dec) => { const e0 = 40 * Math.PI / 180, x = -(ra - 5.6) * 15 * Math.cos(dec * Math.PI / 180) * Math.PI / 180, y = (dec + 1) * Math.PI / 180;
  const c = [0, Math.sin(e0), Math.cos(e0)], r = [-1, 0, 0], u = [0, Math.cos(e0), -Math.sin(e0)];
  const v = [0, 1, 2].map(i => c[i] + Math.tan(x) * r[i] + Math.tan(y) * u[i]), L = Math.hypot(...v); return v.map(q => q / L); };
export default makeEpisode({
  title: 'لو نجم بيتلجوس انفجر النهارده؟',
  hook: 'ده شكل السما بعد سنة!',
  end: 365, hookShot: 'SN_UP', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    SN_UP: { p: [-10, 2.5, 42], p2: [-8, 2.5, 45], look: [-100, 1340, 1588], fov: 66 },
    SN_ST: { p: [-60, 4, 12], p2: [-52, 4, 14], look: [-100, 1340, 1588], fov: 64 },
    SN_PARK: { p: [40, 3, 30], p2: [34, 3, 33], look: [-100, 1340, 1588], fov: 64 },
    SN_HI: { p: [0, 60, -60], p2: [0, 57, -50], look: [-100, 1340, 1588], fov: 64 },
  }),
  stages: [
    [4.3, 8.0, 'SN_UP', 0, 0, 'النهارده: النجم الأحمر في كتف «الجبار»', 'اسمه بيتلجوس… أكبر من الشمس مئات المرات'],
    [8.0, 11.5, 'SN_PARK', 0.5, 12, 'انفجر! وكل يوم بينور أكتر…', 'بعيد عننا مئات السنين الضوئية… فمش خطر علينا'],
    [11.5, 15.0, 'SN_ST', 12, 30, 'نوره قد نص القمر!', 'بيعمل ضل للحاجات بالليل'],
    [15.0, 18.5, 'SN_HI', 30, 100, 'وباين بالنهار كمان!', ''],
    [18.5, 22.0, 'SN_UP', 100, 200, 'نوره بدأ يقل… بس لسه أنور نجم في السما', ''],
    [22.0, 26.0, 'SN_PARK', 200, 365, 'ولسه باين بالنهار!', ''],
    [26.0, 30.0, 'SN_ST', 365, 365, 'وهيفضل باين بالليل سنين!', 'حوالي سنة بالنهار… وسنين بالليل'],
    [30.0, 38.0, 'SN_UP', 365, 365, 'نجم واحد… غيّر شكل السما.', ''],
  ],
  num: d => fmt(BRT(d)) + ' مرة',
  lbl: 'أنور من الأول',
  stats: d => {
    const s = [];
    if (d >= 12) s.push('أنور من أي نجم أو كوكب');
    if (d >= 30) s.push('باين في عز الضهر');
    return s;
  },
  ask: 'تعرف تلاقي نجوم «الجبار» في السما؟',
  state: d => ({ people: 0.6 }),
  init(C) {
    const { THREE } = C, R = C.rng(81);
    const n = 2600, sp = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const th = R() * 6.283, ph = Math.acos(R() * 0.95), r = 2500;
      sp[i * 3] = r * Math.sin(ph) * Math.cos(th); sp[i * 3 + 1] = r * Math.cos(ph); sp[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(sp, 3));
    stars = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 1.8, sizeAttenuation: false, fog: false, transparent: true })); C.scene.add(stars);
    const dot = canvasTex(C, 128, g2 => { const gr = g2.createRadialGradient(64, 64, 0, 64, 64, 64);
      gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.12, 'rgba(255,255,255,0.95)'); gr.addColorStop(0.3, 'rgba(255,255,255,0.25)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
      g2.fillStyle = gr; g2.fillRect(0, 0, 128, 128); });
    for (const [name, ra, dec, s] of ORI) {
      const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: dot, color: name === 'Betelgeuse' ? 0xff7a3d : 0xcfe0ff, fog: false, depthWrite: false, transparent: true }));
      const v = dir(ra, dec); m.position.set(v[0] * 2400, v[1] * 2400, v[2] * 2400); m.scale.setScalar(s * 110); C.scene.add(m); orion.push(m);
      if (name === 'Betelgeuse') { sn = m; dirS = v; }
    }
    glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: dot, color: 0xcfe2ff, fog: false, depthWrite: false, transparent: true, blending: THREE.AdditiveBlending }));
    glow.position.copy(sn.position); C.scene.add(glow);
    const L = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
      for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.4) { g2.fillStyle = R() < 0.7 ? '#ffd27a' : '#fff1c9'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
    L.wrapS = L.wrapT = THREE.RepeatWrapping; L.colorSpace = THREE.SRGBColorSpace;
    for (const b of C.buildings) for (const k of [0, 4]) {
      const m = b.m.material[k], t = L.clone(); t.needsUpdate = true;
      const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
      m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 0; m.needsUpdate = true; lit.push(m);
    }
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, night = isNight(t), b = BRT(d), lb = Math.log10(b);       // 0 .. ~4.2
    for (const m of lit) m.emissiveIntensity = night ? 0.8 : 0;
    stars.visible = night; stars.material.opacity = Math.max(0.15, 1 - lb / 5);
    for (const m of orion) { m.visible = night || m === sn; m.material.opacity = night ? 1 : 0; }
    sn.material.opacity = 1;
    // the exploded star: whiter and bigger as it brightens; a halo grows around it
    sn.material.color.set(0xff7a3d).lerp(new THREE.Color(0xf4f8ff), Math.min(1, lb / 2));
    sn.scale.setScalar(1.3 * 110 * (1 + lb * 0.5));
    glow.scale.setScalar(110 * (1 + lb * lb * 1.2)); glow.material.opacity = Math.min(0.9, lb / 4) * (night ? 1 : 0.6);
    if (night) {
      const sky = new THREE.Color(0x060a18).lerp(new THREE.Color(0x1b2a4a), Math.min(1, lb / 4) * 0.7);
      C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 200; C.scene.fog.far = 1800;
      C.hemi.color.set(0x6f86c9); C.hemi.intensity = 0.3 + 0.25 * Math.min(1, lb / 4);
      C.sun.color.set(0xdfe8ff); C.sun.intensity = 0.05 + 0.6 * Math.min(1, lb / 4);       // the supernova casts shadows
      C.sun.position.set(dirS[0] * 300, dirS[1] * 300, dirS[2] * 300);
    } else { C.sun.color.set(0xfff1d6); C.sun.position.set(-120, 200, 90); const sky = new THREE.Color(0x86c6f7); C.scene.fog.color.copy(sky); C.scene.background = sky; }
  },
});
