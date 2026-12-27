// FS-V «لو الزرع المتسلق غطى مدينتك؟» — one kudzu vine starts by the kerb and climbs everything, ~30 cm a day.
// Facts: kudzu can grow up to about 30 cm (1 foot) a day in summer and smothers trees, poles and buildings; in the
// US South it is nicknamed "the vine that ate the South" (US National Park Service; USDA Forest Service).
import { makeEpisode, AR, ARN } from './story.js';
import { SHOTS } from './shots.js';
import { fill, canvasTex } from './mech.js';

let carpet;
const H = d => 0.3 * d;                                  // height reached (m)
export default makeEpisode({
  title: 'لو الزرع المتسلق غطى مدينتك؟',
  hook: 'ده شكل المدينة بعد سنة!',
  end: 365, hookShot: 'AER_MID', sound: 'birds', reveal: 22.0,
  day: d => 'اليوم ' + ARN(Math.floor(d + 1e-6)),
  shots: Object.assign({}, SHOTS, { SPROUT: { p: [-31, 1.0, 10.6], p2: [-30.4, 0.9, 10.2], look: [-27, 0.3, 9.6], fov: 50, wob: 0.03 } }),
  stages: [
    [4.3, 8.0, 'SPROUT', 0, 0, 'النهارده: نبتة صغيرة جنب الرصيف', 'النبات ده اسمه كودزو'],
    [8.0, 11.5, 'FACADE', 0, 30, 'بيطول لحد ٣٠ سم في اليوم!', 'في أمريكا اسمه «النبات اللي أكل الجنوب»'],
    [11.5, 15.0, 'ROAD', 30, 100, 'غطى العربيات اللي راكنة.', ''],
    [15.0, 18.5, 'FACADE', 100, 200, 'وصل للدور العاشر.', 'الدور الواحد حوالي ٣ متر'],
    [18.5, 22.0, 'AER_LOW', 200, 300, 'البيوت الصغيرة اختفت.', ''],
    [22.0, 26.0, 'AER_MID', 300, 365, 'المدينة بقت غابة خضرا!', ''],
    [26.0, 30.0, 'AER_HI', 365, 365, 'باقي ٣ أبراج بس طالعين من الخضرة.', ''],
    [30.0, 38.0, 'AER_MID', 365, 365, 'وكل ده من نبتة واحدة.', ''],
  ],
  num: d => H(d) < 1 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'طول النبات',
  stats: d => { const s = []; if (d >= 30) s.push('العربيات تحت الورق'); if (d >= 100) s.push('الشبابيك مقفولة بالورق'); if (d >= 200) s.push('الشوارع نفق أخضر'); return s; },
  ask: 'كنت هتقص الزرع ولا تسيبه؟',
  state: d => ({ people: d < 30 ? 1 : 0 }),
  init(C) {
    carpet = fill(C, { color: 0x3f8f3a, rough: 0.95, amp: 0.35, wl: 0.35, speed: 0.3,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#2e6b2a'; g.fillRect(0, 0, n, n); const R = C.rng(12);
        for (let i = 0; i < 700; i++) { g.fillStyle = ['#2e7d32', '#43a047', '#66bb6a', '#81c784', '#9ccc65'][i % 5]; g.beginPath(); g.ellipse(R() * n, R() * n, 6 + R() * 7, 4 + R() * 4, R() * 3, 0, 6.3); g.fill(); } }), rep: 300 });
  },
  update(C, st) {
    const h = H(st.d);
    for (const v of C.vines) {
      const vh = Math.min(v.h + 0.5, h);
      v.m.visible = vh > 0.3; v.m.scale.y = Math.max(0.001, vh); v.m.position.y = vh / 2;
      v.m.material.alphaMap.repeat.set(4, Math.max(1, vh / 3));
    }
    // a leafy carpet over the street, cars and park (never above 2.6 m)
    carpet.set(Math.min(h, 2.6) * (h > 0.15 ? 1 : 0), st.t);
    // the first sprout by the kerb
    if (!this._s) { const { THREE } = C; this._s = new THREE.Group();
      for (let k = 0; k < 9; k++) { const l = new THREE.Mesh(new THREE.SphereGeometry(0.06, 6, 4), new THREE.MeshStandardMaterial({ color: 0x5cb85c, flatShading: true }));
        l.scale.set(1.3, 0.35, 0.8); l.position.set(Math.cos(k) * 0.08, 0.05 + k * 0.045, Math.sin(k * 1.7) * 0.06); this._s.add(l); }
      const st0 = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.012, 0.45, 5), new THREE.MeshStandardMaterial({ color: 0x6b8e23 })); st0.position.y = 0.22; this._s.add(st0);
      this._s.position.set(-27, 0.3, 9.6); C.scene.add(this._s); }
    this._s.visible = h < 2;
  },
});
