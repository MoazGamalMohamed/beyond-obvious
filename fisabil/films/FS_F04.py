# -*- coding: utf-8 -*-
"""FS-F04 — Fi Sabil long-form film 4: «إزاي نهر واحد عمل مصر كلها؟» (Fri Feb 5 2027, 18:00Z, ~8 min, 16:9).

Same format and sound-first line as FS-F01: Mariam (E) asks one big question, Mohammed (P) answers in 7 rising
reveals; the cold open starts on the most astonishing fact, one big number per chapter, the ending loops back.

Facts (checked; rounded on screen):
- From space Egypt is a thin green strip (valley + delta) in desert; most Egyptians live on a few percent of the land.
- The Nile is about 6,650 km long; the White Nile comes from the Lake Victoria basin, the Blue Nile from Lake Tana in
  the Ethiopian highlands; they meet at Khartoum; the river flows north to the Mediterranean.
- The summer flood (rising in Egypt from about July, high until about September) came from monsoon rain on the
  Ethiopian highlands (Blue Nile + Atbara), which supply most of the water that reaches Egypt; it carried silt.
- Kemet ("the black land", the silt strip, also a name for Egypt) and Deshret ("the red land", the desert).
- Three seasons: Akhet (flood), Peret (growing), Shemu (harvest). Civil calendar: 12 months x 30 days + 5 extra
  (epagomenal) days = 365. The dawn return of Sirius (Sopdet) came near the start of the flood.
- Nilometers measured the flood, which set the year's taxes. The Roda Island nilometer in Cairo dates from 861 AD.
  "Wafaa El-Nil" = the flood festival.
- Aswan High Dam completed 1970; Lake Nasser (with Lake Nubia) is about 500 km long; the yearly flood ended, the
  silt now settles behind the dam, farmers use fertiliser; the dam makes electricity.
- Egypt today: more than 100 million people; the Nile supplies almost all of its fresh water.
- "Egypt is the gift of the river": Herodotus, Histories 2.5 (about 440 BC), who credits the idea to earlier writers.
"""

TITLE = "إزاي نهر واحد عمل مصر كلها؟"
SLOT = "2027-02-05T18:00:00Z"
NEXT = "قريب: قلبك بيدق مِيَّة ألف مرة في اليوم… إزاي؟"
COMMENT = "لو رجعت أيام الفيضان… كنت هتبقى فلاح ولا بتقيس النيل؟ 👇"
# Growth pattern (moaz Dec 9): no spoken subscribe line; on screen the NUDGE after the payoff, then NEXT;
# COMMENT is the pinned first comment (a question, never a link).
NUDGE = "تابعنا… الفيلم الجاي أغرب"

CHAPTERS = [
    ("cold", ""),
    ("c1", "نهر طوله ستة آلاف كيلو"),
    ("c2", "الغرق اللي جاي من الحبشة"),
    ("c3", "الأرض السودا والأرض الحمرا"),
    ("c4", "النجمة اللي عملت النتيجة"),
    ("c5", "مسطرة جوه النيل"),
    ("c6", "السد اللي وقّف الفيضان"),
    ("c8", "تماسيح البحيرة"),
    ("c7", "هبة النيل"),
    ("end", ""),
]

