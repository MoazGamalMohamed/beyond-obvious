# -*- coding: utf-8 -*-
"""Egyptian pronunciation that depends on the NEXT word (moaz, Dec 7 re-listen of the first December shorts).

Construct state (iḍāfa, Egyptian "-it"): when a noun in taa marbuta (ة) is followed by its genitive, the taa is SAID:
    سرعة الصاروخ = surʕit iṣ-ṣarūx      نقطة مية = nuʔṭit mayya      سرعة ضوافرك = surʕit ḍawafrak
    مِيَّة سنة = mīt sana (hundreds before a counted noun)
Everywhere else the taa is silent and the word ends in -a:
    البلحة الناشفة = il-balaḥa n-našfa (NOT "il-balaḥat"), حاجة تانية, عايزة نوم (participle + object).
A head right before an ال-word is usually construct, but not always (مستنية الشمس = participle + object), and a
genitive without ال (سرعة ضوافرك, كوباية لبن) cannot be told from an adjective (كوباية فاضية) by spelling. So every
pair "word-in-ة + next word" in a script is DECIDED BY HAND once, in CONSTRUCT or PLAIN below; `fs_make check` fails
on a pair that is in neither, and the voice input, the listener's target and the lexicon fingerprint all use the
decision. Function words after the ة-word (في, من, زي, ...) and the counted numbers 3-10 need no decision.
"""
import re

HAR = re.compile(r"[ً-ْٰ]")
VOWEL_MARKS = re.compile(r"[ً-ِْ]")          # every haraka except shadda
TOK = re.compile(r"[ء-يً-ْٰ]+|[،,.؟!…:]")
PUNCT = set("،,.؟!…:")

FUNC = set("في من على عن مع إلا زي بس ولا لو لما اللي ده دي دول هو هي يا أو عشان بعد قبل فوق تحت ورا قدام جنب "
           "كده خالص أوي بجد كمان برضه تاني لسه هنا هناك بالظبط وبس واحدة واحد".split())
NUMBERS = set("تلاتة أربعة خمسة ستة سبعة تمانية تسعة عشرة واحدة".split())

