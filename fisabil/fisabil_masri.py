# -*- coding: utf-8 -*-
"""Egyptian-colloquial (masri) layer for the Fi Sabil narration — automatic, applied to every script.

Why this exists: VoiceTut strips every incoming haraka before synthesis and re-adds diacritics only
for words in its own small table, so script tashkeel (e.g. نَفَس) never reached the model, and MSA
spellings (تظلم, ظلام, عميق with ق) were read the Standard-Arabic way. This module:
  1. lint(text)      -> refuses MSA vocabulary and UNDIACRITIZED meaning-critical words in a script
                        (so a نفس that could be read nafs/nafas can never slip through silently);
  2. tts_text(text)  -> builds the exact string the voice reads: Egyptian pronunciation spellings
                        (ق->ء, ذ->ز, ث->ت, ظ->ض where masri does it), full masri harakat, digits as
                        Egyptian words, author's explicit tashkeel preserved (synthesize(normalize=False));
  3. phone_penalty() -> scores the phoneme transcript of a take for MSA sounds Egyptians don't make
                        (ð θ, ق as /q/, ظ as /z/) and for the wrong side of a minimal pair (nafs vs nafas).
Captions keep normal Egyptian spelling for readers; only the spoken string uses phonetic respelling.
"""
import re

HARAKAT = re.compile(r"[ً-ْٰ]")
AR_TOK = re.compile(r"[ء-يً-ْٰ]+")


def bare(w):
    return HARAKAT.sub("", w)


# ---------------------------------------------------------------- 1) MSA -> masri vocabulary (linter)
MSA2MASRI = {
    "الآن": "دلوقتي", "ماذا": "إيه", "لماذا": "ليه", "كيف": "إزاي", "أين": "فين", "متى": "إمتى",
    "هذا": "ده", "هذه": "دي", "ذلك": "ده", "تلك": "دي", "هؤلاء": "دول", "الذي": "اللي", "التي": "اللي",
    "الذين": "اللي", "ليس": "مش", "ليست": "مش", "سوف": "هـ...", "جدا": "أوي", "جداً": "أوي", "نعم": "أيوه",
    "أريد": "عايز", "نريد": "عايزين", "فقط": "بس", "أيضا": "كمان", "أيضاً": "كمان", "ظلام": "ضلمة",
    "الظلام": "الضلمة", "مظلم": "ضلمة", "تظلم": "تضلم", "يظلم": "يضلم", "هتظلم": "هتضلم", "أظلمت": "ضلمت",
    "انطفأت": "انطفت", "انطفأ": "انطفى", "بأقصى": "على آخر...", "رأيت": "شفت", "ذهب": "راح", "جاء": "جه",
    "سيارة": "عربية", "حسنا": "ماشي", "حسناً": "ماشي", "كثير": "كتير", "كثيرا": "كتير", "ثلاثة": "تلاتة",
    "ثمانية": "تمنية", "ثمان": "تمن", "اثنان": "اتنين", "اثنين": "اتنين", "ثانية": "لحظة", "ثواني": "لحظات",
    "رئتك": "صدرك", "يوجد": "فيه", "لا يوجد": "مفيش", "هنا": None, "لكن": None,
}

# ---------------------------------------------------------------- 3) meaning-critical minimal pairs
# undiacritized stem -> {diacritized sense: (gloss, expected-phoneme regex)}; must be written WITH tashkeel.
V = "[aɛɑæeəɐʌ]"
AMBIG = {
    "نفس": {"نَفَس": ("breath", rf"n{V}f{V}s"), "نَفْس": ("self/same", rf"n{V}fs")},
    "علم": {"عِلْم": ("science", r"ʕ?[iɪe]lm"), "عَلَم": ("flag", rf"ʕ?{V}l{V}m")},
    "حب": {"حُبّ": ("love", r"ħ?[uʊo]b"), "حَبّ": ("seeds", rf"ħ?{V}b")},
    "شعر": {"شَعْر": ("hair", rf"ʃ{V}ʕ?r"), "شِعْر": ("poetry", r"ʃ[iɪe]ʕ?r")},
    "ملك": {"مَلِك": ("king", rf"m{V}l[iɪe]k"), "مَلَاك": ("angel", rf"m{V}l{V}ː?k")},
}

