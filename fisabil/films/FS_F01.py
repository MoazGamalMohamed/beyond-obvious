# -*- coding: utf-8 -*-
"""FS-F01 — Fi Sabil long-form film 1: «الهرم الأكبر اتبنى إزاي بجد؟» (Fri Jan 15 2027, 18:00Z, 8-9 min, 16:9).

Format (plan doc, moaz Dec 9 GO): Mariam (E) asks one big question, Mohammed (P) answers in 7 rising reveals; cold open
with the most astonishing fact, one big number per chapter, the ending loops back to the first line. SOUND FIRST:
every line is voiced and checked (gate + moaz's reading) before any picture; words moaz never read go on the monthly
word list he reads aloud (fisabil/films/wordlist.py).

Facts (checked; rounded on screen):
- Khufu's pyramid, Giza, finished about 2560 BC (~4,500 years ago); built in about 20 years (Herodotus; modern
  estimates 20-27). About 2.3 million blocks, average ~2.5 t; the King's Chamber granite beams weigh roughly
  25-80 t (Lehner, The Complete Pyramids, 1997). 20 years x 365 days x 10 h -> about one block every 2 minutes.
- Core blocks were cut on the Giza plateau next to the pyramid (quarries still visible); the white casing limestone
  came from Tura on the east bank of the Nile; the granite from Aswan, about 800 km up the Nile.
- The casing was polished white limestone; most of it was stripped after the 1303 earthquake and reused in Cairo.
- Wadi al-Jarf papyri, found 2013 by Pierre Tallet's team on the Red Sea coast: the oldest inscribed papyri known,
  including the logbook of the inspector Merer, whose team of about 40 men shipped Tura limestone by boat to Giza in
  year 27 of Khufu (Tallet, "The Red Sea Scrolls", 2021). During the flood, canals and a harbour brought boats close
  to the plateau (Sheisha et al. 2022, PNAS: the former Khufu branch of the Nile).
- Wet sand: Fall, Bonn et al., Phys. Rev. Lett. 112, 175502 (2014, University of Amsterdam): the right amount of
  water roughly halves the force needed to pull a sledge over sand. Tomb of Djehutihotep (about 1900 BC, ~3,900
  years ago): a colossal statue on a sledge, a man pouring water in front of it.
- Ramps: straight, zigzag, spiral and internal ramps are all proposed; in 2018 the IFAO/Liverpool team found at the
  Hatnub alabaster quarry a steep ramp with stairs and post holes for a pulley-like hauling system, dated to Khufu's
  time (Gourdon et al.).
- Workers: the village at Heit el-Ghurab (Lehner/AERA) with bakeries and large amounts of cattle, sheep and goat
  bones; workers' tombs next to the plateau (Hawass, 1990s) with healed fractures; gang graffiti such as "Friends of
  Khufu". Paid crews, not slaves.
- Sides aligned to the cardinal points within about 1/15 of a degree (~4 arcmin); base level within about 2 cm over
  230 m; original height about 146.6 m (now ~138.5 m). Tallest human-made structure until Lincoln Cathedral's spire
  (about 1311 AD): about 3,800 years.
- ScanPyramids (Morishima et al., Nature 2017): a large void above the Grand Gallery detected with cosmic-ray muons;
  a corridor behind the north face confirmed in 2023 (Nature Communications).
"""

TITLE = "الهرم الأكبر اتبنى إزاي بجد؟"
SLOT = "2027-01-15T18:00:00Z"
NEXT = "الجمعة الجاية: جسمك بيعمل إيه وإنت نايم؟"
COMMENT = "لو كنت عايش أيام خوفو… كنت هتبقى في فرقة ميرر ولا بتشد الزحافة؟ 👇"
# Growth pattern (moaz Dec 9, "whatever is best to get more attraction"): NO spoken subscribe line mid-film (it costs
# retention). On screen only: NUDGE right after the payoff (the last line), then the NEXT open loop; COMMENT is the
# pinned first comment (a question, never a link).
NUDGE = "تابعنا… فيلم جديد كل جمعة"

CHAPTERS = [
    ("cold", ""),
    ("c1", "اتنين مليون حجر"),
    ("c2", "الحجر جه منين؟"),
    ("c3", "يوميات ميرر"),
    ("c4", "سر الرمل المبلول"),
    ("c5", "طلّعوه لفوق إزاي؟"),
    ("c6", "مين اللي بناه؟"),
    ("c7", "دقة مرعبة"),
    ("end", ""),
]

