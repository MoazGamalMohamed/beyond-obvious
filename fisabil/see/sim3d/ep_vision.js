// FS-V «لو عينك بقت تشوف موجات جديدة كل يوم؟» — every day your eyes pick up one more kind of light.
// Facts: human eyes see wavelengths of ~400-700 nm only (visible light). Warm bodies glow in infrared, ~10 µm; pit
// vipers sense infrared with their pit organs. Bees see ultraviolet (~300-400 nm); many flowers carry UV patterns and
// leaves look dark in UV. Wi-Fi uses radio waves at 2.4 GHz, wavelength ~12.5 cm, which pass through walls. X-rays
// (~0.01-10 nm) pass through soft tissue and are stopped by bone. (NASA "Tour of the Electromagnetic Spectrum".)
// d = day: 0 visible, 1 infrared, 2 ultraviolet, 3 radio (Wi-Fi), 4 X-ray. Hard cuts between modes.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

const MODE = d => Math.min(4, Math.floor(d + 1e-6));
const WAVE = ['٥٠٠ نانومتر', '١٠ ميكرومتر', '٣٥٠ نانومتر', '١٢ سم', '٠.١ نانومتر'];
const NAME = ['الضوء العادي', 'تحت الحمرا', 'فوق البنفسجي', 'موجات الراديو', 'الأشعة السينية'];
let meshes = [], bubbles = [], M = {}, lastMode = -1;
export default makeEpisode({
  title: 'لو عينك بقت تشوف موجات جديدة كل يوم؟',
  hook: 'ده شكل مدينتك بعد ٤ أيام!',
  end: 4, hookShot: 'WIDE', sound: 'city', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { WALK: { p: [-40, 2.4, 14], p2: [-32, 2.4, 13], look: [10, 1.5, 6], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: عينك عادية', 'عينك بتشوف جزء صغير جدًا من الضوء'],
    [8.0, 11.5, 'WALK', 1, 1, 'بقيت تشوف الحرارة!', 'الناس والعربيات بتنور في الأشعة تحت الحمرا'],
    [11.5, 15.0, 'ROAD', 1, 1, 'زي التعابين اللي بتصطاد بالليل.', 'الأفعى ذات الحفرة بتحس بالأشعة تحت الحمرا'],
    [15.0, 18.5, 'PARK', 2, 2, 'بقيت تشوف فوق البنفسجي!', 'النحل بيشوفه… والورق بيبان غامق'],
    [18.5, 22.0, 'WIDE', 3, 3, 'بقيت تشوف الواي فاي!', 'موجة الواي فاي طولها حوالي ١٢ سم'],
    [22.0, 26.0, 'AER_LOW', 3, 3, 'المدينة كلها فقاعات إشارة.', 'وبتعدي من الحيطان'],
    [26.0, 30.0, 'FACADE', 4, 4, 'بقيت تشوف جوه الحيطان!', 'الأشعة السينية بتعدي من الجسم وبتقف عند العضم'],
    [30.0, 38.0, 'WIDE', 4, 4, 'كل ده كان حوالينا… ومش شايفينه.', ''],
  ],
  num: d => WAVE[MODE(d)],
  lbl: 'طول الموجة اللي بتشوفها',
  stats: d => ['بتشوف: ' + NAME[MODE(d)]],
  ask: 'لو تختار واحدة… تشوف أنهي؟',
  state: d => ({ people: 1, walkSpeed: 1 }),
  init(C) {
    const { THREE } = C;
    const tag = (o, kind) => o.traverse(x => { if (x.isMesh) x.userData.kind = kind; });
    C.people.forEach(p => tag(p.g, 'hot')); C.cars.forEach(g => tag(g, 'car'));
    C.trees.forEach(t => tag(t.g, 'leaf')); C.buildings.forEach(b => tag(b.m, 'bld'));
    C.scene.traverse(x => { if (x.isMesh && !x.isInstancedMesh) meshes.push({ x, orig: x.material, kind: x.userData.kind || 'other' }); });
    const B = c => new THREE.MeshBasicMaterial({ color: c });
    const Lm = c => new THREE.MeshLambertMaterial({ color: c });
    const X = (c, o) => new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide });
    M = {
      1: { hot: B(0xffd23a), car: B(0xff7a1a), leaf: Lm(0x23306e), bld: Lm(0x2e2a74), other: Lm(0x1a2560), sky: 0x070b22 },
      2: { hot: Lm(0xd9c8ff), car: Lm(0xb9a3ff), leaf: Lm(0x1a1030), bld: Lm(0xc6b4ff), other: Lm(0x6a4fc4), sky: 0xd8ccff },
      3: { hot: Lm(0x8899aa), car: Lm(0x55667a), leaf: Lm(0x1d3a2a), bld: Lm(0x3a4a70), other: Lm(0x1c2436), sky: 0x0b1020 },
      4: { hot: B(0xffffff), car: X(0x6fc0ff, 0.35), leaf: X(0x4f96ff, 0.06), bld: X(0x4f9cff, 0.07), other: Lm(0x050a18), sky: 0x02040c },
    };
    // Wi-Fi: expanding rings of radio waves from windows all over the city
    const ring = canvasTex(C, 128, (g, n) => { const r = g.createRadialGradient(n / 2, n / 2, n * 0.3, n / 2, n / 2, n / 2);
      r.addColorStop(0, 'rgba(255,255,255,0)'); r.addColorStop(0.75, 'rgba(255,255,255,0.9)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, n, n); });
    const R = C.rng(21), cols = [0x3ef0ff, 0xff4fd8, 0x7dff6a, 0xffd23a];
    const bs = C.buildings.filter(b => Math.abs(b.x) < 260 && b.z < 0);
    for (let i = 0; i < 240; i++) {
      const b = bs[Math.floor(R() * bs.length)];
      const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: ring, color: cols[i % 4], transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending }));
      s.position.set(b.x + (R() - 0.5) * b.w, 3 + R() * b.h * 0.9, b.z + b.d / 2 + 0.5); s.visible = false; C.scene.add(s);
      bubbles.push({ s, ph: R(), sp: 0.4 + R() * 0.4, max: 18 + R() * 30 });
    }
  },
  update(C, st) {
    const { THREE } = C, m = MODE(st.d);
    if (m !== lastMode) {
      for (const e of meshes) e.x.material = M[m] && M[m][e.kind] ? M[m][e.kind] : e.orig;
      lastMode = m;
    }
    if (M[m]) { const sky = new THREE.Color(M[m].sky); C.scene.background = sky; C.scene.fog.color.copy(sky); }
    if (m === 1 || m === 3 || m === 4) { C.sun.intensity = 0.4; C.hemi.intensity = 0.9; }
    for (const b of bubbles) {
      b.s.visible = m === 3;
      if (!b.s.visible) continue;
      const k = ((st.t * b.sp + b.ph) % 1);
      b.s.scale.setScalar(1 + k * b.max); b.s.material.opacity = 1 - k;
    }
  },
});
