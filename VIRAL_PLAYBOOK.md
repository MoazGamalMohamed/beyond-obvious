# Viral Playbook — titles & first frames

Standing content rule for **every brand** (Beyond Obvious, What If Lab, Idiom Zoo, Fi Sabil Al-Ilm / فى سبيل العلم).
Every new episode must follow this for both the **on-platform title** (the first line of
its `caption`, and the YouTube title) and the **first frame / thumbnail** (the rendered
`cover_overlay`). Keep each brand's voice and characters separate — same *technique*, not
the same content.

> Origin: moaz compared our shorts to the viral ones in his feed
> (2026-11-28). Theirs pulled the eye; ours read like a textbook caption.

## 1. Titles — open a curiosity gap, never spoil the answer

The whole job of the title is to make someone *need* to watch. The viral references work
because the payoff is withheld:

- "Why He Puts Bombs on the Railroad Track"  ← you have no idea why → you click
- "How Did Ancient Humans Sleep Without AC? 🥵"
- "What Would Happen If Africa Split In Two?"

**Do**
- Lead with the surprising question, or a concrete almost-unbelievable claim.
- Keep it short and concrete. Favor "Why / How / What would happen if…".
- Make it personal/visual where you can ("He", "You", a named thing).
- At most **one** emoji, for emotion (🥵, 🤯), not decoration.
- Leave the mechanism *out* — the video is the reveal.

**Don't**
- Don't answer the question in the title. ❌ "Winter = Earth far from the Sun? Nope."
  (This tells them the answer is *no* before they watch.)
  ✅ "If winter isn't the Sun pulling away, what is it? ❄️"
- Don't sound like a lesson. ❌ "What does BREAK THE ICE really mean?"
  ✅ "He said 'break the ice' — so why is everyone frozen? 🧊"
- No emoji soup, no hashtag stuffing in the first line.

## 2. First frame / thumbnail — a tempting, character-driven scene

The first rendered frame IS the thumbnail in the feed. It must look like a moment you
walked in on, not a title card.

**Do**
- Put the brand character **mid-action** in an intriguing situation
  (BO = Noodle & Pip; WL = Watt the lightbulb; IZ = Kiki 🦜 & Bruno 🐶, Bruno mid-way through taking the idiom literally).
- Show tension or a question on screen, not the explanation.
- Big, readable cover line that teases (≤ ~5 words). Clear figure/ground.

**Don't**
- No static logo/plain-text card as frame 1.
- Don't reveal the payoff in the cover text.
- Fredoka (the render font) has **no arrow / ≈ / emoji glyphs** — in *rendered* text use
  words, ":" and "~". (Emoji are fine in the *platform caption*, just not baked into video.)

## 3. Where this lives in the pipeline

- Platform title  = first line of each item's `caption` in the schedule JSON
  (`schedule.json` for BO, `schedule_whatiflab.json`, `schedule_idiomzoo_*.json`).
- First frame/thumbnail = `cover_overlay` + `META(..., cap_y=…)` in each
  `src/episodes/epNNN_*.py` module (and the WL/IZ equivalents).
- Idiom Zoo: `iz_engine.draw_cover()` renders the cold open (first ~0.5–1.2 s): the pack's
  *gag* scene ~1 s in (Bruno mid-gag) + the episode's `cover` line from `idiom_bank.json`
  (falls back to `hook_text`). The old "IDIOM ZOO" logo card is gone. Each bank entry also
  carries its platform `title` (hook first, then the idiom in quotes for search, 1 emoji).
- Already-rendered, already-scheduled videos keep their covers unless re-rendered;
  retitling their captions (unposted items only) is safe and reversible.

## RULE #0: quality first, on every video, every channel (moaz, Dec 20 2026)
moaz's words: "Quality of the video is the most important thing and correct spelling of course, making sure that
one hook leads to the next, all viral criteria are satisfied. This is general rule for all videos on all channels."
This rule sits above everything else in this playbook. It binds every lane on every brand (BO, WL, IZ, FS): daily
shorts, ultra-shorts, long-form films, the cartoon lanes, the Feb-Mar batches and every new line. Fi Sabil follows
it together with `fisabil/FS_RULES.md`.
1. **Quality comes before the calendar.** A video that is not top quality does not ship. Fix it, or hold its slot.
2. **Correct spelling everywhere**: on-screen text, cover, end card, title, caption, description, hashtags and
   first comment. Gate items E2 + E5.
3. **One hook leads to the next.** Every beat closes on a new question, tease or half-revealed answer that pulls
   the viewer into the next beat, and the ending hands off to the next video. Gate item B6.
