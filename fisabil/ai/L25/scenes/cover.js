// cover.js: the cover of the video (engine/poster.js): the repeating text of the greedy choice, the same probabilities at a small and at a large temperature, the title
import * as B from 'board'; import { K, A, M, put } from 'board'; import { bars, strip, SIM, NUC, HOT, GRE } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 520, 60, 960, 520, 1500); G.addColorStop(0, '#5a3a2a'); G.addColorStop(.5, '#24202a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const F = SIM.puzzle.first, V = t => F[t].slice(0, 5).map(([, v]) => [null, v]); bars(V('0.3'), 860, 600, 110, 24, 440, .82, 1, () => NUC); bars(V('2.0'), 1720, 600, 110, 24, 440, .82, 1, () => HOT);
  if (!q.bare) over(() => { put(M`\tau=0.3`, 420, 330, 130, { al: 'c', c: NUC }); put(M`\tau=2`, 1300, 330, 130, { al: 'c', c: HOT }); put(A`درجة الحرارة`, 960, 910, 280, { al: 'c', p: 1, c: K.y }); }); }
