# -*- coding: utf-8 -*-
"""FS-F06 — Fi Sabil long-form film 6: «إزاي راجل قاس الأرض كلها… بضل عصاية؟» (Fri Feb 19 2027, 18:00Z).

Same format as FS-F01.

Facts (checked; rounded on screen; honest caveats kept in the script):
- Eratosthenes of Cyrene (about 276-194 BC) was chief librarian of the Library of Alexandria (from about 245 BC);
  the measurement is dated about 240 BC. His own book is lost; the method comes to us through Cleomedes
  ("On the Circular Motions of the Celestial Bodies", 1st c. AD).
- At Syene (Aswan), at noon on the summer solstice, the sun stood (almost) straight overhead: no shadow, and
  (story via Cleomedes / Strabo / Pliny) its light reached the bottom of a deep well.
- At the same time in Alexandria a vertical gnomon cast a shadow showing the sun 1/50 of a full circle from overhead
  (7.2 degrees; he used a bowl sundial, the scaphe).
- He took the distance Alexandria - Syene as 5,000 stadia, so the circumference = 50 x 5,000 = 250,000 stadia
  (later given as 252,000). The stadion he used is debated (about 157-185 m), which gives about 39,000-46,000 km;
  the real circumference is about 40,000 km.
- Caveats: Aswan (24.1 N) lies a little north of the Tropic of Cancer (23.4 N), and the two cities are not exactly on
  one meridian (about 3 degrees of longitude apart). The method is right even though the inputs were rounded.
- Greeks already knew the Earth was round (Aristotle: the curved shadow on the Moon in a lunar eclipse; ships hull
  first over the horizon).
- Alexandria ~ 31.2 N; the true N-S distance Alexandria - Aswan is about 840 km.
"""

TITLE = "إزاي راجل قاس الأرض كلها… بضل عصاية؟"
SLOT = "2027-02-19T18:00:00Z"
NEXT = "الجمعة الجاية: ليه الصحرا بتولع الصبح… وتسقع بالليل؟"
COMMENT = "لو معاك عصاية وشمس بس… كنت هتعرف تقيس إيه؟ 👇"
NUDGE = "تابعنا… فيلم جديد كل جمعة"

CHAPTERS = [
    ("cold", ""),
    ("c1", "مكتبة الدنيا كلها"),
    ("c2", "البير اللي في أسوان"),
    ("c3", "الضل اللي في إسكندرية"),
    ("c4", "سبع درجات"),
    ("c5", "خمس تلاف استاد"),
    ("c6", "قرّب قد إيه؟"),
    ("c7", "الأرض كورة… وده مقاسها"),
    ("end", ""),
]

SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "P", "من غير قمر صناعي… ومن غير طيارة… ومن غير خريطة.", "Earth from space"),
    ("cold", "P", "راجل واحد عرف مقاس الكورة الأرضية كلها.", "globe"),
    ("cold", "E", "بإيه؟! بشريط قياس طويل أوي؟", "measuring tape"),
    ("cold", "P", "بعصاية… وضل… وشوية حساب.", "stick and shadow"),
    ("cold", "E", "بعصاية؟! إنت بتهزر!", "Mariam laughing"),
    ("cold", "P", "ولا بهزر… وده حصل في مصر… من أكتر من ألفين ومِيَّة سنة.", "number 2,200 years"),
    ("cold", "P", "والرقم اللي طلع معاه… كان قريب أوي من الحقيقة.", ""),
    ("cold", "E", "طب احكيلي من الأول… مين الراجل ده؟", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "اسمه إراتوستينس… عالم يوناني.", "name card"),
    ("c1", "P", "وكان عايش في إسكندرية… وشغال في أشهر مكتبة في التاريخ.", "Alexandria"),
    ("c1", "P", "مكتبة الإسكندرية القديمة.", "library"),
    ("c1", "E", "شغال في مكتبة؟ يعني بيرتب الكتب؟", "Mariam with books"),
    ("c1", "P", "كان مدير المكتبة كلها!", ""),
    ("c1", "P", "والمكتبة دي كان فيها عشرات الآلاف من الكتب… ملفوفة بردي.", "scrolls"),
    ("c1", "E", "بردي؟ يعني من غير ورق؟", ""),
    ("c1", "P", "أيوة… كتب ملفوفة زي البطاطين.", "rolled scrolls"),
    ("c1", "P", "وكانوا بيقولوا إن أي مركب تيجي الميناء… يتاخد منها الكتب.", "ship"),
    ("c1", "P", "وينسخوها… ويرجعوا لصاحبها نسخة.", ""),
    ("c1", "E", "يعني بيصوروا الكتب بالإيد!", "copying by hand"),
    ("c1", "P", "وكان فيها كتب في الطب والحساب والفلك… من كل حتة في الدنيا.", ""),
    ("c1", "E", "يعني جوجل بتاع زمان!", ""),
    ("c1", "P", "وإراتوستينس ده كان بيفهم في كل حاجة… حساب وجغرافيا وِشِعْر.", ""),
    ("c1", "P", "وهو أول واحد استعمل كلمة جغرافيا.", "word Geography"),
    ("c1", "E", "يا سلام… يعني هو اللي عملنا المادة دي!", "school book"),
    ("c1", "P", "وفي يوم… وصلته معلومة غريبة من أسوان.", "map Alexandria - Aswan"),
    ("c1", "E", "إيه هي؟", ""),
    # ---------------- 2 ----------------
    ("c2", "P", "في أسوان… في يوم واحد في السنة… الساعة اتناشر الضهر…", "Aswan"),
    ("c2", "P", "الشمس بتبقى فوق الراس على طول.", "sun overhead"),
    ("c2", "E", "فوق الراس؟ يعني إيه؟", ""),
    ("c2", "P", "يعني لو وقفتي في الشمس… ضلك يختفي تقريبًا.", "no shadow"),
    ("c2", "E", "ضلي يختفي؟! ده أنا بَحِبّ ضلي!", "Mariam with shadow"),
    ("c2", "P", "والحكاية بتقول إن فيه بير عميق هناك…", "deep well"),
    ("c2", "P", "وفي اليوم ده بالذات… نور الشمس بيوصل لحد مَيَّة البير في القاع.", "light at the bottom of the well"),
    ("c2", "P", "يعني الشمس داخلة في البير على طول… مفيش ولا حيطة عاملة ضل.", ""),
    ("c2", "E", "طب واليوم ده إمتى؟", ""),
    ("c2", "P", "أطول يوم في السنة… حوالي واحد وعشرين يونيو.", "number June 21"),
    ("c2", "P", "وأسوان دي قريبة أوي من خط اسمه مدار السرطان.", "Tropic of Cancer"),
    ("c2", "P", "الخط ده آخر مكان في الشمال… الشمس ممكن تبقى فوق راسه بالظبط.", ""),
    ("c2", "E", "يعني أسوان على حدود الشمس!", ""),
    ("c2", "E", "طب وإيه الغريب في كده؟", ""),
    ("c2", "P", "الغريب… إن في نَفْس اليوم وِنَفْس الساعة… في إسكندرية…", "Alexandria"),
    ("c2", "P", "العواميد كان ليها ضل!", "column with shadow"),
    ("c2", "E", "ضل في إسكندرية ومفيش ضل في أسوان؟ في نَفْس الوقت؟", ""),
    ("c2", "P", "بالظبط… وإراتوستينس قعد يفكر: ليه؟", "Eratosthenes thinking"),
    # ---------------- 3 ----------------
    ("c3", "P", "لو الأرض مفرودة زي الترابيزة…", "flat table"),
    ("c3", "P", "الشمس هتنور على كل حتة بِنَفْس الميل.", "parallel rays on flat"),
    ("c3", "P", "والضل يبقى زي بعضه في كل مكان.", ""),
    ("c3", "E", "يعني لو أسوان مفيهاش ضل… إسكندرية كمان مفيهاش.", ""),
    ("c3", "P", "صح… بس ده محصلش.", ""),
    ("c3", "P", "يبقى الأرض مش مفرودة… الأرض مدورة!", "curved Earth"),
    ("c3", "E", "ما إحنا عارفين إنها مدورة!", ""),
    ("c3", "P", "اليونانيين كانوا عارفين ده… من ضل الأرض على القمر في الخسوف.", "lunar eclipse"),
    ("c3", "P", "الضل كان دايمًا مدور… من أي ناحية.", "round shadow"),
    ("c3", "P", "بس محدش كان يعرف الأرض كبيرة قد إيه.", "globe question mark"),
    ("c3", "P", "وكمان المراكب… لما تبعد في البحر… جسمها يختفي الأول وبعدين الشراع.", "ship over the horizon"),
    ("c3", "E", "عشان سطح البحر نَفْسُه مدور!", ""),
    ("c3", "P", "وإراتوستينس قال: الضل ده هيقولي المقاس.", ""),
    ("c3", "E", "إزاي الضل يقول المقاس؟", ""),
    ("c3", "P", "حط عصاية واقفة في إسكندرية… في نَفْس اليوم والساعة.", "stick in Alexandria"),
    ("c3", "P", "وقاس الضل بتاعها.", "measuring the shadow"),
    ("c3", "P", "ومن طول العصاية وطول الضل… عرف ميل الشمس.", "angle"),
    # ---------------- 4 ----------------
    ("c4", "P", "طلع ميل الشمس في إسكندرية حوالي سبع درجات.", "number 7 degrees"),
    ("c4", "E", "سبع درجات؟ ده تقريبًا ولا حاجة!", ""),
    ("c4", "P", "صغيرة… بس هي دي المفتاح كله.", "key"),
    ("c4", "P", "تخيلي الشمس نورها جاي خطوط ماشية جنب بعض.", "parallel rays"),
    ("c4", "P", "خط بيخش البير في أسوان على طول.", ""),
    ("c4", "P", "وخط تاني بيقع على العصاية في إسكندرية… مايل.", ""),
    ("c4", "P", "والميل ده… هو نَفْسُه الزاوية بين المدينتين من قلب الأرض.", "angle at Earth's centre"),
    ("c4", "E", "قلب الأرض؟! هو نزل جوه الأرض؟", "Mariam digging"),
    ("c4", "P", "لا… هندسة بس… على ورقة.", "geometry on paper"),
    ("c4", "P", "والدايرة كلها تلتمية وستين درجة.", "number 360 degrees"),
    ("c4", "P", "وسبعة وخُمس… دي جزء من خمسين من الدايرة.", "1/50"),
    ("c4", "E", "واحد على خمسين! يعني الدايرة فيها خمسين حتة زيها.", "pizza 50 slices"),
    ("c4", "P", "بالظبط… زي تورتة متقطعة خمسين حتة.", ""),
    ("c4", "P", "وبالطريقة دي… مش محتاج يلف الأرض كلها… يكفي يقيس حتة صغيرة منها.", ""),
    ("c4", "E", "زي ما بندوق حتة من التورتة… ونعرف طعمها كلها!", "cake slice"),
    ("c4", "P", "يبقى لو عرفنا طول حتة واحدة…", ""),
    ("c4", "E", "نضربها في خمسين… ونعرف الأرض كلها!", "Mariam cheering"),
    # ---------------- 5 ----------------
    ("c5", "P", "يبقى السؤال: المسافة بين إسكندرية وأسوان قد إيه؟", "map"),
    ("c5", "E", "كان عنده جوجل ماب؟", "phone"),
    ("c5", "P", "طبعًا لا!", ""),
    ("c5", "P", "بس المصريين كانوا بيقيسوا الأرض من زمان… عشان الضرايب والزرع.", "surveyors"),
    ("c5", "P", "وكان فيه ناس شغلتها تعد الخطوات… من مكان لمكان.", "walking"),
    ("c5", "E", "يعد الخطوات؟! من إسكندرية لأسوان؟!", "footsteps"),
    ("c5", "P", "ده شغل حقيقي كان موجود.", ""),
    ("c5", "P", "واليونانيين كان عندهم ناس اسمهم عدادين الخطوات… بيتدربوا يخلوا الخطوة ثابتة.", "steps"),
    ("c5", "E", "يعني بيمشوا بالمسطرة!", ""),
    ("c5", "P", "وإراتوستينس أخد المسافة… خمس تلاف استاد.", "number 5,000 stadia"),
    ("c5", "E", "استاد؟ زي استاد الكورة؟", "football stadium"),
    ("c5", "P", "قريب منه… الاستاد كان وحدة طول عند اليونانيين.", ""),
    ("c5", "P", "وطول الملعب بتاعهم… كان استاد واحد.", "ancient stadium"),
    ("c5", "P", "يعني الاستاد حوالي مِيَّة وستين لمِيَّة وتمانين متر.", "number 160-185 m"),
    ("c5", "E", "يعني الاستاد بتاعهم أطول من ملعب الكورة بتاعنا!", ""),
    ("c5", "P", "أطول حتة… ملعب الكورة حوالي مِيَّة وخمسة متر.", "football pitch"),
    ("c5", "E", "تمام… هات الحسبة بقى!", ""),
    ("c5", "P", "خمس تلاف استاد… في خمسين.", "5,000 x 50"),
    ("c5", "P", "تطلع ميتين وخمسين ألف استاد… حوالين الأرض كلها.", "number 250,000"),
    # ---------------- 6 ----------------
    ("c6", "E", "طب وده كام كيلو بتوعنا؟", ""),
    ("c6", "P", "هنا المشكلة الحلوة… محدش متأكد طول الاستاد بتاعه كان قد إيه بالظبط.", ""),
    ("c6", "P", "على حسب الحسبة… الرقم بيطلع بين تسعة وتلاتين ألف وستة وأربعين ألف كيلو.", "number 39,000-46,000 km"),
    ("c6", "E", "والحقيقة كام؟", ""),
    ("c6", "P", "حوالي أربعين ألف كيلو.", "number 40,000 km"),
    ("c6", "P", "ولو الاستاد بتاعه كان القصير… يبقى غلط حوالي اتنين في المِيَّة بس.", "number 2%"),
    ("c6", "E", "اتنين في المِيَّة؟! ده أنا بغلط في حساب الفكة أكتر من كده!", "coins"),
    ("c6", "E", "يعني قرب أوي… بعصاية!", "Mariam shocked"),
    ("c6", "P", "وكمان كان فيه شوية غلطات صغيرة في المعلومات.", ""),
    ("c6", "P", "أسوان مش بالظبط تحت الشمس… هي فوق الخط ده بحتة صغيرة.", "Tropic of Cancer"),
    ("c6", "P", "والمدينتين مش على خط واحد بالظبط من الشمال للجنوب.", "map with two lines"),
    ("c6", "P", "والمسافة نَفْسَها كانت تقريب.", ""),
    ("c6", "E", "ومع كده الرقم طلع قريب؟", ""),
    ("c6", "P", "عشان الطريقة نَفْسَها صح… والغلطات الصغيرة لمت بعضها.", ""),
    ("c6", "P", "وده أهم درس في العِلْم… الطريقة الصح أهم من الأدوات.", "lesson"),
    ("c6", "E", "يعني مش لازم يبقى معاك معمل كبير؟", ""),
    ("c6", "P", "ساعات عصاية وعقل… يكفوا.", "stick and brain"),
    # ---------------- 7 ----------------
    ("c7", "P", "وبعده بحوالي ألفين سنة… الناس لفت حوالين الأرض في مراكب.", "old ship"),
    ("c7", "P", "ولما اتصورت الأرض من الفضا… طلعت كورة فعلًا.", "Earth from space"),
    ("c7", "E", "يعني إراتوستينس كان صح من الأول!", ""),
    ("c7", "P", "كان صح… وكمان عمل حاجات تانية.", ""),
    ("c7", "P", "رسم خريطة للدنيا اللي كانوا يعرفوها… فيها خطوط طول وعرض.", "old world map"),
    ("c7", "P", "وحسب ميل الأرض… وطلع قريب برضه.", "tilted Earth"),
    ("c7", "P", "وعمل طريقة يطلع بيها الأرقام الأولية… لسه بتتدرس لحد النهارده.", "prime numbers"),
    ("c7", "P", "اسمها غربال إراتوستينس.", "sieve"),
    ("c7", "E", "غربال؟! زي غربال الدقيق؟", ""),
    ("c7", "P", "بالظبط… بتغربل الأرقام… وتسيب اللي مبيتقسمش.", ""),
    ("c7", "E", "وده كله من إسكندرية؟", ""),
    ("c7", "P", "من إسكندرية… ومن مصر.", "Alexandria today"),
    ("c7", "P", "واللي بيقيسوا الأرض النهارده بالأقمار الصناعية…", "satellite"),
    ("c7", "P", "بيستعملوا نَفْس الفكرة: زوايا ومسافات.", ""),
    ("c7", "E", "طب أنا ينفع أعملها؟", ""),
    ("c7", "P", "طبعًا… محتاجة صاحبة في مدينة تانية بعيدة شمال أو جنوب.", "two friends"),
    ("c7", "P", "كل واحدة تحط عصاية وتقيس الضل… في نَفْس الساعة.", "two sticks"),
    ("c7", "P", "والفرق بين الضلين… يديكي مقاس الأرض.", ""),
    ("c7", "E", "هكلم صاحبتي اللي في أسوان حالًا!", "phone call"),
    # ---------------- end ----------------
    ("end", "P", "عصاية… وضل… وشوية حساب.", "stick and shadow"),
    ("end", "E", "وطلع مقاس الكورة الأرضية كلها!", "globe"),
    ("end", "P", "من أكتر من ألفين ومِيَّة سنة… من إسكندرية.", ""),
    ("end", "E", "من النهارده… مش هبص لضلي زي الأول!", "Mariam with shadow"),
]

