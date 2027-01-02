# -*- coding: utf-8 -*-
"""FS-F09 — Fi Sabil long-form film 9: «ليه جسمك بيسخن لما تتعب؟» (Fri Mar 12 2027, 18:00Z).

Same format as FS-F01. MEDICAL GUARDRAIL: no dosing, no treatment advice; general facts only; the film closes on
"see a doctor if a fever is very high, lasts, or comes with worrying signs".

Facts (checked; rounded on screen):
- Normal body temperature is about 37 C (it varies a little between people and through the day); a fever is about
  38 C or more.
- Fever is controlled: pyrogens (from germs and from immune cells, e.g. interleukin-1, then prostaglandin E2) reset
  the hypothalamus "thermostat" higher. Below the new set point you feel cold and shiver (muscles make heat) and blood
  vessels in the skin narrow; when the fever breaks the set point drops and you sweat.
- A moderately higher temperature speeds up some immune responses and slows the growth of some germs.
- White blood cells: some (neutrophils, macrophages) swallow germs (phagocytosis); others make antibodies that stick
  to a specific germ; the body remembers (immune memory).
- Germ theory: Louis Pasteur (1860s, fermentation, spoilage, vaccines later) and Robert Koch (1876 anthrax, 1882 TB).
  In 1883 Koch's commission went to Egypt (Alexandria) during the cholera outbreak, then to Calcutta, where he
  identified the cholera bacterium (Vibrio cholerae) in 1884.
- Edward Jenner, 1796: cowpox material protected a boy (James Phipps) against smallpox; "vaccine" from Latin vacca
  (cow).
- Smallpox was declared eradicated by the World Health Assembly in 1980 (WHO certification 1979); the last natural
  case was in Somalia in 1977.
- The mummy of Ramses V (died about 1145 BC) shows skin lesions long thought to be smallpox ("scientists think").
"""

TITLE = "ليه جسمك بيسخن لما تتعب؟"
SLOT = "2027-03-12T18:00:00Z"
NEXT = "قريب: إزاي حتة ملح غيرت التاريخ؟"
COMMENT = "إيه أول حاجة بتعملها لما تسخن؟ 👇"
NUDGE = "تابعنا… الفيلم الجاي أغرب"

CHAPTERS = [
    ("cold", ""),
    ("c1", "سبعة وتلاتين"),
    ("c2", "الترموستات اللي في مخك"),
    ("c3", "ليه بتترعش؟"),
    ("c4", "الحرب اللي جواك"),
    ("c8", "سبعة وتلاتين جت منين؟"),
    ("c5", "الميكروب اللي محدش شافه"),
    ("c6", "أول تطعيم"),
    ("c7", "الجدري… من رمسيس لصفر"),
    ("end", ""),
]

SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "E", "أنا سخنة… وبترعش… وحاسة إن جسمي بيخوني!", "Mariam with a blanket"),
    ("cold", "P", "بالعكس… جسمِك دلوقتي بيحارب عشانِك.", ""),
    ("cold", "P", "السخونية دي مش غلطة… ده جسمِك بيعلي حرارته بِنَفْسُه… بقصد.", "thermometer rising"),
    ("cold", "E", "بقصد؟! ليه يعمل فيا كده؟", ""),
    ("cold", "P", "عشان فيه حرب شغالة جواكي… والحرارة سلاح.", "battle"),
    ("cold", "P", "ومع إن السخونية قديمة قد الإنسان… فهمناها متأخر أوي.", "old medical book"),
    ("cold", "E", "طب احكيلي… وأنا تحت البطانية!", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "حرارة جسمِك العادية حوالي سبعة وتلاتين درجة.", "number 37 C"),
    ("c1", "P", "بتعلى وتوطى حتة صغيرة خلال اليوم… بس بتفضل حوالين الرقم ده.", ""),
    ("c1", "E", "يعني سواء الجو حر ولا برد؟", "summer and winter"),
    ("c1", "P", "سواء في الصيف ولّا في الشتا… جوه جسمِك تقريبًا ثابت.", ""),
    ("c1", "P", "ولما توصل لتمانية وتلاتين أو أكتر… دي اسمها سخونية.", "number 38 C"),
    ("c1", "E", "درجة واحدة بس؟ ده فرق صغير!", ""),
    ("c1", "P", "صغير في الرقم… بس جسمِك بيعمل مجهود كبير عشانه.", ""),
    ("c1", "P", "زي ما تعلي التكييف درجة… في بيت فيه مليارات الخلايا.", "house thermostat"),
    ("c1", "E", "مليارات؟! وكلهم لازم يسخنوا مع بعض؟", ""),
    ("c1", "P", "كلهم… وعشان كده بتحسي إنِّك تعبانة ومش قادرة تتحركي.", "tired"),
    ("c1", "P", "الجسم بيحوش طاقته للحرب.", "battery"),
    ("c1", "P", "ولو الحرارة وصلت أربعين أو أكتر… دي سخونية عالية ولازم دكتور.", "number 40 C"),
    ("c1", "E", "أربعين! ده رقم يخوف!", ""),
    ("c1", "E", "طب مين اللي بيقرر يعلي الحرارة؟", ""),
    # ---------------- 2 ----------------
    ("c2", "P", "جوه راسِك… حتة صغيرة قد اللوزة.", "brain"),
    ("c2", "P", "شغالة زي الترموستات اللي في التكييف.", "thermostat"),
    ("c2", "P", "متظبطة على سبعة وتلاتين… ولو الحرارة زادت أو قلّت… تصلحها.", ""),
    ("c2", "E", "يعني جوايا ريموت تكييف!", "remote control"),
    ("c2", "P", "بالظبط… ولما الميكروب يدخل جسمِك…", "germs"),
    ("c2", "P", "جسمِك بيبعت رسايل كيميا للحتة دي.", "chemical messages"),
    ("c2", "P", "الرسايل دي بتقول: علي الحرارة.", ""),
    ("c2", "P", "فالترموستات يتظبط على رقم أعلى من العادي.", "number 39 C"),
    ("c2", "E", "يعني الريموت اتظبط على درجة جديدة!", ""),
    ("c2", "P", "وده الفرق بين السخونية وضربة الشمس.", "sun"),
    ("c2", "P", "ضربة الشمس… الحرارة طالعة غصب عن الجسم.", ""),
    ("c2", "P", "إنما السخونية… الجسم نَفْسُه اللي معلّيها.", ""),
    ("c2", "E", "طب لو هو معلّيها… ليه أنا بردانة؟!", "Mariam shivering"),
    # ---------------- 3 ----------------
    ("c3", "P", "عشان الترموستات بقى عايز رقم أعلى… وإنتي لسه تحته.", ""),
    ("c3", "P", "فمخِك بيقولِك: إنتي بردانة… دفي نَفْسِك!", ""),
    ("c3", "E", "يعني البرد ده كدبة من مخي؟", ""),
    ("c3", "P", "كدبة مفيدة… عشان تتغطي وتقعدي في مكان دافي.", "blanket"),
    ("c3", "P", "وكمان العضلات تبدأ تترعش… رعشة سريعة.", "shivering"),
    ("c3", "P", "والرعشة دي بتدفيكي… زي ما بتسخني لما تجري.", "muscle heat"),
    ("c3", "E", "يعني الرعشة دي… جَري وأنا قاعدة!", ""),
    ("c3", "P", "حلوة دي… وعروق إيدِك ورجلِك بتضيق.", "skin vessels"),
    ("c3", "P", "عشان الحرارة متطلعش برا… وعشان كده إيديكي بتبقى ساقعة.", "cold hands"),
    ("c3", "E", "وبعدين؟", ""),
    ("c3", "P", "لما الحرب تخلص… الترموستات يرجع لسبعة وتلاتين.", ""),
    ("c3", "P", "فجسمِك يلاقي نَفْسُه سخن زيادة… فيعرق.", "sweating"),
    ("c3", "E", "عشان كده لما السخونية تنزل… بلاقي نَفْسِي مبلولة!", ""),
    ("c3", "P", "أيوة… المَيَّة دي بتتبخر وتاخد الحرارة معاها.", ""),
    # ---------------- 4 ----------------
    ("c4", "P", "طب الحرب دي بين مين ومين؟", ""),
    ("c4", "P", "بين الميكروبات… وجيش جسمِك.", "germs vs cells"),
    ("c4", "P", "جيش جسمِك اسمه كرات الدم البيضا.", "white blood cells"),
    ("c4", "E", "بيضا؟ أنا فاكرة إن الدم أحمر!", ""),
    ("c4", "P", "الأحمر ده كرات الدم الحمرا… دي بتوزع الهوا على الجسم.", "red cells"),
    ("c4", "P", "في نقطة دم صغيرة قد راس الدبوس… فيه ملايين كرات حمرا.", "blood drop"),
    ("c4", "E", "ملايين في نقطة؟!", ""),
    ("c4", "P", "والبيضا عددها أقل… بس هي العساكر.", "soldiers"),
    ("c4", "P", "فيه منها نوع بيبلع الميكروب… حرفيًا بيبلعه.", "cell eating a germ"),
    ("c4", "E", "بيبلعه؟! زي باك مان!", ""),
    ("c4", "P", "زيه بالظبط… ونوع تاني بيعمل أجسام مضادة.", "antibodies"),
    ("c4", "P", "دي زي الصواريخ الموجهة… كل صاروخ معمول لميكروب واحد بس.", "guided missiles"),
    ("c4", "P", "والأحلى… إن الجيش بيفتكر.", "memory"),
    ("c4", "P", "لو نَفْس الميكروب رجع تاني… يتعرف عليه بسرعة ويخلّص عليه.", ""),
    ("c4", "E", "والحرارة بتساعد في ده؟", ""),
    ("c4", "P", "الحرارة الزيادة بتخلي بعض العساكر دي تشتغل أسرع…", ""),
    ("c4", "P", "وفيه ميكروبات بتتكاثر أبطأ في الحر.", "slow germs"),
    ("c4", "E", "يعني جسمي بيسخّن الملعب على الميكروب!", ""),
    ("c8", "E", "طب مين اللي قال إن الطبيعي سبعة وتلاتين؟", ""),
    ("c8", "P", "سؤال حلو… زمان مكانش فيه ترمومتر أصلًا.", ""),
    ("c8", "P", "الدكاترة كانوا بيحطوا إيدهم على جبهة العيان… ويقولوا: سخن.", "hand on forehead"),
    ("c8", "E", "زي ماما بالظبط!", ""),
    ("c8", "P", "وأول ترمومتر للجسم… عمله دكتور إيطالي اسمه سانتوريو… من حوالي أربعمية سنة.", "old thermometer"),
    ("c8", "P", "كان كبير وتقيل… والعيان يحطه في بُقه وقت طويل.", ""),
    ("c8", "E", "وقت طويل؟! ده أنا بزهق من دقيقة!", ""),
    ("c8", "P", "وبعدين الدكتور الألماني فوندرليش… كشف على حوالي خمسة وعشرين ألف عيان.", "number 25,000"),
    ("c8", "P", "وكتب أكتر من مليون قراية… بالإيد!", "number 1 million"),
    ("c8", "E", "مليون؟! ده محتاج صبر!", ""),
    ("c8", "P", "ومن كل ده… طلع بالرقم المشهور… سبعة وتلاتين درجة.", "number 37"),
    ("c8", "P", "بس العلماء النهارده لاحظوا حاجة غريبة.", ""),
    ("c8", "P", "الناس النهارده… حرارتهم في المتوسط أقل شوية من زمان.", ""),
    ("c8", "P", "حوالي ستة وتلاتين وستة من عشرة.", "number 36.6"),
    ("c8", "E", "يعني إحنا بقينا أبرد؟!", ""),
    ("c8", "P", "حاجة بسيطة… يمكن عشان الأمراض اللي بتسخّن الجسم على طول بقت أقل.", ""),
    ("c8", "P", "وكمان كل واحد ليه رقمه… وحرارتِك الصبح أقل من بالليل.", ""),
    ("c8", "E", "يعني سبعة وتلاتين ده رقم تقريبي!", ""),
    ("c8", "P", "تقريبي… المهم لو زاد كتير.", ""),
    ("c8", "P", "وفيه حاجة أغرب… الحيوانات كمان بتعمل سخونية.", ""),
    ("c8", "E", "الحيوانات؟ بتجيلها سخونية؟", ""),
    ("c8", "P", "حتى السحالي… اللي جسمها مبيعملش حرارة لوحده.", "lizard"),
    ("c8", "P", "العلماء جربوا على نوع سحلية من الصحرا… لما تعبِت… راحت لوحدها للمكان الدافي.", "lizard in the sun"),
    ("c8", "P", "وقعدت هناك لحد ما بقت سخنة… كإنها بتعمل سخونية بإيدها!", ""),
    ("c8", "E", "سحلية بتعمل سخونية بالشمس!", ""),
    ("c8", "P", "واللي منعوها من المكان الدافي… خفت أقل من غيرها.", ""),
    ("c8", "P", "حتى السمك… لو تعبان… بيعوم ناحية مَيَّة أدفى.", "fish"),
    ("c8", "E", "يعني السخونية دي سلاح قديم أوي!", ""),
    ("c8", "P", "أقدم من الإنسان بكتير… وكائنات كتير عارفاه.", ""),
    ("c8", "E", "يعني السحلية والسمكة… بيعملوا اللي جسمي بيعمله!", ""),
    ("c8", "P", "بالظبط… بس جسمِك بيعمله لوحده… من غير ما يدور على شمس.", ""),
    ("c8", "P", "وعشان كده السخونية لوحدها مش هي العدو… هي علامة إن فيه حرب شغالة.", ""),
    # ---------------- 5 ----------------
    ("c5", "P", "بس لحد من حوالي مِيَّة وخمسين سنة… محدش كان يعرف إن فيه ميكروبات بتعمل المرض.", "number 150 years"),
    ("c5", "E", "أمال كانوا فاكرين المرض جاي منين؟", ""),
    ("c5", "P", "ناس كتير كانت فاكرة إنه جاي من ريحة الهوا الوحش.", "bad air"),
    ("c5", "P", "لحد ما عالم فرنساوي اسمه باستير… أثبت إن حاجات صغيرة أوي بتبوّظ الأكل.", "Louis Pasteur"),
    ("c5", "P", "حاجات مبتتشافش غير بالميكروسكوب.", "microscope"),
    ("c5", "P", "ولقى إنِّك لو سخّنتي اللبن شوية… الحاجات دي تموت… واللبن ميبوظش بسرعة.", "heating milk"),
    ("c5", "E", "وده اسمه بسترة؟ زي اللبن المبستر؟", "milk bottle"),
    ("c5", "P", "بالظبط… اللبن المبستر اسمه جاي من باستير!", ""),
    ("c5", "P", "وقبله بحوالي ميتين سنة… تاجر هولندي اسمه ليفنهوك عمل ميكروسكوب بإيده.", "Leeuwenhoek microscope"),
    ("c5", "P", "وشاف حاجات صغيرة أوي بتتحرك في نقطة مَيَّة.", "microbes in water"),
    ("c5", "E", "وسماها إيه؟", ""),
    ("c5", "P", "سماها حيوانات صغيرة… ومحدش وقتها ربطها بالمرض.", ""),
    ("c5", "P", "وعالم ألماني اسمه كوخ… أثبت إن ميكروب معين بيعمل مرض معين.", "Robert Koch"),
    ("c5", "P", "وسنة ألف تمنمية وتلاتة وتمانين… جه مصر.", "number 1883"),
    ("c5", "P", "كان فيه وبا كوليرا في إسكندرية… وجه يدور على السبب.", "Alexandria"),
    ("c5", "P", "وبعدها سافر الهند… ولقى الميكروب اللي بيعمل الكوليرا.", "cholera bacteria"),
    ("c5", "E", "يعني الحكاية بدأت من إسكندرية!", ""),
    ("c5", "P", "جزء منها… وده فتح الباب إن الناس تعرف تحمي نَفْسَها.", ""),
    ("c5", "P", "تغسل إيدها… وتنضّف المَيَّة… وتعرف العدو.", "washing hands"),
    # ---------------- 6 ----------------
    ("c6", "P", "بس فيه حاجة سبقت كل ده… التطعيم.", "vaccine"),
    ("c6", "P", "سنة ألف سبعمية وستة وتسعين… في إنجلترا.", "number 1796"),
    ("c6", "P", "دكتور اسمه جينر لاحظ حاجة غريبة.", "Edward Jenner"),
    ("c6", "P", "البنات اللي بيحلبوا البقر… كانوا بيجيلهم مرض خفيف من البقر.", "milkmaid and cow"),
    ("c6", "P", "ومكانوش بيجيلهم الجدري… المرض اللي كان بيموّت ناس كتير.", ""),
    ("c6", "E", "يعني المرض الخفيف حماهم من التقيل؟", ""),
    ("c6", "P", "دي كانت فكرته… وجربها، ونجحت.", ""),
    ("c6", "P", "وعشان كده اسم التطعيم بالإنجليزي جاي من كلمة بقرة باللاتيني.", "word vacca"),
    ("c6", "E", "التطعيم اسمه على اسم البقرة؟!", "cow"),
    ("c6", "P", "بالظبط… والتطعيم بيعمل إيه؟ بيدرب الجيش.", "training soldiers"),
    ("c6", "P", "بيوري جسمِك صورة العدو… قبل ما العدو الحقيقي ييجي.", ""),
    ("c6", "E", "زي ماتش ودّي قبل البطولة!", "football"),
    ("c6", "P", "والنهارده فيه تطعيمات لأمراض كتير… والأطفال بياخدوها وهما صغيرين.", "children vaccination"),
    ("c6", "E", "عشان كده كنا بناخد حقن في المدرسة!", ""),
    ("c6", "P", "بالظبط… كل حقنة تمرين لجيش جسمِك.", ""),
    # ---------------- 7 ----------------
    ("c7", "P", "والجدري ده… مرض قديم أوي.", ""),
    ("c7", "P", "فيه مومياء لِمَلِك مصري اسمه رمسيس الخامس… من أكتر من تلات آلاف سنة.", "mummy"),
    ("c7", "P", "على وشها علامات… العلماء شايفين إنها ممكن تكون من الجدري.", ""),
    ("c7", "E", "يعني حتى الملوك كانوا بيجيلهم؟", ""),
    ("c7", "P", "المرض مكانش بيفرّق بين مَلِك وفلاح.", ""),
    ("c7", "P", "وفي القرن العشرين لوحده… موّت مئات الملايين.", "number hundreds of millions"),
    ("c7", "E", "يا خبر!", "Mariam shocked"),
    ("c7", "P", "لحد ما الدنيا كلها اتفقت… تطعم الناس في كل حتة.", "world map"),
    ("c7", "P", "وفِرَق التطعيم راحت القرى البعيدة… بيت بيت.", "village"),
    ("c7", "E", "بيت بيت؟! ده مجهود رهيب!", ""),
    ("c7", "P", "وآخر حالة طبيعية كانت سنة ألف تسعمية وسبعة وسبعين.", "number 1977"),
    ("c7", "P", "وفي سنة ألف تسعمية وتمانين… أعلنوا إن الجدري خلص من الدنيا.", "number 1980"),
    ("c7", "E", "خلص خالص؟! زيرو؟", "number 0"),
    ("c7", "P", "زيرو… أول مرض الإنسان يمسحه من الدنيا كلها.", ""),
    ("c7", "E", "من رمسيس… لزيرو!", ""),
    # ---------------- end ----------------
    ("end", "P", "فلما تسخني المرة الجاية…", "thermometer"),
    ("end", "P", "افتكري إن جسمِك هو اللي ولّع النار دي… عشان يحميكي.", "fire and shield"),
    ("end", "P", "بس لو السخونية عالية أوي… أو طولت… روحي للدكتور على طول.", "doctor"),
    ("end", "E", "حاضر… وهقول لجسمي: شكرًا يا بطل!", ""),
]