# ---------------------------------------------------------------- 2) Egyptian pronunciation lexicon
# bare token -> exact string the voice reads (masri harakat + masri consonants). Grows once per word;
# applied to every future script automatically. Captions are untouched.
EG_DIAC = {
    # function words / glue
    "لو": "لَو", "على": "عَلَى", "في": "فِي", "فيه": "فِيه", "من": "مِن", "مش": "مِش", "غير": "غِير",
    "بعد": "بَعْد", "وبعدها": "وِبَعْدَهَا", "ده": "دَه", "دي": "دِي", "يعني": "يَعْنِي", "كمان": "كَمَان",
    "وبس": "وِبَس", "بس": "بَس", "لأ": "لَأ", "تاني": "تَانِي", "فين": "فِين", "يلا": "يَلَّا",
    "عشان": "عَشَان", "لسه": "لِسَّه", "خلاص": "خَلَاص", "لينا": "لِينَا", "لعندك": "لِعَنْدَك",
    # time / numbers (masri: ث->ت already in spelling)
    "دلوقتي": "دِلْوَقْتِي", "فجأة": "فَجْأَة", "تمن": "تَمَن", "دقايق": "دَأَايِء", "آلاف": "آلَاف",
    "السنين": "السِّنِين", "طول": "طُول",
    # Set A vocabulary
    "الشمس": "الشَّمْس", "انطفت": "اِنْطَفِت", "هنعرف": "هَنِعْرَف", "لهوي": "لَهْوِي", "نجري": "نِجْرِي",
    "تجري": "تِجْرِي", "بسرعة": "بِسُرْعَة", "الدنيا": "الدُّنْيَا", "هتضلم": "هَتِضْلَم", "تضلم": "تِضْلَم",
    "ضلمة": "ضَلْمَة", "نور": "نُور", "السكة": "السِّكَّة", "والأرض": "وِالأَرْض", "الأرض": "الأَرْض",
    "تسيب": "تِسِيب", "مدارها": "مَدَارْهَا", "وتطير": "وِتْطِير", "بعيد": "بِعِيد", "خط": "خَطّ",
    "مستقيم": "مُسْتَئِيم",              # masri ق -> ء
    "آخر": "آخِر", "غروب": "غُرُوب", "التاريخ": "التَّارِيخ", "وفاتني": "وِفَاتْنِي", "أصوره": "أَصَوَّرُه",
    # Set B vocabulary
    "خد": "خُد", "عميق": "عَمِيء",          # masri ق -> ء
    "آخرك": "آخْرَك", "هوا": "هَوَا", "الهوا": "الهَوَا", "عادي": "عَادِي", "أكسجين": "أُكْسِجِين",
    "ذرات": "زَرَّات",                      # masri ذ -> ز
    "الفراعنة": "الفَرَاعْنَة", "عمره": "عُمْرُه", "مستعمل": "مِسْتَعْمِل", "الواحد": "الوَاحِد",
    "أكتر": "أَكْتَر", "خيالك": "خَيَالَك", "لفت": "لَفِّت", "كلها": "كُلَّهَا", "ووصلت": "وِوِصْلِت",
    "هاخد": "هَاخُد", "حياتي": "حَيَاتِي",
}

_ONES = ["", "واحد", "اتنين", "تلاتة", "اربعة", "خمسة", "ستة", "سبعة", "تمنية", "تسعة"]
_TEENS = {10: "عشرة", 11: "حداشر", 12: "اتناشر", 13: "تلاتاشر", 14: "اربعتاشر", 15: "خمستاشر",
          16: "ستاشر", 17: "سبعتاشر", 18: "تمنتاشر", 19: "تسعتاشر"}
_TENS = {2: "عشرين", 3: "تلاتين", 4: "اربعين", 5: "خمسين", 6: "ستين", 7: "سبعين", 8: "تمانين", 9: "تسعين"}
_HUND = {1: "مية", 2: "ميتين", 3: "تلتمية", 4: "ربعمية", 5: "خمسمية", 6: "ستمية", 7: "سبعمية", 8: "تمنمية", 9: "تسعمية"}


def _u100(n):
    if n < 10:
        return _ONES[n]
    if n < 20:
        return _TEENS[n]
    o, t = n % 10, n // 10
    return f"{_ONES[o]} و{_TENS[t]}" if o else _TENS[t]


def num2eg(n):
    """integer -> Egyptian colloquial words (0..999,999)."""
    n = int(n)
    if n == 0:
        return "صفر"
    parts = []
    th, n = divmod(n, 1000)
    if th:
        parts.append("ألف" if th == 1 else "ألفين" if th == 2 else f"{num2eg(th)} {'آلاف' if th <= 10 else 'ألف'}")
    h, n = divmod(n, 100)
    if h:
        parts.append(_HUND[h])
    if n:
        parts.append(_u100(n))
    return " و".join(parts)


# ---------------------------------------------------------------- linter
_PRE = ("وبال", "وال", "بال", "فال", "لل", "ال", "و", "ف", "ب", "ل")
_SUF = ("هم", "كم", "ها", "نا", "ه", "ك", "ي")


def _cores(b):
    """the word with any common proclitic and/or enclitic removed (بنفسه -> نفس), so an ambiguous stem is flagged
    only when it IS the word's core, never as a substring of another word (بنفسجي, بيسحب, حباية)."""
    heads = {b} | {b[len(p):] for p in _PRE if b.startswith(p) and len(b) - len(p) >= 2}
    return heads | {h[:-len(s)] for h in heads for s in _SUF if h.endswith(s) and len(h) - len(s) >= 2}


