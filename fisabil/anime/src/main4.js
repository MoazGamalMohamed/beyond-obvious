// case 3, whole film
import { makeKit, finish } from './kit3.js'; import { props } from './p3.js'; import * as A from './c3a.js'; import * as B from './c3b.js'; import * as D from './c3c.js'; import * as F from './c3d.js'; import * as X from './c3e.js';
window.boot = async (sc, tl) => { const TL = await (await fetch('/ep3/' + tl)).json(); const k = await makeKit(sc, TL); k.pr = props(k); A.build(k); B.build(k); D.build(k); F.build(k); X.build(k); window.M = finish(k); return { shots: M.shots, end: TL.end }; };
window.shoot = (f, q) => { M.draw(f); return M.st.cv.toDataURL('image/jpeg', q); };
