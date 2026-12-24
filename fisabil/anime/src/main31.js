// case 30, whole film
import { makeKit, finish } from './kit30.js'; import { props30 } from './props30.js'; import * as A from './c30a.js'; import * as B from './c30b.js'; import * as C from './c30c.js'; import * as D from './c30d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep30/' + tl)).json(); const k = await makeKit(sc, TL); props30(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
