// FS-V «لو الشوارع بقت أزحلق كل يوم؟» — the street's grip (friction coefficient mu) halves every day.
// Physics: braking distance s = v^2 / (2 mu g); from 50 km/h (13.9 m/s): s = 9.8 m / mu.
// Typical mu (tyre on road, e.g. Wong, "Theory of Ground Vehicles"): dry asphalt ~0.8, wet ~0.4-0.5, packed snow ~0.2,
// ice ~0.1, wet ice ~0.05. Walking without slipping needs about mu 0.3 (required coefficient of friction studies,
// e.g. Chang et al., Ergonomics 2001; Burnfield & Powers 2006). A car on a slope slides when tan(slope) > mu: roads have
// a ~2% cross-fall for drainage, so below mu 0.02 parked cars slide to the kerb.
// mu(d) = 0.8 / 2^d. Stage checks: d1 0.4 (wet), d2 0.2 (< 0.3 walking), d3 0.1 (ice, 98 m), d4 0.05 (wet ice),
//   d5.7 0.0154 (< 0.02 cross-fall), d6 0.0125 (786 m).
import { makeEpisode, AR, ARN, clamp } from './story.js';
import { SHOTS } from './shots.js';
import { skyEnv } from './mech.js';

const MU = d => 0.8 / Math.pow(2, d), SB = mu => 9.83 / mu, X0 = -20;
let road, side = [], hero, line, env;
const STG = [4.3, 8.0, 11.5, 15.0, 18.5, 22.0, 26.0, 30.0];
const muTxt = m => AR(m >= 0.1 ? m.toFixed(1) : m >= 0.01 ? m.toFixed(2) : m.toFixed(3)).replace('.', '٫');
export default makeEpisode({
  title: 'لو الشوارع بقت أزحلق كل يوم؟',
  hook: 'ده شارعك… بعد ٦ أيام!',
  end: 6, hookShot: 'AER_LOW', sound: 'wind', reveal: 26.0,
  shots: Object.assign({}, SHOTS, {
    BRK: { p: [X0 - 16, 2.6, -8.5], p2: [X0 - 13, 2.7, -8.3], look: [X0 + 12, 2.9, 4.5], fov: 58, wob: 0.1 },
    WALK: { p: [-74, 1.8, 15], p2: [-70, 1.8, 14], look: [-50, 0.8, 9.5], fov: 55 },
  }),
  stages: [
    [4.3, 8.0, 'BRK', 0, 0, 'النهارده: أسفلت ناشف.', 'العربية على ٥٠ كيلو بتفرمل في حوالي ١٢ متر'],
    [8.0, 11.5, 'BRK', 0, 1, 'كل يوم الشارع بيبقى أزحلق الضعف.', ''],
    [11.5, 15.0, 'BRK', 1, 1.5, 'زي أسفلت مبلول.', 'الفرملة بقت حوالي ٢٥ متر'],
    [15.0, 18.5, 'WALK', 2, 2.8, 'الناس بتتزحلق وهي ماشية!', 'المشي محتاج احتكاك حوالي ٠٫٣'],
    [18.5, 22.0, 'BRK', 3, 3.6, 'زي الجليد… العربية مش عارفة تقف!', 'الفرملة بقت حوالي ١٠٠ متر'],
    [22.0, 26.0, 'ROAD', 4, 5, 'أزحلق من الجليد المبلول!', ''],
    [26.0, 30.0, 'AER_LOW', 5.7, 5.9, 'ميل الشارع البسيط بيزحلق العربيات!', 'الشارع مايل حوالي ٢٪ عشان المطر'],
    [30.0, 38.0, 'FACADE', 5.9, 6, 'الفرملة من ٥٠ كيلو: حوالي ٨٠٠ متر!', ''],
  ],
  num: d => ARN(SB(MU(d))) + ' متر',
  lbl: 'مسافة الفرملة من ٥٠ كيلو/ساعة',
  stats: d => ['معامل الاحتكاك: ' + muTxt(MU(d))],
  ask: 'تخرج تتزحلق… ولا تقعد في البيت؟',
  askSub: 'اكتبها في الكومنت… وتابع: كل يوم «لو» جديدة',
  state: d => ({ people: 0.8, walkSpeed: d > 2 ? 0.35 : 1 }),
  init(C) {
    const { THREE } = C;
    env = skyEnv(C, 0xcfeaff, 0x8aa0b0);
    C.scene.traverse(o => { if (o.isMesh && o.geometry.type === 'PlaneGeometry' && o.geometry.parameters.width === 1400 && o.geometry.parameters.height === 14) road = o;
      if (o.isMesh && o.geometry.type === 'BoxGeometry' && o.geometry.parameters.width === 1400) side.push(o); });
    road.material = road.material.clone(); road.material.envMap = env;
    side.forEach(s => { s.material = s.material.clone(); s.material.envMap = env; });
    hero = C.cars[0].clone(); hero.traverse(o => { if (o.isMesh) o.material = o.material.clone(); });
    hero.children[0].material.color.set(0xff3b30); hero.rotation.y = 0; C.scene.add(hero);
    line = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 7), new THREE.MeshBasicMaterial({ color: 0xff3b30 })); line.rotation.x = -Math.PI / 2; line.position.set(X0, 0.03, 3.5); C.scene.add(line);
    for (const c of C.cars) if (c.position.z > 0 || Math.abs(c.position.x - X0) < 70) c.userData.hide = true;
  },
  update(C, st) {
    const { THREE } = C, d = st.d, t = st.t, mu = MU(d), slick = clamp(d / 4);
    road.material.roughness = 0.85 - 0.8 * slick; road.material.metalness = 0.3 * slick; road.material.envMapIntensity = 1.4 * slick;
    road.material.color.set(0x40444c).lerp(new THREE.Color(0x9fc4e0), 0.55 * slick);
    side.forEach(s => { s.material.roughness = 0.9 - 0.8 * slick; s.material.envMapIntensity = slick; s.material.color.set(0xc9c2b2).lerp(new THREE.Color(0xdff0ff), 0.6 * slick); });
    // the red car brakes at the red line from 50 km/h; it reaches the line 1.4 s into each stage
    let s0 = STG[0]; for (const x of STG) if (t >= x) s0 = x;
    const v = 13.9, a = mu * 9.81, tau = t - (s0 + 1.4), ts = v / a;
    const x = tau < 0 ? X0 + v * tau : X0 + v * Math.min(tau, ts) - 0.5 * a * Math.min(tau, ts) ** 2;
    hero.position.set(x, 0, 3.5); hero.visible = t >= 4.3 && t < 22; line.visible = hero.visible;
    // parked cars slide sideways down the 2% cross-fall once mu < 0.02
    const slide = Math.max(0, 0.02 - mu) * 9.81;
    for (const c of C.cars) {
      if (c.userData.hide) { c.visible = !(t >= 4.3 && t < 22); }
      if (c.userData.z0 === undefined) c.userData.z0 = c.position.z;
      const z0 = c.userData.z0, dir = z0 > 0 ? 1 : -1, tt = Math.max(0, t - 26);
      c.position.z = z0 + (slide > 0 ? dir * Math.min(Math.abs(6.2 - Math.abs(z0)), 0.5 * slide * tt * tt * 4) : 0);
    }
    // people slip: a share of them tilts / sits down once grip < 0.3
    const fallen = clamp((0.3 - mu) / 0.25);
    C.people.forEach((p, i) => { const h = ((i * 7919) % 100) / 100; if (h < fallen) { p.g.rotation.z = 1.2 * Math.sin(t * 3 + i) * 0.3 + (h < fallen * 0.5 ? 1.3 : 0.4); p.g.position.y = h < fallen * 0.5 ? 0.3 : 0; } else p.g.rotation.z = 0; });
  },
});