# (chapter, who, line, visual): visual = what the picture shows (photo/footage query, number, map) for the film engine
SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "E", "هو الهرم ده اتبنى إزاي أصلًا؟", "pyramid aerial, golden hour"),
    ("cold", "E", "أكيد فضائيين نزلوا بنوه في ليلة!", "Mariam pointing at the sky, UFO doodle"),
    ("cold", "P", "لأ خالص… ده اتبنى بإيدين مصريين.", "workers' tombs at Giza"),
    ("cold", "P", "وعندنا دليل مكتوب… بإيد واحد من اللي نقلوا الحجر بنَفْسُه.", "Merer papyrus close-up"),
    ("cold", "E", "مكتوب؟! من أربع تلاف سنة؟", "number 4,000"),
    ("cold", "P", "أكتر… من حوالي أربع تلاف وخمسميت سنة.", "number 4,500"),
    ("cold", "P", "والهرم ده فضل أعلى مبنى في الدنيا… حوالي تلات تلاف وتمنميت سنة.", "timeline 3,800 years"),
    ("cold", "E", "طب احكيلي الحكاية من الأول!", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "الهرم الأكبر ده هرم المَلِك خوفو.", "Khufu statuette (Cairo museum)"),
    ("c1", "P", "واتبنى من أكتر من اتنين مليون حجر.", "counter 2,300,000"),
    ("c1", "E", "اتنين مليون؟! ده أنا مش قادرة أعد لعشرة!", "Mariam counting fingers"),
    ("c1", "P", "والحجر الواحد وزنه في المتوسط… قد عربيتين.", "block = 2 cars"),
    ("c1", "P", "وقاعدته لوحدها… قد سبع ملاعب كورة تقريبًا.", "base = 7 football pitches"),
    ("c1", "E", "سبع ملاعب؟! ده أنا بتوه في ملعب واحد!", ""),
    ("c1", "P", "وفي حجارة جوه… أتقل من عشرين عربية!", "King's Chamber granite beams"),
    ("c1", "E", "وده كله خلص في قد إيه؟", ""),
    ("c1", "P", "في حوالي عشرين سنة.", "number 20 years"),
    ("c1", "P", "يعني لو اشتغلوا عشر ساعات كل يوم…", "clock spinning"),
    ("c1", "P", "لازم يحطوا حجر كل دقيقتين تقريبًا!", "one block every 2 minutes"),
    ("c1", "E", "كل دقيقتين؟! ومن غير ونش؟!", "crane crossed out"),
    ("c1", "P", "من غير ونش… ولا حتى عجلة.", "wheel crossed out"),
    ("c1", "E", "أمال عملوها إزاي؟!", ""),
    ("c1", "P", "عشان نعرف… لازم نعرف الأول الحجر ده جه منين.", "map of Egypt"),
    # ---------------- 2 ----------------
    ("c2", "P", "أغلب الحجر اتقطع من جنب الهرم على طول.", "Giza quarry"),
    ("c2", "P", "ولحد النهارده… تقدري تشوفي مكان المحجر جنبه.", "quarry cut marks"),
    ("c2", "E", "طب ده سهل… قطعوه وزقوه شوية!", "Mariam pushing a block"),
    ("c2", "P", "بس الحجر الأبيض اللي كان لابسه الهرم من برا…", "casing stones at the base"),
    ("c2", "P", "جه من طرة… على الناحية التانية من النيل.", "map Tura - Giza across the Nile"),
    ("c2", "E", "لابسه؟! هو الهرم كان لابس هدوم؟", "pyramid in a shirt doodle"),
    ("c2", "P", "كان متغطي بحجر أبيض ناعم… بيلمع في الشمس.", "reconstruction: white shining pyramid"),
    ("c2", "E", "يا سلام! أمال راح فين؟", ""),
    ("c2", "P", "اتشال على مر السنين… واتبنى بيه في القاهرة.", "old Cairo"),
    ("c2", "P", "وحجر الجرانيت التقيل اللي جوه… جه من أسوان.", "Aswan granite quarry, unfinished obelisk"),
    ("c2", "E", "أسوان؟! دي بعيدة أوي!", ""),
    ("c2", "P", "حوالي تمنميت كيلو… في النيل.", "map line Aswan - Giza, 800 km"),
    ("c2", "P", "والجرانيت ده أصلب من الحجر العادي بكتير.", "granite vs limestone"),
    ("c2", "E", "طب قطعوه بإيه؟ بالمنشار؟", ""),
    ("c2", "P", "بأدوات من النحاس… وكور من حجر أصلب منه بيدقوا بيها.", "copper chisels, dolerite pounders"),
    ("c2", "P", "ولحد النهارده في أسوان… مسلة ناقصة لسه نايمة في المحجر.", "unfinished obelisk"),
    ("c2", "P", "اتشرخت وهما بيقطعوها… فسابوها مكانها.", ""),
    ("c2", "E", "يا حرام… شغل سنين وراح!", ""),
    ("c2", "E", "يعني جابوه في مركب؟", "felucca on the Nile"),
    ("c2", "P", "بالظبط… والدليل كان مستخبي في كهف جنب البحر الأحمر.", "Red Sea coast cave"),
    # ---------------- 3 ----------------
    ("c3", "P", "سنة ألفين وتلاتاشر… فريق علماء كان بيحفر في وادي الجرف.", "Wadi al-Jarf"),
    ("c3", "P", "ولقوا أقدم ورق بردي مكتوب في التاريخ!", "papyrus"),
    ("c3", "P", "وفيه يوميات راجل اسمه ميرر.", "name card Merer"),
    ("c3", "E", "يوميات؟! زي اللي بكتبها في الكشكول؟", "Mariam's notebook"),
    ("c3", "P", "بالظبط… بس هو كان بيكتب شغله يوم بيوم.", "hieratic text"),
    ("c3", "P", "ميرر كان مسؤول عن فرقة… فيها حوالي أربعين راجل.", "40 men"),
    ("c3", "P", "والمدير الكبير بتاعهم… كان أخو المَلِك خوفو، اسمه عنخ حاف.", "Ankhhaf bust"),
    ("c3", "E", "يعني واسطة من أيام الفراعنة!", ""),
    ("c3", "P", "وفي البردي كمان… حسابات الأكل اللي الفرقة كانت بتاخده.", "ration accounts"),
    ("c3", "P", "شغلتهم ينقلوا الحجر الأبيض من طرة للهرم… في مراكب.", "boat route Tura - Giza"),
    ("c3", "E", "وكاتب إيه بالظبط؟", ""),
    ("c3", "P", "حاجات زي: النهارده شحنّا الحجر في طرة.", "papyrus line highlighted"),
    ("c3", "P", "وبكره نوصل عند الهرم… ونبات هناك.", "papyrus line highlighted"),
    ("c3", "P", "ووقت الفيضان… المَيَّة كانت بتوصل لقنوات قريبة من الهرم.", "flood map, canals to Giza"),
    ("c3", "E", "يعني الحجر كان بيوصل لحد عنده بالمركب؟!", ""),
    ("c3", "P", "تقريبًا… وده وفر عليهم مسافة كبيرة.", "harbour reconstruction"),
    ("c3", "E", "ميرر ده لازم يتعمله تمثال!", "Mariam saluting"),
    ("c3", "P", "يمكن… بس لسه فاضل أصعب جزء.", ""),
    ("c3", "P", "إزاي تشد حجر تقيل… على الرمل؟", "sledge on sand"),
    # ---------------- 4 ----------------
    ("c4", "P", "الحجر كان بيتحط على زحافة خشب… والناس بتشدها بالحبال.", "sledge with ropes"),
    ("c4", "E", "على الرمل؟! الزحافة هتغرز!", "sledge sinking"),
    ("c4", "P", "صح… عشان كده كان فيه حد بيرش مَيَّة قدامها.", "man pouring water"),
    ("c4", "E", "مَيَّة؟! ده هيعمل طين!", ""),
    ("c4", "P", "مش لو المَيَّة على قدها… ساعتها الرمل بيبقى ناشف وماسك في بعضه.", "dry vs wet sand"),
    ("c4", "P", "سنة ألفين وأربعتاشر… علماء في هولندا جربوها في المعمل.", "lab sledge experiment"),
    ("c4", "P", "ولقوا إن الرمل المبلول… بيقلل الشد النص تقريبًا!", "force halves"),
    ("c4", "E", "يعني نص الناس كفاية؟!", "half the crowd"),
    ("c4", "P", "بالظبط… والمصريين زمان رسموا ده بنَفْسُهم.", ""),
    ("c4", "P", "في مقبرة عمرها حوالي أربع تلاف سنة… في رسمة لتمثال ضخم على زحافة.", "Djehutihotep painting"),
    ("c4", "P", "وواحد واقف قدامها… بيصب مَيَّة على الرمل!", "zoom on the water pourer"),
    ("c4", "P", "والتمثال ده وزنه حوالي ستين طن.", "number 60 t"),
    ("c4", "P", "وفي الرسمة… حوالي مِيَّة وسبعين راجل بيشدوه.", "172 men"),
    ("c4", "E", "مِيَّة وسبعين راجل؟! ده فرح!", ""),
    ("c4", "E", "يعني الحل كان مرسوم قدامنا طول الوقت؟!", ""),
    ("c4", "P", "طول الوقت… بس محدش فهمه غير من كام سنة.", ""),
    # ---------------- 5 ----------------
    ("c5", "E", "طب على الأرض سهلة… بس إزاي طلعوا الحجر لفوق؟", "pyramid side, looking up"),
    ("c5", "P", "ده أكبر سؤال… ولسه العلماء مختلفين عليه.", ""),
    ("c5", "P", "أشهر فكرة: طريق مايل من الطوب والطين… بيعلى مع الهرم.", "straight ramp diagram"),
    ("c5", "P", "ناس بتقول كان طريق مستقيم… وناس بتقول كان بيلف حوالين الهرم.", "spiral ramp diagram"),
    ("c5", "P", "وفي فكرة إن الطريق كان جوه الهرم نَفْسُه!", "internal ramp diagram"),
    ("c5", "E", "طب مين فيهم الصح؟", ""),
    ("c5", "P", "سنة ألفين وتمنتاشر… لقوا في محجر قديم طريق مايل أوي.", "Hatnub ramp"),
    ("c5", "P", "وعلى جنبه سلالم… وخروم لعمدان خشب كانوا بيلفوا عليها الحبال.", "post holes"),
    ("c5", "P", "والطريق ده من أيام خوفو نَفْسُه.", "date Khufu"),
    ("c5", "E", "يعني كانوا بيشدوا الحجر لفوق… زي الونش؟", ""),
    ("c5", "P", "حاجة زي كده… من غير ولا عجلة.", ""),
    ("c5", "P", "وفي الآخر… كل حجر لازم يتحط في مكانه بالظبط.", "block set in place"),
    ("c5", "P", "وكانوا بيزقوه بعتلات خشب… شوية بشوية.", "wooden levers"),
    ("c5", "E", "يعني الهرم ده اتعمل بالزق والصبر!", ""),
    # ---------------- 6 ----------------
    ("c6", "E", "طب الناس اللي بنوه… كانوا عبيد؟", ""),
    ("c6", "P", "دي من أشهر الخرافات.", "myth stamp"),
    ("c6", "P", "جنب الهرم لقوا مدينة كاملة للعمال.", "workers' village plan"),
    ("c6", "P", "فيها أفران عيش… وعضم بقر وغنم كتير.", "bakery moulds, bones"),
    ("c6", "E", "يعني كانوا بياكلوا لحمة؟!", ""),
    ("c6", "P", "وكتير… ولقوا عضم كان مكسور واتجبر، يعني كان فيه علاج.", "healed fracture"),
    ("c6", "P", "والأهم… إنهم اندفنوا في مقابر جنب الهرم.", "workers' tombs"),
    ("c6", "P", "ومكانش حد هيدفن عبيد جنب المَلِك.", ""),
    ("c6", "E", "طب كانوا كام واحد؟", ""),
    ("c6", "P", "آلاف… شغالين في فرق، وكل فرقة ليها اسم.", "gangs"),
    ("c6", "P", "ويمكن كتير منهم كانوا فلاحين.", ""),
    ("c6", "P", "وقت الفيضان، أرضهم بتبقى تحت المَيَّة… فييجوا يشتغلوا في الهرم.", "flooded fields"),
    ("c6", "E", "يعني بدل ما يقعدوا في البيت… بنوا الهرم!", ""),
    ("c6", "P", "ولقوا أسماء مكتوبة على الحجر… زي \"أصحاب خوفو\".", "graffiti 'Friends of Khufu'"),
    ("c6", "E", "زي فرق الكورة!", "football team doodle"),
    ("c6", "P", "بالظبط… ويمكن كانوا بيتنافسوا مين يشتغل أحسن.", ""),
    # ---------------- 7 ----------------
    ("c7", "P", "والمدهش مش بس الحجم… الدقة.", ""),
    ("c7", "P", "جوانب الهرم بتبص للشمال والجنوب والشرق والغرب…", "compass over the pyramid"),
    ("c7", "P", "بغلطة أصغر من جزء صغير من درجة!", "1/15 of a degree"),
    ("c7", "E", "من غير بوصلة؟!", ""),
    ("c7", "P", "من غير بوصلة… يمكن استخدموا النجوم أو الشمس.", "stars over Giza"),
    ("c7", "P", "والأرض اللي تحته مستوية… بفرق حوالي سانتيين على أكتر من ميتين متر.", "level line 230 m"),
    ("c7", "P", "وطوله كان مِيَّة وستة وأربعين متر.", "146 m"),
    ("c7", "P", "وفضل أعلى مبنى في الدنيا… لحد ما اتبنت كنيسة في إنجلترا.", "Lincoln Cathedral"),
    ("c7", "P", "بعد حوالي تلات تلاف وتمنميت سنة!", "timeline"),
    ("c7", "E", "تلات تلاف وتمنميت سنة؟! ده العمارة اللي جنبنا وقعت بعد عشرين سنة!", "Mariam deadpan"),
    ("c7", "P", "وجواه ممر عالي اسمه البهو الكبير… طوله حوالي سبعة وأربعين متر.", "Grand Gallery"),
    ("c7", "E", "سبعة وأربعين متر؟! ده أطول من شارعنا!", ""),
    ("c7", "P", "وسنة ألفين وسبعتاشر… لقوا جواه فراغ كبير محدش يعرف إيه هو.", "ScanPyramids big void"),
    ("c7", "P", "وسنة ألفين وتلاتة وعشرين… أكدوا إن في ممر مستخبي ورا الواجهة الشمالية.", "2023 corridor"),
    ("c7", "P", "يعني الهرم لسه مخبي أسرار.", "pyramid at night"),
    # ---------------- ending (loops back to the first line) ----------------
    ("end", "E", "يعني مش فضائيين خالص؟", ""),
    ("end", "P", "لأ… كانوا ناس زيي وزيك… استخدموا مَيَّة ورمل وحبال.", ""),
    ("end", "P", "وعشرين سنة صبر.", ""),
    ("end", "E", "أنا هروح الهرم بكره… وأقول للحجر: شكرًا يا ميرر!", "Mariam waving at the pyramid"),
]