# construct (the taa is said: -it / hundreds -īt)
CONSTRUCT = {
    ("بتاعة", "المخ"), ("خريطة", "اللسان"), ("ريحة", "دخان"), ("سنة", "ألف"), ("سنة", "ألفين"), ("وسنة", "ألفين"), ("سنة", "واحد"), ("سنة", "اتنين"), ("سنة", "تلاتة"), ("عيلة", "ملوك"), ("قماشة", "الماتادور"), ("ليلة", "الامتحان"), ("مية", "جسمه"), ("وردية", "ليل"), ("ساعة", "ما"),   # January films (Dec 9): iḍāfa, taa said (-it)
    ("رمشة", "العين"),   # A54 (Dec 8 reword): ramšit il-ʕēn
    ("شوية", "مية"),
    # moaz Dec 14 19:41Z: the number مية before a counted noun is said mīt («مِيت درجة»), never mīya
    ("مية", "درجة"), ("مية", "مرة"), ("مية", "سنة"), ("مية", "كيلو"), ("مية", "متر"), ("مية", "جنيه"), ("مية", "ألف"), ("مية", "مليون"), ("سبعمية", "مرة"), ("وسبعمية", "مرة"), ("ومعادلة", "أينشتاين"),   # F01 c4 (Dec 9 reword): «شوية مَيَّة» = šwayyit mayya
    # head before an ال-word
    ("ناحية", "الشرق"), ("مية", "البحر"), ("مية", "الأرض"), ("معرفة", "الوشوش"), ("محطة", "الفضاء"),
    ("للحظة", "الهجمة"), ("قلة", "النوم"), ("فرقعة", "البالونة"), ("فاتورة", "الكهربا"), ("علامة", "الزائد"),
    ("شعرة", "الراس"), ("شعرة", "الحاجب"), ("سنة", "المريخ"), ("سكة", "الدم"), ("سرعة", "النور"),
    ("ريحة", "المطر"), ("ريحة", "الكتاب"), ("ريحة", "الدم"), ("دودة", "الودن"),
    ("بطلة", "الكسل"), ("بسرعة", "القطر"), ("بسرعة", "الصاروخ"), ("إبرة", "النحلة"),
    ("إبرة", "الدبور"),
    # genitive without ال (indefinite / suffixed / number)
    ("حباية", "رمل"), ("حباية", "فشار"), ("نقطة", "مية"), ("كوباية", "لبن"), ("كوباية", "شاي"), ("فقاعة", "غاز"),
    ("فرقة", "موسيقى"), ("حتة", "حلاوة"), ("سرعة", "ضوافرك"), ("رمشة", "عيني"), ("حياة", "أجدادنا"),
    ("أنبوبة", "إزاز"), ("أسطوانة", "دهب"), ("خوذة", "حد"), ("لدرجة", "إنها"),
    ("بسرعة", "ألف"), ("بسرعة", "مية"), ("سرعة", "مية"), ("سرعة", "ألف"), ("بقوة", "مية"), ("نقطة", "ضعف"), ("حتة", "الموج"), ("حتة", "أمان"), ("ناحية", "الشط"), ("مية", "سنة"), ("مية", "ألف"), ("مية", "كيلو"), ("تلتمية", "مليون"), ("وربعمية", "كيلو"), ("رحلة", "شغل"), ("تلتمية", "كيلو"), ("بطارية", "عربيتك"),  # moaz Dec17 T003/P014: iḍāfa, taa said (-it)
}
# not construct (the taa stays silent: -a)
PLAIN = {
    ("زحافة", "خشب"),   # moaz Dec 20 (film F01): «زحافة خشب» ends in haa (zaḥḥaafa xashab), NOT -it: noun + its material is not a construct
    ("حرارة", "جسمك"), ("حرارة", "الأوضة"), ("حرارة", "آلاف"),   # moaz Dec 12: حرارة keeps its -a (haa), never -it
    ("سنة", "صبر"), ("سنة", "نوم"), ("مقبرة", "عمرها"), ("علاقة", "بمرض"), ("إجازة", "صغيرة"), ("بطريقة", "جديدة"), ("بغلطة", "أصغر"), ("بمية", "ورمل"), ("بمية", "وصابون"), ("تيتة", "أول"), ("حاجة", "أغرب"), ("حاجة", "بتبقى"), ("حاجة", "عبقرية"), ("حاجة", "وأنا"), ("حتة", "تتأذي"), ("حتة", "فيه"), ("حتة", "معينة"), ("حجارة", "جوه"), ("خلية", "عصبية"), ("دقيقة", "تقريبا"), ("دورة", "حوالي"), ("دورة", "فيها"), ("رسمة", "لتمثال"), ("ريحة", "قوية"), ("ساعة", "ونص"), ("شوية", "بشوية"), ("صاحية", "لحد"), ("صغيرة", "تتأذي"), ("طرة", "للهرم"), ("عارفة", "إننا"), ("عايزة", "أفتكر"), ("فرقة", "ليها"), ("فكرة", "إن"), ("قادرة", "أعد"), ("قادرة", "تتحركي"), ("قماشة", "حمرا"), ("قماشة", "زرقا"), ("كاملة", "للعمال"), ("كلمة", "تانية"), ("كوباية", "وأتعب"), ("كورة", "تقريبا"), ("لاقية", "المفاتيح"), ("متأكدة", "منها"), ("مدينة", "كاملة"), ("مرة", "بتحلمي"), ("مسافة", "كبيرة"), ("مسلة", "ناقصة"), ("مية", "قدامها"), ("مية", "وستة"), ("وتلاتة", "وعشرين"), ("وستة", "وأربعين"), ("نايمة", "أكتر"), ("مية", "وسبعين"),   # January films (Dec 9): adjective / verb / preposition / number follows
    ("مية", "محبوسة"), ("فقاعة", "صغيرة"),   # noun + adjective (FS-B07, FS-B18, Dec 7)
    ("حاجة", "بتكبس"), ("حشرة", "أطول"), ("مسلة", "نايمة"), ("عارفة", "تتحركي"),   # «مفيش حاجة بتكبس», «حشرة أطول من الحمامة»: plain -a (A23/A31 rewords, Dec 9)
    ("مصدقة", "الكلام"), ("قماشة", "لونها"), ("مية", "ورمل"), ("مية", "وصابون"),   # «مَيَّة ورمل وحبال», «مَيَّة وصابون»: "water and ...", plain -a (film rewords, Dec 9)
    ("مية", "طول"),   # «بسرعة مِيَّة طول السكة»: 100 km/h + adverb "the whole way" (FS-A11, Dec 7)
    ("طاقة", "كبيرة"),   # noun + adjective (FS-A24, Dec 7)
    ("حاجة", "مخك"), ("حاجة", "هتعملها"), ("مية", "وتمانين"), ("دقيقة", "لدقيقتين"), ("شغالة", "شوية"), ("لحظة", "بتروح"),   # J01 car in water (Dec 12)
    ("مية", "كتير"), ("فاكرة", "إن"), ("مية", "غامقة"), ("غامقة", "وهادية"), ("حاجة", "بتعوم"), ("خطوة", "بره"), ("خطوة", "برّه"),   # J02/J03 (Dec 12)
    ("حاجة", "أسرع"),   # A54: ḥāga asraʕ
    ("شايفة", "الريموت"),   # A51: participle + object
    ("طالعة", "جبل"),       # A47: participle + object, ṭalʕa gabal (Jan rewording)
    ("تخينة", "شوية"), ("فيونكة", "تمسك"),      # U07: adjective + adverb, tixīna šwayya
    ("حاجة", "هتطير"), ("حاجة", "عاشت"), ("صغيرة", "سافرت"), ("مادة", "بتلخبط"), ("خطوة", "خطوة"), ("تانية", "بتشغل"),   # subject + verb (January rewords, Dec 8)
    ("للناحية", "التانية"), ("للأوضة", "اللي"), ("لحظة", "الأول"), ("مستنية", "الشمس"), ("سامعة", "البحر"),
    ("تمانية", "وستين"), ("مية", "وستين"), ("ماشية", "بسرعة"), ("حاجة", "تانية"), ("واقفة", "مكانها"),
    ("واقفة", "فوقك"), ("واحدة", "وخلاص"), ("واحدة", "منها"), ("نملة", "بتاعتي"), ("نطة", "نص"), ("ناوية", "أوصل"),
    ("نازلة", "بالجاروف"), ("مية", "وسبعين"), ("مية", "قليلة"), ("مية", "صغيرة"), ("مية", "بسرعة"),
    ("مليانة", "مية"), ("مليانة", "غاز"), ("مقبرة", "فرعونية"), ("مضروبة", "بسلاح"), ("مسافرة", "خط"),
    ("مساحة", "أصغر"), ("مركبة", "صغيرة"), ("مرة", "كل"), ("متقسمة", "لستين"), ("مادة", "بتقتل"),
    ("مادة", "بتضحك"), ("لحفرة", "سودا"), ("كوباية", "فاضية"), ("قوة", "تشيل"), ("فيونكة", "هتتفك"),
    ("فرصة", "يطلع"), ("عمارة", "عشر"), ("عمارة", "سبع"), ("عطشانة", "أكتر"), ("عضلة", "صغيرة"),
    ("عايزة", "نوم"), ("عايزة", "كوباية"), ("عايزة", "ديل"), ("عارفة", "أنزل"), ("طيارة", "واقفة"),
    ("طيارة", "جناحها"), ("طويلة", "نلمها"), ("طبقة", "رفيعة"), ("طالعة", "أعلى"), ("صورة", "قديمة"),
    ("صفقة", "حلوة"), ("صفحة", "جديدة"), ("صغيرة", "مليانة"), ("صغيرة", "طلعت"), ("صغيرة", "تنور"),
    ("صغيرة", "بتشد"), ("شوية", "وأنام"), ("شوية", "بنفسجي"), ("شوية", "بسبب"), ("شعرة", "ليها"),
    ("شعرة", "لفوق"), ("شرارة", "صغيرة"), ("شايفة", "فيه"), ("شايفة", "خرم"), ("سنة", "ومستخبي"),
    ("سنة", "طقطقة"), ("سبعة", "وعشرين"), ("سباحة", "كبير"), ("ساعة", "وربع"), ("سادسة", "اسمها"),
    ("زعلانة", "والله"), ("رسالة", "نبعتها"), ("رحلة", "للمشتري"), ("رايحة", "جاية"), ("راضية", "تخلص"),
    ("راجعة", "أنام"), ("دافعة", "فلوس"), ("حشرة", "طيارة"), ("حشرة", "أكبر"), ("حساسة", "ليها"),
    ("حتة", "مابتشوفش"), ("حتة", "صغيرة"), ("حافظة", "ميعادك"), ("حاسة", "غير"), ("حاسة", "سادسة"),
    ("حاجة", "هتجري"), ("حاجة", "لنص"), ("حاجة", "لبره"), ("حاجة", "حلوة"), ("حاجة", "تسبقها"),
    ("حاجة", "أكتر"), ("جاية", "منين"), ("جاية", "ليه"), ("جاية", "لآخر"), ("جاية", "أشرب"), ("جامعة", "ونجح"),
    ("جاذبية", "بتكبس"), ("تلتمية", "وستين"), ("تانية", "بتنبه"), ("بمية", "وتمانين"), ("بلية", "صغيرة"),
    ("بعيدة", "عنها"), ("بطلة", "أولمبية"), ("بطارية", "ماشية"), ("بسرعة", "والإجازة"), ("بسرعة", "هتحتاجي"),
    ("بسرعة", "كبيرة"), ("برتقانة", "تانية"), ("باينة", "والشمس"), ("إشاعة", "مشهورة"), ("ربعمية", "وستين"),
    ("أجازة", "زيادة"), ("بريمة", "زيها"),
}


