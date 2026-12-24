# Line 6 (standard Arabic how-it's-built + puzzle): every error moaz caught, and what now stops it

`script_lint.py` runs first in `voice_gate.sh` and refuses a script that repeats one of these. `ear.py` (two
phoneme listeners) then checks the voice, and `noise_scan.py` checks the frames.

## Voice and grammar
| moaz's note | cause | rule now |
|---|---|---|
| "no sound or pronunciation mistakes at all" (v1) | unvowelled script, guessed readings | every word fully vowelled; reference diacritizer + two listeners |
| sound "heavy" (v2) | tempo stretch | no stretch; edge rate +6%; voice EQ |
| «يعني», «فيديو», «تشفط» not standard (v2) | colloquial words | COLLOQUIAL list in the lint |
| «ألواحًا»: hamza with fatha + tanween (v2) | voice drops mid-sentence tanween, swallows hamza | no tanween without a pause after it (lint) |
| after «من» and any preposition: kasra (v2, v3) | voice drops the last vowel before . ! ؟ … | lint checks the noun's vowel; vo.spoken() keeps kasra (comma mid-line, throw-away «، وَ» tail at line end) |
| «جافًّا», «طنًّا» need tanween (v4) | shadda + tanween is garbled («طُنَنَّا») | lint refuses shadda + tanween; reword |
| «نيويورك» worse than before (v4) | bare foreign name | names fully vowelled («نِيُويُورْكْ»), unless both listeners proved the bare spelling |
| pause inside «ثمانية… ونصف» (v4) | «...» inside one number phrase | lint refuses a pause inside one number |

## Picture
| note | cause | rule now |
|---|---|---|
| decorative specks/bubbles look like noise (v2) | random decoration | no decoration that does not explain something |
| checker strip on the counter, dashed lines in the caisson (v3) | coplanar faces (z-fighting) | offsets; cavity + specular off |
| more seams found by scan (v4) | separate objects tiling one solid (outline per object) | one object per solid (boolean cut, K.join) |
| machines hidden by a chalk cylinder (my check, Channel Tunnel) | FAST boolean whose cutter crosses the cut face renders as a solid | solver EXACT for cutters that cross a visible face; one full-size still per boolean shot |
| speckle on the cliffs (my check) | land box and its cap shared the top face | never stack boxes with a shared face: offset the cap or join |
| people hidden in tunnel shots (my check) | camera outside a full tube | character shots use the open back-half cut-away, camera on the open side |

## Music
| note | rule now |
|---|---|
| not hooking / heavy / not liked (v1-v3) | bright, catchy tracks only |
| same tune the whole video (v4) | shape the music to the story |
| several tracks felt incoherent (v5): "use one music but use it smart" | ONE track per episode, shaped by `music_moves`: muffle (problem, tension, thinking time), dead stop before the reveal, back full + lifted on the payoff |

## Speed
Fixes re-voice only the changed lines; pictures render on GitHub in parallel (`fisabil_hp_render.yml`).

## Voice catches by the two listeners (week 2, no need for moaz to hear them)
| word | what the voice did | rule now |
|---|---|---|
| «خَمْسِ دَقَائِقَ،» | diptote fatha said as kasra | put the diptote at the pause in waqf form («دَقَائِقْ») |
| «اثْنَانِ» | said «اثْنَيْنِ» | use another noun («شَخْصَانِ») |
| «اثْنَتَانِ» at line start | lost its opening «اِ» | never open a line with a hamzat-wasl number |
| «الْمَقْطَعَ،» | fatha said as kasra before the comma | waqf form before the comma («الْمَقْطَعْ،») |
| «فَرِّغِ» | heard as «فَالَا» | use «أَعِدْ ... إِلَى» |
| «لِتْرَانِ،» | kasra of the dual lost before the comma | waqf form («لِتْرَانْ،») |
| «أَرْبَعَةُ» before a word | «ـةُ» swallowed | use the accusative form after a verb («أَخَذْتَ أَرْبَعَةَ») |
| «تَقِسِ», «يَتَسَرَّبُ» | س heard as ص next to ق / ر | other verbs («تَبْحَثْ», «يَنْفُذُ») |
| «مِائَةِ» | written alif read as long a by the listeners | spell «مِئَةِ» |
| «يَكْفِي» | ك heard as ت | other verb («يَبْنِي») |
| «دَفْعِهْ» at line end | pausal «ـهْ» after kasra lost | end on «ـَهْ» («يُحَرِّكَهْ») |
| «الثَّالِثَ،», «بَابَانِ،», «حُكَمَاءَ،» | last vowel lost before the comma | waqf form before every comma («الثَّالِثْ،») |
| «فْرَانْسِيسْكُو» | the voice adds a vowel in the «فْر» cluster | write the Arabic reading «فَرَانْسِيسْكُو» |
| «الِاثْنَيْنِ» after a vowel | listeners expect «لَا» from the written alif | avoid; use another noun («الْحَكِيمَيْنِ») |
| «قُبَّعَةَ ... سَوْدَاءَ ... بَيْضَاءُ» in one line | diptote and hat-word endings swallowed | say the colour as «اللَّوْنُ الْأَسْوَدُ» |
| «وَأَخْفَوُا», «وَصَلْتَ», «تَعُودُ، فَتَمُدُّ التَّالِيَ» | endings swallowed | other verbs («أَبْعَدُوا», «رَبَطْتَ», «تَرْجِعُ») |