# (chapter, who, line, visual): visual = what the picture shows, for the film engine (VIS below)
SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "E", "لو بصيت على مصر من الفضا… هتشوف إيه؟", "Egypt from space"),
    ("cold", "P", "خط أخضر رفيع… في نص بحر من الرمل.", "Nile at night from space"),
    ("cold", "E", "بس كده؟ أمال مصر كلها فين؟", ""),
    ("cold", "P", "هي دي مصر… الخط الأخضر ده.", "delta from orbit"),
    ("cold", "P", "وتقريبًا كل المصريين عايشين جنبه.", "delta at night, city lights"),
    ("cold", "E", "يعني إحنا كلنا ساكنين على خط واحد؟!", ""),
    ("cold", "P", "والخط ده عمله نهر واحد… النيل.", "Nile from space"),
    ("cold", "E", "طب احكيلي… نهر واحد يعمل بلد إزاي؟", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "النيل من أطول أنهار الدنيا.", "Nile from orbit"),
    ("c1", "P", "طوله حوالي ستة آلاف وستمية كيلو.", "number 6,650 km"),
    ("c1", "E", "ستة آلاف كيلو؟! ده أنا بتعب من المشي لآخر الشارع!", "Mariam tired"),
    ("c1", "P", "لو مشيتي على شطه كل يوم… هتاخدي أكتر من أربع شهور.", "number 4 months"),
    ("c1", "E", "وبيبدأ منين ده كله؟", ""),
    ("c1", "P", "ليه فرعين كبار… الأبيض والأزرق.", "two branches"),
    ("c1", "P", "النيل الأبيض جاي من ناحية بحيرة فيكتوريا… في قلب أفريقيا.", "Lake Victoria"),
    ("c1", "P", "والنيل الأزرق نازل من جبال الحبشة… في إثيوبيا.", "Ethiopian highlands"),
    ("c1", "E", "والحبشة دي بعيدة عننا قد إيه؟", ""),
    ("c1", "P", "آلاف الكيلومترات… والمَيَّة بتمشيها كلها لحد عندنا.", "map Ethiopia - Egypt"),
    ("c1", "E", "وبيتقابلوا فين؟", ""),
    ("c1", "P", "في الخرطوم… في السودان.", "Khartoum confluence"),
    ("c1", "P", "ومن هناك… بيبقوا نهر واحد ماشي للشمال.", "Nile north"),
    ("c1", "E", "للشمال؟! أنا فاكرة إن الأنهار بتنزل لتحت بس!", "Mariam confused"),
    ("c1", "P", "هو فعلًا نازل لتحت… الأرض في الجنوب أعلى.", "slope arrow"),
    ("c1", "P", "والشمال على الخريطة… مش معناه فوق.", "map"),
    ("c1", "E", "آه… يعني الخريطة بتضحك علينا!", ""),
    ("c1", "P", "وبيمشي في كذا بلد… لحد ما يوصل مصر.", "Nile valley"),
    ("c1", "P", "ويخلص في البحر المتوسط… عند الدلتا.", "delta"),
    ("c1", "E", "طب ليه مصر بالذات اللي اتعملت عليه؟", ""),
    # ---------------- 2 ----------------
    ("c2", "P", "عشان النيل ده كان بيعمل حاجة غريبة كل سنة.", ""),
    ("c2", "P", "في عز الصيف… المَيَّة كانت بتعلى وتغرّق الأرض.", "flood"),
    ("c2", "E", "في الصيف؟! ده إحنا مبنشوفش مطر في الصيف!", "Mariam with umbrella"),
    ("c2", "P", "المطر مكانش هنا… كان بعيد أوي.", ""),
    ("c2", "P", "في جبال الحبشة… الصيف بييجي معاه مطر جامد.", "rain in the highlands"),
    ("c2", "P", "والمطر ده بيجري في النيل الأزرق… ونهر تاني اسمه عطبرة.", "Blue Nile"),
    ("c2", "P", "وأغلب المَيَّة اللي بتوصل مصر… جاية من هناك.", "map Ethiopia - Egypt"),
    ("c2", "E", "يعني المطر بينزل هناك… والغرق عندنا هنا؟", ""),
    ("c2", "P", "بالظبط… والمَيَّة بتاخد أسابيع لحد ما توصل.", ""),
    ("c2", "P", "وكانت بتبدأ تعلى في مصر حوالي شهر يوليو.", "number July"),
    ("c2", "P", "وتفضل عالية لحد سبتمبر تقريبًا.", "number September"),
    ("c2", "E", "وده كان مصيبة طبعًا!", "Mariam worried"),
    ("c2", "P", "بالعكس… ده كان أحلى حاجة بتحصل في السنة.", ""),
    ("c2", "E", "إزاي؟! الغرق يبقى حلو؟", ""),
    ("c2", "P", "عشان المَيَّة دي مكانتش جاية فاضية.", ""),
    ("c2", "P", "كانت جايبة معاها طمي… طين بني من الجبال.", "silt"),
    ("c2", "P", "ولما المَيَّة تنزل… الطمي يفضل على الأرض.", "fields after the flood"),
    ("c2", "P", "طبقة جديدة كل سنة… من غير ما حد يدفع حاجة.", ""),
    ("c2", "E", "يعني سماد ببلاش… كل سنة!", "Mariam cheering"),
    ("c2", "P", "وعشان كده الأرض دي فضلت تتزرع آلاف السنين.", "green fields"),
    # ---------------- 3 ----------------
    ("c3", "P", "المصريين القدام كانوا شايفين البلد لونين.", ""),
    ("c3", "P", "الأرض اللي جنب النيل كانت سودا… من الطمي.", "black land"),
    ("c3", "P", "وسموها كيميت… يعني الأرض السودا.", "word Kemet"),
    ("c3", "E", "كيميت؟ دي أول مرة أسمعها!", ""),
    ("c3", "P", "وده كان اسم مصر كلها عندهم.", "map of Egypt"),
    ("c3", "P", "وبعد الأرض السودا على طول… الصحرا.", "desert"),
    ("c3", "P", "ودي سموها دشرت… يعني الأرض الحمرا.", "red land"),
    ("c3", "E", "سودا وحمرا؟ دي ألوان عَلَم!", ""),
    ("c3", "P", "والفرق بينهم ساعات خطوة واحدة.", "edge of desert and fields"),
    ("c3", "P", "تقدري تقفي برجل في الزرع… والتانية في الرمل.", ""),
    ("c3", "E", "برجل هنا وبرجل هناك؟ حلوة دي!", ""),
    ("c3", "P", "وعشان كده الناس كلها عاشت جنب النيل.", "villages along the river"),
    ("c3", "P", "وفضلوا كده من آلاف السنين لحد النهارده.", "valley from space"),
    ("c3", "P", "ولو بصيتي على صورة مصر بالليل من الفضا… هتلاقي النور ماشي ورا النيل بالظبط.", "Nile at night from space"),
    ("c3", "E", "زي عقد نور!", ""),
    ("c3", "P", "بالظبط… وبرا الخط ده… ضلمة الصحرا.", ""),
    ("c3", "E", "طب وكانوا عارفين الفيضان جاي إمتى؟", ""),
    ("c3", "P", "كانوا عارفين… وعملوا عشانه حاجة غيرت الدنيا.", ""),
    ("c3", "E", "إيه هي؟", ""),
    ("c3", "P", "النتيجة.", "calendar"),
    # ---------------- 4 ----------------
    ("c4", "P", "المصريين قسموا السنة على حسب النيل.", ""),
    ("c4", "P", "لتلات فصول بس… مش أربعة.", "number 3 seasons"),
    ("c4", "E", "تلات فصول؟ أمال الشتا راح فين؟", ""),
    ("c4", "P", "الفصل الأول اسمه آخت… فَصْل الفيضان.", "flood season"),
    ("c4", "P", "الأرض متغطية مَيَّة… والفلاحين مستنيين.", ""),
    ("c4", "P", "والتاني اسمه برت… المَيَّة تنزل والزرع يطلع.", "growing season"),
    ("c4", "P", "والتالت اسمه شمو… فَصْل الحصاد.", "harvest"),
    ("c4", "E", "وفي الحصاد كانوا بيزرعوا إيه؟", ""),
    ("c4", "P", "قمح وشعير… وكتان بيعملوا منه هدوم.", "wheat"),
    ("c4", "E", "كتان؟ يعني القماش ده جاي من زرعة؟", ""),
    ("c4", "P", "أيوة… من نبات… وكانوا بيغزلوه بإيديهم.", "linen"),
    ("c4", "E", "فيضان، زرع، حصاد… سهلة!", ""),
    ("c4", "P", "وكانوا مستنيين علامة في السما تقولهم الفيضان قرّب.", "night sky"),
    ("c4", "P", "نجمة الشعرى اليمانية… أنور نجمة في السما بالليل.", "Sirius"),
    ("c4", "P", "بتختفي شهور… وبعدين ترجع تبان قبل الشمس بشوية.", "dawn sky"),
    ("c4", "P", "ورجوعها كان بييجي في وقت الفيضان تقريبًا.", ""),
    ("c4", "E", "يعني النجمة كانت المنبه بتاعهم!", "alarm clock"),
    ("c4", "P", "أيوة… ومن هنا طلعت نتيجة تلتمية وخمسة وستين يوم.", "number 365"),
    ("c4", "P", "كل شهر فيها تلاتين يوم.", "number 12 x 30"),
    ("c4", "P", "وخمس أيام زيادة في الآخر… للاحتفال.", "number +5"),
    ("c4", "E", "خمس أيام إجازة؟ أنا عايزة أعيش أيامهم!", "Mariam party"),
    ("c4", "P", "والنتيجة دي قريبة أوي… من النتيجة اللي معانا النهارده.", ""),
    ("c4", "E", "طب والضرايب؟ أكيد كان فيه ضرايب!", ""),
    # ---------------- 5 ----------------
    ("c5", "P", "طبعًا… والضرايب كانت على حسب النيل برضه.", ""),
    ("c5", "P", "لو الفيضان عالي… الأرض تتزرع أكتر، والضريبة تعلى.", "high flood"),
    ("c5", "P", "ولو واطي… السنة تبقى صعبة.", "low flood"),
    ("c5", "E", "طب كانوا بيقيسوه بإيه؟", ""),
    ("c5", "P", "بحاجة اسمها مقياس النيل.", "nilometer"),
    ("c5", "P", "بير أو سلم نازل في المَيَّة… وعليه علامات.", "nilometer steps"),
    ("c5", "P", "وكل سنة يشوفوا المَيَّة وصلت لحد فين.", ""),
    ("c5", "E", "زي المسطرة يعني!", "ruler"),
    ("c5", "P", "مسطرة عملاقة… جوه النيل.", ""),
    ("c5", "P", "وكانوا بيقيسوا بوحدة اسمها الدراع… من الكوع لآخر الصباع.", "cubit"),
    ("c5", "E", "يعني الفيضان كان بيتقاس بالدراع؟", ""),
    ("c5", "P", "أيوة… ولو المَيَّة وصلت للعلامة دي… السنة هتكون حلوة.", "number 16 cubits"),
    ("c5", "P", "وعندنا لحد النهارده مقياس قديم… على جزيرة في النيل.", "Roda nilometer"),
    ("c5", "P", "معمول سنة تمنمية وواحد وستين ميلادي.", "number 861"),
    ("c5", "P", "يعني عمره أكتر من ألف سنة.", "number 1,000 years"),
    ("c5", "E", "ولسه واقف لحد النهارده؟!", ""),
    ("c5", "P", "لسه واقف… وتقدري تروحي تشوفيه.", ""),
    ("c5", "P", "وزمان، لما المَيَّة توصل للعلامة الصح… الناس كانت بتحتفل.", "festival"),
    ("c5", "P", "وكان فيه احتفال اسمه وفاء النيل.", "words Wafaa El-Nil"),
    ("c5", "E", "وفاء النيل؟ يعني النيل وفى بوعده!", ""),
    ("c5", "P", "بالظبط… رجع في ميعاده.", ""),
    # ---------------- 6 ----------------
    ("c6", "P", "بس الفيضان كان ليه وش تاني.", ""),
    ("c6", "P", "لو جه عالي أوي… كان بيغرّق البيوت والقرى.", "flooded village"),
    ("c6", "P", "ولو جه واطي سنين ورا بعض… الناس كانت بتجوع.", "dry field"),
    ("c6", "E", "يعني يا كده يا كده!", ""),
    ("c6", "P", "وفي القرن العشرين… مصر قررت تمسك النيل بإيديها.", ""),
    ("c6", "P", "وبَنِت السد العالي في أسوان.", "High Dam"),
    ("c6", "P", "وخلص سنة ألف تسعمية وسبعين.", "number 1970"),
    ("c6", "E", "وده عمل إيه بالظبط؟", ""),
    ("c6", "P", "حجز المَيَّة وراه… في بحيرة ضخمة اسمها بحيرة ناصر.", "Lake Nasser from space"),
    ("c6", "P", "البحيرة دي طولها حوالي خمسمية كيلو.", "number 500 km"),
    ("c6", "E", "خمسمية كيلو؟! دي مش بحيرة… دي بحر!", ""),
    ("c6", "P", "ولما بنوا السد… كان فيه معابد قديمة هتغرق تحت البحيرة.", "Abu Simbel"),
    ("c6", "P", "زي معبد أبو سمبل… فقطعوه حتت كبيرة… ونقلوه لفوق.", "Abu Simbel"),
    ("c6", "E", "نقلوا معبد كامل؟!", ""),
    ("c6", "P", "حتة حتة… وركبوه تاني زي ما كان.", ""),
    ("c6", "P", "ومن يومها… الفيضان مبقاش بييجي كل سنة.", ""),
    ("c6", "P", "المَيَّة بقت بتتوزّع طول السنة.", ""),
    ("c6", "P", "والسد بيطلّع كهربا كمان.", "electricity"),
    ("c6", "E", "حلو… يبقى كله مكسب!", ""),
    ("c6", "P", "مش كله… خسرنا الطمي.", ""),
    ("c6", "P", "الطمي بقى بيقعد ورا السد… ومبيوصلش الأرض.", ""),
    ("c6", "P", "فالفلاحين بقوا محتاجين سماد يشتروه.", "fertiliser"),
    ("c6", "E", "يعني الهدية بتاعة كل سنة… خلصت.", "Mariam sad"),
    ("c8", "P", "بس بحيرة ناصر اللي ورا السد… فيها سكان مش متوقعاهم.", "Lake Nasser"),
    ("c8", "E", "سكان؟! مين؟", ""),
    ("c8", "P", "تماسيح… تماسيح النيل.", "crocodile"),
    ("c8", "E", "تماسيح؟! في مصر؟!", "Mariam shocked"),
    ("c8", "P", "زمان كانت التماسيح عايشة في النيل كله… لحد الدلتا.", "delta"),
    ("c8", "P", "النهارده أغلبها عايش جنوب السد… في البحيرة.", "Lake Nasser"),
    ("c8", "P", "والتمساح الكبير ممكن يوصل لأكتر من أربعة متر.", "number 4 m"),
    ("c8", "E", "أربعة متر؟! ده أطول من أوضتي!", ""),
    ("c8", "P", "والمصريين القدام كانوا بيخافوا منه… وبيحترموه في نَفْس الوقت.", "crocodile figure"),
    ("c8", "P", "وكان عندهم إله على شكل تمساح… اسمه سوبك.", "Sobek"),
    ("c8", "P", "وفي كوم أمبو جنب أسوان… فيه معبد لسوبك.", "Kom Ombo"),
    ("c8", "P", "وجنبه متحف صغير… فيه تماسيح محنطة!", "crocodile mummy"),
    ("c8", "E", "تماسيح محنطة؟! هما حنطوا التماسيح كمان؟", ""),
    ("c8", "P", "آه… ولقوا مومياوات تماسيح كتير في مصر… صغيرة وكبيرة.", "crocodile mummy"),
    ("c8", "P", "والبحيرة فيها كمان سمك ضخم… اسمه قشر البياض.", "fish"),
    ("c8", "E", "ده اللي بناكله؟", ""),
    ("c8", "P", "هو ده… وساعات الصيادين بيطلّعوا سمكة وزنها أكتر من مِيَّة كيلو!", "number 100 kg"),
    ("c8", "E", "مِيَّة كيلو؟! دي سمكة ولا عجل؟!", ""),
    ("c8", "P", "وعشان كده فيه ناس بتيجي من بلاد بعيدة… مخصوص تصطاد في بحيرة ناصر.", "fishing"),
    ("c8", "E", "يعني السد عمل بحيرة… والبحيرة عملت دنيا جديدة!", ""),
    ("c8", "P", "بالظبط… والنيل لسه بيفاجئنا.", "Nile"),
    # ---------------- 7 ----------------
    ("c7", "P", "النهارده… مصر فيها أكتر من مِيَّة مليون إنسان.", "number 100 million"),
    ("c7", "P", "وأغلبهم عايشين على حتة صغيرة أوي من الأرض… جنب النيل.", "delta at night"),
    ("c7", "E", "يعني لسه كلنا على الخط الأخضر!", ""),
    ("c7", "P", "وكل كوباية مَيَّة بتشربيها… تقريبًا جاية من النيل.", "glass of water"),
    ("c7", "P", "والعيش اللي بتاكليه… زرعه شرب من النيل.", "bread"),
    ("c7", "E", "يعني النيل معانا في البيت… في كل وجبة!", ""),
    ("c7", "P", "من حوالي ألفين وخمسمية سنة… مؤرخ يوناني اسمه هيرودوت زار مصر.", "Herodotus"),
    ("c7", "P", "وكتب جملة مشهورة… مصر هبة النيل.", "words Egypt gift of the Nile"),
    ("c7", "E", "يعني هدية النيل؟", ""),
    ("c7", "P", "بالظبط… وهو قال إنه سمعها من ناس قبله.", ""),
    ("c7", "P", "والجملة دي لسه صح… بعد ألفين وخمسمية سنة.", "Nile from space"),
    ("c7", "E", "طب لو النيل وقف يوم… يحصل إيه؟", ""),
    ("c7", "P", "ده سؤال كبير… وعشان كده لازم نحافظ على كل نقطة.", "water drop"),
    ("c7", "E", "كل نقطة!", ""),
    # ---------------- end ----------------
    ("end", "E", "يعني الخط الأخضر اللي من الفضا ده…", "Nile at night from space"),
    ("end", "P", "هو مصر… وهو النيل.", ""),
    ("end", "E", "نهر واحد… عمل بلد كاملة!", ""),
    ("end", "P", "وعمل نتيجة… وعمل حضارة كاملة.", ""),
    ("end", "E", "خلاص… من النهارده هشرب وأنا بقول: شكرًا يا نيل!", ""),
]

