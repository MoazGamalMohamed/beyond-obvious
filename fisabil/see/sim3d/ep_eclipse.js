// FS-V «لو الكسوف زاد دقيقة كل يوم؟» — a total solar eclipse every noon, its darkness one minute longer each day.
// Facts: in a total eclipse the Moon covers the Sun exactly; totality can never last more than about 7.5 minutes
// (NASA eclipse pages, F. Espenak); the eclipse of 2 Aug 2027 gives 6 min 23 s (NASA GSFC / space.com). During totality
// bright stars and planets show, automatic street lights switch on and birds go quiet / go to roost (NASA eclipse science).
import { makeEpisode, AR, clamp, seg } from './story.js';
import { SHOTS } from './shots.js';
import { stars, litWindows, glowTex } from './aprkit.js';

let sunM, moonM, corona, halo, starP, win;
const SP = [30, 430, 1500], RS = 38;                 // sun position + disc radius (drawn a little big so it reads on a phone)
const MIN = d => 2 + d;                                // minutes of full darkness
const minTxt = m => { m = Math.round(m); return m === 2 ? 'دقيقتين' : m <= 10 ? AR(m) + ' دقايق' : AR(m) + ' دقيقة'; };
const LOOKSUN = { p: [-30, 2.4, -6], p2: [-22, 2.6, -5], look: [30, 290, 1500], fov: 62 };
export default makeEpisode({
  title: 'لو الكسوف زاد دقيقة كل يوم؟',
  hook: 'ده شكل الضهر بعد شهرين!',
  end: 60, hookShot: 'SKYWIDE', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { SKYUP: LOOKSUN,
    SKYWIDE: { p: [200, 120, -230], p2: [190, 122, -215], look: [30, 150, 1500], fov: 62 } }),
  stages: [
    [4.3, 8.0, 'SKYUP', 0, 0, 'النهارده: كسوف كلي دقيقتين', 'القمر بيغطي الشمس بالظبط'],
    [8.0, 11.5, 'STREET', 0, 6, 'كل يوم الضلمة بتزيد دقيقة…', 'أطول كسوف ممكن حوالي ٧ دقايق ونص'],
    [11.5, 15.0, 'SKYUP', 6, 10, 'بقى أطول من أي كسوف حقيقي!', 'كسوف ٢ أغسطس ٢٠٢٧: ٦ دقايق و٢٣ ثانية'],
    [15.0, 18.5, 'AER_LOW', 10, 20, 'أعمدة النور نورت في عز الضهر.', ''],
    [18.5, 22.0, 'SKYWIDE', 20, 30, 'النجوم طالعة الضهر!', 'في الكسوف الكلي بتشوف النجوم فعلا'],
    [22.0, 26.0, 'PARK', 30, 45, 'العصافير سكتت… فاكرة إنه الليل.', 'ده بيحصل فعلا في كل كسوف كلي'],
    [26.0, 30.0, 'SKYUP', 45, 60, 'الضلمة قربت من ساعة كل يوم!', ''],
    [30.0, 38.0, 'SKYUP', 60, 60, 'وكل ده كان دقيقتين بس.', ''],
  ],
  num: d => minTxt(MIN(d)),
  lbl: 'مدة الضلمة الكاملة',
  stats: d => { const s = ['كل يوم الضهر']; if (d >= 6) s.push('أطول من أي كسوف حقيقي'); if (d >= 10) s.push('أعمدة النور شغالة'); if (d >= 30) s.push('العصافير ساكتة'); return s; },
  ask: 'كنت هتعمل إيه في ساعة الضلمة؟',
  state: (d, t) => ({ people: 1, walkSpeed: 0.25, cover: t >= 4.3 && t < 8.0 ? clamp(seg(t, 4.6, 7.4)) : 1 }),
  init(C) {
    const { THREE } = C;
    sunM = new THREE.Mesh(new THREE.CircleGeometry(RS, 48), new THREE.MeshBasicMaterial({ color: 0xfff6d0, fog: false, transparent: true, depthWrite: false }));
    moonM = new THREE.Mesh(new THREE.CircleGeometry(RS * 1.03, 48), new THREE.MeshBasicMaterial({ color: 0x05060a, fog: false, transparent: true, depthWrite: false }));
    corona = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(C, 'rgba(235,245,255,1)', 'rgba(150,190,255,0)'), fog: false, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(C, 'rgba(255,250,220,1)', 'rgba(255,230,160,0)'), fog: false, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    const cam = new THREE.Vector3(...LOOKSUN.p), sp = new THREE.Vector3(...SP);
    for (const m of [sunM, moonM]) { m.position.copy(sp); m.lookAt(cam); C.scene.add(m); }
    moonM.position.add(sp.clone().sub(cam).normalize().multiplyScalar(-2));      // a hair in front of the sun
    corona.position.copy(sp); corona.scale.set(RS * 7, RS * 7, 1); C.scene.add(corona);
    halo.position.copy(sp); halo.scale.set(RS * 6, RS * 6, 1); C.scene.add(halo);
    halo.renderOrder = 1; corona.renderOrder = 2; sunM.renderOrder = 3; moonM.renderOrder = 4;
    starP = stars(C, 2200, 7); win = litWindows(C, 8);
  },
  update(C, st) {
    const { THREE } = C, c = st.cover ?? 1;
    // the moon slides in from the right (in the sun's own plane)
    const right = new THREE.Vector3(1, 0, 0).applyQuaternion(sunM.quaternion), off = (1 - c) * 2.2 * RS;
    moonM.position.copy(sunM.position).addScaledVector(right, off).add(sunM.position.clone().sub(new THREE.Vector3(...LOOKSUN.p)).normalize().multiplyScalar(-2));
    const vis = clamp(off / (2.06 * RS));                 // rough share of the sun still showing
    const dark = 1 - Math.pow(vis, 0.6), total = c > 0.985 ? 1 : 0;
    C.sun.intensity = 2.5 * (1 - 0.985 * dark); C.hemi.intensity = 1.1 * (1 - 0.55 * dark);
    C.hemi.color.set(0xdfefff).lerp(new THREE.Color(0x6a7fb8), dark);
    const sky = new THREE.Color(0x9fd3ff).lerp(new THREE.Color(0x1b2b55), dark);
    C.scene.background = sky; C.scene.fog.color.copy(new THREE.Color(0xcfe6ff).lerp(new THREE.Color(0x3a4a78), dark));
    C.scene.fog.near = 300; C.scene.fog.far = 2600;
    halo.material.opacity = 1 - dark; corona.material.opacity = total * (0.85 + 0.1 * Math.sin(st.t * 1.3));
    starP.material.opacity = clamp((dark - 0.85) / 0.15); win.set(total * 0.6);
    const cp = C.camera.position; for (const k of C.cars) k.visible = Math.hypot(k.position.x - cp.x, k.position.z - cp.z) > 16;
  },
});
