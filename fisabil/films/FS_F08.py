# -*- coding: utf-8 -*-
"""FS-F08 — Fi Sabil long-form film 8: «عينك بتشوف إزاي؟… وليه السما زرقا؟» (Fri Mar 5 2027, 18:00Z).

Same format as FS-F01.

Facts (checked; rounded on screen):
- Ibn al-Haytham (Alhazen, about 965-1040) wrote the Book of Optics (Kitab al-Manazir, about 1011-1021) in Cairo.
  He argued that sight happens when light from objects enters the eye (against the older idea that the eye sends
  out rays), tested ideas by experiment, and described the camera obscura (dark room with a small hole: an upside-down
  image). 2015 was the UN International Year of Light, which marked 1,000 years since his work.
- Light travels at about 300,000 km/s; sunlight takes about 8 min 20 s to reach Earth (about 150 million km).
- The cornea and lens focus light on the retina; the image is upside down, the brain turns it the right way up.
- The retina has about 120 million rods (dim light, no colour) and about 6 million cones (colour, three types:
  roughly red, green, blue sensitive).
- Each eye has a blind spot where the optic nerve leaves (no rods or cones); the brain fills the gap.
- Sunlight contains all colours (Newton's prism, 1666).
- Blue sky: Rayleigh scattering by air molecules grows as 1/wavelength^4, so blue (~450 nm) scatters about 5-6 times
  more than red (~700 nm). The sky is not violet mainly because sunlight has less violet, some is absorbed high up,
  and the eye is less sensitive to it.
- Red sunsets: near the horizon sunlight crosses much more air (up to ~40 times the overhead path), so most blue is
  scattered out of the direct beam and red/orange remain. On the Moon (no air) the sky is black by day.
"""

TITLE = "عينك بتشوف إزاي؟… وليه السما زرقا؟"
SLOT = "2027-03-05T18:00:00Z"
NEXT = "الجمعة الجاية: ليه جسمك بيسخن لما تتعب؟"
COMMENT = "إيه أحلى غروب شفته في حياتك؟ 👇"
NUDGE = "تابعنا… فيلم جديد كل جمعة"

CHAPTERS = [
    ("cold", ""),
    ("c1", "ابن الهيثم في القاهرة"),
    ("c2", "تمن دقايق من الشمس"),
    ("c3", "الصورة بالمقلوب"),
    ("c4", "عصيان ومخاريط"),
    ("c5", "النقطة العميا"),
    ("c6", "ليه السما زرقا؟"),
    ("c7", "ليه الغروب أحمر؟"),
    ("end", ""),
]

SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "P", "عمرك ما شفتي أي حاجة في حياتك.", "eye close-up"),
    ("cold", "E", "إيه الكلام ده؟! أنا شايفاك قدامي أهو!", "Mariam pointing"),
    ("cold", "P", "إنتي مش شايفاني أنا… إنتي شايفة نور خبط فيا ورجعلك.", "light rays"),
    ("cold", "E", "يعني أنا بشوف النور… مش الناس؟", ""),
    ("cold", "P", "بالظبط… ولو النور طفى… أنا هفضل موجود، بس إنتي مش هتشوفيني.", "lights off"),
    ("cold", "P", "والفكرة دي… اكتشفها عالم كان عايش في القاهرة من ألف سنة.", "number 1,000 years"),
    ("cold", "E", "في القاهرة؟! مين ده؟", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "اسمه ابن الهيثم.", "name card"),
    ("c1", "P", "اتعلم في البصرة في العراق… وبعدين جه مصر.", "map Basra - Cairo"),
    ("c1", "E", "يعني جه القاهرة من بعيد… عشان العِلْم!", ""),
    ("c1", "P", "وفي القاهرة… كتب كتاب اسمه كتاب المناظر.", "manuscript"),
    ("c1", "P", "كتاب عن النور… وإزاي العين بتشوف.", ""),
    ("c1", "E", "وقبله الناس كانت فاكرة إيه؟", ""),
    ("c1", "P", "ناس كتير كانت فاكرة إن العين بتطلع شعاع… زي الكشاف.", "eye beams"),
    ("c1", "P", "والشعاع ده يخبط في الحاجة… فنشوفها.", ""),
    ("c1", "E", "زي سوبرمان! عينه بتطلع ليزر!", "laser eyes"),
    ("c1", "P", "ابن الهيثم قال: لأ… النور هو اللي بييجي من الحاجة ويدخل العين.", "light into the eye"),
    ("c1", "P", "ومقالهاش وخلاص… عمل تجارب.", "experiment"),
    ("c1", "P", "أشهرها… الأوضة الضلمة.", "dark room"),
    ("c1", "P", "أوضة مقفولة كلها… وفيها خرم صغير في الحيطة.", "pinhole"),
    ("c1", "P", "النور اللي برا يدخل من الخرم… ويرسم صورة الشارع على الحيطة اللي قصاده.", "camera obscura image"),
    ("c1", "E", "صورة من غير كاميرا؟!", ""),
    ("c1", "P", "دي هي الكاميرا! حتى اسمها جاي من كده… كاميرا يعني أوضة.", "word camera"),
    ("c1", "P", "بس الصورة بتطلع… بالمقلوب.", "upside-down image"),
    ("c1", "E", "بالمقلوب؟! ليه؟", ""),
    ("c1", "P", "استني… هنرجعلها. الأول لازم نعرف النور بييجي منين.", ""),
    # ---------------- 2 ----------------
    ("c2", "P", "أغلب النور اللي حوالينا جاي من الشمس.", "sun"),
    ("c2", "P", "والشمس بعيدة عننا حوالي مِيَّة وخمسين مليون كيلو.", "number 150 million km"),
    ("c2", "E", "رقم كبير أوي… مش قادرة أتخيله!", ""),
    ("c2", "P", "النور أسرع حاجة في الدنيا… حوالي تلتمية ألف كيلو في الثانية.", "number 300,000 km/s"),
    ("c2", "P", "يعني يلف حوالين الأرض سبع مرات… في لحظة واحدة.", "Earth with 7 loops"),
    ("c2", "E", "سبع مرات؟! أنا لسه بفتح عيني!", ""),
    ("c2", "P", "ومع كده… نور الشمس بياخد حوالي تمن دقايق عشان يوصلنا.", "number 8 minutes"),
    ("c2", "E", "تمن دقايق؟! يعني الشمس اللي بشوفها دي… قديمة؟", ""),
    ("c2", "P", "إنتي شايفة الشمس زي ما كانت من تمن دقايق.", "clock 8 minutes"),
    ("c2", "P", "ولو الشمس اختفت فجأة… هنفضل شايفينها تمن دقايق كمان.", "sun fading"),
    ("c2", "E", "يا نهار أبيض!", ""),
    ("c2", "P", "وكمان… نور الشمس اللي شكله أبيض ده… فيه كل الألوان.", "white light"),
    ("c2", "P", "لو دخل في حتة إزاز متلتة… يتفرد ألوان زي قوس قزح.", "prism rainbow"),
    ("c2", "E", "زي قوس قزح بعد المطرة!", "rainbow"),
    ("c2", "P", "بالظبط… نقط المطر بتعمل نَفْس الحكاية.", ""),
    # ---------------- 3 ----------------
    ("c3", "P", "طب النور ده بيدخل العين إزاي؟", "eye"),
    ("c3", "P", "العين دي زي الأوضة الضلمة اللي كلمتك عنها.", "eye like a room"),
    ("c3", "P", "النني ده هو الخرم… والنور بيدخل منه.", "pupil"),
    ("c3", "E", "النني الأسود ده… خرم؟!", ""),
    ("c3", "P", "خرم بيكبر ويصغر لوحده.", "pupil size"),
    ("c3", "P", "في الضلمة يكبر عشان يدخل نور أكتر… وفي الشمس يصغر.", ""),
    ("c3", "E", "عشان كده لما بطلع من السينما بغمض!", "cinema exit"),
    ("c3", "P", "والحتة اللي بتكبر النني وتصغره… هي الحلقة الملونة في عينك.", "iris"),
    ("c3", "E", "يعني لون عيني ده… ستارة!", ""),
    ("c3", "P", "ستارة بتتحكم في النور… بالظبط.", ""),
    ("c3", "P", "ووراه عدسة… بتجمع النور على ضهر العين.", "lens"),
    ("c3", "P", "على شاشة رقيقة اسمها الشبكية.", "retina"),
    ("c3", "P", "والصورة اللي بتترسم عليها… بالمقلوب!", "upside-down image in the eye"),
    ("c3", "E", "يعني أنا بشوفك بالمقلوب؟!", "Mariam upside down"),
    ("c3", "P", "عينك بتشوفني بالمقلوب… ومخك بيعدلني.", "brain flips"),
    ("c3", "P", "المخ هو اللي بيفهم الصورة… مش العين لوحدها.", "brain"),
    ("c3", "E", "يعني مخي بيشتغل مونتاج طول الوقت!", "film editing"),
    # ---------------- 4 ----------------
    ("c4", "P", "والشبكية دي مليانة خلايا بتحس بالنور.", "retina cells"),
    ("c4", "P", "نوعين… نوع اسمه العصيان… ونوع اسمه المخاريط.", "rods and cones"),
    ("c4", "E", "عصيان ومخاريط؟ أسامي غريبة!", ""),
    ("c4", "P", "عشان شكلهم كده تحت الميكروسكوب.", "microscope"),
    ("c4", "P", "العصيان عددها حوالي مِيَّة وعشرين مليون… في كل عين.", "number 120 million"),
    ("c4", "P", "دي بتشتغل في النور الضعيف… بس مبتشوفش ألوان.", "night grey"),
    ("c4", "E", "عشان كده بالليل كل حاجة بتبان رمادي!", ""),
    ("c4", "P", "بالظبط… والمخاريط حوالي ستة مليون.", "number 6 million"),
    ("c4", "P", "ودي اللي بتشوف الألوان… وعندنا منها تلات أنواع.", "three cones"),
    ("c4", "P", "نوع للأحمر… ونوع للأخضر… ونوع للأزرق تقريبًا.", "red green blue"),
    ("c4", "E", "وباقي الألوان؟", ""),
    ("c4", "P", "المخ بيخلطهم… زي ما الشاشة بتخلط تلات ألوان وتطلع كل الألوان.", "screen pixels"),
    ("c4", "E", "يعني موبايلي بيشتغل زي عيني!", ""),
    ("c4", "P", "وفيه ناس عندها نوع من المخاريط دي ضعيف… فمبيفرقوش كويس بين الأحمر والأخضر.", "colour test"),
    ("c4", "P", "ودي اسمها عمى الألوان… وبيحصل عند الرجالة أكتر بكتير.", ""),
    ("c4", "E", "عشان كده أخويا لابس شراب أحمر وشراب أخضر!", "socks"),
    # ---------------- 5 ----------------
    ("c5", "P", "وفي كل عين… حتة صغيرة مفيهاش خلايا خالص.", "blind spot"),
    ("c5", "P", "المكان اللي العصب بيخرج منه للمخ.", "optic nerve"),
    ("c5", "P", "يعني عندك نقطة في كل عين… مبتشوفش منها حاجة.", ""),
    ("c5", "E", "إزاي؟! أنا عمري ما شفت فيها خرم!", ""),
    ("c5", "P", "عشان المخ بيملاها من اللي حواليها… ومن العين التانية.", "brain fills the gap"),
    ("c5", "P", "تعالي نجرب… بصي على الشاشة.", "test card"),
    ("c5", "P", "غمضي عينك الشمال… وبصي بعينك اليمين على علامة الزائد.", "plus and dot"),
    ("c5", "P", "وقربي من الشاشة ببطء… وبعدي ببطء.", ""),
    ("c5", "P", "في مسافة معينة… النقطة اللي على اليمين هتختفي!", "dot disappears"),
    ("c5", "E", "اختفت! بجد اختفت!", "Mariam shocked"),
    ("c5", "P", "دي النقطة العميا بتاعتك… ومعاكي من يوم ما اتولدتي.", ""),
    ("c5", "E", "يعني مخي بيضحك عليا طول عمري!", ""),
    # ---------------- 6 ----------------
    ("c6", "P", "دلوقتي السؤال اللي كل طفل بيسأله… ليه السما زرقا؟", "blue sky"),
    ("c6", "E", "عشان بتعكس البحر!", ""),
    ("c6", "P", "إجابة مشهورة… بس غلط.", "cross"),
    ("c6", "E", "غلط؟! أمال ليه؟", ""),
    ("c6", "P", "فاكرة إن نور الشمس فيه كل الألوان؟", "white light"),
    ("c6", "P", "وهو داخل الهوا… بيخبط في حبيبات صغيرة أوي من الهوا نَفْسُه.", "air molecules"),
    ("c6", "P", "والحبيبات دي بتطيّر الأزرق في كل ناحية… أكتر من الأحمر بكتير.", "blue scattering"),
    ("c6", "P", "الأزرق بيتشتت حوالي خمس أو ست مرات أكتر من الأحمر.", "number 5-6 times"),
    ("c6", "E", "يعني الأزرق بيتنطط في السما كلها!", ""),
    ("c6", "P", "بالظبط… فمن أي ناحية تبصي… يجيلك أزرق.", "blue from all directions"),
    ("c6", "E", "طب ليه مش بنفسجي؟ ده أقصر منه!", ""),
    ("c6", "P", "سؤال ذكي… نور الشمس فيه بنفسجي أقل… وعينك مش حساسة له أوي.", "violet"),
    ("c6", "P", "والحكاية دي شرحها عالم إنجليزي اسمه رايلي… فبقت اسمها تشتت رايلي.", "Lord Rayleigh"),
    ("c6", "E", "رايلي… حفظتها!", ""),
    ("c6", "P", "ولو مفيش هوا خالص… السما تبقى سودا حتى بالنهار.", "Moon black sky"),
    ("c6", "P", "زي صور القمر… شمس ونهار… والسما سودا.", "astronaut on the Moon"),
    ("c6", "E", "عشان القمر مفيهوش هوا!", ""),
    # ---------------- 7 ----------------
    ("c7", "E", "طب والغروب؟ ليه بيبقى أحمر وبرتقاني؟", "sunset"),
    ("c7", "P", "وقت الغروب… الشمس واطية على الأفق.", "low sun"),
    ("c7", "P", "فالنور بيمشي في هوا أكتر بكتير قبل ما يوصلك.", "long path"),
    ("c7", "P", "ممكن يمشي في هوا أكتر من الضهر بعشرات المرات.", "number tens of times"),
    ("c7", "P", "وفي الطريق الطويل ده… الأزرق بيتشتت ويضيع.", "blue scattered out"),
    ("c7", "P", "واللي يوصل لعينك… الأحمر والبرتقاني.", "red sunset"),
    ("c7", "E", "يعني الغروب… هو اللي فاضل من النور!", ""),
    ("c7", "P", "حلوة دي… والتراب في الجو بيخلي الغروب أحمر أكتر.", "dusty sunset"),
    ("c7", "P", "والأزرق اللي ضاع من الغروب عندك… بيلون سما ناس تانية لسه في الضهر.", "Earth half lit"),
    ("c7", "E", "يعني الغروب بتاعي… هو السما الزرقا بتاعة حد تاني!", ""),
    ("c7", "P", "بالظبط… والأرض بتلف… والحكاية بتتكرر كل يوم.", "Earth from space at sunset"),
    ("c7", "P", "ورواد الفضا بيشوفوا الغروب ده حوالي ستاشر مرة في اليوم.", "ISS sunset"),
    ("c7", "E", "ستاشر غروب في اليوم؟! أنا عايزة أشتغل رائدة فضا!", ""),
    # ---------------- end ----------------
    ("end", "P", "فاكرة أول الفيلم؟", ""),
    ("end", "E", "إني عمري ما شفت حاجة… أنا بشوف النور بس.", ""),
    ("end", "P", "نور جاي من الشمس في تمن دقايق… داخل من خرم صغير… مقلوب… ومخك بيعدله.", "eye and sun"),
    ("end", "E", "وشكرًا لابن الهيثم… اللي فهم الحكاية من ألف سنة!", "manuscript"),
]

