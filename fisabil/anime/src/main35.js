// case 34, whole film
import { makeKit, finish } from './kit34.js'; import { props34 } from './props34.js'; import * as A from './c34a.js'; import * as B from './c34b.js'; import * as C from './c34c.js'; import * as D from './c34d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep34/' + tl)).json(); const k = await makeKit(sc, TL); props34(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