# ---------------------------------------------------------------- pictures (Met Open Access CC0 + NASA public domain)
EARTH = "NASA:GSFC_20171208_Archive_e001788"   # Blue Marble 2012, Africa side
LIMB = "NASA:STS052-23-022"                    # the Earth's curved edge at sunrise, from the shuttle
ALEX = "NASA:iss007e10960"                     # Alexandria from the ISS
ALEX_NIGHT = "NASA:GSFC_20171208_Archive_e001998"  # Cairo and Alexandria at night from the ISS
NILE = "NASA:as09-20-3177"                     # the Nile valley from Apollo 9 (Alexandria to the south)
ASWAN = "MET:261884"                           # Aswan (Syene), the granite quarries, 1850s photograph
OBELISK = "MET:285424"                         # the obelisk standing in Alexandria (19th-c. photograph), with its shadow
ECLIPSE = "NASA:201012210001HQ"                # lunar eclipse: the Earth's round shadow on the Moon
PAPYRUS = "MET:550820"                         # a papyrus roll (Book of the Dead of Nesiamun)
BOAT = "MET:544260"                            # Egyptian model boat
SUNRISE = "NASA:s43-22-011"                    # sunrise over the Earth's edge

TITLE_PHOTO = OBELISK
MUSIC = ["Investigations"]