def lint(text):
    """returns list of problems; empty list = clean masri, unambiguous."""
    probs = []
    for tok in AR_TOK.findall(text):
        b = bare(tok)
        core = b[1:] if b[:1] in "وف" and len(b) > 3 else b
        for w in (b, core):
            if w in MSA2MASRI and MSA2MASRI[w]:
                probs.append(f"MSA '{tok}' -> masri '{MSA2MASRI[w]}'"); break
        for stem, senses in AMBIG.items():
            if tok == b and stem in _cores(b):
                opts = " / ".join(f"{d} ({g})" for d, (g, _) in senses.items())
                probs.append(f"ambiguous '{tok}': write the tashkeel — {opts}")
    return probs


# ---------------------------------------------------------------- generic masri consonants
# Colloquial Egyptian: ق -> glottal stop, ذ -> ز, ث -> س (learned words; core words are already spelled with ت),
# ظ -> ض. Applied to the SPOKEN string of every word not in QKEEP, so new words are handled automatically.
QKEEP = {"القرآن", "قرآن", "ثقافة", "الثقافة"}
_H = "\u064B-\u0652"


def masri_consonants(tok):
    if bare(tok) in QKEEP:
        return tok
    out = []
    for i, ch in enumerate(tok):
        if ch == "ق":
            nxt = tok[i + 1] if i + 1 < len(tok) else ""
            prv = tok[i - 1] if i else ""
            last = not re.sub(f"[{_H}]", "", tok[i + 1:])
            if last:
                ch = "ء"
            elif nxt == "\u0650" or prv == "\u0650" or nxt == "ي":
                ch = "ئ"
            else:
                ch = "أ"
        elif ch == "ذ":
            ch = "ز"
        elif ch == "ث":
            ch = "س"
        elif ch == "ظ":
            ch = "ض"
        out.append(ch)
    return "".join(out)


# ---------------------------------------------------------------- spoken string
def tts_text(text, base_lex=None):
    """script line -> exact string the voice reads (use with synthesize(normalize=False))."""
    base_lex = base_lex or {}
    text = re.sub(r"\d+", lambda m: num2eg(m.group()), text)
    text = text.replace("…", ". ").replace("؟!", "؟")          # a scripted beat (…) = a real pause

    def pick(tok):
        if HARAKAT.search(tok):                     # author wrote explicit tashkeel -> keep exactly
            b = bare(tok)
            return EG_DIAC.get(b, tok) if b == "ذرات" else tok
        b = tok
        if b in EG_DIAC:
            return EG_DIAC[b]
        if b in base_lex:
            return base_lex[b]
        if b[:1] == "و" and b[1:] in EG_DIAC:       # clitic و
            return "وِ" + EG_DIAC[b[1:]]
        return b

    def one(m):
        return masri_consonants(pick(m.group(0)))
    return re.sub(r"\s+", " ", AR_TOK.sub(one, text)).strip()


# ---------------------------------------------------------------- phoneme-level masri check
def phone_penalty(tts_str, phones):
    """penalty (0 = sounds Egyptian) from the wav2vec2 phoneme transcript of a take."""
    ph = phones.replace(" ", "")
    pen, why = 0.0, []
    inter = ph.count("ð") + ph.count("θ")                         # Egyptian colloquial has no interdentals
    if inter:
        pen += min(0.30, 0.10 * inter); why.append(f"interdental x{inter}")
    q_allowed = tts_str.count("ق")                                # only unconverted ق may be /q/
    qn = ph.count("q")
    if qn > q_allowed:
        pen += min(0.30, 0.08 * (qn - q_allowed)); why.append(f"MSA q x{qn - q_allowed}")
    if "ضْل" in tts_str or "ضَل" in tts_str:                        # ضلمة / تضلم must be d-l, not z/ð-l
        if re.search(rf"[zð]ˤ?{V}?l", ph) and not re.search(rf"dˤ?{V}?l", ph):
            pen += 0.25; why.append("ض said as ظ/z")
    for stem, senses in AMBIG.items():                            # minimal pairs: right sense must be heard
        for diac, (gloss, rx) in senses.items():
            k = tts_str.replace("\u0651", "").count(diac.replace("\u0651", ""))   # ignore shadda (النَّفَس)
            if not k:
                continue
            others = [r for d, (g, r) in senses.items() if d != diac]
            got = len(re.findall(rx, ph))
            wrong = sum(len(re.findall(r, ph)) for r in others)
            if stem == "نفس" and diac == "نَفَس":                  # nafs is a prefix-overlap of nafas; count strictly
                wrong = len(re.findall(rf"n{V}fs", ph))
            if got < k or wrong:
                pen += 0.30 * max(k - got, wrong, 1) / k; why.append(f"{diac} ({gloss}) heard wrong")
    return round(pen, 3), why
