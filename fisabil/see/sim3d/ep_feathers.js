// FS-V «لو السما مطرت ريش؟» — feathers fall on the city; the soft layer grows 50 cm a day.
// Facts: a big raindrop falls at about 9 m/s; a feather only about 0.5-1 m/s because air drag is large for its tiny
// weight (terminal velocity); a typical body feather weighs well under 1 gram; on the Moon, with no air, astronaut
// David Scott dropped a hammer and a feather and they landed together (Apollo 15, 1971, NASA).
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex } from './mech.js';

let pile, drops, top, wet;
const H = d => 0.5 * d;
function featherTex(C, col) {
  return canvasTex(C, 128, (g, n) => {
    g.clearRect(0, 0, n, n); g.translate(n / 2, n / 2); g.rotate(-0.5);
    g.fillStyle = col; g.beginPath(); g.ellipse(0, -6, 18, 52, 0, 0, 6.3); g.fill();
    g.strokeStyle = 'rgba(0,0,0,0.12)'; g.lineWidth = 1; for (let k = -40; k < 40; k += 5) { g.beginPath(); g.moveTo(0, k); g.lineTo(-17, k - 8); g.moveTo(0, k); g.lineTo(17, k - 8); g.stroke(); }
    g.strokeStyle = '#d8cbb0'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, -58); g.lineTo(0, 60); g.stroke();
  });
}
export default makeEpisode({
  title: 'لو السما مطرت ريش؟',
  hook: 'ده شكل المدينة بعد ٤٠ يوم!',
  end: 40, hookShot: 'AER_LOW', shots: SHOTS, sound: 'wind', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'نقطة المطر بتقع حوالي ٩ متر في الثانية'],
    [8.0, 11.5, 'STREET', 0, 1, 'السما بتمطر ريش!', 'الريشة بتقع أبطأ ١٠ مرات… الهوا بيشيلها'],
    [11.5, 15.0, 'ROAD', 1, 12, 'الريش بيغطي العربيات.', ''],
    [15.0, 18.5, 'FACADE', 12, 24, 'الريش وصل الدور التاني.', 'الدور الواحد حوالي ٣ متر'],
    [18.5, 22.0, 'AER_LOW', 24, 32, 'المدينة بقت مخدة عملاقة!', 'على القمر الريشة والشاكوش بيقعوا مع بعض'],
    [22.0, 26.0, 'AER_MID', 32, 40, 'بحر ناعم ملون.', 'عشان مفيش هوا يشيل الريشة'],
    [26.0, 30.0, 'FACADE', 40, 40, 'والريش لسه بينزل… على مهله.', ''],
    [30.0, 38.0, 'AER_LOW', 40, 40, 'وكل ريشة وزنها أقل من جرام.', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الريش في الشارع',
  stats: d => { const s = [d < 1 ? 'الناس بتلم ريش' : 'الناس طلعت فوق']; if (d >= 2) s.push('العربيات واقفة'); if (d >= 24) s.push('كل حاجة ناعمة'); return s; },
  ask: 'تنط من الدور الكام على الريش؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: 0.8 }),
  init(C) {
    const { THREE } = C, cols = ['#ffffff', '#ff8fb8', '#7fcbff', '#ffd84d', '#b08cff', '#7de3a6'];
    const geo = new THREE.PlaneGeometry(0.12, 0.12);
    const mats = cols.map(c => new THREE.MeshLambertMaterial({ map: featherTex(C, c), transparent: true, alphaTest: 0.3, side: THREE.DoubleSide, emissive: new THREE.Color(c), emissiveIntensity: 0.45 }));
    drops = mats.map((m, i) => rain(C, { N: 300, box: 40, height: 30, speed: 0.9, size: 7, geo, mat: m, seed: 50 + i }));
    top = mats.map((m, i) => loose(C, { N: 500, geo, mat: m, size: 2.2, bob: 0.02, spin: 0.3, seed: 70 + i }));
    pile = fill(C, { color: 0xffffff, rough: 0.95, amp: 0.15, wl: 0.25, speed: 0.3,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#f6dce8'; g.fillRect(0, 0, n, n); const R = C.rng(21);
        for (let i = 0; i < 520; i++) { const x = R() * n, y = R() * n; g.save(); g.translate(x, y); g.rotate(R() * 6.3);
          g.fillStyle = cols[i % cols.length]; g.beginPath(); g.ellipse(0, 0, 6, 17, 0, 0, 6.3); g.fill();
          g.strokeStyle = 'rgba(150,130,100,0.5)'; g.lineWidth = 1; g.beginPath(); g.moveTo(0, -15); g.lineTo(0, 15); g.stroke(); g.restore(); } }), rep: 260 });
    // a few raindrops in the first stage for comparison (fast streaks)
    wet = rain(C, { N: 500, box: 40, height: 30, speed: 9, size: 1, geo: new THREE.CylinderGeometry(0.01, 0.01, 0.5, 4), mat: new THREE.MeshBasicMaterial({ color: 0xa9d6ff, transparent: true, opacity: 0.6 }), noSpin: true, seed: 90 });
  },
  update(C, st) {
    const h = H(st.d), rainy = st.t >= 4.3 && st.t < 8.0;
    pile.set(h > 0.03 ? h + 0.05 : 0, st.t);
    for (const r of drops) r.set(st.d < 0.005 ? 0 : 0.9, st.t, h, 1);
    for (const l of top) l.set(h + 0.02, st.t, h > 0.05);
    wet.set(rainy ? 0.8 : 0, st.t, 0, 1);
  },
});
