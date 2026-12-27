// Shared helpers for the April 2027 episodes (night sky, lit windows, sky bodies). Deterministic, no randomness at draw time.
import { canvasTex } from './mech.js';

/** A dome of stars (Points, sizeAttenuation off). Returns the Points; set .material.opacity to fade. */
export function stars(C, n = 2000, seed = 5) {
  const { THREE } = C, R = C.rng(seed), sp = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const th = R() * 6.283, ph = Math.acos(R() * 0.95), r = 2500;
    sp[i * 3] = r * Math.sin(ph) * Math.cos(th); sp[i * 3 + 1] = r * Math.cos(ph); sp[i * 3 + 2] = r * Math.sin(ph) * Math.sin(th); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(sp, 3));
  const s = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: 2, sizeAttenuation: false, fog: false, transparent: true }));
  C.scene.add(s); return s;
}

/** Warm lit windows on every building (emissive map). Returns set(k) with k = 0 (off) .. 1 (night). */
export function litWindows(C, seed = 6) {
  const { THREE } = C, R = C.rng(seed), lit = [];
  const L = canvasTex(C, 512, (g2, s) => { g2.fillStyle = '#000'; g2.fillRect(0, 0, s, s);
    for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if (R() < 0.45) { g2.fillStyle = R() < 0.7 ? '#ffd27a' : '#fff1c9'; g2.fillRect(i * 64 + 14, j * 64 + 14, 36, 34); } });
  L.wrapS = L.wrapT = THREE.RepeatWrapping; L.colorSpace = THREE.SRGBColorSpace;
  for (const b of C.buildings) for (const k of [0, 4]) {
    const m = b.m.material[k], t = L.clone(); t.needsUpdate = true;
    const src = k === 0 ? b.texD : b.tex; t.repeat.set(src.repeat.x / 8, src.repeat.y / 8); t.offset.set(R() * 0.5, R() * 0.5);
    m.emissiveMap = t; m.emissive.set(0xffffff); m.emissiveIntensity = 0; m.needsUpdate = true; lit.push(m);
  }
  return { set(k) { for (const m of lit) m.emissiveIntensity = 0.85 * k; } };
}

/** Soft round glow sprite texture (for suns, coronas, lights). */
export function glowTex(C, inner = 'rgba(255,255,255,1)', outer = 'rgba(255,255,255,0)', size = 128) {
  return canvasTex(C, size, (g, s) => { const gr = g.createRadialGradient(s / 2, s / 2, 0, s / 2, s / 2, s / 2);
    gr.addColorStop(0, inner); gr.addColorStop(1, outer); g.fillStyle = gr; g.fillRect(0, 0, s, s); });
}

/** Sky colour helper: sets background + fog colour together. */
export function sky(C, col, near = 200, far = 1800) {
  C.scene.background = col; C.scene.fog.color.copy(col); C.scene.fog.near = near; C.scene.fog.far = far;
}