# ---------------------------------------------------------------- pictures (Met Open Access CC0 + NASA public domain)
PASTEUR = "WELL:bp7jeu8a"                     # Louis Pasteur in his study (photograph by Dornac)
PASTEUR2 = "WELL:bp7jeu8a#close"              # ... closer
LEEUW = "MET:338827"                          # Antoni van Leeuwenhoek (drawing by Gaetano Gandolfi)
MICRO = "MET:206892"                         # an 18th-century brass microscope
MILKMAID = "MET:364745"                      # "The Milkmaid" (engraving, 1510): milkmaid and cows
ALEX = "MET:285424"                          # Alexandria in the 19th century (photograph)
EARTH = "NASA:GSFC_20171208_Archive_e001788" # Blue Marble 2012

TITLE_PHOTO = MICRO
MUSIC = ["Investigations"]

VIS = {
    ("cold", 0): dict(kind="duo", set="bedroom", mood_E="cry", props=[("1f912", "سخنة", 960, 250, 210)]),
    ("cold", 1): dict(kind="duo", set="bedroom", mood_P="smug", props=[("1f6e1", "بيحارب", 960, 250, 200)]),
    ("cold", 2): dict(kind="duo", set="bedroom", mood_P="smug", props=[("1f321", "حرارته", 960, 250, 220)]),
    ("cold", 4): dict(kind="duo", set="bedroom", mood_P="smug", props=[("2694", "حرب", 960, 250, 210)]),
    ("cold", 5): dict(kind="photo", photo=MICRO, move="in"),
    ("cold", 6): dict(kind="duo", set="bedroom", mood_E="happy", props=[("1f6cf", "البطانية", 960, 250, 200)]),
    ("c1", 0): dict(kind="number", text="≈ ٣٧°", on="سبعة"),
    ("c1", 2): dict(kind="duo", mood_E="shock", props=[("2600", "حر", 860, 250, 170), ("2744", "برد", 1060, 250, 170)]),
    ("c1", 4): dict(kind="number", text="٣٨° أو أكتر = سخونية", on="لتمانية"),
    ("c1", 7): dict(kind="duo", mood_P="smug", props=[("1f3e0", "بيت", 960, 250, 210)]),
    ("c1", 8): dict(kind="duo", mood_E="shock", arms_E="up"),
    ("c1", 9): dict(kind="duo", set="bedroom", mood_E="cry", props=[("1f634", "تعبانة", 960, 250, 200)]),
    ("c1", 10): dict(kind="duo", mood_P="smug", props=[("1faab", "طاقته", 960, 250, 200)]),
    ("c1", 11): dict(kind="number", text="٤٠° ← دكتور", on="أربعين"),
    ("c2", 0): dict(kind="duo", mood_P="smug", props=[("1f9e0", "راسك", 960, 250, 210)]),
    ("c2", 1): dict(kind="duo", mood_P="smug", props=[("1f321", "الترموستات", 960, 250, 210)]),
    ("c2", 2): dict(kind="number", text="٣٧°", on="سبعة"),
    ("c2", 3): dict(kind="duo", mood_E="happy", props=[("1f39b", "ريموت", 960, 250, 200)]),
    ("c2", 4): dict(kind="duo", mood_P="smug", props=[("1f9a0", "الميكروب", 960, 250, 210)]),
    ("c2", 5): dict(kind="duo", mood_P="smug", props=[("1f4e8", "رسايل", 960, 250, 200)]),
    ("c2", 7): dict(kind="number", text="٣٨° … ٣٩°", on="رقم"),
    ("c2", 9): dict(kind="duo", set="desert", mood_P="smug", props=[("2600", "الشمس", 960, 200, 210)]),
    ("c2", 12): dict(kind="duo", set="bedroom", mood_E="cry", props=[("1f976", "بردانة", 960, 250, 200)]),
    ("c3", 0): dict(kind="number", text="٣٧° ← ٣٩°", on="رقم"),
    ("c3", 3): dict(kind="duo", set="bedroom", mood_P="smug", props=[("1f6cf", "تتغطي", 960, 250, 200)]),
    ("c3", 4): dict(kind="duo", set="bedroom", mood_E="cry", props=[("1f976", "تترعش", 960, 250, 200)]),
    ("c3", 5): dict(kind="duo", mood_P="smug", props=[("1f3c3", "تجري", 960, 250, 200)]),
    ("c3", 6): dict(kind="duo", mood_E="happy", props=[("1f3c3", "جري", 960, 250, 200)]),
    ("c3", 8): dict(kind="duo", mood_P="smug", props=[("270b", "إيديكي", 960, 250, 200)]),
    ("c3", 11): dict(kind="duo", set="bedroom", mood_P="smug", props=[("1f4a6", "فيعرق", 960, 250, 200)]),
    ("c3", 12): dict(kind="duo", set="bedroom", mood_E="disgust", props=[("1f4a6", "مبلولة", 960, 250, 200)]),
    ("c4", 1): dict(kind="duo", mood_P="smug", props=[("1f9a0", "الميكروبات", 860, 250, 170), ("1f6e1", "وجيش", 1060, 250, 170)]),
    ("c4", 2): dict(kind="duo", mood_P="smug", props=[("26aa", "البيضا", 960, 250, 200)]),
    ("c4", 4): dict(kind="duo", mood_P="smug", props=[("1f534", "الحمرا", 960, 250, 200)]),
    ("c4", 5): dict(kind="photo", photo=MICRO, move="in"),
    ("c4", 6): dict(kind="number", text="ملايين في نقطة!", on="ملايين"),
    ("c4", 7): dict(kind="duo", mood_P="smug", props=[("1f482", "العساكر", 960, 250, 210)]),
    ("c4", 9): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f47e", "مان", 960, 250, 210)]),
    ("c4", 11): dict(kind="duo", mood_P="smug", props=[("1f3af", "الموجهة", 960, 250, 210)]),
    ("c4", 12): dict(kind="duo", mood_P="smug", props=[("1f9e0", "بيفتكر", 960, 250, 200)]),
    ("c4", 16): dict(kind="duo", mood_P="smug", props=[("1f40c", "أبطأ", 960, 250, 200)]),
    ("c4", 17): dict(kind="duo", mood_E="happy", props=[("1f525", "بيسخن", 960, 250, 200)]),
    ("c5", 2): dict(kind="duo", mood_E="disgust", props=[("1f4a8", "ريحة", 960, 250, 200)]),
    ("c5", 3): dict(kind="photo", photo=PASTEUR, move="in"),
    ("c5", 4): dict(kind="photo", photo=MICRO, move="in"),
    ("c5", 5): dict(kind="duo", mood_P="smug", props=[("1f95b", "اللبن", 960, 250, 210)]),
    ("c5", 7): dict(kind="photo", photo=PASTEUR2, move="out"),
    ("c5", 8): dict(kind="photo", photo=LEEUW, move="in"),
    ("c5", 9): dict(kind="duo", mood_E="shock", props=[("1f9a0", "بتتحرك", 960, 250, 200)]),
    ("c5", 12): dict(kind="duo", mood_P="smug", props=[("1f52c", "ميكروب", 960, 250, 210)]),
    ("c5", 13): dict(kind="number", text="١٨٨٣", on="ألف", photo=ALEX),
    ("c5", 14): dict(kind="photo", photo=ALEX, move="in"),
    ("c5", 15): dict(kind="duo", mood_P="smug", props=[("1f9a0", "الميكروب", 960, 250, 200)]),
    ("c5", 18): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f9fc", "تغسل", 860, 250, 170), ("1f4a7", "وتنضف", 1060, 250, 170)]),
    ("c6", 0): dict(kind="duo", mood_P="smug", props=[("1f489", "التطعيم", 960, 250, 210)]),
    ("c6", 1): dict(kind="number", text="١٧٩٦", on="ألف", photo=MILKMAID),
    ("c6", 3): dict(kind="photo", photo=MILKMAID, move="in"),
    ("c6", 5): dict(kind="duo", mood_E="shock", props=[("1f6e1", "حماهم", 960, 250, 200)]),
    ("c6", 8): dict(kind="duo", mood_E="shock", props=[("1f404", "البقرة", 960, 250, 220)]),
    ("c6", 9): dict(kind="duo", mood_P="smug", props=[("1f482", "الجيش", 960, 250, 210)]),
    ("c6", 11): dict(kind="duo", mood_E="happy", props=[("26bd", "ماتش", 960, 250, 210)]),
    ("c6", 13): dict(kind="duo", mood_E="cry", props=[("1f489", "حقن", 960, 250, 200)]),
    ("c6", 14): dict(kind="duo", mood_P="smug", props=[("1f4aa", "تمرين", 960, 250, 200)]),
    ("c7", 5): dict(kind="number", text="مئات الملايين", on="مئات"),
    ("c7", 6): dict(kind="duo", mood_E="shock", arms_E="up"),
    ("c7", 7): dict(kind="photo", photo=EARTH, move="in"),
    ("c7", 8): dict(kind="duo", mood_P="smug", props=[("1f3d8", "القرى", 960, 250, 210)]),
    ("c7", 10): dict(kind="number", text="١٩٧٧", on="ألف"),
    ("c7", 11): dict(kind="number", text="١٩٨٠", on="ألف", photo=EARTH),
    ("c7", 12): dict(kind="number", text="٠", on="زيرو"),
    ("c7", 14): dict(kind="duo", mood_E="happy", arms_E="cheer"),
    ("end", 0): dict(kind="duo", set="bedroom", mood_P="smug", props=[("1f321", "تسخني", 960, 250, 210)]),
    ("end", 2): dict(kind="duo", mood_P="smug", props=[("1f468_200d_2695_fe0f", "للدكتور", 960, 250, 220)]),
    ("end", 3): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f4aa", "بطل", 960, 250, 210)]),
    ("c8", 2): dict(kind="duo", set="bedroom", mood_P="smug", props=[("270b", "إيدهم", 960, 250, 200)]),
    ("c8", 3): dict(kind="duo", set="bedroom", mood_E="happy", props=[("1f469", "ماما", 960, 250, 210)]),
    ("c8", 4): dict(kind="duo", mood_P="smug", props=[("1f321", "ترمومتر", 960, 250, 220)]),
    ("c8", 6): dict(kind="duo", mood_E="disgust", props=[("23f3", "بزهق", 960, 250, 200)]),
    ("c8", 7): dict(kind="number", text="≈ ٢٥٬٠٠٠ عيان", on="وعشرين"),
    ("c8", 8): dict(kind="number", text="+١ مليون قراية", on="مليون"),
    ("c8", 10): dict(kind="number", text="٣٧°", on="سبعة"),
    ("c8", 13): dict(kind="number", text="≈ ٣٦٫٦°", on="ستة"),
    ("c8", 14): dict(kind="duo", mood_E="shock", props=[("1f976", "أبرد", 960, 250, 200)]),
    ("c8", 16): dict(kind="duo", mood_P="smug", props=[("1f305", "الصبح", 860, 230, 170), ("1f319", "بالليل", 1060, 230, 170)]),
    ("c8", 21): dict(kind="duo", set="desert", mood_P="smug", props=[("1f98e", "السحالي", 960, 260, 220)]),
    ("c8", 22): dict(kind="duo", set="desert", mood_P="smug", props=[("1f98e", "سحلية", 860, 260, 180), ("2600", "الدافي", 1080, 190, 170)]),
    ("c8", 24): dict(kind="duo", set="desert", mood_E="happy", arms_E="cheer", props=[("1f98e", "سحلية", 960, 260, 210)]),
    ("c8", 26): dict(kind="duo", mood_P="smug", props=[("1f41f", "السمك", 960, 250, 210)]),
    ("c8", 27): dict(kind="duo", mood_E="shock", props=[("2694", "سلاح", 960, 250, 210)]),
    ("c8", 31): dict(kind="duo", mood_P="smug", props=[("1f6e1", "حرب", 960, 250, 210)]),
}

PHOTO_POOL = [PASTEUR, PASTEUR2, LEEUW, MICRO, MILKMAID, ALEX, EARTH]
