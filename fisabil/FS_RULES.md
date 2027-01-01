# Fi Sabil (في سبيل العلم) — Master Rule Book

> **One place for every rule moaz has given for the Arabic (FS) videos**, so a note never gets lost and he never has to repeat himself. This file is **binding on every FS production path**. Every lane loads it and must obey it:
> daily shorts (A/B), true-story shorts (T), Physics-of-Danger shorts (P) and films (F), ultra-shorts (U), the standard-Arabic how-it's-built / puzzle line (H/Q), and the lab line «طازة من المعمل» (L).
>
> _Last updated 2026-12-20._

### How to read a rule
Each rule is short, in **moaz's own words where possible**, with the **date** he gave it. Tags:
- **[GATE]** — enforced automatically; a take or script that breaks it is refused. The file that enforces it is named.
- **[EAR]** — the machines cannot hear this; **moaz's ear** (or his own reference reading) is the judge. Handle with extra care.
- **[PROCESS]** — how we work, not a property of the audio/video.

### The two companion files (do not retype their contents here)
- **`fisabil/EGYPTIAN_CORRECTIONS.md`** — every pronunciation mistake ever found and where it is now blocked. Auto-generated from the gate's own files; always current.
- **`fisabil/MOAZ_RULES.md`** — the quick per-word ruling table, auto-synced with the lexicon.

This file is the **index and the rules those two do not carry** (voices, language, music, visuals, facts, publishing, process). For the exhaustive per-word pronunciation list, read the two companions; for everything else, read here.

---

## 0. Scope & the published-video policy  [PROCESS]

- **Quality first, on every video (general rule for ALL channels).** moaz, 2026-12-20: *"QUALITY OF THE VIDEO IS THE MOST IMPORTANT THING AND CORRECT SPELLING OF COURSE, MAKING SURE THAT ONE HOOK LEADS TO THE NEXT, ALL VIRAL CRIETERIA ARE SATISFIED. THIS IS GENREAL RULE FOR ALL VIDEOS ON ALL CHANNELS."* So for FS: (1) quality beats the date, and a short that is not top quality is held, not shipped; (2) every Arabic and English word on screen, in the title, caption, hashtags and first comment is spelled right (Arabic spelling and diacritics per §2-§3); (3) each beat ends on a new question or tease that leads into the next, and the ending leads to the next video; (4) every item of the viral criteria in `VIRAL_PLAYBOOK.md` (RULE #0 and the A-F gate, incl. B6 hook chain and E5 spelling) passes. **[PROCESS + GATE: viral_check per episode]**
- **Already-live videos stay as they are — but keep the notes.** moaz, 2026-12-19: *"Anything went live leave it but keep my notes."* and *"collect all my scattered notes and use it."* → Do **not** touch, re-voice or replace any FS video that is already live. Every rule below still stands and applies to **everything not yet published**. _(This is the current policy. It supersedes the Dec 19 01:57Z push to "check + fix + replace published videos" and restores the Dec 17 07:13Z line: "any published video should be fine.")_
- **Quality bar — hold, never ship to hit a date.** moaz, Dec 7: nothing Arabic is published unless it is **genuinely native-level Egyptian, top quality**. He will not review every video. A short that is not clean by its slot is **HELD** (slot skipped), never shipped to make a date.
- **Every fix becomes a permanent, tested rule.** moaz, Dec 17 07:06Z: *"every fix must become a tested rule"* — the gate must reject the old bad take, and all already-voiced episodes get swept for the same error. moaz, Dec 16 20:02Z: *"are you keeping all these corrections or start each video from scratch!!!"* → all fixes are **general**, never per-video.
- **Don't repeat mistakes — fix the whole family.** moaz, Dec 17: *"why the mistakes keep repeating!!! DON'T REPEAT MISTAKES."* A ruling on one word (e.g. تلتمية) must be written for its whole family (تسعمية, ربعمية, …), never one word.
- **No step back (no regression).** moaz, Dec 17 18:56Z: *"always improve please, we don't wanna take step back."* Every new sample must be at least as good as the last one he heard: lines he did not ask to change stay **byte-identical**, every word he already approved still passes, pace stays within tolerance. **[GATE `fs_noregress.py` — run before every sample]**

---

## 1. Voices & identity

- **Two voices, locked — never a third.** moaz, Dec 9: *"lock the two identities before you start and don't jump to others."* The narration uses exactly two speakers; none of the other built-in VoiceTut voices may leak in for even one phrase (the "third voice").
  - **P = Proton = Mohammed** (male). **E = Electron = Mariam** (female). _(engine registry `fisabil_eps.VOICE`.)_
  - Every take and the shipped audio must still sound like its own speaker every second, or it is refused. **[GATE `eg_voicelock.py` + `eg_voiceid.py`, on each take and on shipped audio]**
  - The lock still misses drift his ear catches (e.g. A14, Dec 19). **His ear is final: re-voice only the line he names, don't guess which one. [EAR]**
- **Trained voices only.** moaz, Dec 14 17:09Z: *"only use the trained corrected voices, that is the whole point of spending weeks fixing them."*
  - Mohammed = **merged860** (LoRA r1..r5). Mariam = **mergedM3** (round-3 — her *original* sound with pronunciation corrected), **never r5**.
  - Every voicer (GitHub / Kaggle / Modal / local) must refuse to run without the trained models and must **log which model it used**; any stock take is refused at install. **[GATE `fs_gate_voice.py` + `fs_gate_install.py`]**
- **Never change the voice's SOUND — fix pronunciation only.** moaz, Dec 13 19:38Z (after a retrain changed Mariam's tone): reject any take whose sound changes; only the pronunciation is corrected. moaz, Dec 12: *"we only need one sound, use the one already done"* — the "convert my own reading into the voice" (Seed-VC) route was **rejected** (*"before was actually better man, that is annoying"*).
- **Don't write lines that make Mariam slide.** Dec 9: a Mariam line that **opens on a one-word exclamation** («يا سلام!», «طب…», «خلاص…», «حلو أوي!») slides to a male voice in the first second — don't write them.
- **Gender in scripts.** P usually speaks to E (female) → feminine forms (`-ik` with kasra, its own lexicon entry); bare forms are masculine (the viewer). Never mix genders inside one exchange; avoid a line ending in `-ik`. **[GATE]**