# ---------------- picture (films/fs_film.py) ----------------
# Real photos: Wikimedia Commons files under PD / CC0 / CC BY only (films/fetch_media.py re-checks each licence and
# writes the credits). No free photo of Merer's papyrus exists, so his diary is drawn (📜), never shown as another
# papyrus. Lines with no entry are cast scenes.
PYR_CAMELS = "File:The Great Pyramid of Giza (Pyramid of Cheops or Khufu) (14823042753).jpg"
PYR_LOW = "File:Giza Great Pyramid of Khufu (9793885004).jpg"
PYR_AIR = "File:Giza-pyramids.JPG"
PYR_NIGHT = "File:Pyramid of Giza at night - panoramio (2).jpg"
TITLE_PHOTO = PYR_NIGHT
GREAT2 = "File:The Great Pyramid of Giza (Pyramid of Cheops or Khufu) (14797814994).jpg"
LOC_AIR = "File:Egypt. Pyramids. The The Pyramids of Gizeh, air LOC matpc.23055.tif"
KHUFU = "File:Ivory Statuette of Pharaoh Khufu — JE 36143, Egyptian Museum (55579591236).jpg"
GALLERY = "File:Looking upwards, along the Grand Gallery, inside the Great Pyramid 1984 (50535456558).jpg"
HIERATIC = "File:Letter written in hieratic script on papyrus MET DP234741.jpg"
FLOOD = "File:Cairo and district, Egypt. Pyramids at sunset. Shlhouette effect showing the flood time of the Nile LOC matpc.16331.tif"
NILE_SAT = "File:Nile River (MODIS 2022-01-26).jpg"
LINCOLN = "File:Lincoln Cathedral (72086).jpg"
FELUCCA = "File:Felucca on the Nile (53709847874).jpg"
ISS_EGYPT = "File:ISS036-E-48650 - View of Egypt.jpg"
TURA = "File:The Nile, from the quarries of Joura, RP-F-F25403-O.jpg"
CAIRO_MOSQ = "File:Al-Rifa'i & Sultan Hassan Mosques.jpg"
ASWAN = "File:Assuan 09.jpg"
CHISEL = "File:Model chisel MET 01.4.37 EGDP011642.jpg"
ANKHHAF = "File:Ankhhaf Bust.jpg"
CASING = "File:KhufuPyramidCasingStone-BritishMuseum-August19-08.jpg"
MUSIC = ["Investigations"]
# one spec object = one continuous picture across consecutive lines (no crossfade)
OBELISK_WIDE = "File:Unfinished Obelisk - Aswan - Egypt (4058823772).jpg"
OBELISK_SIDE = "File:Assuan Unvollendeter Obelisk 34.jpg"
WALL = dict(kind="ramp", ramp="sledge", style="wall", statue=True, crew=14)
# c5 lines 6-7: the Hatnub quarry ramp (found 2018); line 7 carries the drawing on and lights up the post holes
HATNUB6 = dict(kind="ramp", ramp="hatnub", labels=[("٢٠١٨", "ألفين", 1560, 130)])
HATNUB7 = dict(kind="ramp", ramp="hatnub", cont=True, holes_on="وخروم", labels=[("٢٠١٨", None, 1560, 130), ("سلالم", "سلالم", 860, 450)])

