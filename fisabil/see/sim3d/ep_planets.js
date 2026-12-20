// FS-V «لو مدينتك اتنقلت لكوكب تاني؟» — the same city under the sky of Mars, Venus and Titan.
// Facts (NASA "Temperatures across our solar system"): mean surface temperature Earth 15 °C, Mars -65 °C, Venus 464 °C;
// Titan (Saturn's largest moon) about -179 °C, with methane rain (NASA Cassini-Huygens). Earth's sky is blue because air
// scatters blue light more (Rayleigh scattering). Mars' daytime sky is butterscotch, its sunsets blue (images from
// NASA Mars rovers, e.g. Spirit 2005, Curiosity 2015). Venus: thick clouds, pressure ~90x Earth's, hot enough to melt lead
// (lead melts at 327 °C). Titan: thick orange haze.
// d = world: 0 Earth, 1 Mars (day), 1.5 Mars (sunset), 2 Venus, 3 Titan. Hard cuts between worlds.
import { makeEpisode, AR } from './story.js';
import { SHOTS } from './shots.js';
import { canvasTex, rain } from './mech.js';

let sunDisc, glow, dust, drops;
const W = d => d < 0.5 ? 0 : d < 1.25 ? 1 : d < 1.75 ? 1.5 : d < 2.5 ? 2 : 3;
const NAME = { 0: 'الأرض', 1: 'المريخ', 1.5: 'المريخ', 2: 'الزهرة', 3: 'تيتان' };
const TEMP = { 0: 15, 1: -65, 1.5: -65, 2: 464, 3: -179 };
// sky, fog near/far, sun colour, sun intensity, hemi colour + intensity, sun elevation, sun disc radius (0 = hidden), dust tint + opacity
const LOOK = {
  0: { sky: 0xb3e1ff, fn: 150, ff: 950, sun: 0xfff1d6, si: 2.5, hemi: 0xdfefff, hi: 1.1, el: 0.75, disc: 60, dc: 0xfff4c2, dust: 0x000000, da: 0 },
  1: { sky: 0xd9a86c, fn: 90, ff: 700, sun: 0xfff0dc, si: 2.0, hemi: 0xf0c08a, hi: 1.0, el: 0.7, disc: 40, dc: 0xfffbe8, dust: 0xb4552b, da: 0.6 },
  1.5: { sky: 0x5e4038, fn: 90, ff: 700, sun: 0xcfe0ff, si: 0.9, hemi: 0x9a7f7a, hi: 0.7, el: 0.07, disc: 40, dc: 0xffffff, dust: 0x8a3f22, da: 0.65 },
  2: { sky: 0xd6a24a, fn: 30, ff: 330, sun: 0xffc46b, si: 1.2, hemi: 0xffcf7a, hi: 1.1, el: 0.8, disc: 0, dc: 0, dust: 0x8a6a3a, da: 0.55 },
  3: { sky: 0xb7742f, fn: 15, ff: 260, sun: 0xffb36b, si: 0.7, hemi: 0xc98a4a, hi: 0.9, el: 0.6, disc: 0, dc: 0, dust: 0x5e3f24, da: 0.6 },
};
export default makeEpisode({
  title: 'لو مدينتك اتنقلت لكوكب تاني؟',
  hook: 'ده شكل مدينتك على تيتان!',
  end: 3, hookShot: 'AER_LOW', sound: 'wind', reveal: 22.0,
  shots: Object.assign({}, SHOTS, { SUNSET: { p: [-70, 2.5, 2], p2: [-60, 2.6, 2], look: [40, 9, -1], fov: 55 } }),
  stages: [
    [4.3, 8.0, 'WIDE', 0, 0, 'النهارده: مدينتك على الأرض', 'السما زرقا عشان الهوا بيشتت الأزرق أكتر'],
    [8.0, 11.5, 'WIDE', 1, 1, 'على المريخ: السما لونها كراميل!', 'التراب الأحمر طاير في الهوا'],
    [11.5, 15.0, 'SUNSET', 1.5, 1.5, 'والغروب هناك أزرق!', 'اتصور بمركبات ناسا على المريخ'],
    [15.0, 18.5, 'WIDE', 2, 2, 'على الزهرة: سما أصفر وحر نار', 'الحرارة تسيح الرصاص'],
    [18.5, 22.0, 'FACADE', 2, 2, 'الشمس مستخبية ورا السحب.', 'الضغط هناك ٩٠ مرة قد الأرض'],
    [22.0, 26.0, 'AER_LOW', 3, 3, 'على تيتان: ضباب برتقالي', 'تيتان أكبر قمر لزحل'],
    [26.0, 30.0, 'STREET', 3, 3, 'وبتمطر ميثان… مش مية!', ''],
    [30.0, 38.0, 'AER_LOW', 3, 3, 'ولا سما الأرض أحلى؟', ''],
  ],
  num: d => { const t = TEMP[W(d)]; return t < 0 ? AR(-t) + '° تحت الصفر' : AR(t) + '° م'; },
  lbl: 'متوسط الحرارة',
  day: d => NAME[W(d)],
  stats: d => {
    const w = W(d);
    return [w === 0 ? 'الناس عايشة عادي' : w === 2 ? 'مفيش حاجة تقدر تعيش' : 'لازم بدلة فضاء'];
  },
  ask: 'تختار تزور أنهي واحد؟',
  state: d => ({ people: W(d) === 0 ? 1 : 0, walkSpeed: 1, fall: 0 }),
  init(C) {
    const { THREE } = C;
    sunDisc = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), new THREE.MeshBasicMaterial({ color: 0xfff4c2, fog: false }));
    C.scene.add(sunDisc);
    const gt = canvasTex(C, 256, (g, n) => { const r = g.createRadialGradient(n / 2, n / 2, 0, n / 2, n / 2, n / 2);
      r.addColorStop(0, 'rgba(170,215,255,1)'); r.addColorStop(0.25, 'rgba(70,140,255,0.8)'); r.addColorStop(1, 'rgba(40,90,220,0)'); g.fillStyle = r; g.fillRect(0, 0, n, n); });
    glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: gt, color: 0x4f8fff, fog: false, transparent: true, depthWrite: false })); C.scene.add(glow);
    dust = new THREE.Mesh(new THREE.PlaneGeometry(1400, 1400), new THREE.MeshStandardMaterial({ color: 0xb4552b, roughness: 1, transparent: true, opacity: 0 }));
    drops = rain(C, { N: 1400, box: 40, height: 30, speed: 16, size: 1, noSpin: true, seed: 5,
      geo: new THREE.CylinderGeometry(0.012, 0.012, 0.7, 4), mat: new THREE.MeshBasicMaterial({ color: 0xffe2b0, transparent: true, opacity: 0.7 }) });
    dust.rotation.x = -Math.PI / 2; dust.position.y = 0.06; C.scene.add(dust);
  },
  update(C, st) {
    const { THREE } = C, w = W(st.d), L = LOOK[w];
    const sky = new THREE.Color(L.sky);
    C.scene.fog.color.copy(sky); C.scene.background = sky; C.scene.fog.near = L.fn; C.scene.fog.far = L.ff;
    C.sun.color.set(L.sun); C.sun.intensity = L.si; C.hemi.color.set(L.hemi); C.hemi.intensity = L.hi;
    const dir = new THREE.Vector3(0.82, L.el, w === 1.5 ? -0.02 : -0.2).normalize();
    C.sun.position.copy(dir).multiplyScalar(300); C.sun.target.position.set(0, 0, 0); C.sun.target.updateMatrixWorld();
    sunDisc.visible = L.disc > 0; sunDisc.scale.setScalar(L.disc || 1); sunDisc.material.color.set(L.dc || 0xffffff);
    sunDisc.position.copy(C.camera.position).addScaledVector(dir, 1900);
    glow.visible = w === 1.5; glow.position.copy(sunDisc.position); glow.scale.setScalar(1300);
    dust.material.color.set(L.dust); dust.material.opacity = L.da; dust.visible = L.da > 0;
    drops.set(w === 3 ? 1 : 0, st.t, 0, 1);
  },
});
