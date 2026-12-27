// FS-V «لو عرض الدرونز اتضاعف كل ليلة؟» — a light show of 100 drones tonight, twice as many every night.
// Facts: in a drone light show every drone carries a bright coloured LED and flies to a point given by a computer, so
// together they draw pictures in the sky; Guinness World Records (Oct 2026): more than 70,000 drones flown at once in
// Texas, the largest drone light show so far.
import { makeEpisode, bigWords, clamp, seg } from './story.js';
import { SHOTS } from './shots.js';
import { stars, litWindows, glowTex, sky } from './aprkit.js';

let pts, starP, win, SH = [];
const M = 60000, N = d => 100 * Math.pow(2, d);
const STAGE_T = [4.3, 8.0, 11.5, 15.0, 18.5, 22.0, 26.0, 30.0];
function shapePts(C, draw, seed) {                       // sample M points inside a shape drawn on a 256x256 canvas
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#000'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#fff'; g.strokeStyle = '#fff'; draw(g);
  const im = g.getImageData(0, 0, 256, 256).data, cand = [];
  for (let y = 0; y < 256; y++) for (let x = 0; x < 256; x++) if (im[(y * 256 + x) * 4] > 128) cand.push([x, y]);
  const R = C.rng(seed), out = new Float32Array(M * 2);
  for (let i = 0; i < M; i++) { const p = cand[Math.floor(R() * cand.length)]; out[i * 2] = (p[0] + R() - 128) / 128; out[i * 2 + 1] = (128 - p[1] - R()) / 128; }
  return out;
}
const SHAPES = [
  g => { g.beginPath(); g.moveTo(128, 210); g.bezierCurveTo(-20, 110, 50, 10, 128, 70); g.bezierCurveTo(206, 10, 276, 110, 128, 210); g.fill(); },   // heart
  g => { g.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 48 : 118, a = -Math.PI / 2 + i * Math.PI / 5; g.lineTo(128 + r * Math.cos(a), 128 + r * Math.sin(a)); } g.fill(); }, // star
  g => { g.beginPath(); g.arc(128, 128, 62, 0, 6.3); g.fill(); g.lineWidth = 14; g.beginPath(); g.ellipse(128, 132, 122, 30, -0.25, 0, 6.3); g.stroke(); },     // planet with a ring
  g => { g.beginPath(); g.ellipse(110, 128, 82, 52, 0, 0, 6.3); g.fill(); g.beginPath(); g.moveTo(180, 128); g.lineTo(248, 70); g.lineTo(248, 186); g.fill(); g.fillStyle = '#000'; g.beginPath(); g.arc(66, 112, 10, 0, 6.3); g.fill(); }, // fish
  g => { g.fillRect(104, 60, 48, 120); g.beginPath(); g.moveTo(104, 60); g.lineTo(128, 6); g.lineTo(152, 60); g.fill(); g.beginPath(); g.moveTo(104, 140); g.lineTo(70, 200); g.lineTo(104, 180); g.fill(); g.beginPath(); g.moveTo(152, 140); g.lineTo(186, 200); g.lineTo(152, 180); g.fill(); g.beginPath(); g.moveTo(112, 182); g.lineTo(128, 250); g.lineTo(144, 182); g.fill(); }, // rocket
  g => { g.lineWidth = 16; g.beginPath(); g.arc(128, 128, 110, 0, 6.3); g.stroke(); g.beginPath(); g.arc(88, 100, 16, 0, 6.3); g.fill(); g.beginPath(); g.arc(168, 100, 16, 0, 6.3); g.fill(); g.beginPath(); g.arc(128, 135, 62, 0.2, Math.PI - 0.2); g.stroke(); }, // smile
];
const ORDER = [0, 1, 2, 3, 4, 5, 5, 5];                  // shape of each stage
export default makeEpisode({
  title: 'لو عرض الدرونز اتضاعف كل ليلة؟',
  hook: 'ده شكل السما بعد ١٤ ليلة!',
  end: 14, hookShot: 'DRW', sound: 'wind', reveal: 22.0,
  day: d => 'الليلة ' + bigWords(Math.floor(d + 1e-6)),
  shots: Object.assign({}, SHOTS, {
    DR1: { p: [-20, 2, 60], p2: [-16, 2, 56], look: [0, 110, -10], fov: 60 },
    DRP: { p: [60, 3, 90], p2: [50, 3, 84], look: [0, 120, -10], fov: 60 },
    DRUP: { p: [-10, 1.8, 60], p2: [2, 1.8, 56], look: [0, 190, -10], fov: 74 },
    DRW: { p: [-60, 40, 330], p2: [-40, 40, 310], look: [0, 150, -10], fov: 62 } }),
  stages: [
    [4.3, 8.0, 'DR1', 0, 0, 'الليلة: ١٠٠ درون فوق المدينة', 'في كل درون لمبة ملونة… والكمبيوتر بيحركهم مع بعض'],
    [8.0, 11.5, 'DRP', 0, 5, 'كل ليلة العدد بيتضاعف…', ''],
    [11.5, 15.0, 'DRUP', 5, 10, 'السما بقت شاشة!', ''],
    [15.0, 18.5, 'DRW', 10, 11, 'كسرنا رقم أكبر عرض في التاريخ!', 'الرقم القياسي ٢٠٢٦: أكتر من ٧٠ ألف درون'],
    [18.5, 22.0, 'DRUP', 11, 12, 'الرسمة أعلى من أطول برج في المدينة.', ''],
    [22.0, 26.0, 'DRW', 13, 14, 'قربنا من مليون درون!', ''],
    [26.0, 30.0, 'AER_LOW', 14, 14, 'ومحدش بيبص في موبايله.', ''],
    [30.0, 38.0, 'DRW', 14, 14, 'وكل ده بدأ بـ ١٠٠ درون.', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد الدرونز',
  stats: d => { const s = []; if (d >= 10) s.push('أكبر من الرقم القياسي'); if (d >= 12) s.push('الشوارع منورة من فوق'); return s; },
  ask: 'تحب الدرونز ترسم إيه؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: 0.6, walkSpeed: 0.3 }),
  init(C) {
    const { THREE } = C;
    SH = SHAPES.map((f, i) => shapePts(C, f, 40 + i));
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(M * 3), 3));
    g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(M * 3), 3));
    pts = new THREE.Points(g, new THREE.PointsMaterial({ map: glowTex(C, 'rgba(255,255,255,1)', 'rgba(255,255,255,0)', 64), size: 7, sizeAttenuation: false,
      vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }));
    pts.frustumCulled = false; C.scene.add(pts);
    starP = stars(C, 1800, 9); win = litWindows(C, 10);
  },
  update(C, st) {
    const { THREE } = C, t = st.t, d = st.d, n = Math.min(M, Math.round(N(d)));
    C.sun.intensity = 0.04; C.hemi.intensity = 0.45; C.hemi.color.set(0x7a8cd0);
    sky(C, new THREE.Color(0x0a0f24), 300, 2600); win.set(0.7);
    // which picture: hold the stage's shape, morph from the previous one in the first 1.2 s of the stage
    let si = STAGE_T.findIndex((x, i) => t >= x && (i === STAGE_T.length - 1 || t < STAGE_T[i + 1]));
    if (t < 4.3) si = 7;
    const A = SH[ORDER[Math.max(0, si - 1)]], B = SH[ORDER[Math.max(0, si)]], m = si <= 0 ? 1 : clamp(seg(t, STAGE_T[si], STAGE_T[si] + 1.2));
    const mm = m * m * (3 - 2 * m), W = Math.min(105, 30 + 8 * Math.log2(Math.max(1, N(d) / 100))), cy = 95 + W * 0.75;
    const P = pts.geometry.attributes.position.array, Cc = pts.geometry.attributes.color.array, col = new THREE.Color();
    for (let i = 0; i < M; i++) {
      if (i >= n) { P[i * 3 + 1] = -1e5; continue; }
      const x = A[i * 2] + (B[i * 2] - A[i * 2]) * mm, y = A[i * 2 + 1] + (B[i * 2 + 1] - A[i * 2 + 1]) * mm;
      P[i * 3] = x * W + 0.6 * Math.sin(t * 1.3 + i); P[i * 3 + 1] = cy + y * W + 0.6 * Math.cos(t * 1.1 + i * 0.7); P[i * 3 + 2] = -10;
      col.setHSL(((x + 1) * 0.35 + t * 0.05) % 1, 0.95, 0.62);
      const tw = (0.8 + 0.2 * Math.sin(t * 3 + i * 1.7)) * Math.min(1, Math.sqrt(5000 / Math.max(1, n)) * 1.1);
      Cc[i * 3] = col.r * tw; Cc[i * 3 + 1] = col.g * tw; Cc[i * 3 + 2] = col.b * tw;
    }
    pts.material.size = n < 400 ? 16 : n < 3000 ? 10 : n < 20000 ? 6 : 4;
    pts.geometry.attributes.position.needsUpdate = pts.geometry.attributes.color.needsUpdate = true;
    starP.material.opacity = 1;
  },
});