## Week 3-4 listener catches (Dec 19)
- «مِنَ» + definite noun inside a line lost its fatha (Q010 «وَمِنَ الْخَارِجِ», H011 «مِنَ الْغَرَافِيتِ»): use another construction.
- ط next to ت («غَطَّتِ») was heard as emphatic ṭ: use «تُغَطِّي» or another verb.
- Imperative «أَشْعِلْ» was heard as past «أَشْعَلَ»: use the verbal noun «إِشْعَالُ».
- «بَنَوْا» / «بَنَوْهُ» fail: use «أَقَامُوا».
- Line-final «الْهَادِئْ», «طَوَابِقْ», «الْأُسِّيّْ», «الشَّقّْ»: hamza or shadda at a stop is swallowed: reword so the line ends on a plain consonant.
- «الْأَعْوَادَ» read with u, «وَيَشْوُونَهَا» w→g, «لَيِّنْ» swallowed, «الطَّفْوِ», «وَلِلزُّجَاجِ», foreign names «أَلِسْتَرْ بِلْكِنْغْتُونْ»: dropped.
- «فَمِفْتَاحُهُ» heard with an extra «وَ», «يُضِئْ» garbled, «الْمِصْعَدْ» d→b at a stop: reword or move before a comma.
- Compound numbers with tanween («سَبْعَةٌ وَعِشْرُونَ»): avoid; hundreds + tens («مِئَتَانِ وَخَمْسُونَ») have no tanween.
- script_lint misses some mid-line kasra/damma tanween (it caught «مَرَّةً», not «وَاحِدٍ مِنْهُمْ»): grep every ٌ ٍ by hand.
- (Dec 19 week-4 sweep) An indefinite accusative INSIDE a phrase (adverb or tamyiz: «يَمِينَا وَيَسَارَا», «كَمْ شَخْصَا تَحْتَاجُ»,
  «خَمْسُونَ دِينَارَا فَقَطْ») is read without its -an: Hamed drops mid-line tanween and the gate cannot hear it missing.
  Every indefinite noun/adjective must sit right before . ، ؟ ! (waqf), or be made definite / idafa. Scan before gating:
  regex `\S+َا (?=[^\s،.!؟])` over the tts lines and judge each hit (verbs and pronouns in ـَا are fine).

## Dec 20: props.tree leaves were not parented to the trunk
- PR.tree() built its three leaf spheres without parent=root, so every tree's crown sat at the world origin
  (one big floating bush) and the trunks stood bare. Hit H002, Q002 (river_scene) and H005 (palms) in the
  week-1 renders; fixed in props.py, those three re-rendered. Rule: any helper that builds a group under an
  empty must pass parent= to EVERY part; check a still of the helper placed away from the origin.

## Dec 20: NO EMOJIS (moaz 00:30Z)
- moaz: not a fan of emojis; wants visuals that look high-effort. post.py now draws no emoji art: tick, cross,
  pause and question become hand-drawn signs (post.mark), every other emoji overlay is dropped; the follow card
  is centred (bell gone). All unreleased episodes re-rendered. New episodes: no type="emoji" overlays; put the
  meaning in the 3D scene instead (a prop, a change of colour, a camera move).
