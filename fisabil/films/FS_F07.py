# -*- coding: utf-8 -*-
"""FS-F07 — Fi Sabil long-form film 7: «ليه الصحرا بتولع الصبح… وتسقع بالليل؟» (Fri Feb 26 2027, 18:00Z).

Same format as FS-F01.

Facts (checked; rounded on screen):
- In the Sahara the day-night swing of air temperature often exceeds 20 C and can reach 30 C (e.g. ~40 C afternoon,
  ~10 C or less before dawn in dry clear weather); in winter desert nights can drop near or below freezing.
- Water vapour is the main gas that absorbs and re-emits outgoing infrared heat; very dry desert air holds little of
  it, so the ground's heat escapes to a clear sky at night ("no blanket"). Clouds act the same way: a cloudy night is
  warmer than a clear one.
- Dry sand has a low heat capacity and conducts heat poorly, so the surface heats fast in the sun and cools fast at
  night; a few tens of centimetres down the temperature hardly changes (why burrows work). Water, by contrast, has a
  very high heat capacity (why coasts have mild nights).
- The hottest land surface measured from space: about 70.7 C, Lut Desert, Iran, MODIS 2005 (Mildrexler et al. 2011).
  That is the ground, not the air.
- Every warm object radiates infrared; on a clear dry night the sky is very cold "to look at" (the radiative sky
  temperature can be ~20-30 C below the air), so exposed surfaces cool below the air temperature: dew and frost.
- Ice from the night sky: in dry places (Persia's yakhchal tradition, also India) shallow water pans exposed to a clear
  night sky froze even when the air stayed a little above 0 C (radiative cooling).
- Animals: the fennec fox's huge ears shed heat; jerboas and many desert animals stay in burrows by day; the Namib
  darkling beetle drinks fog that condenses on its back.
- Egypt's White Desert (Farafra): chalk rock formations; a well-known place to sleep under the stars.
- Bedouin wear loose layered clothes and wool at night; thick cloth blocks sun by day.
"""

TITLE = "ليه الصحرا بتولع الصبح… وتسقع بالليل؟"
SLOT = "2027-02-26T18:00:00Z"
NEXT = "قريب: عينك بتشوف إزاي؟ وليه السما زرقا؟"
COMMENT = "عمرك بت ليلة في الصحرا؟ كانت برد ولا حر؟ 👇"
NUDGE = "تابعنا… الفيلم الجاي أغرب"

CHAPTERS = [
    ("cold", ""),
    ("c1", "من نار لتلج"),
    ("c2", "البطانية اللي مش موجودة"),
    ("c3", "الرمل… فرن سريع"),
    ("c4", "السما بتشفط الحرارة"),
    ("c5", "حيوانات غلبت الصحرا"),
    ("c6", "تلج من الليل"),
    ("c7", "ليلة في الصحرا البيضا"),
    ("c8", "خريطة في السما"),
    ("end", ""),
]

