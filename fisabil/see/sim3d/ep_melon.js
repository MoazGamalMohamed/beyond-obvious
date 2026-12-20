// FS-V «لو بطيخة حجمها اتضاعف كل يوم؟» — one 8 kg watermelon in the park doubles its volume every day.
// Facts: heaviest watermelon on record 159 kg (Chris Kent, USA, 2013, Guinness World Records); watermelon is
// about 92 % water (USDA). Day 28: 8 kg x 2^28 = 2.1 million t / 8.2 billion people = ~0.26 kg each. Doubling the volume makes the diameter 1.26 times bigger each day.
import { makeEpisode, AR, ARN, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex } from './mech.js';

let melon, slice;
const D0 = 0.25, X = -20, Z = 42;                    // start diameter (m) and spot in the park
const Dm = d => D0 * Math.cbrt(Math.pow(2, d));
const KG = d => 8 * Math.pow(2, d);
const fmt = v => v < 1 ? AR(Math.round(v * 100)) + ' سم' : AR(+v.toFixed(v < 10 ? 1 : 0)) + ' م';
function melonShot(d) {
  const r = Dm(d) / 2;
  return { p: [X - 2.2 * r - 1.6, 0.9 * r + 1.4, Z + 3.2 * r + 3], look: [X, r * 0.9, Z - r * 0.2], fov: 55 };
}
export default makeEpisode({
  title: 'لو بطيخة حجمها اتضاعف كل يوم؟',
  hook: 'ده شكل الجنينة بعد ٢٨ يوم!',
  end: 28, hookShot: 'HOOK', sound: 'birds', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { HOOK: { p: [-260, 120, 300], p2: [-245, 115, 285], look: [-20, 70, 20], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'M', 0, 0, 'النهارده: بطيخة عادية ٨ كيلو', 'أتقل بطيخة اتسجلت: ١٥٩ كيلو'],
    [8.0, 11.5, 'M', 0, 5, 'كل يوم حجمها بيتضاعف…', 'البطيخ حوالي ٩٢٪ مية'],
    [11.5, 15.0, 'M', 5, 9, 'كسرت الرقم القياسي… وبقت قد العربية!', 'العربية طولها ٤ م'],
    [15.0, 18.5, 'M', 9, 15, 'دهست الشجر!', ''],
    [18.5, 22.0, 'M', 15, 21, 'بقت أعلى من العمارات.', ''],
    [22.0, 26.0, 'M', 21, 26, 'بطيخة قد جبل!', ''],
    [26.0, 30.0, 'HOOK', 26, 28, 'وكل واحد على الأرض ياخد منها حتة!', 'حوالي ربع كيلو لكل واحد'],
    [30.0, 38.0, 'HOOK', 28, 28, 'مين هيقطعها؟', ''],
  ],
  num: d => fmt(Dm(d)),
  lbl: 'طول البطيخة',
  stats: d => {
    const kg = KG(d), s = ['وزنها: ' + (kg < 1000 ? ARN(kg) + ' كيلو' : bigWords(kg / 1000) + ' طن')];
    if (d >= 4.3) s.push('أتقل من الرقم القياسي');
    if (d >= 12) s.push('الجنينة اتقفلت');
    return s;
  },
  ask: 'تكفي كام واحد في رأيك؟',
  state: (d, t) => { const o = { people: d < 10 ? 1 : 0.3 }; if (t >= 3.0 && t < 26.0) { o.shot = melonShot(d); o.k = 0; } return o; },
  init(C) {
    const { THREE } = C;
    const tex = canvasTex(C, 512, (g, n) => {
      g.fillStyle = '#2e8b3a'; g.fillRect(0, 0, n, n);
      for (let i = 0; i < 16; i++) { const x = i * n / 16; g.fillStyle = '#145a22'; g.beginPath(); g.moveTo(x, 0);
        for (let y = 0; y <= n; y += 16) g.lineTo(x + 10 * Math.sin(y * 0.05 + i) + 6, y);
        for (let y = n; y >= 0; y -= 16) g.lineTo(x + 10 * Math.sin(y * 0.05 + i) + 18 + 5 * Math.sin(y * 0.13), y); g.fill(); }
      const R = C.rng(4); for (let i = 0; i < 600; i++) { g.fillStyle = 'rgba(190,230,150,0.15)'; g.fillRect(R() * n, R() * n, 3, 3); }
    });
    tex.colorSpace = THREE.SRGBColorSpace;
    melon = new THREE.Mesh(new THREE.SphereGeometry(0.5, 64, 40), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.35 }));
    melon.castShadow = true; melon.receiveShadow = true; C.scene.add(melon);
    // a yellow ground spot where it lies
    slice = new THREE.Mesh(new THREE.CircleGeometry(0.5, 32), new THREE.MeshStandardMaterial({ color: 0xe8d36a, roughness: 1 }));
    slice.rotation.x = -Math.PI / 2; C.scene.add(slice);
  },
  update(C, st) {
    const dm = Dm(st.d);
    melon.scale.set(dm * 1.18, dm * 0.95, dm); melon.position.set(X, dm * 0.47, Z); melon.rotation.y = 0.3;
    slice.scale.setScalar(dm * 0.7); slice.position.set(X, 0.04, Z);
    // trees and people under the melon are crushed (hidden)
    for (const tr of C.trees) { const p = tr.g.position; if (Math.hypot((p.x - X) / 1.18, p.z - Z) < dm * 0.55) tr.g.visible = false; }
  },
});
