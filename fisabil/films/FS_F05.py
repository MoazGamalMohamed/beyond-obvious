# -*- coding: utf-8 -*-
"""FS-F05 — Fi Sabil long-form film 5: «قلبك بيدق مِيَّة ألف مرة في اليوم… وعمره ما بيتعب؟» (Fri Feb 12 2027, 18:00Z).

Same format as FS-F01. No medical advice (no dosing, no treatment); general facts only.

Facts (checked; rounded on screen):
- An adult heart at rest beats about 60-100 times a minute; at ~70 a minute that is about 100,000 beats a day and
  roughly 2.5-3 billion in a lifetime (AHA; standard physiology texts).
- The heart is about the size of a fist and weighs roughly 250-350 g.
- At rest it pumps about 5 litres a minute, roughly 7,000 litres a day.
- Four chambers (two atria, two ventricles) and four valves; "lub-dub" is the sound of the valves closing
  (lub = mitral + tricuspid, dub = aortic + pulmonary).
- Right side sends blood to the lungs, left side to the body; the left ventricle wall is the thickest.
- The beat starts in the heart's own pacemaker, the sinoatrial (SA) node; the heart keeps beating even with its
  nerves cut (heart transplants beat without the original nerve supply).
- Heart muscle does not tire like skeletal muscle: mitochondria are about a third of each cell's volume, it rests
  between beats (about two-thirds of each cycle at rest is relaxation), and its blood supply (coronary arteries)
  never stops.
- Ebers papyrus (about 1550 BC): the heart "speaks" in the vessels of every part of the body; Egyptian physicians
  felt the pulse. Book of the Dead, spell 125: the heart is weighed against the feather of Ma'at; heart scarabs were
  placed on the mummy's chest.
- William Harvey, De Motu Cordis (1628): blood circulates, pumped round by the heart. Ibn al-Nafis (Cairo/Damascus,
  13th century) had already described blood passing through the lungs (pulmonary circulation).
- The blood vessels of one adult, end to end, are very roughly 100,000 km: say "more than twice around the Earth".
"""

TITLE = "قلبك بيدق مِيَّة ألف مرة في اليوم… وعمره ما بيتعب؟"
SLOT = "2027-02-12T18:00:00Z"
NEXT = "الجمعة الجاية: إزاي راجل قاس الأرض كلها بضل عصاية؟"
COMMENT = "حط إيدك على قلبك دلوقتي وعد الدقات دقيقة… طلعت كام؟ 👇"
NUDGE = "تابعنا… فيلم جديد كل جمعة"

CHAPTERS = [
    ("cold", ""),
    ("c1", "مِيَّة ألف دقة"),
    ("c2", "طرمبة سبعة آلاف لتر"),
    ("c3", "تك تك… الأبواب"),
    ("c4", "الشرارة"),
    ("c5", "ليه عمره ما بيتعب؟"),
    ("c6", "المصريين حسوه الأول"),
    ("c7", "الدم بيلف"),
    ("end", ""),
]

SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "P", "حطي إيدك على صدرك… الناحية الشمال شوية.", "hand on chest"),
    ("cold", "E", "حاسة بحاجة بتخبط!", "Mariam hand on chest"),
    ("cold", "P", "ده قلبك… وهو بيدق من قبل ما تتولدي.", "heart"),
    ("cold", "P", "ومن ساعتها عمره ما وقف… ولا لحظة.", "heart beating"),
    ("cold", "E", "ولا لحظة؟! وهو مش بيتعب؟", ""),
    ("cold", "P", "ده بيدق حوالي مِيَّة ألف مرة في اليوم.", "number 100,000"),
    ("cold", "E", "مِيَّة ألف؟! وأنا بتعب من عشر تمارين ضغط!", "Mariam push-ups"),
    ("cold", "P", "تعالي نشوف… إزاي حتة قد إيدك بتعمل كده.", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "قلبك حجمه تقريبًا قد قبضة إيدك.", "fist"),
    ("c1", "P", "ووزنه حوالي تلتمية جرام… زي تفاحتين كبار.", "number 300 g"),
    ("c1", "E", "بس؟! ده أنا كنت فاكراه أكبر من كده بكتير!", ""),
    ("c1", "P", "وهو مرتاح… بيدق حوالي سبعين مرة في الدقيقة.", "number 70 / minute"),
    ("c1", "P", "اضربي سبعين في ستين دقيقة… في أربعة وعشرين ساعة.", "multiplication"),
    ("c1", "E", "استنى… أنا مش بعرف أحسب من غير الموبايل!", "phone calculator"),
    ("c1", "P", "وقلب البيبي الصغير بيدق أسرع… أكتر من مِيَّة مرة في الدقيقة.", "baby"),
    ("c1", "E", "عشان كده البيبي دايمًا مستعجل!", ""),
    ("c1", "P", "تطلع حوالي مِيَّة ألف دقة في اليوم.", "number 100,000"),
    ("c1", "P", "وفي السنة… حوالي سبعة وتلاتين مليون دقة.", "number 37 million"),
    ("c1", "E", "سبعة وتلاتين مليون؟! في سنة واحدة؟", ""),
    ("c1", "P", "ولو عشتي تمانين سنة… أكتر من مليارين ونص دقة.", "number 2.5 billion"),
    ("c1", "E", "يا نهار أبيض! ومن غير ولا إجازة؟", "Mariam shocked"),
    ("c1", "P", "ولا إجازة… ولا حتى وإنتي نايمة.", "sleeping"),
    ("c1", "P", "وهو بيدق أسرع لما تجري أو تتخضي.", "running"),
    ("c1", "P", "وأبطأ لما تهدي وتنامي.", ""),
    ("c1", "E", "طب هو بيعمل إيه في كل دقة دي؟", ""),
    ("c1", "P", "بيعمل أهم شغلانة في جسمك كله… بيزق الدم.", "blood flow"),
    # ---------------- 2 ----------------
    ("c2", "P", "القلب ده طرمبة… طرمبة عضلات.", "pump"),
    ("c2", "P", "كل دقة… بيعصر الدم ويزقه في الجسم.", "heart squeezing"),
    ("c2", "P", "وهو مرتاح… بيزق حوالي خمسة لتر في الدقيقة.", "number 5 L / minute"),
    ("c2", "E", "خمسة لتر؟! ده قد جركن مَيَّة!", "water jerrycan"),
    ("c2", "P", "يعني في اليوم… حوالي سبعة آلاف لتر.", "number 7,000 L"),
    ("c2", "E", "سبعة آلاف لتر؟! دي تملا حمام سباحة صغير!", "small pool"),
    ("c2", "P", "تقريبًا… أو تملا خزان مَيَّة بيت كامل كذا مرة.", "water tank"),
    ("c2", "E", "وطول العمر؟", ""),
    ("c2", "P", "طول العمر… يملا حوالي تمانين حمام سباحة أولمبي.", "number 80 pools"),
    ("c2", "E", "تمانين؟! قلبي ده بطل أولمبي!", "medal"),
    ("c2", "E", "طب هو الدم بيروح فين بالسرعة دي؟", ""),
    ("c2", "P", "لكل حتة في جسمك… من راسك لصوابع رجلك.", "body outline"),
    ("c2", "P", "بيوديلها أكسجين وأكل… ويرجع بالحاجات اللي مش محتاجاها.", "oxygen"),
    ("c2", "P", "والطريق اللي الدم ماشي فيه… طويل أوي.", "blood vessels"),
    ("c2", "P", "لو حطينا كل عروق جسمك ورا بعض…", ""),
    ("c2", "P", "هتلف حوالين الأرض أكتر من مرتين!", "Earth with a line around it"),
    ("c2", "E", "عروقي أنا؟! تلف حوالين الأرض؟!", "Mariam shocked"),
    ("c2", "P", "أغلبها عروق رفيعة أوي… أرفع من الشعرة.", "capillaries"),
    ("c2", "E", "طب وإيه الصوت اللي بسمعه ده؟ تك تك؟", ""),
    # ---------------- 3 ----------------
    ("c3", "P", "عشان نفهم الصوت… لازم نشوف القلب من جوه.", "heart inside"),
    ("c3", "P", "القلب جواه أربع أوض.", "number 4 chambers"),
    ("c3", "E", "أوض؟! هو القلب شقة؟", "house"),
    ("c3", "P", "شقة صغيرة فيها أربع أوض… اتنين فوق واتنين تحت.", "four rooms"),
    ("c3", "P", "الناحية اليمين بتبعت الدم للرئة… عشان ياخد أكسجين.", "lungs"),
    ("c3", "P", "والناحية الشمال بتبعته لباقي الجسم.", "body"),
    ("c3", "P", "وعشان كده عضلة الناحية الشمال أتخن… عشان بتزق لمسافة أبعد.", "thick left wall"),
    ("c3", "E", "يعني الشمال هو اللي شايل الشغل التقيل!", ""),
    ("c3", "P", "وبين الأوض دي فيه أبواب… اسمها صمامات.", "valves"),
    ("c3", "P", "الباب بيفتح ناحية واحدة بس… عشان الدم ميرجعش.", "one-way door"),
    ("c3", "E", "زي باب المترو… يفتح ويقفل لوحده!", "metro door"),
    ("c3", "P", "بالظبط… وفيه أربع أبواب.", "number 4 valves"),
    ("c3", "P", "والصوت اللي بتسمعيه… هو صوت الأبواب دي وهي بتقفل!", "sound waves"),
    ("c3", "P", "التكة الأولى… أبواب تحت بتقفل.", ""),
    ("c3", "P", "والتانية… أبواب فوق بتقفل.", ""),
    ("c3", "E", "يعني اللي بسمعه ده… رزع أبواب؟!", "door slam"),
    ("c3", "P", "رزع أبواب… مِيَّة ألف مرة في اليوم.", ""),
    ("c3", "P", "والدكتور بيسمعه بالسماعة… ومن الصوت يعرف حاجات كتير.", "stethoscope"),
    ("c3", "E", "طب مين اللي بيقول للأبواب دي تفتح وتقفل؟", ""),
    # ---------------- 4 ----------------
    ("c4", "P", "هنا بقى أغرب حاجة في القلب.", ""),
    ("c4", "P", "القلب مش مستني أوامر من المخ عشان يدق.", "brain crossed out"),
    ("c4", "E", "إزاي؟! أمال مين بيشغله؟", ""),
    ("c4", "P", "فيه حتة صغيرة في القلب نَفْسُه… بتطلع شرارة كهربا.", "spark"),
    ("c4", "P", "الشرارة دي بتطلع لوحدها… حوالي سبعين مرة في الدقيقة.", "number 70"),
    ("c4", "P", "وتجري في عضلة القلب كلها… فتنقبض مع بعض.", "electric wave"),
    ("c4", "E", "يعني جوايا كهربا؟!", "lightning bolt"),
    ("c4", "P", "كهربا صغيرة أوي… بس الدكتور يقدر يقيسها.", ""),
    ("c4", "P", "وده رسم القلب… الخط اللي بيطلع ويتنزل ده.", "ECG line"),
    ("c4", "E", "اللي بيبقى في المسلسلات… تيييت!", "TV"),
    ("c4", "P", "هو ده… وكل طلعة فيه دقة.", ""),
    ("c4", "P", "والمخ بيقدر يسرّع القلب أو يهديه… بس مبيشغلوش.", ""),
    ("c4", "P", "وفي عمليات زرع القلب… القلب الجديد بيدق في الجسم الجديد من غير أعصابه القديمة.", "heart transplant"),
    ("c4", "E", "يعني القلب ماشي بالبطارية بتاعته!", "battery"),
    ("c4", "P", "وعشان كده… القلب بيفضل يدق حتى وإنتي نايمة.", "sleeping"),
    ("c4", "E", "طب وليه مبيتعبش؟ أنا رجلي بتتعب بعد ساعة مشي!", ""),
    # ---------------- 5 ----------------
    ("c5", "P", "عضلة القلب مش زي عضلة رجلك.", "two muscles"),
    ("c5", "P", "أول سر… إنه بيرتاح بين كل دقة والتانية.", ""),
    ("c5", "P", "وهو مرتاح… أكتر من نص الوقت بيبقى فاضي.", "pie half"),
    ("c5", "E", "يعني بياخد بريك صغير كل دقة؟", "coffee break"),
    ("c5", "P", "بالظبط… بريك أقل من لحظة.", ""),
    ("c5", "P", "تاني سر… الطاقة.", "battery"),
    ("c5", "P", "جوه كل خلية في القلب… فيه مصانع صغيرة بتطلع طاقة.", "factories"),
    ("c5", "P", "والمصانع دي واخدة حوالي تلت الخلية!", "pie one third"),
    ("c5", "E", "تلت الخلية مصانع؟! ده القلب ماشي بمحطة كهربا!", "power station"),
    ("c5", "P", "وتالت سر… أكله عمره ما بيتأخر.", ""),
    ("c5", "P", "القلب ليه عروق مخصوص… بتأكله هو الأول.", "coronary arteries"),
    ("c5", "P", "والعروق دي لو اتسدت… دي تبقى الأزمة القلبية.", "warning sign"),
    ("c5", "E", "وعشان كده لازم نحافظ عليه!", ""),
    ("c5", "P", "بالظبط… الحركة والأكل الكويس والنوم كفاية.", "walking"),
    ("c5", "E", "طب الكلام ده كله عرفناه إمتى؟", ""),
    ("c5", "P", "من زمان أوي… وأول ناس حسوه… كانوا مصريين.", "ancient Egypt"),
    # ---------------- 6 ----------------
    ("c6", "P", "من حوالي تلات آلاف وخمسمية سنة… اتكتبت بردية اسمها بردية إيبرس.", "papyrus"),
    ("c6", "P", "دي من أقدم كتب الطب في الدنيا.", ""),
    ("c6", "P", "وفيها إن القلب بيتكلم في كل حتة في الجسم… عن طريق العروق.", "vessels"),
    ("c6", "E", "القلب بيتكلم؟!", ""),
    ("c6", "P", "يعني لو حطيتي صباعك على أي عرق… تحسي القلب بيدق.", "pulse at the wrist"),
    ("c6", "P", "والطبيب المصري كان بيحط إيده كده… ويسمع القلب.", ""),
    ("c6", "E", "يعني هما أول ناس قاسوا النبض؟", ""),
    ("c6", "P", "من أوائل الناس اللي كتبوا عنه… أيوة.", ""),
    ("c6", "P", "وعند المصريين القدام… القلب كان أهم حاجة في الإنسان.", "heart amulet"),
    ("c6", "P", "كانوا فاكرين إن فيه العقل والمشاعر والذكريات.", ""),
    ("c6", "P", "وكانوا بيحطوا على صدر المومياء… جعران القلب.", "heart scarab"),
    ("c6", "E", "جعران؟ الخنفسة دي؟", "scarab beetle"),
    ("c6", "P", "خنفسة من حجر… مكتوب عليها دعا للقلب.", "inscribed scarab"),
    ("c6", "P", "وفي كتاب الموتى… القلب بيتوزن في ميزان قصاد ريشة.", "scales and feather"),
    ("c6", "P", "لو القلب طلع مش أتقل من الريشة… صاحبه ينجح.", ""),
    ("c6", "E", "قد الريشة؟! يعني لازم يبقى قلبك خفيف ونضيف!", ""),
    ("c6", "P", "بالظبط… زي ما بنقول لحد النهارده على الطيب: قلبه أبيض.", ""),
    # ---------------- 7 ----------------
    ("c7", "P", "بس فضل سؤال كبير آلاف السنين… الدم ده بيروح فين؟", ""),
    ("c7", "P", "ناس كتير كانت فاكرة إن الجسم بيعمل دم جديد كل يوم… ويستهلكه.", ""),
    ("c7", "E", "يعني بيخلص زي البنزين؟", "fuel gauge"),
    ("c7", "P", "كده كانوا فاكرين… لحد ما جه دكتور إنجليزي اسمه هارفي.", "William Harvey"),
    ("c7", "P", "سنة ألف ستمية تمانية وعشرين… عمل حسبة بسيطة.", "number 1628"),
    ("c7", "P", "حسب القلب بيزق قد إيه دم في الساعة.", ""),
    ("c7", "P", "طلع أكتر من وزن الإنسان نَفْسُه!", "scale"),
    ("c7", "E", "مستحيل الجسم يعمل الكمية دي كل ساعة!", ""),
    ("c7", "P", "بالظبط… يبقى نَفْس الدم ده بيلف ويرجع.", "circle arrow"),
    ("c7", "P", "من القلب للجسم… ومن الجسم للقلب… وهكذا.", "circulation loop"),
    ("c7", "E", "زي الأتوبيس الدايري!", "bus"),
    ("c7", "P", "وقبل هارفي بأكتر من تلتمية سنة… طبيب عربي اسمه ابن النفيس.", "manuscript"),
    ("c7", "P", "اشتغل في القاهرة… ووصف إن الدم بيروح الرئة ويرجع.", ""),
    ("c7", "E", "ابن النفيس! كان سابق عصره!", ""),
    ("c7", "P", "وكتابه ده فضل مش معروف في أوروبا مئات السنين.", ""),
    ("c7", "P", "لحد ما لقوه في مكتبة في برلين… سنة ألف تسعمية أربعة وعشرين.", "number 1924"),
    ("c7", "E", "يعني الحق رجع لصاحبه!", ""),
    ("c7", "P", "والدورة كلها بتاخد حوالي دقيقة واحدة بس.", "number 1 minute"),
    ("c7", "E", "يعني الدم اللي في صباعي دلوقتي… هيبقى في قلبي كمان دقيقة؟", ""),
    ("c7", "P", "تقريبًا… وهيرجع تاني بعدها.", ""),
    # ---------------- end ----------------
    ("end", "P", "حطي إيدك على صدرك تاني.", "hand on chest"),
    ("end", "E", "لسه بيدق!", ""),
    ("end", "P", "ومن أول الفيلم لحد دلوقتي… دق أكتر من خمسمية مرة.", "number 500+"),
    ("end", "E", "خمسمية مرة… وأنا ولا قلتله شكرًا!", ""),
    ("end", "P", "قوليها دلوقتي… هو سامعك من جوه.", ""),
    ("end", "E", "شكرًا يا قلبي!", ""),
]