SCRIPT = [
    # ---------------- cold open ----------------
    ("cold", "E", "أنا رايحة رحلة الصحرا… هاخد شورت وتيشيرت بس!", "Mariam with suitcase"),
    ("cold", "P", "خدي بطانية كمان.", "blanket"),
    ("cold", "E", "بطانية؟! في الصحرا؟ ده الدنيا نار!", "desert sun"),
    ("cold", "P", "الضهر ممكن توصل أربعين درجة.", "number 40 C"),
    ("cold", "P", "وقبل الفجر… ممكن تنزل لعشرة… أو أقل.", "number 10 C"),
    ("cold", "E", "في نَفْس اليوم؟! إزاي ده؟", ""),
    ("cold", "P", "ده سر بسيط… بس هيغير طريقة شوفِك للدنيا.", "desert at dusk"),
    ("cold", "E", "يعني الصحرا ليها شخصيتين؟", ""),
    ("cold", "P", "أيوة… الصبح نار… وبالليل تلاجة.", ""),
    ("cold", "E", "قول بسرعة قبل ما أقلع البطانية!", "title card"),
    # ---------------- 1 ----------------
    ("c1", "P", "في الصحرا الكبيرة… الفرق بين الضهر والفجر ممكن يزيد عن عشرين درجة.", "number 20 C"),
    ("c1", "P", "وساعات يقرب من تلاتين.", "number 30 C"),
    ("c1", "E", "تلاتين درجة؟! ده زي ما تنقل من الصيف للشتا في يوم!", "summer to winter"),
    ("c1", "P", "بالظبط… ومن غير ما تتحركي من مكانك.", ""),
    ("c1", "E", "طب الحرارة اللي الشمس سابتها طول النهار… بتروح فين بالليل؟", ""),
    ("c1", "P", "ده السؤال الحقيقي… وهنعرف إجابته حالًا.", ""),
    ("c1", "P", "وفي الشتا… ليل الصحرا ممكن يوصل للتلج.", "frost"),
    ("c1", "E", "تلج؟! في الصحرا؟!", "Mariam shocked"),
    ("c1", "P", "أيوة… وفيه صور لرمل الصحرا الكبيرة متغطي تلج أبيض.", "snow on sand"),
    ("c1", "P", "ولو قستي حرارة الرمل نَفْسُه مش الهوا…", ""),
    ("c1", "P", "فيه حتة صحرا في إيران… الأرض فيها وصلت حوالي سبعين درجة!", "number 70 C"),
    ("c1", "E", "سبعين؟! ده تقلي عليها بيض!", "frying egg"),
    ("c1", "P", "بس دي حرارة الأرض… مش الهوا اللي بتتنفسيه.", ""),
    ("c1", "P", "والسؤال: ليه البحر مبيعملش كده؟", "sea"),
    ("c1", "P", "إسكندرية مثلًا… الليل مبيفرقش أوي عن النهار.", "Alexandria coast"),
    ("c1", "E", "صح! على البحر الجو هادي بالليل.", ""),
    ("c1", "P", "والسر في حاجتين… الهوا… والرمل.", ""),
    # ---------------- 2 ----------------
    ("c2", "P", "نبدأ بالهوا… الهوا اللي حوالينا فيه بخار مَيَّة.", "water vapour"),
    ("c2", "E", "بخار؟ أنا مش شايفة بخار!", ""),
    ("c2", "P", "مبيتشافش… بس موجود في الهوا.", "invisible vapour"),
    ("c2", "P", "والبخار ده زي البطانية.", "blanket"),
    ("c2", "P", "بالليل الأرض بتطلّع الحرارة اللي خدِتها طول النهار.", "heat rising"),
    ("c2", "P", "والبخار يمسك جزء منها… ويرجعه للأرض.", "heat bounced back"),
    ("c2", "E", "يعني البخار بيغطي الأرض!", ""),
    ("c2", "P", "وعشان كده في الأماكن الرطبة… زي إسكندرية في الصيف… الليل بيفضل حر ومكتوم.", "humid night"),
    ("c2", "E", "صح! والهدوم بتلزق!", ""),
    ("c2", "P", "بالظبط… بس هوا الصحرا ناشف أوي.", "dry air"),
    ("c2", "P", "فيه بخار قليل أوي… يعني البطانية رقيقة.", "thin blanket"),
    ("c2", "P", "فالحرارة تطلع على طول… للسما… ومترجعش.", "heat escaping to sky"),
    ("c2", "E", "يعني الصحرا بتنام من غير غطا!", "Mariam shivering"),
    ("c2", "P", "حلوة دي… وعشان كده بتسقع بسرعة.", ""),
    ("c2", "P", "وحتى في القاهرة… فجر الليلة الصافية في الشتا بيبقى أبرد بكتير من الليلة اللي فيها غيم.", "Cairo winter dawn"),
    ("c2", "P", "والسحاب نَفْس الحكاية… لو الليلة فيها غيم… بتبقى أدفى.", "clouds at night"),
    ("c2", "E", "عشان كده الليلة اللي فيها سحاب مش بتبقى ساقعة أوي!", ""),
    # ---------------- 3 ----------------
    ("c3", "P", "تاني سبب… الرمل نَفْسُه.", "sand"),
    ("c3", "P", "الرمل الناشف يسخن بسرعة… ويبرد بسرعة.", "sand heating"),
    ("c3", "E", "زي الطاسة… بتسخن في لحظة!", "light pan"),
    ("c3", "P", "تشبيه حلو… والمَيَّة عكسه.", "pot of water"),
    ("c3", "P", "المَيَّة بتسخن في وقت طويل… وبتبرد في وقت طويل.", ""),
    ("c3", "E", "عشان كده البحر الصبح بيبقى ساقع… والرمل جنبه نار!", "beach"),
    ("c3", "P", "بالظبط… وده اللي بيخلي المدن اللي على البحر جَوّها هادي.", ""),
    ("c3", "P", "وعشان كده الرملة على الشط بتحرق رجلِك الضهر… وبالليل بتبقى ساقعة.", "beach sand"),
    ("c3", "E", "عشان كده بجري على الرملة بالشبشب!", "flip-flops"),
    ("c3", "P", "وكمان الرمل مبيوصّلش الحرارة لتحت كويس.", ""),
    ("c3", "P", "يعني الحرارة بتقعد في الطبقة اللي فوق بس.", "top layer"),
    ("c3", "P", "لو حفرتي حوالي نص متر تحت الرمل…", "digging"),
    ("c3", "P", "الحرارة تقريبًا ثابتة… ليل ونهار.", "steady temperature"),
    ("c3", "E", "يعني تحت الرمل فيه تكييف ببلاش!", "air conditioner"),
    ("c3", "P", "وده سر مهم… هنرجعله كمان شوية مع الحيوانات.", ""),
    # ---------------- 4 ----------------
    ("c4", "P", "فيه حاجة أغرب كمان.", ""),
    ("c4", "P", "كل حاجة سخنة في الدنيا… بيخرج منها حرارة… حتى لو مش منورة.", "infrared"),
    ("c4", "E", "يعني أنا بطلّع حرارة دلوقتي؟", "Mariam glowing"),
    ("c4", "P", "إنتي… والرمل… والعربية… والبيت.", ""),
    ("c4", "P", "وكاميرات مخصوص تقدر تشوفها… بالألوان.", "thermal camera"),
    ("c4", "E", "زي اللي في أفلام الأكشن!", ""),
    ("c4", "P", "والكاميرات دي بتورينا إن الإنسان بالليل بيلمع… لأنه أسخن من اللي حواليه.", "thermal person"),
    ("c4", "E", "يعني أنا في الضلمة… منورة!", ""),
    ("c4", "P", "منورة… بس بنور محدش بيشوفه.", ""),
    ("c4", "P", "والسما الصافية بالليل… ساقعة أوي.", "clear night sky"),
    ("c4", "P", "فالأرض بتبعت حرارتها للسما… والسما مبترجّعش حاجة تقريبًا.", "heat to sky"),
    ("c4", "P", "عشان كده الحاجات اللي تحت السما على طول… بتبرد أكتر من الهوا نَفْسُه.", ""),
    ("c4", "E", "أبرد من الهوا؟!", ""),
    ("c4", "P", "أيوة… وده سبب الندى اللي بتلاقيه على العربية الصبح.", "dew on a car"),
    ("c4", "P", "سقف العربية ساقع أوي… فبخار الهوا بيتحول نقط مَيَّة.", "water drops"),
    ("c4", "E", "يعني الندى ده… مَيَّة طالعة من الهوا!", ""),
    # ---------------- 5 ----------------
    ("c5", "P", "طب والحيوانات اللي عايشة هناك… بتعمل إيه؟", "desert animals"),
    ("c5", "P", "أشهرهم… تعلب الفنك.", "fennec fox"),
    ("c5", "E", "ده اللي ودانه كبيرة أوي!", ""),
    ("c5", "P", "ودانه ممكن توصل لطول إيدِك… وجسمه كله صغير قد القطة.", "number 15 cm"),
    ("c5", "E", "ودان قد إيدي!", ""),
    ("c5", "P", "ودانه دي مش بس للسمع… دي مكيف هوا.", ""),
    ("c5", "P", "الدم بيجري فيها… والحرارة بتطلع منها.", "ears radiating heat"),
    ("c5", "E", "ودان مكيفة! يا بخته!", ""),
    ("c5", "P", "والجربوع… بيقضّي النهار في جحر تحت الرمل.", "jerboa"),
    ("c5", "P", "فاكرة سر نص المتر؟ هو ده.", "burrow"),
    ("c5", "P", "النهار جوه الجحر بارد… وبالليل يخرج يدور على أكل.", "night animal"),
    ("c5", "E", "شغال شيفت ليل!", ""),
    ("c5", "P", "وفيه خنفسة في صحرا ناميبيا… بتشرب من الضباب.", "darkling beetle"),
    ("c5", "P", "تقف على الرملة وضهرها لفوق… والضباب يتحول نقط على ضهرها.", "fog drops on beetle"),
    ("c5", "P", "والنقط تنزل لحد بُقها.", ""),
    ("c5", "E", "بتشرب من الهوا؟! دي أشطر مني!", ""),
    ("c5", "P", "وأهل الصحرا كمان عرفوا السر… هدوم واسعة وطبقات.", "Bedouin clothes"),
    ("c5", "P", "تحمي من الشمس بالنهار… وتدفي بالليل.", ""),
    ("c5", "P", "والجمل كمان… فروه التقيل بيحميه من حر الشمس… ومن برد الليل.", "camel"),
    ("c5", "E", "يعني لابس بطانية طول السنة!", ""),
    # ---------------- 6 ----------------
    ("c6", "P", "ودلوقتي أغرب حاجة في الحكاية.", ""),
    ("c6", "P", "زمان… قبل التلاجات… الناس كانت بتعمل تلج في الصحرا.", "ice"),
    ("c6", "E", "تلج؟! من غير كهربا؟!", "Mariam shocked"),
    ("c6", "P", "في بلاد ناشفة زي إيران… كانوا بيحطوا مَيَّة في أحواض واطية.", "shallow pools"),
    ("c6", "P", "وبالليل… الحرارة بتهرب من المَيَّة للسما الصافية.", "night sky over pools"),
    ("c6", "P", "والمَيَّة تتجمد… حتى لو الهوا فوق الصفر بشوية.", "frozen pool"),
    ("c6", "E", "يعني السما هي التلاجة!", ""),
    ("c6", "P", "بالظبط… وكانوا بيشيلوا التلج في مباني زي القبة.", "ice house dome"),
    ("c6", "P", "حيطانها تقيلة… والتلج يفضل لحد الصيف.", ""),
    ("c6", "E", "يعني آيس كريم في الصيف… من تلج الشتا!", "ice cream"),
    ("c6", "P", "وكانوا فعلًا بيعملوا حلويات ساقعة من التلج ده.", ""),
    ("c6", "P", "والنهارده العلماء بيعملوا دهانات بتعمل نَفْس الفكرة.", "cool roof"),
    ("c6", "P", "سقف يبعت حرارته للسما… فيبرد البيت من غير تكييف.", ""),
    ("c6", "E", "فكرة قديمة… بقت اختراع جديد!", ""),
    ("c6", "P", "وفيه علماء عملوا شرايح رقيقة… تحت الشمس، وأبرد من الهوا بكام درجة.", "cooling film"),
    ("c6", "E", "يعني تكييف من غير كهربا… ولا فاتورة!", ""),
    # ---------------- 7 ----------------
    ("c7", "P", "وفي مصر عندنا مكان مشهور بالحكاية دي… الصحرا البيضا.", "White Desert"),
    ("c7", "P", "في الفرافرة… صخور بيضا من الطباشير… شكلها غريب.", "chalk rocks"),
    ("c7", "E", "ده شكلها زي التلج!", ""),
    ("c7", "P", "والناس بتروح تبات هناك… تحت السما.", "camping"),
    ("c7", "P", "ومن غير نور المدن… السما بتبان مليانة نجوم.", "starry sky"),
    ("c7", "P", "وفي ليلة صافية… تقدري تشوفي آلاف النجوم بعينِك… وخط درب التبانة.", "Milky Way"),
    ("c7", "E", "درب التبانة! اللي شكله زي اللبن المدلوق في السما!", ""),
    ("c7", "P", "هو ده… مجرتنا.", ""),
    ("c7", "E", "يا سلام… نِفْسِي أروح!", ""),
    ("c7", "P", "بس دلوقتي عارفة هتحتاجي إيه.", ""),
    ("c7", "E", "شورت للضهر… وبطانية للفجر!", "Mariam with blanket"),
    ("c7", "P", "واقعدي جنب النار… والنار برضه بتطلّع حرارة زي ما قلنا.", "campfire"),
    ("c7", "P", "ولو الليلة غيمت… هتلاقيها أدفى.", "clouds"),
    ("c7", "E", "عشان البطانية رجعت!", ""),
    ("c8", "P", "بس في الليلة الصافية… السما دي مش بس حلوة… دي خريطة.", "starry sky"),
    ("c8", "E", "خريطة؟! خريطة لإيه؟", ""),
    ("c8", "P", "لأهل الصحرا زمان… مكانش فيه طرق ولا علامات.", "desert"),
    ("c8", "P", "والرمل بيتحرك… وتلال الرمل بتغير شكلها مع الريح.", "dunes"),
    ("c8", "P", "فكانوا ساعات بيمشوا بالليل… ويعرفوا طريقهم من النجوم.", "caravan at night"),
    ("c8", "E", "ليه بالليل؟", ""),
    ("c8", "P", "عشان الجو أبرد… والجمل يتعب أقل… والنجوم باينة.", "camel"),
    ("c8", "P", "وأهم نجمة… نجمة الشَّمال.", "North Star"),
    ("c8", "P", "كل النجوم بتلف في السما طول الليل… إلا هي… تقريبًا واقفة مكانها.", "star trails"),
    ("c8", "E", "نجمة مبتتحركش؟! إزاي؟", ""),
    ("c8", "P", "عشان هي تقريبًا فوق محور الأرض بالظبط… فالأرض بتلف… وهي تفضل في النص.", "axis"),
    ("c8", "E", "زي نص المروحة… الأطراف بتلف والنص ثابت!", "fan"),
    ("c8", "P", "تشبيه حلو! فلو بصيتي عليها… يبقى قدامِك الشَّمال.", "compass"),
    ("c8", "P", "وكمان… علوها في السما بيقولِك إنتي فين.", ""),
    ("c8", "P", "في القاهرة… بتبقى عالية حوالي تلاتين درجة.", "number 30 degrees"),
    ("c8", "P", "ولو رحتي أبو سمبل في الجنوب… تنزل لحوالي اتنين وعشرين درجة.", "number 22 degrees"),
    ("c8", "E", "يعني النجمة دي خريطة في السما!", "GPS"),
    ("c8", "P", "بالظبط… والبحارة العرب كانوا بيقيسوا علوها بإيديهم… بعرض الصوابع.", "fingers"),
    ("c8", "P", "ولسه فيه حاجة هتفاجئِك… أسامي النجوم.", ""),
    ("c8", "P", "نجوم كتير أوي في الكتب الإنجليزي… أساميها أصلها عربي!", "star names"),
    ("c8", "E", "بجد؟! زي إيه؟", ""),
    ("c8", "P", "فيه نجمة حمرا لامعة اسمها بالإنجليزي ألدبران… أصلها الدبران.", "Aldebaran"),
    ("c8", "P", "ونجمة تانية اسمها فيجا… أصلها النسر الواقع.", "Vega"),
    ("c8", "P", "ونجمة اسمها ألتير… أصلها النسر الطاير.", "Altair"),
    ("c8", "E", "يعني العرب سموا النجوم… والدنيا كلها لسه بتنادي عليها بأساميهم!", ""),
    ("c8", "P", "وفيه عالم فلك اسمه عبد الرحمن الصوفي… من أكتر من ألف سنة… عمل كتاب كبير للنجوم.", "manuscript"),
    ("c8", "P", "رسم فيه النجوم وكتب أساميها… وحتى لاحظ سحابة صغيرة باهتة في السما.", "faint smudge"),
    ("c8", "P", "السحابة دي طلعت مجرة تانية كاملة… جارة درب التبانة.", "Andromeda galaxy"),
    ("c8", "E", "شاف مجرة تانية… بعينه بس؟!", ""),
    ("c8", "P", "بعينه… في ليلة صافية… من غير نور مدن.", "dark sky"),
    ("c8", "P", "زي ليلة الصحرا البيضا اللي اتكلمنا عنها.", ""),
    ("c8", "E", "خلاص… بطانية… وشورت… وخريطة نجوم!", "Mariam happy"),
    # ---------------- end ----------------
    ("end", "P", "يعني الصحرا مش نار وبس…", "desert at noon"),
    ("end", "P", "هي نار من غير غطا… وبتسقع من غير غطا.", "desert at night"),
    ("end", "E", "خلاص… البطانية رايحة معايا!", "Mariam with blanket"),
    ("end", "P", "والشورت؟", ""),
    ("end", "E", "والشورت كمان!", ""),
]

