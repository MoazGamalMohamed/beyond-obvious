# -*- coding: utf-8 -*-
"""FS-F03 — Fi Sabil long-form film 3: «سبع حاجات صدقناها طول عمرنا… وطلعت غلط» (Fri Jan 29 2027, 18:00Z, 8-9 min).

Same format and sound-first line as FS-F01. Myths already busted by shorts are NOT in this film: knuckle cracking
(B18), sugar and hyper kids (B15), swallowed gum (B48), "glass is a liquid" (B44); the five senses were dropped
because B53 already covers the sense of where your body is.

Facts (checked; rounded on screen):
1. Goldfish: trained goldfish keep a learned task or a feeding signal for months, not 3 seconds (e.g. Plymouth
   University lever-pressing experiments; operant studies reviewed by Brown, Fish and Fisheries 2004).
2. Bulls are dichromats and cannot tell red from green; they charge at the cape's movement (MythBusters 2007 tested
   red, blue and white capes and moving vs still targets; matadors use red partly to hide blood).
3. Blood is never blue: deoxygenated blood is dark red; veins look blue because skin scatters and absorbs red and
   blue light differently (Kienle et al., Applied Optics 1996).
4. The "tongue map" comes from a 1942 misreading (E. G. Boring) of D. P. Hänig's 1901 thesis; every region with
   taste buds senses all basic tastes (Chandrashekar et al., Nature 2006 review).
5. A camel's hump is fat (up to roughly 35 kg), not water; a thirsty camel can drink about 100 litres in about 10
   minutes (Schmidt-Nielsen, Desert Animals, 1964).
6. The Great Wall is not visible to the naked eye from the Moon, and is very hard to see even from low orbit: it is
   only a few metres wide and close in colour to the land (China's first astronaut Yang Liwei, 2003, said he could not
   see it; NASA Earth Observatory).
7. "10% of the brain" is a myth: imaging shows activity in every region over a day, damage to any small area causes
   problems, and the brain is ~2% of body weight but uses ~20% of the body's energy (Raichle & Gusnard, PNAS 2002).
"""

TITLE = "سبع حاجات صدقناها طول عمرنا… وطلعت غلط"
SLOT = "2027-01-29T18:00:00Z"
NEXT = "الجمعة الجاية: جوه جسمك كائنات أكتر من ناس الأرض"
COMMENT = "أنهي واحدة فيهم كنت مصدقها لحد النهارده؟ 👇"
# Growth pattern (moaz Dec 9, "whatever is best to get more attraction"): NO spoken subscribe line mid-film (it costs
# retention). On screen only: NUDGE right after the payoff (the last line), then the NEXT open loop; COMMENT is the
# pinned first comment (a question, never a link).
NUDGE = "تابعنا… فيلم جديد كل جمعة"

CHAPTERS = [
    ("cold", ""),
    ("c1", "السمكة اللي بتنسى"),
    ("c2", "التور والأحمر"),
    ("c3", "الدم الأزرق"),
    ("c4", "خريطة اللسان"),
    ("c5", "سنام الجمل"),
    ("c6", "سور الصين من الفضاء"),
    ("c7", "عشرة في المية من مخك"),
    ("end", ""),
]

SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "E", "أنا عارفة إننا بنستخدم عشرة في المِيَّة بس من مخنا!", "Mariam proud, 10% on screen"),
    ("cold", "P", "دي من أشهر الحاجات اللي الناس مصدقاها… وهي غلط.", "MYTH stamp"),
    ("cold", "E", "غلط؟! ده أنا سمعتها في فيلم!", ""),
    ("cold", "P", "وفي ست حاجات تانية… كلنا صدقناها طول عمرنا.", "7 cards"),
    ("cold", "P", "النهارده هنكشفهم واحدة واحدة.", ""),
    ("cold", "E", "يلا… بس لو طلعت أنا غلطانة في كله، متقولش لحد!", "title card"),
    # ---------------- 1 ----------------
    ("c1", "E", "أول واحدة سهلة: السمكة الدهبي بتنسى قبل ما تلف لفة واحدة في الحوض.", "goldfish in a bowl"),
    ("c1", "P", "خالص… السمكة الدهبي بتفتكر لشهور.", "calendar pages flying"),
    ("c1", "P", "العلماء علموا سمك إنه يضغط على حتة معينة عشان ينزل أكل.", "fish pressing a lever"),
    ("c1", "P", "ولما رجعوا بعد شهور… لسه فاكر!", ""),
    ("c1", "P", "ومش بس كده… السمكة الدهبي بتشوف ألوان إحنا مش بنشوفها.", "UV vision"),
    ("c1", "P", "عينها بتشوف ضوء فوق البنفسجي.", "ultraviolet"),
    ("c1", "E", "يعني هي شايفاني بألوان أنا معرفهاش؟!", ""),
    ("c1", "P", "وفي سمك بيتعلم إن صوت معين معناه إن الأكل جاي.", "sound wave, food falling"),
    ("c1", "E", "يعني السمكة ذاكرتها أحسن مني؟", "Mariam forgetting her keys"),
    ("c1", "P", "مش هعلق على دي.", "Mohammed deadpan"),
    # ---------------- 2 ----------------
    ("c2", "E", "طب التور… بيتجنن من اللون الأحمر!", "matador cape"),
    ("c2", "P", "التور أصلًا مش بيشوف الأحمر زينا.", "bull's eye view"),
    ("c2", "P", "عينه مبتفرقش بين الأحمر والأخضر.", "red and green side by side, same grey"),
    ("c2", "E", "أمال بيجري ورا القماشة ليه؟", ""),
    ("c2", "P", "عشان بتتحرك… مش عشان لونها.", "cape moving"),
    ("c2", "P", "جربوا يحركوا قماشة زرقا وبيضا… هجم عليهم بنَفْس الطريقة.", "blue and white capes"),
    ("c2", "P", "ولما وقفوا قماشة حمرا من غير حركة… مهتمش بيها.", "still red cape"),
    ("c2", "P", "وأول قماشة الماتادور بيستخدمها… لونها بمبي وأصفر، والتور بيهجم عليها برضه!", "capote pink and yellow"),
    ("c2", "E", "أمال ليه القماشة حمرا أصلًا؟", ""),
    ("c2", "P", "عشان تداري الدم… وعشان شكلها حلو قدام الجمهور.", ""),
    ("c2", "P", "يعني اللون للناس… مش للتور.", ""),
    ("c2", "E", "يعني ممكن ألبس أحمر في المزرعة عادي؟", "Mariam in red on a farm"),
    ("c2", "P", "عادي… بس متجريش.", ""),
    # ---------------- 3 ----------------
    ("c3", "E", "دي أنا متأكدة منها: الدم جوه العروق أزرق!", "blue veins on a wrist"),
    ("c3", "P", "الدم عمره ما بيبقى أزرق.", "red blood drop"),
    ("c3", "P", "الدم اللي فيه أكسجين أحمر فاتح… واللي من غير أكسجين أحمر غامق.", "light red vs dark red"),
    ("c3", "E", "أمال العروق شكلها أزرق ليه؟", ""),
    ("c3", "P", "عشان النور وهو داخل جلدِك وخارج منه… بيتلخبط.", "light into skin"),
    ("c3", "P", "اللون الأحمر بيدخل جوه أكتر… والأزرق بيرجع لعينِك.", "red goes deep, blue reflects"),
    ("c3", "P", "فتشوفي العرق أزرق… وهو جواه دم أحمر.", ""),
    ("c3", "E", "يعني جلدي بيعمل فلتر؟!", "Mariam with a filter frame"),
    ("c3", "P", "بس في حيوانات دمها أزرق بجد!", ""),
    ("c3", "P", "زي الأخطبوط… دمه فيه نحاس بدل الحديد، فبيبقى أزرق.", "octopus blood"),
    ("c3", "E", "الأخطبوط دمه أزرق؟! ده من عيلة ملوك!", ""),
    # ---------------- 4 ----------------
    ("c4", "E", "خريطة اللسان! الحلو في الأول، والمر في الآخر.", "old tongue map"),
    ("c4", "P", "الخريطة دي غلطة في ترجمة.", ""),
    ("c4", "P", "سنة ألف وتسعميه وواحد… عالم ألماني قال إن في أماكن أحس شوية من أماكن.", "1901 thesis"),
    ("c4", "P", "وبعدها بأربعين سنة… حد فهمها غلط ورسمها خريطة.", "1942 map drawn"),
    ("c4", "P", "والحقيقة إن كل حتة في لسانِك فيها براعم تذوق… بتحس بكل الطعوم.", "taste buds everywhere"),
    ("c4", "P", "وفي لسانِك آلاف البراعم دي… وبتتجدد كل حوالي أسبوعين.", "thousands, renewed"),
    ("c4", "E", "عشان كده لساني بيرجع لما بيتحرق من الشاي!", ""),
    ("c4", "P", "وفي طعم خامس اسمه أومامي… طعم المرقة والجبنة.", "umami"),
    ("c4", "E", "يعني لو حطيت سكر في آخر لساني… هحس إنه حلو؟", ""),
    ("c4", "P", "جربي بنَفْسِك.", "Mariam tasting sugar"),
    ("c4", "E", "حلو! الكتب كدبت عليا!", ""),
    ("c4", "P", "وجربي حاجة كمان: نشفي لسانِك بمنديل… وحطي سكر.", "napkin test"),
    ("c4", "P", "مش هتحسي بالطعم على طول… لأن الطعم محتاج ريق يدوب فيه.", "saliva"),
    ("c4", "E", "الريق طلع له لازمة!", ""),
    # ---------------- 5 ----------------
    ("c5", "E", "الجمل بيخزن مَيَّة في السنام!", "camel in the desert"),
    ("c5", "P", "السنام ده دهون… مش مَيَّة.", "fat in the hump"),
    ("c5", "P", "ممكن يشيل حوالي خمسة وتلاتين كيلو دهون.", "number 35 kg"),
    ("c5", "P", "ولما مبيلاقيش أكل… بيعيش عليها.", "camel walking far"),
    ("c5", "E", "طب بيستحمل العطش إزاي؟", ""),
    ("c5", "P", "جسمه بيحافظ على كل نقطة مَيَّة.", "drop saved"),
    ("c5", "P", "ولما يلاقي مَيَّة… ممكن يشرب حوالي مِيت لتر في عشر دقايق!", "number 100 L"),
    ("c5", "P", "والجمل ممكن يخسر حوالي ربع مَيَّة جسمه… ويفضل ماشي.", "25%"),
    ("c5", "P", "والإنسان لو خسر أقل من كده بكتير… يبقى في خطر.", ""),
    ("c5", "P", "وكور دمه الحمرا شكلها بيضاوي… فمبتتفرقعش لما يشرب فجأة.", "oval red blood cells"),
    ("c5", "P", "وحتى مناخيره… بترجع جزء من المَيَّة اللي في نَفَسه.", "nose recovers water"),
    ("c5", "E", "يعني بيشرب نَفَسه؟!", ""),
    ("c5", "E", "مِيت لتر؟! ده أنا بشرب كوباية وأتعب!", "Mariam with a glass"),
    # ---------------- 6 ----------------
    ("c6", "E", "طب دي أكيدة: سور الصين بيبان من القمر!", "Great Wall"),
    ("c6", "P", "من القمر؟ مستحيل.", "Earth seen from the Moon"),
    ("c6", "P", "من هناك… قارات الأرض كلها شكلها صغير أوي.", ""),
    ("c6", "E", "طب من الفضاء القريب؟", "space station"),
    ("c6", "P", "حتى من هناك صعب أوي تشوفيه بعينِك.", ""),
    ("c6", "P", "السور طويل أوي… بس عرضه كام متر بس، ولونه قريب من لون الأرض.", "wall width vs length"),
    ("c6", "P", "ولو جمعت كل أجزاؤه… حوالي واحد وعشرين ألف كيلو.", "21,000 km"),
    ("c6", "E", "واحد وعشرين ألف كيلو؟! ده أبعد من أمريكا!", ""),
    ("c6", "P", "وأول رائد فضاء صيني قال إنه دور عليه… وملقاهوش.", "Yang Liwei 2003"),
    ("c6", "E", "يعني حتى الصينيين نَفْسُهم مشافوهوش؟!", ""),
    ("c6", "P", "بالظبط… بس الطرق والمدن بالليل بتبان كويس.", "city lights from orbit"),
    ("c6", "P", "والطريف إن رواد الفضاء صوروا أهرامات الجيزة من فوق… بالكاميرا.", "ISS photo of Giza"),
    # ---------------- 7 ----------------
    ("c7", "E", "ونرجع للأخيرة… العشرة في المِيَّة بتاعة المخ.", "10% on screen"),
    ("c7", "P", "لو كنا بنستخدم عشرة في المِيَّة بس… كان أي حتة تتأذي في المخ مش هتفرق.", ""),
    ("c7", "P", "بس أي حتة صغيرة تتأذي… بتأثر على حاجة: الكلام، أو الحركة، أو النظر.", "brain map"),
    ("c7", "P", "والأجهزة اللي بتصور المخ… بتشوف كل حتة فيه شغالة على مدار اليوم.", "brain scan lighting up"),
    ("c7", "P", "حتى وإنتي نايمة.", ""),
    ("c7", "P", "والمخ وزنه حوالي اتنين في المِيَّة من جسمِك…", "number 2%"),
    ("c7", "P", "وبياكل حوالي عشرين في المِيَّة من طاقتِك!", "number 20%"),
    ("c7", "P", "والخرافة دي جت من كلام عالم قديم… قال إننا مش بنستغل كل قدرتنا.", "William James 1907"),
    ("c7", "P", "والناس حولتها لرقم… عشرة في المِيَّة.", ""),
    ("c7", "P", "ومخك فيه حوالي ستة وتمانين مليار خلية عصبية.", "86 billion"),
    ("c7", "E", "ستة وتمانين مليار؟! وأنا مش لاقية المفاتيح!", ""),
    ("c7", "P", "وحاجة كمان… المخ نَفْسُه مبيحسش بالوجع.", ""),
    ("c7", "P", "عشان كده في عمليات بيعملوها والمريض صاحي وبيتكلم!", "awake brain surgery"),
    ("c7", "E", "صاحي؟! ده أنا بخاف من الحقنة!", ""),
    ("c7", "E", "يعني مخي شغال مِيَّة في المِيَّة؟", ""),
    ("c7", "P", "مش كله في نَفْس اللحظة… بس مفيش حتة فيه قاعدة على الفاضي.", ""),
    # ---------------- ending ----------------
    ("end", "E", "يعني أنا كنت غلطانة في السبعة؟", ""),
    ("end", "P", "كلنا كنا غلطانين… المهم إننا نسأل.", ""),
    ("end", "P", "وكل ما نسأل… نكتشف إن الحقيقة أغرب من الخرافة.", ""),
    ("end", "E", "خلاص… أنا هروح أقول للسمكة الدهبي إنها شاطرة!", "Mariam at the fish bowl"),
]
