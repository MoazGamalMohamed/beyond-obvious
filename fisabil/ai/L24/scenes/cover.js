// cover.js: the cover of the video (engine/poster.js): the writing before learning (red) and after (green), and the machine between them
import * as B from 'board'; import { K, A, M, put, rrect, line } from 'board'; import { leaf, machine, VA, BAD, QU } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 560, 60, 960, 560, 1500); G.addColorStop(0, '#2d5a72'); G.addColorStop(.5, '#152a3a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  leaf(470, 330, 760, 360, 1, null, [A`غؤرأنثرظآإشد`, A`هغنخعذحإكنز`], BAD, 92, 1); leaf(1450, 330, 760, 360, 1, null, [A`كما نشر في`, A`الحدث بنجاح`], VA, 92, 1); machine(960, 560, 160, 34, 6);
  if (!q.bare) over(() => { put(A`من حساء إلى كلام`, 960, 900, 280, { al: 'c', p: 1, c: K.y }); }); }
