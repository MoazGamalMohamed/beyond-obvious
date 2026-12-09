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
    ("رمشة", "العين"),   # A54 (Dec 8 reword): ramšit il-ʕēn
    # head before an ال-word
    ("ناحية", "الشرق"), ("مية", "البحر"), ("مية", "الأرض"), ("معرفة", "الوشوش"), ("محطة", "الفضاء"),
    ("للحظة", "الهجمة"), ("قلة", "النوم"), ("فرقعة", "البالونة"), ("فاتورة", "الكهربا"), ("علامة", "الزائد"),
    ("شعرة", "الراس"), ("شعرة", "الحاجب"), ("سنة", "المريخ"), ("سكة", "الدم"), ("سرعة", "النور"),
    ("ريحة", "المطر"), ("ريحة", "الكتاب"), ("ريحة", "الدم"), ("دودة", "الودن"), ("حرارة", "الأوضة"),
    ("حاجة", "الإنسان"), ("بطلة", "الكسل"), ("بسرعة", "القطر"), ("بسرعة", "الصاروخ"), ("إبرة", "النحلة"),
    ("إبرة", "الدبور"),
    # genitive without ال (indefinite / suffixed / number)
    ("حباية", "رمل"), ("حباية", "فشار"), ("نقطة", "مية"), ("كوباية", "لبن"), ("كوباية", "شاي"), ("فقاعة", "غاز"),
    ("فرقة", "موسيقى"), ("حتة", "حلاوة"), ("سرعة", "ضوافرك"), ("رمشة", "عيني"), ("حياة", "أجدادنا"),
    ("أنبوبة", "إزاز"), ("أسطوانة", "دهب"), ("خوذة", "حد"), ("حرارة", "آلاف"), ("لدرجة", "إنها"),
    ("بسرعة", "ألف"), ("بسرعة", "مية"), ("مية", "سنة"), ("مية", "ألف"), ("مية", "كيلو"), ("تلتمية", "مليون"), ("وربعمية", "كيلو"),
}
# not construct (the taa stays silent: -a)
PLAIN = {
    ("مية", "محبوسة"), ("فقاعة", "صغيرة"),   # noun + adjective (FS-B07, FS-B18, Dec 7)
    ("مية", "طول"),   # «بسرعة مِيَّة طول السكة»: 100 km/h + adverb "the whole way" (FS-A11, Dec 7)
    ("طاقة", "كبيرة"),   # noun + adjective (FS-A24, Dec 7)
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


def construct_set(text):
    out = set()
    for i, h, n in pairs(text):
        if (h, n) in CONSTRUCT:
            out.add(i)
        elif (h, n) not in PLAIN and n.startswith("ال") and h not in NUMBERS:
            out.add(i)                              # undecided pair (fs_make check refuses these): iḍāfa default
    return out


def undecided(text):
    """pairs a writer must decide (fs_make check fails on them)."""
    return [(h, n) for i, h, n in pairs(text)
            if (h, n) not in CONSTRUCT and (h, n) not in PLAIN and n not in FUNC and h not in NUMBERS]


def as_construct(diac):
    """verified vocalization of a ة-noun -> its construct form: سُرْعَة -> سُرْعِت, مَيَّة -> مَيِّت,
    حَيَاة -> حَيَات, hundreds مِيَّة / رُبْعُمِيَّة -> مِيت / رُبْعُمِيت (mīt sana)."""
    b = HAR.sub("", diac)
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
