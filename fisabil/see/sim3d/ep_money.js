// FS-V «لو السما مطرت فلوس؟» — banknotes rain on the city; the layer rises 25 cm a day, and prices climb.
// Facts: in 2008 Zimbabwe printed a 100-trillion-dollar note (Smithsonian NMAH) while prices roughly doubled every
// day at the peak; in Germany's 1923 hyperinflation banknotes were worth less than paper and were used as wallpaper
// and toys. Lesson: printing more money does not make anyone richer, prices rise instead.
// Price of a sandwich in the episode: 10 x 2^(d/2) (illustrative; no real currency named).
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { fill, rain, loose, canvasTex, merged } from './mech.js';

let pile, drops = [], tops = [];
const H = d => 0.25 * d;
const PRICE = d => 10 * Math.pow(2, d / 2);
const FLAV = [[0x9fd8a0, 0], [0xf2b8c6, 0], [0xa9c8f2, 0], [0xf2dc9a, 0]];
export default makeEpisode({
  title: 'لو السما مطرت فلوس؟',
  hook: 'ده شكل المدينة بعد ٦٠ يوم!',
  end: 60, hookShot: 'AER_LOW', shots: SHOTS, sound: 'rain', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: يوم عادي', 'سنة ٢٠٠٨ زيمبابوي طبعت ورقة بـ ١٠٠ تريليون دولار!'],
    [8.0, 11.5, 'STREET', 0, 1.5, 'السما بتمطر فلوس!', 'الناس بتلم بالشنط'],
    [11.5, 15.0, 'ROAD', 1.5, 6, 'الكل بقى مليونير…', 'بس الأسعار بدأت تزيد'],
    [15.0, 18.5, 'FACADE', 6, 20, 'الفلوس بتعلى في الشوارع.', 'الدور الواحد ٣ م'],
    [18.5, 22.0, 'AER_LOW', 20, 35, 'وسعر الساندوتش بقى بالآلاف!', 'في زيمبابوي الأسعار كانت بتتضاعف كل يوم تقريبًا'],
    [22.0, 26.0, 'AER_MID', 35, 50, 'الناس بتورق الحيطان بالفلوس.', 'ده حصل فعلًا في ألمانيا سنة ١٩٢٣'],
    [26.0, 30.0, 'AER_MID', 50, 60, 'الفلوس بقت أرخص من الورق!', ''],
    [30.0, 38.0, 'AER_LOW', 60, 60, 'قيمة الفلوس في إنها قليلة.', ''],
  ],
  num: d => H(d) < 0.995 ? AR(Math.round(H(d) * 100)) + ' سم' : AR(Math.floor(H(d) + 1e-6)) + ' م',
  lbl: 'ارتفاع الفلوس',
  stats: d => ['سعر الساندوتش: ' + bigWords(Math.round(PRICE(d))), d < 1 ? 'الناس بتلم فلوس' : 'الطرق مقفولة'],
  ask: 'لو السما مطرت فلوس… هتشتري إيه الأول؟',
  state: d => ({ people: d < 1 ? 1 : 0, walkSpeed: d > 0.1 ? 1.6 : 1 }),
  init(C) {
    const { THREE } = C, CONE = 0xd99a4e, CD = 0xa86b2d;
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.55, emissive: 0x221510, emissiveIntensity: 0.35, flatShading: true });
    // a banknote ~15 x 7 cm (drawn x2.6 like the other rains), printed on both faces
    const bearGeo = new THREE.BoxGeometry(0.15, 0.0015, 0.066);
    const note = canvasTex(C, 256, (g, n) => { g.fillStyle = '#f4f1e6'; g.fillRect(0, 0, n, n);
      g.strokeStyle = '#3d5a40'; g.lineWidth = 10; g.strokeRect(8, 8, n - 16, n - 16);
      g.fillStyle = '#6f8f72'; g.beginPath(); g.arc(n / 2, n / 2, n * 0.22, 0, 6.3); g.fill();
      g.fillStyle = '#3d5a40'; g.font = 'bold 54px sans-serif'; g.fillText('100', 20, 70); g.fillText('100', n - 110, n - 30); });
    note.colorSpace = THREE.SRGBColorSpace;
    FLAV.forEach(([c], i) => {
      const m = new THREE.MeshStandardMaterial({ color: c, map: note, roughness: 0.8, side: THREE.DoubleSide });
      drops.push(rain(C, { N: 170, box: 40, height: 40, speed: 8, size: 2.6, geo: bearGeo, mat: m, seed: 40 + i }));
      tops.push(loose(C, { N: 380, geo: bearGeo, mat: m, seed: 60 + i, size: 2.4, bob: 0.005, spin: 0.15 }));
    });
    pile = fill(C, { color: 0xffffff, rough: 0.55, amp: 0.12, wl: 0.5, speed: 0.2,
      tex: () => canvasTex(C, 256, (g, n) => { g.fillStyle = '#7e9a7e'; g.fillRect(0, 0, n, n); const R = C.rng(12);
        const cols = ['#9fd8a0', '#f2b8c6', '#a9c8f2', '#f2dc9a'];
        for (let i = 0; i < 120; i++) { const x = R() * n, y = R() * n, a = R() * 3.14;
          g.save(); g.translate(x, y); g.rotate(a);
          g.fillStyle = 'rgba(0,0,0,0.2)'; g.fillRect(-15, -5, 32, 15);
          g.fillStyle = cols[i % 4]; g.fillRect(-16, -7, 32, 14);
          g.strokeStyle = 'rgba(40,60,40,0.6)'; g.lineWidth = 1.5; g.strokeRect(-14, -5, 28, 10);
          g.fillStyle = 'rgba(40,60,40,0.5)'; g.beginPath(); g.arc(0, 0, 3.5, 0, 6.3); g.fill(); g.restore(); }
        }), rep: 150 });
    pile.mesh.material.map.anisotropy = C.renderer.capabilities.getMaxAnisotropy();
  },
  update(C, st) {
    const h = H(st.d);
    pile.set(h > 0.03 ? h + 0.08 : 0, st.t);
    drops.forEach(r => r.set(st.d < 0.005 ? 0 : 0.7, st.t, h, 1));
    tops.forEach(r => r.set(h + 0.12, st.t, h > 0.03));
  },
});
