import * as L from './lib.js'; import * as X from './cos.js'; const { THREE, V } = L;
export function skyt(f) { const s = new THREE.Scene(), sk = X.starSky(f, {}), c = L.cam(60, 900); s.add(sk); return (t, T) => { L.aim(c, [0, 0, 0], [Math.sin(t), .35, -Math.cos(t)]); if (T.r) sk.turn(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(...T.r))); return { s, c, o: {} }; }; }
