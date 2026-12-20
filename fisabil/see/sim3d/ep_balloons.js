// FS-V «لو بالونات كل عربية اتضاعفت كل يوم؟» — day 0: one helium balloon tied to every car; the number doubles daily.
// Facts: a 28 cm party helium balloon lifts about 10 g; a car ~1.5 t -> ~150,000 balloons (2^17.2, day ~17).
// 2 July 1982: Larry Walters flew a lawn chair on ~45 weather balloons to about 4.8 km (16,000 ft).
import { makeEpisode, AR, ARN, bigWords } from './story.js';
import { SHOTS } from './shots.js';

let bal, str, bS = [];
const PER = 220, LIFT_D = Math.log2(150000);          // balloons drawn per car, day the cars lift off (~17.2)
const COLS = [0xff3b3b, 0xffd60a, 0x2ec4f1, 0x37d67a, 0xff7ad9, 0xff9f1c, 0x9b5de5, 0xffffff];
const N = d => Math.pow(2, d);
const rise = d => d <= LIFT_D ? 0 : 10 * Math.pow(d - LIFT_D, 1.4);      // car altitude (m)
const HERO = 6;
const carK = k => 0.7 + 0.6 * ((k * 0.37) % 1);          // each car flies at its own height                                        // the car the camera follows
function follow(C, d, t, back = 16, up = 6) {
  const c = C.cars[HERO].position, y = rise(d) * carK(HERO), R0 = Math.cbrt(N(d)) * 0.1;
  back += 3.2 * R0; up += 0.6 * R0;
  return { p: [c.x - back * 0.8, y + up + back * 0.25, c.z + back], look: [c.x, y + 2 + 0.8 * R0, c.z], fov: 55 };
}
export default makeEpisode({
  title: 'لو بالونات كل عربية اتضاعفت كل يوم؟',
  hook: 'ده شكل الشارع بعد ٢٤ يوم!',
  end: 24, hookShot: 'HOOK', sound: 'wind', reveal: 18.5,
  shots: Object.assign({}, SHOTS, { HOOK: { p: [-212, 114, 36], p2: [-207, 115, 32], look: [-170, 132, -3], fov: 58 } }),
  stages: [
    [4.3, 8.0, 'F', 0, 0, 'النهارده: بالونة واحدة في كل عربية', 'بالونة الهيليوم بتشيل حوالي ١٠ جرام بس'],
    [8.0, 11.5, 'F', 0, 9, 'كل يوم عدد البالونات بيتضاعف…', ''],
    [11.5, 15.0, 'F', 9, 15, 'آلاف البالونات… والعربية لسه واقفة!', 'العربية وزنها حوالي ١٫٥ طن'],
    [15.0, 18.5, 'F', 15, 17.3, 'العربية بدأت تخف…', 'محتاج ١٥٠ ألف بالونة عشان ترفع عربية'],
    [18.5, 22.0, 'F', 17.3, 19.5, 'العربيات طارت!', ''],
    [22.0, 26.0, 'F', 19.5, 22, 'زحمة في السما!', 'سنة ١٩٨٢: راجل طار بكرسي و٤٥ بالونة لحد ٤٫٨ كم'],
    [26.0, 30.0, 'HOOK', 22, 24, 'والمرور بقى فوق العمارات.', ''],
    [30.0, 38.0, 'HOOK', 24, 24, 'ومحدش عارف يركن!', ''],
  ],
  num: d => bigWords(Math.round(N(d))),
  lbl: 'عدد البالونات في كل عربية',
  stats: d => {
    const kg = N(d) * 0.01, s = [];
    s.push('بتشيل: ' + (kg < 1 ? AR(Math.round(kg * 1000)) + ' جرام' : kg < 1500 ? ARN(kg) + ' كيلو' : 'أكتر من العربية!'));
    s.push('وزن العربية: ١٬٥٠٠ كيلو');
    if (d > LIFT_D) s.push('العربية على ارتفاع ' + ARN(rise(d) * carK(HERO)) + ' م');
    return s;
  },
  ask: 'كنت هتطير لحد فين؟',
  state: (d, t) => {
    const o = { people: 0.6 };
    if (t >= 3.0 && t < 26.0 && window.C) { o.shot = follow(window.C, d, t, 14 + 6 * Math.min(1, d / 15), 4); o.k = 0; }
    return o;
  },
  init(C) {
    const { THREE } = C, R = C.rng(5), c = new THREE.Color();
    const n = C.cars.length * PER;
    bal = new THREE.InstancedMesh(new THREE.SphereGeometry(0.14, 10, 8), new THREE.MeshStandardMaterial({ roughness: 0.25, metalness: 0.05 }), n);
    bal.frustumCulled = false; C.scene.add(bal);
    for (let i = 0; i < n; i++) { bS.push([R(), R(), R(), R()]); bal.setColorAt(i, c.setHex(COLS[Math.floor(R() * COLS.length)])); }
    str = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.01, 0.01, 1, 3), new THREE.MeshBasicMaterial({ color: 0xffffff }), C.cars.length);
    str.frustumCulled = false; C.scene.add(str);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, n = N(d), y = rise(d), shown = Math.min(PER, Math.max(1, Math.round(n)));
    const R0 = Math.cbrt(n) * 0.1;                // cluster radius grows with the real number of balloons
    const sc = Math.max(1, R0 / Math.cbrt(shown) / 0.17); // each drawn balloon stands for many when n is huge
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3();
    C.cars.forEach((car, k) => {
      const ky = y * carK(k), sway = Math.sin(st.t * 0.8 + k) * 0.05;
      car.position.y = ky; car.rotation.z = d > LIFT_D ? sway : 0;
      const top = ky + 1.9 + 2.5 + R0 * 0.9;              // centre of the balloon bunch
      for (let i = 0; i < PER; i++) {
        const j = k * PER + i, r = bS[j];
        if (i >= shown) { m4.makeScale(0, 0, 0); bal.setMatrixAt(j, m4); continue; }
        const th = r[0] * 6.283, ph = Math.acos(2 * r[1] - 1), rr = (shown === 1 ? 0 : R0 * Math.cbrt(r[2]));
        v.set(car.position.x + rr * Math.sin(ph) * Math.cos(th) + 0.1 * Math.sin(st.t + r[3] * 9), top + rr * Math.cos(ph) * 0.8, car.position.z + rr * Math.sin(ph) * Math.sin(th));
        s.set(sc, sc * 1.15, sc); m4.compose(v, q, s); bal.setMatrixAt(j, m4);
      }
      m4.compose(v.set(car.position.x, ky + 1.9 + (top - ky - 1.9) / 2, car.position.z), q, s.set(1, top - ky - 1.9, 1)); str.setMatrixAt(k, m4);
    });
    bal.instanceMatrix.needsUpdate = true; str.instanceMatrix.needsUpdate = true;
  },
});
