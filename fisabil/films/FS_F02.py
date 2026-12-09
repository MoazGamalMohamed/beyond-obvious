# -*- coding: utf-8 -*-
"""FS-F02 — Fi Sabil long-form film 2: «جسمك بيعمل إيه وإنت نايم؟» (Fri Jan 22 2027, 18:00Z, 8-9 min, 16:9).

Same format and sound-first line as FS-F01. Not repeated from the shorts: B25 (the falling jerk), B19 (waking before the
alarm) and A12 (no sleep at all) are left out on purpose.

Facts (checked; rounded on screen):
- About a third of life is spent asleep (~25 years of a 75-year life).
- Sleep runs in cycles of roughly 90 minutes, 4-6 a night: light sleep (N1, N2), deep slow-wave sleep (N3), REM.
  Deep sleep dominates the first half of the night, REM grows longer toward morning (AASM; Carskadon & Dement,
  Principles and Practice of Sleep Medicine).
- Core body temperature falls about 1 °C overnight, lowest in the early morning.
- The biggest growth-hormone pulse of the day comes soon after sleep onset, in slow-wave sleep (Van Cauter et al.).
- Smell does not wake people from deep sleep or REM, while a tone does (Carskadon & Herz, Sleep 2004) - one reason
  homes need smoke alarms. The sleeping brain still reacts to one's own name (Perrin et al. 1999; Blume et al. 2017).
- During sleep the hippocampus replays the day's activity and sleep after learning improves recall (Wilson &
  McNaughton, Science 1994; Diekelmann & Born, Nat Rev Neurosci 2010).
- REM: the eyes move, the brain is about as active as awake, most vivid dreams; the body's muscles are switched off
  (REM atonia) except the eyes and breathing, so dreams are not acted out.
- Sleep paralysis: waking while the REM paralysis is still on; seconds to a few minutes; harmless; about 8% of people
  have it at least once (Sharpless & Barber, Sleep Med Rev 2011).
- Everyone dreams several times a night (REM adds up to roughly 1.5-2 hours); most dreams are forgotten within minutes
  of waking (Hobson; noradrenaline is low in REM).
- Glymphatic system: in sleeping mice the space between brain cells grew about 60% and waste such as beta-amyloid
  cleared about twice as fast (Xie et al., Science 2013, Nedergaard lab); in human deep sleep, waves of
  cerebrospinal fluid wash through the brain about every 20 seconds (Fultz et al., Science 2019).
"""

TITLE = "جسمك بيعمل إيه وإنت نايم؟"
SLOT = "2027-01-22T18:00:00Z"
NEXT = "الجمعة الجاية: سبع حاجات صدقناها طول عمرنا… وطلعت غلط"
COMMENT = "إنت بتفتكر أحلامك الصبح ولا بتنساها على طول؟ 👇"
# Growth pattern (moaz Dec 9, "whatever is best to get more attraction"): NO spoken subscribe line mid-film (it costs
# retention). On screen only: NUDGE right after the payoff (the last line), then the NEXT open loop; COMMENT is the
# pinned first comment (a question, never a link).
NUDGE = "تابعنا… فيلم جديد كل جمعة"

CHAPTERS = [
    ("cold", ""),
    ("c1", "تلت عمرك"),
    ("c2", "جسم بيبرد وبيكبر"),
    ("c3", "ودنك صاحية… ومناخيرك نايمة"),
    ("c4", "مخك بيذاكر"),
    ("c5", "الشلل اللي بيحميك"),
    ("c6", "الأحلام بتروح فين؟"),
    ("c7", "مخك بيستحمى"),
    ("end", ""),
]

SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "E", "أنا بنام عشان أرتاح… جسمي بيقفل خالص!", "Mariam in bed, lights off"),
    ("cold", "P", "بالعكس… وإنتي نايمة، جسمِك شغال وردية ليل.", "night-shift factory doodle"),
    ("cold", "P", "ومخك كل ليلة… بيغسل نَفْسُه!", "brain with bubbles"),
    ("cold", "E", "بيغسل نَفْسُه؟! بمَيَّة وصابون؟", "Mariam shocked"),
    ("cold", "P", "تقريبًا… وده واحد من سبع حاجات بتحصل وإنتي نايمة.", "number 7"),
    ("cold", "E", "طب احكيلي… بس متخلينيش أنام!", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "إنتي هتقضي حوالي تلت عمرِك نايمة.", "pie chart 1/3"),
    ("c1", "E", "تلت عمري؟! يعني كام سنة؟", ""),
    ("c1", "P", "لو عشتي خمسة وسبعين سنة… حوالي خمسة وعشرين سنة نوم!", "number 25 years"),
    ("c1", "E", "خمسة وعشرين سنة على المخدة؟!", "Mariam hugging a pillow"),
    ("c1", "P", "والنوم مش حتة واحدة… ده دورات.", "sleep cycle wheel"),
    ("c1", "P", "كل دورة حوالي ساعة ونص.", "number 90 minutes"),
    ("c1", "P", "وبتلفي حوالي أربع أو خمس دورات في الليلة.", "hypnogram"),
    ("c1", "P", "كل دورة فيها نوم خفيف… ونوم عميق… ونوم الأحلام.", "three colours on the hypnogram"),
    ("c1", "E", "زي حلقات المسلسل؟", "TV episodes doodle"),
    ("c1", "P", "بالظبط… والنوم العميق بيبقى أكتر في أول الليل.", "deep sleep bars early in the night"),
    ("c1", "P", "ونوم الأحلام بيطول كل ما نقرب من الصبح.", "REM bars toward morning"),
    ("c1", "E", "عشان كده بحلم أحلى أحلام قبل المنبه!", "alarm clock"),
    ("c1", "P", "وأول ما الدنيا تضلم… مخك بيطلع هرمون اسمه الميلاتونين.", "melatonin"),
    ("c1", "P", "ده اللي بيقولِك: يلا ننام.", ""),
    ("c1", "E", "طب والموبايل في الضلمة؟", ""),
    ("c1", "P", "نوره بيأخر الهرمون ده… فتلاقي نَفْسِك صاحية لحد الفجر.", "phone light at night"),
    ("c1", "E", "يعني الموبايل هو اللي بيسهرني… مش أنا!", ""),
    # ---------------- 2 ----------------
    ("c2", "P", "أول ما تنامي… حرارة جسمِك بتنزل.", "thermometer"),
    ("c2", "P", "بتقل حوالي درجة… وأقل حاجة بتبقى قرب الفجر.", "temperature curve, minimum at dawn"),
    ("c2", "P", "وقلبِك بيهدى… ونَفَسِك بيبطأ.", "heart rate slowing"),
    ("c2", "P", "وضغط الدم بيقل… كإن جسمِك واخد إجازة صغيرة.", ""),
    ("c2", "P", "وكليتِك بتقلل البول بالليل… عشان متصحيش كل شوية.", "kidneys"),
    ("c2", "E", "جسمي عامل حسابه في كل حاجة!", ""),
    ("c2", "E", "عشان كده بتلفف في البطانية؟", "Mariam wrapped in a blanket"),
    ("c2", "P", "يمكن… وفي النوم العميق بيحصل حاجة أغرب.", ""),
    ("c2", "P", "جسمِك بيطلع أكبر كمية في اليوم من هرمون النمو.", "growth hormone peak after sleep onset"),
    ("c2", "E", "يعني بكبر وأنا نايمة؟!", ""),
    ("c2", "P", "العيال بيكبروا أغلبهم وهما نايمين… والكبار بيصلحوا عضلاتهم.", "kids sleeping, height marks"),
    ("c2", "E", "يعني لو نمت كتير هبقى أطول من الباب؟", "Mariam stretching to the door frame"),
    ("c2", "P", "لأ… بس لو منمتيش كويس، الإصلاح ده مش هيكمل.", ""),
    # ---------------- 3 ----------------
    ("c3", "E", "طب لو حصلت حاجة وأنا نايمة… هحس؟", ""),
    ("c3", "P", "ودنِك نُص صاحية… بتسمع وإنتي نايمة.", "ear with sound waves"),
    ("c3", "P", "ولو حد نادى اسمِك… مخك بيرد أسرع من أي كلمة تانية.", "name in a speech bubble"),
    ("c3", "E", "عشان كده ماما بتصحيني باسمي!", "mum calling"),
    ("c3", "P", "بس مناخيرِك بقى… نايمة أكتر منك.", "nose sleeping"),
    ("c3", "P", "سنة ألفين وأربعة… علماء حطوا ريحة قوية جنب ناس نايمين.", "lab: smell next to a sleeper"),
    ("c3", "P", "ولا واحد صحي من النوم العميق!", "nobody wakes"),
    ("c3", "P", "لكن أول ما شغلوا صوت… صحيوا.", "a beep wakes them"),
    ("c3", "E", "يعني لو في ريحة دخان… مش هصحى؟!", "smoke"),
    ("c3", "P", "ممكن متصحيش… عشان كده جهاز إنذار الحريق بيصفر، مش بيطلع ريحة.", "smoke alarm"),
    ("c3", "P", "وفي حاجة أغرب… لما تنامي في مكان جديد أول ليلة.", "new room"),
    ("c3", "P", "نُص مخك بيفضل صاحي أكتر من النُّص التاني… كإنه حارس.", "half-brain guard"),
    ("c3", "E", "عشان كده مبعرفش أنام عند تيتة أول يوم!", ""),
    ("c3", "P", "زي الطيور اللي بتنام بنُص مخ… وعين مفتوحة.", "birds sleeping with one eye open"),
    # ---------------- 4 ----------------
    ("c4", "P", "ودلوقتي الجزء اللي هيعجبِك: مخك بيذاكر وإنتي نايمة.", "brain with a book"),
    ("c4", "E", "يعني أنام على الكتاب وخلاص؟", "Mariam asleep on a book"),
    ("c4", "P", "لأ… لازم تذاكري الأول.", ""),
    ("c4", "P", "بس بالليل… المخ بيعيد اللي حصل طول اليوم.", "replay of the day"),
    ("c4", "P", "العلماء شافوا ده في الفيران… نَفْس الخلايا بتشتغل تاني بنَفْس الترتيب.", "rat maze, neurons lighting in order"),
    ("c4", "P", "وكإنه بيحفظ اللي اتعلمتيه في مكان أأمن.", "files moved to a safe"),
    ("c4", "E", "يعني السهر ليلة الامتحان غلط؟", "exam paper"),
    ("c4", "P", "غلط أوي… اللي بينام بعد ما يذاكر، بيفتكر أكتر.", "chart: sleep vs no sleep"),
    ("c4", "P", "وفي تجربة… ناس لقوا حل لغز رياضة بعد ما ناموا، أكتر من ضعف اللي فضلوا صاحيين.", "Wagner 2004 insight"),
    ("c4", "E", "يعني الحل ممكن ييجي وأنا نايمة؟!", ""),
    ("c4", "P", "المخ بيرتب الحاجات… ويوصل بينها بطريقة جديدة.", ""),
    # ---------------- 5 ----------------
    ("c5", "P", "وبعدين بييجي نوم الأحلام.", "REM title"),
    ("c5", "P", "عينِك بتتحرك بسرعة تحت الجفن… ومخك شغال كإنِك صاحية.", "eyes moving under eyelids"),
    ("c5", "E", "طب لو حلمت إني بجري… رجلي هتجري؟", "Mariam running in a dream"),
    ("c5", "P", "لأ… عشان جسمِك بيعمل حاجة عبقرية.", ""),
    ("c5", "P", "بيقفل كل العضلات تقريبًا… ماعدا العين والنَّفَس.", "muscles switched off"),
    ("c5", "P", "عشان متقوميش تجري أو تضربي حد وإنتي بتحلمي!", "Mariam kicking in her sleep, crossed out"),
    ("c5", "E", "يعني أنا كل ليلة… متكتفة؟!", ""),
    ("c5", "P", "في كل مرة بتحلمي فيها… وده اللي بيحميكي.", ""),
    ("c5", "P", "وفي نوم الأحلام… الجزء اللي بيحس بالمشاعر شغال جامد.", "amygdala lit"),
    ("c5", "P", "والجزء اللي بيفكر بالمنطق… هادي.", "prefrontal dim"),
    ("c5", "E", "عشان كده بحلم إني بطير… ومش بستغرب!", ""),
    ("c5", "P", "بالظبط… المخ مش بيسأل: إزاي ده حصل؟", ""),
    # ---------------- 6 ----------------
    ("c6", "P", "وساعات المخ يصحى… والجسم لسه مقفول.", "half awake"),
    ("c6", "P", "تفتحي عينِك… ومش قادرة تتحركي.", "eyes open, body frozen"),
    ("c6", "E", "ده حصلي مرة! كنت مرعوبة!", "Mariam scared"),
    ("c6", "P", "ده اسمه شلل النوم… وبيحصل لحوالي واحد من كل اتناشر.", "1 in 12"),
    ("c6", "P", "بيخلص في لحظات أو دقايق… ومش بيأذي.", "timer"),
    ("c6", "E", "طب والأحلام نَفْسها… بتروح فين الصبح؟", ""),
    ("c6", "P", "كلنا بنحلم كل ليلة… أكتر من مرة.", "dream bubbles"),
    ("c6", "P", "بس أغلب الأحلام بتتنسي في دقايق من ساعة ما نصحى.", "dream fading"),
    ("c6", "P", "لأن المخ في نوم الأحلام… مش بيسجل زي ما بيسجل وإنتي صاحية.", "record button off"),
    ("c6", "E", "طب لو عايزة أفتكر حلمي؟", ""),
    ("c6", "P", "حطي كشكول جنب السرير… واكتبيه أول ما تصحي.", "notebook by the bed"),
    ("c6", "P", "وحتى اللي اتولدوا مش بيشوفوا… بيحلموا بالأصوات والريحة واللمس.", "blind dreamers"),
    ("c6", "E", "يعني الحلم مش صورة بس!", ""),
    # ---------------- 7 ----------------
    ("c7", "P", "ودلوقتي أغرب حاجة… مخك بيستحمى.", "brain shower"),
    ("c7", "P", "طول اليوم، خلايا المخ بتشتغل… وبيتجمع حواليها زبالة.", "waste between brain cells"),
    ("c7", "P", "سنة ألفين وتلاتاشر… علماء كانوا بيراقبوا مخ الفيران وهي نايمة.", "mouse brain imaging"),
    ("c7", "P", "لقوا إن المسافة بين الخلايا بتوسع… حوالي ستين في المِيَّة!", "number 60%"),
    ("c7", "P", "والسايل اللي حوالين المخ بيدخل… ويغسل الزبالة دي.", "fluid flushing"),
    ("c7", "E", "يعني مخي بيعمل تنضيف كل ليلة؟!", ""),
    ("c7", "P", "وفي الناس كمان… شافوا موجات من السايل ده بتغسل المخ في النوم العميق.", "MRI waves, 2019"),
    ("c7", "P", "موجة ورا موجة… كل تلت دقيقة تقريبًا.", "number 20 s"),
    ("c7", "E", "عشان كده لما مبنامش… بحس إن دماغي مليانة!", "Mariam foggy"),
    ("c7", "P", "بالظبط… النوم مش راحة بس، ده صيانة.", "maintenance crew"),
    ("c7", "P", "ومن الزبالة دي… بروتين له علاقة بمرض الزهايمر.", "amyloid"),
    ("c7", "P", "وليلة واحدة من غير نوم… زودت البروتين ده في مخ الناس.", "2018 PET"),
    ("c7", "E", "يعني السهر بيسيب الزبالة جوه؟!", ""),
    ("c7", "P", "عشان كده الكبير محتاج من سبع لتسع ساعات نوم.", "7-9 hours"),
    # ---------------- ending ----------------
    ("end", "E", "يعني أنا وأنا نايمة… بكبر، وبذاكر، وبتنضف؟", ""),
    ("end", "P", "وبتحلمي… وجسمِك بيحرسِك.", ""),
    ("end", "E", "خلاص… من النهارده النوم ده شغلي!", "Mariam in bed"),
    ("end", "P", "وبكره الصبح لما تصحي… افتكري إن جسمِك كان شغال طول الليل عشانِك.", ""),
    ("end", "E", "تصبح على خير!", "lights off"),
]