# ---------------------------------------------------------------- pictures (Met Open Access CC0 + NASA public domain)
DUNES = "NASA:iss013e65526"      # Saharan dune field from the ISS
REDSAND = "NASA:iss066e137392"   # red dune sea from the ISS
MILKY = "NASA:iss073e0982679"    # the Milky Way over the night side of the Earth (ISS)
AIRGLOW = "NASA:iss073e0982823"  # the night sky over the Earth's edge (ISS)
MED = "NASA:STS057-73-075"       # the Egyptian coast and the Mediterranean from the shuttle
TENT = "MET:12041"               # "Bedouin Tent" (watercolour, J. S. Sargent)
CAMEL = "MET:335371"             # "Camels Reposing, Tangiers" (Mariano Fortuny, 1865)
CARAVAN = "MET:441358"           # "Halt of Caravans" (1850): a camel train on the dune
# al-Sufi's "Book of the Images of the Fixed Stars" (manuscripts of the 15th and 18th century): the very pages that name the stars
TAURUS = "MET:446297#taurus"     # the bull: «الدبران» is written next to its eye
LYRA = "MET:446297#lyra"         # the lyre: «النسر الواقع» written next to the biggest star
AQUILA = "MET:446297#aquila"     # the eagle: «النسر الطاير»
SUFI = "MET:446297#bears"        # a page of text and the Little Bear (the pole star)
ANDRO = "MET:452744#andromeda"   # Andromeda and the fish: where al-Sufi noted the "little cloud"