- FS-H040 (fork C): final «الْهَوَاءْ» at a comma/stop heard as t/b → keep الهواء mid-line («الْهَوَاءَ إِلَى ...»); «الْغَازُ السَّاخِنْ» final ـِنْ heard u → «بِالْحَرَارَهْ»; «الْخِزَانَةُ» heard a in Q039 L12 → reworded.
- H046 (fork D): «مِصْعَدْ،» pausal d→b; «الْخَشَبِ تَحْتَ» kasra heard a; line-final «الرَّمْلْ» lost l after «الخشب» → reworded.
- Q047 (fork D): «بَيْضَتَانْ،» pausal dual lost -taan; «الْكَسْرْ،» lost r; «الْأَذْكَى» heard f/u → reworded. Q046 «اكْتُبِ» line-initial wasl i→u; H047 «تَكْبُرُ» u→i.
- H048/Q048 (fork D): «فُولَاذ» dh→d (use حديد); «الْمَاءْ،» after tanks heard ti; «جَلِيدَ» a→u; «لِلسُّفُنِ» lost l; «كُوبِ»/«الْكُوبِ» k→q; «انْظُرْ» is unẓur (avoid); pausal «الْأُولَى،», dual «ـتَانْ،» and «خَلَطْتَ،» mangled before comma → reworded. Teaser cards: no «غدا:», narration words only.
- Q049 (fork D): «تَصْغُرُ» heard ta/it → «تَقِلُّ».
- Workbench speckle = coplanar layers: K.poly_prism outlines are (x,z) extruded along y; a flat sheet needs rot=(pi/2,0,0) (H026 sunshield).
- يَسْحَبُ heard with emphatic ص (H040 L0) → «يَجْذِبُ».
- Pausal «ـهْ،» / «ـهَا» right before a t-verb («الدَّحْرَجَهْ، تَدُورُ», «إِنَّهَا تَدُورُ», «الْمَرِيضَهْ، تَكْتُبُ») → listeners hear an extra "it" (Q040, Q041, H042).
- «بِسَحْبِ»/«سُبُعَهَا» s→ص; «السُّبُعْ», «الرَّفْعْ» (ع→hamza), «أَطْرَافَ», «يُبْنَ», «نَزَلُوا» (n→m after «جُزْءَا،»), «وَلِلتَّجْرِبَهْ», «فَأْرْ،», «الْمُتَحَرِّكَهْ؟» failed (Q040-H043).
- Listener catches Dec 20 (GitHub gate): ذ after ج («جُذُوع», «جِذْرِهَا») → glottal; «تِلْمِيذْ»; «التِّلِسْكُوبُ»; «إِحْدَاهُمَا»/«إِحْدَى»; «كُلِّهَا»; «أَلْفَ»; «عَنِ ال»; «لِلنَّاسْ»/«لِلصَّيْدِ» (lam lost); final «كِيلُومِتْرْ»; «مِلَاطْ»/«بِمِلْقَطِ» (ط→t/q); «السِّكَكْ»; «تَرْصُدُ»/«تُرَاقِبُ» after a comma; «أَخَذْتَ»; «مِنْطَادُ» (د→ض); «الْوِدْيَانْ» (n→m); waqf adjective «السَّاخِنْ،» heard with u.
- «نَمْلَاتْ» (m lost / extra hamza) → «نَمَلَاتْ»; «الْإِلِكْتْرُونَاتْ» t dropped ×4 → «الْإِلِكْتِرُونَاتْ»; «ثَقِيلْ» ث→ف; «السِّلْكْ،» k→f; «الْجَلِيدِ الطَّافِي،» l→r; «الْغَدِ» again (use «تَابِعْنَا لِنَعْرِفَ غَدَا») (Q043-Q045).
- More catches (H047-H052): «الْهَوَاءْ،» mid-line hamza→k; «أَمَامَ» m→n; «الْحَرَارَةُ» after a comma loses its wasl; line-initial «الطَّرِيقُ» gains l; «لِلسَّيَّارَاتْ»/«لِلضَّيْفِ» lose l; «ضِعْفِ»; «جُسُورْ،» s→ص; «كُونِيجْسْبِرْجْ» s dropped; «أُويْلَرْ»; «بِنُقْطَهْ»; «الرَّمْلْ» pausal (×3 eps); «الْعِمْلَاقْ.» m→n.
- A word starting with ت right after a comma is heard with an extra «ِت» («، تَقُومُ», «، تَحْتَ», «، تَرْصُدُ»): drop the comma there.
- Dec 20: «دُبَيْ» is heard without its ي, and «الْآنَ» after a comma loses its long a; use «الْإِمَارَاتْ» / «الْيَوْمَ».
- «الْإِلِكْتِرُونَاتْ» (kasra on t) also failed both ears; say «الشُّحْنَاتُ السَّالِبَهْ» instead of electrons.
- Names «أُويْلَرْ»/«أُويلَرْ» failed both ears (y heard as w-ii); describe as «عَالِمٌ شَهِيرْ» instead.
- Mid-phrase tanween «عَالِمٌ» lost its -un in both ears; prefer an idafa («عَالِمُ الرِّيَاضِيَّاتِ») over tanween before a pause-less continuation.
- Symbols (→ ← ½ etc.) not in Lalezar draw as a BOX (moaz Dec 20 03:28Z: «1859 ▯ 1869»). post.py now refuses any overlay text with a glyph missing from the font. Use narration words, not symbols.
- Cards carry only words or numbers the narration says (R1 Dec 20): no unnarrated years (1990, 1799), no "boils", no example arithmetic the voice never reads, no ≈/+/−/° shorthand when the line says it in words.
- A counted claim needs a visual with that count fully in frame (H007: "17 pyramids" showed 5). Re-check the camera after any layout change.
- Cards anchored to a 3D point can hide behind a character's head; for a scene with people in front, pin the card to the top centre.
- Dark material on a dark floor disappears in Workbench (H011 graphite); put the subject on a light surface.
- Cut-away containers: draw the liquid as its own body whose surface stays level when the container tilts (Q006).
- No face emojis (thinking/screaming/dizzy); object icons are fine.
- Moving props (cars, trains) must stay inside the object they travel in; looking into a tube end-on needs the camera close to its axis.
- Before a comma use the pausal form («الْبُرْجْ،») even after a grammar fix; «الْبُرْجُ،» failed both ears.