# ---------------- pictures (Met Open Access = CC0, NASA = public domain; fetched by fetch_media.py) ----------------
N_NIGHT = "NASA:iss030e112823"        # the Nile + delta at night from the ISS
DELTA_NIGHT = "NASA:iss028e033108"    # delta and Cairo at night
DELTA = "NASA:sts41g-120-175"         # the delta from the shuttle (1984)
LIMB = "NASA:sts121-334-026"          # Egypt and the Nile on the Earth's curve
SAHARA = "NASA:sts082-710-028"        # north-east Africa, red desert
VALLEY = "NASA:s43-96-096"            # the valley, Lake Nasser and the dam
KHARTOUM = "NASA:iss010e23451"        # the two Niles meeting at Khartoum
VICTORIA = "NASA:iss067e301767"       # Lake Victoria
NASSER = "NASA:iss058e010623"         # Lake Nasser
DAM = "NASA:iss074e0315952"           # the river turning into Lake Nasser at the dam
SHADUF = "MET:12074"                  # "Egyptians Raising Water from the Nile" (1890-91)
GARDEN = "MET:557816"                 # garden with a shaduf, tomb of Ipuy (facsimile)
HARVEST = "MET:548574"                # harvest scenes, tomb of Menna (facsimile)
WEAVE = "MET:548575"                  # weavers, tomb of Khnumhotep (facsimile)
NILEVIEW = "MET:420448"               # "View on the Nile near Cairo" (watercolour)
BOAT = "MET:544260"                   # model boat (Middle Kingdom)
ABU = "MET:261806"                    # Abu Simbel, the great temple's colossi (1850s photograph)
DENDUR = "MET:382200"                 # the temple of Dendur, Nubia (David Roberts, 1848): one of the temples the lake would have covered
INUND = "LOC:2019637124"              # "Inundation of the Nile, Egypt": flood water in front of the pyramid (1901)
BANKS = "MET:260971"                  # banks of the Nile at Cairo (Francis Frith, about 1857)
RODA = "LOC:2002718731"               # inside the Nilometer on Roda island (David Roberts, 1846)
RODAISL = "LOC:2019636491"            # the Nilometer and Roda island (1904)
TITLE_PHOTO = N_NIGHT
MUSIC = ["Investigations"]
CROC = "MET:544910"
CROC2 = "MET:551362"
SOBEK = "MET:561595"
CROCMUMMY = "MET:570752"

