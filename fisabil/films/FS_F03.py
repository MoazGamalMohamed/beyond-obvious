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


# ---- pictures (fs_film.py): VIS[(chapter, line)] -------------------------------------------------------------
GOLD_W = "File:Carassius wild golden fish 2013 G1.jpg"
GOLD_D = "File:Carassius auratus auratus (goldfish) 2.jpg"
BULL = "File:Ronda Bull.jpg"
MULETA = "File:El Juli con muleta (6276799389).jpg"
VEINS = "File:Skin ^ veins - Flickr - Stiller Beobachter.jpg"
OCTO = "File:Octopus vulgaris Merculiano.jpg"
CAMEL = "File:Dromedary Arabian camel (8455362102).jpg"
CAMELS = "File:Dromedaries in the Agafay Desert, Morocco, 20250125 1751 7271.jpg"
WALL = "File:Great Wall of China July 2006.JPG"
EARTHRISE = "File:NASA-Apollo8-Dec24-Earthrise.jpg"
MARBLE = "File:The Earth seen from Apollo 17.jpg"
CAIRO_NIGHT = "File:Cairo, Egypt, pictured at night from space (iss074e0790404).jpg"
ISS_EGYPT = "File:ISS036-E-48650 - View of Egypt.jpg"
PURKINJE = "File:Neurons (Purkinje cells).jpg"
TITLE_PHOTO = GOLD_D
MUSIC = ["Sneaky_Snitch"]
PHOTO_POOL = [GOLD_W, GOLD_D, BULL, MULETA, VEINS, OCTO, CAMEL, CAMELS, WALL, EARTHRISE, MARBLE, CAIRO_NIGHT, ISS_EGYPT, PURKINJE]


def _s(**kw):
    """a duo in the studio set (myth-busting)."""
    return dict(kind="duo", set="studio", **kw)


TMAP = [("الحلو", "الحلو", 1420, 790), ("المر", "والمر", 1420, 240)]
WEIGHT = dict(kind="ramp", ramp="bars", bars=[("وزنه ٢٪", 0.1, (0.3, 0.75, 0.95)), ("طاقتِك ٢٠٪", 1.0, (0.98, 0.75, 0.2))])
GLOWB = dict(kind="ramp", ramp="brain", mode="glow")

