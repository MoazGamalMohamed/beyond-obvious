# -*- coding: utf-8 -*-
"""FS-F11 — Fi Sabil long-form film 11: «مين اللي قرر إن اليوم أربعة وعشرين ساعة؟» (Fri Mar 26 2027, 17:00Z).

Same format as FS-F01.

Facts (checked; rounded on screen):
- Ancient Egypt divided the night into 12 hours using the decans: 36 star groups that rise in turn through the year,
  12 of them marking the hours of a night (star clocks on Middle Kingdom coffin lids; astronomical ceiling of
  Senenmut's tomb, about 1470 BC). Daylight was divided into 10 hours plus 2 twilight hours = 12, measured with
  shadow clocks. 12 + 12 = 24.
- Egyptian shadow clocks (a bar with marks and a raised crosspiece) date from about the 15th century BC.
- The oldest surviving water clock (clepsydra) is from Karnak, the reign of Amenhotep III (about 1400 BC): a stone
  vessel with a small hole near the bottom and hour marks inside (Egyptian Museum, Cairo).
- 60 minutes and 60 seconds come from Babylonian base-60 (sexagesimal) counting, passed on through Greek astronomers
  (Hipparchus, Ptolemy). 60 divides evenly by 2, 3, 4, 5, 6, 10, 12, 15, 20, 30.
- For most of history hours were "seasonal": a twelfth of daylight, longer in summer than in winter. Equal hours
  spread with mechanical clocks in Europe in the 14th century. Al-Jazari's water clocks (1206) are famous designs.
- The solar day is 24 h; the Earth's true rotation relative to the stars (sidereal day) is about 23 h 56 min; the
  extra ~4 minutes is because the Earth also moves along its orbit.
- Tidal friction from the Moon slows the Earth: the day lengthens by about 1.7-2.3 milliseconds per century; at the
  end of the dinosaur era (about 70 million years ago) a day was roughly half an hour shorter (fossil shell growth
  rings, de Winter et al. 2020: about 372 days a year).
- 1884 International Meridian Conference (Washington): Greenwich chosen as the prime meridian; time zones followed.
- Since 1967 the second is defined by the caesium-133 atom: 9,192,631,770 oscillations. Atomic clocks keep GPS working
  (a timing error of one millionth of a second = about 300 m of position error).
"""

TITLE = "مين اللي قرر إن اليوم أربعة وعشرين ساعة؟"
SLOT = "2027-03-26T17:00:00Z"   # US DST from Mar 14 2027: 12 PM Chicago = 17:00Z
NEXT = "عندك سؤال محيّرك؟ اكتبه تحت!"   # last film of the set: no promise (moaz Dec 30: no new long films)
COMMENT = "لو اليوم كان خمسة وعشرين ساعة… كنت هتعمل إيه بالساعة الزيادة؟ 👇"
NUDGE = "تابعنا… كل يوم حاجة جديدة"

CHAPTERS = [
    ("cold", ""),
    ("c1", "النجوم اللي بتعد الليل"),
    ("c2", "ساعة الضل"),
    ("c3", "ساعة المَيَّة في الكرنك"),
    ("c4", "ستين بتاعة بابل"),
    ("c5", "ساعات بتمط"),
    ("c6", "اليوم بيطول"),
    ("c7", "الذرة بقت الساعة"),
    ("c8", "الساعة اللي جواكي"),
    ("end", ""),
]

SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "E", "ليه اليوم أربعة وعشرين ساعة؟ ليه مش عشرة؟ أسهل في الحساب!", "clock"),
    ("cold", "P", "سؤال حلو… والإجابة هتفاجئِك.", ""),
    ("cold", "P", "الأربعة وعشرين دول… أصلهم من مصر.", "ancient Egypt"),
    ("cold", "E", "من مصر؟! إحنا اللي عملنا الساعات؟", "Mariam proud"),
    ("cold", "P", "المصريين القدام قسموا الليل اتناشر… والنهار اتناشر.", "number 12 + 12"),
    ("cold", "P", "والدقيقة والثانية جم من حتة تانية خالص.", ""),
    ("cold", "E", "طب احكيلي الحكاية من أولها!", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "زمان مكانش فيه ساعات في إيد حد.", "no watches"),
    ("c1", "P", "بالنهار عندِك الشمس… بس بالليل؟", "night sky"),
    ("c1", "E", "بالليل ينام وخلاص!", ""),
    ("c1", "P", "بس الكهنة في المعابد كان لازم يعرفوا الوقت بالليل… عشان الصلوات.", "temple at night"),
    ("c1", "P", "فبصوا للسما… ولاحظوا إن فيه مجموعات نجوم بتطلع ورا بعض.", "stars rising"),
    ("c1", "P", "واحدة تطلع… وبعد شوية اللي بعدها… وكده طول الليل.", ""),
    ("c1", "E", "زي الطابور!", ""),
    ("c1", "P", "وكل عشر أيام تقريبًا… مجموعة جديدة تبدأ الليل.", ""),
    ("c1", "E", "يعني النجوم بتغير الشيفت!", ""),
    ("c1", "P", "طابور نجوم… وكانوا عاملين منه ستة وتلاتين مجموعة على السنة كلها.", "number 36"),
    ("c1", "P", "وفي الليلة الواحدة… كانوا بيعدوا اتناشر مجموعة منهم.", "number 12"),
    ("c1", "P", "يبقى الليل اتناشر ساعة.", "12 night hours"),
    ("c1", "E", "يعني الساعة كانت نجمة!", "star"),
    ("c1", "P", "بالظبط… ورسموا الجدول ده على أغطية توابيت… وعلى سقف مقابر.", "astronomical ceiling"),
    ("c1", "P", "وفيه سقف مشهور في مقبرة سننموت… من حوالي تلات آلاف وخمسمية سنة.", "Senenmut ceiling"),
    ("c1", "E", "سقف عليه نتيجة نجوم! ده أحلى من سقف أوضتي!", ""),
    # ---------------- 2 ----------------
    ("c2", "P", "طب والنهار؟ النهار ليه الشمس.", "sun"),
    ("c2", "P", "والشمس بتعمل ضل… والضل بيتحرك.", "moving shadow"),
    ("c2", "P", "الصبح طويل… الضهر قصير… وبعد العصر يطول تاني.", "shadow lengths"),
    ("c2", "E", "عشان كده ضلي بيبقى عملاق الصبح!", "long shadow"),
    ("c2", "P", "فالمصريين عملوا ساعة ضل… حتة خشب أو حجر عليها علامات.", "shadow clock"),
    ("c2", "P", "والضل يمشي على العلامات… وكل علامة ساعة.", ""),
    ("c2", "P", "قسموا النهار عشر ساعات… وزودوا ساعتين للفجر والمغرب.", "number 10 + 2"),
    ("c2", "E", "يعني برضه اتناشر!", "number 12"),
    ("c2", "P", "اتناشر بالنهار… واتناشر بالليل…", ""),
    ("c2", "E", "أربعة وعشرين!", "number 24"),
    ("c2", "P", "هي دي… والفكرة فضلت معانا لحد النهارده.", "modern clock"),
    ("c2", "E", "طب وليه مش عشرة؟", ""),
    ("c2", "P", "مفيش حد متأكد… بس الاتناشر بتتقسم على اتنين وتلاتة وأربعة وستة.", "12 divisions"),
    ("c2", "P", "يعني سهلة في التقسيم… نص وتلت وربع.", "pizza slices"),
    # ---------------- 3 ----------------
    ("c3", "E", "طب لو الدنيا غيمت؟ أو في الليل والنجوم مش باينة؟", "clouds"),
    ("c3", "P", "هنا المصريين اخترعوا حاجة أشطر… ساعة المَيَّة.", "water clock"),
    ("c3", "P", "إناء كبير من الحجر… وتحت فيه خرم صغير.", "stone vessel"),
    ("c3", "P", "المَيَّة تنزل منه شوية شوية… بِنَفْس السرعة تقريبًا.", "dripping water"),
    ("c3", "P", "ومن جوه عليه علامات… كل ما المَيَّة توطى… تعرفي الوقت اللي فات.", "marks inside"),
    ("c3", "E", "زي الساعة الرملية… بس بالمَيَّة!", "hourglass"),
    ("c3", "P", "بس المَيَّة بتنزل أسرع لما الإناء مليان… وأبطأ لما يفضى.", ""),
    ("c3", "P", "فعملوا الإناء واسع من فوق وضيق من تحت… عشان يعوضوا الفرق.", "sloped vessel"),
    ("c3", "E", "يا سلام! هندسة من تلات آلاف سنة!", ""),
    ("c3", "P", "بالظبط… وأقدم ساعة مَيَّة لقيناها… من معبد الكرنك في الأقصر.", "Karnak"),
    ("c3", "P", "من أيام المَلِك أمنحتب التالت… من أكتر من تلات آلاف سنة.", "number 3,400 years"),
    ("c3", "E", "ولسه موجودة؟!", ""),
    ("c3", "P", "موجودة في المتحف المصري في القاهرة.", "Egyptian Museum"),
    ("c3", "E", "يعني المصريين كانوا ساعاتية من أربع تلاف سنة!", "watchmaker"),
    # ---------------- 4 ----------------
    ("c4", "E", "طب والستين دقيقة؟ مين عملها؟", ""),
    ("c4", "P", "دي جاية من بابل… في العراق.", "Babylon"),
    ("c4", "P", "البابليين كانوا بيعدوا بالستين… مش بالعشرة زينا.", "number 60"),
    ("c4", "E", "بالستين؟! ده أنا بعدّ على صوابعي العشرة بالعافية!", "fingers"),
    ("c4", "P", "فيه طريقة بيقولوا إنهم ممكن يكونوا عدوا بيها على الصوابع…", "counting on fingers"),
    ("c4", "P", "بالإبهام على عُقَل الصوابع التانية… توصل لحد اتناشر بإيد واحدة.", "finger joints"),
    ("c4", "P", "وبالإيد التانية تعد خمس مرات… خمسة في اتناشر… ستين.", "5 x 12 = 60"),
    ("c4", "E", "يا سلام! جربتها… طلعت!", "Mariam counting"),
    ("c4", "P", "والستين حلوة… بتتقسم على اتنين وتلاتة وأربعة وخمسة وستة وعشرة.", "60 divisions"),
    ("c4", "P", "والفلكيين اليونانيين أخدوها… وقسموا الساعة ستين حتة… والحتة ستين.", "minute and second"),
    ("c4", "E", "الدقيقة… والثانية!", ""),
    ("c4", "P", "وكمان الدايرة… تلتمية وستين درجة… من نَفْس الحكاية.", "number 360"),
    # ---------------- 5 ----------------
    ("c5", "P", "بس فيه سر غريب… الساعة زمان مكانتش ثابتة.", ""),
    ("c5", "E", "إزاي يعني مش ثابتة؟", ""),
    ("c5", "P", "النهار كان دايمًا اتناشر ساعة… صيف أو شتا.", ""),
    ("c5", "P", "بس نهار الصيف أطول من نهار الشتا.", "summer and winter days"),
    ("c5", "P", "فساعة الصيف كانت أطول… وساعة الشتا أقصر.", "stretchy hour"),
    ("c5", "E", "ساعة بتمط؟! زي اللبان!", "chewing gum"),
    ("c5", "P", "بالظبط… والناس كانت عايشة كده عادي آلاف السنين.", ""),
    ("c5", "P", "لحد ما في أوروبا من حوالي سبعمية سنة… انتشرت الساعات الميكانيكية.", "mechanical clock"),
    ("c5", "P", "تروس وأتقال… بتلف بِنَفْس السرعة طول الوقت.", "gears"),
    ("c5", "P", "فبقت الساعة ثابتة… صيف وشتا.", ""),
    ("c5", "E", "طب والعرب؟ كان عندهم ساعات؟", ""),
    ("c5", "P", "طبعًا… مهندس اسمه الجزري… رسم ساعات مَيَّة عجيبة.", "al-Jazari design"),
    ("c5", "P", "فيها عرايس بتتحرك… وطبول بتضرب كل ساعة.", "automata"),
    ("c5", "E", "ساعة فيها مسرح عرايس!", ""),
    # ---------------- 6 ----------------
    ("c6", "P", "سؤال بقى: الأرض بتلف حوالين نَفْسَها في أربعة وعشرين ساعة… صح؟", "Earth spinning"),
    ("c6", "E", "أكيد! ما هو ده اليوم!", ""),
    ("c6", "P", "لأ… لفة الأرض بالنسبة للنجوم… حوالي تلاتة وعشرين ساعة وستة وخمسين دقيقة.", "number 23 h 56 min"),
    ("c6", "E", "أمال الأربع دقايق الزيادة دول منين؟", ""),
    ("c6", "P", "عشان الأرض كمان ماشية حوالين الشمس.", "orbit"),
    ("c6", "P", "فلازم تلف حتة زيادة صغيرة… عشان الشمس ترجع لِنَفْس المكان في السما.", "extra turn"),
    ("c6", "E", "يعني اليوم بتاع الشمس… أطول من لفة الأرض!", ""),
    ("c6", "P", "بالظبط… والأغرب… إن اليوم بيطول.", "lengthening day"),
    ("c6", "P", "القمر بيشد مَيَّة البحار… والاحتكاك ده بيفرمل الأرض شوية شوية.", "tides"),
    ("c6", "P", "اليوم بيزيد حوالي اتنين من الألف من الثانية… كل مِيَّة سنة.", "number 2 ms / century"),
    ("c6", "E", "ده ولا حاجة!", ""),
    ("c6", "P", "على مدى ملايين السنين… تفرق.", ""),
    ("c6", "P", "أيام الديناصورات… اليوم كان أقصر بحوالي نص ساعة.", "dinosaur"),
    ("c6", "P", "والسنة كانت حوالي تلتمية واتنين وسبعين يوم.", "number 372 days"),
    ("c6", "E", "يعني الديناصور كان عنده أيام أكتر في السنة… بس أقصر!", ""),
    ("c6", "P", "وعشان الأرض مش منتظمة أوي… العلماء ساعات كانوا بيزودوا الثانية الكبيسة.", "leap second"),
    ("c6", "E", "زي السنة الكبيسة… بس صغيرة خالص!", ""),
    # ---------------- 7 ----------------
    ("c7", "P", "والنهارده… مبقيناش نعتمد على الشمس ولا على الأرض في الثانية.", ""),
    ("c7", "P", "من سنة ألف تسعمية وسبعة وستين… الثانية بتتحسب بالذرة.", "number 1967"),
    ("c7", "E", "بالذرة؟! الذرة بتعد؟", "atom"),
    ("c7", "P", "ذرة اسمها السيزيوم… بتتذبذب بسرعة ثابتة أوي.", "caesium"),
    ("c7", "P", "والثانية بقت… حوالي تسعة مليار ومِيَّة واتنين وتسعين مليون ذبذبة.", "number 9,192,631,770"),
    ("c7", "E", "ده رقم تليفون؟!", "phone"),
    ("c7", "P", "لأ… ده أدق رقم في الدنيا.", ""),
    ("c7", "P", "والساعات الذرية دي… هي اللي بتخلي الخريطة اللي في موبايلِك تعرف إنتي فين.", "GPS satellite"),
    ("c7", "P", "لو الساعة غلطت جزء من مليون من الثانية… مكانك يغلط حوالي تلتمية متر.", "number 300 m"),
    ("c7", "E", "يعني لو الساعة غلطت… أتوه!", "lost on a map"),
    ("c7", "P", "وفي سنة ألف تمنمية وأربعة وتمانين… بقى خط جرينتش هو البداية.", "Greenwich"),
    ("c7", "P", "وبقت الأرض مناطق… كل منطقة ليها ساعة.", "time zones"),
    ("c7", "E", "عشان كده الساعة عندنا غير الساعة في أمريكا!", ""),
    ("c8", "E", "طب وأنا؟ جوايا ساعة؟", ""),
    ("c8", "P", "جواكي ساعة… ومن غير بطارية.", "clock"),
    ("c8", "P", "من حوالي تلتمية سنة… عالم فرنساوي لاحظ نبات بيفتح ورقه بالنهار… ويقفله بالليل.", "plant"),
    ("c8", "P", "فحطه في دولاب ضلمة خالص… عشان يشوف هيعمل إيه.", "dark cupboard"),
    ("c8", "E", "وقفل ورقه على طول؟", ""),
    ("c8", "P", "لأ! فضل يفتح ويقفل في مواعيده… وهو في الضلمة!", ""),
    ("c8", "E", "يعني النبات عارف الساعة… من غير شمس؟!", ""),
    ("c8", "P", "عارفها… عشان جواه ساعة.", ""),
    ("c8", "P", "وإنتي كمان… كل خلية في جسمِك فيها ساعة صغيرة.", "cells"),
    ("c8", "P", "وفي مخِك ساعة كبيرة… حتة صغيرة جنب أعصاب النظر.", "brain"),
    ("c8", "P", "ولما تشوفي نور الصبح… الساعة دي تتظبط.", "sunrise"),
    ("c8", "E", "يعني الشمس هي اللي بتظبط ساعتي!", ""),
    ("c8", "P", "أيوة… وعالم فرنساوي اسمه ميشيل سيفر… عمل حاجة مجنونة.", ""),
    ("c8", "P", "سنة ألف تسعمية واتنين وستين… نزل يعيش في كهف تحت الأرض… شهرين.", "cave, number 1962"),
    ("c8", "P", "من غير ساعة… ولا شمس… ولا حد يقوله الوقت.", ""),
    ("c8", "E", "شهرين في الضلمة؟! أنا أخاف!", ""),
    ("c8", "P", "ولما طلع… كان فاكر إن الوقت أقل بكتير… حوالي خمسة وعشرين يوم أقل.", "number 25 days"),
    ("c8", "E", "ضاع منه شهر تقريبًا… وهو مش واخد باله!", ""),
    ("c8", "P", "بس جسمه كان لسه ماشي في دورة قريبة من يوم كامل… بيصحى وينام بانتظام.", ""),
    ("c8", "P", "ومن حوالي عشر سنين… تلات علماء أمريكان خدوا جايزة نوبل… عشان عرفوا الجينات اللي ورا الساعة دي.", "Nobel, number 2017"),
    ("c8", "P", "واشتغلوا على دبانة الفاكهة الصغيرة!", "fly"),
    ("c8", "E", "دبانة خدت نوبل؟!", ""),
    ("c8", "P", "الدبانة ساعدت… والعلماء خدوها.", ""),
    ("c8", "P", "وحتى الطيور اللي بتهاجر… جواها ساعة، ومعاها الشمس، عشان تعرف الاتجاه.", "migrating birds"),
    ("c8", "E", "يعني الطيور بتبص في الساعة والشمس مع بعض!", ""),
    ("c8", "P", "بالظبط… ومن غير ما حد يعلمها.", ""),
    ("c8", "P", "وعشان كده لما تسافري بالطيارة لبلد بعيدة… تحسي إنِّك تايهة ونعسانة.", "plane"),
    ("c8", "P", "ساعة جسمِك لسه على مصر… والشمس هناك على ساعة تانية.", ""),
    ("c8", "E", "يعني جسمي لسه في البيت… وأنا في أمريكا!", ""),
    ("c8", "P", "أيوة… ومحتاج كام يوم عشان يتظبط على الشمس الجديدة.", ""),
    ("c8", "P", "وحرارة جسمِك نَفْسَها ماشية على الساعة دي… أوطى حاجة قبل الفجر بشوية.", "thermometer"),
    ("c8", "P", "وعشان كده النور القوي بالليل… زي الشاشات قبل النوم… بيلخبط الساعة.", "phone at night"),
    ("c8", "E", "يعني الشاشة هي اللي بتلخبط ساعتي… مش أنا اللي كسلانة!", ""),
    ("c8", "P", "جزء من الحكاية… أيوة.", ""),
    # ---------------- end ----------------
    ("end", "E", "يعني الأربعة وعشرين ساعة…", "clock"),
    ("end", "P", "اتناشر نجمة مصرية بالليل… واتناشر ضل بالنهار.", "stars and shadow"),
    ("end", "P", "والستين من بابل… والثانية من ذرة.", ""),
    ("end", "E", "وأنا كل ده بقول: خمس دقايق كمان وأصحى!", "Mariam sleeping"),
]