def split(text):
    """script line -> (Arabic word tokens, set of word indices followed by punctuation)."""
    toks, breaks = [], set()
    for t in TOK.findall(text):
        if t in PUNCT:
            if toks:
                breaks.add(len(toks) - 1)
        else:
            toks.append(t)
    return toks, breaks



# Dec 17 18:2xZ: registration of stories T003-T107 + PoD P001-P090 never decided these pairs (EC.undecided), and an
# undecided noun+noun pair without ال defaults to PLAIN -a ("sitra nagaa"): decided by hand, noun + noun = iḍāfa (-it)
CONSTRUCT |= {
    ("برية", "أمريكا"), ("بسرعة", "ستين"), ("بعاصفة", "تلج"), ("حرارة", "تلاتاشر"), ("حياة", "ملايين"), ("رحلة", "استكشاف"),
    ("رحلة", "رعب"), ("رحلة", "صيد"), ("سترة", "نجاة"), ("سحابة", "نار"), ("سفينة", "أولمبيك"), ("سفينة", "بريتانيك"),
    ("سفينة", "إنقاذ"), ("سفينة", "استكشاف"), ("سفينة", "شحن"), ("سفينة", "صيد"), ("سكة", "حديد"), ("شبكة", "جواسيس"),
    ("شوية", "عدة"), ("شوية", "هوا"), ("ضلمة", "كحل"), ("طبقة", "تلج"), ("طيارة", "إنقاذ"), ("طيارة", "بحث"), ("طيارة", "ركاب"),
    ("طيارة", "عيلته"), ("عاصفة", "تلج"), ("عضمة", "دراعه"), ("عملية", "زرع"), ("عيلة", "روبرتسون"), ("غابة", "سيبيريا"),
    ("غابة", "شجر"), ("فرقة", "إعدام"), ("قمة", "إيفرست"), ("قمة", "جبل"), ("كبسولة", "حديد"), ("مجموعة", "جنود"),
    ("محطة", "صيد"), ("مدينة", "ستراسبورج"), ("مدينة", "نيويورك"), ("مركبة", "أبولو"), ("مركبة", "فضا"), ("مزرعة", "عيلته"),
    ("مضيفة", "طيران"), ("منطقة", "حرب"), ("موجة", "تسونامي"), ("وحرارة", "جسمها"), ("وشوية", "مية"), ("وطبلة", "ودنه"),
    ("خيمة", "بدو"), ("معجزة", "نهر"),
    # Physics of Danger P001-P011, P040-P090
    ("إزازة", "حاجة"), ("إزازة", "شرب"), ("بحاجة", "خشب"), ("بقوة", "أضعاف"), ("حالة", "رعب"), ("حمولة", "عربية"),
    ("ريحة", "حريق"), ("ريحة", "غاز"), ("ساعة", "سماع"), ("سرعة", "خمسين"), ("طاقة", "حركة"), ("طبقة", "رملة"),
    ("عربية", "نقل"), ("فلينة", "إزازة"), ("كوباية", "مية"), ("كورة", "نار"), ("نضارة", "كسوف"), ("بسرعة", "خمسة"),
    ("بسرعة", "عربية"), ("عدسة", "عينك"), ("عضلة", "رجلك"), ("قبضة", "إيدك"), ("مساحة", "رجلك"), ("ناحية", "رجليك"),
    ("ناحية", "وشك"),
    # Films F04-F11 (Dec 17)
    ("أغطية", "توابيت"), ("بردية", "إيبرس"), ("بحيرة", "فيكتوريا"), ("بحيرة", "ناصر"), ("بمحطة", "كهربا"), ("جارة", "درب"),
    ("جايزة", "نوبل"), ("حتة", "إزاز"), ("حتة", "خشب"), ("حتة", "صحرا"), ("حتة", "ملح"), ("حلة", "شوربة"), ("رائدة", "فضا"),
    ("ساعة", "مية"), ("ساعة", "ضل"), ("ساعة", "حيطة"), ("ساعة", "مشي"), ("ساعة", "جسمك"), ("شرارة", "كهربا"),
    ("صورة", "مصر"), ("طرمبة", "عضلات"), ("طريقة", "شوفك"), ("كلمة", "بقرة"), ("كلمة", "جغرافيا"), ("كلمة", "ملح"),
    ("وكلمة", "سلطة"), ("معلقة", "شاي"), ("مقبرة", "سننموت"), ("نتيجة", "تلتمية"), ("نتيجة", "نجوم"), ("نقطة", "دم"),
    ("واحة", "سيوة"), ("وخريطة", "نجوم"), ("وشوية", "حساب"), ("وحدة", "طول"), ("شوية", "غلطات"),
}
PLAIN |= {("مساعدة", "الأول"), ("مقفولة", "الأكسجين"), ("منورة", "النور"), ("قافلة", "الطريق"), ("مالية", "المكان"),
          ("وفجأة", "البركان")}   # participle / adverb before ال: no iḍāfa


