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

## moaz's own corrections (22 words, never overridden)

| Word | Say it | Note |
|---|---|---|
| آخرك | آخْرَك | your limit, على آخرك = ʕala ʔaaxrak: the آ is a clear long FATHA (aa), never ʔuxrak/ʔoxrak (moaz r7) |
| أربعمية | رُبْعُمِيَّة |  |
| النَّفَس | النَّفَس | the breath |
| بيخبط | بِيِخْبَط |  |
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

## Corrected against native Egyptian speech (20 words)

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
| المَيَّة | المية / الميه / المَيْيَة | alt0 |
| بتتاوب | بِتِتَّآوِب / بِتِتْتَاوِب | tashkeel |
| بكتيريا | بَكْتِرْيَا | tashkeel |
| تخسري | تِخْصْرِي / تخصري | tashkeel |
| تضلم | تِيضْلَم / تْ اِضْلَم | tashkeel |
| دقايق | دَآيِئ / دَأَايِأ | tashkeel |
| سانتي | صَنْتِي / صَنْتِى | tashkeel |
| مَيَّة | مية / ميه / مَيْيَة | alt0 |
| هتضلم | هَتِيضْلَم / هَتْ اِضْلَم | tashkeel |

## Words that must always carry tashkeel (two meanings)

الزهرة، الصدفة، المية، النفس، حب، شعر، صدفة، علم، ملك، مية، نفس، نفسي، نية

## Construct state (iḍāfa): 48 pairs said with -it, 116 pairs kept -a

Said with -it: أسطوانة دهب، أنبوبة إزاز، إبرة الدبور، إبرة النحلة، بسرعة ألف، بسرعة الصاروخ، بسرعة القطر، بسرعة مية، بطلة الكسل، تلتمية مليون، حاجة الإنسان، حباية رمل، حباية فشار، حتة حلاوة، حرارة آلاف، حرارة الأوضة، حياة أجدادنا، خوذة حد، دودة الودن، رمشة عيني، ريحة الدم، ريحة الكتاب، ريحة المطر، سرعة النور، سرعة ضوافرك، سكة الدم، سنة المريخ، شعرة الحاجب، شعرة الراس، علامة الزائد، فاتورة الكهربا، فرقة موسيقى، فرقعة البالونة، فقاعة غاز، قلة النوم، كوباية شاي، كوباية لبن، لدرجة إنها، للحظة الهجمة، محطة الفضاء، معرفة الوشوش، مية ألف، مية الأرض، مية البحر، مية سنة، ناحية الشرق، نقطة مية، وربعمية كيلو

## Heavy letters

Words with ص ض ط ظ, and water مَيَّة, must be heard heavy: the fatha next to the heavy letter must be backed (its F2 at most 0.92 × the voice's plain /a/; 0.85 for moaz's words and water). Measured on every take and on the shipped audio.

## Copied from native speakers (the same check run on real Egyptian recordings)

When the check rejects a word, real native speakers saying the same word are run through the exact same check (`eg_native`). If at least 50% of them (at least 4 clips) get the same flag at the same place, that is how Egyptians say the word, so the flag is waived for that word. Never waived: moaz's words, minimal pairs, the article, construct -it, taa marbuta, MSA ق, gender endings.

