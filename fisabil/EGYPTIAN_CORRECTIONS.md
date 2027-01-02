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
| 2026-12-05 | آخرك said ʕal-oxrak (dropped / wrong vowel on an ordinary word) | every vowel of every word is strict: dropped, extra or unclear = new take (Dec 12: on the words moaz corrected and the minimal pairs; on other words it ranks the takes, see the Dec 12 entry) | `fisabil_tts.strict_set, eg_vowels` |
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
| 2026-12-09 | F0108 end L1 («بمَيَّة… وعقل»: MSA q in وعقل, dropped A in بمية (97% slip), I->A in وحبال; each take broke a different word) | reworded: «لأ… كانوا ناس زيي وزيك… استخدموا مَيَّة ورمل وحبال.» (his words; the brain stays in the next line's «صبر») | `films/FS_F01 (end)` |
| 2026-12-09 | F0200 cold L3 («بيغسل نَفْسُه؟! بمَيَّة وصابون؟»: extra vowel in بيغسل after tightening; بمية fails 97% of takes) | reworded: «بيغسل نَفْسُه؟! مَيَّة وصابون؟» (drops the slip-prone بمية; his words) | `films/FS_F02 (cold)` |
| 2026-12-09 | F0103 c3 L12 («وبكره نوصل عند الهرم… ونبات هناك.»: each take broke a different word: وبكره U->A, نوصل light ص, هناك A->I) | reworded: «وبكره نوصل الهرم.» (his words, fewer risky ones) | `films/FS_F01 (c3)` |
| 2026-12-09 | F0103 c3 L13 («ووقت الفيضان… المَيَّة كانت بتوصل لقنوات قريبة من الهرم.»: MSA q in وقت, لقنوات, قريبة every take) | reworded: «وفي الفيضان… النيل كان بيوصل جنب الهرم.» (no ق; his words) | `films/FS_F01 (c3)` |
| 2026-12-09 | F0204 c4 L8 (16 words; فضلوا vowel wrong in every take, plus رياضة / من / صاحيين) | reworded: «وفي تجربة… اللي ناموا لقوا حل لغز رياضة… أكتر من ضعف اللي كانوا صاحيين.» (no فضلوا, a breath mid-line; his words) | `films/FS_F02 (c4)` |
| 2026-12-09 | F0104 c4 L6 («ولقوا إن الرمل المبلول… بيقلل الشد…»: ولقوا broke in every take (MSA q / dropped vowels), بيقلل MSA q) | reworded: «طلع إن الرمل المبلول… بيخلي الشد النص تقريبًا!» (no ق; his words) | `films/FS_F01 (c4)` |
| 2026-12-09 | F0104 c4 L8 («والمصريين زمان…»: heavy ص not heard in every take) | reworded: «بالظبط… وده كان مرسوم من زمان.» (leads into the 4,000-year-old tomb painting; his words) | `films/FS_F01 (c4)` |
| 2026-12-09 | F0301 c1 L0 (13 words; il- of الحوض dropped after في, extra vowel in تلف) | reworded: «أول واحدة سهلة: السمكة الدهبي بتنسى على طول!» (states the myth in his words) | `films/FS_F03 (c1)` |
| 2026-12-09 | moaz: B38 (Jan 13) «وشكلها متخضة» is wrong, the word is مخضوضة (he also said مخضوضة in his reading) | B38 L0 + its sticker now «مخضوضة»; LEX مخضوضة = مَخْضُوضَة (source moaz; natives write مَخْضُوض) | `eps/FS_B38.py, eg_lexicon.LEX` |
| 2026-12-09 | moaz: «بتنقذ» said with a hamza (bitin'iz); it must keep ق (his reading: bitinqiz, binqiz, binqizni) | eg_vowels.QREQ: ق must be heard as q in بتنقذ/بينقذ/بينقذني/ينقذك (glottal or dropped = error); no hamza spellings for them (fisabil_tts.alts); LEX spoken ذ->ز as he says it, source moaz. Re-voiced B38 L2, A39 L5, B25 L5 | `eg_vowels.QREQ, fisabil_tts.alts, eg_lexicon.LEX` |
| 2026-12-09 | moaz: a THIRD voice still heard (Titan short A38 and maybe others): the voice model slides into the timbre of one of its OTHER built-in speakers for a phrase (A02 «ست شهور ليل» = Hassan, A10 «بلية صغيرة» = Ali) | eg_voicelock: Mohammed and Mariam are LOCKED before voicing (fixed reference clips + identity profile); every stretch of every take must be identified as its own speaker among all 20 voices the model knows, on every take and on the shipped audio; no pitch reshaping after the take (identity-safe flow) | `eg_voicelock.py, fisabil_tts.full_check, fs_words` |
| 2026-12-09 | film chunks failing after 3 voicing rounds: F0300 L1 (مصدقاها unclear), L5 (يلا unheard + drift); F0302 L0 (بيتجنن dropped i), L5 (قماشة/زرقا MSA q); F0101 L3/L4 (قد MSA q, المتوسط), L12 (عجلة dropped a); F0106 L5 (عضم/علاج dropped vowels) | reworded with words from moaz's film reading: «ناس كتير مصدقة الكلام ده… وهو غلط.», «بس لو طلعت أنا غلطانة في كله… متقولش لحد!», «طب والتور؟ بيهجم على اللون الأحمر!», «جربوا يحركوا قماشة لونها تاني… هجم عليهم بنَفْس الطريقة.», «والحجر الواحد وزنه تقريبًا… زي عربيتين.», «والأرض اللي تحته… زي سبع ملاعب كورة تقريبًا.», «من غير ونش… ولا حتى عربية.», «وكتير… وكان فيه علاج للعمال.» | `films/FS_F01 (c1, c6), films/FS_F03 (cold, c2)` |
| 2026-12-09 | F0208 end L3 failed 3 rounds: تصحي vowel unclear (I->O/U), شغال shadda not held (0.26 vs moaz 1.05) | reworded with words from moaz's reading: «وبكره الصبح… افتكري إن جسمِك كان بيشتغل طول الليل عشانِك.» | `films/FS_F02 (end)` |
| 2026-12-09 | A08 L4 failed 3 voice-lock rounds, a different word each time (بقى MSA q, a third-voice window, مننا/المصيبة) | dropped بقى (words from moaz's reading): «الأرض أتقل مننا بكتير أوي… بس المصيبة بعد النطة.» | `eps/FS_A08` |
| 2026-12-09 | A28 L2 «حلو أوي!» slid into a male voice (Ramy/Hassan) in every take for 3 rounds (voice lock) | reworded with words from moaz's reading: «يا سلام! هصوره على طول.» | `eps/FS_A28` |
| 2026-12-09 | Mariam lines that OPEN on a short exclamation («يا سلام!», «طب…», «خلاص…») slid into a male speaker in the first second (A28 L2, A51 L3, B40 L3/L5, Titan «خلاص»); other lines failed 3 rounds on one word (A23 جاذبية soft ج, A39 بينقذ/التلج, B46 يقدم MSA q, A31 أكبر, B41 عسل/المطبخ) | reworded with words from moaz's reading: A28 «أنا هصوره على طول!», A51 «يعني هقرا الكتاب من البيت اللي جنبنا؟!», B40 «والطماطم؟ ليه طعمها أحلى في الطيارة؟» + «يبقى هاخد طماطم في الشنطة!», B41 «يعني العسل ده… عمره ما بيبوظ؟», A23 «مفيش حاجة بتكبس على ضهرهم…», A39 «يعني التلج… هو اللي بيحمي السمك؟!», B46 «أيوه… وكل سنة، ريحته بتحلى أكتر!», A31 «حشرة أطول من الحمامة؟!». Rule for new scripts: don't open a Mariam line on a one-word exclamation. | `eps/FS_A28 A51 B40 B41 A23 A39 B46 A31` |
| 2026-12-09 | F0101 c1 L12 «ولا حتى عربية.»: عربية dropped a in every take for 3 rounds | reworded with words from moaz's reading: «من غير ونش… بالحبال بس.» (rope picture) | `films/FS_F01 (c1)` |
| 2026-12-09 | second-round failures: A28 L2 still slid to a male voice (Ramy) with «يا سلام!» and «أنا هصوره على طول!»; A23 بتكبس extra vowel; A41 L4 (5.4 s) failed on a different word each round (هيبقى/تقيل MSA q, الرمل, عربية); A42 النهارده dropped a, بزهق heard with q | A28 «ده أحلى من القمر بكتير!», A23 «مفيش وزن على ضهرهم… فالفقرات بتتمدد.», A41 «اسحبي رجلِك بالراحة… لو شديتي بسرعة، الرمل بيشد أكتر!», A42 «بقت بعيدة أوي… أي رسالة نبعتها، بتوصل بعد يوم كامل!» + «يوم كامل؟! ده عايز صبر!» (all words from moaz's reading) | `eps/FS_A28 A23 A41 A42` |
| 2026-12-09 | third-round failures, a different word each round on long lines (A23 فالفقرات/ضهرهم, A41 بيشد/بسرعة, A39 لفوق MSA q, A53 هتتزحلق/كل, A56 أبرد every take, A42 L3 male-voice drift, F0201 حلقات/قبل MSA q) | shorter lines, words from moaz's reading: A23 «ضهرهم بيطول… عشان مفيش وزن عليه.», A41 «اسحبي رجلِك بالراحة خالص!», A42 «ده أنا مش بعرف أستنى!», A39 «البحيرات كانت هتتجمد كلها… والسمك هيتحبس في التلج!», A53 «مش هتعرف تمشي خالص!», A56 «الفضا برد أوي… بس فيه مكان على الأرض برد أكتر منه!», F0201 «زي المسلسل؟» + «عشان كده بحلم أحلى أحلام الصبح!». Rule: a line that fails 3 rounds on DIFFERENT words is too long; cut it rather than swap one word. | `eps/FS_A23 A41 A42 A39 A53 A56, films/FS_F02 (c1)` |
| 2026-12-09 | film 1 chunks failing 3 rounds on long lines: F0104 c4 L4 (قدها/بيبقى MSA q, a male-voice window), F0106 c6 L5 (علاج dropped i), c6 L11 (فييجوا soft ج, المَيَّة light) | shorter, words from moaz's reading: «لأ… شوية مَيَّة بس بتمسك الرمل في بعضه.», «وكتير… وكان فيه دكتور للعمال.», «وفي الفيضان… كانوا شغالين في الهرم.» | `films/FS_F01 (c4, c6)` |
| 2026-12-10 | «وهي بتطول» (A04) came out «بطول»: the t before ط dropped. The phoneme listener writes one t for ت+ط, so a dropped t looks like a heard one, and the shadda timing only measured written shaddas | eg_timing.clusters: a sukun pair of the same consonant (بِتْطُول, هَتْطُول, وِتْطُول) must be held as one long closure (>= 1.6 x the line's mean phone; moaz's reading 2.1-3.1, the take he heard 1.25); held-t spellings بِتِّطُول / بِتِطُول offered to the voice. Same measure flagged A07 «هتطول» (0.99) and «وتطول», B51 «بتطول» (1.52): re-voiced | `eg_timing.clusters, fisabil_tts.full_check, eg_lexicon.ALTS; and the listener must WRITE the t: fisabil_tts.unheard fails a ت+ط word that Whisper hears without it («بطول», «هطول», «بالطول»; it writes the t on all of moaz's readings except his own merged «هتطير»). Same rule caught A33 L0 «تطلع» heard «اطلع»` |
| 2026-12-10 | «وعدّيتني» (B05) said with a doubled d and a long ii; moaz says «وعدتني» (wʕadetni: 'you passed it to me', the contagious Form I like مُعْدِي, no shadda, short e). His reading measured short on both (d 0.43, ii 0.43), but length from his reading is too noisy to gate (forced alignment) | script and sticker «وعدتني», LEX وِعَدِتْنِي (source moaz) | `eps/FS_B05.py, eg_lexicon.LEX` |
| 2026-12-10 | A07 L1 «هتطول»: in 3 rounds the voice either dropped the t («هطول») or put a vowel in the t+ط pair | line reworded from moaz's own words: «قبل ما تدخل… جسمك بيطول زي المكرونة.» (بيطول has no t+ط pair) | `eps/FS_A07.py` |
| 2026-12-10 | F01 c2: «طب ده سهل… قطعوه وزقوه شوية!» (وزقوه with MSA q in 3 rounds) and «ولحد النهارده في أسوان… مسلة ناقصة لسه نايمة في المحجر.» (failed on a different word each round: too long) | shorter, words from moaz's reading: «ده سهل… قطعوه وجابوه!», «وفي أسوان… لسه فيه مسلة نايمة في المحجر.» | `films/FS_F01 (c2)` |
| 2026-12-10 | F02 c2 L4/L10/L12 failed on a different word each round (too long: متصحيش light, أغلبهم, الإصلاح) | shorter, words from moaz's reading: «وكليتِك بتقلل البول بالليل… عشان متصحيش.», «العيال بيكبروا وهما نايمين… والكبار بيصلحوا عضلاتهم.», «لأ… بس لو منمتيش كويس، ده كله مش هيكمل.» | `films/FS_F02 (c2)` |
| 2026-12-10 | A04 L5 «وهي بتطول» (moaz: said «بطول»): with the t+ط checks on, the voice could not hold the t reliably (A07 «هتطول» failed 3 rounds the same way); A04 airs the same day | line shortened to moaz's own words: «بنَفْس سرعة ضوافرك!» (the next line «طب القمر بيهرب من ضوافري؟!» carries it) | `eps/FS_A04.py` |
| 2026-12-10 | F03 c1 L0 «أول واحدة سهلة: السمكة الدهبي بتنسى على طول!»: على dropped its a, and Mariam slid into Ramy on the opening word | «السمكة الدهبي بتنسى بسرعة… صح؟» (moaz's words, no opening exclamation) | `films/FS_F03 (c1)` |
| 2026-12-10 | A07 L2 «… أكتر من راسك بكتير… وتطول وتطول!»: راسك lost its a / -ak in 3 rounds; وتطول has the t+ط pair | shorter, moaz's words: «الجاذبية بتشد رجليك أكتر من الراس بكتير!» (L1 already says the body stretches) | `eps/FS_A07.py` |
| 2026-12-10 | F01 c2 «يا سلام! أمال راح فين؟» (Mariam): extra vowel in سلام on the shipped audio, 3 rounds | «أمال الحجر ده راح فين؟» (no opening exclamation; moaz's words) | `films/FS_F01 (c2)` |
| 2026-12-10 | F02 c2/c5/c6/c7 and F03 c0/c3/c4/c5: lines that failed 3 rounds (العيال, عينِك, المنطق, قادرة, مبنامش, مصدقة, الأخطبوط/عيلة ملوك, خريطة اللسان, براعم تذوق, مَيَّة in construct/long lines) | shortened with moaz's words (17 lines); construct «ربع مَيَّة جسمه» -> «ربع المَيَّة اللي في جسمه» | `films/FS_F02, films/FS_F03` |
| 2026-12-10 | F01 c2 «ده سهل…» (Mariam slid into Ramy on the opening) and «أمال» (U->A); F02 «العيال» (I->A), «مش هيكمل» (extra vowel), «بيعمل»/«تنضيف» (dropped vowel); F03 c6 Mariam lines opening on «طب» | «يعني قطعوه من جنبه وخلاص!», «والحجر ده راح فين؟», «وفي الوقت ده… الجسم بيكبر!», «مفيش ده كله», «يعني ده كل ليلة؟!», «سور الصين بيبان من القمر… دي أكيدة!», «ومن الفضاء القريب؟» | `films/FS_F01, films/FS_F02, films/FS_F03` |
| 2026-12-10 | film pictures timed to a word that a reword removed (7 props/labels in F02/F03) fell back to the line start, out of sync with the voice | fs_film.anchor_problems: the render refuses any anchor word not in its line | `films/fs_film.py lint` |
| 2026-12-10 | F02 c5 «بتتحرك بسرعة» (I->A, I->U); F03 «أحمر فاتح… واللي» (dead air after …), «فبيبقى أزرق» (MSA q), «بأربعين»/«خريطة» light, «وحطي» (I->U), «كل المَيَّة اللي فيه» light, «يلاقي» (MSA q), «بترجع شوية» (dropped vowels): 3 rounds each | «عينِك بتلف بسرعة…», comma for …, «…بدل الحديد.», «وبعدها حد فهمها غلط… ورسمها خريطة.», «…وبعدين حطي سكر.», «جسمه بيحافظ على كل نقطة.», «ولما يشرب… يشرب…», «بتاخد المَيَّة من نَفَسه» | `films/FS_F02 (c5), films/FS_F03 (c3-c5)` |
| 2026-12-10 | F03 c6: الصين/القمر/القريب/السور lost the article or took MSA q in 3 rounds; c5 «بتاخد المَيَّة» light | «سور الصين بيبان من القمر!», «ومن الفضاء؟», «هو طويل أوي…», «بتاخد مَيَّة من نَفَسه» (bare مَيَّة passes) | `films/FS_F03 (c5, c6)` |
| 2026-12-10 | F03 c4 L3 failed on different words each round (بأربعين, خريطة, then وبعدها, غلط) | shortened to «حد فهمها غلط… ورسمها خريطة.» | `films/FS_F03 (c4)` |
| 2026-12-10 | F03 c4 L3 still failed (ورسمها dropped a); c7: «بس…حتة» extra vowel, «عالم قديم… قال» MSA q, Mariam «صاحي؟! ده أنا…» slid into Ramy on the one-word opening | «وبعدين حد فهمها غلط.», «أي حتة صغيرة تتأذي… بتأثر على الكلام، أو الحركة، أو النظر.», «والخرافة دي جت من كلام… محدش فهمه صح.», «ده أنا بخاف من الحقنة!» | `films/FS_F03 (c4, c7)` |
| 2026-12-10 | F03 c5 L8 dead air after «بكتير…»; c6 L8 «دَوَّر» shadda not held | comma for …; «وأول رائد فضاء صيني… ملقاش السور.» | `films/FS_F03 (c5, c6)` |
| 2026-12-12 | moaz: «this arabic part is taking forever». Measured: the every-word vowel rule rejects 88% of moaz's OWN reading (28% of his words flagged), a line needed 6.4 takes, 23% of lines failed all 36 takes, 129 rewords in six days; the GPU waves kept both listeners on the CPU (libcublas.so.12 missing on Kaggle's image) | FAST LANE: dropped / extra / unclear short vowels block only on the words moaz corrected and the minimal pairs, and rank the takes elsewhere (stored per line as `soft`); every other check still blocks on every word; the listeners run on the GPU and the CPU hears each kept take again | `fisabil_tts.STRICT_DEFAULT + MOAZ_HEARD + synth_best, kaggle_assets/fs_voice_kernel.py` |
| 2027-01-02 | 33 Shorts + the 8 finished stories: 81 lines failed take after take. Words the voice keeps breaking: مرات (marroot, 22 of 27), أكسجين (uksi-jiin), زعلانة, والأرض, المطبخ with u, بتطلع, إزاي (27 of 62); stories: years, غلاس, مئات, ذئاب, نجا | said with words it holds (same fact, same picture; picture anchors moved with the words): A21 B23 P042 A23 U05 P047 P049 A28 B31 P052 B32 P056 A32 B33 A34 B34 B35 B38 P070 B41 P072 A39 P075 B42 P088 B45 A44 P022 T008 T009 T011 T016 T017 T018 T020 T023 | `eps/FS_*.py, eg_lexicon (Jan 2 block)` |
| 2027-01-02 | correct takes refused for ever: (1) word-bank reference written from a mis-hearing of moaz's own clip, (2) «ة said as -t» written by ONE listener from formal grammar (it does so on 61 of 603 of moaz's OWN ة words) | (1) such a word is also compared with its own vowelled spelling, only if the take carries every consonant; (2) the second listener or a transcript must have the t too («شوية بشوية» still refused). Thresholds unchanged | `fs_gate.spelling_ref, fs_second.py; fs_rejudge.py + fs_promote_cands.py re-judge stored takes; fs_ready_check.py = is a code ready` |

## moaz's own corrections (195 words, never overridden)

| Word | Say it | Note |
|---|---|---|
| آخرك | آخْرَك | your limit, على آخرك = ʕala ʔaaxrak: the آ is a clear long FATHA (aa), never ʔuxrak/ʔoxrak (moaz r7) |
| أربعمية | رُبْعُمِيَّة |  |
| أسماء | أَسْمَاءْ | sukun at the end, no vowel after the hamza (moaz Dec 20) |
| أهرش | أَهْرُش | I scratch: damma on ر (moaz Dec 21) |
| إزاي | ازَّاي |  |
| إِللِّي | إِللِّي | illi after كل, glottal onset: kull | illi, never kul-lilli (moaz Dec17 15:41Z) |
| اطلع | اِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| الأسانسير | الأَصَانْصِير | close to ص (moaz Dec 19) |
| الأسانسيرات | الأَصَانْصِيرَات | close to ص (moaz Dec 19) |
| الباليه | البَالِيه |  |
| الجاية | الجَايَة | next (f.): moaz reads ig-gaaya, long aa, single y (his recording, T010 L9 Dec 25) |
| الجلد | الجِلْد | the skin: kasra on ج (moaz Dec 21) |
| الساقعة | السَّاقْعَة | ق = hamza |
| الشَّمال | الشَّمَال | NORTH = fatha on ش (moaz Dec 20); left hand = شِمال |
| العرق | العَرَق | the sweat (moaz) |
| العضلة | العَضَلَة |  |
| العضم | العَضْم |  |
| القاهرة | القَاهِرَة | ق said q, never a hamza (moaz Dec 20) |
| الكوتش | الكَوِتْش | tyre: moaz Dec 12, he says kawitsh with a SHORT a (his Dec 12 recording), never kaawitsh / kuutsh |
| الكور | الكُوَر | plural of كورة: damma on ك (moaz Dec 20) |
| المركب | المَرْكِب | kasra on ك |
| المستقيم | المُسْتَقِيم | keep ق |
| المسلة | المِسَلَّة | kasra on م, shadda on ل (moaz Dec 20) |
| الموت | المُوت | damma ō, never mawt (moaz Dec 19 T005) |
| النَّفَس | النَّفَس | the breath |
| انقاذها | اِنْقَازْهَا |  |
| انقذوها | أَنْقَزُوهَا |  |
| اِضَّرَب | اِضَّرَب | moaz Dec 16 19:58Z: was hit (passive) |
| بالجلد | بِالجِلْد | with the skin |
| بالعرق | بِالعَرَق | with sweat |
| بالقاهرة | بِالقَاهِرَة | ق said q (moaz Dec 20) |
| باليه | بَالِيه |  |
| بتدمع | بِتْدَمَع | fatha on dal (moaz Dec 14 18:23Z) |
| بتطلع | بِتِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| بتطلّع | بِتْطَلَّع |  |
| بتغرز | بِتِغْرِز |  |
| بتكبر | بِتِكْبَر |  |
| بتنقذ | بِتِنْقِز |  |
| بس | بَس |  |
| بيبعت | بِيِبْعَت | sends: sukun on the 2nd ب (moaz Dec 21) |
| بيحمر | بِيِحْمَرّ |  |
| بيخبط | بِيِخْبَط |  |
| بيخلص | بِيِخْلَص | moaz Dec 16 20:39Z: no shadda on ل, fatha |
| بيدقوا | بِيْدُقُّوا | shadda on ق (moaz Dec 20) |
| بيرش | بِيْرُشّ | damma on ر (moaz Dec 20) |
| بيزق | بِيْزُقّ | stress on ز, doubled ق audible (moaz Dec 19 A13) |
| بيزقوه | بِيْزُقُّوه | shadda on ق (moaz Dec 20) |
| بيطلع | بِيِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| بيطلعوا | بِيِطْلَعُوا | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| بيقطعوها | بِيْقَطَّعُوهَا | shadda on ط (moaz Dec 20, family) |
| بينقذ | بِيِنْقِز |  |
| بينقذني | بِيِنْقِزْنِي |  |
| بيوصل | بِيُوصَل | arrives, moaz biyuuSal |
| بيوصّل | بِيْوَصَّل |  |
| بيوصّلها | بِيْوَصَّلْهَا |  |
| بُعْد | بُعْد | distance, على بعد (moaz Dec17) |
| بِتِعْدِي | بِتِعْدِي | is contagious (f.) |
| بِيِعْدِي | بِيِعْدِي | is contagious (moaz, Dec 8) |
| تاني | تَانِي | taani, long aa (P017 Dec 20 heard tayni) |
| تخسري | تِخْصَرِي |  |
| تخلطش | تِخْلِطْش |  |
| تخنق | تُخْنُق |  |
| تضلم | تِضْلَم | gets dark |
| تطلع | تِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| تكبر | تِكْبَر |  |
| تلاتاشر | تَلَاتَاشَر | talataashar, plain ت (moaz Dec 16 + Dec 20: never تلاتشر) |
| تلت | تِلْت |  |
| تم | تَمّ |  |
| تنقذ | تِنْقِز | heavy q (moaz Dec 14) |
| تَلَت | تَلَت | moaz Dec 16 19:58Z: «تلت أيام» = talat (not tlaat; تلت alone = tilt, a third) |
| جواه | جُوَّاه | shadda on و (moaz Dec 20) |
| حط | حُطّ |  |
| خَد | خَد | took (past; moaz Dec 19 B15 «مين خد») |
| ربعمية | رُبْعُمِيَّة |  |
| رسمي | رَسْمِي | official, LIGHT seen not sad (moaz Dec17) |
| زيك | زَيَّك | shadda on ي (moaz Dec 20) |
| زيي | زَيِّي | shadda on ي (moaz Dec 20, family) |
| ساقعة | سَاقْعَة | ق = hamza |
| سانتي | صَانْتِي |  |
| سايل | سَايِل |  |
| سبعمية | سُبْعُمِيَّة | damma on sin (moaz Dec 14) |
| سخن | سُخْن | light س (P017 Dec 20 heard heavy ص) |
| سنتي | صَانْتِي | moaz Dec 7: with a ص |
| شحنا | شَحَنَّا | we loaded: shadda on ن (moaz Dec 20) |
| شحنّا | شَحَنَّا | we loaded: shadda on ن (moaz Dec 20) |
| شرق | شِرِق |  |
| شرقت | شِرْقِت |  |
| شوفتك | شُفْتَك |  |
| شَبَه | شَبَه | looks like (moaz Dec 24 A19 «شبه فروع الشجر»: fatha on ش and ب) |
| شَمال | شَمَال | north (moaz Dec 20) |
| شُوَيِّت | شُوَيِّت | شوية + noun = shuwayyit (taa heard) |
| صحيت | صِحْيِت | moaz Dec 15: sukun on ح |
| طرة | طُرَة | damma on ط (moaz Dec 20) |
| عرق | عَرَق | sweat (moaz) |
| عرقك | عَرَقَك | your sweat (moaz) |
| عرقه | عَرَقُه | his sweat |
| عرقها | عَرَقْهَا | her sweat |
| عضلة | عَضَلَة |  |
| عضم | عَضْم |  |
| عميق | عَمِيق | deep (keep ق) |
| غَرَّقِت | غَرَّقِت | she flooded/drowned (something): shadda on ر, moaz Dec 17 |
| فبتطلع | فَبِتِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| فبيطلع | فَبِيِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| فبيطلّع | فَبِيْطَلَّع |  |
| فحط | فَحُطّ |  |
| فراخ | فِرَاخ | kasra on ف (short fi) + light raa (moaz Dec 14) |
| فقطعوه | فَقَطَّعُوه | shadda on ط (moaz Dec 20, family) |
| فيطلع | فَيِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| فِرَق | فِرَق | teams |
| قالي | قَالِّي |  |
| قدام | قُدَّام | ق = hamza |
| قصاده | قُصَادُه | ق = hamza |
| قطعوه | قَطَّعُوه | cut stone = قطّع, shadda on ط (moaz Dec 20 F01) |
| قنبلتين | قُنْبِلْتِين | heavy ق, kasra ب (moaz Dec17) |
| كوتش | كَوِتْش |  |
| كور | كُوَر | plural of كورة: damma on ك, ku-war (moaz Dec 20) |
| لفت | لَفِّت | went around (not laffaat) |
| لفّت | لَفِّت | went around (not laffaat) |
| لقوا | لِقْيُوا | moaz Dec 16 18:47Z: لقوا not لاقوا |
| لقى | لِقِي | moaz Dec 16 18:47Z: لقى not لاقى |
| لقيوا | لِقْيُوا | moaz Dec 16 21:15Z: kasra on ل |
| للشَّمال | لِلشَّمَال | north (moaz Dec 20) |
| للقاهرة | لِلْقَاهِرَة | ق said q (moaz Dec 20) |
| للقنبلتين | لِلْقُنْبِلْتِين | kasra ب (moaz Dec17) |
| لوحدها | لُوحْدَهَا | by itself (f.), moaz luHdaha |
| ماتطلعش | مَاتِطْلَعْش | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| ماتفوتش | مَاتْفَوِّتْش | shadda on و |
| ماراثون | مَارَاثُون | marathon: with ث (θ), moaz Dec 17 |
| مايل | مَايِل |  |
| مبيتعورش | مَبْيِتْعَوَّرْش |  |
| متر | مِتْر | sukun on ت |
| متفوتش | مَتْفَوِّتْش | shadda on و |
| مجاش | مَجَاش |  |
| مخضوضة | مَخْضُوضَة |  |
| مد | مَدّ | moaz Dec 16 20:02Z: fatha on م |
| مركب | مَرْكِب | kasra on ك |
| مستعمل | مُسْتَعْمَل | used / second-hand (damma) |
| مستقيم | مُسْتَقِيم | straight (keep ق) |
| مستقيمة | مُسْتَقِيمَة | straight f. (keep ق, moaz Dec 19) |
| مستقيمين | مُسْتَقِيمِين | keep ق |
| مسكتها | مِسْكِتْهَا | moaz Dec 16 22:43Z: T002 L7 «مسكتها» replaces «مسكت فيها» |
| مسلة | مِسَلَّة | kasra on م, shadda on ل (moaz Dec 20) |
| مليار | مُلْيَار |  |
| منزلش | مَنْزِلْش |  |
| موت | مُوت | damma ō, never mawt (moaz Dec 19 T005) |
| نشف | نَشِّف | kasra on shin (moaz Dec 14) |
| نيجيريا | نَايْجِيرْيَا | moaz Dec 16 20:39Z: English-style, nai-, ج = G |
| نَفَس | نَفَس | breath |
| نُطّ | نُطّ | imperative jump! (moaz Dec 17 23:00Z: نط not انط) |
| هاريسون | هَارِيسُن | quick damma, no madd |
| هتضلم | هَتِضْلَم | will get dark (kasra on ت) |
| هتطلع | هَتِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| هتعدي | هَتْعَدِّي | will pass through: sukun on ت, shadda on د (moaz Dec 21, P019 «الكهربا هتعدي فيك»); «هتِعْدِي» = will infect |
| هتغرز | هَتِغْرِز |  |
| هيبعت | هَيِبْعَت | will send |
| هيحصلنا | هَيِحْصَلِّنَا |  |
| هيخبط | هَيِخْبَط |  |
| هيطلع | هَيِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| هيطلّع | هَيْطَلَّع |  |
| وأربعمية | وِرُبْعُمِيَّة |  |
| وأصحاب | وِأَصْحَاب |  |
| واحدة | وَاحْدَة |  |
| واطلع | وِاطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| والأسانسير | وِالأَصَانْصِير | close to ص (moaz Dec 19) |
| والشَّمال | وِالشَّمَال | north (moaz Dec 20) |
| والعضم | وِالعَضْم |  |
| والقاهرة | وِالقَاهِرَة | ق said q (moaz Dec 20) |
| وبتطلع | وِبِتِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| وبتكبر | وِبِتِكْبَر |  |
| وبيبعت | وِبِيِبْعَت | and sends |
| وبيطلع | وِبِيِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| وبيطلّع | وِبِيْطَلَّع |  |
| وتطلع | وِتِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| وتلاتاشر | وِتَلَاتَاشَر | moaz Dec 16 18:47Z spelling |
| وتم | وِتَمّ |  |
| وجواه | وِجُوَّاه | shadda on و (moaz Dec 20) |
| وربعمية | وِرُبْعُمِيَّة |  |
| وزيك | وِزَيَّك | shadda on ي (moaz Dec 20) |
| وسبعمية | وِسُبْعُمِيَّة | damma on sin (moaz Dec 14) |
| وسط | وِسْط | moaz Dec 14: kasra on waw |
| وعدتني | وِعَدِتْنِي |  |
| وعرقك | وِعَرَقَك | and your sweat (moaz) |
| وفِرَق | وِفِرَق | and teams |
| وقعت | وِقْعِت | no doubled ق (moaz Dec17) |
| وكور | وِكُوَر | plural of كورة: damma on ك (moaz Dec 20) |
| ووقعت | وِوِقْعِت | ق sukun like وقعت (moaz Dec 17) |
| ويطلع | وِيِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| وَلَا | وَلَا | nor: no shadda (ولا alone = wallа, or) |
| يبعت | يِبْعَت | sends (subj.) |
| يحمر | يِحْمَرّ |  |
| يطلع | يِطْلَع | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| يطلعوا | يِطْلَعُوا | sukun on ط (moaz Dec 20 P017 «فبيطلع», family) |
| ينقذك | يِنْقِزَك |  |
| يِطَلَّعُوا | يِطَلَّعُوا | bring up; يطلعوا alone = yitla3u (go up) |
| يِعْدِي | يِعْدِي | infects (subj.) |

## Corrected against native Egyptian speech (20 words)

Source: speech-conditioned tashkeel of ~81k native Egyptian utterances (Hugging Face `Rabe3/egyptian-arabic-tts-diacritized`).

| Word | Say it | Natives say |
|---|---|---|
| ارسم | اِرْسِم | أَرْسِمْ ×7 |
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
| آخر | أَاخِر / أاخر | tashkeel |
| آخرك | ءَاخْرَك / أَاخْرَك | tashkeel |
| أعطس | أَعْطُس / أعْطَسْ | tashkeel |
| أكسجين | أُكْسُدْجِين / أكسدجين | tashkeel |
| الأكسجين | الأُكْسُدْجِين / الأكسدجين | tashkeel |
| الذرات | الزَّرَّات | tashkeel |
| الساقعة | السَّأْعَة / السَّاءْعَة | alt0 |
| المَيَّة | الما يَّه / المَيَّا / المية / الميه / المَيْيَة | bare |
| النطة | النطة / النَّطَّه | tashkeel |
| الهيدروجين | الهِيدْرُودْجِين / الهيدرودجين | tashkeel |
| بتتاوب | بِتِتَّآوِب / بِتِتْتَاوِب | tashkeel |
| بتدمع | بِتْدَمَع / بتدَمع | tashkeel |
| بتطول | بِتِّطُول / بِتِطُول | tashkeel |
| بكتيريا | بَكْتِرْيَا | tashkeel |
| بيوصّل | بِيْوَصَّل / بيوصّل | tashkeel |
| تخسري | تِخْصَرِي / تخصري | tashkeel |
| تخلطش | تِخْلِطْش | tashkeel |
| تخنق | تُخْنُق | tashkeel |
| تضلم | تِيضْلَم / تْ اِضْلَم | tashkeel |
| تموتك | تِمَوْوِتَك | alt0 |
| تنقذ | تِنْقِز / تنقز | tashkeel |
| جركن | دْجِرْكِن / دجركن | tashkeel |
| حباية | حَبْبَايَة / حَبْبَايِت | tashkeel |
| دقايق | دَآيِئ / دَأَايِأ | tashkeel |
| ساقعة | سَأْعَة / سَاءْعَة | alt0 |
| سانتي | صَنْتِي / صَنْتِى | tashkeel |
| فاراداي | فَارَادَيْ / فَرَدَاي / فارادي | tashkeel |
| فراخ | فِرَاخْ / فِرَاخ / فِرَااخ | tashkeel |
| قالي | قالّي / قَالِّي / قَالْلِي / قالي | tashkeel |
| قدام | أُدَّام / ءُدَّام | alt0 |
| كده | كِدَا / كدا | tashkeel |
| لفت | لَفْفِت | tashkeel |
| لقت | لَئِت / لَءِت / لئت | alt0 |
| مخي | مُخْخِي | tashkeel |
| مَيَّة | مية / ميه / مَيْيَة | bare |
| هتضلم | هَتِيضْلَم / هَتْ اِضْلَم | tashkeel |
| هتطول | هَتِّطُول / هَتِطُول | tashkeel |
| هتموتك | هَتْمَوْوِتَك | alt0 |
| هو | هُوْوَ | tashkeel |
| هي | هِيْيَ | tashkeel |
| وآخر | وِأَاخِر / وأاخر | tashkeel |
| والأكسجين | وِالأُكْسُدْجِين / والأكسدجين | tashkeel |
| والحباية | وِالحَبْبَايَة | tashkeel |
| والدبور | وِالدَّبْبُور | tashkeel |
| والعضم | وِالعَضْم / والعَضم | tashkeel |
| وتطول | وِتِّطُول / وِتِطُول | tashkeel |
| وسط | ويسط | alt0 |
| وشي | وِشْشِي | tashkeel |
| وصحوني | وِصَحْحُونِي | tashkeel |
| وصحّوني | وِصَحْحُونِي | tashkeel |
| وقعت | وِءْعِت / وِقْعِت | alt0 |
| وهو | وِهُوْوَ | tashkeel |
| وهي | وِهِيْيَ | tashkeel |

## Words that must always carry tashkeel (two meanings)

الزهرة، الصدفة، المية، النفس، بتعدي، بلعت، بيعدي، تعدي، تموتك، حب، شعر، صدفة، علم، غرقت، معدي، ملك، مية، نفس، نفسي، نية، هتعدي، هتموتك، هيعدي، يعدي

## Construct state (iḍāfa): 201 pairs said with -it, 222 pairs kept -a

Said with -it: أسطوانة دهب، أغطية توابيت، أنبوبة إزاز، إبرة الدبور، إبرة النحلة، إزازة حاجة، إزازة شرب، بتاعة المخ، بحاجة خشب، بحيرة فيكتوريا، بحيرة ناصر، بردية إيبرس، برية أمريكا، بسرعة ألف، بسرعة الصاروخ، بسرعة القطر، بسرعة خمسة، بسرعة ستين، بسرعة عربية، بسرعة مية، بطارية عربيتك، بطلة الكسل، بعاصفة تلج، بقوة أضعاف، بقوة مية، بمحطة كهربا، تلتمية كيلو، تلتمية مليون، جارة درب، جايزة نوبل، حالة رعب، حباية رمل، حباية فشار، حبة رمل، حتة أمان، حتة إزاز، حتة الموج، حتة حلاوة، حتة خشب، حتة صحرا، حتة ملح، حرارة تلاتاشر، حلة شوربة، حمولة عربية، حياة أجدادنا، حياة ملايين، خريطة اللسان، خوذة حد، خيمة بدو، دودة الودن، رائدة فضا، رحلة استكشاف، رحلة رعب، رحلة شغل، رحلة صيد، رمشة العين، رمشة عيني، ريحة الدم، ريحة الكتاب، ريحة المطر، ريحة حريق، ريحة دخان، ريحة غاز، ساعة جسمك، ساعة حيطة، ساعة سماع، ساعة ضل، ساعة ما، ساعة مشي، ساعة مية، سبعمية مرة، سترة نجاة، سحابة نار، سرعة ألف، سرعة النور، سرعة خمسين، سرعة ضوافرك، سرعة مية، سفينة أولمبيك، سفينة إنقاذ، سفينة استكشاف، سفينة بريتانيك، سفينة شحن، سفينة صيد، سكة الدم، سكة حديد، سنة ألف، سنة ألفين، سنة اتنين، سنة المريخ، سنة تلاتة، سنة تمنمية، سنة واحد، شبكة جواسيس، شرارة كهربا، شعرة الحاجب، شعرة الراس، شوية عدة، شوية غلطات، شوية مية، شوية هوا، صورة مصر، ضلمة كحل، طاقة حركة، طبقة تلج، طبقة رملة، طرمبة عضلات، طريقة شوفك، طيارة إنقاذ، طيارة بحث، طيارة ركاب، طيارة عيلته، عاصفة تلج، عدسة عينك، عربية نقل، عضلة رجلك، عضمة دراعه، علامة الزائد، عملية زرع، عيلة روبرتسون، عيلة ملوك، غابة سيبيريا، غابة شجر، فاتورة الكهربا، فرقة إعدام، فرقة موسيقى، فرقعة البالونة، فقاعة غاز، فلينة إزازة، قاعدة واحد، قبضة إيدك، قلة النوم، قماشة الماتادور، قمة إيفرست، قمة جبل، كبسولة حديد، كلمة بقرة، كلمة جغرافيا، كلمة ملح، كوباية شاي، كوباية لبن، كوباية مية، كورة نار، لدرجة إنها، للحظة الهجمة، ليلة الامتحان، مجموعة جنود، محطة الفضاء، محطة صيد، مدينة ستراسبورج، مدينة نيويورك، مركبة أبولو، مركبة فضا، مزرعة عيلته، مساحة رجلك، مضيفة طيران، معجزة نهر، معرفة الوشوش، معلقة شاي، مقبرة سننموت، منطقة حرب، موجة تسونامي، مية ألف، مية الأرض، مية البحر، مية بيت، مية جسمه، مية جنيه، مية درجة، مية سنة، مية كيلو، مية متر، مية مرة، مية مليون، ناحية الشرق، ناحية الشط، ناحية بحيرة، ناحية رجليك، ناحية مية، ناحية نار، ناحية وشك، نتيجة تلتمية، نتيجة نجوم، نضارة كسوف، نقطة دم، نقطة ضعف، نقطة مية، واحة سيوة، وحدة طول، وحرارة جسمها، وخريطة نجوم، وربعمية كيلو، وردية ليل، وسبعمية مرة، وسنة ألف، وسنة ألفين، وشوية حساب، وشوية مية، وطبلة ودنه، وكلمة سلطة، ومعادلة أينشتاين

## Heavy letters

Words with ص ض ط ظ, and water مَيَّة, must be heard heavy: the fatha next to the heavy letter must be backed (its F2 at most 0.92 × the voice's plain /a/; 0.85 for moaz's words and water). Measured on every take and on the shipped audio.

## Copied from native speakers (the same check run on real Egyptian recordings)

When the check rejects a word, real native speakers saying the same word are run through the exact same check (`eg_native`). If at least 50% of them (at least 4 clips) get the same flag at the same place, that is how Egyptians say the word, so the flag is waived for that word. Never waived: moaz's words, minimal pairs, the article, construct -it, taa marbuta, MSA ق, gender endings.

| Word | Target | Natives heard | Same as natives (waived) |
|---|---|---|---|

## Reviewed differences from the native corpus (115 words kept on purpose)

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
| بتشرق | the sun rises, A23 (Jan 2): bitišraʔ / bituš-; the take is heard right by all three listeners |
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
| سرعته | Egyptian construct -it + -u (surʕitu); the corpus tagger writes MSA surʕatuhu |
| سنته | his year |
| شعرة | a hair (not his hair) |
| ضم | imperative ḍumm (put your feet together); the corpus has the past/noun ḍamm |
| طلعت | Egyptian ṭilʕit |
| عالم | ʕālim = scientist (A14) |
| عقلة | knuckle |
| عمرك | fem. -ik |
| عملت | Egyptian -it |
| عندك | fem. form (P talks to E) |
| عيلة | final -a; construct decided in eg_context |
| غيرت | Egyptian -it |
| فك | imperative fukk (undo the belt); the corpus has the noun/past fakk |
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
| هتعملها | Egyptian ti3mil (hatiʕmilha); the corpus tagger writes the MSA taʕmal |
| هيروحوا | rawwaḥ = go home |
| هيكمل | intransitive hayikmal (won't be completed), not haykammil |
| هيموّت | transitive: will KILL someone (A21), not هيموت will die |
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
| ونط | imperative w-nuṭṭ (and jump); the corpus has the past naṭṭ |
| ووصلت | Egyptian -it |
| يتكسرش | moaz reads it yitkisirsh (Dec 12 recording), not the corpus yitkassarsh |
| يسرع | yisarraʕ |
| يقدم | yiʔdam |