VIS = {
    ("cold", 0): dict(kind="photo", photo=PYR_CAMELS, move="in"),
    ("cold", 1): dict(kind="duo", mood_E="smug", props=[("1f6f8", "فضائيين", 960, 250, 210)]),
    ("cold", 2): dict(kind="photo", photo=PYR_AIR, move="out"),
    ("cold", 3): dict(kind="duo", mood_P="smug", props=[("1f4dc", "مكتوب", 960, 260, 230)]),
    ("cold", 4): dict(kind="number", text="٤٠٠٠ سنة؟", on="أربع", photo=PYR_CAMELS),
    ("cold", 5): dict(kind="number", text="٤٥٠٠ سنة", on="أربع", photo=PYR_CAMELS),
    ("cold", 6): dict(kind="number", text="٣٨٠٠ سنة", on="تلات", photo=PYR_LOW, blur=0),
    ("cold", 7): dict(kind="duo", mood_E="happy", arms_E="cheer"),
    # c1: two million stones
    ("c1", 0): dict(kind="photo", photo=GREAT2, move="in"),
    ("c1", 1): dict(kind="number", text="٢ مليون حجر", on="مليون", photo=PYR_CAMELS),
    ("c1", 2): dict(kind="duo", mood_E="shock", props=[("1f51f", "لعشرة", 960, 250, 200)]),
    ("c1", 3): dict(kind="duo", mood_P="smug", props=[("1f697", "عربيتين", 880, 260, 190), ("1f697", "عربيتين", 1060, 260, 190)]),
    ("c1", 4): dict(kind="number", text="٧ ملاعب كورة", on="سبع", photo=PYR_AIR),
    ("c1", 5): dict(kind="duo", mood_E="shock", props=[("26bd", "ملعب", 960, 250, 190)]),
    ("c1", 6): dict(kind="number", text="أتقل من ٢٠ عربية", on="عشرين", photo=GALLERY),
    ("c1", 7): dict(kind="duo", mood_E="smug", props=[("23f3", "قد", 960, 250, 190)]),
    ("c1", 8): dict(kind="number", text="٢٠ سنة", on="عشرين", photo=PYR_LOW),
    ("c1", 9): dict(kind="number", text="١٠ ساعات", on="عشر"),
    ("c1", 10): dict(kind="number", text="حجر كل دقيقتين", on="دقيقتين", photo=GREAT2),
    ("c1", 11): dict(kind="duo", mood_E="shock", props=[("1f3d7", "ونش", 960, 250, 210), ("274c", "ونش", 960, 250, 190)]),
    ("c1", 12): dict(kind="duo", mood_P="smug", props=[("1f6de", "عجلة", 960, 260, 210), ("274c", "عجلة", 960, 260, 190)]),
    ("c1", 13): dict(kind="duo", mood_E="shock", arms_E="up"),
    ("c1", 14): dict(kind="photo", photo=LOC_AIR, move="out"),
    # c2: where the stone came from
    ("c2", 0): dict(kind="photo", photo=LOC_AIR, move="in", focus=(0.5, 0.6)),
    ("c2", 1): dict(kind="photo", photo=PYR_AIR, move="left"),
    ("c2", 2): dict(kind="duo", mood_E="happy"),
    ("c2", 3): dict(kind="photo", photo=CASING, move="in"),
    ("c2", 4): dict(kind="photo", photo=TURA, move="right"),
    ("c2", 5): dict(kind="duo", mood_E="shock", props=[("1f455", "هدوم", 960, 250, 200)]),
    ("c2", 6): dict(kind="duo", mood_P="smug", props=[("2728", "بيلمع", 960, 240, 200)]),
    ("c2", 7): dict(kind="duo", mood_E="shock"),
    ("c2", 8): dict(kind="photo", photo=CAIRO_MOSQ, move="in"),
    ("c2", 9): dict(kind="photo", photo=ASWAN, move="left"),
    ("c2", 10): dict(kind="duo", mood_E="shock", props=[("1f5fa", "بعيدة", 960, 250, 200)]),
    ("c2", 11): dict(kind="number", text="٨٠٠ كيلو", on="تمنميت", photo=NILE_SAT),
    ("c2", 12): dict(kind="duo", mood_P="smug", props=[("1faa8", "الجرانيت", 960, 260, 200)]),
    ("c2", 13): dict(kind="duo", mood_E="smug", props=[("1fa9a", "بالمنشار", 960, 250, 200)]),
    ("c2", 14): dict(kind="photo", photo=CHISEL, move="in", blur=0),
    ("c2", 15): dict(kind="photo", photo=OBELISK_WIDE, move="in", focus=(0.5, 0.6)),
    ("c2", 16): dict(kind="photo", photo=OBELISK_SIDE, move="left"),
    ("c2", 17): dict(kind="duo", mood_E="cry"),
    ("c2", 18): dict(kind="duo", mood_E="smug", props=[("26f5", "مركب", 960, 250, 210)]),
    ("c2", 19): dict(kind="photo", photo=ISS_EGYPT, move="in"),
    # c3: Merer's diary
    ("c3", 0): dict(kind="number", text="٢٠١٣", on="ألفين", photo=ISS_EGYPT),
    ("c3", 1): dict(kind="duo", mood_P="smug", props=[("1f4dc", "بردي", 960, 250, 230)]),
    ("c3", 2): dict(kind="duo", mood_P="smug", props=[("1f4dc", 0, 960, 250, 230)]),
    ("c3", 3): dict(kind="duo", mood_E="happy", props=[("1f4d3", "الكشكول", 960, 250, 200)]),
    ("c3", 4): dict(kind="photo", photo=HIERATIC, move="in"),
    ("c3", 5): dict(kind="number", text="٤٠ راجل", on="أربعين"),
    ("c3", 6): dict(kind="photo", photo=ANKHHAF, move="in", focus=(0.5, 0.35)),
    ("c3", 7): dict(kind="duo", mood_E="happy"),
    ("c3", 8): dict(kind="duo", mood_P="smug", props=[("1f35e", "الأكل", 960, 250, 200)]),
    ("c3", 9): dict(kind="photo", photo=FELUCCA, move="right"),
    ("c3", 10): dict(kind="duo", mood_E="smug"),
    ("c3", 11): dict(kind="photo", photo=HIERATIC, move="left", focus=(0.3, 0.5)),
    ("c3", 12): dict(kind="photo", photo=PYR_NIGHT, move="in", focus=(0.5, 0.85)),
    ("c3", 13): dict(kind="photo", photo=FLOOD, move="in"),
    ("c3", 14): dict(kind="duo", mood_E="shock", props=[("26f5", "بالمركب", 960, 250, 210)]),
    ("c3", 15): dict(kind="photo", photo=NILE_SAT, move="out"),
    ("c3", 16): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f5ff", "تمثال", 960, 250, 200)]),
    ("c3", 17): dict(kind="duo", mood_P="smug"),
    ("c3", 18): dict(kind="ramp", ramp="sledge", crew=6),
    # c4: the wet-sand secret
    ("c4", 0): dict(kind="ramp", ramp="sledge", crew=6),
    ("c4", 1): dict(kind="duo", mood_E="shock"),
    ("c4", 2): dict(kind="ramp", ramp="sledge", crew=6, water="مَيَّة"),
    ("c4", 3): dict(kind="duo", mood_E="disgust", props=[("1f4a7", "طين", 960, 250, 180)]),
    ("c4", 4): dict(kind="ramp", ramp="sledge", crew=6, water=True),
    ("c4", 5): dict(kind="number", text="٢٠١٤", on="ألفين", labels=[("هولندا", "هولندا", 960, 760)]),
    ("c4", 6): dict(kind="ramp", ramp="bars"),
    ("c4", 7): dict(kind="duo", mood_E="happy"),
    ("c4", 8): dict(kind="duo", mood_P="smug"),
    ("c4", 9): WALL,
    ("c4", 10): dict(WALL, water="بيصب"),
    ("c4", 11): dict(WALL, water=True, labels=[("٦٠ طن", "ستين", 420, 170)]),
    ("c4", 12): dict(WALL, water=True, labels=[("١٧٠ راجل", "مِيَّة", 1350, 300)]),
    ("c4", 13): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f389", "فرح", 960, 250, 200)]),
    ("c4", 14): dict(kind="duo", mood_E="shock"),
    ("c4", 15): dict(kind="duo", mood_P="smug"),
    # c6: who built it
    ("c6", 0): dict(kind="duo", mood_E="cry"),
    ("c6", 1): dict(kind="duo", mood_P="smug", props=[("274c", "الخرافات", 960, 250, 200)]),
    ("c6", 2): dict(kind="photo", photo=LOC_AIR, move="in", focus=(0.6, 0.6)),
    ("c6", 3): dict(kind="duo", mood_P="smug", props=[("1f35e", "عيش", 820, 250, 170), ("1f404", "بقر", 960, 250, 170), ("1f411", "غنم", 1100, 250, 170)]),
    ("c6", 4): dict(kind="duo", mood_E="happy", props=[("1f356", "لحمة", 960, 250, 190)]),
    ("c6", 5): dict(kind="duo", mood_P="smug", props=[("1f9b4", "عضم", 880, 250, 180), ("1fa79", "علاج", 1050, 250, 180)]),
    ("c6", 6): dict(kind="photo", photo=PYR_LOW, move="out"),
    ("c6", 7): dict(kind="photo", photo=KHUFU, move="in", focus=(0.5, 0.35), blur=0),
    ("c6", 8): dict(kind="duo", mood_E="smug"),
    ("c6", 9): dict(kind="duo", mood_P="smug", props=[("1f477", "آلاف", 820, 250, 170), ("1f477", "فرق", 960, 250, 170), ("1f477", "اسم", 1100, 250, 170)]),
    ("c6", 10): dict(kind="duo", mood_P="smug", props=[("1f33e", "فلاحين", 960, 250, 200)]),
    ("c6", 11): dict(kind="photo", photo=FLOOD, move="in"),
    ("c6", 12): dict(kind="duo", mood_E="happy"),
    ("c6", 13): dict(kind="number", text="أصحاب خوفو", on="أصحاب", photo=CASING),
    ("c6", 14): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("26bd", "الكورة", 960, 250, 190)]),
    ("c6", 15): dict(kind="duo", mood_P="smug", props=[("1f3c6", "أحسن", 960, 250, 200)]),
    # c7: frightening precision
    ("c7", 0): dict(kind="photo", photo=GREAT2, move="out"),
    ("c7", 1): dict(kind="ramp", ramp="compass", labels=[("الشمال", "للشمال", 960, 110), ("الجنوب", "والجنوب", 960, 830),
                                                        ("الشرق", "والشرق", 1500, 470), ("الغرب", "والغرب", 420, 470)]),
    ("c7", 2): dict(kind="ramp", ramp="compass", cont=True, labels=[("الشمال", None, 960, 110), ("الجنوب", None, 960, 830),
                                                                    ("الشرق", None, 1500, 470), ("الغرب", None, 420, 470)]),
    ("c7", 3): dict(kind="duo", mood_E="shock", props=[("1f9ed", "بوصلة", 960, 250, 210), ("274c", "بوصلة", 960, 250, 190)]),
    ("c7", 4): dict(kind="photo", photo=PYR_NIGHT, move="in", focus=(0.5, 0.85)),
    ("c7", 5): dict(kind="number", text="٢ سم", on="سانتيين", photo=PYR_AIR),
    ("c7", 6): dict(kind="number", text="١٤٦ متر", on="مِيَّة", photo=PYR_LOW),
    ("c7", 7): dict(kind="photo", photo=LINCOLN, move="in"),
    ("c7", 8): dict(kind="number", text="٣٨٠٠ سنة", on="تلات", photo=PYR_NIGHT),
    ("c7", 9): dict(kind="duo", mood_E="shock", props=[("1f3e2", "العمارة", 960, 250, 200)]),
    ("c7", 10): dict(kind="photo", photo=GALLERY, move="in", blur=0),
    ("c7", 11): dict(kind="number", text="٤٧ متر", on="سبعة", photo=GALLERY),
    ("c7", 12): dict(kind="number", text="٢٠١٧", on="ألفين", photo=GREAT2),
    ("c7", 13): dict(kind="number", text="٢٠٢٣", on="ألفين", photo=PYR_LOW),
    ("c7", 14): dict(kind="photo", photo=PYR_NIGHT, move="out", focus=(0.5, 0.85)),
    # end
    ("end", 0): dict(kind="duo", mood_E="smug", props=[("1f6f8", "فضائيين", 960, 250, 210), ("274c", "خالص", 960, 250, 190)]),
    ("end", 1): dict(kind="duo", mood_P="happy", props=[("1f4a7", "مَيَّة", 760, 250, 160), ("1f3dc", "ورمل", 960, 250, 160), ("1faa2", "وحبال", 1160, 250, 160)]),
    ("end", 2): dict(kind="number", text="٢٠ سنة صبر", on="عشرين", photo=PYR_NIGHT),
    ("end", 3): dict(kind="duo", mood_E="happy", arms_E="cheer"),
    # c5: how the blocks went up (drawn diagrams: fs_film.paint_ramp)
    ("c5", 0): dict(kind="photo", photo=PYR_LOW, move="in", focus=(0.5, 0.2)),
    ("c5", 1): dict(kind="duo", mood_P="smug"),
    ("c5", 2): dict(kind="ramp", ramp="straight"),
    ("c5", 3): dict(kind="ramp", ramp="spiral"),
    ("c5", 4): dict(kind="ramp", ramp="internal"),
    ("c5", 5): dict(kind="duo", mood_E="shock"),
    ("c5", 6): HATNUB6,
    ("c5", 7): HATNUB7,
    ("c5", 8): dict(kind="photo", photo=KHUFU, move="in", focus=(0.5, 0.35), blur=0),
    ("c5", 9): dict(kind="duo", mood_E="smug", props=[("1f3d7", "الونش", 960, 250, 220)]),
    ("c5", 10): dict(kind="duo", mood_P="smug", props=[("1f6de", "عجلة", 960, 260, 210), ("274c", "عجلة", 960, 260, 190)]),
    ("c5", 11): dict(kind="ramp", ramp="place"),
    ("c5", 12): dict(kind="ramp", ramp="lever"),
    ("c5", 13): dict(kind="duo", mood_E="happy", arms_E="cheer"),
}
# every photo picked for this film (fetched in one runner pass; VIS entries for c1-c7 follow once those chunks pass)
PHOTO_POOL = [PYR_CAMELS, PYR_LOW, PYR_AIR, PYR_NIGHT,
              "File:The Great Pyramid of Giza (Pyramid of Cheops or Khufu) (14797814994).jpg",
              "File:Egypt. Pyramids. The The Pyramids of Gizeh, air LOC matpc.23055.tif",
              "File:Ivory Statuette of Pharaoh Khufu — JE 36143, Egyptian Museum (55579591236).jpg",
              "File:Looking upwards, along the Grand Gallery, inside the Great Pyramid 1984 (50535456558).jpg",
              "File:Letter written in hieratic script on papyrus MET DP234741.jpg",
              "File:Cairo and district, Egypt. Pyramids at sunset. Shlhouette effect showing the flood time of the Nile LOC matpc.16331.tif",
              "File:Nile River (MODIS 2022-01-26).jpg",
              "File:Lincoln Cathedral (72086).jpg",
              "File:Felucca on the Nile (53709847874).jpg",
              "File:ISS036-E-48650 - View of Egypt.jpg",
              "File:The Nile, from the quarries of Joura, RP-F-F25403-O.jpg",
              "File:Al-Rifa'i & Sultan Hassan Mosques.jpg",
              "File:Assuan 09.jpg",
              "File:Unfinished Obelisk - Aswan - Egypt (4058823772).jpg",
              "File:Model chisel MET 01.4.37 EGDP011642.jpg",
              "File:Ankhhaf Bust.jpg",
              "File:KhufuPyramidCasingStone-BritishMuseum-August19-08.jpg"]