def _definite(b):
    return b.startswith("ال") or b.startswith("لل") or (len(b) > 3 and b[0] in "وبفك" and b[1:3] == "ال")


def pairs(text):
    """every (index, head, next) where head ends in ة, is indefinite and is followed by a word in the same phrase."""
    toks, breaks = split(text)
    out = []
    for i in range(len(toks) - 1):
        h, n = HAR.sub("", toks[i]), HAR.sub("", toks[i + 1])
        if i in breaks or not h.endswith("ة") or _definite(h):
            continue
        out.append((i, h, n))
    return out


def _possessed(n):
    """moaz Dec 17 (P014 «بطارية عربيتك», "the thousandth time"): a ة-noun followed by a POSSESSED noun (your car, my
    hand) is always a construct: battariyyit ʕarabiitak. Known from the lexicon gloss (your/my/his/her/our/their X)."""
    try:
        from eg_lexicon import LEX
    except Exception:
        return False
    e = LEX.get(n)
    return bool(e) and bool(re.match(r"(your|my|his|her|our|their) ", e[1] or ""))


_HUND = re.compile(r"^[وبلف]?(تلت|ربع|أربع|اربع|خمس|ست|سبع|تمن|تسع)?مية$")
_NUMW = set(("واحد واحدة اتنين تلاتة تلات أربعة أربع خمسة خمس ستة ست سبعة سبع تمانية تمان تسعة تسع عشرة عشر حداشر "
             "اتناشر تلتاشر أربعتاشر خمستاشر ستاشر سبعتاشر تمنتاشر تسعتاشر عشرين تلاتين أربعين خمسين ستين سبعين "
             "تمانين تسعين ونص وربع").split())


