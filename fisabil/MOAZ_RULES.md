# moaz's pronunciation rulings (all FS scripts inherit these)

Every ruling lives in code, so no script needs it repeated. Where each one is enforced:
LEX = `eg_lexicon.py` (word -> spoken form, source "moaz"), CTX = `fisabil_tts.ctx_spell` (context rule),
GATE = `fs_gate_voice.py` listener check (a take that breaks it is rejected), QREQ = `eg_vowels.QREQ` (real /q/).

| Word | Ruling | Where |
|---|---|---|
| قدام, ساقعة/الساقعة, قصاده | ق light, like a hamza | LEX + ALTS hamza, GATE (q heard = reject) |
| قنبلتين, قنبلة, قنابل | heavy ق (real q) | QREQ |
| مركب/المركب | kasra on ك; م light (not heavy) | LEX, GATE |
| يطلّعوا (bring up) | fatha on ط, shadda on ل | written يِطَلَّعُوا; GATE |
| ماتفوتش/متفوتش | shadda on و | LEX, GATE |
| هاريسون | short damma, no long u | LEX هَارِيسُن, GATE |
| سنة + year | sanat: fatha on ن, taa heard | eg_context.as_construct, GATE |
| متر | sukun on ت (mitr) | LEX, GATE |
| ولا (nor) | no shadda: wala | CTX (question "or" keeps walla), GATE |
| تلات + noun | talat (تلت أيام) | CTX |
| شوية + noun | shuwayyit (taa heard); شوية شوية stays | CTX |
| لقى, لقوا | li'i, li'yu (not لاقى/لاقوا) | LEX (scripts use لقى/لقوا) |
| مد | fatha on م (madd) | LEX, GATE |
| اضّرب (was hit) | shadda on ض | written اِضَّرَب; GATE |
| بيخلص | no shadda on ل, fatha | LEX, GATE |
| نيجيريا | nai-, ج = G (English style) | LEX نَايْجِيرْيَا |
| وتلاتاشر | spelled with alif | script spelling + LEX |
| earlier (Dec 7-15) | سنة+number taa, خلص no shadda, فيه kasra, نص not وسط, بُكرة, مية heavy meem, counts of people = راكب/شخص, no «في المية», «يا لهوي»/«كاوتش»/«شردقت» banned | LEX / BANNED / gate |

Pace: moaz Dec 16 "letters were skimmed" -> rushed takes (gate "rushed") are re-voiced with FS_SPEED=0.9.
Reference: moaz's own reading (Dec 16 recording, 743 lines) is the per-word yardstick (FS_SSL_REF=1).

## Dec 16 22:30Z
- T002 line 8 word is «فيها» (not «فيه»), clearly heard. Root cause of "not clear": fs_prosody.tighten treated the soft
  ه + final vowel as silence (threshold 6 % of peak) and cut it. Now only true silence (2 %) is shortened, 25 ms fades.
  Applies to every future take.
- T003-T007: 143 new words added to LEX (Egyptian forms checked against his reading). ق kept as q (QREQ): والقنبلة,
  للقنبلتين, الإنقاذ, أنقذت, أنقذ. q allowed (QFREE, as he read them): القصة, الإرهاق, عملاق, القرن.
- Numbers: «مية» meaning hundred is written «مِيَّة» in scripts (T006 L6) so it is never read as water.

## Dec 17 (T003 — eight words moaz flagged, each made a general rule)
| Word (context) | Ruling | Where enforced |
|---|---|---|
| رحلة شغل, تلتمية كيلو | construct: the taa is SAID (-it): رِحْلِت شغل، تُلْتُمِيت كيلو | eg_context.CONSTRUCT + as_construct |
| على بعد (X) | distance = بُعْد (damma on ب), not بَعْد (after). «بعد تلات أيام» still = after | fisabil_tts.ctx_spell |
| ورجع | رِجِع: kasra, NO shadda on ج | LEX (already رِجِع) + story now runs the gate |
| وقعت | وِقْعِت: NO doubled ق | LEX |
| من كل اللي | ~~كِل kasra~~ REPLACED Dec 17 15:41Z: see the table below | fisabil_tts.ctx_spell |
| (ال/لل)قنبلتين | kasra on ب: قُنْبِلْتِين (ق stays heavy) | LEX |
| رسمي | LIGHT seen — the ر must not pull it to ص | LEX رَسْمِي + gate LIGHT_S (reject phone S) |

