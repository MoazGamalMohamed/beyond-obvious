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

## 4. ✅ VIRAL CRITERIA: hard pass/fail gate for every episode, every brand
> The canonical, always-current list lives in `/mnt/project-files/studio/VIRAL_PLAYBOOK.md` (it has since gained A1 red-arrow covers, B5 tension and C3 creative-angle items). Production checks that copy; this one is a snapshot.
Standing rule from moaz (Dec 5 2026), so he never has to repeat it. Every episode of every brand must pass
ALL items before it is scheduled. Production ticks them at QA and saves the sheet next to the episode
(`viral_check.md`). Any FAIL means fix and re-render; never ship a fail. North star: **>70% average viewed**.

**A. Hook (first second)**
- [ ] A1. Frame 0 is a designed curiosity cover: a character mid-action + a teasing line (≤ 5 words). No logo card, no intro.
- [ ] A2. The hook (question, claim or gag) is on screen by 1.0 s; first spoken word by 1.0 s (Idiom Zoo: first sung word by 2.5 s, gag moving from frame 0).
- [ ] A3. The answer is withheld: not in the title, the cover, or the first 3 s.

**B. Pace and dynamism (never monotonic)**
- [ ] B1. No dead air: no silent gap over 0.8 s, no instrumental intro/outro tail (Idiom Zoo: `trim_dead_air.py` ran).
- [ ] B2. A visible change (cut, push-in, new element) at least every 2.5 s; no framing held over 3 s.
- [ ] B3. At least two characters reacting, with camera cuts to the reacting one and at least one energy swing (BO: the duo; IZ: Kiki & Bruno; WL: Watt + a reacting sidekick or prop).
- [ ] B4. At least one visual gag or "point the eye" cue (arrow, circle, zoom punch) on the key element.

**C. Substance (real added value)**
- [ ] C1. One complete, self-contained idea: question, surprising payoff, then why it works in one plain line. Never a bare factoid.
- [ ] C2. The claim is true and checkable; source noted in the episode file (IZ: meaning and example correct).

**D. Ending**
- [ ] D1. Loopable: the last line or pose flows back into frame 0 (the kicker re-asks the hook or matches the opening).
- [ ] D2. Indirect follow nudge in the last ~3 s, on-brand, never "please subscribe" (see the lines below). It clears before the loop.
- [ ] D3. One easy comment question, in the ending or the caption.

**E. Finish bar (ffprobe + contact sheet)**
- [ ] E1. 1080x1920, 60 fps, H.264 CRF 18 + AAC; x1.34 supersample, motion blur, grade/bloom/grain; HUD and captions drawn after the blur (crisp, never ghosted).
- [ ] E2. Contact sheet every ~1.5 s: no cropped, overlapping or misspelled text; any math is real LaTeX.
- [ ] E3. Voice or vocals clearly on top of the music, about -14 LUFS; narration transcribes cleanly (Whisper).
- [ ] E4. No padding: every second earns its place (self-experiment ≤ 20 s; nothing over 60 s).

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

## 5. Profiles & monetization readiness (2026)

Section 4 governs the *video*. This governs the *account it lands on* — the profile is what turns a
viral view into a follow, and the follow count is what unlocks money. Per-account status lives in
`MONETIZATION_READINESS.md`.

**Every program is follower/view-gated** — there is nothing to "switch on" while the accounts are
new. Keep every profile complete, correctly categorised and in good standing so monetization unlocks
the moment reach arrives. Current gates: YouTube 1,000 subs + (4,000 watch-hrs/12 mo or 10 M Shorts
views/90 d); TikTok 10,000 followers + 100 K views/30 d + videos **> 1 min**; Facebook Stars 500
followers/30 d, Subscriptions 5,000; Instagram Creator account + followers. (YouTube's bar rises on
Feb 1 2027 — current members are grandfathered, so crossing 1,000 subs before then locks in the
easier terms.)

**Account type matters, and one of them is a trap:**
- YouTube channels and Facebook Pages: already "professional" — keep them that way.
- Instagram: must be a **Creator (Professional)** account.
- TikTok: must stay a **PERSONAL public** account. Business accounts are **ineligible** for Creator
  Rewards, so do **not** switch TikTok to Business. (This corrects older setup notes that said to.)
- Never mark any channel or video "made for kids" — it disables the features monetization needs.

**Profile checklist, per account:** display name = the brand name (not the handle), filled bio that
says what the channel gives you and how often, link out to the brand's other accounts, brand avatar
and banner, correct category/country/language, search keywords (YouTube), a non-subscriber channel
trailer set to the current top performer, and series playlists. Keep the owner's personal or
off-brand playlists off a brand channel by setting them **unlisted** — never delete them.

**Brand separation (the one rule that outranks convenience):** never let one brand's CTA, hashtags
or comment text appear on another. Keep `_boost` / `_first_comment` in each brand's own schedule
file, and keep brand-generic lines in `engage.py` keyed per brand. F3 above owns the per-episode
comment itself and who posts it.
