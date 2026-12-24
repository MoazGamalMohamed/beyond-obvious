// case 25, whole film
import { makeKit, finish } from './kit25.js'; import { props25 } from './props25.js'; import * as A from './c25a.js'; import * as B from './c25b.js'; import * as C from './c25c.js'; import * as D from './c25d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep25/' + tl)).json(); const k = await makeKit(sc, TL); props25(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