**Root causes (the recurring origins, so these never come back):**
1. **Construct-state taa before a noun** not decided → it defaulted to silent -a. Fix: every ة-noun+noun pair is decided (eg_context), and the story lane (T-codes) now runs the SAME gate as the A/B shorts, so no pair is ever left undecided.
2. **An emphatic letter pulls a neighbour heavy** (ر→ص in رسمي; the old ق/ج "formal pull"). Fix: light-letter guards in the gate (LIGHT_S; q/Q light-ق checks).
3. **Look-alike words** told apart only by context (بعد = after vs distance). Fix: context rules in ctx_spell, never a blind global respell.

## Dec 17 04:46Z (P014 — three words, all general)
| word | rule | where enforced |
|---|---|---|
| «بطارية عربيتك» | ة-noun + possessed noun (your car, my hand…) = construct, taa heard: battariyyit | eg_context._possessed (lexicon gloss your/my/his/…) + CONSTRUCT pair; gate "construct t missing" |
| «الهيدروجين» | ج = English-style [dʒ], like «نيجيريا» (loanword) | eg_lexicon.DJ_LOAN + ALTS (رودجين); fs_gate.geem_flags REQUIRES dʒ there, refuses it elsewhere |
| «آخر» / «وآخر» | alif with fatha: aakhir, never «oxer» | ALTS «أَاخِر»; fs_gate.akhir_flags on the IPA listener (the Arabic phone set missed it) |
Also: the Physics of Danger outro is ONE approved take (fisabil/reuse/<md5>), reused in every PoD short.

## moaz Dec 17 07:05Z (T003 v2) — and why two of these came back
| word | ruling | how it is enforced now |
|---|---|---|
| وقعت / ووقعت | ق with sukun (wiʔʕit) | ROOT CAUSE: FIRST_MODE fed ALTS[0] «وِءَعِت» (fatha) although LEX had his sukun. ALTS now «وِءْعِت», ووقعت LEX «وِوِقْعِت»; gate SUKUN_AFTER rejects a vowel heard after ق/ء; fs_rules_check.py makes the voicer refuse to run while any fed spelling contradicts a moaz word |
| تلتمية | damma on ت (tult-) | LEX already «تُلْتُمِيَّة»; the voice still said talt- → gate MOAZ_VOWEL3 «تلتمية»: t must be followed by u |
| من كل اللي | each word clear, not run together | swapped as one unit from a slower donor take (speed 0.9), no seam at the line start |
| (after عاش) | no odd transition | the old كل splice left a blip + overlap at the start of T003 L8 → whole «من كل اللي» from one take |
Proof (local listener, Dec 17): the new checks reject every old وقعت take (T003 L2/L6, P026, P037, U04, P021, P022, T001 L0/L3) and T003 L9 تلتمية; they pass T004 L0 «tultumiyya».
| الأكسجين / النيتروجين | same as الهيدروجين: loanword ج = English dʒ (general rule, Dec 17) | eg_lexicon DJ_LOAN + ALTS «…سِدْجِين»; gate requires dʒ |

## Dec 17 15:41Z (T003 v3 → v4)
| Word | His ruling | Rule (general) | Gate proof |
|---|---|---|---|
| كل | kull: DAMMA on ك (replaces the kasra note) | LEX كُلّ; ctx_spell no longer writes كِل | MOAZ_VOWEL3 «كل» k→u (whole word): v3 «k i l» REJECTED; A04/A102/A103/A114 «k u ll» pass |
| كل اللي | the ل of كل must not run into اللي (kul-lilli) | ctx_spell feeds «كُلّ إِللِّي» (glottal onset keeps them apart) | SEP_PAIR: energy dip at the boundary ≤ 0.30 of speech level; v3 = 1.31 (no break) REJECTED |
| رسمي | ر LIGHT, not heavy | LIGHT_R: the fatha after ر must keep its brightness | F2 of that fatha ≥ 0.78 × the voice's plain /a/ (heavy ر measured 0.60-0.76: T003 v3 رسمي 0.61, راجل, مرة; light ر in «الكبرى» 0.90). v3 REJECTED (0.61), B71 L5 rejected (0.69), A73 L5 passes (0.80) |
Root cause (رسمي): the phone listener has one symbol for ر and cannot hear heavy vs light; the old guard only
caught a ص. Heaviness is now measured on the vowel (same method as the heavy-letter check, eg_emph).
