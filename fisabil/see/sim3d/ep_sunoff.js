// FS-V «لو الشمس طفت دلوقتي؟» — the Sun switches off at noon; what we see hour by hour.
// Facts: sunlight takes about 8 min 20 s to reach Earth (NASA); the Moon only reflects sunlight, so it goes dark too;
// estimates: within about a week the average surface temperature would fall below about -18 °C, and within a year to
// about -73 °C, while deep oceans stay liquid under the ice for a very long time (e.g. Live Science / D. Stevenson, Caltech).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, canvasTex } from './mech.js';

let stars, ice, lit = [];
const T = h => -18 + 38 * Math.exp(-h / 40);         // rough average temperature after h hours (°C)
const dark = h => h < 0.139 ? 0 : Math.min(1, (h - 0.139) / 0.02);   // light stops 8 min 20 s after switch-off
const when = h => h < 1 ? AR(Math.round(h * 60)) + ' دقيقة' : h < 48 ? AR(Math.round(h)) + ' ساعة' : AR(Math.round(h / 24)) + ' أيام';
export default makeEpisode({
  title: 'لو الشمس طفت دلوقتي؟',
  hook: 'ده شكل المدينة بعد أسبوع!',
  end: 168, hookShot: 'AER_LOW', shots: SHOTS, sound: 'wind', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده الساعة ١٢ الضهر', 'نور الشمس بياخد ٨ دقايق و٢٠ ثانية عشان يوصلنا'],
    [8.0, 11.5, 'STREET', 0, 0.138, 'الشمس طفت… بس لسه شايفينها!', ''],
    [11.5, 15.0, 'STREET', 0.142, 2, 'ضلمة كاملة… والنجوم طلعت الضهر!', 'والقمر كمان هيطفي: هو بيعكس نور الشمس بس'],
    [15.0, 18.5, 'WIDE', 2, 24, 'كل حاجة بتبرد بسرعة.', ''],
    [18.5, 22.0, 'ROAD', 24, 72, 'الشوارع اتغطت تلج.', ''],
    [22.0, 26.0, 'AER_LOW', 72, 168, 'بعد أسبوع: ١٨ درجة تحت الصفر!', 'بعد سنة ممكن توصل ٧٣ تحت الصفر'],
    [26.0, 30.0, 'AER_MID', 168, 168, 'والمحيط بيتجمد من فوق بس.', 'تحت التلج المية بتفضل سايلة'],
    [30.0, 38.0, 'AER_LOW', 168, 168, 'المدينة نايمة في ضلمة وتلج.', ''],
  ],
  day: h => h < 0.001 ? 'الساعة ١٢ الضهر' : 'بعد ' + when(h),
  num: h => AR(Math.abs(Math.round(T(h)))) + ' درجة',
  lbl: h => (Math.round(T(h)) < 0 ? 'تحت الصفر' : 'الحرارة'),
  stats: h => {
    const s = [];
    if (h >= 0.14) s.push('مفيش نور غير الكهربا');
    if (h >= 24) s.push('الزرع بيموت');
    return s;
  },
  ask: 'أول حاجة كنت هتعملها إيه؟',
  state: h => ({ people: h < 2 ? 1 : h < 24 ? 0.3 : 0, walkSpeed: h > 0.14 && h < 2 ? 1.8 : 1, fall: h > 20 ? 0.7 : 0, fallSpeed: 1.2, flutter: 1.5, flakeSize: 0.3 }),
  init(C) {
    const { THREE } = C, R = C.rng(9);
    // star dome
    const n = 2500, pos = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const th = R() * 6.283, ph = Math.acos(R() * 0.95); const r = 2500;
      pos[i * 3] = r * Math.sin(ph) * Math.cos(th); pos[i * 3 + 1] = r * Math.cos(ph); pos[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    stars = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 2.2, sizeAttenuation: false, fog: false, transparent: true, opacity: 0 }));
    C.scene.add(stars);
    // lit windows: an 8x8-window pattern used as emissive map on every facade
    const L = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
      for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.45) { g2.fillStyle = R() < 0.7 ? '#ffd27a' : '#fff1c9'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
    L.wrapS = L.wrapT = THREE.RepeatWrapping; L.colorSpace = THREE.SRGBColorSpace;
    for (const b of C.buildings) for (const k of [0, 4]) {
      const m = b.m.material[k], t = L.clone(); t.needsUpdate = true;
      const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
      m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 0; m.needsUpdate = true; lit.push(m);
    }
    ice = fill(C, { color: 0xeef6ff, rough: 0.6, amp: 0.05, wl: 0.3, speed: 0 });
  },
  update(C, st) {
    const { THREE } = C, h = st.d, k = dark(h), cold = Math.min(1, h / 72);
    C.sun.intensity = 2.5 * (1 - k); C.hemi.intensity = 1.1 * (1 - k) + 0.16 * k;
    C.hemi.color.set(0xdfefff).lerp(new THREE.Color(0x6f86c9), k);
    const sky = new THREE.Color(0xb3e1ff).lerp(new THREE.Color(0x070b1a), k);
    C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 200; C.scene.fog.far = 1600;
    stars.material.opacity = k;
    for (const m of lit) m.emissiveIntensity = 0.9 * k;
    for (const c of C.caps) { c.m.visible = cold > 0.05; c.m.scale.y = Math.max(0.001, cold * c.max * 2.5); c.m.position.y = c.base + c.m.scale.y * 0.5; }
    ice.set(cold > 0.02 ? 0.05 + 0.3 * cold : 0, st.t);
    const glow = new THREE.Color(0x4a5f85).multiplyScalar(k);        // snow picks up the city lights
    ice.mesh.material.emissive = glow; for (const c of C.caps) c.m.material.emissive = glow;
  },
});