# ---------------------------------------------------------------- pictures (Met Open Access CC0 + NASA public domain)
SCARAB = "MET:548251"        # inscribed heart scarab
SCARAB2 = "MET:552611"       # heart scarab, beetle side
AMULET = "MET:545417"        # blue heart amulet
WEIGH = "MET:548344"         # Book of the Dead of Nauny: the heart weighed against the feather
PAPYRUS = "MET:550820"       # an Egyptian papyrus roll (Book of the Dead of Nesiamun)
EARTH = "NASA:GSFC_20171208_Archive_e001788"   # Blue Marble 2012, eastern hemisphere
MANU = "MET:451400"          # Arabic manuscript page, 13th century ("Preparing medicine from honey")
CAIRO = "MET:261838"         # medieval Cairo, Mosque of al-Nasir Muhammad (next to the Qalawun hospital), 1850s photo

TITLE_PHOTO = AMULET
MUSIC = ["Investigations"]

VIS = {
    ("cold", 0): dict(kind="duo", mood_P="smug", props=[("270b", "إيدك", 960, 250, 200)]),
    ("cold", 1): dict(kind="duo", mood_E="shock", props=[("1f493", "بتخبط", 960, 250, 210)]),
    ("cold", 2): dict(kind="duo", mood_E="happy", props=[("1fac0", "قلبك", 960, 250, 210)]),
    ("cold", 3): dict(kind="photo", photo=AMULET, move="in"),
    ("cold", 5): dict(kind="number", text="١٠٠٬٠٠٠ دقة / يوم", on="ألف", photo=AMULET),
    ("cold", 6): dict(kind="duo", mood_E="dizzy", props=[("1f4aa", "تمارين", 960, 250, 200)]),
    ("cold", 7): dict(kind="photo", photo=SCARAB2, move="in"),
    ("c1", 0): dict(kind="duo", mood_P="smug", props=[("270a", "قبضة", 960, 250, 210)]),
    ("c1", 1): dict(kind="number", text="≈ ٣٠٠ جرام", on="تلتمية"),
    ("c1", 3): dict(kind="number", text="٧٠ دقة / دقيقة", on="سبعين"),
    ("c1", 5): dict(kind="duo", mood_E="panic", props=[("1f4f1", "الموبايل", 960, 250, 200)]),
    ("c1", 6): dict(kind="duo", mood_P="happy", props=[("1f476", "البيبي", 960, 250, 210)]),
    ("c1", 8): dict(kind="number", text="١٠٠٬٠٠٠ دقة / يوم", on="ألف"),
    ("c1", 9): dict(kind="number", text="٣٧ مليون دقة / سنة", on="مليون"),
    ("c1", 11): dict(kind="number", text="+٢٫٥ مليار دقة", on="مليارين"),
    ("c1", 12): dict(kind="duo", mood_E="shock", props=[("1f3d6", "إجازة", 960, 250, 200)]),
    ("c1", 13): dict(kind="duo", set="bedroom", mood_E="happy", props=[("1f634", "نايمة", 960, 250, 200)]),
    ("c1", 14): dict(kind="duo", mood_E="shock", props=[("1f3c3", "تجري", 960, 250, 200)]),
    ("c1", 17): dict(kind="duo", mood_P="smug", props=[("1fa78", "الدم", 960, 250, 200)]),
    ("c2", 0): dict(kind="duo", mood_P="smug", props=[("1fac0", "طرمبة", 960, 250, 210)]),
    ("c2", 2): dict(kind="number", text="٥ لتر / دقيقة", on="خمسة"),
    ("c2", 3): dict(kind="duo", mood_E="shock", props=[("1f4a7", "جركن", 960, 250, 200)]),
    ("c2", 4): dict(kind="number", text="≈ ٧٠٠٠ لتر / يوم", on="آلاف"),
    ("c2", 5): dict(kind="duo", mood_E="shock", props=[("1f3ca", "سباحة", 960, 250, 210)]),
    ("c2", 8): dict(kind="number", text="≈ ٨٠ حمام سباحة أولمبي", on="تمانين"),
    ("c2", 9): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f3c5", "أولمبي", 960, 250, 210)]),
    ("c2", 12): dict(kind="duo", mood_P="smug", props=[("1fac1", "أكسجين", 960, 250, 200)]),
    ("c2", 15): dict(kind="photo", photo=EARTH, move="in"),
    ("c2", 16): dict(kind="duo", mood_E="shock", props=[("1f30d", "الأرض", 960, 250, 210)]),
    ("c2", 17): dict(kind="duo", mood_P="smug", props=[("1f52c", "رفيعة", 960, 250, 200)]),
    ("c3", 1): dict(kind="number", text="٤ أوض", on="أربع"),
    ("c3", 2): dict(kind="duo", mood_E="shock", props=[("1f3e0", "شقة", 960, 250, 210)]),
    ("c3", 4): dict(kind="duo", mood_P="smug", props=[("1fac1", "للرئة", 960, 250, 210)]),
    ("c3", 6): dict(kind="duo", mood_P="smug", props=[("1f4aa", "أتخن", 960, 250, 200)]),
    ("c3", 8): dict(kind="duo", mood_P="smug", props=[("1f6aa", "أبواب", 960, 250, 210)]),
    ("c3", 10): dict(kind="duo", mood_E="happy", props=[("1f687", "المترو", 960, 250, 210)]),
    ("c3", 11): dict(kind="number", text="٤ صمامات", on="أربع"),
    ("c3", 12): dict(kind="duo", mood_P="smug", props=[("1f50a", "الصوت", 960, 250, 200)]),
    ("c3", 15): dict(kind="duo", mood_E="shock", props=[("1f6aa", "أبواب", 960, 250, 210)]),
    ("c3", 17): dict(kind="duo", mood_P="smug", props=[("1fa7a", "بالسماعة", 960, 250, 210)]),
    ("c4", 1): dict(kind="duo", mood_P="smug", props=[("1f9e0", "المخ", 960, 250, 210)]),
    ("c4", 3): dict(kind="duo", mood_E="shock", props=[("26a1", "كهربا", 960, 250, 210)]),
    ("c4", 4): dict(kind="number", text="٧٠ شرارة / دقيقة", on="سبعين"),
    ("c4", 6): dict(kind="duo", mood_E="shock", arms_E="up", props=[("26a1", "كهربا", 960, 250, 230)]),
    ("c4", 8): dict(kind="duo", mood_P="smug", props=[("1f4c8", "رسم", 960, 250, 210)]),
    ("c4", 9): dict(kind="duo", mood_E="smug", props=[("1f4fa", "المسلسلات", 960, 250, 210)]),
    ("c4", 12): dict(kind="duo", mood_P="smug", props=[("1fac0", "الجديد", 960, 250, 210)]),
    ("c4", 13): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f50b", "بالبطارية", 960, 250, 210)]),
    ("c4", 14): dict(kind="duo", set="bedroom", mood_E="happy", props=[("1f634", "نايمة", 960, 250, 200)]),
    ("c5", 3): dict(kind="duo", mood_E="happy", props=[("2615", "بريك", 960, 250, 200)]),
    ("c5", 5): dict(kind="duo", mood_P="smug", props=[("1f50b", "الطاقة", 960, 250, 210)]),
    ("c5", 6): dict(kind="duo", mood_P="smug", props=[("1f3ed", "مصانع", 960, 250, 210)]),
    ("c5", 7): dict(kind="number", text="≈ ١/٣ الخلية", on="تلت"),
    ("c5", 8): dict(kind="duo", mood_E="shock", props=[("26a1", "كهربا", 960, 250, 210)]),
    ("c5", 11): dict(kind="duo", mood_P="smug", props=[("26a0", "اتسدت", 960, 250, 200)]),
    ("c5", 13): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f6b6", "الحركة", 860, 250, 170), ("1f34e", "الأكل", 960, 250, 170), ("1f634", "النوم", 1060, 250, 170)]),
    ("c5", 15): dict(kind="photo", photo=WEIGH, move="right", focus=(0.6, 0.5)),
    ("c6", 0): dict(kind="photo", photo=PAPYRUS, move="right"),
    ("c6", 1): dict(kind="number", text="≈ ٣٥٠٠ سنة", on="أقدم", photo=PAPYRUS),
    ("c6", 3): dict(kind="duo", mood_E="shock", props=[("1f5e3", "بيتكلم", 960, 250, 200)]),
    ("c6", 4): dict(kind="duo", mood_P="smug", props=[("1f446", "صباعك", 960, 250, 200)]),
    ("c6", 8): dict(kind="photo", photo=AMULET, move="in"),
    ("c6", 10): dict(kind="photo", photo=SCARAB2, move="in"),
    ("c6", 11): dict(kind="duo", mood_E="disgust", props=[("1fab2", "الخنفسة", 960, 250, 210)]),
    ("c6", 12): dict(kind="photo", photo=SCARAB, move="in"),
    ("c6", 13): dict(kind="photo", photo=WEIGH, move="in", focus=(0.55, 0.6)),
    ("c6", 14): dict(kind="duo", mood_P="smug", props=[("1fab6", "الريشة", 960, 250, 210)]),
    ("c6", 15): dict(kind="duo", mood_E="shock", props=[("1fab6", "الريشة", 960, 250, 210)]),
    ("c6", 16): dict(kind="duo", mood_E="happy", props=[("1f90d", "أبيض", 960, 250, 210)]),
    ("c7", 2): dict(kind="duo", mood_E="shock", props=[("26fd", "البنزين", 960, 250, 210)]),
    ("c7", 3): dict(kind="duo", mood_P="smug", props=[("1f468_200d_2695_fe0f", "دكتور", 960, 250, 210)]),
    ("c7", 4): dict(kind="number", text="١٦٢٨", on="ألف"),
    ("c7", 6): dict(kind="duo", mood_P="smug", props=[("2696", "وزن", 960, 250, 210)]),
    ("c7", 8): dict(kind="duo", mood_P="smug", props=[("1f504", "بيلف", 960, 250, 210)]),
    ("c7", 10): dict(kind="duo", mood_E="happy", props=[("1f68c", "الأتوبيس", 960, 250, 210)]),
    ("c7", 11): dict(kind="photo", photo=MANU, move="in"),
    ("c7", 12): dict(kind="photo", photo=CAIRO, move="right"),
    ("c7", 13): dict(kind="duo", mood_E="happy", arms_E="cheer"),
    ("c7", 15): dict(kind="number", text="١٩٢٤", on="ألف", photo=MANU),
    ("c7", 17): dict(kind="number", text="≈ دقيقة واحدة", on="دقيقة"),
    ("end", 0): dict(kind="duo", mood_P="smug", props=[("270b", "إيدك", 960, 250, 200)]),
    ("end", 1): dict(kind="duo", mood_E="happy", props=[("1f493", "بيدق", 960, 250, 210)]),
    ("end", 2): dict(kind="number", text="+٥٠٠ دقة", on="خمسمية"),
    ("end", 5): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("2764", "قلبي", 960, 250, 220)]),
}

PHOTO_POOL = [AMULET, SCARAB, SCARAB2, WEIGH, PAPYRUS, EARTH, MANU, CAIRO]
