# -*- coding: utf-8 -*-
"""FS-F10 — Fi Sabil long-form film 10: «إزاي حتة ملح غيرت التاريخ؟» (Fri Mar 19 2027, 18:00Z).

Same format as FS-F01. Guardrails: no diet or medical advice beyond "too much or too little both harm"; no political
episodes (the Salt March is left out); "salary" only as "the word comes from salt", not the disputed paid-in-salt myth.

Facts (checked; rounded on screen):
- Table salt is sodium chloride. Sodium (with potassium) carries every nerve signal and every heartbeat; the kidneys
  keep blood sodium in a tight range. An adult body holds roughly 200-250 g of salt (sodium chloride equivalent).
- Salt preserves food by drawing water out of microbes and food (osmosis): salted fish (Egyptian feseekh, renga),
  pickles (mekhallel), cheese.
- Ancient Egypt: natron, a natural salt mixture (sodium carbonate, bicarbonate, chloride, sulphate) from Wadi El
  Natrun, dried the body for about 40 days in mummification; Tutankhamun's embalming cache (Met 09.184) includes
  natron bags. Egyptians also salted fish and birds.
- Siwa Oasis: salt lakes; the old town Shali is built of kershef (salt-crusted mud blocks); heavy rain in 1926
  damaged it badly. Today salt is harvested from the lakes and even used for salt-block buildings.
- Saharan salt caravans carried rock-salt slabs from Taghaza and later Taoudenni (Mali) to Timbuktu; salt was traded
  for gold; Ibn Battuta described Taghaza's houses and mosque built of salt (1352).
- "Salary" comes from Latin salarium, from sal (salt); the soldiers-paid-in-salt story is not attested.
- Wieliczka salt mine (Poland) has chapels carved in salt (UNESCO site).
- Today salt is cheap; most is used by industry (chemicals, de-icing), only a part is eaten.
- Health (WHO): adults are advised under 5 g of salt a day; most people eat about twice that.
"""

TITLE = "إزاي حتة ملح غيرت التاريخ؟"
SLOT = "2027-03-19T17:00:00Z"   # US DST from Mar 14 2027: 12 PM Chicago = 17:00Z
NEXT = "الجمعة الجاية: مين اللي قرر إن اليوم أربعة وعشرين ساعة؟"
COMMENT = "تقدر تعيش أسبوع من غير ملح؟ 👇"
NUDGE = "تابعنا… فيلم جديد كل جمعة"

CHAPTERS = [
    ("cold", ""),
    ("c1", "الملح اللي في أعصابك"),
    ("c2", "الملح بيشفط المَيَّة"),
    ("c3", "ملح المومياوات"),
    ("c4", "مدينة من ملح"),
    ("c5", "قوافل الملح والدهب"),
    ("c6", "المرتب… والملح"),
    ("c7", "من كنز لترابيزة المطبخ"),
    ("end", ""),
]

SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "E", "الأكل ده ناقصه ملح!", "Mariam tasting"),
    ("cold", "P", "إنتي مش بس عايزة ملح… إنتي محتاجاه عشان تعيشي.", "salt"),
    ("cold", "E", "عشان أعيش؟! ده رشة على السلطة!", "salt shaker"),
    ("cold", "P", "الرشة دي… كل دقة في قلبك محتاجاها.", "heartbeat"),
    ("cold", "P", "وفي يوم من الأيام… الملح كان بيتبدل بالدهب.", "gold"),
    ("cold", "E", "بالدهب؟! أمال أنا مرمياه على الترابيزة كده ليه؟!", ""),
    ("cold", "P", "تعالي نشوف إزاي حتة ملح… غيرت التاريخ.", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "الملح اللي في المطبخ ده… اسمه كلوريد الصوديوم.", "salt crystals"),
    ("c1", "P", "والصوديوم ده… جسمك مبيقدرش يستغنى عنه.", ""),
    ("c1", "E", "ليه؟ بيعمل إيه؟", ""),
    ("c1", "P", "كل رسالة من مخك لإيدك… ماشية بالصوديوم.", "nerve signal"),
    ("c1", "P", "العصب بيفتح أبواب صغيرة… والصوديوم يدخل بسرعة.", "ion channels"),
    ("c1", "P", "وده بيعمل شرارة كهربا… تجري في العصب.", "electric spark"),
    ("c1", "E", "يعني الملح بيشغل الكهربا اللي جوايا!", ""),
    ("c1", "P", "بالظبط… حتى القلب… كل دقة محتاجة الصوديوم.", "heart"),
    ("c1", "P", "وجسمك فيه حوالي ميتين جرام ملح.", "number 200 g"),
    ("c1", "E", "ميتين جرام؟! ده كيس ملح صغير جوايا!", "small salt bag"),
    ("c1", "P", "تقريبًا… وعشان كده الدموع والعرق طعمهم مالح.", "tear"),
    ("c1", "P", "والمَيَّة اللي في جسمك… طعمها مالح شوية… زي البحر بس أخف بكتير.", "body water"),
    ("c1", "E", "يعني جوايا بحر صغير!", ""),
    ("c1", "P", "والكلى بتحسب الملح بالمللي… مينفعش يزيد أوي ولا يقل أوي.", "kidneys"),
    ("c1", "E", "يعني الملح الزيادة وحش… والناقص وحش؟", ""),
    ("c1", "P", "الاتنين وحشين… والدكتور هو اللي يقولك الكمية الصح.", "doctor"),
    # ---------------- 2 ----------------
    ("c2", "P", "بس الملح ليه سر تاني… خلاه أهم حاجة في التاريخ.", ""),
    ("c2", "P", "زمان مكانش فيه تلاجات.", "no fridge"),
    ("c2", "E", "يا نهار أبيض! والأكل كان بيبوظ؟", ""),
    ("c2", "P", "بيبوظ بسرعة… عشان الميكروبات بتاكله.", "spoiled food"),
    ("c2", "P", "والميكروبات دي محتاجة مَيَّة عشان تعيش.", "microbes and water"),
    ("c2", "P", "ولما تحطي الملح… الملح يشفط المَيَّة.", "salt drawing water"),
    ("c2", "P", "من الأكل… ومن الميكروب نَفْسُه.", ""),
    ("c2", "E", "يعني الميكروب بينشف ويموت؟", ""),
    ("c2", "P", "بالظبط… ودي اسمها الخاصية الأسموزية.", "osmosis"),
    ("c2", "P", "جربي تحطي ملح على خيارة… وبعد شوية هتلاقيها نزلت مَيَّة.", "salted cucumber"),
    ("c2", "E", "صح! عشان كده الطماطم بتعمل مَيَّة في السلطة!", "salad"),
    ("c2", "P", "ومن هنا جه المخلل… والجبنة القديمة… والفسيخ.", "pickles"),
    ("c2", "E", "الفسيخ! شم النسيم!", "feseekh"),
    ("c2", "P", "والسمك المملح ده لازم يتعمل بطريقة نضيفة ومضبوطة… وإلا يبقى خطر.", "warning"),
    ("c2", "E", "عشان كده لازم نشتريه من مكان مضمون!", ""),
    ("c2", "P", "وده كله أكل اتحفظ بالملح… قبل الكهربا بآلاف السنين.", ""),
    # ---------------- 3 ----------------
    ("c3", "P", "والمصريين القدام عرفوا سر شفط المَيَّة ده… واستعملوه في حاجة أعجب.", ""),
    ("c3", "E", "في إيه؟", ""),
    ("c3", "P", "في التحنيط!", "mummy"),
    ("c3", "P", "كانوا بيستعملوا ملح طبيعي اسمه النطرون.", "natron"),
    ("c3", "P", "وكانوا بيجيبوه من مكان في الصحرا… لسه اسمه لحد النهارده وادي النطرون.", "Wadi El Natrun"),
    ("c3", "E", "وادي النطرون! ده على طريق إسكندرية!", "map"),
    ("c3", "P", "هو ده… والنطرون ده كان بيتحط على الجسم حوالي أربعين يوم.", "number 40 days"),
    ("c3", "P", "يشفط كل المَيَّة… فالجسم ينشف ومايبوظش.", ""),
    ("c3", "E", "يعني المومياء… زي الفسيخ؟!", "Mariam laughing"),
    ("c3", "P", "نَفْس الفكرة العلمية… بس باحترام أكتر بكتير.", ""),
    ("c3", "P", "ولما لقوا الحاجات اللي اتحنط بيها توت عنخ آمون…", "Tutankhamun"),
    ("c3", "P", "لقوا معاها أكياس فيها نطرون.", "natron bags"),
    ("c3", "E", "من أيام توت عنخ آمون؟! لسه موجودة؟", ""),
    ("c3", "P", "موجودة في متحف… وعمرها أكتر من تلات آلاف سنة.", "museum"),
    # ---------------- 4 ----------------
    ("c4", "P", "وفي مصر برضه… مدينة اتبنت من الملح.", "Siwa"),
    ("c4", "E", "من الملح؟! بتهزر!", ""),
    ("c4", "P", "في واحة سيوة… في الصحرا الغربية.", "map Siwa"),
    ("c4", "P", "حوالين سيوة بحيرات مالحة أوي.", "salt lakes"),
    ("c4", "P", "وبنوا بيوت البلد القديمة من طوب طين فيه ملح كتير… اسمه كرشيف.", "kershef walls"),
    ("c4", "P", "الملح بيمسك الطين… والحيطان تبقى ناشفة وساقعة.", ""),
    ("c4", "E", "وبيقعدوا فيها من غير ما تدوب؟", ""),
    ("c4", "P", "سيوة مبتمطرش تقريبًا… فالبيوت فضلت مئات السنين.", "dry sky"),
    ("c4", "P", "لحد ما في سنة ألف تسعمية ستة وعشرين… نزل مطر جامد كام يوم.", "number 1926"),
    ("c4", "E", "يا خبر! البيوت داب جزء منها؟", ""),
    ("c4", "P", "جزء كبير… والناس بنوا بيوت جديدة تحت.", ""),
    ("c4", "P", "والنهارده البحيرات دي بيطلعوا منها ملح… وفيه حمامات ملح بيعوم فيها الناس.", "floating in salt water"),
    ("c4", "E", "بيعوموا من غير ما يغرقوا؟", ""),
    ("c4", "P", "المَيَّة المالحة أتقل… فبتشيل الجسم لفوق.", ""),
    ("c4", "P", "زي البحر الميت… مَيِّته مالحة أوي… والناس بتقرا الجرايد وهي نايمة على المَيَّة.", "Dead Sea floating"),
    ("c4", "E", "نايمة على المَيَّة؟! ده أحسن من السرير!", ""),
    # ---------------- 5 ----------------
    ("c5", "P", "وفي صحرا أفريقيا الكبيرة… الملح كان أغلى من كده كمان.", "Sahara"),
    ("c5", "P", "كان فيه مناجم ملح في نص الصحرا… الملح طالع ألواح كبيرة.", "salt slabs"),
    ("c5", "P", "وقوافل جمال تشيل الألواح دي… وتمشي أسابيع في الصحرا.", "camel caravan"),
    ("c5", "E", "أسابيع؟! عشان ملح؟!", ""),
    ("c5", "P", "والقافلة الواحدة ساعات كان فيها آلاف الجمال.", "long caravan"),
    ("c5", "E", "آلاف الجمال؟! ده طابور مالوش آخر!", ""),
    ("c5", "P", "عشان في الجنوب… في البلاد الحر… الناس محتاجة الملح ومفيش.", ""),
    ("c5", "P", "وكانوا بيبدلوه بالدهب… في مدينة اسمها تمبكتو.", "Timbuktu"),
    ("c5", "E", "ملح قصاد دهب!", "salt and gold"),
    ("c5", "P", "والرحالة المغربي ابن بطوطة… زار منجم ملح هناك.", "Ibn Battuta"),
    ("c5", "P", "وكتب إن البيوت والجامع هناك… مبنيين من ألواح الملح.", "salt houses"),
    ("c5", "E", "تاني بيوت ملح؟! الناس دي بتحب الملح أوي!", ""),
    ("c5", "P", "وفي بولندا فيه منجم ملح… محفور جواه كنيسة كاملة من الملح.", "salt mine chapel"),
    ("c5", "P", "حتى النجف اللي فيها… من بلورات الملح.", "salt chandelier"),
    # ---------------- 6 ----------------
    ("c6", "P", "والملح دخل كمان في الكلام اللي بنقوله.", ""),
    ("c6", "P", "كلمة المرتب بالإنجليزي… جاية من كلمة ملح باللاتيني.", "word salary"),
    ("c6", "E", "المرتب جاي من الملح؟! يعني زمان قبضوا ملح؟", ""),
    ("c6", "P", "دي حكاية مشهورة… بس مفيش دليل إنها حصلت كده.", "question mark"),
    ("c6", "P", "المؤكد إن أصل الكلمة نَفْسَها من الملح.", ""),
    ("c6", "P", "وكلمة سلطة نَفْسَها… جاية من الملح.", "word salad"),
    ("c6", "E", "السلطة؟! من الملح برضه؟!", ""),
    ("c6", "P", "أيوة… زمان كانوا بيرشوا الملح على الخضرة… فسموها الخضرة المملحة.", "salted greens"),
    ("c6", "E", "طب وعندنا في العربي؟", ""),
    ("c6", "P", "عندنا: بيني وبينه عيش وملح.", "bread and salt"),
    ("c6", "P", "يعني أكلنا مع بعض… وبقى بينا أمان.", ""),
    ("c6", "E", "عيش وملح… يعني صحاب بجد!", ""),
    ("c6", "P", "بالظبط… الملح كان رمز للعهد والثقة.", "handshake"),
    # ---------------- 7 ----------------
    ("c7", "P", "النهارده… الملح بقى أرخص حاجة في المطبخ.", "cheap salt"),
    ("c7", "P", "بيطلعوه من البحر… بيسيبوا مَيَّة البحر تتبخر في أحواض.", "salt pans"),
    ("c7", "P", "وكل لتر من مَيَّة البحر… فيه حوالي خمسة وتلاتين جرام ملح.", "number 35 g"),
    ("c7", "E", "يعني البحر ده مخزن ملح عملاق!", ""),
    ("c7", "P", "ويطلعوه من المناجم… ومن البحيرات.", ""),
    ("c7", "E", "طب الدنيا بتستعمل ملح قد إيه؟", ""),
    ("c7", "P", "مئات الملايين من الأطنان كل سنة.", "number hundreds of millions of tons"),
    ("c7", "P", "وأغلبه مش للأكل… للمصانع… ولإذابة التلج من على الطرق في البلاد الساقعة.", "salting a road"),
    ("c7", "E", "التلج؟! بيرشوا ملح على الشارع؟", ""),
    ("c7", "P", "أيوة… المَيَّة المالحة بتتجمد في درجة أوطى… فالتلج يسيح.", "melting ice"),
    ("c7", "P", "وحتة أخيرة… ناس كتير بتاكل ملح أكتر من اللازم.", ""),
    ("c7", "P", "منظمة الصحة العالمية بتقول: أقل من خمسة جرام في اليوم للكبار.", "number 5 g"),
    ("c7", "P", "يعني حوالي معلقة شاي صغيرة… طول اليوم.", "teaspoon"),
    ("c7", "E", "معلقة صغيرة… ده الملح اللي في الشيبسي لوحده كتير!", "chips"),
    # ---------------- end ----------------
    ("end", "P", "يعني الرشة دي…", "salt shaker"),
    ("end", "P", "بتشغل أعصابك… وحفظت أكل أجدادك… ونشفت المومياوات… واتبدلت بالدهب.", "montage"),
    ("end", "E", "وأنا كنت بكبها على الترابيزة كده!", ""),
    ("end", "P", "رشي بس… بحساب.", ""),
    ("end", "E", "بحساب… زي الدهب!", "gold"),
]

