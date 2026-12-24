// case 21, whole film
import { makeKit, finish } from './kit21.js'; import { props21 } from './props21.js'; import * as A from './c21a.js'; import * as B from './c21b.js'; import * as C from './c21c.js'; import * as D from './c21d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep21/' + tl)).json(); const k = await makeKit(sc, TL); props21(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