VIS = {
    ("cold", 0): dict(kind="number", text="١٠٪", on="عشرة"),
    ("cold", 1): _s(mood_P="smug", props=[("274c", "غلط", 960, 240, 200)]),
    ("cold", 2): _s(mood_E="shock", props=[("1f3ac", "فيلم", 960, 240, 200)]),
    ("cold", 3): _s(mood_P="smug", props=[("1f41f", "ست", 800, 240, 150), ("1f402", "حاجات", 960, 240, 150), ("1f42a", "تانية", 1120, 240, 150)]),
    ("cold", 4): _s(mood_P="smug", props=[("1f50d", "هنكشفهم", 960, 240, 200)]),
    ("cold", 5): _s(mood_E="happy", props=[("1f92b", "لحد", 960, 240, 190)]),
    ("c1", 0): dict(kind="photo", photo=GOLD_W, move="in"),
    ("c1", 1): dict(kind="number", text="شهور", on="لشهور", photo=GOLD_D),
    ("c1", 2): _s(mood_P="smug", props=[("1f41f", "سمك", 880, 240, 170), ("1f518", "يضغط", 1050, 240, 150)]),
    ("c1", 3): _s(mood_P="smug", props=[("1f9e0", "فاكر", 960, 240, 200)]),
    ("c1", 4): _s(mood_P="smug", props=[("1f308", "ألوان", 960, 240, 210)]),
    ("c1", 5): dict(kind="number", text="فوق البنفسجي", on="البنفسجي", photo=GOLD_D),
    ("c1", 6): _s(mood_E="shock", props=[("1f308", "بألوان", 960, 240, 200)]),
    ("c1", 7): _s(mood_P="smug", props=[("1f514", "صوت", 880, 240, 170), ("1f41f", "الأكل", 1050, 240, 170)]),
    ("c1", 8): _s(mood_E="cry"),
    ("c1", 9): _s(mood_P="deadpan"),
    ("c2", 0): dict(kind="photo", photo=BULL, move="in"),
    ("c2", 1): _s(mood_P="smug", props=[("1f402", "التور", 880, 240, 180), ("1f7e5", "الأحمر", 1050, 240, 150)]),
    ("c2", 2): _s(mood_P="smug", props=[("1f7e5", "الأحمر", 880, 240, 150), ("1f7e9", "والأخضر", 1040, 240, 150)]),
    ("c2", 3): _s(mood_E="smug"),
    ("c2", 4): _s(mood_P="smug", props=[("1f402", "بتتحرك", 900, 240, 180), ("1f4a8", "بتتحرك", 1060, 240, 150)]),
    ("c2", 5): _s(mood_P="smug", props=[("1f7e6", "زرقا", 820, 240, 140), ("2b1c", "وبيضا", 960, 240, 140), ("1f402", "هجم", 1110, 240, 170)]),
    ("c2", 6): _s(mood_P="smug", props=[("1f7e5", "حمرا", 880, 240, 150), ("1f634", "مهتمش", 1050, 240, 160)]),
    ("c2", 7): dict(kind="photo", photo=MULETA, move="in"),
    ("c2", 8): _s(mood_E="smug"),
    ("c2", 9): _s(mood_P="smug", props=[("1f44f", "الجمهور", 960, 240, 190)]),
    ("c2", 10): _s(mood_P="smug"),
    ("c2", 11): _s(mood_E="happy", props=[("1f457", "ألبس", 960, 240, 200)]),
    ("c2", 12): _s(mood_P="smug", props=[("1f3c3", "متجريش", 960, 240, 190), ("274c", "متجريش", 960, 240, 170)]),
    ("c3", 0): dict(kind="photo", photo=VEINS, move="in"),
    ("c3", 1): _s(mood_P="smug", props=[("274c", "أزرق", 960, 240, 200)]),
    ("c3", 2): dict(kind="ramp", ramp="bars", bars=[("أحمر فاتح", 1.0, (0.95, 0.15, 0.2)), ("أحمر غامق", 1.0, (0.5, 0.02, 0.08))]),
    ("c3", 3): dict(kind="photo", photo=VEINS, move="left"),
    ("c3", 4): dict(kind="ramp", ramp="skin"),
    ("c3", 5): dict(kind="ramp", ramp="skin", cont=True, red_on="الأحمر", blue_on="والأزرق"),
    ("c3", 6): dict(kind="photo", photo=VEINS, move="out"),
    ("c3", 7): _s(mood_E="shock"),
    ("c3", 8): _s(mood_P="smug", props=[("1f419", "حيوانات", 960, 240, 210)]),
    ("c3", 9): dict(kind="photo", photo=OCTO, move="in", blur=0),
    ("c3", 10): _s(mood_E="happy", props=[("1f451", "ملوك", 960, 240, 200)]),
    ("c4", 0): dict(kind="ramp", ramp="tongue", labels=TMAP),
    ("c4", 1): dict(kind="ramp", ramp="tongue", x_on="غلطة", labels=[(a, None, x, y) for a, _w, x, y in TMAP]),
    ("c4", 2): dict(kind="number", text="١٩٠١", on="ألف"),
    ("c4", 3): dict(kind="ramp", ramp="tongue", labels=[(a, None, x, y) for a, _w, x, y in TMAP]),
    ("c4", 4): dict(kind="ramp", ramp="tongue", mode="buds"),
    ("c4", 5): dict(kind="ramp", ramp="tongue", mode="buds", cont=True, labels=[("كل أسبوعين", "أسبوعين", 1450, 500)]),
    ("c4", 6): _s(mood_E="cry", props=[("1f375", "الشاي", 960, 240, 200)]),
    ("c4", 7): _s(mood_P="smug", props=[("1f372", "المرقة", 880, 240, 170), ("1f9c0", "والجبنة", 1050, 240, 170)]),
    ("c4", 8): _s(mood_E="smug", props=[("1f36c", "سكر", 960, 240, 190)]),
    ("c4", 9): _s(mood_P="smug"),
    ("c4", 10): _s(mood_E="happy", arms_E="cheer", props=[("1f4da", "الكتب", 960, 240, 190)]),
    ("c4", 11): _s(mood_P="smug", props=[("1f9fb", "بمنديل", 880, 240, 170), ("1f36c", "سكر", 1050, 240, 160)]),
    ("c4", 12): _s(mood_P="smug", props=[("1f4a7", "ريق", 960, 240, 190)]),
    ("c4", 13): _s(mood_E="happy"),
    ("c5", 0): dict(kind="photo", photo=CAMEL, move="in"),
    ("c5", 1): dict(kind="number", text="دهون", on="دهون", photo=CAMEL),
    ("c5", 2): dict(kind="number", text="٣٥ كيلو", on="خمسة", photo=CAMEL),
    ("c5", 3): dict(kind="photo", photo=CAMELS, move="left"),
    ("c5", 4): _s(mood_E="smug", props=[("1f975", "العطش", 960, 240, 200)]),
    ("c5", 5): _s(mood_P="smug", props=[("1f4a7", "نقطة", 960, 240, 190)]),
    ("c5", 6): dict(kind="number", text="١٠٠ لتر", on="مِيت", photo=CAMELS, labels=[("في ١٠ دقايق", "عشر", 960, 720)]),
    ("c5", 7): dict(kind="photo", photo=CAMELS, move="in"),
    ("c5", 8): _s(mood_P="smug", props=[("26a0", "خطر", 960, 240, 200)]),
    ("c5", 9): _s(mood_P="smug", props=[("1f95a", "بيضاوي", 960, 240, 190)]),
    ("c5", 10): dict(kind="photo", photo=CAMEL, move="in", focus=(0.3, 0.3)),
    ("c5", 11): _s(mood_E="shock"),
    ("c5", 12): _s(mood_E="dizzy", props=[("1f95b", "كوباية", 960, 240, 190)]),
    ("c6", 0): dict(kind="photo", photo=WALL, move="in"),
    ("c6", 1): dict(kind="photo", photo=EARTHRISE, move="in"),
    ("c6", 2): dict(kind="photo", photo=MARBLE, move="out"),
    ("c6", 3): _s(mood_E="smug", props=[("1f680", "الفضاء", 960, 240, 200)]),
    ("c6", 4): dict(kind="photo", photo=ISS_EGYPT, move="in"),
    ("c6", 5): dict(kind="photo", photo=WALL, move="left"),
    ("c6", 6): dict(kind="number", text="٢١ ألف كيلو", on="ألف", photo=WALL),
    ("c6", 7): _s(mood_E="shock", props=[("1f5fa", "أمريكا", 960, 240, 200)]),
    ("c6", 8): _s(mood_P="smug", props=[("1f680", "رائد", 880, 240, 170), ("1f50d", "دور", 1050, 240, 160)]),
    ("c6", 9): _s(mood_E="shock"),
    ("c6", 10): dict(kind="photo", photo=CAIRO_NIGHT, move="in"),
    ("c6", 11): _s(mood_P="smug", props=[("1f4f7", "بالكاميرا", 960, 240, 200)]),
    ("c7", 0): dict(kind="number", text="١٠٪", on="العشرة"),
    ("c7", 1): _s(mood_P="smug", props=[("1f9e0", "المخ", 960, 240, 200)]),
    ("c7", 2): _s(mood_P="smug", props=[("1f5e3", "الكلام", 800, 240, 150), ("1f3c3", "الحركة", 960, 240, 150), ("1f441", "النظر", 1120, 240, 150)]),
    ("c7", 3): GLOWB,
    ("c7", 4): dict(GLOWB, cont=True),
    ("c7", 5): WEIGHT,
    ("c7", 6): WEIGHT,
    ("c7", 7): _s(mood_P="smug", props=[("1f4dc", "قديم", 960, 240, 200)]),
    ("c7", 8): dict(kind="number", text="١٠٪", on="عشرة"),
    ("c7", 9): dict(kind="number", text="٨٦ مليار", on="وتمانين", photo=PURKINJE),
    ("c7", 10): _s(mood_E="dizzy", props=[("1f511", "المفاتيح", 960, 240, 190)]),
    ("c7", 11): _s(mood_P="smug", props=[("1f915", "بالوجع", 960, 240, 190), ("274c", "مبيحسش", 960, 240, 170)]),
    ("c7", 12): _s(mood_P="smug", props=[("1f3e5", "عمليات", 960, 240, 200)]),
    ("c7", 13): _s(mood_E="panic", props=[("1f489", "الحقنة", 960, 240, 190)]),
    ("c7", 14): dict(kind="number", text="١٠٠٪", on="مِيَّة"),
    ("c7", 15): dict(GLOWB, cont=True),
    ("end", 0): _s(mood_E="cry"),
    ("end", 1): _s(mood_P="happy", props=[("2753", "نسأل", 960, 240, 190)]),
    ("end", 2): dict(kind="photo", photo=EARTHRISE, move="out"),
    ("end", 3): _s(mood_E="happy", arms_E="cheer", props=[("1f41f", "للسمكة", 960, 240, 200)]),
}