VIS = {
    ("cold", 0): dict(kind="photo", photo=EARTH, move="in"),
    ("cold", 1): dict(kind="photo", photo=LIMB, move="left"),
    ("cold", 2): dict(kind="duo", mood_E="shock", props=[("1f4cf", "قياس", 960, 250, 210)]),
    ("cold", 3): dict(kind="photo", photo=OBELISK, move="in", focus=(0.45, 0.6)),
    ("cold", 4): dict(kind="duo", mood_E="happy", props=[("1f602", "بتهزر", 960, 250, 200)]),
    ("cold", 5): dict(kind="number", text="+٢٢٠٠ سنة", on="ألفين", photo=NILE),
    ("cold", 6): dict(kind="photo", photo=EARTH, move="out"),
    ("cold", 7): dict(kind="duo", mood_E="happy", arms_E="cheer"),
    ("c1", 1): dict(kind="photo", photo=ALEX, move="in"),
    ("c1", 2): dict(kind="photo", photo=PAPYRUS, move="right"),
    ("c1", 3): dict(kind="duo", mood_E="smug", props=[("1f4da", "الكتب", 960, 250, 210)]),
    ("c1", 4): dict(kind="duo", mood_P="smug", props=[("1f451", "مدير", 960, 250, 200)]),
    ("c1", 5): dict(kind="number", text="عشرات الآلاف", on="عشرات", photo=PAPYRUS),
    ("c1", 7): dict(kind="duo", mood_P="smug", props=[("1f4dc", "ملفوفة", 960, 250, 210)]),
    ("c1", 8): dict(kind="photo", photo=BOAT, move="right"),
    ("c1", 10): dict(kind="duo", mood_E="shock", props=[("270d", "بالإيد", 960, 250, 200)]),
    ("c1", 12): dict(kind="duo", mood_E="happy", props=[("1f50e", "جوجل", 960, 250, 200)]),
    ("c1", 14): dict(kind="duo", mood_P="smug", props=[("1f30d", "جغرافيا", 960, 250, 210)]),
    ("c1", 15): dict(kind="duo", mood_E="disgust", props=[("1f4d6", "المادة", 960, 250, 200)]),
    ("c1", 16): dict(kind="photo", photo=NILE, move="in", focus=(0.5, 0.7)),
    ("c2", 0): dict(kind="photo", photo=ASWAN, move="in"),
    ("c2", 1): dict(kind="duo", set="desert", mood_P="smug", props=[("2600", "الشمس", 960, 190, 230)]),
    ("c2", 3): dict(kind="duo", set="desert", mood_E="shock", props=[("2600", "الشمس", 960, 190, 200)]),
    ("c2", 4): dict(kind="duo", set="desert", mood_E="cry"),
    ("c2", 5): dict(kind="duo", set="desert", mood_P="smug", props=[("1f573", "بير", 960, 260, 200)]),
    ("c2", 6): dict(kind="duo", set="desert", mood_E="shock", props=[("2600", "الشمس", 960, 170, 170), ("1f4a7", "القاع", 960, 300, 150)]),
    ("c2", 9): dict(kind="number", text="≈ ٢١ يونيو", on="وعشرين", photo=ASWAN),
    ("c2", 10): dict(kind="photo", photo=EARTH, move="in", focus=(0.55, 0.35)),
    ("c2", 14): dict(kind="photo", photo=ALEX, move="out"),
    ("c2", 15): dict(kind="photo", photo=OBELISK, move="in", focus=(0.45, 0.7)),
    ("c2", 16): dict(kind="duo", mood_E="shock", props=[("2753", "الوقت", 960, 250, 200)]),
    ("c2", 17): dict(kind="duo", mood_P="happy", props=[("1f914", "يفكر", 960, 250, 200)]),
    ("c3", 0): dict(kind="duo", mood_P="smug", props=[("1f4c4", "مفرودة", 960, 250, 200)]),
    ("c3", 1): dict(kind="duo", mood_P="smug", props=[("2600", "الشمس", 960, 200, 200)]),
    ("c3", 5): dict(kind="photo", photo=LIMB, move="in"),
    ("c3", 7): dict(kind="photo", photo=ECLIPSE, move="in"),
    ("c3", 8): dict(kind="photo", photo=ECLIPSE, move="out"),
    ("c3", 9): dict(kind="duo", mood_E="shock", props=[("1f30d", "الأرض", 960, 250, 210)]),
    ("c3", 10): dict(kind="duo", mood_P="smug", props=[("26f5", "المراكب", 960, 250, 210)]),
    ("c3", 14): dict(kind="photo", photo=OBELISK, move="in", focus=(0.45, 0.5)),
    ("c3", 15): dict(kind="duo", set="desert", mood_P="smug", props=[("1f4cf", "وقاس", 960, 250, 200)]),
    ("c3", 16): dict(kind="duo", set="desert", mood_P="smug", props=[("1f4d0", "ميل", 960, 250, 210)]),
    ("c4", 0): dict(kind="number", text="≈ ٧ درجات", on="سبع", photo=OBELISK),
    ("c4", 2): dict(kind="duo", mood_P="smug", props=[("1f511", "المفتاح", 960, 250, 210)]),
    ("c4", 3): dict(kind="photo", photo=SUNRISE, move="in"),
    ("c4", 7): dict(kind="duo", mood_E="shock", props=[("26cf", "جوه", 960, 250, 200)]),
    ("c4", 8): dict(kind="duo", mood_P="smug", props=[("1f4d0", "هندسة", 960, 250, 210)]),
    ("c4", 9): dict(kind="number", text="٣٦٠ درجة", on="تلتمية"),
    ("c4", 10): dict(kind="number", text="٧٫٢° = ١/٥٠", on="خمسين"),
    ("c4", 11): dict(kind="duo", mood_E="shock", props=[("1f355", "خمسين", 960, 250, 210)]),
    ("c4", 12): dict(kind="duo", mood_P="smug", props=[("1f382", "تورتة", 960, 250, 210)]),
    ("c4", 14): dict(kind="duo", mood_E="happy", props=[("1f370", "بندوق", 960, 250, 210)]),
    ("c4", 16): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f30d", "الأرض", 960, 250, 210)]),
    ("c5", 0): dict(kind="photo", photo=NILE, move="in"),
    ("c5", 1): dict(kind="duo", mood_E="smug", props=[("1f4f1", "ماب", 960, 250, 200)]),
    ("c5", 3): dict(kind="duo", mood_P="smug", props=[("1f33e", "الزرع", 960, 250, 200)]),
    ("c5", 5): dict(kind="duo", mood_E="shock", props=[("1f463", "الخطوات", 960, 250, 210)]),
    ("c5", 7): dict(kind="duo", mood_P="smug", props=[("1f6b6", "الخطوة", 960, 250, 210)]),
    ("c5", 9): dict(kind="number", text="٥٠٠٠ استاد", on="تلاف", photo=NILE),
    ("c5", 10): dict(kind="duo", mood_E="happy", props=[("1f3df", "استاد", 960, 250, 210)]),
    ("c5", 13): dict(kind="number", text="≈ ١٦٠–١٨٥ متر", on="وستين"),
    ("c5", 15): dict(kind="number", text="≈ ١٠٥ متر", on="وخمسة"),
    ("c5", 17): dict(kind="number", text="٥٠٠٠ × ٥٠", on="خمسين"),
    ("c5", 18): dict(kind="number", text="٢٥٠٬٠٠٠ استاد", on="ألف"),
    ("c6", 2): dict(kind="number", text="٣٩٬٠٠٠ – ٤٦٬٠٠٠ كيلو", on="تسعة"),
    ("c6", 4): dict(kind="number", text="≈ ٤٠٬٠٠٠ كيلو", on="أربعين", photo=EARTH),
    ("c6", 5): dict(kind="number", text="≈ ٢٪", on="اتنين"),
    ("c6", 6): dict(kind="duo", mood_E="cry", props=[("1fa99", "الفكة", 960, 250, 200)]),
    ("c6", 7): dict(kind="duo", mood_E="shock", arms_E="up"),
    ("c6", 10): dict(kind="photo", photo=NILE, move="right"),
    ("c6", 14): dict(kind="duo", mood_P="smug", props=[("1f4a1", "درس", 960, 250, 210)]),
    ("c6", 15): dict(kind="duo", mood_E="shock", props=[("1f9ea", "معمل", 960, 250, 200)]),
    ("c6", 16): dict(kind="duo", mood_P="smug", props=[("1f9e0", "وعقل", 960, 250, 210)]),
    ("c7", 0): dict(kind="duo", mood_P="smug", props=[("26f5", "مراكب", 960, 250, 210)]),
    ("c7", 1): dict(kind="photo", photo=EARTH, move="in"),
    ("c7", 2): dict(kind="duo", mood_E="happy", arms_E="cheer"),
    ("c7", 4): dict(kind="duo", mood_P="smug", props=[("1f5fa", "خريطة", 960, 250, 210)]),
    ("c7", 5): dict(kind="photo", photo=LIMB, move="right"),
    ("c7", 6): dict(kind="duo", mood_P="smug", props=[("1f522", "الأرقام", 960, 250, 210)]),
    ("c7", 8): dict(kind="duo", mood_E="shock", props=[("1f35e", "الدقيق", 960, 250, 200)]),
    ("c7", 11): dict(kind="photo", photo=ALEX_NIGHT, move="in"),
    ("c7", 12): dict(kind="duo", mood_P="smug", props=[("1f6f0", "الصناعية", 960, 250, 210)]),
    ("c7", 15): dict(kind="duo", mood_P="smug", props=[("1f46d", "صاحبة", 960, 250, 210)]),
    ("c7", 18): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f4de", "هكلم", 960, 250, 200)]),
    ("end", 0): dict(kind="photo", photo=OBELISK, move="in"),
    ("end", 1): dict(kind="photo", photo=EARTH, move="out"),
    ("end", 2): dict(kind="photo", photo=ALEX, move="in"),
    ("end", 3): dict(kind="duo", set="desert", mood_E="happy", arms_E="cheer"),
}

PHOTO_POOL = [EARTH, LIMB, ALEX, ALEX_NIGHT, NILE, ASWAN, OBELISK, ECLIPSE, PAPYRUS, BOAT, SUNRISE]