| Word | Target | Natives heard | Same as natives (waived) |
|---|---|---|---|
| اربعه | أَرْبَعَة | 8 | none: natives pass, so the voice must too |
| اكتر | أَكْتَر | 8 | none: natives pass, so the voice must too |
| الاستوا | الاِسْتِوَا | 2 | none: natives pass, so the voice must too |
| البلحه | البَلَحَة | 1 | none: natives pass, so the voice must too |
| البنصر | البِنْصِر | 1 | none: natives pass, so the voice must too |
| الجلد | الجِلْد | 6 | none: natives pass, so the voice must too |
| الحلو | الحِلْو | 8 | none: natives pass, so the voice must too |
| العين | العِين | 8 | none: natives pass, so the voice must too |
| القطه | القُطَّة | 8 | none: natives pass, so the voice must too |
| اللف | اللَّفّ | 7 | none: natives pass, so the voice must too |
| المتهم | المُتَّهَم | 8 | dropped A @8 |
| المحيط | المُحِيط | 8 | none: natives pass, so the voice must too |
| المريخ | المَرِّيخ | 3 | none: natives pass, so the voice must too |
| المنبه | المُنَبِّه | 4 | U->I (unclear) @3 |
| النهارده | النَّهَارْدَه | 8 | dropped A* @3 |
| ان | إِنّ | 8 | none: natives pass, so the voice must too |
| انا | أَنَا | 8 | none: natives pass, so the voice must too |
| ايوه | أَيْوَه | 8 | dropped A @4 |
| بالعين | بِالعِين | 5 | none: natives pass, so the voice must too |
| بتتكون | بِتِتْكَوِّن | 6 | dropped I @9 |
| بتسمعه | بِتِسْمَعُه | 8 | dropped U @8 |
| بتطلع | بِتِطْلَع | 8 | I->A (unclear) @3 |
| بسرعه | بِسُرْعَة | 8 | none: natives pass, so the voice must too |
| بطعم | بِطَعْم | 2 | none: natives pass, so the voice must too |
| بعض | بَعْض | 8 | none: natives pass, so the voice must too |
| بيدق | بِيْدُقّ | 4 | U->A (unclear) @3 |
| بيرسم | بِيِرْسِم | 8 | none: natives pass, so the voice must too |
| بيطلع | بِيِطْلَع | 8 | none: natives pass, so the voice must too |
| بيعرف | بِيِعْرَف | 8 | dropped I* @1, I->A (unclear) @3 |
| بيعيد | بِيْعِيد | 7 | none: natives pass, so the voice must too |
| بيلف | بِيْلِفّ | 8 | none: natives pass, so the voice must too |
| بينقذني | بِيِنْقِذْنِي | 1 | none: natives pass, so the voice must too |
| تطول | تِطُول | 5 | I->U (unclear) @1 |
| تعمل | تِعْمِل | 8 | I->A (unclear) @1 |
| تمانيه | تَمَانْيَة | 8 | none: natives pass, so the voice must too |
| جرام | جِرَام | 7 | dropped I @1 |
| حد | حَدّ | 8 | none: natives pass, so the voice must too |
| حركه | حَرَكَة | 8 | dropped A* @3 |
| حيوان | حَيَوَان | 8 | dropped A @3 |
| خلص | خِلِص | 8 | I->A (unclear) @1, I->A (unclear) @3 |
| دراعك | دِرَاعَك | 2 | none: natives pass, so the voice must too |
| ده | دَه | 8 | none: natives pass, so the voice must too |
| ديناصور | دِينَاصُور | 2 | none: natives pass, so the voice must too |
| رجع | رِجِع | 8 | I->A (unclear) @3 |
| رجعت | رِجْعِت | 8 | dropped I* @1, I->A (unclear) @4 |
| ساقع | سَاقِع | 3 | none: natives pass, so the voice must too |
| شويه | شُوَيَّة | 8 | dropped U @1 |
| صغيره | صُغَيَّرَة | 8 | none: natives pass, so the voice must too |
| ضايع | ضَايِع | 6 | I->A (unclear) @3 |
| طلعناه | طَلَّعْنَاه | 1 | none: natives pass, so the voice must too |
| عد | عِدّ | 4 | I->A (unclear) @1, dropped I* @1 |
| عطشانه | عَطْشَانَة | 4 | none: natives pass, so the voice must too |
| عقارب | عَقَارِب | 4 | none: natives pass, so the voice must too |
| عيد | عِيد | 8 | none: natives pass, so the voice must too |
| فاضيه | فَاضْيَة | 8 | none: natives pass, so the voice must too |
| لوحدها | لِوَحْدَهَا | 8 | dropped I* @1 |
| معانا | مَعَانَا | 8 | dropped A @3 |
| من | مِن | 8 | none: natives pass, so the voice must too |
| هتطلع | هَتِطْلَع | 8 | dropped A* @1 |
| هعيش | هَعِيش | 5 | none: natives pass, so the voice must too |
| هلبس | هَلْبِس | 4 | none: natives pass, so the voice must too |
| هيصدقه | هَيْصَدَّقُه | 1 | none: natives pass, so the voice must too |
| وجوه | وِجُوَّه | 8 | none: natives pass, so the voice must too |
| وربع | وِرُبْع | 8 | extra vowel A @4 |
| وسبعين | وِسَبْعِين | 2 | none: natives pass, so the voice must too |
| ولعت | وَلَّعِت | 8 | dropped I* @6 |
| ولف | وِلِفّ | 8 | none: natives pass, so the voice must too |