TITLE_PHOTO = MILKY
MUSIC = ["Investigations"]
TRAILS = "NASA:jsc2012e051505_alt"
ANDROMEDA = "NASA:PIA04921"

VIS = {
    ("cold", 0): dict(kind="duo", set="desert", mood_E="happy", props=[("1f9f3", "رحلة", 960, 250, 210)]),
    ("cold", 1): dict(kind="duo", set="desert", mood_P="smug", props=[("1f6cf", "بطانية", 960, 250, 210)]),
    ("cold", 2): dict(kind="duo", set="desert", mood_E="shock", props=[("1f525", "نار", 960, 250, 210)]),
    ("cold", 3): dict(kind="number", text="٤٠° الضهر", on="أربعين", photo=REDSAND),
    ("cold", 4): dict(kind="number", text="١٠° الفجر", on="لعشرة", photo=MILKY),
    ("cold", 6): dict(kind="photo", photo=DUNES, move="in"),
    ("cold", 8): dict(kind="duo", set="night", mood_P="smug", props=[("1f525", "نار", 860, 250, 180), ("1f9ca", "تلاجة", 1060, 250, 180)]),
    ("cold", 9): dict(kind="duo", set="night", mood_E="cry", arms_E="up"),
    ("c1", 0): dict(kind="number", text="+٢٠°", on="عشرين", photo=DUNES),
    ("c1", 1): dict(kind="number", text="≈ ٣٠°", on="تلاتين", photo=DUNES),
    ("c1", 2): dict(kind="duo", mood_E="shock", props=[("2600", "الصيف", 860, 250, 180), ("2744", "للشتا", 1060, 250, 180)]),
    ("c1", 4): dict(kind="duo", set="night", mood_E="shock", props=[("2753", "فين", 960, 250, 200)]),
    ("c1", 6): dict(kind="duo", set="night", mood_P="smug", props=[("2744", "للتلج", 960, 250, 210)]),
    ("c1", 7): dict(kind="duo", set="desert", mood_E="shock", arms_E="up", props=[("2744", "تلج", 960, 250, 220)]),
    ("c1", 10): dict(kind="number", text="≈ ٧٠° (الأرض)", on="سبعين", photo=REDSAND),
    ("c1", 11): dict(kind="duo", set="desert", mood_E="shock", props=[("1f373", "بيض", 960, 250, 210)]),
    ("c1", 13): dict(kind="photo", photo=MED, move="in"),
    ("c1", 14): dict(kind="photo", photo=MED, move="right", focus=(0.4, 0.6)),
    ("c2", 0): dict(kind="duo", mood_P="smug", props=[("1f4a8", "بخار", 960, 250, 210)]),
    ("c2", 3): dict(kind="duo", mood_P="smug", props=[("1f6cf", "البطانية", 960, 250, 210)]),
    ("c2", 4): dict(kind="duo", set="night", mood_P="smug", props=[("2b06", "بتطلع", 960, 250, 200)]),
    ("c2", 5): dict(kind="duo", set="night", mood_P="smug", props=[("2b07", "ويرجعه", 960, 250, 200)]),
    ("c2", 8): dict(kind="duo", mood_E="disgust", props=[("1f455", "والهدوم", 960, 250, 200)]),
    ("c2", 9): dict(kind="photo", photo=DUNES, move="right"),
    ("c2", 11): dict(kind="photo", photo=AIRGLOW, move="in"),
    ("c2", 12): dict(kind="duo", set="night", mood_E="cry", props=[("1f976", "غطا", 960, 250, 200)]),
    ("c2", 15): dict(kind="duo", set="night", mood_P="smug", props=[("2601", "غيم", 960, 230, 230)]),
    ("c3", 0): dict(kind="photo", photo=REDSAND, move="in"),
    ("c3", 2): dict(kind="duo", mood_E="happy", props=[("1f373", "الطاسة", 960, 250, 210)]),
    ("c3", 3): dict(kind="duo", mood_P="smug", props=[("1f4a7", "والمَيَّة", 960, 250, 210)]),
    ("c3", 5): dict(kind="duo", mood_E="smug", props=[("1f3d6", "البحر", 960, 250, 210)]),
    ("c3", 8): dict(kind="duo", mood_E="happy", props=[("1fa74", "بالشبشب", 960, 250, 210)]),
    ("c3", 11): dict(kind="duo", set="desert", mood_P="smug", props=[("26cf", "حفرتي", 960, 250, 200)]),
    ("c3", 12): dict(kind="number", text="ثابتة ليل ونهار", on="ثابتة", photo=DUNES),
    ("c3", 13): dict(kind="duo", set="desert", mood_E="happy", arms_E="cheer", props=[("2744", "تكييف", 960, 250, 200)]),
    ("c4", 1): dict(kind="duo", mood_P="smug", props=[("1f321", "حرارة", 960, 250, 210)]),
    ("c4", 2): dict(kind="duo", mood_E="shock", props=[("1f525", "حرارة", 960, 250, 200)]),
    ("c4", 4): dict(kind="duo", mood_P="smug", props=[("1f4f7", "وكاميرات", 960, 250, 210)]),
    ("c4", 5): dict(kind="duo", mood_E="happy", props=[("1f3ac", "أفلام", 960, 250, 210)]),
    ("c4", 7): dict(kind="duo", set="night", mood_E="happy", arms_E="cheer", props=[("2728", "منورة", 960, 250, 210)]),
    ("c4", 9): dict(kind="photo", photo=MILKY, move="in"),
    ("c4", 10): dict(kind="photo", photo=AIRGLOW, move="out"),
    ("c4", 13): dict(kind="duo", mood_P="smug", props=[("1f697", "العربية", 960, 250, 210)]),
    ("c4", 14): dict(kind="duo", mood_P="smug", props=[("1f4a7", "نقط", 960, 250, 200)]),
    ("c5", 0): dict(kind="photo", photo=DUNES, move="left"),
    ("c5", 1): dict(kind="duo", set="desert", mood_P="smug", props=[("1f98a", "الفنك", 960, 250, 210)]),
    ("c5", 3): dict(kind="number", text="≈ ١٥ سم", on="لطول"),
    ("c5", 4): dict(kind="duo", set="desert", mood_E="shock", props=[("270b", "إيدي", 960, 250, 200)]),
    ("c5", 5): dict(kind="duo", set="desert", mood_P="smug", props=[("2744", "مكيف", 960, 250, 200)]),
    ("c5", 7): dict(kind="duo", set="desert", mood_E="happy", props=[("1f98a", "ودان", 960, 250, 210)]),
    ("c5", 8): dict(kind="duo", set="desert", mood_P="smug", props=[("1f401", "والجربوع", 960, 250, 200)]),
    ("c5", 10): dict(kind="duo", set="night", mood_P="smug", props=[("1f401", "بالليل", 960, 260, 180)]),
    ("c5", 11): dict(kind="duo", set="night", mood_E="happy", props=[("1f319", "ليل", 960, 220, 200)]),
    ("c5", 12): dict(kind="duo", set="desert", mood_P="smug", props=[("1fab2", "خنفسة", 960, 250, 210)]),
    ("c5", 13): dict(kind="duo", set="desert", mood_P="smug", props=[("1f32b", "والضباب", 960, 230, 220)]),
    ("c5", 15): dict(kind="duo", set="desert", mood_E="shock", props=[("1f4a7", "بتشرب", 960, 250, 200)]),
    ("c5", 16): dict(kind="photo", photo=TENT, move="in"),
    ("c5", 18): dict(kind="photo", photo=CAMEL, move="in", focus=(0.5, 0.55)),
    ("c5", 19): dict(kind="duo", set="desert", mood_E="happy", props=[("1f42a", "لابس", 960, 250, 210)]),
    ("c6", 1): dict(kind="duo", mood_P="smug", props=[("1f9ca", "تلج", 960, 250, 210)]),
    ("c6", 2): dict(kind="duo", mood_E="shock", arms_E="up", props=[("1f50c", "كهربا", 960, 250, 200)]),
    ("c6", 4): dict(kind="photo", photo=MILKY, move="in"),
    ("c6", 5): dict(kind="duo", set="night", mood_P="smug", props=[("1f9ca", "تتجمد", 960, 250, 210)]),
    ("c6", 6): dict(kind="duo", set="night", mood_E="happy", arms_E="cheer", props=[("1f9ca", "التلاجة", 960, 250, 200)]),
    ("c6", 7): dict(kind="duo", mood_P="smug", props=[("1f54c", "القبة", 960, 250, 210)]),
    ("c6", 9): dict(kind="duo", mood_E="happy", props=[("1f366", "آيس", 960, 250, 210)]),
    ("c6", 11): dict(kind="duo", mood_P="smug", props=[("1f3e0", "دهانات", 960, 250, 210)]),
    ("c6", 15): dict(kind="duo", mood_E="happy", arms_E="cheer", props=[("1f4b8", "فاتورة", 960, 250, 200)]),
    ("c7", 0): dict(kind="photo", photo=REDSAND, move="out"),
    ("c7", 2): dict(kind="duo", set="desert", mood_E="shock", props=[("2744", "التلج", 960, 250, 200)]),
    ("c7", 3): dict(kind="photo", photo=TENT, move="right"),
    ("c7", 4): dict(kind="photo", photo=MILKY, move="in"),
    ("c7", 5): dict(kind="number", text="آلاف النجوم", on="آلاف", photo=MILKY),
    ("c7", 6): dict(kind="duo", set="night", mood_E="happy", props=[("1f30c", "التبانة", 960, 220, 230)]),
    ("c7", 8): dict(kind="duo", set="night", mood_E="happy", arms_E="cheer"),
    ("c7", 10): dict(kind="duo", set="night", mood_E="happy", props=[("1fa73", "شورت", 860, 250, 170), ("1f6cf", "وبطانية", 1060, 250, 170)]),
    ("c7", 11): dict(kind="duo", set="night", mood_P="smug", props=[("1f525", "النار", 960, 260, 210)]),
    ("c7", 12): dict(kind="duo", set="night", mood_P="smug", props=[("2601", "غيمت", 960, 220, 220)]),
    ("end", 0): dict(kind="photo", photo=REDSAND, move="in"),
    ("end", 1): dict(kind="photo", photo=MILKY, move="out"),
    ("end", 2): dict(kind="duo", set="night", mood_E="happy", arms_E="cheer", props=[("1f6cf", "البطانية", 960, 250, 210)]),
    ("end", 4): dict(kind="duo", set="night", mood_E="happy", props=[("1fa73", "والشورت", 960, 250, 200)]),
    ("c8", 0): dict(kind="photo", photo=MILKY, move="in"),
    ("c8", 2): dict(kind="photo", photo=DUNES, move="right"),
    ("c8", 4): dict(kind="photo", photo=CARAVAN, move="in"),
    ("c8", 6): dict(kind="duo", set="night", mood_P="smug", props=[("1f42a", "والجمل", 960, 250, 210)]),
    ("c8", 7): dict(kind="duo", set="night", mood_P="smug", props=[("2b50", "نجمة", 960, 200, 220)]),
    ("c8", 8): dict(kind="photo", photo=TRAILS, move="in"),
    ("c8", 10): dict(kind="photo", photo=TRAILS, move="out"),
    ("c8", 11): dict(kind="duo", set="night", mood_E="happy", props=[("1f300", "المروحة", 960, 230, 210)]),
    ("c8", 12): dict(kind="duo", set="night", mood_P="smug", props=[("1f9ed", "الشمال", 960, 250, 210)]),
    ("c8", 14): dict(kind="number", text="≈ ٣٠°", on="تلاتين", photo=MILKY),
    ("c8", 15): dict(kind="number", text="≈ ٢٢°", on="اتنين", photo=MILKY),
    ("c8", 16): dict(kind="duo", set="night", mood_E="happy", props=[("1f5fa", "خريطة", 960, 230, 200)]),
    ("c8", 17): dict(kind="duo", set="night", mood_P="smug", props=[("270b", "بإيديهم", 960, 250, 200)]),
    ("c8", 19): dict(kind="duo", set="night", mood_P="smug", props=[("1f4d6", "الكتب", 960, 250, 200)]),
    ("c8", 21): dict(kind="number", text="الدبران", on="الدبران", photo=TAURUS),
    ("c8", 22): dict(kind="number", text="النسر الواقع", on="الواقع", photo=LYRA),
    ("c8", 23): dict(kind="number", text="النسر الطاير", on="الطاير", photo=AQUILA),
    ("c8", 24): dict(kind="duo", set="night", mood_E="happy", arms_E="cheer", props=[("2728", "النجوم", 960, 210, 220)]),
    ("c8", 25): dict(kind="photo", photo=SUFI, move="in"),
    ("c8", 26): dict(kind="photo", photo=ANDRO, move="in", focus=(0.6, 0.4)),
    ("c8", 27): dict(kind="photo", photo=ANDROMEDA, move="in"),
    ("c8", 28): dict(kind="photo", photo=ANDROMEDA, move="out"),
    ("c8", 29): dict(kind="photo", photo=AIRGLOW, move="in"),
    ("c8", 31): dict(kind="duo", set="night", mood_E="happy", arms_E="cheer", props=[("1f6cf", "بطانية", 860, 250, 170), ("2b50", "نجوم", 1060, 220, 170)]),
}

PHOTO_POOL = [DUNES, REDSAND, MILKY, AIRGLOW, MED, TENT, CAMEL, CARAVAN, TAURUS, LYRA, AQUILA, SUFI, ANDRO, TRAILS, ANDROMEDA]
