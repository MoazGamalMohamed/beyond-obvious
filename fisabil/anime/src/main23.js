// case 22, whole film
import { makeKit, finish } from './kit22.js'; import { props22 } from './props22.js'; import * as A from './c22a.js'; import * as B from './c22b.js'; import * as C from './c22c.js'; import * as D from './c22d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep22/' + tl)).json(); const k = await makeKit(sc, TL); props22(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
