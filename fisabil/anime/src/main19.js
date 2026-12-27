// case 18, whole film
import { makeKit, finish } from './kit18.js'; import { props18 } from './props18.js'; import * as A from './c18a.js'; import * as B from './c18b.js'; import * as C from './c18c.js'; import * as D from './c18d.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep18/' + tl)).json(); const k = await makeKit(sc, TL); props18(k); for (const m of [A, B, C, D]) m.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
