// case 37, whole film
import { makeKit, finish } from './kit37.js'; import { props37 } from './props37.js'; import * as A from './c37a.js'; import * as B from './c37b.js'; import * as C from './c37c.js'; import * as D from './c37d.js'; import * as F from './c37e.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep37/' + tl)).json(); const k = await makeKit(sc, TL); props37(k); for (const m of [A, B, C, D, F]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
