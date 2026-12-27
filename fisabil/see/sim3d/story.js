// Shared story clock for every 3D what-if episode (moaz Dec 20: question big from frame 0 and kept on screen,
// numbers always labelled, end state first, rewind, one clear caption per stage, comment question at the end).
//
// makeEpisode({
//   title: 'لو ...؟',                    question on the gold block, whole video
//   hook: 'ده شكل المدينة بعد ...',       caption over the end state (frame 0)
//   end: 120,                             value of the main variable at the end (d)
//   stages: [[t0, t1, shot, d0, d1, caption, fact], ...]   (first stage starts at 4.3 s = day 0 baseline)
//   shots: {NAME: {p, p2, look, look2, fov}}, hookShot: 'NAME',
//   num: d => 'big number text', lbl: 'what the big number is', day: d => 'small line above it',
//   stats: d => ['red bullet', ...], state: (d, t) => ({extra fields for draw/update}),
//   ask: 'comment question', dur: 38,
// })
export const AR = n => String(n).replace(/[0-9]/g, c => '٠١٢٣٤٥٦٧٨٩'[c]);
export const ARN = n => AR(Math.round(n).toLocaleString('en')).replace(/,/g, '٬');
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const io = x => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };

/** Big numbers in Egyptian words for the HUD ("٣ مليون", "٢ مليار"). */
export function bigWords(n) {
  if (n >= 1e9) return AR(+(n / 1e9).toFixed(n < 1e10 ? 1 : 0)) + ' مليار';
  if (n >= 1e6) return AR(+(n / 1e6).toFixed(n < 1e7 ? 1 : 0)) + ' مليون';
  return ARN(n);
}

import { SLATE, CHAIN } from './slate.js';
// next episode on air: CHAIN (real air order, from chain.txt) when the episode is in it, else the code order of SLATE
const nextTitle = title => { const L = CHAIN && CHAIN.some(r => r[1] === title) ? CHAIN : SLATE; const i = L.findIndex(r => r[1] === title); return i >= 0 && i + 1 < L.length ? L[i + 1][1] : ''; };

export function makeEpisode(E) {
  const DUR = E.dur || 38, REW0 = 3.0, REW1 = 4.3, ASK = DUR - 5;
  const S = E.shots, hook = S[E.hookShot];
  return {
    dur: DUR, fps: 30, meta: { title: E.title, reveal: E.reveal ?? null, ask: ASK, rew: [REW0, REW1], sound: E.sound || 'city' },
    init: E.init, update: E.update,
    frame(t) {
      let d, shot, k, cap = '', fact = '', rw = 0, flash = 0, scan = 0, capA = 1, sub = '', subA = 0;
      if (t < REW0) {
        d = E.end; shot = hook; k = 1 - (t / REW0) * 0.15; cap = E.hook;
      } else if (t < REW1) {
        const r = io(seg(t, REW0, REW1));
        d = E.end * (1 - r);
        const a = hook.p2 || hook.p, b = S[E.stages[0][2]] || (E.state && E.state(0, REW1).shot) || hook;
        shot = { p: a.map((v, i) => v + (b.p[i] - v) * r), look: (hook.look2 || hook.look).map((v, i) => v + (b.look[i] - v) * r), fov: b.fov || 50 };
        k = 0; rw = 1; scan = 0.8; flash = 0.35 * (1 - Math.abs(r * 2 - 1)); capA = 0;
      } else {
        const s = E.stages.find(x => t >= x[0] && t < x[1]) || E.stages[E.stages.length - 1];
        k = seg(t, s[0], s[1]); shot = S[s[2]];
        d = s[3] + (s[4] - s[3]) * io(seg(t, s[0] + 0.3, s[1] - 0.3));
        cap = s[5]; fact = s[6] || '';
        capA = seg(t, s[0] + 0.45, s[0] + 0.75);
        if (t >= ASK) {
          cap = E.ask; capA = seg(t, ASK, ASK + 0.3);
          const nx = nextTitle(E.title); sub = nx ? (E.nextWord || 'تابع… الجاية: ') + nx : (E.askSub || 'اكتب رقمك في الكومنت… وتابع عشان «لو» الجاية'); subA = seg(t, ASK + 0.6, ASK + 0.9);
        }
      }
      const extra = E.state ? E.state(d, t) : {};
      return Object.assign({
        t, d, shot, k, fall: 0.0,
        title: E.title, titleA: t >= REW0 && t < REW1 ? 0.5 : 1,
        day: E.day ? E.day(d) : 'اليوم ' + AR(Math.floor(d + 1e-6)),
        big: E.num(d), lbl: typeof E.lbl === 'function' ? E.lbl(d) : E.lbl, fact, factA: fact ? 1 : 0,
        stats: E.stats ? E.stats(d) : [], bar: d / E.end, hudA: t >= REW0 && t < REW1 ? 0.6 : 1,
        cap, capA, sub, subA, rw, flash, scan,
      }, extra);
    },
  };
}
