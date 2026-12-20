// FS-V «لو الألعاب النارية اتضاعفت كل ليلة؟» — one rocket tonight, twice as many every night.
// Facts: fireworks were invented in China more than 1,000 years ago (gunpowder, Tang/Song dynasties; Britannica);
// the colours come from metal salts: strontium = red, barium = green, copper = blue, and blue is the hardest colour
// to make bright (American Chemical Society, C&EN "What's that stuff? Fireworks"); the largest firework displays
// recorded by Guinness World Records used more than 800,000 fireworks.
import { makeEpisode, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

let pts, stars, lit = [], slots = [];
const NS = 70, NP = 240, N = d => Math.pow(2, d);
const PAL = [[1, 0.18, 0.15], [0.25, 1, 0.3], [0.3, 0.5, 1], [1, 0.8, 0.25], [0.85, 0.35, 1], [1, 1, 1], [1, 0.45, 0.1]];
export default makeEpisode({
  title: 'لو الألعاب النارية اتضاعفت كل ليلة؟',
  hook: 'ده شكل السما بعد ٢٠ ليلة!',
  end: 20, hookShot: 'FW_UP', sound: 'crowd', reveal: 22.0,
  day: d => 'الليلة ' + bigWords(Math.floor(d + 1e-6)),
  shots: Object.assign({}, SHOTS, {
    FW_UP: { p: [-20, 3, 34], p2: [-17, 3.2, 31], look: [0, 80, -40], fov: 70 },
    FW_PARK: { p: [-30, 2, 70], p2: [-26, 2.2, 66], look: [-8, 55, 10], fov: 62 },
    FW_SIDE: { p: [190, 30, 140], p2: [170, 32, 125], look: [-20, 65, -40], fov: 58 },
    FW_FAR: { p: [-160, 60, 260], p2: [-140, 58, 240], look: [0, 70, -30], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'FW_PARK', 0, 0, 'الليلة: صاروخ واحد', 'الألعاب النارية اتخترعت في الصين من أكتر من ألف سنة'],
    [8.0, 11.5, 'FW_UP', 0, 5, 'كل ليلة العدد بيتضاعف…', 'الأحمر من معدن السترونشيوم… والأخضر من الباريوم'],
    [11.5, 15.0, 'FW_FAR', 5, 9, 'السما كلها ألوان!', 'الأزرق من النحاس… وهو أصعب لون'],
    [15.0, 18.5, 'FW_SIDE', 9, 13, 'الدخان بيغطي المدينة.', ''],
    [18.5, 22.0, 'FW_UP', 13, 17, 'الليل بقى منور زي النهار!', ''],
    [22.0, 26.0, 'FW_FAR', 17, 20, 'محدش عارف ينام!', ''],
    [26.0, 30.0, 'FW_UP', 20, 20, 'أكتر من أكبر عرض في التاريخ!', 'أكبر عرض اتسجل: أكتر من ٨٠٠ ألف صاروخ'],
    [30.0, 38.0, 'FW_FAR', 20, 20, 'وكل ده بدأ بصاروخ واحد.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'صواريخ في الليلة',
  stats: d => {
    const s = [];
    if (d >= 9) s.push('ريحة بارود في الشارع');
    if (d >= 13) s.push('النجوم مش باينة');
    if (d >= 17) s.push('الكلاب والقطط مستخبية');
    return s;
  },
  ask: 'إيه أحلى لون ألعاب نارية في رأيك؟',
  askSub: 'قول في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: 0.5 }),
  init(C) {
    const { THREE } = C, R = C.rng(21);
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
      gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.25, 'rgba(255,255,255,0.8)'); gr.addColorStop(0.6, 'rgba(255,255,255,0.15)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
      g2.fillStyle = gr; g2.fillRect(0, 0, 64, 64); });
    const pg = new THREE.BufferGeometry();
    pg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NS * NP * 3), 3));
    pg.setAttribute('color', new THREE.BufferAttribute(new Float32Array(NS * NP * 3), 3));
    pts = new THREE.Points(pg, new THREE.PointsMaterial({ map: dot, size: 5, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    pts.frustumCulled = false; C.scene.add(pts);
    for (let i = 0; i < NS; i++) {
      const dirs = [];
      for (let k = 0; k < NP; k++) { const z = R() * 2 - 1, a = R() * 6.283, q = Math.sqrt(1 - z * z); dirs.push([q * Math.cos(a), z, q * Math.sin(a), 0.85 + 0.15 * R()]); }
      slots.push({ r: [R(), R(), R(), R(), R()], col: PAL[i % PAL.length], col2: PAL[(i * 3 + 2) % PAL.length], dirs });
    }
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, n = N(d);
    const act = Math.min(NS, Math.max(1, Math.round(n)));
    const glow = Math.min(1, Math.max(0, (d - 8) / 10)), smoke = Math.min(1, Math.max(0, (d - 7) / 9));
    C.sun.intensity = 0.05 + 0.5 * glow; C.hemi.intensity = 0.35 + 0.9 * glow;
    C.hemi.color.set(0x6f86c9).lerp(new THREE.Color(0xffc8e8), glow);
    const sky = new THREE.Color(0x070b1a).lerp(new THREE.Color(0x3a2550), glow);
    const fogc = sky.clone().lerp(new THREE.Color(0x8a7a90), smoke * 0.7);
    C.scene.background = sky; C.scene.fog.color.copy(fogc);
    C.scene.fog.near = 200 - 170 * smoke; C.scene.fog.far = 1800 - 1350 * smoke;
    stars.material.opacity = Math.max(0, 1 - glow * 1.6);
    const spread = Math.min(1, Math.log2(Math.max(1, n)) / 9);
    const big = 1 + 0.8 * Math.min(1, Math.max(0, (d - 7) / 10));
    pts.material.size = 5 + 2 * glow;
    const P = pts.geometry.attributes.position.array, Cc = pts.geometry.attributes.color.array;
    for (let i = 0; i < NS; i++) {
      const s = slots[i], r = s.r, T = 2.6 + 1.6 * r[0];
      const loc = ((t * (1 + 0.6 * glow) + r[1] * T) % T + T) % T, cyc = Math.floor((t * (1 + 0.6 * glow) + r[1] * T) / T);
      // a new place each cycle (pure function of the cycle number)
      const h1 = Math.sin((cyc + 1) * 12.9898 + i * 78.233) * 43758.5453, u = h1 - Math.floor(h1);
      const h2 = Math.sin((cyc + 1) * 39.346 + i * 11.135) * 24634.6345, v = h2 - Math.floor(h2);
      const cx = i === 0 ? -8 : -10 + (u - 0.5) * 320 * spread, cz = i === 0 ? 15 : -40 + (v - 0.5) * 200 * spread;
      const cy = (i === 0 ? 70 : 60 + 70 * r[2]) * (0.9 + 0.2 * v);
      const R0 = (26 + 16 * r[3]) * big, rise = 0.9;
      for (let k = 0; k < NP; k++) {
        const j = (i * NP + k) * 3;
        if (i >= act) { P[j + 1] = -999; continue; }
        const dk = s.dirs[k];
        if (loc < rise) {                       // the rocket climbing: a short bright trail
          const f = loc / rise, tr = k / NP;
          if (tr > 0.12) { P[j + 1] = -999; continue; }
          const y = cy * (f - tr * 0.6);
          P[j] = cx; P[j + 1] = Math.max(0, y); P[j + 2] = cz;
          const b = 0.55 * (1 - tr * 6); Cc[j] = b; Cc[j + 1] = 0.85 * b; Cc[j + 2] = 0.55 * b;
          continue;
        }
        const e = loc - rise, ex = 1 - Math.exp(-2.6 * e), rr = R0 * ex * dk[3];
        P[j] = cx + dk[0] * rr; P[j + 1] = cy + dk[1] * rr - 3.2 * e * e; P[j + 2] = cz + dk[2] * rr;
        const fade = Math.max(0, 1 - e / (T - rise)) ** 1.4, tw = 0.75 + 0.25 * Math.sin(t * 30 + k);
        const c = k % 3 === 0 ? s.col2 : s.col, b = fade * tw * (e < 0.08 ? 1.6 : 1);
        Cc[j] = c[0] * b; Cc[j + 1] = c[1] * b; Cc[j + 2] = c[2] * b;
      }
    }
    pts.geometry.attributes.position.needsUpdate = pts.geometry.attributes.color.needsUpdate = true;
  },
});