def _hundred_head(tok, h, n):
    """moaz Dec 17 17:52Z (T005 «ربعمية شخص» = rubʕumiit šaxṣ, "with taa"): ANY hundreds word before the counted noun
    is a construct (-mīt), not only the pairs listed in CONSTRUCT. Before another number (وتمنتاشر) it stays -miyya.
    Plain «مية» counts only when vowelled as the number (مِيَّة); «مَيَّة» is water."""
    m = _HUND.match(h)
    if not m or n in FUNC:
        return False
    if not m.group(1) and "ِ" not in tok:
        return False
    nb = n[1:] if n.startswith("و") else n
    # Jan 2 2027: «تلتمية ألف كيلو», «أربعمية مليون» count thousands / millions = tultumiit alf, like any counted noun
    return n not in _NUMW and nb not in _NUMW and n != "ألفين"


# Jan 2 2027 («إنتي شايفة الشمس», «الناس محتاجة الملح» were voiced shayfit / miHtaagit): an active participle + its object
# is never iḍāfa, the ة stays silent (shayfa sh-shams)
PARTICIPLE = set("شايفة عايزة محتاجة فاكرة عارفة لابسة ماسكة شايلة واخدة سامعة حاطة راكبة فاهمة حافظة ناسية مستنية لاقية "
                 "قادرة جايبة كاتبة مالية مغطية متغطية مصدقة حاسة ضاربة قافلة فاتحة سايبة رامية مخبية واكلة شاربة قارية دارسة "
                 "داخلة خارجة طالعة نازلة رايحة جاية ماشية قاعدة واقفة نايمة".split())