---

## 2. Language: Egyptian vs Standard Arabic (which line speaks which)

- **FS main lanes (A, B, P, T, U, F) = EGYPTIAN colloquial (masri), fun, never formal MSA.** moaz, Dec 5 (benchmark: Al-Daheeh / الدحيح). moaz, Dec 12: *"THIS IS ARABIC EGYPTIAN SO THE STANDARD IS DIFFERENT."* The "standard" to measure against is **moaz's own Egyptian reading**, never MSA. **[GATE hard-q, construct, `eg_native.py`]**
- **Line 6 «كيف تبني» / «لغز» (codes H / Q) = STANDARD Arabic (MSA).** moaz, Dec 19: one day how-things-are-built, next day a puzzle. *"NO SOUND OR PRONUNCIATION MISTAKES AT ALL."* Full i'rab: **kasra after every preposition** (من …) and at pauses, **hamza pronounced with its vowel**. Only standard words — no يعني; فيديو → المقطع; تشفط → تسحب. Voice = `edge-tts ar-SA-HamedNeural`. *"use the best reference instead of guessing."* **[GATE `howpuzzle/` `ear.py` + `refcheck.py`, `script_lint.py`]  [EAR]**
  - This voice drops mid-sentence tanween and swallows a hamza after a vowel → put every indefinite noun **before a pause** in waqf form (ـًا → ā, ة → ـَهْ); a colon is **not** a pause for it (use `.` or `،`). moaz wants tanween heard where the grammar needs it («جافاً»). **[GATE]**
- **Lab line «طازة من المعمل» (code L) = SILENT.** moaz, Dec 18 20:36Z: no narration — music + on-screen text only. Nothing to voice. On-screen Arabic must still be clean, correctly spelled.
- **Masri writing conventions** (Egyptian lanes): ضلمة, تضلم, دلوقتي, عشان, فين; tashkeel on minimal pairs; avoid loanwords the voice slurs (نيتروجين).

---

## 3. Pronunciation — words & word families

