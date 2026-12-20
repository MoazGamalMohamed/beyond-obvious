// FS-V «لو النيازك اللي بتقع على الأرض كلها وقعت على مدينتك؟» — every day more space rocks land on the city.
// Facts: about 48.5 tonnes of meteoritic material fall on Earth every day, mostly as dust and tiny grains (NASA);
// shooting stars are grains burning up about 80-100 km high; meteoroids hit the air at 11-72 km/s.
import { makeEpisode, AR, ARN } from './story.js';
import { SHOTS } from './shots.js';
import { rain, merged } from './mech.js';

let rocks, trails, craters, cS = [];
const NC = 400;
const T = d => 48.5 * d;                              // tonnes landed after d days
export default makeEpisode({
  title: 'لو كل النيازك اللي بتقع على الأرض وقعت عندك؟',
  hook: 'ده شكل المدينة بعد ٣٠ يوم!',
  end: 30, hookShot: 'AER_LOW', shots: SHOTS, sound: 'wind', reveal: 22.0,
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: سما صافية', 'كل يوم بيقع على الأرض حوالي ٤٨ طن من الفضا!'],
    [8.0, 11.5, 'STREET', 0, 0.5, 'كله نازل على مدينتك…', 'أغلبه تراب وحبيبات صغيرة'],
    [11.5, 15.0, 'ROAD', 0.5, 2, 'حجارة نار نازلة من السما!', 'النيزك بيدخل الجو بسرعة ١١ لـ ٧٢ كم في الثانية'],
    [15.0, 18.5, 'FACADE', 2, 6, 'الشوارع اتملت حفر.', ''],
    [18.5, 22.0, 'AER_LOW', 6, 14, 'المدينة بقت شبه القمر!', ''],
    [22.0, 26.0, 'AER_MID', 14, 25, 'الشهب بقت نهار وليل.', 'الشهاب = حبة صغيرة بتولع على ارتفاع ١٠٠ كم'],
    [26.0, 30.0, 'AER_MID', 25, 30, 'ألف و٤٠٠ طن في شهر!', ''],
    [30.0, 38.0, 'AER_LOW', 30, 30, 'كنت هتلم كام حجر؟', ''],
  ],
  num: d => ARN(T(d)) + ' طن',
  lbl: 'وزن اللي وقع من الفضا',
  stats: d => {
    const s = ['زي ' + ARN(T(d) / 1.5) + ' عربية'];
    if (d >= 0.5) s.push('الناس في المخابئ');
    if (d >= 6) s.push('الشوارع حفر');
    return s;
  },
  ask: 'كنت هتعمل إيه بحجر من الفضا؟',
  state: d => ({ people: d < 0.4 ? 1 : 0, walkSpeed: d > 0.1 ? 2.4 : 1 }),
  init(C) {
    const { THREE } = C;
    const geo = merged(C, [[new THREE.DodecahedronGeometry(0.5, 0), 0x3a2c26, {}], [new THREE.DodecahedronGeometry(0.3, 0), 0x5a4136, { p: [0.25, 0.1, 0.1] }]]);
    rocks = rain(C, { N: 400, box: 90, height: 160, speed: 45, size: 2.4, geo,
      mat: new THREE.MeshStandardMaterial({ vertexColors: true, emissive: 0xff5a00, emissiveIntensity: 1.6, roughness: 0.9, flatShading: true }) });
    // glowing tails: long thin cones that follow the same rain (one per rock, a bit higher)
    const tgeo = new THREE.ConeGeometry(0.32, 22, 6, 1, true); tgeo.translate(0, 11, 0);
    trails = rain(C, { N: 400, box: 90, height: 160, speed: 45, size: 2.4, noSpin: true, geo: tgeo,
      mat: new THREE.MeshBasicMaterial({ color: 0xff8a2a, transparent: true, opacity: 0.7, depthWrite: false, blending: THREE.AdditiveBlending }) });
    trails.im.castShadow = false;
    // craters: dark scorched discs with a light rim, appear one after another
    const cg = merged(C, [[new THREE.CircleGeometry(1, 20), 0x2b2522, { r: [-Math.PI / 2, 0, 0] }], [new THREE.RingGeometry(1, 1.35, 20), 0x8a7a6a, { r: [-Math.PI / 2, 0, 0], p: [0, 0.01, 0] }]]);
    craters = new THREE.InstancedMesh(cg, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1 }), NC); craters.frustumCulled = false; C.scene.add(craters);
    const R = C.rng(6); for (let i = 0; i < NC; i++) cS.push([-240 + R() * 480, (R() < 0.5 ? -12 + R() * 24 : 13 + R() * 60), 1 + R() * 4, R()]);
  },
  update(C, st) {
    const { THREE } = C, d = st.d, rate = d < 0.02 ? 0 : Math.min(1, 0.15 + d / 6);
    rocks.set(rate, st.t, 0, 1); trails.set(rate, st.t, 0, 1);  // tails sit just above each rock
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), s = new THREE.Vector3();
    const n = Math.floor(NC * Math.min(1, d / 14));
    for (let i = 0; i < NC; i++) { const c = cS[i];
      if (i >= n) { m4.makeScale(0, 0, 0); craters.setMatrixAt(i, m4); continue; }
      m4.compose(v.set(c[0], 0.36, c[1]), q, s.set(c[2], 1, c[2])); craters.setMatrixAt(i, m4); }
    craters.instanceMatrix.needsUpdate = true;
    const k = Math.min(1, d / 4) * 0.55;               // smoky orange sky
    const sky = new THREE.Color(0xb3e1ff).lerp(new THREE.Color(0x6a4a52), k); C.scene.fog.color.copy(sky); C.scene.background = sky;
    C.sun.intensity = 2.5 * (1 - 0.4 * k);
  },
});