## Reviewed differences from the native corpus (77 words kept on purpose)

| Word | Why ours stays |
|---|---|
| أربعين | Cairene arbiʕīn |
| أشد | ʔašidd = I pull (A41) |
| استني | fem. imperative istanni |
| اشمعنى | išmiʕna |
| الدقيقة | Cairene id-diʔīʔa |
| الزهرة | Venus (iz-zuhara) |
| الصدفة | shell (iṣ-ṣadafa, B30) |
| الضعف | iḍ-ḍiʕf = double |
| المية | AMBIG water/percent |
| بتترسم | Egyptian bititrisim |
| بتتقطع | form itʔaṭaʕ |
| بتتكسر | Egyptian bititkisir |
| بتغرق | bitiɣraʔ = sinks |
| بطنها | baṭnaha |
| بعيد | Cairene biʕīd |
| بعيدة | Cairene biʕīda |
| بقع | buʔaʕ |
| بقك | fem. -ik |
| بقي | my mouth (buʔʔi) |
| بقيت | biʔīt |
| بلعت | Egyptian bilʕit |
| بيتعدي | Egyptian biyitʕiddi |
| بيعلى | yiʕla rises (not yiʕalli) |
| بيقفل | biyʔaffil |
| بيوصلك | fem. -ik |
| تجربة | Cairene tagruba |
| تقرب | tiʔrab = approach (B41) |
| تقيلة | tiʔīla |
| تكون | tikūn |
| جسمك | fem. -ik |
| جنيه | Cairene ginēh |
| حر | ḥarr = heat (not ḥurr free) |
| خلص | Egyptian xiliṣ |
| دايناصور | dināṣōr |
| دخلت | Egyptian fem. past -it (daxalit) |
| دقيقة | Cairene diʔīʔa |
| ديناصور | dināṣōr |
| رجعت | Cairene rigʕit |
| رجلك | fem. -ik |
| سنته | his year |
| شعرة | a hair (not his hair) |
| طلعت | Egyptian ṭilʕit |
| عالم | ʕālim = scientist (A14) |
| عقلة | knuckle |
| عمرك | fem. -ik |
| عملت | Egyptian -it |
| عندك | fem. form (P talks to E) |
| غيرت | Egyptian -it |
| فلوس | Cairene filūs |
| قريب | Cairene ʔurayyib |
| قريبة | Cairene ʔurayyiba |
| قريبه | ʔarību = his relative (A43) |
| قلبك | fem. -ik |
| قليلة | diminutive ʔulayyila |
| كانت | Egyptian kānit |
| كريم | cream (ays krīm) |
| لونها | lawwinha = colour it |
| مرتين | Cairene marritēn |
| مركب | boat |
| مكانك | fem. -ik |
| مية | AMBIG water/hundred |
| نفسي | AMBIG nafsi/nifsi, written with tashkeel |
| نية | raw (nayya) |
| هيروحوا | rawwaḥ = go home |
| وأقف | and I stand (not wāʔif) |
| واتفتحت | Egyptian -it |
| والجزر | ebb tide (gazr), not islands |
| وحصلت | Egyptian -it |
| وحط | imperative ḥuṭṭ |
| ودنك | fem. -ik |
| وصل | Egyptian wiṣil |
| ولف | imperative liff |
| ونجح | nigiḥ |
| ونسيت | nisīt |
| ووصلت | Egyptian -it |
| يسرع | yisarraʕ |
| يقدم | yiʔdam |