> **Principle (moaz, Dec 17):** every ruling is a **family** rule. **The full, current per-word list is `EGYPTIAN_CORRECTIONS.md` + the lexicon (`eg_lexicon.py`, source "moaz") + `MOAZ_RULES.md`.** Every new ruling is added *there*, not retyped here. Below are the families and the most-repeated rules.

- **Egyptian ق = glottal (hamza) by default.** قدام = أُدّام, الساقعة, قصاده are light. Real `/q/` only where moaz keeps it: **قنبلة / قنابل / قنبلتين, الإنقاذ / أنقذ / تنقذ / بينقذ, القوة, عملاق, القصة, القرن, عمق-family**. **[GATE `eg_vowels.QREQ` / `QFREE` / `QSAY`; hard-q listener]**
- **ج = hard G (Egyptian), light.** نيجيريا said as English "G" (نَايْجِيرْيَا); نيچيريا never intense. **[GATE geem]**
- **Hundreds** تلت / ربع / خمس / ست / سبع / تمن / تسع + مية: **damma** on the first vowel, said before the م. Put **و** between a hundred and the following number («تسعمية وأربعة»); ألف takes no و. Before a **counted noun** → construct **-ميت** («ربعميت شخص»). **[GATE]**
- **Water مَيَّة = HEAVY meem; hundred مِيَّة = light.** Both are AMBIG → always write the tashkeel. **Never write «في المية» for water.** moaz, Dec 19: *"I corrected this word مية before, I HATE THIS… I KEEP REPEATING MYSELF."* **[GATE `eg_emph` + `AMBIG`]**
- **Heavy letters ص ض ط ظ (and heavy م in مية)** — vowel F2 check against the voice's plain /a/. The model cannot fully hear ص vs س or heavy vs light م → those stay **[EAR]**. **[GATE `eg_emph.py`]**
- **Light vs heavy ر.** A fatha right after ر must reach F2 ≥ 0.78× the plain /a/ (رسمي is light). The listener flags are noisy → named suspects go to **[EAR]**. **[GATE `LIGHT_R`]**
- **Homograph verbs (shadda flips the meaning) — always write the tashkeel.** بِيِعْدِي (contagious) vs بِيْعَدِّي (pass); بيوصّل (convey) vs بيوصل (arrive); غرّقت (transitive) vs غِرْقِت (sank). **[GATE `AMBIG`; `fs_make check` refuses the bare word]**
- **CiCi past verbs** مشي / نسي / بقي / لقي / جري / صحي / رضي (+ و/ف, -ت/-وا): **kasra after the first letter**; never fed bare. **[GATE `fs_word_rules.py`]**
- **t + ط cluster** (بتطول, هتطول, وتطول) must be heard as two sounds, not merged; a ت+ط word heard without the t fails. **[GATE]**
- **ب before a final stop** (ظبط / ضبط / سبت / خبط / بالظبط) must be heard — but there is **no reliable detector** for «بالظبط», so avoid it in fixes or send it to **[EAR]**.
- **Final ت before a pause** must be heard (e.g. الموت, الوقت, كسبت). **[GATE]**
- **«كل» = kull (damma on ك);** in «كل اللي» the ل of كل must not run into اللي (a short separation). **No sliver/pause after «اللي»** (moaz says it in ~0.14 s). **[GATE separation + run-on checks]**
- **Numbers:** full numeral before مليار / مليون («تمانية مليار», not «تمن مليار»). Spoken as words in VO, digits on screen. **[GATE]**
- **Pace at the word level** (moaz, Dec 16: "letters were skimmed"): a rushed take is re-voiced slower (`FS_SPEED=0.9`); a skimmed word is fixed with a slow donor (`FS_SPEED=0.85`). **[GATE pace]**
- **Banned words / spellings.** **«يا لهوي»** (say «يا خبر!» / «يا نهار أبيض!»), **كاوتش → كوتش**, **شردقت → شرقت** (no د). The live list is `eg_lexicon.BANNED`. **[GATE `BANNED`; `fs_make check`]**
- **Reference of record:** moaz's own reading (Dec 16 recording, 743 lines + the Dec 8 full-script reading) is the per-word yardstick. We cannot hear the audio ourselves — what we "hear" is the gate's recognisers vs his reading; say so, never claim to listen. **[EAR via reference]**

---

## 4. Music, pace & energy