# ---------------------------------------------------------------- pictures (Met Open Access CC0 + NASA public domain)
SUN = "NASA:GSFC_20171208_Archive_e001517"   # the Sun (SDO, one year in one image)
EYE = "MET:566845"                           # turquoise wedjat-eye amulet
CAMOBS = "MET:631211"                        # a 19th-century camera obscura box
MANU = "MET:451400"                          # Arabic manuscript page, 13th century
CAIRO = "MET:261838"                         # medieval Cairo (1850s photograph)
RAINBOW = "NASA:KSC-314D-0491_0010"          # a rainbow over a flat field
MOON = "NASA:as12-46-6813"                   # Apollo 12 on the Moon: full sunlight, black sky
SUNSET = "NASA:iss067e141213"                # the Sun setting over the Earth's edge (ISS)
LIMB = "NASA:iss067e141214"                  # the thin blue air layer on the Earth's edge (ISS)

TITLE_PHOTO = EYE
MUSIC = ["Investigations"]

VIS = {
    ("cold", 0): dict(kind="photo", photo=EYE, move="in"),
    ("cold", 1): dict(kind="duo", mood_E="shock", arms_E="up"),
    ("cold", 2): dict(kind="duo", mood_P="smug", props=[("1f4a1", "نور", 960, 250, 210)]),
    ("cold", 4): dict(kind="duo", set="night", mood_P="smug", props=[("1f311", "طفى", 960, 230, 200)]),
    ("cold", 5): dict(kind="photo", photo=CAIRO, move="in"),
    ("cold", 6): dict(kind="duo", mood_E="shock", arms_E="cheer"),
    ("c1", 0): dict(kind="photo", photo=MANU, move="in"),
    ("c1", 1): dict(kind="duo", mood_P="smug", props=[("1f5fa", "البصرة", 960, 250, 200)]),
    ("c1", 3): dict(kind="photo", photo=MANU, move="right", focus=(0.5, 0.6)),
    ("c1", 4): dict(kind="photo", photo=EYE, move="out"),
    ("c1", 6): dict(kind="duo", mood_P="smug", props=[("1f526", "الكشاف", 960, 250, 210)]),
    ("c1", 8): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f9b8", "سوبرمان", 960, 250, 210)]),
    ("c1", 10): dict(kind="duo", mood_P="smug", props=[("1f9ea", "تجارب", 960, 250, 210)]),
    ("c1", 11): dict(kind="duo", set="night", mood_P="smug", props=[("1f6aa", "الأوضة", 960, 250, 200)]),
    ("c1", 12): dict(kind="duo", set="night", mood_P="smug", props=[("1f573", "خرم", 960, 250, 160)]),
    ("c1", 14): dict(kind="duo", set="night", mood_E="shock", props=[("1f4f7", "كاميرا", 960, 250, 200)]),
    ("c1", 15): dict(kind="photo", photo=CAMOBS, move="in"),
    ("c1", 16): dict(kind="duo", set="night", mood_E="dizzy", props=[("1f643", "بالمقلوب", 960, 250, 210)]),
    ("c2", 0): dict(kind="photo", photo=SUN, move="in"),
    ("c2", 1): dict(kind="number", text="≈ ١٥٠ مليون كيلو", on="وخمسين", photo=SUN),
    ("c2", 3): dict(kind="number", text="≈ ٣٠٠٬٠٠٠ كيلو في الثانية", on="ألف"),
    ("c2", 4): dict(kind="duo", mood_P="smug", props=[("1f30d", "الأرض", 960, 250, 210)]),
    ("c2", 5): dict(kind="duo", mood_E="shock", props=[("1f440", "عيني", 960, 250, 200)]),
    ("c2", 6): dict(kind="number", text="≈ ٨ دقايق", on="تمن", photo=SUN),
    ("c2", 8): dict(kind="duo", mood_P="smug", props=[("23f0", "دقايق", 960, 250, 210)]),
    ("c2", 9): dict(kind="photo", photo=SUN, move="out"),
    ("c2", 11): dict(kind="duo", mood_P="smug", props=[("1f308", "الألوان", 960, 250, 210)]),
    ("c2", 12): dict(kind="duo", mood_P="smug", props=[("1f48e", "إزاز", 860, 250, 170), ("1f308", "قزح", 1060, 250, 170)]),
    ("c2", 13): dict(kind="photo", photo=RAINBOW, move="right"),
    ("c2", 14): dict(kind="duo", mood_P="smug", props=[("1f4a7", "المطر", 960, 250, 200)]),
    ("c3", 0): dict(kind="photo", photo=EYE, move="in"),
    ("c3", 1): dict(kind="duo", set="night", mood_P="smug", props=[("1f441", "العين", 960, 250, 210)]),
    ("c3", 2): dict(kind="duo", mood_P="smug", props=[("1f441", "النني", 960, 250, 230)]),
    ("c3", 6): dict(kind="duo", mood_E="disgust", props=[("1f3ac", "السينما", 960, 250, 200)]),
    ("c3", 8): dict(kind="duo", mood_E="shock", props=[("1fa9f", "ستارة", 960, 250, 210)]),
    ("c3", 10): dict(kind="duo", mood_P="smug", props=[("1f50d", "عدسة", 960, 250, 210)]),
    ("c3", 13): dict(kind="duo", mood_E="dizzy", props=[("1f643", "بالمقلوب", 960, 250, 210)]),
    ("c3", 15): dict(kind="duo", mood_P="smug", props=[("1f9e0", "المخ", 960, 250, 210)]),
    ("c3", 16): dict(kind="duo", mood_E="happy", props=[("1f3ac", "مونتاج", 960, 250, 210)]),
    ("c4", 3): dict(kind="duo", mood_P="smug", props=[("1f52c", "الميكروسكوب", 960, 250, 210)]),
    ("c4", 4): dict(kind="number", text="≈ ١٢٠ مليون عصاية", on="وعشرين"),
    ("c4", 6): dict(kind="duo", set="night", mood_E="shock", props=[("1f311", "بالليل", 960, 230, 190)]),
    ("c4", 7): dict(kind="number", text="≈ ٦ مليون مخروط", on="ستة"),
    ("c4", 9): dict(kind="duo", mood_P="smug", props=[("1f534", "للأحمر", 840, 250, 150), ("1f7e2", "للأخضر", 960, 250, 150), ("1f535", "للأزرق", 1080, 250, 150)]),
    ("c4", 11): dict(kind="duo", mood_P="smug", props=[("1f4fa", "الشاشة", 960, 250, 210)]),
    ("c4", 12): dict(kind="duo", mood_E="happy", props=[("1f4f1", "موبايلي", 960, 250, 210)]),
    ("c4", 15): dict(kind="duo", mood_E="happy", props=[("1f9e6", "شراب", 960, 250, 210)]),
    ("c5", 1): dict(kind="duo", mood_P="smug", props=[("1f9e0", "للمخ", 960, 250, 210)]),
    ("c5", 3): dict(kind="duo", mood_E="shock", props=[("1f573", "خرم", 960, 250, 160)]),
    ("c5", 5): dict(kind="duo", mood_P="smug", props=[("1f4fa", "الشاشة", 960, 250, 200)]),
    ("c5", 6): dict(kind="number", text="٠", on="الزائد", labels=[("+", "الزائد", 300, 453)]),   # blind-spot card: + left, dot right
    ("c5", 7): dict(kind="number", text="٠", on="وقربي", labels=[("+", "وقربي", 300, 453)]),
    ("c5", 8): dict(kind="number", text="٠", on="النقطة", labels=[("+", "النقطة", 300, 453)]),
    ("c5", 9): dict(kind="duo", mood_E="shock", arms_E="up"),
    ("c5", 11): dict(kind="duo", mood_E="happy", props=[("1f9e0", "مخي", 960, 250, 200)]),
    ("c6", 0): dict(kind="photo", photo=LIMB, move="in"),
    ("c6", 1): dict(kind="duo", mood_E="smug", props=[("1f30a", "البحر", 960, 250, 210)]),
    ("c6", 2): dict(kind="duo", mood_P="smug", props=[("274c", "غلط", 960, 250, 200)]),
    ("c6", 4): dict(kind="photo", photo=SUN, move="in"),
    ("c6", 5): dict(kind="photo", photo=LIMB, move="right"),
    ("c6", 7): dict(kind="number", text="الأزرق × ٥–٦", on="خمس"),
    ("c6", 9): dict(kind="duo", mood_P="smug", props=[("1f535", "أزرق", 960, 250, 210)]),
    ("c6", 10): dict(kind="duo", mood_E="smug", props=[("1f7e3", "بنفسجي", 960, 250, 200)]),
    ("c6", 14): dict(kind="photo", photo=MOON, move="in"),
    ("c6", 15): dict(kind="photo", photo=MOON, move="out"),
    ("c7", 0): dict(kind="photo", photo=SUNSET, move="in"),
    ("c7", 1): dict(kind="duo", set="desert", mood_P="smug", props=[("1f305", "الأفق", 960, 260, 220)]),
    ("c7", 3): dict(kind="number", text="عشرات المرات", on="بعشرات"),
    ("c7", 5): dict(kind="photo", photo=SUNSET, move="out"),
    ("c7", 7): dict(kind="duo", set="desert", mood_P="smug", props=[("1f32b", "والتراب", 960, 240, 210)]),
    ("c7", 10): dict(kind="photo", photo=LIMB, move="left"),
    ("c7", 11): dict(kind="number", text="≈ ١٦ غروب / يوم", on="ستاشر", photo=SUNSET),
    ("c7", 12): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f468_200d_1f680", "رائدة", 960, 250, 210)]),
    ("end", 2): dict(kind="photo", photo=SUN, move="out"),
    ("end", 3): dict(kind="photo", photo=MANU, move="in"),
}

PHOTO_POOL = [SUN, EYE, CAMOBS, MANU, CAIRO, RAINBOW, MOON, SUNSET, LIMB]