CONSTRUCT |= {  # Jan 2 2027, read through F01-F11: noun + its genitive, the ة is said as t
    ("سنة", "تمنمية"), ("وسنة", "ألف"), ("مية", "بيت"), ("ناحية", "بحيرة"), ("ناحية", "مية"), ("ناحية", "نار"),
    ("قاعدة", "واحد"),   # P022 «قاعدة واحد لأربعة» = the one-to-four rule
}


def construct_set(text):
    out = set()
    toks, _br = split(text)
    for i, h, n in pairs(text):
        if _hundred_head(toks[i], h, n) and (h, n) not in PLAIN:
            out.add(i)
        elif (h, n) in CONSTRUCT or ((h, n) not in PLAIN and _possessed(n)):
            out.add(i)
        elif h in ("بتاعة", "وبتاعة") and n not in FUNC and (h, n) not in PLAIN:
            out.add(i)                              # «بتاعة X» = bitaaʕit X, always (Jan 2 2027: «بتاعة كل سنة», «بتاعة حد»)
        elif (h, n) not in PLAIN and n.startswith("ال") and n not in FUNC and h not in NUMBERS and h.lstrip("وف") not in PARTICIPLE and h not in PARTICIPLE:
            out.add(i)                              # undecided pair (fs_make check refuses these): iḍāfa default
    return out


# Dec 17 23:2xZ P015 L1 «كل حاجة جواك بتقولك»: «جواك» (inside you) is an adverb, not a possessed noun -> plain «حاجة»
PLAIN |= {("حاجة", "جواك"), ("حاجة", "قدامه"), ("حاجة", "طويلة"), ("إزازة", "مقفولة"), ("معلومة", "ممكن")}   # all plain (adverb / adjective / verb)
PLAIN |= {("حقنة", "تمرين")}   # F0907 L14 «كل حقنة تمرين لجيش جسمِك»: every shot IS a training (predicate), not "a training shot"
# Dec 18 20:1xZ A42 L0 «إيه أبعد حاجة الإنسان بعتها»: a relative clause (the thing humans sent), not iḍāfa -> plain «حاجة»
PLAIN |= {("حاجة", "الإنسان")}
CONSTRUCT |= {("حبة", "رمل")}   # A35 «لكل حبة رمل»: a grain OF sand
PLAIN |= {("نقطة", "ثابتة"), ("مرة", "وخلاص"), ("ثابتة", "مكانها")}   # adjective / adverb
PLAIN |= {("إشارة", "لعضلاتك")}   # B25: a signal TO your muscles (preposition), no iḍāfa
PLAIN |= {("قاعدة", "مكاني")}   # A37: participle + "in my place", no iḍāfa
PLAIN |= {("وفجأة", "السلم")}   # P022: adverb before the subject

def undecided(text):
    """pairs a writer must decide (fs_make check fails on them)."""
    return [(h, n) for i, h, n in pairs(text)
            if (h, n) not in CONSTRUCT and (h, n) not in PLAIN and n not in FUNC and h not in NUMBERS
            and not _HUND.match(h)]          # hundreds are decided by _hundred_head (-miyya before a number, -mīt before a noun)


def as_construct(diac):
    """verified vocalization of a ة-noun -> its construct form: سُرْعَة -> سُرْعِت, مَيَّة -> مَيِّت,
    حَيَاة -> حَيَات, hundreds مِيَّة / رُبْعُمِيَّة -> مِيت / رُبْعُمِيت (mīt sana)."""
    b = HAR.sub("", diac)
    if b in ("سنة", "وسنة"):                 # moaz Dec 16 17:18Z: «سنة ألفين» = sanat, fatha on ن (never sanit)
        return diac[:diac.rfind("ة")].rstrip("\u064e") + "\u064eت"
    k = diac.rfind("م")
    if b.endswith("مية") and k >= 0 and diac[k + 1:k + 2] == "\u0650":     # mi-yya (hundred), not ma-yya (water)
        return diac[:k] + "مِيت"
    m = re.search(r"([ً-ْ]*)ة([ً-ْ]*)$", diac)
    if not m:
        return diac
    keep = "ّ" if "ّ" in m.group(1) else ""
    stem = diac[:m.start()]
    if stem.endswith("ا"):
        return stem + keep + "ت"
    return stem + keep + "ِت"