- **Music: clean, catchy, ducked under the voice.** Standing rule: music must be **catchy and appealing**, never droning or noisy; mixed quieter and ducked under the voice when anyone speaks. **[EAR]**
- **Clean audio, no background "noise".** moaz, Dec 8: the final mix must be clean — no hiss / background-noise artifacts, voice clearly on top. **[GATE clean-audio QA]  [EAR]**
- **No sharp cuts / comfort noise.** tighten must never cut to digital zero mid-sound (fades at every cut); pauses use **clean silence with fades**, never pasted room tone or speech. **[GATE `fs_prosody.smooth_cuts`]**
- **Pauses:** **no pause inside a sentence**; pause only at a full sentence or question boundary; moaz's own reading decides where. **[GATE `fs_pause_audit.py`]**
- **Pace & energy:** ~180 wpm feel, not rushed; a clause after a full stop gets ~0.6 s; the voice should rise and fall and sound **excited**, not flat. **[GATE pace]  [EAR energy]**
- **Line 6 (MSA) music.** moaz, Dec 19: multi-track was *"incoherent, use ONE music but smart"* → one track per episode, and the **music changes with the story** (hook → build → short stop + drop at the turn → bright payoff). It must be catchy and fit the vibe. Rejected tracks: Investigations, Sneaky Snitch, Hitman (heavy), Blip Stream. **[EAR]**
- **Music credit** (Kevin MacLeod, CC BY 4.0, and any CC BY track) is required in every publish description. **[PROCESS]**

---

## 5. Visuals, hook & titles

- **Cold-open hook, no intro, no spoken sign-off.** Drop the spoken "في سبيل العلم" end sign-off (moaz, Dec 5); a small watermark is fine.
- **Visuals SHOW what is said, as it is said.** moaz, Dec 5-6: not static talking characters — real visuals that act out each line and carry the viewer from one point to the next.
- **Frame 0 = the hook.** moaz, Dec 17 (on T002: *"hook and visuals not good… worst performance"*): frame 0 is a **bright hook scene with the hook caption** (it is the feed thumbnail) — no fade from black; the main figure is **large / close and moving in the first 2 s**. **[EAR]**
- **Titles: fact-first, curiosity-gap, Arabic.** The impossible fact first, clean spelling, ≤ 2 big lines (model T001 «وقعت من طيارة ٣ كيلومتر فوق الأمازون… وعاشت ✈️»). The on-screen title must be **Arabic, not English** (moaz, Dec 5). **[EAR]**
- **Default spine (all brands, incl. FS; moaz, Dec 9):** catchy start → straight into the topic with unusual info → one visual that goes to the point → broad-interest value.
- **Follow-conversion (moaz, Dec 8):** a brief ~1–2 s "follow" nudge right **after** the payoff; end on an **open loop** teasing the next video; pinned first comment = a question or next-video tease, **never** a subscribe/follow link.
- **Line 6 (MSA) visuals:** very colourful, fast scene changes, **crafted not noisy** (no decorative specks / bubbles / outline z-fighting); *"make it cool"*, more energy and vividness (moaz, Dec 19).
- **Lab line visuals:** bright daylight pop, thick outlines, sticker pops — the opposite of the dark lines.
- **Captions:** no harakat / shadda in on-screen captions (the display font hides the dots); on-screen labels use **only words from the script**.

---

## 6. Facts & content

- **Every video is a full, self-contained idea with a surprising, fun payoff** worth watching to the end — not a bare factoid (moaz, Dec 5). Teach something **and** be fun.
- **Facts true to scale.** moaz, Dec 17: a "whole city danced" becomes «مِيَّات الناس في مدينة واحدة»; count people with the real number and the right noun (92 راكب, not «واحد»).
- **Lab line «طازة من المعمل»:** one named peer-reviewed study per episode, numbers read **from the source** (not viral posts), a Retraction Watch check, the honest limit said aloud, **no health advice**; avoid politics, religion, alcohol, romance.
- **Line 6:** original episodes; *"use the best reference instead of guessing."*
- **No repeats:** daily Physics-of-Danger topics (J12–J90) must not repeat the films' topics (J01–J11); remove any duplicate video, keep what is already posted (moaz, Dec 13).

---

## 7. Publishing & verification

