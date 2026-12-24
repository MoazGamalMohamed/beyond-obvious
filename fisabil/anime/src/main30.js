// case 29, whole film
import { makeKit, finish } from './kit29.js'; import { props29 } from './props29.js'; import * as A from './c29a.js'; import * as B from './c29b.js'; import * as C from './c29c.js'; import * as D from './c29d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep29/' + tl)).json(); const k = await makeKit(sc, TL); props29(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
