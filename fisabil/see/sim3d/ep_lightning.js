// FS-V «لو كل برق الدنيا ضرب مدينتك؟» — every lightning flash on Earth now lands on one city.
// Facts: Earth has about 44 lightning flashes every second (NASA/NOAA satellite data); a lightning channel reaches
// ~30,000 °C, about five times hotter than the Sun's surface; the Empire State Building is struck ~20-25 times a year.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { rain, canvasTex } from './mech.js';

let bolts = [], glows = [], drops, lit = [], tgt = [];
const NB = 18, NG = 48, END = 3600;
const FLASH = 44;                                       // flashes per second, whole Earth
export default makeEpisode({
  title: 'لو كل برق الدنيا ضرب مدينتك؟',
  hook: 'ده شكل المدينة بعد ساعة واحدة!',
  end: END, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  day: d => d < 60 ? 'الثانية ' + AR(Math.floor(d)) : 'الدقيقة ' + AR(Math.floor(d / 60)),
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: ليلة هادية', 'في الدنيا كلها البرق بيضرب حوالي ٤٤ مرة في الثانية'],
    [8.0, 11.5, 'WIDE', 0, 1, 'كل برق الدنيا… جه هنا!', ''],
    [11.5, 15.0, 'STREET', 1, 10, '٤٤ ضربة كل ثانية!', 'البرق أسخن من سطح الشمس ٥ مرات'],
    [15.0, 18.5, 'AER_LOW', 10, 60, 'النور مش بيطفي.', ''],
    [18.5, 22.0, 'FACADE', 60, 600, 'العمارات بتتضرب كل ثانية.', 'برج في نيويورك بيتضرب حوالي ٢٠ مرة في السنة'],
    [22.0, 26.0, 'AER_MID', 600, 3600, 'ساعة واحدة… ١٥٨ ألف ضربة!', ''],
    [26.0, 30.0, 'AER_LOW', 3600, 3600, 'والرعد مش بيسكت.', ''],
    [30.0, 38.0, 'AER_LOW', 3600, 3600, 'وده كله في ساعة بس.', ''],
  ],
  num: d => bigWords(Math.round(FLASH * d)),
  lbl: 'عدد ضربات البرق',
  stats: d => {
    const s = [d < 1 ? 'الناس نايمة' : 'محدش قادر ينام'];
    if (d >= 10) s.push('الكهربا قاطعة');
    if (d >= 60) s.push('الرعد مش بيسكت');
    return s;
  },
  ask: 'بتخاف من صوت الرعد؟',
  state: d => ({ people: d < 1 ? 0.5 : 0, fall: 0 }),
  init(C) {
    const { THREE } = C, R = C.rng(23);
    const mk = (w, seed) => { const r = C.rng(seed), pts = [[0, 1, 0]]; let x = 0, z = 0;
      for (let i = 1; i <= 14; i++) { x += (r() - 0.5) * 0.12; z += (r() - 0.5) * 0.12; pts.push([x, 1 - i / 14, z]); }
      const gs = []; for (let i = 0; i < pts.length - 1; i++) { const a = new THREE.Vector3(...pts[i]), b = new THREE.Vector3(...pts[i + 1]);
        const g = new THREE.CylinderGeometry(w, w, a.distanceTo(b), 4); g.translate(0, a.distanceTo(b) / 2, 0);
        const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); g.applyQuaternion(q); g.translate(a.x, a.y, a.z); gs.push(g.toNonIndexed()); }
      const out = new THREE.BufferGeometry(), P = []; for (const g of gs) P.push(...g.attributes.position.array);
      out.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); return out; };
    const core = new THREE.MeshBasicMaterial({ color: 0xf2f6ff, fog: false, transparent: true, depthWrite: false });
    const glow = new THREE.MeshBasicMaterial({ color: 0x7fa8ff, fog: false, transparent: true, opacity: 0.35, depthWrite: false, blending: THREE.AdditiveBlending });
    for (let i = 0; i < NB; i++) { const sd = 100 + i * 7;
      const b = new THREE.Mesh(mk(0.004, sd), core); const g = new THREE.Mesh(mk(0.012, sd), glow); b.visible = g.visible = false;
      C.scene.add(b, g); bolts.push(b); glows.push(g); }
    for (const b of C.buildings) tgt.push([b.x, b.h, b.z]);
    for (let i = 0; i < 40; i++) tgt.push([-240 + R() * 480, 0, -10 + R() * 20]);
    drops = rain(C, { N: 2500, box: 60, height: 60, speed: 28, size: 1, geo: new THREE.BoxGeometry(0.01, 0.4, 0.01),
      mat: new THREE.MeshBasicMaterial({ color: 0xaabbdd, transparent: true, opacity: 0.5 }), noSpin: true, seed: 5 });
    const Lt = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
      for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.3) { g2.fillStyle = '#ffd27a'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
    Lt.wrapS = Lt.wrapT = THREE.RepeatWrapping; Lt.colorSpace = THREE.SRGBColorSpace;
    for (const b of C.buildings) for (const k of [0, 4]) {
      const m = b.m.material[k], t = Lt.clone(); t.needsUpdate = true;
      const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
      m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 0.6; m.needsUpdate = true; lit.push(m);
    }
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t;
    const on = d > 0.02 ? Math.min(NB, 2 + Math.floor(Math.log2(1 + d) * 2)) : 0;   // bolts alive on screen
    let flash = 0;
    for (let i = 0; i < NB; i++) {
      const b = bolts[i], g = glows[i];
      const cyc = Math.floor(t * 6 + i * 0.37), ph = (t * 6 + i * 0.37) % 1;
      if (i >= on || ph > 0.45) { b.visible = g.visible = false; continue; }
      const h = Math.abs(Math.sin(cyc * 12.9898 + i * 78.233) * 43758.5453) % 1;
      const k = Math.floor(h * tgt.length), [x, y, z] = tgt[k], top = 420;
      const near = C.camera.position, along = 0.5 + 0.5 * Math.cos(ph * 20);
      b.position.set(x, y, z); g.position.set(x, y, z);
      const sc = top - y; b.scale.set(sc, sc, sc); g.scale.set(sc, sc, sc);
      b.material.opacity = 0.6 + 0.4 * along; b.visible = g.visible = true;
      if (ph < 0.12) flash = Math.max(flash, (1 - ph / 0.12) * along);
    }
    const base = new THREE.Color(0x0b1024), fl = new THREE.Color(0x8fa6e8);
    const sky = base.clone().lerp(fl, 0.35 * flash);
    C.scene.background = sky; C.scene.fog.color.copy(sky); C.scene.fog.near = 150; C.scene.fog.far = 1400;
    C.sun.intensity = 0.03 + 0.9 * flash; C.sun.color.set(0xc8d6ff); C.hemi.intensity = 0.18 + 0.35 * flash; C.hemi.color.set(0x6f86c9);
    drops.set(d > 0.02 ? 1 : 0.3, t, 0, 1);
    for (const m of lit) m.emissiveIntensity = d > 10 ? 0.05 : 0.6;
  },
});
