// case 17, whole film
import { makeKit, finish } from './kit17.js'; import { props17 } from './props17.js'; import * as A from './c17a.js'; import * as B from './c17b.js'; import * as C from './c17c.js'; import * as D from './c17d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep17/' + tl)).json(); const k = await makeKit(sc, TL); props17(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
