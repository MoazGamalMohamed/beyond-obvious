# Egyptian pronunciation corrections (Fi Sabil)

Every mistake found so far in the Arabic narration, and what now stops it from coming back. New videos inherit all of it automatically: every script is checked against these rules before voicing, and every take is listened to and refused unless it passes them.

This file is generated from the rules the gate uses (`python -I fs_corrections_doc.py`, also run by every `fs_make <code> check`). Do not edit it by hand: add the fix to the lexicon or gate and a line to `eg_corrections.ERRORS`.

## How a line is checked

1. **Script check** (`fs_make <code> check`): every word must have a verified Egyptian vocalization; ambiguous words must carry tashkeel; every taa-marbuta + next-word pair must be decided (construct -it or plain -a); every word is compared with native Egyptian speech.
2. **Every take is heard**: vowels and consonants word by word (phoneme model), the definite article, construct -it, MSA ق, heavy letters (vowel F2), the whole words (Whisper large-v3-turbo).
3. **The shipped audio is heard again** after trimming, plus the pause audit (no gap inside a sentence, a real pause after a question or a full sentence).
4. A line that fails is re-voiced with another input form; a line that never passes is reworded. Nothing renders while any line fails.

## Mistakes found and fixed

| Date | What was heard | Fix | Enforced in |
|---|---|---|---|
| 2026-12-05 | Harakat stripped by the voice: VoiceTut ignored all incoming tashkeel | the voice is fed our own vocalized string (normalize=False) | `fisabil_tts.build_input` |
| 2026-12-05 | نَفَس said نَفْس; تِضلم said تُضلم; مُستعمل said مِستعمل; لَفِّت said لفّات | moaz's vocalizations locked in the lexicon; every vowel of every take is checked by ear (phoneme model) | `eg_lexicon (source moaz) + eg_vowels.check_line` |
| 2026-12-05 | Blanket MSA-to-Egyptian letter swaps (ق→ء, ذ→ز on every word) made new errors | removed; only per-word spellings, ق kept where moaz said so (مستقيم, عميق) | `eg_lexicon, eg_vowels.QFREE` |
| 2026-12-05 | آخرك said ʕal-oxrak (dropped / wrong vowel on an ordinary word) | every vowel of every word is strict: dropped, extra or unclear = new take | `FS_STRICT=all, eg_vowels` |
| 2026-12-05 | Pauses inside a sentence (after بعد, inside لسه في السكة) | mid-phrase silences cut; the shipped audio is audited for gaps | `fs_prosody.tighten, fs_pause_audit` |
| 2026-12-06 | Words the voice cannot say in any spelling (هتضلم, عيّط, اتاوب, لحد...) | slip statistics from every take; check warns before voicing; line reworded | `fs_slips, fs_make check` |
| 2026-12-06 | مية read as hundred instead of water (and the reverse); ولا read as walla 'or' | مية/المية must carry tashkeel (AMBIG); never write ولا for 'not even' | `eg_lexicon.AMBIG, fs_make check` |
| 2026-12-07 | هيحصلنا without the shadda on lam | هَيِحْصَلِّنَا (moaz) | `eg_lexicon` |
| 2026-12-07 | ناحية الشرق said naḥya šarʔ: the ال and the construct t dropped | construct state decided per word pair (naḥyit iš-šarʔ); the article vowel and l must be heard | `eg_context.CONSTRUCT/PLAIN, eg_vowels._context_rules` |
| 2026-12-07 | أربعمية said in MSA | Egyptian hundreds: رُبْعُمِيَّة (moaz), construct -mīt | `eg_lexicon, eg_context` |
| 2026-12-07 | No pause after a question or a full sentence | minimum pause after ؟ . ! … inside a line, longer gaps between lines after them | `fs_prosody.ensure_beats, fs_pause_audit, fs_story.turn_gap` |
| 2026-12-07 | تلت with damma | تِلْت with kasra (moaz); also التِّلْت | `eg_lexicon` |
| 2026-12-07 | بسرعة الصاروخ: the ال of الصاروخ never said | article must be heard after a consonant / at a phrase start | `eg_vowels._context_rules` |
| 2026-12-07 | البلحة الناشفة said il-balaḥat | a plain taa marbuta said as -at fails | `eg_vowels._context_rules` |
| 2026-12-07 | مية (water) said with a light meem | heavy-letter check on the audio (vowel F2); the voice is fed the plain spelling «مية», which it says heavy | `eg_emph, eg_lexicon.ALTS/FIRST_MODE` |
| 2026-12-07 | قمر with a heavy MSA ق at the end of the video | ق heard as k/q in an Egyptian-ʔ word fails | `eg_vowels._context_rules` |
| 2026-12-07 | سانتي should sound like ص | صَانْتِي (moaz) + heavy-letter check | `eg_lexicon, eg_emph` |
| 2026-12-07 | سرعة ضوافرك: the final t of سرعة not heard | construct head must end in -it with a heard t | `eg_context, eg_vowels._context_rules` |
| 2026-12-07 | بيخبط with damma on ب | بِيِخْبَط (moaz) | `eg_lexicon` |
| 2026-12-07 | تخسري: س should be close to ص | تِخْصَرِي (moaz) + heavy-letter check | `eg_lexicon, eg_emph` |
| 2026-12-07 | «شوفتك بتتاوب وعديتني» said «شوفت توبك وعداني» (meaning changed) | line rewritten with moaz's harakat; whole-word listener (Whisper large-v3-turbo) must hear every content word | `eg_lexicon, fisabil_tts.unheard` |
| 2026-12-07 | Lexicon vowels never checked against real Egyptian speech | every word compared with ~81k native Egyptian utterances; 20 entries corrected (المَرِّيخ, مِسَاحة, جِناح, سُلفة, اِرْسِم, بِيِرْسِم, رَهِيب, سَرِيع, الأُكْسِجِين...); a script with an unreviewed disagreement is refused | `eg_ref + egref_index.json.gz, fs_make check` |
| 2026-12-07 | December rebuild: the voice could not say «ناحية الشرق», «بسرعة الصاروخ», «نفق», «محدش», «قبلها، الغاز» right in 24 takes each | lines reworded with words it says right (طيران عادي, زي الصاروخ, حفرة, هنموت من الزحمة, غاز أضعف); بتتاوب gets long-aa spellings | `eps/*.py, eg_lexicon.ALTS` |
| 2026-12-07 | After a construct t the article vowel was not required (surʕit ṣarūx passed) | the article's i must sound between the head's t and the sun letter; after a vowel (fi š-šams) the article is only a doubled letter, which the phoneme model cannot hear, so it is not judged there | `eg_vowels._context_rules` |
| 2026-12-07 | Pause after a full sentence flagged as too long at 0.45 s; raw takes shipped with no pause after ! | up to 0.6 s allowed after ؟ . ! …; the minimum pause is inserted on every shipped variant | `fs_pause_audit.SENT_MAX, fs_words` |
| 2026-12-07 | Voice failed in every take: قلب/لزقت with MSA q, ضايع (i lost), هعيش, الشمس/القطة/المتهم at a line start (article dropped), الدم after a vowel, ده after إزاي؟! | lines reworded (حطيت خوذتك, للشمس؟, هكسب وقت كتير, من الدور العاشر؟!, هسكن, دمك, دي بتلف, السكر بريء… والحفلة هي السبب); avoid تضييع (48/48 takes failed) | `eps/*.py, slip_stats.json` |
| 2026-12-07 | A line that passed raw but failed after trimming was never re-recorded, so it failed every fix pass | lines failing only on the shipped audio (phonemes, unheard word, pauses) get new takes, up to two rounds | `fs_make.words_and_pauses` |
| 2026-12-07 | More lines failed in every take: البلحة (a dropped), المية after عشان, كاوتش (loanword not heard), الفشار after !, نقطة مية (construct), طقطقت, فقاعة غاز (construct) | reworded: زي الزبيب, هي المية, بقت شبشب, ده الفشار, فيها مية محبوسة, بطقطق صوابعي كتير, فقاعة صغيرة بتبان فجأة | `eps/FS_B03, FS_B07, FS_B18` |
| 2026-12-07 | The check rejected vowels that native Egyptians themselves swallow or colour the same way (moaz: "when in doubt compare it with the Egyptian Arabic ... listen how the correct one is done and copy that") | every rejected word is checked on real native recordings with the same check; a vowel flag most natives also get at the same place is how the word is said and is waived (never for moaz's words, article, construct, ق) | `eg_native + egnative.json, eg_vowels.check_line` |
| 2026-12-07 | «زي الصاروخ»: the article i after the glide y was called missing on every shipped take | after a word ending in y/w the article vowel merges with the glide and cannot be heard apart (same as [i] after [j] inside a word): not judged there; after other consonants it is still required | `eg_vowels.b_need_vowel` |
| 2026-12-07 | A third voice on «ست شهور ليل» (A02): Mariam's take slid to a man's pitch (~105 Hz) for one phrase; every word was right, so the pronunciation check passed it (same drift in A19, B17 and 30+ held lines) | every phrase of every take and of the shipped audio must stay in its speaker's pitch range (one speaker per line); drifting takes are refused and re-recorded | `eg_voiceid, fisabil_tts.full_check + vo_gate` |
| 2026-12-08 | «التاوب بيعدي» (B05) said as biyʕaddi = passes, not biyiʕdi = is contagious (meaning changed) | بيعدي/بتعدي/يعدي/تعدي/هيعدي/هتعدي are homographs: a script must write the tashkeel of the sense it means (بِيِعْدِي contagious, بِيْعَدِّي pass), fs_make check refuses the bare word; B05 re-voiced: the voice could not hold the i of بِيِعْدِي in 36 takes, so L1 says «التاوب مُعْدِي», L4 «بيتعدي» | `eg_lexicon.AMBIG + LEX, fisabil_tts.missing_words` |
| 2026-12-08 | «تمن مليار» (A08): Egyptian counts billions with the full numeral | «تمانية مليار»; any short numeral (تلات … عشر) right before مليار/مليون is refused, the short form stays only before plural nouns (تمن دقايق, خمس تلاف) | `eg_lexicon.SHORT_NUM/BIG_NUM, fisabil_tts.missing_words` |
| 2026-12-08 | «يا لهوي» (B07, A01): moaz does not want this exclamation | «يا خبر!» (B07) / «يا نهار أبيض!» | `eg_lexicon.BANNED, fisabil_tts.missing_words` |
| 2026-12-08 | «نَفْسَها» (B06) said nafasha: an extra vowel on ف where the sukun is | target نَفْسَهَا kept; the phoneme check did not catch the inserted vowel -> checked against moaz's own reading | `native reference recording (moaz, pending)` |
| 2026-12-08 | «حباية» (B07) said with a single b, no shadda | target حَبَّايَة; gemination is now checked against moaz's reading | `native reference recording (moaz, pending)` |
| 2026-12-08 | «واحدة» (A08, B08) said with a short a after w | target وَاحْدَة (long aa); vowel length is now checked against moaz's reading | `native reference recording (moaz, pending)` |
| 2026-12-08 | «قبل» (A07) said with a heavy MSA q | Egyptian ʔabl (light, glottal); checked against moaz's reading | `native reference recording (moaz, pending)` |
| 2026-12-08 | «وتطول وتطول» (A07) sounded like a third speaker: Mohammed rose to 188 Hz (1.72x his normal) for 0.56 s, into the woman's range | a man's phrase at >= 1.65x his pitch for >= 0.3 s fails the take (only A07 L2 among 522 December phrases; B42 L2 in January) | `eg_voiceid.MALE_HIGH (vid2), every take + shipped audio` |
| 2026-12-08 | pauses inside a sentence (between words): a … was voiced as a full stop | … is now a comma for the voice and a comma-sized beat in the pause audit; once moaz has read the line, his own pauses decide where the voice may pause | `fisabil_tts.build_input, fs_words.script_beats, native_ref.beats/tts_breaks` |
| 2026-12-08 | «نَفْسَها» heard n e f ɛ s e: the inserted vowel was only checked on minimal-pair words | a clear vowel inside any word between two consonants the script joins with a sukun fails (also catches the MSA-like waḥeda in A08); a flag that moaz's own reading of the line also gets is waived | `eg_vowels._sukun_rule, native_ref.waive` |
| 2026-12-08 | lines whose meaning moaz had to explain while reading, or read with other words (his recording, heard through the Whisper transcript) | A09 «فتح عينه» -> «فاق»; A11 «بسرعة مِيَّة» -> «بسرعة مِيَّة في الساعة» (he added the unit; مية alone can be heard as water; «كيلو متر» is written كم by the listener); A20 «خُمس وزن البشر» (he read 'five times') -> «عشرين في المِيَّة من وزن البشر» (Schultheiss et al. 2022, PNAS); A21 «هيخبط زي القرصة» -> «هتحس بيه زي القرصة بس»; B18 «ده نَفَس طويل» -> «ده صبور أوي»; A33 «راجعة أنام على الأرض» -> «راجعة على الأرض» (his words); A34 «هيعلى» -> «هيعَلّيها» (his last take); A36 «اتنين بس؟!» -> «مرتين بس؟!» (his last take) | `eps/FS_*.py; a reworded line is held to the same words in his other lines (native_ref.waive, native_ref.uncovered)` |
| 2026-12-08 | «حبّاية» (B07) said with one b: the phoneme listener writes one b for a geminate, so shadda was never checked | every doubled consonant is TIMED against moaz's reading of the same line (forced alignment, rate-free ratio); a doubled consonant held < 0.45 of his fails the take and the shipped audio; the voice gets a doubled-letter spelling (حَبْبَايَة) when it keeps dropping it. Found the same in A12 وصحّوني, A16 حبّاية, B09 وشّي, B10 مخّي, B21 الدبّور | `eg_timing, native_ref.compare (nref2), fisabil_tts.full_check, eg_lexicon.ALTS` |
| 2026-12-08 | «واحدة» (A08, B08) heard with a short a by moaz | long vowels are timed against his reading too, but the measure cannot yet separate long from short a on single words (calibration on his own reading: long/short 1.67x on average, but single words overlap): reported, not gated | `eg_timing (info only)` |
| 2026-12-08 | lines the voice could not say right in any take after the checks against moaz's reading | A07 «هتتشد»/«بتتشد» (vowel pushed into the t-sh cluster) -> «هتطول زي المكرونة» / «الجاذبية بتسحب رجليك…»; B08 «بتوزّع الضغط» (il- dropped) -> «بتوزّع أي ضغط»; A09 «فاق» (always MSA q) -> «صحي»; A26 «في لحظة» (laḥẓa said luḥẓa) -> «في اللحظة», as in its line 1 | `eps/FS_A07, B08, A09, A26` |
| 2026-12-08 | «هيّ» (B15 L6) said with one y (shadda timing 0.68 vs moaz 1.7) | doubled-letter spelling هِيْيَ / وِهِيْيَ offered to the voice | `eg_lexicon.ALTS, eg_timing` |
| 2026-12-08 | January native pass: B26 «لفت» (laffit) and B34 «وهو» (wi-huwwa) said with a single consonant | doubled-letter spellings لَفْفِت / هُوْوَ / وِهُوْوَ offered to the voice | `eg_lexicon.ALTS, eg_timing` |
| 2026-12-08 | B18 L4 «قارن… فرق»: the voice said MSA q in every take | reworded to «ولما بص على الإيدين الاتنين… كانوا زي بعض بالظبط.» (every word in moaz's reading) | `eps/FS_B18` |
| 2026-12-08 | B26 «لفّت» held single even with the doubled spelling; A28 «كُلّ ليلة» said kulli | B26 -> «رجلي بتلف بالعكس!»; A28 -> «يا سلام! هصوره على طول.» (words from moaz's reading) | `eps/FS_B26, FS_A28` |
| 2026-12-08 | A09 «صحي» (vowel blurred in every take; moaz never said it) and A36 «موجود» (first a dropped) | A09 -> «…ولما الهوا دخل البدلة، الوعي رجع!»; A36 -> «ده الحوت الأزرق، ولسه عايش!» | `eps/FS_A09, FS_A36` |
| 2026-12-08 | A28 «يا سلام!» said salim + Mariam's pitch drift on that line in every round | -> «حلو أوي! هصوره على طول.» | `eps/FS_A28` |
| 2026-12-08 | January lines that failed every GPU/CPU take (one pass over all of them before re-voicing) | B38 البريزة -> «الحيطة دي ليها وش…»; B40 بيحلو -> أحلى; A42 شوية dropped; B44 سمعت dropped; A46 «في المسافات القصيرة» (MSA q) dropped; B46 القديمة (MSA q) -> «مع السنين»; B48 drift at the start -> «يا خبر… بَلَعْت…»; A52 هتفرملي/ساعتها -> «تقفي في مكانك على طول»; A54 عيني -> «رمشة العين… أسرع منها»; A56 كإنها -> «زي ما تكون», الذرات -> spoken الزَّرَّات (Egyptian z) | `eps/FS_*, eg_lexicon.ALTS, eg_context` |
| 2026-12-08 | A10 «والجيب» said with a soft ج (j) instead of the Egyptian hard g (moaz) | every ج-word must be heard with g, as moaz says it (his reading decides loanwords like جاكيت); the vowel checker had dʒ and g in one class, so it never saw it | `native_ref.jeem (shipped audio, nref3), native_ref.jeem_take (every take)` |
| 2026-12-08 | A10: a third voice (moaz): Mariam opened «بلية صغيرة…» at 0.69x her pitch for 0.64 s | low-pitch rule tightened to 0.72x for 0.5 s (the deepest long phrase in all 1577 voiced phrases; also A15 L0, A16 L2) | `eg_voiceid vid3` |
| 2026-12-08 | January GPU wave 3 (A27–A55 odd): 14 lines failed all 36 takes on the GPU, judged by the gate packed before moaz's reading existed (no waiver for flags he shares). Re-scored on CPU with today's gate first: A29 L3/L4 and A33 L4 now pass; the lines that still failed on the same word were reworded with words from his reading only: A27 L5 الدنيا, A37 L2 «بسرعة القطر» (construct), A39 L2 بيكبر, A41 L3 حلو, A43 L1/L3 فطر/عيش, A45 L2/L5 الضغط/الخاتم (ال at phrase start), A47 L1 لنص/المكعب, A51 L1/L5 الصقر/الصبح, A53 L1/L5 هتقدري/زحليقة (MSA q), A55 L3 المنبه | reword up front + re-voice on CPU (re-score GPU takes with today's gate before rewording) | `eps/FS_A27..A55` |
| 2026-12-08 | A36 L1 «لأ… ده الحوت الأزرق، ولسه عايش!» failed every take: الأزرق said with MSA q and no il-, عايش lost its long a | reworded to «لأ… ده الحوت… ولسه موجود في البحر!» (his words; the label still says الحوت الأزرق) | `eps/FS_A36` |
| 2026-12-08 | A41 L4 (بسرعة extra vowel, قوة MSA q) and A43 L3 (الغراب: il- dropped) failed every take again after the CPU re-voice | reworded: «اسحبي رجلِك بالراحة… لو شديتي مرة واحدة، الرمل هيبقى تقيل زي عربية!», «تحت الأرض؟! زي اللي في البيتزا؟» (his words) | `eps/FS_A41, eps/FS_A43` |
| 2026-12-08 | B48 L0 (voice drift on يا خبر, هتسكن U->e, في I->U) and L1 (soft ج in جسمِك) failed every take | reworded: «يا خبر… بَلَعْت اللبانة! يعني هتخرج بعد سبع سنين؟», «دي إشاعة… بطنِك مش بيهضمها، بس بيطلعها برا.» (his words) | `eps/FS_B48` |
| 2026-12-09 | A45 L2 (بيعصر dropped i, الكربون il- dropped), A47 L4 (5 s line: من/النص/ولو/للحرف slips) and A51 L3 (voice drift, السبورة shadda not held) failed every CPU take | reworded: «هناك ضغط رهيب… بيخلي الكربون ألماظ!», «لو مشيتي للحرف… هتحسي إنك طالعة جبل!», «نملة؟! يعني هقرا الكتاب من البيت اللي جنبنا؟» (his words) | `eps/FS_A45, A47, A51` |
| 2026-12-09 | A53 L0 فجأة: the voice put a vowel inside fag'a (sukun) in every take | dropped the word: «لو الاحتكاك اختفى… هنتزحلق كلنا على الأرض!» | `eps/FS_A53` |
| 2026-12-09 | A51 L3: the opening «نملة؟!» kept dropping into a deeper voice (drift) or نَمْلَة A->I | opening changed to «يا سلام!» (his words) | `eps/FS_A51` |
| 2026-12-09 | A53 L2 (هتتفك extra vowel where the script has a sukun, لوحدها dropped i), B55 L5 (هعمل extra vowel in every take) and B33 L2 (هو: shadda not held on the trimmed audio, 0.33 vs moaz 1.36) failed again | reworded: «ومفيش فيونكة تمسك… والمسامير هتخرج من الحيطان!», «خلاص… النافورة في الجنينة بس!», «اقسم العدد على تلاتة… والناتج يبقى المسافة!» (his words) | `eps/FS_A53, B55, B33` |
| 2026-12-09 | B37 L1 (البق: MSA q), B51 L2/L3/L5 (بتطول I->U; لحواجبي/حواجب: the voice drops the a of ḥawāgib) and B43 L2 (عقلة MSA q, وبيعدوا/على/إيد vowels) failed every take | reworded: «البرد لمس سقف بُقِك… فالعروق اتقفلت واتفتحت مرة واحدة.», «شعرة الراس عمرها سنين… لكن شعرة الحاجب عمرها شهرين بس!», «يعني مستحيل الحاجب يبقى ضفيرة؟», «يا خبر… الحاجب يبقى طويل زي شَعْري؟!», «يعني بيعدوا اتناشر حتة في صوابع إيد… وخمسة في التانية!» (his words) | `eps/FS_B37, B51, B43` |
| 2026-12-09 | B41 L3/L5 (يعيش I->A, ممكن extra u, عبقري dropped a), B49 L1 (بتضغط I->U every take), ultras U01 L1 (ماشية heard as مشي) and U03 L0 (الصرصار: il- dropped at phrase start) failed every take | reworded: «يعني عسل المطبخ ده… عمره ما بيبوظ؟», «يا سلام على النحل… وأنا الطبيخ بيبوظ مني في يوم!», «لما الأسانسير يبدأ يطلع… وزنِك على الميزان بيزيد!», «يعني أنا واقفة فوق شمس؟!», «ده الصرصار ممكن يعيش سبع أيام من غير راسه!» (his words) | `eps/FS_B41, B49, U01, U03` |
| 2026-12-09 | B51 L5 (voice drift to 0.56x on «يا خبر», الحاجب il- dropped) and ultra U08 L0 (القمر MSA q / il- dropped at phrase start, بيلف vowels) failed every take | reworded: «يا سلام… كده أحسن بكتير!», «ده القمر بيلف حوالين نَفْسُه… في نَفْس الوقت اللي بيلف فيه حوالين الأرض!» (a word before ال at phrase start, as in U03; his words) | `eps/FS_B51, U08` |
| 2026-12-09 | B35 L4 (للأوضة: ة said -at before اللي, A->U), B41 L2 again (فالبكتيريا), ultras U02 L1 (سانتي heard as صمتي/سنتي) and U04 L0 (Whisper writes the spoken number as digits, وتمنميت unheard) failed every take | reworded: «مش بيمسحها… بس ارجعي الأوضة تاني، وهتفتكري على طول!», «فيه مَيَّة قليلة أوي… فأي بكتيريا بتموت عطشانة!», «أيوه… الجاذبية بتكبس على الضهر طول اليوم!» (+١ سم stays on screen), «الهرم ده فضل أعلى مبنى في الدنيا… آلاف السنين!» (٣٨٠٠ stays on screen and in the caption; no spoken compound numbers) (his words) | `eps/FS_B35, B41, U02, U04` |
| 2026-12-09 | B27 L0/L1 (il- of الصباع/الوسطاني/الكبير dropped after a consonant), B27 L4 (يتطوي I->A, بيتكتف shadda), ultra U08 L0 again (القمر: MSA q every take) failed every take | reworded: «حط إيدك على الترابيزة… واطوي الوسطاني تحت.», «ارفع الكبير… سهل. والصغير… سهل.» (as «ارفع البنصر», which passes), «ولما الوسطاني ينزل… البنصر بينزل معاه!», «ده بيلف حوالين نَفْسُه… في نَفْس الوقت اللي بيلف فيه حوالين الأرض!» (القمر stays in the header, title and picture) (his words) | `eps/FS_B27, U08` |
| 2026-12-09 | film chunk F0104 L6 (لِلنُّصّ: I->U / extra U) and L8 (القُدَام: MSA q every take) failed every take | reworded: «ولقوا إن الرمل المبلول… بيقلل الشد النص تقريبًا!», «بالظبط… والمصريين زمان رسموا ده بنَفْسُهم.» (his words) | `films/FS_F01 (c4)` |
| 2026-12-09 | film chunk F0108 L1 («ناس» glued to «زيي» and unheard; بمَيَّة light in 2 of 3 takes) | reworded: «لأ… كانوا ناس زيي وزيك، بمَيَّة ورمل وحبال وعقل.» (a word before ناس so it stands alone; his words) | `films/FS_F01 (end)` |
| 2026-12-09 | B27 L1 again («ارفع الكبير»: il- dropped after ع every take; والصغير heavy/vowels) | reworded: «ارفع ده… سهل. وده… سهل.» (the thumb and the little finger pop up on «ده» / «وده»; his words) | `eps/FS_B27` |

## moaz's own corrections (25 words, never overridden)

| Word | Say it | Note |
|---|---|---|
| آخرك | آخْرَك | your limit, على آخرك = ʕala ʔaaxrak: the آ is a clear long FATHA (aa), never ʔuxrak/ʔoxrak (moaz r7) |
| أربعمية | رُبْعُمِيَّة |  |
| النَّفَس | النَّفَس | the breath |
| بيخبط | بِيِخْبَط |  |
| بِتِعْدِي | بِتِعْدِي | is contagious (f.) |
| بِيِعْدِي | بِيِعْدِي | is contagious (moaz, Dec 8) |
| تخسري | تِخْصَرِي |  |
| تضلم | تِضْلَم | gets dark |
| تلت | تِلْت |  |
| ربعمية | رُبْعُمِيَّة |  |
| سانتي | صَانْتِي |  |
| شوفتك | شُفْتَك |  |
| عميق | عَمِيق | deep (keep ق) |
| لفت | لَفِّت | went around (not laffaat) |
| لفّت | لَفِّت | went around (not laffaat) |
| مستعمل | مُسْتَعْمَل | used / second-hand (damma) |
| مستقيم | مُسْتَقِيم | straight (keep ق) |
| نَفَس | نَفَس | breath |
| هتضلم | هَتِضْلَم | will get dark (kasra on ت) |
| هيحصلنا | هَيِحْصَلِّنَا |  |
| هيخبط | هَيِخْبَط |  |
| وأربعمية | وِرُبْعُمِيَّة |  |
| وربعمية | وِرُبْعُمِيَّة |  |
| وعديتني | وِعَدِّيتْنِي |  |
| يِعْدِي | يِعْدِي | infects (subj.) |

## Corrected against native Egyptian speech (21 words)

Source: speech-conditioned tashkeel of ~81k native Egyptian utterances (Hugging Face `Rabe3/egyptian-arabic-tts-diacritized`).

| Word | Say it | Natives say |
|---|---|---|
| ارسم | اِرْسِم | أَرْسِمْ ×7 |
| الأكسجين | الأُكْسِجِين | الْأُكْسِجِينْ ×34, الْأُكْسِجِينِ ×1 |
| التلت | التِّلْت | التِّلْتِ ×4, التَّلَتْ ×1 |
| المريخ | المَرِّيخ | الْمَرِّيخْ ×86, الْمَرِيخْ ×52 |
| بتصرف | بِتِصْرِف | بِتِصْرِفْ ×14, بِتَصْرِفْ ×6 |
| بتنمو | بِتَنْمُو | بِتَنْمُو ×3, بِتَنْمُوّ ×1 |
| بجناحات | بِجِنَاحَات |  |
| بيرسم | بِيِرْسِم | بِيِرْسِمْ ×7, بِيرْسِمْ ×5 |
| بَلَعْت | بَلَعْت | بَلَعْتْ ×3, بَلَعَتْ ×3 |
| جناح | جِنَاح | جِنَاحْ ×14, جَنَاحْ ×4 |
| جناحات | جِنَاحَات | جِنَاحَاتْ ×1 |
| جناحها | جِنَاحْهَا | جِنَاحْهَا ×1 |
| رهيب | رَهِيب | رَهِيبْ ×50, رهِيبْ ×7 |
| سريع | سَرِيع | سَرِيعْ ×52, سَرِيعِ ×6 |
| سلفة | سُلْفَة | سُلْفَةْ ×2, سُلفة ×1 |
| شتيمة | شِتِيمَة | شِتِيمَةْ ×4 |
| مركبة | مَرْكَبَة | مُرَكَّبَةْ ×8, مَرْكَبَةْ ×4 |
| مساحة | مِسَاحَة | مِسَاحَةْ ×43, مِسَاحِةْ ×15 |
| مساحتها | مِسَاحِتْهَا | مِسَاحِتْهَا ×3, مِسَاحِتَهَا ×1 |
| ممتدة | مُمْتَدَّة | مُمْتَدَّةْ ×4 |
| وكمية | وِكِمِّيَّة | وِكِمِّيِّةِ ×2, وَكِمِّيَّةْ ×2 |

## Spoken-only spellings (what the voice is fed; captions never change)

| Word | Fed as (tried in order) | First take |
|---|---|---|
| آخرك | ءَاخْرَك / أَاخْرَك | tashkeel |
| الذرات | الزَّرَّات | tashkeel |
| المَيَّة | المية / الميه / المَيْيَة | alt0 |
| بتتاوب | بِتِتَّآوِب / بِتِتْتَاوِب | tashkeel |
| بكتيريا | بَكْتِرْيَا | tashkeel |
| تخسري | تِخْصْرِي / تخصري | tashkeel |
| تضلم | تِيضْلَم / تْ اِضْلَم | tashkeel |
| حباية | حَبْبَايَة / حَبْبَايِت | tashkeel |
| دقايق | دَآيِئ / دَأَايِأ | tashkeel |
| سانتي | صَنْتِي / صَنْتِى | tashkeel |
| لفت | لَفْفِت | tashkeel |
| مخي | مُخْخِي | tashkeel |
| مَيَّة | مية / ميه / مَيْيَة | alt0 |
| هتضلم | هَتِيضْلَم / هَتْ اِضْلَم | tashkeel |
| هو | هُوْوَ | tashkeel |
| هي | هِيْيَ | tashkeel |
| والحباية | وِالحَبْبَايَة | tashkeel |
| والدبور | وِالدَّبْبُور | tashkeel |
| وشي | وِشْشِي | tashkeel |
| وصحوني | وِصَحْحُونِي | tashkeel |
| وصحّوني | وِصَحْحُونِي | tashkeel |
| وهو | وِهُوْوَ | tashkeel |
| وهي | وِهِيْيَ | tashkeel |

## Words that must always carry tashkeel (two meanings)

الزهرة، الصدفة، المية، النفس، بتعدي، بلعت، بيعدي، تعدي، حب، شعر، صدفة، علم، معدي، ملك، مية، نفس، نفسي، نية، هتعدي، هيعدي، يعدي

## Construct state (iḍāfa): 64 pairs said with -it, 181 pairs kept -a

Said with -it: أسطوانة دهب، أنبوبة إزاز، إبرة الدبور، إبرة النحلة، بتاعة المخ، بسرعة ألف، بسرعة الصاروخ، بسرعة القطر، بسرعة مية، بطلة الكسل، تلتمية مليون، حاجة الإنسان، حباية رمل، حباية فشار، حتة حلاوة، حرارة آلاف، حرارة الأوضة، حرارة جسمك، حياة أجدادنا، خريطة اللسان، خوذة حد، دودة الودن، رمشة العين، رمشة عيني، ريحة الدم، ريحة الكتاب، ريحة المطر، ريحة دخان، زحافة خشب، ساعة ما، سرعة النور، سرعة ضوافرك، سكة الدم، سنة ألف، سنة ألفين، سنة المريخ، شعرة الحاجب، شعرة الراس، علامة الزائد، عيلة ملوك، فاتورة الكهربا، فرقة موسيقى، فرقعة البالونة، فقاعة غاز، قلة النوم، قماشة الماتادور، كوباية شاي، كوباية لبن، لدرجة إنها، للحظة الهجمة، ليلة الامتحان، محطة الفضاء، معرفة الوشوش، مية ألف، مية الأرض، مية البحر، مية جسمه، مية سنة، مية كيلو، ناحية الشرق، نقطة مية، وربعمية كيلو، وردية ليل، وسنة ألفين

## Heavy letters

Words with ص ض ط ظ, and water مَيَّة, must be heard heavy: the fatha next to the heavy letter must be backed (its F2 at most 0.92 × the voice's plain /a/; 0.85 for moaz's words and water). Measured on every take and on the shipped audio.

## Copied from native speakers (the same check run on real Egyptian recordings)

When the check rejects a word, real native speakers saying the same word are run through the exact same check (`eg_native`). If at least 50% of them (at least 4 clips) get the same flag at the same place, that is how Egyptians say the word, so the flag is waived for that word. Never waived: moaz's words, minimal pairs, the article, construct -it, taa marbuta, MSA ق, gender endings.

| Word | Target | Natives heard | Same as natives (waived) |
|---|---|---|---|
| اربعه | أَرْبَعَة | 6 | none: natives pass, so the voice must too |
| اكتر | أَكْتَر | 5 | none: natives pass, so the voice must too |
| الاستوا | الاِسْتِوَا | 0 | none: natives pass, so the voice must too |
| البلحه | البَلَحَة | 0 | none: natives pass, so the voice must too |
| البنصر | البِنْصِر | 0 | none: natives pass, so the voice must too |
| الجلد | الجِلْد | 4 | none: natives pass, so the voice must too |
| الحلو | الحِلْو | 7 | none: natives pass, so the voice must too |
| العين | العِين | 4 | none: natives pass, so the voice must too |
| القطه | القُطَّة | 5 | none: natives pass, so the voice must too |
| اللف | اللَّفّ | 6 | none: natives pass, so the voice must too |
| المتهم | المُتَّهَم | 7 | none: natives pass, so the voice must too |
| المحيط | المُحِيط | 8 | none: natives pass, so the voice must too |
| المريخ | المَرِّيخ | 2 | none: natives pass, so the voice must too |
| المنبه | المُنَبِّه | 3 | none: natives pass, so the voice must too |
| النهارده | النَّهَارْدَه | 3 | none: natives pass, so the voice must too |
| ان | إِنّ | 4 | none: natives pass, so the voice must too |
| انا | أَنَا | 6 | none: natives pass, so the voice must too |
| ايوه | أَيْوَه | 0 | none: natives pass, so the voice must too |
| بالعين | بِالعِين | 3 | none: natives pass, so the voice must too |
| بتتكون | بِتِتْكَوِّن | 2 | none: natives pass, so the voice must too |
| بتسمعه | بِتِسْمَعُه | 3 | none: natives pass, so the voice must too |
| بتطلع | بِتِطْلَع | 8 | I->A (unclear) @3 |
| بسرعه | بِسُرْعَة | 8 | none: natives pass, so the voice must too |
| بطعم | بِطَعْم | 2 | none: natives pass, so the voice must too |
| بعض | بَعْض | 8 | none: natives pass, so the voice must too |
| بيدق | بِيْدُقّ | 1 | none: natives pass, so the voice must too |
| بيرسم | بِيِرْسِم | 5 | none: natives pass, so the voice must too |
| بيطلع | بِيِطْلَع | 8 | none: natives pass, so the voice must too |
| بيعرف | بِيِعْرَف | 7 | dropped I* @1, I->A (unclear) @3 |
| بيعيد | بِيْعِيد | 5 | none: natives pass, so the voice must too |
| بيلف | بِيْلِفّ | 8 | none: natives pass, so the voice must too |
| بينقذني | بِيِنْقِذْنِي | 1 | none: natives pass, so the voice must too |
| تطول | تِطُول | 1 | none: natives pass, so the voice must too |
| تعمل | تِعْمِل | 8 | I->A (unclear) @1 |
| تمانيه | تَمَانْيَة | 7 | none: natives pass, so the voice must too |
| جرام | جِرَام | 4 | dropped I @1 |
| حد | حَدّ | 8 | extra vowel I @2 |
| حركه | حَرَكَة | 8 | none: natives pass, so the voice must too |
| حيوان | حَيَوَان | 7 | dropped A @3 |
| خلص | خِلِص | 3 | none: natives pass, so the voice must too |
| دراعك | دِرَاعَك | 2 | none: natives pass, so the voice must too |
| ده | دَه | 8 | none: natives pass, so the voice must too |
| ديناصور | دِينَاصُور | 0 | none: natives pass, so the voice must too |
| رجع | رِجِع | 3 | none: natives pass, so the voice must too |
| رجعت | رِجْعِت | 3 | none: natives pass, so the voice must too |
| ساقع | سَاقِع | 1 | none: natives pass, so the voice must too |
| شويه | شُوَيَّة | 4 | dropped U @1 |
| صغيره | صُغَيَّرَة | 5 | none: natives pass, so the voice must too |
| ضايع | ضَايِع | 3 | none: natives pass, so the voice must too |
| طلعناه | طَلَّعْنَاه | 1 | none: natives pass, so the voice must too |
| عد | عِدّ | 1 | none: natives pass, so the voice must too |
| عطشانه | عَطْشَانَة | 2 | none: natives pass, so the voice must too |
| عقارب | عَقَارِب | 4 | none: natives pass, so the voice must too |
| عيد | عِيد | 8 | none: natives pass, so the voice must too |
| فاضيه | فَاضْيَة | 6 | none: natives pass, so the voice must too |
| لوحدها | لِوَحْدَهَا | 3 | none: natives pass, so the voice must too |
| معانا | مَعَانَا | 7 | dropped A @3 |
| من | مِن | 8 | none: natives pass, so the voice must too |
| هتطلع | هَتِطْلَع | 8 | none: natives pass, so the voice must too |
| هعيش | هَعِيش | 2 | none: natives pass, so the voice must too |
| هلبس | هَلْبِس | 2 | none: natives pass, so the voice must too |
| هيصدقه | هَيْصَدَّقُه | 0 | none: natives pass, so the voice must too |
| وجوه | وِجُوَّه | 2 | none: natives pass, so the voice must too |
| وربع | وِرُبْع | 4 | extra vowel A @4 |
| وسبعين | وِسَبْعِين | 0 | none: natives pass, so the voice must too |
| ولعت | وَلَّعِت | 4 | dropped I* @6 |
| ولف | وِلِفّ | 2 | none: natives pass, so the voice must too |

## Reviewed differences from the native corpus (107 words kept on purpose)

| Word | Why ours stays |
|---|---|
| أأمن | aʔman = safer, not aʔammin |
| أحس | aḥass = more sensitive, not aḥiss |
| أربعين | Cairene arbiʕīn |
| أشد | ʔašidd = I pull (A41) |
| إننا | Egyptian innina |
| اتبنت | Egyptian -it |
| استني | fem. imperative istanni |
| اسمك | fem. -ik |
| اشمعنى | išmiʕna |
| الدقيقة | Cairene id-diʔīʔa |
| الزهرة | Venus (iz-zuhara) |
| الصدفة | shell (iṣ-ṣadafa, B30) |
| الضعف | iḍ-ḍiʕf = double |
| المية | AMBIG water/percent |
| بإيدين | dual -ēn (house style ين) |
| بتاعة | final -a; construct decided in eg_context |
| بتترسم | Egyptian bititrisim |
| بتتقطع | form itʔaṭaʕ |
| بتتكسر | Egyptian bititkisir |
| بتعلي | transitive bitʕalli = turns up (the corpus's bitiʕla = rises is the intransitive verb) |
| بتغرق | bitiɣraʔ = sinks |
| بطنها | baṭnaha |
| بعيد | Cairene biʕīd |
| بعيدة | Cairene biʕīda |
| بقع | buʔaʕ |
| بقك | fem. -ik |
| بقي | my mouth (buʔʔi) |
| بقيت | biʔīt |
| بنفسك | fem. -ik |
| بنفسهم | binafsuhum (also said) |
| بيتحرق | Egyptian biyitḥiriʔ |
| بيتعدي | Egyptian biyitʕiddi |
| بيخلص | intransitive biyixlaṣ (it ends) |
| بيعلى | yiʕla rises (not yiʕalli) |
| بيقفل | biyʔaffil |
| بيقولك | fem. -ik (P talks to E) |
| بيوصلك | fem. -ik |
| تجربة | Cairene tagruba |
| تصحي | fem. tiṣḥi (P talks to E) |
| تقرب | tiʔrab = approach (B41) |
| تقيلة | tiʔīla |
| تكون | tikūn |
| جسمك | fem. -ik |
| جنيه | Cairene ginēh |
| جيبك | fem. -ik |
| حر | ḥarr = heat (not ḥurr free) |
| حصلت | Egyptian -it |
| خلص | Egyptian xiliṣ |
| دايناصور | dināṣōr |
| دخلت | Egyptian fem. past -it (daxalit) |
| دقيقة | Cairene diʔīʔa |
| ديناصور | dināṣōr |
| رجعت | Cairene rigʕit |
| رجلك | fem. -ik |
| زبالة | final -a (tagger writes ـه) |
| سنته | his year |
| شعرة | a hair (not his hair) |
| طلعت | Egyptian ṭilʕit |
| عالم | ʕālim = scientist (A14) |
| عقلة | knuckle |
| عمرك | fem. -ik |
| عملت | Egyptian -it |
| عندك | fem. form (P talks to E) |
| عيلة | final -a; construct decided in eg_context |
| غيرت | Egyptian -it |
| فلوس | Cairene filūs |
| فهمها | Egyptian fihimha |
| قريب | Cairene ʔurayyib |
| قريبة | Cairene ʔurayyiba |
| قريبه | ʔarību = his relative (A43) |
| قلبك | fem. -ik |
| قليلة | diminutive ʔulayyila |
| كإنك | fem. -ik |
| كانت | Egyptian kānit |
| كريم | cream (ays krīm) |
| لونها | lawwinha = colour it |
| متأكدة | Egyptian mitʔakkida |
| مخك | fem. -ik |
| مرتين | Cairene marritēn |
| مركب | boat |
| معدي | muʕdi = contagious (the corpus's maʕaddi = passing is the other sense) |
| مكانك | fem. -ik |
| مية | AMBIG water/hundred |
| ميتين | mitēn = 200, not mayyitīn (dead) |
| مِيت | mīt = hundred before a noun, not mayyit (dead) |
| نادى | nāda = called (verb), not nādi (club) |
| نفسك | fem. -ik |
| نفسي | AMBIG nafsi/nifsi, written with tashkeel |
| نية | raw (nayya) |
| هيروحوا | rawwaḥ = go home |
| هيكمل | intransitive hayikmal (won't be completed), not haykammil |
| وأقف | and I stand (not wāʔif) |
| واتفتحت | Egyptian -it |
| والجزر | ebb tide (gazr), not islands |
| وجسمك | fem. -ik |
| وحصلت | Egyptian -it |
| وحط | imperative ḥuṭṭ |
| ودنك | fem. -ik |
| وصل | Egyptian wiṣil |
| وعندنا | Egyptian ʕandina |
| وقلبك | fem. -ik |
| ولف | imperative liff |
| ونجح | nigiḥ |
| ونسيت | nisīt |
| ووصلت | Egyptian -it |
| يسرع | yisarraʕ |
| يقدم | yiʔdam |
