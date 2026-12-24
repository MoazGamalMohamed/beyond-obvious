// case 20, whole film
import { makeKit, finish } from './kit20.js'; import { props20 } from './props20.js'; import * as A from './c20a.js'; import * as B from './c20b.js'; import * as C from './c20c.js'; import * as D from './c20d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep20/' + tl)).json(); const k = await makeKit(sc, TL); props20(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
