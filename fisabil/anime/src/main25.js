// case 24, whole film
import { makeKit, finish } from './kit24.js'; import { props24 } from './props24.js'; import * as A from './c24a.js'; import * as B from './c24b.js'; import * as C from './c24c.js'; import * as D from './c24d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep24/' + tl)).json(); const k = await makeKit(sc, TL); props24(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