# ---------------------------------------------------------------- pictures (Met Open Access CC0 + NASA public domain)
NATRON = "MET:587568"        # bag of natron from Tutankhamun's embalming cache
BANDAGE = "MET:548838"       # linen bandage from the same cache
CARAVAN = "MET:441358"       # "Halt of Caravans" (19th-century painting): camels in the desert
SALTFLAT = "NASA:iss043e182395"   # white salt lakes and flats in the Western Desert, from the ISS
DEADSEA = "NASA:sts077-732-093"   # the Dead Sea rift from the shuttle
NIGER = "NASA:PIA12305"           # the Niger near Timbuktu (ASTER)
SAHARA = "NASA:iss066e137392"     # Saharan dune sea from the ISS

TITLE_PHOTO = NATRON
MUSIC = ["Investigations"]

VIS = {
    ("cold", 0): dict(kind="duo", mood_E="disgust", props=[("1f957", "الأكل", 960, 250, 210)]),
    ("cold", 1): dict(kind="duo", mood_P="smug", props=[("1f9c2", "ملح", 960, 250, 220)]),
    ("cold", 2): dict(kind="duo", mood_E="shock", props=[("1f957", "السلطة", 960, 250, 200)]),
    ("cold", 3): dict(kind="duo", mood_P="smug", props=[("1f493", "قلبك", 960, 250, 210)]),
    ("cold", 4): dict(kind="duo", mood_P="smug", props=[("1f9c2", "الملح", 860, 250, 170), ("1fa99", "بالدهب", 1060, 250, 170)]),
    ("cold", 5): dict(kind="duo", mood_E="shock", arms_E="up"),
    ("cold", 6): dict(kind="photo", photo=CARAVAN, move="right"),
    ("c1", 0): dict(kind="duo", mood_P="smug", props=[("1f9c2", "الملح", 960, 250, 210)]),
    ("c1", 3): dict(kind="duo", mood_P="smug", props=[("1f9e0", "مخك", 860, 250, 170), ("270b", "لإيدك", 1060, 250, 170)]),
    ("c1", 4): dict(kind="duo", mood_P="smug", props=[("1f6aa", "أبواب", 960, 250, 200)]),
    ("c1", 5): dict(kind="duo", mood_P="smug", props=[("26a1", "شرارة", 960, 250, 210)]),
    ("c1", 6): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("26a1", "الكهربا", 960, 250, 210)]),
    ("c1", 7): dict(kind="duo", mood_P="smug", props=[("1f493", "القلب", 960, 250, 210)]),
    ("c1", 8): dict(kind="number", text="≈ ٢٠٠ جرام", on="ميتين"),
    ("c1", 10): dict(kind="duo", mood_P="smug", props=[("1f4a7", "الدموع", 960, 250, 200)]),
    ("c1", 12): dict(kind="duo", mood_E="happy", props=[("1f30a", "بحر", 960, 250, 210)]),
    ("c1", 15): dict(kind="duo", mood_P="smug", props=[("1f468_200d_2695_fe0f", "والدكتور", 960, 250, 210)]),
    ("c2", 1): dict(kind="duo", mood_P="smug", props=[("1f9ca", "تلاجات", 960, 250, 200)]),
    ("c2", 3): dict(kind="duo", mood_E="disgust", props=[("1f9a0", "الميكروبات", 960, 250, 200)]),
    ("c2", 5): dict(kind="duo", mood_P="smug", props=[("1f9c2", "الملح", 860, 250, 170), ("1f4a7", "المَيَّة", 1060, 250, 170)]),
    ("c2", 7): dict(kind="duo", mood_E="shock", props=[("1f9a0", "الميكروب", 960, 250, 200)]),
    ("c2", 9): dict(kind="duo", mood_P="smug", props=[("1f952", "خيارة", 960, 250, 210)]),
    ("c2", 10): dict(kind="duo", mood_E="happy", props=[("1f345", "الطماطم", 960, 250, 210)]),
    ("c2", 11): dict(kind="duo", mood_P="smug", props=[("1f952", "المخلل", 760, 250, 160), ("1f9c0", "والجبنة", 960, 250, 160), ("1f41f", "والفسيخ", 1160, 250, 160)]),
    ("c2", 12): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f41f", "الفسيخ", 960, 250, 210)]),
    ("c2", 15): dict(kind="number", text="آلاف السنين", on="بآلاف"),
    ("c3", 0): dict(kind="photo", photo=BANDAGE, move="right"),
    ("c3", 3): dict(kind="photo", photo=NATRON, move="in"),
    ("c3", 4): dict(kind="photo", photo=SALTFLAT, move="in"),
    ("c3", 5): dict(kind="duo", mood_E="happy", props=[("1f5fa", "إسكندرية", 960, 250, 200)]),
    ("c3", 6): dict(kind="number", text="≈ ٤٠ يوم", on="أربعين", photo=NATRON),
    ("c3", 8): dict(kind="duo", mood_E="happy", props=[("1f41f", "الفسيخ", 960, 250, 200)]),
    ("c3", 10): dict(kind="photo", photo=BANDAGE, move="in"),
    ("c3", 11): dict(kind="photo", photo=NATRON, move="in"),
    ("c3", 13): dict(kind="number", text="+٣٠٠٠ سنة", on="آلاف", photo=NATRON),
    ("c4", 0): dict(kind="duo", set="desert", mood_P="smug", props=[("1f3d8", "مدينة", 960, 250, 210)]),
    ("c4", 1): dict(kind="duo", set="desert", mood_E="shock", arms_E="up"),
    ("c4", 2): dict(kind="duo", set="desert", mood_P="smug", props=[("1f334", "سيوة", 960, 250, 210)]),
    ("c4", 3): dict(kind="photo", photo=SALTFLAT, move="right"),
    ("c4", 4): dict(kind="duo", set="desert", mood_P="smug", props=[("1f9f1", "طوب", 960, 250, 200)]),
    ("c4", 7): dict(kind="duo", set="desert", mood_P="smug", props=[("2600", "مبتمطرش", 960, 200, 200)]),
    ("c4", 8): dict(kind="duo", set="desert", mood_E="shock", props=[("1f327", "مطر", 960, 220, 220)]),
    ("c4", 9): dict(kind="duo", set="desert", mood_E="cry"),
    ("c4", 11): dict(kind="photo", photo=SALTFLAT, move="in"),
    ("c4", 13): dict(kind="duo", mood_P="smug", props=[("1f3ca", "لفوق", 960, 250, 210)]),
    ("c4", 14): dict(kind="photo", photo=DEADSEA, move="in"),
    ("c4", 15): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f6cf", "السرير", 960, 250, 200)]),
    ("c5", 0): dict(kind="photo", photo=SAHARA, move="in"),
    ("c5", 1): dict(kind="duo", set="desert", mood_P="smug", props=[("26cf", "مناجم", 960, 250, 210)]),
    ("c5", 2): dict(kind="photo", photo=CARAVAN, move="in"),
    ("c5", 3): dict(kind="duo", set="desert", mood_E="shock", props=[("1f9c2", "ملح", 960, 250, 200)]),
    ("c5", 4): dict(kind="number", text="آلاف الجمال", on="آلاف", photo=CARAVAN),
    ("c5", 5): dict(kind="duo", set="desert", mood_E="shock", props=[("1f42a", "طابور", 960, 250, 210)]),
    ("c5", 7): dict(kind="photo", photo=NIGER, move="in"),
    ("c5", 8): dict(kind="duo", set="desert", mood_E="happy", arms_E="cheer", props=[("1f9c2", "ملح", 860, 250, 170), ("1fa99", "دهب", 1060, 250, 170)]),
    ("c5", 9): dict(kind="duo", set="desert", mood_P="smug", props=[("1f9ed", "الرحالة", 960, 250, 200)]),
    ("c5", 10): dict(kind="duo", set="desert", mood_P="smug", props=[("1f54c", "والجامع", 960, 250, 200)]),
    ("c5", 12): dict(kind="duo", mood_P="smug", props=[("26cf", "منجم", 960, 250, 200)]),
    ("c5", 13): dict(kind="duo", mood_P="smug", props=[("1f48e", "بلورات", 960, 250, 210)]),
    ("c6", 1): dict(kind="duo", mood_P="smug", props=[("1f4b0", "المرتب", 960, 250, 210)]),
    ("c6", 3): dict(kind="duo", mood_P="smug", props=[("2753", "دليل", 960, 250, 200)]),
    ("c6", 5): dict(kind="duo", mood_P="smug", props=[("1f957", "سلطة", 960, 250, 210)]),
    ("c6", 7): dict(kind="duo", mood_P="smug", props=[("1f96c", "الخضرة", 960, 250, 210)]),
    ("c6", 9): dict(kind="duo", mood_P="smug", props=[("1f35e", "عيش", 860, 250, 170), ("1f9c2", "وملح", 1060, 250, 170)]),
    ("c6", 11): dict(kind="duo", mood_E="happy", arms_E="cheer"),
    ("c6", 12): dict(kind="duo", mood_P="smug", props=[("1f91d", "والثقة", 960, 250, 210)]),
    ("c7", 1): dict(kind="duo", mood_P="smug", props=[("1f30a", "البحر", 960, 250, 210)]),
    ("c7", 2): dict(kind="number", text="≈ ٣٥ جرام / لتر", on="وتلاتين"),
    ("c7", 3): dict(kind="duo", mood_E="shock", props=[("1f30a", "البحر", 960, 250, 210)]),
    ("c7", 6): dict(kind="number", text="مئات الملايين من الأطنان", on="مئات"),
    ("c7", 7): dict(kind="duo", mood_P="smug", props=[("1f3ed", "للمصانع", 860, 250, 170), ("2744", "التلج", 1060, 250, 170)]),
    ("c7", 8): dict(kind="duo", mood_E="shock", props=[("1f6e3", "الشارع", 960, 250, 200)]),
    ("c7", 11): dict(kind="number", text="أقل من ٥ جرام / يوم", on="خمسة"),
    ("c7", 12): dict(kind="duo", mood_P="smug", props=[("1f944", "معلقة", 960, 250, 210)]),
    ("c7", 13): dict(kind="duo", mood_E="shock", props=[("1f35f", "الشيبسي", 960, 250, 210)]),
    ("end", 0): dict(kind="duo", mood_P="smug", props=[("1f9c2", "الرشة", 960, 250, 220)]),
    ("end", 1): dict(kind="photo", photo=NATRON, move="out"),
    ("end", 4): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1fa99", "الدهب", 960, 250, 210)]),
}

PHOTO_POOL = [NATRON, BANDAGE, CARAVAN, SALTFLAT, DEADSEA, NIGER, SAHARA]
