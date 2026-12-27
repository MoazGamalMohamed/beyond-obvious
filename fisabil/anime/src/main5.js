// case 4, whole film
import { makeKit, finish } from './kit4.js'; import * as A from './c4a.js'; import * as B from './c4b.js'; import * as D from './c4c.js'; import * as F from './c4d.js'; import * as X from './c4e.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep4/' + tl)).json(); const k = await makeKit(sc, TL); A.build(k); B.build(k); D.build(k); F.build(k); X.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
