// FS-V «لو بكتيرة واحدة فضلت تتضاعف كل ٢٠ دقيقة؟» — one E. coli cell, ideal food, never stops dividing.
// Facts: in the lab E. coli can divide about every 20 minutes; a cell is ~1 µm³ (~1 picogram). After ~2 days (144
// doublings) the colony would outweigh the Earth (6 x 10^24 kg) — in reality food and space run out long before.
import { makeEpisode, AR, bigWords } from './story.js';
import { SHOTS } from './shots.js';
import { fill } from './mech.js';

let slime, blob;
const n = h => h * 3;                                   // doublings after h hours
const vol = h => Math.pow(2, n(h)) * 1e-18;            // m³
const cityH = h => vol(h) / 270000;                    // spread over the city (m)
const BX = -50, BZ = 9.6;                               // the drop starts on the sidewalk
const kgOf = h => Math.pow(2, Math.floor(n(h) + 1e-6)) * 1e-15;      // ~1 picogram per cell
const wt = kg => kg < 1e-3 ? 'أقل من جرام' : kg < 1 ? AR(Math.round(kg * 1000)) + ' جرام' : kg < 1000 ? AR(Math.round(kg)) + ' كيلو' : bigWords(kg / 1000) + ' طن';
const fmt = h => (h < 1 ? AR(Math.round(h * 60)) + ' دقيقة' : AR(Math.floor(h + 1e-6)) + ' ساعة');
export default makeEpisode({
  title: 'لو بكتيرة واحدة فضلت تتضاعف كل ٢٠ دقيقة؟',
  hook: 'ده شكل المدينة بعد ٢٨ ساعة!',
  end: 28.3, hookShot: 'AER_MID', reveal: 22.0, sound: 'water',
  shots: Object.assign({}, SHOTS, { DROP: { p: [-51.2, 0.55, 11.2], p2: [-51.1, 0.5, 11.0], look: [-50, 0.32, 9.6], fov: 50, wob: 0.03 } }),
  stages: [
    [4.3, 8.0, 'DROP', 0, 0, 'النهارده: بكتيرة واحدة… مش شايفها', 'بكتيريا إي كولاي بتنقسم كل ٢٠ دقيقة في المعمل'],
    [8.0, 11.5, 'DROP', 0, 18, 'بعد ١٨ ساعة: لسه نقطة صغيرة.', ''],
    [11.5, 15.0, 'DROP', 18, 23, 'وفجأة… بقت كورة!', 'كل ٢٠ دقيقة الحجم بيتضاعف'],
    [15.0, 18.5, 'ROAD', 23, 25.5, 'البكتيريا ملت الشارع!', ''],
    [18.5, 22.0, 'AER_LOW', 25.5, 27, 'المدينة بتغرق في جيلي أخضر.', ''],
    [22.0, 26.0, 'AER_MID', 27, 28.3, 'في ساعة واحدة عدت العمارات!', ''],
    [26.0, 30.0, 'AER_MID', 28.3, 28.3, 'وبعد يومين: أتقل من كوكب الأرض!', 'في الحقيقة الأكل بيخلص… فبتقف'],
    [30.0, 38.0, 'AER_MID', 28.3, 28.3, 'اغسل إيدك كويس!', ''],
  ],
  day: h => h < 0.01 ? 'الساعة ٠' : 'بعد ' + fmt(h),
  num: h => wt(kgOf(h)),
  lbl: 'وزن البكتيريا',
  stats: h => { const s = []; const c = cityH(h), N = Math.pow(2, Math.floor(n(h) + 1e-6));
    s.push('عددها: ' + (N < 1e12 ? bigWords(N) : 'أكتر من عدد النجوم في المجرة'));
    s.push(c > 0.01 ? 'ارتفاعها: ' + (c < 1 ? AR(Math.round(c * 100)) + ' سم' : AR(Math.round(c)) + ' م') : 'لسه مش باينة');
    if (h >= 23) s.push('الشارع مقفول'); return s; },
  ask: 'بتغسل إيدك كام مرة في اليوم؟',
  state: (h, t) => {
    const o = { people: h < 22 ? 1 : 0, walkSpeed: h > 20 ? 2.2 : 1 };
    if (t >= 4.3 && t < 15.0) { const r = Math.cbrt(vol(h) / (2 / 3 * Math.PI)), D = 1.0 + 3.2 * r;
      o.shot = { p: [BX - 0.6 * D, 0.3 + 0.45 * D, BZ + D], look: [BX, 0.3 + 0.3 * r, BZ], fov: 50, wob: Math.min(1, 0.03 + r * 0.2) }; o.k = 0; }
    return o; },
  init(C) {
    const { THREE } = C;
    C.camera.near = 0.02;
    slime = fill(C, { color: 0x3fbf3f, crest: 0xb6ff6a, rough: 0.2, physical: true, amp: 0.35, wl: 0.08, speed: 0.5,
      mat: { clearcoat: 1, clearcoatRoughness: 0.1, transmission: 0, emissive: 0x0d3a0d, emissiveIntensity: 0.5 } });
    blob = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 28), new THREE.MeshPhysicalMaterial({ color: 0x46d146, roughness: 0.15, clearcoat: 1, emissive: 0x0f4a0f, emissiveIntensity: 0.5 }));
    blob.castShadow = true; C.scene.add(blob);
  },
  update(C, st) {
    const h = st.d, v = vol(h), r = Math.cbrt(v / (2 / 3 * Math.PI));   // a half-dome sitting on the pavement
    const ch = cityH(h);
    blob.visible = r > 0.0008 && ch < 0.5; blob.scale.set(r, r * (0.8 + 0.05 * Math.sin(st.t * 3)), r); blob.position.set(BX, 0.3, BZ);
    slime.set(ch > 0.02 ? ch + 0.1 : 0, st.t);
  },
});
