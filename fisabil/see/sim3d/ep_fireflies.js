// FS-V «لو اليراعات اتضاعفت كل يوم؟» — 10 fireflies in the park tonight, twice as many every night.
// Facts: fireflies make "cold light" (bioluminescence) that barely warms; there are about 2,000 firefly species;
// in the Great Smoky Mountains (USA) Photinus carolinus fireflies flash in sync every June (US National Park Service).
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

let ff, lit = [], fS = [], stars;
const NF = 30000, N = d => 10 * Math.pow(2, d);
export default makeEpisode({
  title: 'لو اليراعات اتضاعفت كل يوم؟',
  hook: 'ده شكل المدينة بعد ٢٠ ليلة!',
  end: 20, hookShot: 'AER_LOW', sound: 'wind', reveal: 22.0,
  day: d => 'الليلة ' + bigWords(Math.floor(d + 1e-6)),
  shots: Object.assign({}, SHOTS, { GLOW: { p: [-13, 1.6, 49], p2: [-14.5, 1.7, 47], look: [-20, 1.4, 40], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'GLOW', 0, 0, 'الليلة: ١٠ يراعات في الجنينة', 'اليراعة حشرة بتنور بالليل… بضوء بارد مابيسخنش'],
    [8.0, 11.5, 'GLOW', 0, 6, 'كل ليلة العدد بيتضاعف…', 'فيه حوالي ٢٠٠٠ نوع يراعة في العالم'],
    [11.5, 15.0, 'PARK', 6, 10, 'الجنينة بقت سما نجوم!', ''],
    [15.0, 18.5, 'STREET', 10, 13, 'الشارع منور من غير كهربا.', ''],
    [18.5, 22.0, 'AER_LOW', 13, 16, 'المدينة كلها بتلمع.', ''],
    [22.0, 26.0, 'AER_MID', 16, 20, 'وبقوا ينوروا مع بعض في نفس اللحظة!', 'ده بيحصل فعلًا في جبال سموكي بأمريكا كل صيف'],
    [26.0, 30.0, 'AER_LOW', 20, 20, '١٠ مليون يراعة!', ''],
    [30.0, 38.0, 'AER_LOW', 20, 20, 'وكل ده بدأ بـ ١٠ يراعات.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد اليراعات',
  stats: d => {
    const s = [d < 10 ? 'أعمدة النور شغالة' : 'أعمدة النور ملهاش لازمة'];
    if (d >= 13) s.push('الناس بتقرا في الشارع');
    if (d >= 16) s.push('النجوم مش باينة');
    return s;
  },
  ask: 'شفت يراعة بعينك قبل كده؟',
  askSub: 'قول فين في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: 0.4 }),
  init(C) {
    const { THREE } = C, R = C.rng(5);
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
    const dot = canvasTex(C, 64, (g2) => { const gr = g2.createRadialGradient(32, 32, 0, 32, 32, 32);
      gr.addColorStop(0, 'rgba(255,255,230,1)'); gr.addColorStop(0.2, 'rgba(220,255,120,0.9)'); gr.addColorStop(0.5, 'rgba(160,255,60,0.25)'); gr.addColorStop(1, 'rgba(120,255,40,0)');
      g2.fillStyle = gr; g2.fillRect(0, 0, 64, 64); });
    const fg = new THREE.BufferGeometry();
    fg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NF * 3), 3));
    fg.setAttribute('color', new THREE.BufferAttribute(new Float32Array(NF * 3), 3));
    ff = new THREE.Points(fg, new THREE.PointsMaterial({ map: dot, size: 0.5, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    ff.frustumCulled = false; C.scene.add(ff);
    for (let i = 0; i < NF; i++) fS.push([R(), R(), R(), R(), R()]);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = Math.min(NF, Math.round(N(d)));
    const glow = Math.min(1, Math.max(0, (d - 9) / 9));
    C.sun.intensity = 0.05; C.hemi.intensity = 0.4 + 0.4 * glow;
    C.hemi.color.set(0x6f86c9).lerp(new THREE.Color(0xc8ff7a), glow);
    const sky = new THREE.Color(0x070b1a).lerp(new THREE.Color(0x14240c), glow * 0.8);
    C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = 200; C.scene.fog.far = 1800;
    stars.material.opacity = 1 - glow;
    // spread: a small cloud over the park first, then the whole city and higher
    const spread = Math.min(1, Math.log2(Math.max(1, N(d) / 10)) / 16), rad = 4 + 230 * spread * spread, top = 1.5 + 50 * spread * spread;
    const sync = Math.max(0, Math.min(1, (d - 16.5) / 2));
    ff.material.size = 0.7 + 5 * spread * spread;
    const P = ff.geometry.attributes.position.array, Cc = ff.geometry.attributes.color.array;
    for (let i = 0; i < NF; i++) {
      const r = fS[i];
      if (i >= n) { P[i * 3 + 1] = -999; continue; }
      const a = r[0] * 6.283 + t * 0.05 * (r[3] - 0.5), rr = rad * Math.sqrt(r[1]);
      P[i * 3] = -20 + Math.cos(a) * rr + Math.sin(t * 0.6 + r[4] * 20) * 0.6;
      P[i * 3 + 1] = 0.3 + r[2] * top + Math.sin(t * 0.9 + r[3] * 20) * 0.3;
      P[i * 3 + 2] = (spread < 0.3 ? 40 : 40 * (1 - spread)) + Math.sin(a) * rr * 0.8 + Math.cos(t * 0.5 + r[4] * 30) * 0.6;
      const own = Math.pow(Math.max(0, Math.sin(t * 2.2 + r[3] * 40)), 6), all = Math.pow(Math.max(0, Math.sin(t * 2.6)), 6);
      const b = 0.35 + 0.65 * ((1 - sync) * own + sync * all);
      Cc[i * 3] = 0.85 * b; Cc[i * 3 + 1] = b; Cc[i * 3 + 2] = 0.35 * b;
    }
    ff.geometry.attributes.position.needsUpdate = ff.geometry.attributes.color.needsUpdate = true;
  },
});