## R2b lessons (Dec 20)
- Cards carry only narrated words and plain numbers. No math symbols (= + × ÷ > ...) and no number lists that are not spoken; write the spoken phrase instead ("النصف", not "÷ 2").
- Never keep one static far camera for a whole episode; move closer (dist 8-14) and cut to the object the line names.
- Check card width on a still: long cards at size 110 overflow a 1080 frame; use 85-95 for 4+ words. Ruler labels (tdx) must point toward the frame centre.
- Animated drops must start inside the frame, so the first frame of a shot is never empty.
- sfx names in ep.sfx() must exist in sfx.FX (forks used 'buzz' before it existed; joins failed). Check: every name in FX before pushing a render.

## April
Listener catches (fork C, Apr 21-30; reword, never retry):
- pausal dual heard as -ii: «قَرْنَيْنْ» at line end; pausal «أَرْجُلْ» heard with i; «رِجْلْ» loses the l; «الْمَطَّاطْ» loses the ط; «سَنْتِيمِتْرْ» gets an i in the final cluster.
- any «الِا...» word (وَالِاثْنَيْنْ، الِارْتِفَاعْ) and «الْأَعْلَى»: the long a is heard as i.
- vowel slips: «تُوَزِّعُ» i→a; «الْوَاحِدَ» a→u; «وَصَمَّمَ» heard as passive; «نَفْسِهَا» after «الْكُرَةِ» i→u; «جُدْرَانَ» a→u; «ثُلُثَيِ» and «الْإِبَرِ» before a relative lose the case vowel; «فَمَعْدِنُ» i→a.
- consonant slips: «تَزْحَفُ» z→s; «تُحَرِّكُهَا» k→q; «وَلَمْ تَلْمِسْ» m→n; line-final «الْخَزَّانْ؟» n→m; «الصُّلْبْ» loses the b; line-initial «السِّرُّ» gets an l (say «وَالسِّرُّ»).
Framing: the portrait frame is NARROW. Visible width ≈ 0.4 × camera distance at lens 30 (≈ 0.6 × at lens 20). Size every wide shot from that, and for long thin things (a rope, a row, a floor) look straight down and turn the camera so the long axis runs up the frame.
Clear glasses: Workbench has no transparency; draw a glass as its back half wall + rim torus + base so the water shows.
Cards: when a script line is reworded, re-check every card on that line (a card must quote contiguous narrated words).
Listener catches (fork B, Apr 11-20; reword, never retry):
- helping kasra of a dual before «ال» is swallowed: «وَجْهَيِ الْبِطَاقَةْ»; say it another way («عَلَى وَجْهِ كُلِّ بِطَاقَةْ»).
- pausal words ending in two consonants lose the last one: «بِمِتْرْ», «ثِقْلْ», «كِيلُوَيْنْ»; use the accusative pausal -ā («مِتْرَا») or keep the word mid-phrase.
- pausal hamza after long ā is misheard («الْكَهْرَبَاءْ،»): keep it inside the phrase («لِلْمَاءِ وَالْكَهْرَبَاءِ وَالْغَازْ»).
- ذ heard as ث («بُذُور», «حِذَائِكْ»); pausal 2nd person «ـِكْ» drops («سَيَّارَتِكْ»): use the definite noun («السَّيَّارَهْ»).
- consonant slips: «فَارِغَهْ» غ→ق; «مَهْمَا» m→n; «فَرْوِ» f→ث; «السَّقْفِ» after «عَنِ» ق→ط; «الْمُسَطَّحَهْ» gets an extra ح.
- vowel slips: line-initial «تَحْتَ» a→u; «أَرْخَوُا» (wasla after -aw) loses its vowel (use «يُرْخُونَ»); «الْحَلُّ» after a pause; «تَزِنُ كُلَّ»; «ثِمَارَ» a→u.
Teasers must not show the next puzzle's answer (a hall with the route drawn, a map already in four colours): build the next scene in its question state.
Scene code: an anim must return a dict or None (a one-line lambda returning a tuple breaks post.py); K.hide on a Bean needs bean.root; kit3d.cam_look(roll=...) uses a stale matrix (blank frame), so roll the camera with a quaternion as ep_q059.camr does.
Listener catches (fork A, Apr 1-10; reworded, never retried):
- mid-line «نَفْسِهَا» after «السَّاعَةِ» i→a (use «ذَاتِهَا» at the end of the line); «مِكْبَسُ الزَّيْتْ،» loses the t before a comma (keep it in construct, no comma); a line that opens with a comma clause and then «الْقِطْعَةَ» loses the article vowel; line-final «الْمُكَعَّبْ» b→m; line-initial «السِّرُّ» gets an l again (say «وَالسِّرُّ»).
- line-initial «عَلِقَتِ» i→a; line-final «الرُّجُوعْ» garbled; «يُخَفِّفُ» i→a; «سَقْفُهَا» and «مُسَطَّحَا» s→ص; «مَهْلْ» loses the h; imperative «غَيِّرِ» mid-line garbled; «يُطْوَى» ط→t; «وَعَلَى الصَّحْنْ،» n→i; «الزِّلْزَالِ» l→r mid-line; line-final «الْغَرِيقْ؟» q→ض; line-initial «وَبِالطَّرِيقَةِ» loses the long a.
Visual catches (fork A stills):
- kit3d cyl(r, h, r2): r is the BOTTOM radius. A pen tip or nib pointing down needs the small radius first (r small, r2 big). Three of our pens had the cone upside down.
- anchors and hiss/particle positions are WORLD coordinates: a part placed at the truck's local y must add the truck's root offset (STUCK_Y), or the camera looks at empty road.
- post.py sub-cuts crop up to 16 % (punch-ins every 1.3 s). Any shot with a counted claim («ثلاثمئة قاعدة», 64 discs, four letters and four envelopes) uses look=dict(LOOK, subcut=0) and still keeps a margin.
- a counted claim must show the same count the voice says: a teaser that says 64 discs shows 64 discs, not a 6-disc stand-in.
- the slate is a draft, not a source: the Istanbul airport isolators are friction pendulums (steel dish + slider), not rubber bearings. Fact-check before modelling.