# ---------------------------------------------------------------- pictures (Met Open Access CC0 + NASA public domain)
CEILING = "MET:549070"     # star-clock ceiling painting, tomb chapel of Senenmut (Thebes)
SHADOW = "MET:576278"      # ancient Egyptian shadow clock
WATERCLK = "MET:572126"    # ancient Egyptian water clock with a baboon
WATERHOLE = "MET:572126#hole"   # ... the small hole the water leaves by
JAZARI = "MET:451402"      # al-Jazari's "Elephant Clock", manuscript page
JAZARI2 = "MET:451302"     # al-Jazari's "Water Clock of the Peacocks", manuscript page
TABLET = "MET:321878"      # Babylonian cuneiform school tablet
GEARS = "MET:238025"       # early mechanical clock movement (gears and weights)
ATOMIC = "NASA:PIA24573"   # NASA's Deep Space Atomic Clock
MOONSET = "NASA:sts070-701-070"   # the Moon over the Earth's edge from the shuttle
EARTHRISE = "NASA:as11-44-6552"   # the Earth rising over the Moon (Apollo 11)

TITLE_PHOTO = CEILING
MUSIC = ["Investigations"]

VIS = {
    ("cold", 0): dict(kind="duo", mood_E="disgust", props=[("1f55b", "ساعة", 960, 250, 210)]),
    ("cold", 2): dict(kind="photo", photo=CEILING, move="in"),
    ("cold", 3): dict(kind="duo", mood_E="happy", arms_E="cheer"),
    ("cold", 4): dict(kind="number", text="١٢ + ١٢", on="اتناشر", photo=CEILING),
    ("cold", 5): dict(kind="photo", photo=TABLET, move="in"),
    ("cold", 6): dict(kind="photo", photo=SHADOW, move="in"),
    ("c1", 0): dict(kind="duo", mood_P="smug", props=[("231a", "ساعات", 960, 250, 200)]),
    ("c1", 1): dict(kind="duo", set="night", mood_P="smug", props=[("2600", "الشمس", 860, 220, 170), ("1f319", "بالليل", 1060, 220, 170)]),
    ("c1", 2): dict(kind="duo", set="night", mood_E="smug", props=[("1f634", "ينام", 960, 250, 200)]),
    ("c1", 4): dict(kind="duo", set="night", mood_P="smug", props=[("2728", "نجوم", 960, 220, 220)]),
    ("c1", 6): dict(kind="duo", set="night", mood_E="happy", props=[("2b50", "الطابور", 960, 220, 200)]),
    ("c1", 9): dict(kind="number", text="٣٦ مجموعة نجوم", on="ستة", photo=CEILING),
    ("c1", 10): dict(kind="number", text="١٢ بالليل", on="اتناشر", photo=CEILING),
    ("c1", 11): dict(kind="duo", set="night", mood_P="smug", props=[("1f55b", "اتناشر", 960, 230, 200)]),
    ("c1", 12): dict(kind="duo", set="night", mood_E="happy", arms_E="cheer", props=[("2b50", "نجمة", 960, 220, 220)]),
    ("c1", 13): dict(kind="photo", photo=CEILING, move="right"),
    ("c1", 14): dict(kind="photo", photo=CEILING, move="in", focus=(0.45, 0.35)),
    ("c1", 15): dict(kind="duo", set="bedroom", mood_E="happy", props=[("2728", "سقف", 960, 220, 210)]),
    ("c2", 0): dict(kind="duo", set="desert", mood_P="smug", props=[("2600", "الشمس", 960, 200, 210)]),
    ("c2", 3): dict(kind="duo", set="desert", mood_E="happy", props=[("1f9cd", "عملاق", 960, 250, 210)]),
    ("c2", 4): dict(kind="photo", photo=SHADOW, move="in"),
    ("c2", 5): dict(kind="photo", photo=SHADOW, move="right"),
    ("c2", 6): dict(kind="number", text="١٠ + ٢", on="عشر", photo=SHADOW),
    ("c2", 7): dict(kind="number", text="١٢", on="اتناشر"),
    ("c2", 9): dict(kind="number", text="٢٤", on="وعشرين"),
    ("c2", 10): dict(kind="duo", mood_P="smug", props=[("1f570", "النهارده", 960, 250, 210)]),
    ("c2", 13): dict(kind="duo", mood_P="smug", props=[("1f355", "نص", 960, 250, 210)]),
    ("c3", 0): dict(kind="duo", set="night", mood_E="shock", props=[("2601", "غيمت", 960, 220, 220)]),
    ("c3", 1): dict(kind="photo", photo=WATERCLK, move="in"),
    ("c3", 2): dict(kind="photo", photo=WATERHOLE, move="out"),
    ("c3", 3): dict(kind="duo", mood_P="smug", props=[("1f4a7", "المَيَّة", 960, 250, 200)]),
    ("c3", 5): dict(kind="duo", mood_E="happy", props=[("23f3", "الرملية", 960, 250, 210)]),
    ("c3", 7): dict(kind="duo", mood_P="smug", props=[("1f3fa", "الإناء", 960, 250, 210)]),
    ("c3", 8): dict(kind="number", text="+٣٠٠٠ سنة", on="آلاف"),
    ("c3", 10): dict(kind="number", text="≈ ٣٤٠٠ سنة", on="آلاف"),
    ("c3", 12): dict(kind="duo", mood_P="smug", props=[("1f3db", "المتحف", 960, 250, 210)]),
    ("c3", 13): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f570", "ساعاتية", 960, 250, 210)]),
    ("c4", 1): dict(kind="photo", photo=TABLET, move="in"),
    ("c4", 2): dict(kind="number", text="٦٠", on="بالستين", photo=TABLET),
    ("c4", 3): dict(kind="duo", mood_E="dizzy", props=[("1f590", "صوابعي", 960, 250, 210)]),
    ("c4", 5): dict(kind="number", text="١٢", on="اتناشر"),
    ("c4", 6): dict(kind="number", text="٥ × ١٢ = ٦٠", on="ستين"),
    ("c4", 7): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f590", "جربتها", 960, 250, 210)]),
    ("c4", 9): dict(kind="number", text="الساعة ٦٠ دقيقة… والدقيقة ٦٠", on="ستين"),
    ("c4", 11): dict(kind="number", text="٣٦٠°", on="تلتمية"),
    ("c5", 3): dict(kind="duo", mood_P="smug", props=[("2600", "الصيف", 860, 250, 170), ("2744", "الشتا", 1060, 250, 170)]),
    ("c5", 5): dict(kind="duo", mood_E="happy", props=[("1fae7", "اللبان", 960, 250, 200)]),
    ("c5", 7): dict(kind="photo", photo=GEARS, move="in"),
    ("c5", 8): dict(kind="photo", photo=GEARS, move="out", focus=(0.5, 0.45)),
    ("c5", 11): dict(kind="photo", photo=JAZARI, move="in"),
    ("c5", 12): dict(kind="photo", photo=JAZARI2, move="in"),
    ("c5", 13): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f3ad", "مسرح", 960, 250, 210)]),
    ("c6", 1): dict(kind="duo", mood_E="smug", props=[("1f30d", "اليوم", 960, 250, 210)]),
    ("c6", 2): dict(kind="number", text="٢٣ ساعة و٥٦ دقيقة", on="وعشرين"),
    ("c6", 4): dict(kind="photo", photo=EARTHRISE, move="in"),
    ("c6", 7): dict(kind="photo", photo=MOONSET, move="in"),
    ("c6", 8): dict(kind="duo", mood_P="smug", props=[("1f315", "القمر", 860, 220, 170), ("1f30a", "البحار", 1060, 250, 170)]),
    ("c6", 9): dict(kind="number", text="≈ ٢ من الألف من الثانية", on="الألف"),
    ("c6", 12): dict(kind="duo", mood_P="smug", props=[("1f996", "الديناصورات", 960, 250, 220)]),
    ("c6", 13): dict(kind="number", text="≈ ٣٧٢ يوم", on="تلتمية"),
    ("c6", 14): dict(kind="duo", mood_E="shock", props=[("1f995", "الديناصور", 960, 250, 210)]),
    ("c6", 16): dict(kind="duo", mood_E="happy", props=[("1f4c5", "الكبيسة", 960, 250, 200)]),
    ("c7", 1): dict(kind="number", text="١٩٦٧", on="ألف"),
    ("c7", 2): dict(kind="duo", mood_E="shock", props=[("269b", "بالذرة", 960, 250, 210)]),
    ("c7", 3): dict(kind="photo", photo=ATOMIC, move="in"),
    ("c7", 4): dict(kind="number", text="٩٬١٩٢٬٦٣١٬٧٧٠", on="مليار"),
    ("c7", 5): dict(kind="duo", mood_E="happy", props=[("1f4f1", "تليفون", 960, 250, 200)]),
    ("c7", 7): dict(kind="duo", mood_P="smug", props=[("1f6f0", "الساعات", 960, 250, 210)]),
    ("c7", 9): dict(kind="duo", mood_E="shock", props=[("1f5fa", "أتوه", 960, 250, 210)]),
    ("c7", 10): dict(kind="number", text="١٨٨٤", on="ألف"),
    ("c7", 11): dict(kind="duo", mood_P="smug", props=[("1f310", "مناطق", 960, 250, 210)]),
    ("c7", 12): dict(kind="duo", mood_E="happy", props=[("1f30e", "أمريكا", 960, 250, 210)]),
    ("end", 0): dict(kind="duo", mood_E="smug", props=[("1f570", "ساعة", 960, 250, 210)]),
    ("end", 1): dict(kind="photo", photo=CEILING, move="in"),
    ("end", 2): dict(kind="photo", photo=TABLET, move="out"),
    ("end", 3): dict(kind="duo", set="bedroom", mood_E="happy", props=[("23f0", "وأصحى", 960, 250, 210)]),
    ("c8", 1): dict(kind="duo", mood_P="smug", props=[("23f0", "ساعة", 960, 250, 210)]),
    ("c8", 2): dict(kind="duo", mood_P="smug", props=[("1fab4", "نبات", 960, 250, 220)]),
    ("c8", 3): dict(kind="duo", set="night", mood_P="smug", props=[("1f6aa", "دولاب", 960, 250, 210)]),
    ("c8", 5): dict(kind="duo", set="night", mood_E="shock", props=[("1fab4", "يفتح", 960, 250, 220)]),
    ("c8", 8): dict(kind="duo", mood_P="smug", props=[("23f1", "خلية", 960, 250, 200)]),
    ("c8", 9): dict(kind="duo", mood_P="smug", props=[("1f9e0", "مخك", 960, 250, 220)]),
    ("c8", 10): dict(kind="duo", mood_P="smug", props=[("1f305", "الصبح", 960, 230, 220)]),
    ("c8", 13): dict(kind="number", text="١٩٦٢", on="ألف"),
    ("c8", 15): dict(kind="duo", set="night", mood_E="cry", props=[("1f526", "الضلمة", 960, 250, 200)]),
    ("c8", 16): dict(kind="number", text="≈ ٢٥ يوم ضاعوا", on="وعشرين"),
    ("c8", 19): dict(kind="number", text="٢٠١٧", on="سنين"),
    ("c8", 20): dict(kind="duo", mood_P="smug", props=[("1fab0", "دبانة", 960, 250, 200)]),
    ("c8", 21): dict(kind="duo", mood_E="shock", props=[("1f3c5", "نوبل", 960, 250, 210)]),
    ("c8", 23): dict(kind="duo", mood_P="smug", props=[("1f426", "الطيور", 860, 240, 170), ("2600", "الشمس", 1060, 200, 170)]),
    ("c8", 26): dict(kind="duo", mood_E="dizzy", props=[("2708", "بالطيارة", 960, 250, 210)]),
    ("c8", 28): dict(kind="duo", mood_E="dizzy", props=[("1f30e", "أمريكا", 960, 250, 210)]),
    ("c8", 30): dict(kind="duo", set="bedroom", mood_P="smug", props=[("1f321", "حرارة", 960, 250, 210)]),
    ("c8", 31): dict(kind="duo", set="bedroom", mood_P="smug", props=[("1f4f1", "الشاشات", 960, 250, 210)]),
    ("c8", 32): dict(kind="duo", set="bedroom", mood_E="smug", props=[("1f4f1", "الشاشة", 960, 250, 200)]),
}

PHOTO_POOL = [CEILING, SHADOW, WATERCLK, WATERHOLE, JAZARI, JAZARI2, TABLET, GEARS, ATOMIC, MOONSET, EARTHRISE]