- **Hold, don't ship.** A short that is not clean by its slot is held; the slot is skipped (moaz, Dec 7).
- **Verify on the shipped audio.** Check each named word by the **phones of the wav that actually ships** — never trust the swap's "OK" or the pre-swap take JSON (Dec 19).
- **No-regression check before every sample** (see §0). **[GATE `fs_noregress.py`]**
- **Platforms:** all 5 — YouTube, TikTok, Instagram, Facebook, Threads. Current FS slots (UTC): A 17:00, B 20:00, P 13:00, T 18:30, line 6 21:00, lab 15:00. Report **per channel**, never aggregate.
- **Daily live verification:** the daily-posting routine checks every FS account against what is **actually live**, and catches up any gap the same day.
- **Invitation Shorts (on top of the daily 3).** moaz, 2027-01-01: *"make shorts out of it, where we have sort of self contained short and we invite the audience to watch the full lecture or movie … make sure the video does add value and engaging as any other short … (not too demanding of course)"*. One complete idea with its answer, new vertical pictures (never a crop or a trailer), one light invitation in the last seconds that names the full video, out only after that video is public, never «بكرة». Ids FS-E101 and up. Code and texts: `fisabil/invite/`. **[PROCESS]**

---

## 8. How we fix & edit  [PROCESS]

- **Only change what moaz names.** moaz, Dec 16 20:39Z (angry): *"only change the one I told you… why you messed up other stuff!!!"* — never re-voice a whole line or "improve" other lines. Method = **SPLICE**: keep the last version he heard as the base, voice donor takes, splice in **only** the named words; the join must show no doubled or missing consonant. **[GATE `fs_swap.py` join + `fs_noregress.py`]**
- **Fast edits.** moaz, Dec 19: a fix is **only the changed line/scene, never days**; get it right the first time; edits in **minutes, not hours**.
- **When a word fails in every form → reword** the line with words the voice says right (keep moaz's meaning).
- **New-word route:** follow `fisabil/VOICE_FIX_ROUTE.md` — find a line where it was already right and copy that feeding, offer 3 short versions, let moaz pick, then **lock his pick** in `eg_lexicon.py` (source "moaz"), add it to `MOAZ_HEARD`, and ban the wrong spelling in `BANNED`.
- **Never mix brands / channels.**
- **Be economical.** Small runs, short samples fast; keep the GitHub job count low enough that posting crons always have free slots; never stack queued FS runs.

---

## 9. Enforcement map (quick reference)

| Rule group | Enforced in | Kind |
|---|---|---|
| Two locked voices / no third voice | `eg_voicelock.py`, `eg_voiceid.py` | GATE + EAR |
| Trained models only (merged860 / mergedM3) | `fs_gate_voice.py`, `fs_gate_install.py` | GATE |
| Per-word Egyptian pronunciation | `eg_lexicon.py` (source "moaz"), `EGYPTIAN_CORRECTIONS.md`, `MOAZ_RULES.md` | GATE |
| Hard-q / QREQ / QFREE / geem / heavy letters | `eg_vowels.py`, `eg_emph.py`, `fs_gate.py` | GATE |
| Homographs & families, final ت, t+ط, CiCi verbs | `eg_lexicon.AMBIG`, `fs_word_rules.py`, `eg_timing.py` | GATE |
| Banned words/spellings | `eg_lexicon.BANNED` | GATE |
| Pauses / pace / clean cuts | `fs_pause_audit.py`, `fs_pace.py`, `fs_prosody.py` | GATE |
| No regression | `fs_noregress.py` | GATE |
| Standard-Arabic line (H/Q) | `howpuzzle/` `ear.py`, `refcheck.py`, `script_lint.py` | GATE + EAR |
| Music / energy / hook / titles / facts true-to-scale | moaz's ear + this file | EAR |
| Published-video policy, only-change-what-he-names, splice, economy | this file + `fs_swap.py` | PROCESS + GATE |

**Binding loader:** `fisabil/fs_rules.py` ships beside this file. Every FS entry point calls `fs_rules.assert_binding()` at startup so a run refuses to proceed if this rule book is missing, prints where it is, and exposes the machine-checkable invariants (voices, trained models, banned words, per-line language, published policy). The machine-readable copy is `fisabil/fs_rules.json`.