VIS = {
    ("cold", 0): dict(kind="photo", photo=LIMB, move="in"),
    ("cold", 1): dict(kind="photo", photo=N_NIGHT, move="in", focus=(0.4, 0.5)),
    ("cold", 2): dict(kind="duo", mood_E="shock", props=[("1f5fa", "مصر", 960, 250, 200)]),
    ("cold", 3): dict(kind="photo", photo=DELTA, move="out"),
    ("cold", 4): dict(kind="photo", photo=DELTA_NIGHT, move="in"),
    ("cold", 5): dict(kind="duo", mood_E="shock", props=[("1f3e0", "ساكنين", 960, 250, 200)]),
    ("cold", 6): dict(kind="photo", photo=VALLEY, move="in", focus=(0.5, 0.4)),
    ("cold", 7): dict(kind="duo", mood_E="happy", arms_E="cheer"),
    ("c1", 0): dict(kind="photo", photo=LIMB, move="left"),
    ("c1", 1): dict(kind="number", text="٦٦٥٠ كيلو", on="ستة", photo=SAHARA),
    ("c1", 2): dict(kind="duo", mood_E="cry", props=[("1f3c3", "المشي", 960, 250, 200)]),
    ("c1", 3): dict(kind="number", text="+٤ شهور مشي", on="أربع", photo=BANKS),
    ("c1", 5): dict(kind="duo", mood_P="smug", props=[("1f30a", "الأبيض", 860, 250, 170), ("1f30a", "والأزرق", 1060, 250, 170)]),
    ("c1", 6): dict(kind="photo", photo=VICTORIA, move="in"),
    ("c1", 7): dict(kind="photo", photo=SAHARA, move="right", focus=(0.7, 0.7)),
    ("c1", 9): dict(kind="number", text="آلاف الكيلومترات", on="آلاف", photo=SAHARA),
    ("c1", 11): dict(kind="photo", photo=KHARTOUM, move="in"),
    ("c1", 12): dict(kind="photo", photo=VALLEY, move="out"),
    ("c1", 13): dict(kind="duo", mood_E="shock", props=[("2b07", "لتحت", 960, 250, 190)]),
    ("c1", 14): dict(kind="duo", mood_P="smug", props=[("26f0", "أعلى", 960, 250, 200)]),
    ("c1", 15): dict(kind="duo", mood_P="smug", props=[("1f9ed", "الخريطة", 960, 250, 200)]),
    ("c1", 17): dict(kind="photo", photo=NILEVIEW, move="right"),
    ("c1", 18): dict(kind="photo", photo=DELTA, move="in", focus=(0.5, 0.3)),
    ("c2", 1): dict(kind="photo", photo=INUND, move="in"),
    ("c2", 2): dict(kind="duo", mood_E="shock", props=[("2602", "مطر", 960, 250, 210)]),
    ("c2", 4): dict(kind="duo", mood_P="smug", props=[("1f327", "مطر", 960, 240, 220)]),
    ("c2", 5): dict(kind="photo", photo=KHARTOUM, move="left"),
    ("c2", 6): dict(kind="photo", photo=LIMB, move="in"),
    ("c2", 9): dict(kind="number", text="يوليو", on="يوليو", photo=INUND),
    ("c2", 10): dict(kind="number", text="سبتمبر", on="سبتمبر", photo=INUND),
    ("c2", 11): dict(kind="duo", mood_E="cry"),
    ("c2", 15): dict(kind="photo", photo=GARDEN, move="in"),
    ("c2", 16): dict(kind="photo", photo=HARVEST, move="right"),
    ("c2", 18): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f331", "سماد", 960, 250, 200)]),
    ("c2", 19): dict(kind="photo", photo=HARVEST, move="in", focus=(0.3, 0.5)),
    ("c3", 1): dict(kind="photo", photo=DELTA, move="in"),
    ("c3", 2): dict(kind="number", text="كيميت", on="كيميت", photo=VALLEY),
    ("c3", 4): dict(kind="photo", photo=LIMB, move="out"),
    ("c3", 5): dict(kind="photo", photo=SAHARA, move="in"),
    ("c3", 6): dict(kind="number", text="دشرت", on="دشرت", photo=SAHARA),
    ("c3", 8): dict(kind="photo", photo=VALLEY, move="in", focus=(0.5, 0.7)),
    ("c3", 9): dict(kind="duo", mood_P="smug", props=[("1f33f", "الزرع", 860, 250, 180), ("1f3dc", "الرمل", 1060, 250, 180)]),
    ("c3", 11): dict(kind="photo", photo=SHADUF, move="in"),
    ("c3", 13): dict(kind="photo", photo=N_NIGHT, move="in"),
    ("c3", 14): dict(kind="duo", mood_E="happy", props=[("1f4ff", "عقد", 960, 250, 200)]),
    ("c3", 19): dict(kind="duo", mood_P="smug", props=[("1f4c5", "النتيجة", 960, 250, 220)]),
    ("c4", 1): dict(kind="number", text="٣ فصول", on="لتلات"),
    ("c4", 3): dict(kind="number", text="آخت: الفيضان", on="آخت", photo=SHADUF),
    ("c4", 5): dict(kind="number", text="برت: الزرع", on="برت", photo=GARDEN),
    ("c4", 6): dict(kind="number", text="شمو: الحصاد", on="شمو", photo=HARVEST),
    ("c4", 8): dict(kind="photo", photo=HARVEST, move="left"),
    ("c4", 10): dict(kind="photo", photo=WEAVE, move="in"),
    ("c4", 12): dict(kind="duo", set="night", mood_P="smug", props=[("2b50", "علامة", 960, 220, 180)]),
    ("c4", 13): dict(kind="duo", set="night", mood_P="smug", props=[("1f31f", "نجمة", 960, 220, 220)]),
    ("c4", 14): dict(kind="duo", set="night", mood_E="shock", props=[("1f305", "الشمس", 960, 240, 200)]),
    ("c4", 16): dict(kind="duo", mood_E="happy", props=[("23f0", "المنبه", 960, 250, 210)]),
    ("c4", 17): dict(kind="number", text="٣٦٥ يوم", on="تلتمية"),
    ("c4", 18): dict(kind="number", text="١٢ شهر × ٣٠ يوم", on="تلاتين"),
    ("c4", 19): dict(kind="number", text="+٥ أيام", on="وخمس"),
    ("c4", 20): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f389", "إجازة", 960, 250, 210)]),
    ("c5", 1): dict(kind="duo", mood_P="smug", props=[("1f4b0", "الضريبة", 960, 250, 200)]),
    ("c5", 4): dict(kind="number", text="مقياس النيل", on="مقياس", photo=RODA),
    ("c5", 5): dict(kind="photo", photo=RODA, move="in"),
    ("c5", 7): dict(kind="duo", mood_E="happy", props=[("1f4cf", "المسطرة", 960, 250, 210)]),
    ("c5", 9): dict(kind="duo", mood_P="smug", props=[("1f4aa", "الدراع", 960, 250, 200)]),
    ("c5", 11): dict(kind="number", text="١٦ دراع", on="للعلامة", photo=SHADUF),
    ("c5", 12): dict(kind="photo", photo=RODAISL, move="right"),
    ("c5", 13): dict(kind="number", text="٨٦١ م", on="تمنمية", photo=RODAISL),
    ("c5", 14): dict(kind="number", text="+١٠٠٠ سنة", on="ألف", photo=RODA),
    ("c5", 17): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f389", "بتحتفل", 960, 250, 210)]),
    ("c5", 18): dict(kind="number", text="وفاء النيل", on="وفاء", photo=SHADUF),
    ("c6", 1): dict(kind="duo", mood_E="cry", props=[("1f30a", "بيغرق", 960, 250, 210)]),
    ("c6", 2): dict(kind="duo", mood_E="cry", props=[("1f3dc", "واطي", 960, 250, 200)]),
    ("c6", 5): dict(kind="photo", photo=DAM, move="in"),
    ("c6", 6): dict(kind="number", text="١٩٧٠", on="ألف", photo=DAM),
    ("c6", 8): dict(kind="photo", photo=NASSER, move="in"),
    ("c6", 9): dict(kind="number", text="٥٠٠ كيلو", on="خمسمية", photo=NASSER),
    ("c6", 11): dict(kind="photo", photo=DENDUR, move="in"),
    ("c6", 12): dict(kind="photo", photo=ABU, move="out"),
    ("c6", 13): dict(kind="duo", mood_E="shock", props=[("1f3db", "معبد", 960, 250, 210)]),
    ("c6", 10): dict(kind="duo", mood_E="shock", props=[("1f30a", "بحر", 960, 250, 210)]),
    ("c6", 17): dict(kind="duo", mood_P="smug", props=[("26a1", "كهربا", 960, 250, 210)]),
    ("c6", 21): dict(kind="duo", mood_P="smug", props=[("1f6cd", "يشتروه", 960, 250, 200)]),
    ("c6", 22): dict(kind="duo", mood_E="cry"),
    ("c7", 0): dict(kind="number", text="+١٠٠ مليون", on="مليون", photo=DELTA_NIGHT),
    ("c7", 1): dict(kind="photo", photo=N_NIGHT, move="in"),
    ("c7", 3): dict(kind="duo", mood_P="smug", props=[("1f6b0", "كوباية", 960, 250, 200)]),
    ("c7", 4): dict(kind="duo", mood_P="smug", props=[("1f35e", "والعيش", 960, 250, 200)]),
    ("c7", 6): dict(kind="number", text="هيرودوت", on="هيرودوت", photo=BOAT),
    ("c7", 7): dict(kind="number", text="مصر هبة النيل", on="مصر", photo=NILEVIEW),
    ("c7", 10): dict(kind="photo", photo=LIMB, move="in"),
    ("c7", 12): dict(kind="duo", mood_P="smug", props=[("1f4a7", "نقطة", 960, 250, 210)]),
    ("end", 0): dict(kind="photo", photo=N_NIGHT, move="out"),
    ("end", 1): dict(kind="photo", photo=VALLEY, move="in"),
    ("end", 3): dict(kind="duo", mood_P="happy", props=[("1f4c5", "نتيجة", 860, 250, 170), ("1f3db", "حضارة", 1060, 250, 170)]),
    ("end", 4): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f6b0", "هشرب", 960, 250, 200)]),
    ("c8", 0): dict(kind="photo", photo=NASSER, move="in"),
    ("c8", 2): dict(kind="photo", photo=CROC2, move="in"),
    ("c8", 3): dict(kind="duo", mood_E="shock", arms_E="up", props=[("1f40a", "تماسيح", 960, 250, 220)]),
    ("c8", 4): dict(kind="photo", photo=DELTA, move="in"),
    ("c8", 5): dict(kind="photo", photo=NASSER, move="right"),
    ("c8", 6): dict(kind="number", text="+٤ متر", on="أربعة", photo=CROC2),
    ("c8", 7): dict(kind="duo", mood_E="shock", props=[("1f40a", "أطول", 960, 250, 220)]),
    ("c8", 8): dict(kind="photo", photo=CROC, move="in"),
    ("c8", 9): dict(kind="photo", photo=SOBEK, move="in"),
    ("c8", 10): dict(kind="photo", photo=SOBEK, move="out"),
    ("c8", 11): dict(kind="photo", photo=CROCMUMMY, move="right"),
    ("c8", 12): dict(kind="duo", mood_E="disgust", props=[("1f40a", "محنطة", 960, 250, 210)]),
    ("c8", 13): dict(kind="photo", photo=CROCMUMMY, move="in"),
    ("c8", 14): dict(kind="duo", mood_P="smug", props=[("1f41f", "سمك", 960, 250, 210)]),
    ("c8", 16): dict(kind="number", text="+١٠٠ كيلو", on="مِيَّة"),
    ("c8", 17): dict(kind="duo", mood_E="shock", props=[("1f404", "عجل", 960, 250, 210)]),
    ("c8", 18): dict(kind="duo", mood_P="smug", props=[("1f3a3", "تصطاد", 960, 250, 210)]),
    ("c8", 20): dict(kind="photo", photo=N_NIGHT, move="out"),
}
PHOTO_POOL = [N_NIGHT, DELTA_NIGHT, DELTA, LIMB, SAHARA, VALLEY, KHARTOUM, VICTORIA, NASSER, DAM, SHADUF, GARDEN,
              HARVEST, WEAVE, NILEVIEW, BOAT, ABU, DENDUR, INUND, BANKS, RODA, RODAISL, CROC, CROC2, SOBEK, CROCMUMMY]
