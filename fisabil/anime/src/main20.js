// case 19, whole film
import { makeKit, finish } from './kit19.js'; import { props19 } from './props19.js'; import * as A from './c19a.js'; import * as B from './c19b.js'; import * as C from './c19c.js'; import * as D from './c19d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep19/' + tl)).json(); const k = await makeKit(sc, TL); props19(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
