// FS-V «لو اليوم قصر ساعة كل يوم؟» — Earth spins faster: every day is 1 hour shorter than the one before.
// Facts: at the equator the ground moves at ~1,670 km/h as Earth spins; ~620 million years ago a day lasted only
// ~22 hours (tidal rhythmites, Williams 2000); today the day gets longer by ~2 ms per century; if a day were only
// ~1.4 hours, things on the equator would weigh nothing and float off.
import { makeEpisode, AR, seg, io } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

let lit = [], stars, sunDisc;
const END = 22;
const L = d => 24 - d;                                 // hours in a day
const STAGES = [
  [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: اليوم ٢٤ ساعة', 'الأرض بتلف حوالين نفسها… عند خط الاستوا بسرعة ١٧٠٠ كم في الساعة'],
  [8.0, 11.5, 'WIDE', 0, 6, 'كل يوم بيقصر ساعة…', 'من ٦٠٠ مليون سنة اليوم كان حوالي ٢٢ ساعة بس'],
  [11.5, 15.0, 'AER_LOW', 6, 12, 'الشمس بتجري في السما!', 'دلوقتي اليوم بيطول بالراحة: حوالي ٢ ملي ثانية كل ١٠٠ سنة'],
  [15.0, 18.5, 'STREET', 12, 16, 'نهار ٤ ساعات… وليل ٤ ساعات.', ''],
  [18.5, 22.0, 'AER_LOW', 16, 19, 'الفطار والغدا والعشا في ٥ ساعات!', ''],
  [22.0, 26.0, 'AER_MID', 19, 22, 'اليوم بقى ساعتين بس!', 'لو اليوم بقى ساعة ونص… الحاجات على خط الاستوا هتطير!'],
  [26.0, 30.0, 'AER_LOW', 22, 22, 'نهار… ليل… نهار… ليل!', ''],
  [30.0, 38.0, 'AER_LOW', 22, 22, 'وانت لسه بتصحى من النوم.', ''],
];
const dAt = t => { if (t < 3) return END; if (t < 4.3) return END * (1 - io(seg(t, 3, 4.3)));
  const s = STAGES.find(x => t >= x[0] && t < x[1]) || STAGES[STAGES.length - 1]; return s[3] + (s[4] - s[3]) * io(seg(t, s[0] + 0.3, s[1] - 0.3)); };
const PH = [];                                         // sun angle, integrated once (stills-safe); one 24 h day = 8 s
for (let i = 0, a = 2.0; i <= 38 * 60; i++) { PH.push(a); a += (2 * Math.PI / 8) * (24 / L(dAt(i / 60))) / 60; }
const OFF = Math.PI / 2 + 0.35 - PH[Math.round(4.3 * 60)];          // stage 1 opens late morning
const ph = t => OFF + PH[Math.max(0, Math.min(PH.length - 1, Math.round(t * 60)))];
export default makeEpisode({
  title: 'لو اليوم قصر ساعة كل يوم؟',
  hook: 'ده شكل الدنيا بعد ٢٢ يوم!',
  end: END, hookShot: 'AER_LOW', shots: SHOTS, sound: 'wind', reveal: 22.0,
  stages: STAGES,
  num: d => AR(Math.round(L(d))) + ' ساعة',
  lbl: 'طول اليوم',
  stats: d => {
    const s = [d < 6 ? 'المنبه بيرن عادي' : 'المنبه بيرن كل شوية'];
    if (d >= 12) s.push('الشمس بتطلع وتغيب بسرعة');
    if (d >= 18) s.push('الطيور تايهة');
    return s;
  },
  ask: 'كنت هتنام إمتى في يوم ساعتين؟',
  state: d => ({ people: 1, walkSpeed: 1 + d / 8 }),
  init(C) {
    const { THREE } = C, R = C.rng(9);
    const n = 2500, pos = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const th = R() * 6.283, p = Math.acos(R() * 0.95), r = 2500;
      pos[i * 3] = r * Math.sin(p) * Math.cos(th); pos[i * 3 + 1] = r * Math.cos(p); pos[i * 3 + 2] = r * Math.sin(p) * Math.sin(th); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    stars = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 2.2, sizeAttenuation: false, fog: false, transparent: true, opacity: 0 }));
    C.scene.add(stars);
    sunDisc = new THREE.Mesh(new THREE.SphereGeometry(60, 20, 14), new THREE.MeshBasicMaterial({ color: 0xffe27a, fog: false }));
    C.scene.add(sunDisc);
    const Lt = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
      for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.45) { g2.fillStyle = R() < 0.7 ? '#ffd27a' : '#fff1c9'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
    Lt.wrapS = Lt.wrapT = THREE.RepeatWrapping; Lt.colorSpace = THREE.SRGBColorSpace;
    for (const b of C.buildings) for (const k of [0, 4]) {
      const m = b.m.material[k], t = Lt.clone(); t.needsUpdate = true;
      const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
      m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 0; m.needsUpdate = true; lit.push(m);
    }
  },
  update(C, st) {
    const { THREE } = C, a = ph(st.t), el = Math.sin(a);
    const dir = new THREE.Vector3(Math.cos(a) * 0.85, el, -0.45).normalize();
    C.sun.position.copy(dir).multiplyScalar(300); C.sun.target.position.set(0, 0, 0); C.sun.target.updateMatrixWorld();
    sunDisc.position.copy(C.camera.position).addScaledVector(dir, 1900);
    const day = Math.max(0, Math.min(1, el * 4 + 0.3)), dusk = Math.max(0, 1 - Math.abs(el) * 5);
    C.sun.intensity = 2.5 * day; C.hemi.intensity = 0.2 + 0.9 * day;
    const sky = new THREE.Color(0x070b1a).lerp(new THREE.Color(0xb3e1ff), day).lerp(new THREE.Color(0xff9a5c), 0.55 * dusk);
    C.sun.color.set(0xfff1d6).lerp(new THREE.Color(0xff8a3d), dusk);
    C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 200; C.scene.fog.far = 1800;
    stars.material.opacity = 1 - day;
    sunDisc.visible = el > -0.08;
    sunDisc.material.color.set(0xfff4c2).lerp(new THREE.Color(0xff7a2a), dusk);
    for (const m of lit) m.emissiveIntensity = 0.9 * (1 - day);
  },
});
