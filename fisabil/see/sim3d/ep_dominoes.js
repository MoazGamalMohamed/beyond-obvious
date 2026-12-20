// FS-V «لو كل يوم زودنا دومينو أكبر مرة ونص؟» — every day one more domino, 1.5x taller than the one before.
// Physics: a falling domino can topple one up to ~1.5x its own size (L. Whitehead, Am. J. Phys. 51, 182 (1983));
// starting from a 5 mm domino, the 29th domino (5 mm x 1.5^28 ~ 430 m) is taller than the Empire State Building
// (381 m to the roof) — S. Morris (Univ. of Toronto), Smithsonian Magazine.
// Domino n (n = 0..28) has height h_n = 5 mm x 1.5^n; it appears on day n. Comparisons: rice grain ~6 mm; door ~2 m;
// floor ~3 m; Great Pyramid ~138 m today.
import { makeEpisode, AR, ARN } from './story.js';
import { SHOTS } from './shots.js';

const N = 29, H0 = 0.005, G = 1.5, Z = 42, X0 = -260;
const h = n => H0 * Math.pow(G, n);
const XS = [X0];
for (let i = 1; i < N; i++) XS.push(XS[i - 1] + 0.085 * h(i - 1) + 0.55 * h(i - 1) + 0.085 * h(i));
const xAt = d => { const n = Math.min(N - 2, Math.floor(d)), f = d - n; return XS[n] + f * (XS[n + 1] - XS[n]); };
const fmt = x => x < 0.01 ? AR(Math.round(x * 1000)) + ' مم' : x < 1 ? AR(Math.round(x * 100)) + ' سم' : x < 10 ? AR(Math.round(x * 10) / 10) + ' م' : ARN(x) + ' م';
const nOf = d => Math.min(N - 1, Math.floor(d + 1e-6));
function dShot(d, t) {
  const s = h(Math.min(d, N - 1)), x = xAt(Math.min(d, N - 1)), sw = 0.05 * s * Math.sin(t * 0.4);
  return { p: [x - 1.5 * s + sw, 0.75 * s + 0.0305, Z + 2.0 * s], look: [x - 0.3 * s, 0.42 * s + 0.0305, Z], fov: 55, wob: Math.min(0.2, s * 0.3) };
}
const TOP = 30.3;                                     // the push: domino 0 starts falling here
const tFall = i => TOP + 1.9 * Math.pow(i / (N - 1), 0.8);   // wave travels down the chain (time-lapse)
let doms = [], rice;
export default makeEpisode({
  title: 'لو كل يوم زودنا دومينو أكبر مرة ونص؟',
  hook: 'ده شكل الدومينو بعد ٢٨ يوم!',
  end: N - 1, hookShot: 'HOOK', sound: 'city', reveal: 22.0,
  shots: Object.assign({}, SHOTS, {
    HOOK: Object.assign(dShot(N - 1, 0), { p2: dShot(N - 1, 3).p }),
    FALL: { p: [XS[N - 1] - 700, 360, Z + 760], p2: [XS[N - 1] - 640, 330, Z + 700], look: [XS[N - 1] - 60, 160, Z], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'D', 0, 0, 'النهارده: دومينو طولها ٥ مم', 'قد حبة الرز'],
    [8.0, 11.5, 'D', 0, 8, 'كل يوم دومينو أكبر مرة ونص', 'الدومينو تقدر توقع واحدة أكبر منها مرة ونص'],
    [11.5, 15.0, 'D', 8, 15, 'بتكبر بسرعة رهيبة!', 'تجربة حقيقية: لورن وايتهيد، ١٩٨٣'],
    [15.0, 18.5, 'D', 15, 19, 'أعلى من باب البيت!', 'الباب حوالي ٢ م'],
    [18.5, 22.0, 'D', 19, 23, 'أعلى من ٣ أدوار!', 'الدور الواحد ٣ م'],
    [22.0, 26.0, 'D', 23, 26, 'أعلى من عمارة ١٥ دور!', ''],
    [26.0, 30.0, 'D', 26, 28, 'أعلى من الهرم الأكبر!', 'الهرم الأكبر حوالي ١٣٨ م'],
    [30.0, 38.0, 'FALL', 28, 28, 'رقم ٢٩ توقع ناطحة سحاب!', 'إمباير ستيت ٣٨١ م'],
  ],
  num: d => fmt(h(nOf(d))),
  lbl: 'طول آخر دومينو',
  stats: d => {
    const s = ['عدد القطع: ' + AR(nOf(d) + 1)];
    if (d >= 1) s.push('كل واحدة مرة ونص اللي قبلها');
    return s;
  },
  ask: 'كام دومينو توصل للقمر؟',
  state: (d, t) => {
    const o = { walkSpeed: 1, people: 0 };
    if (t >= 4.3 && t < 30.0) { o.shot = dShot(d, t); o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C;
    const tex = (() => {
      const cv = document.createElement('canvas'); cv.width = 128; cv.height = 256; const g = cv.getContext('2d');
      g.fillStyle = '#ffffff'; g.fillRect(0, 0, 128, 256);
      g.fillStyle = 'rgba(0,0,0,0.55)'; g.fillRect(14, 126, 100, 5);
      const pip = (x, y) => { g.beginPath(); g.arc(x, y, 11, 0, 6.3); g.fill(); };
      g.fillStyle = 'rgba(255,255,255,1)';
      g.fillStyle = '#20232a'; [[34, 34], [94, 34], [64, 64], [34, 94], [94, 94], [34, 162], [94, 162], [34, 222], [94, 222], [64, 192]].forEach(([x, y]) => pip(x, y));
      const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
    })();
    const COLS = [0xff4d4d, 0xffc93c, 0x3ddc84, 0x3fa7ff, 0xb46bff, 0xff8a3d, 0xff6fb5];
    const geo = new THREE.BoxGeometry(0.17, 1, 0.5);   // thickness (x) : height : width, unit height
    for (let i = 0; i < N; i++) {
      const piv = new THREE.Group(), m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: COLS[i % COLS.length], map: tex, roughness: 0.35, emissive: COLS[i % COLS.length], emissiveIntensity: 0.12 }));
      m.position.set(-0.085, 0.5, 0); m.castShadow = true; m.receiveShadow = true; piv.add(m);
      piv.position.set(XS[i] + 0.085 * h(i), 0.0305, Z); piv.scale.setScalar(h(i)); C.scene.add(piv); doms.push(piv);
    }
    rice = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), new THREE.MeshStandardMaterial({ color: 0xfaf6ea, roughness: 0.5 }));
    rice.scale.set(0.003, 0.0012, 0.0012); rice.position.set(XS[0] + 0.002, 0.0315, Z - 0.007); rice.rotation.y = 0.6; C.scene.add(rice);
  },
  update(C, st) {
    const { d, t } = st;
    doms.forEach((g, i) => {
      const k = Math.min(1, Math.max(0, (d - i + 0.35) / 0.35));            // grows in on its day
      g.visible = k > 0; g.scale.setScalar(h(i) * (0.2 + 0.8 * k));
      const a = Math.min(1, Math.max(0, (t - tFall(i)) / (0.2 + 1.0 * Math.sqrt(i / (N - 1)))));
      const end = i < N - 1 ? Math.asin(0.55 * h(i) / h(i)) : 1.45;          // leans on the next one; the last falls flat
      g.rotation.z = -end * a * a;
    });
    rice.visible = d < 3;
    const s = h(Math.min(d, N - 1));
    C.camera.near = Math.max(0.0008, Math.min(0.5, s * 0.08)); C.camera.far = Math.max(3000, s * 12); C.camera.updateProjectionMatrix();
    C.scene.fog.near = Math.max(C.scene.fog.near, s * 1.5); C.scene.fog.far = Math.max(C.scene.fog.far, s * 4);
  },
});