## Dec 21: on-screen spelling of pausal ta marbuta (my audit)
- Captions and cards showed pausal ة as ه («مشغوله», «الحراره», «التاليه») in 98 Dec-Mar episodes: the show text was
  copied from the waqf form of the voice line. Fixed in episodes JSON, jobs/<CODE>/timeline.json and every ep card;
  all unaired episodes re-rendered. script_lint rule 6 now refuses a show word in ه whose voice word ends «ـَهْ»
  (pronoun ه words like «نفسه», «مكانه» are exempt).
- Dec 22 sweep: weeks 1-3 cards still carried math symbols ("+800 م", "~200", "+50°", "3 + 3 + 3", "× 2", "10 − 9 = 1",
  "90 ÷ 2", "70%"). All replaced with narrated words or plain numbers + narrated unit. Check with
  `grep -nE 'text="[^"]*[-+~=×÷<>%/*≈°−]' ep_*.py` before every render push.
- Dec 24 listener catches on the new end lines: «وَضَعُوا الْقُبَّةَ» (fatha heard as damma) and «نَعْرِفُ،» before a
  comma (final syllable swallowed). Reworded to a nominative subject («تَقُومُ الْقُبَّةُ») and dropped «نعرف». When
  a word-count changes, shift every T.w(line, k) after it in the ep file (cards, ticks, props).
