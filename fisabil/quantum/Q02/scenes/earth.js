// earth.js: the Earth as a globe under the glass ball (line 302). Coasts: Natural Earth 1:50m (public domain), rings of [lon, lat, ...] in ../earth.json
import * as B from 'board'; import { alpha, dot, ring, TAU, PI } from 'board'; import { aim, proj, front, S2 } from 'ball'; import RINGS from '../earth.json';
const D2 = PI / 180, V = RINGS.map(r => { const o = []; for (let i = 0; i < r.length; i += 2) o.push(S2((90 - r[i + 1]) * D2, r[i] * D2)); return o; });
export const place = (lat, lon, r = 1) => S2((90 - lat) * D2, lon * D2, r);
export const earth = (o, a = 1) => {
  if (a <= 0) return; const { D, rim, at: [x, y] } = aim(o), g = B.g, h = 1 / D; alpha(a, () => {
    for (let i = 0; i < 4; i++) ring(x, y, rim + 5 + i * 7, { c: '#7cc7ff', w: 9, a: .20 - i * .045 });                                  // the air
    let G = g.createRadialGradient(x - rim * .42, y - rim * .45, rim * .1, x, y, rim); G.addColorStop(0, '#2f7fb0'); G.addColorStop(.55, '#164f7c'); G.addColorStop(1, '#0a2842'); g.fillStyle = G; g.beginPath(); g.arc(x, y, rim, 0, TAU); g.fill();
    g.save(); g.beginPath(); g.arc(x, y, rim, 0, TAU); g.clip(); G = g.createLinearGradient(0, y - rim, 0, y + rim); for (const [u, c] of [[0, '#e9eff0'], [.10, '#cfd8cf'], [.17, '#7f9a72'], [.34, '#8fa066'], [.47, '#cdb27a'], [.58, '#b9a266'], [.70, '#5f8f55'], [1, '#6f8b50']]) G.addColorStop(u, c); g.fillStyle = G; g.strokeStyle = 'rgba(240,248,235,.55)'; g.lineWidth = 1.6; g.lineJoin = 'round';
    for (const r of V) { let any = false; for (const v of r) if (front(v) > h) { any = true; break; } if (!any) continue; g.beginPath(); r.forEach((v, i) => { let [X, Y] = proj(v); if (front(v) <= h) { const d = Math.hypot(X - x, Y - y) || 1; X = x + (X - x) / d * (rim + 3); Y = y + (Y - y) / d * (rim + 3); } i ? g.lineTo(X, Y) : g.moveTo(X, Y); }); g.closePath(); g.fill(); g.stroke(); }
    G = g.createRadialGradient(x - rim * .40, y - rim * .42, rim * .35, x - rim * .12, y - rim * .12, rim * 1.22); G.addColorStop(0, 'rgba(2,8,16,0)'); G.addColorStop(.6, 'rgba(2,8,16,.28)'); G.addColorStop(1, 'rgba(2,8,16,.86)'); g.fillStyle = G; g.fillRect(x - rim, y - rim, 2 * rim, 2 * rim); g.restore();
  });
};