4. **Every viral criterion passes.** All of A-F below. Any FAIL means fix and re-render. Never ship a fail.
Videos that are already live stay as they are. The rule applies to every video that is not yet published.

## DEFAULT SPINE: how every video is built, every brand (moaz, Dec 9 2026)
Source: a viral TikTok moaz shared (https://www.tiktok.com/t/ZPNwTrN2P, reference only, not re-posted). His words:
"look at the catchy start, going to the topic with unusual information then we go with visual illustration that goes
to the point and its adding value and information that interest a lot of people as well. just keep these in mind so I
don't have to send it for every single video." This is the DEFAULT structure for every short, ultra-short and
long-form chapter on every brand (BO, WL, IZ, FS). The formats in rotation below are variations on it, not exceptions.
Already-built videos are not changed.
1. **Catchy start (0-1 s).** Open on the hook: a strange claim, question or image that stops the scroll (A1-A4).
2. **Straight into the topic with unusual information (by ~3 s).** No setup, no "did you know", no context lecture:
   the first spoken line already gives the surprising fact or points at the odd detail, something most people have
   never heard and want to know.
3. **A visual illustration that goes right to the point.** One clear picture or animation shows the mechanism
   (cutaway, diagram, side-by-side comparison, a number made visible). Narration and picture say the same thing at
   the same moment; no decorative B-roll in that beat.
4. **Real added value that interests a lot of people.** The viewer leaves knowing something true and useful about a
   broad-interest subject (the body, everyday life, nature, space, history, how things work). Prefer broad appeal
   over niche trivia.
Then the usual ending (D1-D3).
**Topic selection:** when picking or ranking new topics, keep the ones where (a) the unusual fact fits in the first
spoken line and (b) one visual can explain it. A topic that needs a long setup, or has no clear visual, gets a new
angle or is dropped. IZ keeps its sung format: the gag is the catchy start, the literal-vs-real meaning is the
unusual information, Bruno's staging is the illustration.

## 4. ✅ VIRAL CRITERIA: hard pass/fail gate for every episode, every brand
> The canonical, always-current list lives in `/mnt/project-files/studio/VIRAL_PLAYBOOK.md` (it has since gained A1 red-arrow covers, B5 tension and C3 creative-angle items). Production checks that copy; this one is a snapshot.
Standing rule from moaz (Dec 5 2026), so he never has to repeat it. Every episode of every brand must pass
ALL items before it is scheduled. Production ticks them at QA and saves the sheet next to the episode
(`viral_check.md`). Any FAIL means fix and re-render; never ship a fail. North star: **>70% average viewed**.

**A. Hook (first second)**
- [ ] A1. Frame 0 is a designed curiosity cover: a character mid-action + a teasing line (≤ 5 words). No logo card, no intro.
- [ ] A2. The hook (question, claim or gag) is on screen by 1.0 s; first spoken word by 1.0 s (Idiom Zoo: first sung word by 2.5 s, gag moving from frame 0).
- [ ] A3. The answer is withheld: not in the title, the cover, or the first 3 s.
- [ ] A4. Front-load the hottest moment (moaz, Dec 5, from MrBeast): the single most engaging, payoff-adjacent beat plays in the first ~2 s, with no slow build-up or ramp; only the final twist is held back for the loop ending. Extends A1-A3 (cold open, no intro). Pair it with best-in-class graphics in every beat to hold >70% viewed.
- [ ] A5. Spine step 2: the first spoken line goes straight into the topic with the unusual fact or odd detail (no setup, no generic intro). See DEFAULT SPINE.

**B. Pace and dynamism (never monotonic)**
- [ ] B1. No dead air: no silent gap over 0.8 s, no instrumental intro/outro tail (Idiom Zoo: `trim_dead_air.py` ran).
- [ ] B2. A visible change (cut, push-in, new element) at least every 2.5 s; no framing held over 3 s.
- [ ] B3. At least two characters reacting, with camera cuts to the reacting one and at least one energy swing (BO: the duo; IZ: Kiki & Bruno; WL: Watt + a reacting sidekick or prop).
- [ ] B4. At least one visual gag or "point the eye" cue (arrow, circle, zoom punch) on the key element.
- [ ] B6. One hook leads to the next (moaz, Dec 20): every beat closes on a new question, tease or half-revealed answer that pulls into the next beat, so there is never a moment with no open question; the ending hands off to the next video (D2). See RULE #0.

**C. Substance (real added value)**
- [ ] C1. One complete, self-contained idea: question, surprising payoff, then why it works in one plain line. Never a bare factoid.
- [ ] C2. The claim is true and checkable; source noted in the episode file (IZ: meaning and example correct).
- [ ] C4. Spine step 3: the key explanation is shown by one visual that goes straight to the point, timed with the narration (no decorative B-roll in that beat), on a subject that interests a lot of people. See DEFAULT SPINE.

**D. Ending**
- [ ] D1. Loopable: the last line or pose flows back into frame 0 (the kicker re-asks the hook or matches the opening).
- [ ] D2. Indirect follow nudge in the last ~3 s, on-brand, never "please subscribe" (see the lines below). It clears before the loop.
- [ ] D3. One easy comment question, in the ending or the caption.

**E. Finish bar (ffprobe + contact sheet)**
- [ ] E1. 1080x1920, 60 fps, H.264 CRF 18 + AAC; x1.34 supersample, motion blur, grade/bloom/grain; HUD and captions drawn after the blur (crisp, never ghosted).
- [ ] E2. Contact sheet every ~1.5 s: no cropped, overlapping or misspelled text; any math is real LaTeX.
- [ ] E3. Voice or vocals clearly on top of the music, about -14 LUFS; narration transcribes cleanly (Whisper).
- [ ] E4. No padding: every second earns its place (self-experiment ≤ 20 s; nothing over 60 s).
- [ ] E5. Correct spelling everywhere (moaz, Dec 20): every word on screen, on the cover and end card, and in the title, caption, description, hashtags and first comment is spelled right (English: spell-checked; Arabic: per `fisabil/FS_RULES.md`); names and numbers match the source. One typo = FAIL. See RULE #0.

**F. Packaging and drop**
- [ ] F1. Title = curiosity gap, never the answer, ≤ 1 emoji, short and concrete (IZ: hook question + the idiom in quotes).
- [ ] F2. Caption: the hook on line 1, 1-2 specific hashtags, AI-voice disclosure, music credit where needed.
- [ ] F3. A first/pinned comment written per episode in the schedule entry (item-level `first_comment`, which overrides the schedule-wide `_first_comment` on Instagram): a question that invites replies. It is posted from the brand account automatically: Instagram at publish, Facebook + Instagram backfill every 6 h (`meta_comments.yml` mode `first`), YouTube in the daily routine (`yt_comments.py first`). Without an item-level line, a generic brand line from `engage.py` is used (weaker). No platform API can pin; pinning is a manual click.
- [ ] F4. Scheduled only on this brand's own accounts (channel ids verified).

**Indirect follow nudge, per brand (D2):** a reason to come back, never a plea.
- Beyond Obvious: Pip or Noodle aside, e.g. "Tomorrow's is even weirder." + a winking + button.
- Self-experiment: "Try it on a friend. Tomorrow: another one your body can't refuse."
- What If Lab: Watt flicks on, e.g. "Next experiment drops tomorrow." + the + button.
- Idiom Zoo: built into `iz_engine.follow_nudge` ("Tomorrow: Bruno gets a NEW one wrong" + winking + button, last 3 s; per-episode text via config `nudge`).
- Fi Sabil Al-Ilm: fun Egyptian Arabic (masri), never formal MSA, e.g. "بكرة معلومة أغرب، متفوتهاش 😉". All on-screen text, captions and the `first_comment` in masri too.

## Format in rotation: Explain the familiar-but-never-explained (moaz, Dec 5 2026)
Source: a reel moaz shared (FB reel 29884676694472966). Take an everyday, instantly recognizable thing
(object, shape, body feature, material) that everyone has seen but no one has had explained, and reveal WHY it
looks or works that way. High relatability plus genuine surprise ("I've seen this a thousand times and never knew").
- **Fit:** Beyond Obvious (everyday science, the duo) and What If Lab (Watt's experiment angle); Fi Sabil may
  adapt it in masri in its own identity. Same technique, never the same episode across brands. Idiom Zoo stays sung idioms.
- **Shape:** open ON the familiar thing with the odd detail pointed out (A4: hottest moment first), ask "why
  is it like that?", reveal the real reason with one clear visual, end on a loopable kicker.
- **Accuracy:** a checkable source for the reason (engineering, history or science reference); no folk explanations.
- **Seed ideas (verify each):** why pencils are hexagonal, why jeans have a tiny front pocket, why airplane windows
  are round, why bottle caps have 21 ridges, why the F and J keys have little bumps, why pizza boxes are square.
