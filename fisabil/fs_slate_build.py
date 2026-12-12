# -*- coding: utf-8 -*-
"""فى سبيل العلم — slate -> storyboard generator.

Reads a slate file (slate/*.txt) where each episode is:

    @FS-A57 | <title with one topical emoji> | <date>
    E: <spoken line>
    P: <spoken line>
    ...

and writes eps/FS_<code>.py in the house data-driven format (fs_auto BEATS),
so every pending short/ultra has its full VISUAL build before the voice exists.
The render still needs the verified voice for word timing (fs_make), so this only
authors the picture: one beat per spoken line, a topical Noto emoji on the word it
names, the headline number slammed on screen, hook sticker + payoff react, a
curiosity-gap cover (HEADER), a follow nudge (NUDGE, shown after the payoff) and an
open-loop pinned comment (PIN).

Usage:
    python -I fs_slate_build.py slate/feb_shorts.txt            # write all episodes in the slate
    python -I fs_slate_build.py slate/mar_ultras.txt --ultra    # ultra-short format (2 lines, on-screen nudge)
    python -I fs_slate_build.py slate/feb_shorts.txt --check    # build + import-check, do not keep files that fail

Screen text (HEADER / stickers / labels / numbers) is pulled verbatim from the
spoken line or the title, so it is always consistent with the script and passes the
masri linter. Nothing here voices or touches the pronunciation gate.
"""
import os, sys, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fisabil_masri as MS

EPS_DIR = os.path.join(HERE, "eps")
HARAKAT = re.compile(r"[ً-ْٰـ]")
AR = re.compile(r"[ء-ي]")


def bare(w):
    return HARAKAT.sub("", w)


_CLI = ("وبال", "وال", "بال", "فال", "لل", "ال", "و", "ف", "ب", "ل")
_DANGLE = {"في", "من", "كل", "على", "عن", "مع", "زي", "قد", "و", "ف", "ب", "ل", "لـ",
           "تلات", "تلاتة", "اربع", "اربعة", "خمس", "كام", "حوالي", "أكتر", "اكتر", "لحد"}


def _norm(b):
    return b.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي")


def strip_clitics(w):
    b = _norm(bare(w))
    for p in _CLI:
        if b.startswith(p) and len(b) - len(p) >= 2:
            return b[len(p):]
    return b


# ----------------------------------------------------------------- Noto emoji codes
def emoji_code(s):
    """emoji string -> Noto Emoji file code (lowercase hex, ZWJ/VS kept, joined by _)."""
    cps = [f"{ord(c):x}" for c in s if ord(c) > 0x2000 and c not in ("︎",)]
    return "_".join(cps)


# topical keyword (bare Arabic) -> Noto code. Used for the per-line prop; if a line
# matches none, the episode's title emoji is used (always on-topic).
KW = {
    # sky / space
    "قمر": "1f315", "القمر": "1f315", "شمس": "2600_fe0f", "الشمس": "2600_fe0f", "نجم": "2b50", "نجمة": "2b50",
    "نجوم": "2b50", "النجوم": "2b50", "كوكب": "1fa90", "الكواكب": "1fa90", "مريخ": "1f534", "المريخ": "1f534",
    "زحل": "1fa90", "بلوتو": "1fa90", "نبتون": "1f535", "أورانوس": "1f535", "المشتري": "1f7e0", "فضاء": "1f680",
    "الفضاء": "1f680", "الفضا": "1f680", "صاروخ": "1f680", "نيزك": "2604_fe0f", "صخرة": "1faa8", "مجرة": "1f30c",
    "الأرض": "1f30d", "أرض": "1f30d", "مدار": "1f6f0_fe0f",
    # weather / water
    "برق": "26a1", "البرق": "26a1", "سحاب": "2601_fe0f", "سحابة": "2601_fe0f", "السحابة": "2601_fe0f", "مطر": "1f327_fe0f",
    "هوا": "1f4a8", "الهوا": "1f4a8", "ريح": "1f4a8", "عاصفة": "1f32a_fe0f", "اعصار": "1f32a_fe0f",
    "تلج": "2744_fe0f", "التلج": "2744_fe0f", "جليد": "1f9ca", "بحر": "1f30a", "البحر": "1f30a", "مية": "1f4a7",
    "المية": "1f4a7", "نيل": "1f30a", "موجة": "1f30a", "قوس": "1f308", "غروب": "1f307", "ضهر": "2600_fe0f",
    # earth / nature
    "جبل": "26f0_fe0f", "جبال": "26f0_fe0f", "افرست": "1f3d4_fe0f", "بركان": "1f30b", "صحرا": "1f3dc_fe0f",
    "الصحرا": "1f3dc_fe0f", "رمل": "1f3dc_fe0f", "رملة": "1f3dc_fe0f", "شجرة": "1f332", "شجر": "1f333", "ورق": "1f342",
    "نبات": "1f331", "تراب": "1fab4", "صدف": "1f41a", "أصداف": "1f41a", "هرم": "1f53a", "الأهرامات": "1f3db_fe0f",
    "وادي": "1f3de_fe0f",
    # animals
    "فيل": "1f418", "فهد": "1f406", "طير": "1f426", "الطائر": "1f426", "غراب": "1f426", "قطة": "1f408", "القطة": "1f408",
    "كلب": "1f415", "الكلب": "1f415", "نمل": "1f41c", "النمل": "1f41c", "ناموس": "1f99f", "دبانة": "1fab0",
    "صرصار": "1fab3", "قنديل": "1fabc", "جمبري": "1f990", "حوت": "1f40b", "حيتان": "1f40b", "ديناصور": "1f996",
    "الديناصورات": "1f996", "أخطبوط": "1f419", "قضاعة": "1f9a6", "بطريق": "1f427", "زرافة": "1f992", "كوالا": "1f428",
    "دب": "1f43b", "دودة": "1f41b", "حيوان": "1f98a", "بيبي": "1f476",
    # body
    "دم": "1fa78", "الدم": "1fa78", "عرق": "1fa78", "عروق": "1fa78", "مخ": "1f9e0", "المخ": "1f9e0", "قلب": "2764_fe0f",
    "عين": "1f441_fe0f", "عينك": "1f441_fe0f", "عيون": "1f441_fe0f", "لسان": "1f445", "اللسان": "1f445", "عضم": "1f9b4", "عضمة": "1f9b4",
    "شعر": "1f9b1", "شعرة": "1f9b1", "جلد": "1f9b4", "خلية": "1f9a0", "خلايا": "1f9a0", "الخلايا": "1f9a0", "رجل": "1f9b6", "رجلك": "1f9b6",
    "قلوب": "2764_fe0f", "طفل": "1f476", "الطفل": "1f476", "طفلة": "1f476", "عروق": "1fa78", "شعيرات": "1fa78",
    "ايد": "1f91a", "ضوافر": "1f485", "معدة": "1fac3", "ريق": "1f4a6", "نفس": "1f4a8", "النفس": "1f4a8",
    "اكسجين": "1f4a8", "جينات": "1f9ec", "كروموسوم": "1f9ec",   # NB: "دي" (DNA) removed — collides with the demonstrative دي
    # food / home / stuff
    "عيش": "1f35e", "توست": "1f35e", "بيضة": "1f95a", "بصل": "1f9c5", "ليمون": "1f34b", "شاي": "1f375", "قهوة": "2615",
    "لبن": "1f95b", "ملح": "1f9c2", "نار": "1f525", "حديد": "1f529", "صابون": "1f9fc", "موبايل": "1f4f1",
    "مراية": "1fa9e", "عجلة": "1f6b2", "كوباية": "1f964", "كانز": "1f964", "فلفل": "1f336_fe0f", "نعناع": "1f33f",
    "بطاطس": "1f954", "تفاحة": "1f34e", "كبريت": "1f525", "مربى": "1f353", "بسكوت": "1f36a", "مكرونة": "1f35d",
    "شمعة": "1f56f_fe0f", "كراتين": "1f4e6", "طابور": "1f6d2", "طوابير": "1f6d2", "قنبلة": "1f4a3",
    # abstract / time
    "ساعة": "23f0", "وقت": "23f3", "سنة": "1f4c5", "يوم": "1f4c6", "ثانية": "23f1_fe0f", "دقيقة": "23f1_fe0f",
    "تاريخ": "1f4dc", "ضحك": "1f602", "نوم": "1f634", "صوت": "1f50a", "ضلمة": "1f311", "نور": "1f4a1",
    "جاذبية": "1f9f2", "اشعاع": "2622_fe0f", "بصمة": "1f446", "بخار": "1f4a8",
    "عربية": "1f697", "عربيات": "1f697", "العربية": "1f697", "العربيات": "1f697", "موز": "1f34c", "الموز": "1f34c",
    "بوتاسيوم": "1f34c", "جيم": "1f4aa", "شمعة": "1f56f_fe0f", "الشمعة": "1f56f_fe0f", "طاقة": "26a1",
    "ملوّن": "1f308", "ألوان": "1f308", "لون": "1f3a8", "حرارة": "1f321_fe0f", "سخن": "1f525", "محقق": "1f575_fe0f",
    "موبايل": "1f4f1", "الموبايل": "1f4f1", "ضغط": "1f4a5", "صوت": "1f50a", "الصوت": "1f50a",
    # people / places / more things + animals
    "ناس": "1f465", "علماء": "1f52c", "عالم": "1f52c", "غربان": "1f426", "دخان": "1f32b_fe0f", "معلقة": "1f944",
    "طيارة": "2708_fe0f", "بيت": "1f3e0", "بيوت": "1f3e0", "مدينة": "1f3d9_fe0f", "مدن": "1f3d9_fe0f", "كتاب": "1f4d6",
    "نحلة": "1f41d", "نحل": "1f41d", "عصفور": "1f426", "عصافير": "1f426", "سمكة": "1f41f", "سمك": "1f41f",
    "وردة": "1f339", "زهرة": "1f33c", "فراشة": "1f98b", "مركب": "26f5", "سفينة": "1f6a2", "عش": "1fab9",
}

# number words (bare) and the units that can trail them in a headline stat
_NUMW = set("""مليار مليون مليارات ملايين الف الاف الالاف ميت مية ميه ميتين تلتمية ربعمية خمسمية ستمية سبعمية
تمنمية تسعمية تلتميت خمسميت ميات اتنين تلاتة اربعة خمسة ستة سبعة تمنية تسعة عشرة حداشر اتناشر عشرين تلاتين
اربعين خمسين ستين سبعين تمانين تسعين مرة مرات نص تلت ربع خمس عشر لتر تلات اربع تمن تسع مترين فيلين""".split())
_UNIT = set("كيلو كيلومتر متر طن مرة مرات سنة سنين يوم أيام ثانية ثواني دقيقة دقايق لتر فيل فيلين قلوب قلب فقرة ساعة مليون مليار".split())
_DIGIT = re.compile(r"[٠-٩۰-۹0-9]")

# topic -> up to 2 extra hashtags (after the brand tag)
TAGS = [
    (("قمر", "شمس", "نجم", "كوكب", "مريخ", "زحل", "بلوتو", "نبتون", "أورانوس", "المشتري", "فضاء", "فلك", "مجرة", "مدار", "نيزك"),
     ("#فضاء", "#فلك")),
    (("دم", "عرق", "مخ", "قلب", "عين", "لسان", "عضم", "شعر", "جلد", "خلية", "خلايا", "معدة", "نفس", "جسم"),
     ("#جسمك", "#صحة")),
    (("فيل", "فهد", "طير", "قطة", "كلب", "نمل", "ناموس", "دبانة", "قنديل", "جمبري", "حوت", "أخطبوط", "بطريق", "زرافة", "كوالا", "ديناصور", "حيوان"),
     ("#حيوانات", "#غرايب")),
    (("بحر", "مية", "نيل", "تلج", "برق", "سحاب", "هوا", "عاصفة", "صحرا", "جبل", "شجرة"),
     ("#الطبيعة", "#أرض")),
    (("عيش", "بيضة", "بصل", "ليمون", "شاي", "قهوة", "لبن", "ملح", "نار", "مكرونة", "مطبخ", "بطاطس", "تفاحة"),
     ("#مطبخ", "#كيميا")),
]
BRAND = "#فى_سبيل_العلم"
NUDGE_TXT = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
MOODS_OK = {"angry", "cry", "deadpan", "dizzy", "happy", "panic", "shock", "smile", "smug", "neutral"}
BG_CYCLE = ["sky", "burst2", "space", "burst3", "desert", "sky"]
SPACE_KW = ("قمر", "شمس", "نجم", "كوكب", "مريخ", "زحل", "بلوتو", "نبتون", "أورانوس", "المشتري", "فضاء", "مجرة", "مدار", "نيزك", "صخرة")

# ---- literal depiction: how MANY objects a line names, and how they MOVE ----
# a small count word (bare) before a drawable noun -> that many copies (cap 4; bigger counts show as a number slam)
_COUNTW = {"اتنين": 2, "تنين": 2, "تلاتة": 3, "تلاته": 3, "تلات": 3,
           "اربعة": 4, "اربع": 4, "أربعة": 4, "أربع": 4}
# curated dual nouns that themselves name a count of ONE drawable object -> (code, n)
DUAL = {"فيلين": ("1f418", 2), "قلبين": ("2764_fe0f", 2), "عربيتين": ("1f697", 2),
        "كوكبين": ("1fa90", 2), "قمرين": ("1f315", 2), "نجمتين": ("2b50", 2)}
# an action verb in the line (bare, matched anywhere) -> the prop animation that SHOWS that action
_ACT = [
    (("حوالين", "يلف", "بيلف", "تلف", "بتلف", "يدور", "بيدور", "بتدور",
      "يقلب", "بيقلب", "اتقلب", "ينقلب", "بنقلب"), "spin"),
    (("اتفرد", "فردت", "فردتي", "اتفردت", "يطول", "بيطول", "بتطول", "يتمدد", "بيتمدد", "يمتد"), "stretch"),
    (("يغرق", "بيغرق", "غرق", "تغرق", "بتغرق", "يقع", "بيقع", "وقع", "تقع", "بتقع", "سقط", "يسقط", "بيسقط"), "drop"),
    (("ينط", "بينط", "تنط", "بتنط"), "bob"),
    (("يعوم", "بيعوم", "تعوم", "بتعوم", "يطفو", "بيطفو"), "bob"),
    (("يكبر", "بيكبر", "تكبر", "بتكبر"), "grow"),
    (("يصغر", "بيصغر"), "fade"),
    (("ينفجر", "بينفجر", "اتفجر", "تنفجر", "فرقعة"), "squash"),
    (("يتهز", "بيتهز", "يرتعش", "بيرتعش", "يهتز"), "shake"),
    (("يطير", "بيطير", "تطير", "بتطير"), "fly"),
]
# a holding/hanging verb -> a tether rig strand from the holder to the held object
_HOLD = ("يشيل", "تشيل", "شايل", "شايلة", "بيشيل", "بتشيل", "هيشيل", "معلق", "معلّق", "متعلق",
         "بيعلق", "بيشد", "يشد", "هيشد", "بتشد", "حامل", "بيحمل", "بتحمل", "يحمل")
# abstract nouns ranked AFTER concrete ones when both appear in a line
_ABSTRACT = {"طاقة", "وقت", "جاذبية", "اشعاع", "ضغط", "صوت", "حرارة", "لون", "ألوان", "ملوّن",
             "نور", "ضلمة", "تاريخ", "بخار", "نفس"}


# ----------------------------------------------------------------- helpers
_PUNC = "؟!…،.:؛«»\"'()[]،؛ـ "


def toks(text):
    out = []
    for t in re.split(r"\s+", text.strip()):
        t = t.strip(_PUNC)
        if AR.search(t):
            out.append(t)
    return out


# display-only tashkeel for ambiguous minimal pairs in SCREEN text (never applied to spoken `lines`):
# the house rule is "tashkeel on minimal pairs"; here we disambiguate to the sense the slate clearly means.
TASHKEEL = {"شعر": "شَعْر", "نفس": "نَفَس", "علم": "عِلْم", "حب": "حُبّ", "ملك": "مَلِك"}


def _display_fix(txt):
    """resolve ambiguous minimal pairs in a screen string so it lints clean, without changing the word."""
    out = []
    for tok in txt.split(" "):
        b = bare(tok)
        core = b[1:] if b[:1] in "وفبل" and len(b) > 3 else b
        pre = b[: len(b) - len(core)]
        if core in TASHKEEL and HARAKAT.sub("", tok) == b and not HARAKAT.search(tok):
            out.append(pre + TASHKEEL[core])
        else:
            out.append(tok)
    return " ".join(out)


def clean(txt):
    """lint a candidate on-screen string; return it (display-fixed) if clean masri, else '' ."""
    if not MS.lint(txt):
        return txt
    fixed = _display_fix(txt)
    return fixed if not MS.lint(fixed) else ""


def _last_clause(text):
    t = re.sub(r"[\"'«»]", "", text).strip()
    for sep in ("…", "،", ":", "؛"):
        if sep in t:
            t = t.split(sep)[-1].strip()
    return t


def frag(text, n=3):
    """a short screen fragment: the last clause (after …/،) of the line, up to n words, lint-clean."""
    words = toks(_last_clause(text))
    for k in range(min(n, len(words)), 0, -1):
        cand = clean(" ".join(words[:k]).strip(" .!؟"))
        if cand:
            return cand
    return ""


def tail_frag(text, n=3):
    """the PUNCHLINE end of a line (last n words of its last clause), cleaned — for reaction stickers."""
    words = toks(_last_clause(text))
    for k in range(min(n, len(words)), 0, -1):
        cand = clean(" ".join(words[-k:]).strip(" .!؟"))
        if cand and bare(toks(cand)[0]) not in _DANGLE:
            return cand
    return ""


def label_frag(text):
    """a label only when a short, self-contained, lint-clean phrase exists (no dangling cuts); else '' ."""
    ws = toks(text)
    cl = toks(_last_clause(text))
    for cand_ws in ([ws] if len(ws) <= 4 else []) + ([cl] if 2 <= len(cl) <= 4 else []):
        cand = clean(" ".join(cand_ws).strip(" .!؟"))
        if cand and bare(toks(cand)[-1]) not in _DANGLE and bare(toks(cand)[0]) not in _DANGLE:
            return cand
    return ""


def hook_frag(text, n=3):
    """the opening clause, for the setup sticker."""
    t = re.sub(r"[\"'«»]", "", text).strip()
    for sep in ("…", "،", "؟", "!"):
        if sep in t:
            t = t.split(sep)[0].strip() + ("؟" if "؟" in text.split("…")[0] else "")
            break
    words = toks(t)
    for k in range(min(n, len(words)), 0, -1):
        cand = clean(" ".join(words[:k]).strip(" ."))
        if cand:
            return cand
    return ""


def number_phrase(text):
    """the headline number in a line -> (screen_text, anchor_word) or None. Keeps number + a trailing unit."""
    ws = toks(text)
    for i, w in enumerate(ws):
        if _DIGIT.search(w) or strip_clitics(w) in _NUMW:
            phrase = [w]
            j = i + 1
            while j < len(ws) and len(phrase) < 3 and (strip_clitics(ws[j]) in _NUMW or strip_clitics(ws[j]) in _UNIT):
                phrase.append(ws[j]); j += 1
            # display: drop a leading لـ/بـ proclitic on the first token so the slam reads clean ("لمِيت كيلو" -> "مِيت كيلو")
            disp = list(phrase)
            if bare(disp[0])[:1] in "لب" and strip_clitics(disp[0]) in _NUMW:
                disp[0] = re.sub(r"^[لب]", "", disp[0])
            txt = clean(" ".join(disp).strip(" .!؟"))
            if txt and len(bare("".join(disp))) >= 3:
                return txt, bare(phrase[0])
    return None


def _kw_key(b):
    """bare word -> its KW key (stripping a leading clitic), or None."""
    for pre in ("", "و", "ال", "وال", "بال", "لل", "ف", "ب"):
        key = b[len(pre):] if pre and b.startswith(pre) else b
        if key in KW:
            return key
    return None


def pick_emoji(text, title_code):
    """(code, anchor_word): the topical prop for a line, anchored on the word it names."""
    for w in toks(text):
        k = _kw_key(bare(w))
        if k:
            return KW[k], bare(w)
    return title_code, 0


def pick_objects(text, title_code):
    """every DRAWABLE object the line names, best-first, de-duped by emoji: list of (code, anchor_word, count).
    A count word before a noun, or a curated dual noun, raises the count so the scene shows the real number."""
    ws = toks(text)
    out, seen = [], set()
    for i, w in enumerate(ws):
        b = bare(w)
        if b in DUAL:                                   # e.g. فيلين -> two elephants
            code, n = DUAL[b]
            if code not in seen:
                out.append((code, b, n)); seen.add(code)
            continue
        k = _kw_key(b)
        if k and k not in _UNIT:                         # a drawable object, not a measuring unit
            code = KW[k]
            if code not in seen:
                cnt = _COUNTW.get(strip_clitics(ws[i - 1]), 1) if i > 0 else 1
                out.append((code, b, cnt)); seen.add(code)
    out.sort(key=lambda o: 1 if strip_clitics(o[1]) in _ABSTRACT else 0)  # concrete before abstract
    return out[:2]


def action_anim(text, default="bob"):
    """the prop animation that depicts the line's dominant action (spin/stretch/drop/...)."""
    b = " " + bare(text) + " "
    for verbs, an in _ACT:
        if any(v in b for v in verbs):
            return an
    return default


def hold_word(text):
    """the holding/hanging verb token in the line (for the tether anchor timing), or None."""
    for w in toks(text):
        bw = bare(w)
        if any(h in bw for h in _HOLD):
            return bw
    return None


def _spread(n, cx, size):
    """x positions for n side-by-side props centred on cx, kept inside the frame."""
    if n <= 1:
        return [cx]
    sep = min(size * 0.72, (900 - 2 * abs(cx - 540)) / max(1, n))
    sep = max(150, min(sep, 300))
    start = cx - sep * (n - 1) / 2.0
    xs = [int(start + j * sep) for j in range(n)]
    lo, hi = min(xs), max(xs)
    if lo < 160:
        xs = [x + (160 - lo) for x in xs]
    if hi > 920:
        xs = [x - (hi - 920) for x in xs]
    return xs


def mood_for(who, text, is_last):
    t = text.strip()
    if is_last:
        return "happy"
    q = t.endswith("؟") or t.endswith("؟!") or t.endswith("!؟")
    excl = t.endswith("!")
    if who == "E":
        if q:
            return "shock"
        if excl:
            return "happy"
        return "smug"
    return "smug"  # P = deadpan host, rendered via narrator


def _undangle(s):
    ws = toks(s)
    while ws and bare(ws[-1]) in _DANGLE:
        ws = ws[:-1]
    return " ".join(ws)


def header_from(title_text):
    """curiosity-gap cover line from the title, lint-clean. Drop a trailing flagged/dangling clause if needed."""
    q = title_text.rstrip().endswith("؟")
    base = title_text.strip().rstrip("؟!.… ")
    c = clean(base)
    if c:
        return c + ("؟" if q else "")
    ws = toks(base)
    for k in range(len(ws) - 1, 0, -1):
        c = clean(_undangle(" ".join(ws[:k])))
        if c:
            return c + "!"            # a reveal cover reads better closed than cut mid-phrase
    return _display_fix(base)


def hashtags(blob):
    for keys, tags in TAGS:
        if any(k in blob for k in keys):
            return list(tags)
    return ["#علوم", "#معلومة"]


# ----------------------------------------------------------------- episode build
TRACKS = ["Carefree", "Fluffing_a_Duck", "Investigations", "Life_of_Riley",
          "Monkeys_Spinning_Monkeys", "Quirky_Dog", "Sneaky_Snitch", "Wallpaper"]


def build_episode(code, title_full, date, pairs, ultra, idx):
    m = re.search(r"([\U0001F000-\U0001FAFF☀-➿⬀-⯿←-⇿][️‍\U0001F000-\U0001FAFF]*)\s*$", title_full)
    emoji_s = m.group(1).strip() if m else "✨"
    title_text = title_full[: m.start()].strip() if m else title_full
    title_code = emoji_code(emoji_s) or "2728"
    header = header_from(title_text)
    hook_q = header
    blob = " ".join(bare(t) for _w, t in pairs) + " " + bare(title_text)
    tags = hashtags(blob)

    lines_py = ",\n    ".join(f'({_s(w)}, {_s(t)})' for w, t in pairs)
    kind = "لو" if title_text.strip().startswith("لو") else ("ليه" if title_text.strip().startswith("ليه") else "معلومة")
    track = TRACKS[idx % len(TRACKS)]

    # one beat per line, each STAGED to show what it says (real object, right count, the action as motion)
    beats = []
    num_used = False
    bg_i = 0
    for li, (who, text) in enumerate(pairs):
        is_last = li == len(pairs) - 1
        is_first = li == 0
        md = mood_for(who, text, is_last)
        objs = pick_objects(text, title_code) or [(pick_emoji(text, title_code)[0], pick_emoji(text, title_code)[1], 1)]
        first_word = toks(text)[0] if toks(text) else 0
        b = {}
        if is_first:
            st = hook_frag(text) or frag(text)
            hmood = "smug" if who == "P" else ("shock" if text.strip().endswith("؟") else "smug")
            b = dict(shot="hook", who=who, mood=hmood, arms="point",
                     props=[dict(code=title_code, w=0, x=820, y=520, size=230, anim="pop")])
            if st:
                b["sticker"] = (st, first_word)
        elif who == "E" and (text.strip().endswith("!") or text.strip().endswith("؟") or is_last):
            st = tail_frag(text) or frag(text)
            ecode, eword, _ = objs[0]
            b = dict(shot="react", who="E", mood=md, bg=["burst2", "burst3"][li % 2],
                     props=[dict(code=ecode, w=eword, x=820, y=560, size=200, anim="pop")])
            if st:
                b["sticker"] = (st, first_word)
            if is_last:
                b["arms"] = "cheer"; b["end_sfx"] = "boing"
                b["confetti"] = first_word
        else:  # P explainer (or non-exclamatory E) -> a STAGED scene
            bg = "space" if any(k in bare(text) for k in SPACE_KW) else BG_CYCLE[bg_i % len(BG_CYCLE)]
            bg_i += 1
            an = action_anim(text, "bob")
            big = 36 if is_last else 0                              # the payoff reveal gets the biggest props
            hw = hold_word(text)
            props, rig = [], None
            if hw and len(objs) >= 2:                               # something HOLDS/HANGS: holder on top, held below on a tether
                (hc, hwd, _), (dc, dwd, dn) = objs[0], objs[1]
                n = min(dn, 3); xs = _spread(n, 540, 210)
                props.append(dict(code=hc, w=hwd, x=540, y=430, size=150, anim="bob"))
                for j in range(n):
                    props.append(dict(code=dc, w=dwd, x=xs[j], y=860, size=(200 if n > 1 else 220) + big, anim="bob"))
                rig = (540, 500, hw)
            elif objs[0][2] >= 2:                                   # a COUNT of one object: N copies side by side
                oc, ow, nn = objs[0]; n = min(nn, 4)
                sz = (250 if n <= 2 else 210 if n == 3 else 175) + big
                xs = _spread(n, 540, sz)
                for j in range(n):
                    props.append(dict(code=oc, w=ow, x=xs[j], y=740, size=sz, anim=an))
            elif len(objs) >= 2:                                    # two distinct objects: left + right, action on the first
                a2 = "bob" if an in ("stretch", "drop", "fly") else an
                props.append(dict(code=objs[0][0], w=objs[0][1], x=380, y=720, size=230 + big, anim=an))
                props.append(dict(code=objs[1][0], w=objs[1][1], x=720, y=740, size=210 + big, anim=a2))
            else:                                                   # one object, acting
                oc, ow, _ = objs[0]
                props.append(dict(code=oc, w=ow, x=540, y=720, size=250 + big, anim=an))
            b = dict(shot="scene", bg="burst3" if is_last else bg, who=who, props=props)
            if rig:
                b["rig"] = rig
            np_ = None if num_used else number_phrase(text)
            side = rig is not None or len(props) >= 2                # keep the slam clear of a multi-prop stage
            if np_:
                b["number"] = (np_[0], np_[1], 830 if side else 540, 470 if side else 380, 96 if side else 120)
                b["kick"] = np_[1]; num_used = True
            else:
                lb = label_frag(text)
                if lb:
                    fw = toks(lb)[0] if toks(lb) else first_word
                    b["labels"] = [(lb, fw, 540, 1180 if side else 380)]
                if is_last:
                    b["kick"] = objs[0][1] if objs[0][1] else first_word
        beats.append(b)

    # payoff follow nudge + open-loop pin (moaz CTA rule)
    nudge = NUDGE_TXT
    is_q = title_text.rstrip().endswith("؟")
    pin_base = hook_q.rstrip("؟!…. ")
    pin = (f"خمّن الأول: {pin_base}؟ 👇" if is_q else f"{pin_base}… تخيّل! 👇")
    payoff = next((t for w, t in reversed(pairs) if w == "P"), pairs[-1][1])
    caption = (f"{title_text.strip()} {emoji_s}\n"
               f"{NUDGE_TXT} ✨\n"
               f"{BRAND} {' '.join(tags)}")
    tail = 2.2 if not ultra else 1.6

    return render_py(code, kind, title_full, hook_q, header, track, lines_py, beats,
                     caption, pin, nudge, tail, ultra)


def _beat_src(b):
    parts = []
    for k in ("shot", "who", "mood", "arms", "bg", "kick", "end_sfx"):
        if k in b:
            parts.append(f'{k}="{b[k]}"')
    if "sticker" in b:
        parts.append(f'sticker=({_s(b["sticker"][0])}, {_w(b["sticker"][1])})')
    if "number" in b:
        n = b["number"]; parts.append(f'number=({_s(n[0])}, {_w(n[1])}, {n[2]}, {n[3]}, {n[4]})')
    if "confetti" in b:
        parts.append(f'confetti={_w(b["confetti"])}')
    if b.get("props"):
        ps = ", ".join(f'P("{p["code"]}", w={_w(p["w"])}, x={p["x"]}, y={p["y"]}, size={p["size"]}, anim="{p["anim"]}")'
                       for p in b["props"])
        parts.append(f"props=[{ps}]")
    if b.get("labels"):
        ls = ", ".join(f'({_s(l[0])}, {_w(l[1])}, {l[2]}, {l[3]})' for l in b["labels"])
        parts.append(f"labels=[{ls}]")
    return "    dict(" + ", ".join(parts) + "),"


def _s(x):
    return '"' + x.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def _w(x):
    return str(x) if isinstance(x, int) else _s(x)


def render_py(code, kind, title, hook, header, track, lines_py, beats, caption, pin, nudge, tail, ultra):
    beats_src = "\n".join(_beat_src(b) for b in beats)
    ultra_line = "ULTRA = True\n" if ultra else ""
    nudge_line = f"NUDGE = {_s(nudge)}\n"
    doc_title = title.strip().replace('"', "'")
    return f'''# -*- coding: utf-8 -*-
"""{code} — {doc_title} (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("{track}")
EP = dict(code={_s(code)}, kind={_s(kind)}, title={_s(title.strip())}, hook={_s(hook)},
          music=_m, credit=_c, lines=lines(
    {lines_py},
))
HEADER = {_s(header)}
TAIL = {tail}
{ultra_line}{nudge_line}CAPTION = {_s(caption)}
PIN = {_s(pin)}
BEATS = [
{beats_src}
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
'''


# ----------------------------------------------------------------- slate parsing
def parse_slate(path):
    eps = []
    cur = None
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if line.startswith("#") or not line.strip():
            continue
        if line.startswith("@FS-"):
            if cur:
                eps.append(cur)
            head = line[1:]
            parts = [p.strip() for p in head.split("|")]
            code = parts[0]
            title = parts[1] if len(parts) > 1 else ""
            date = parts[2] if len(parts) > 2 else ""
            cur = dict(code=code, title=title, date=date, pairs=[])
        elif cur is not None and ":" in line:
            who, text = line.split(":", 1)
            who = who.strip()
            if who in ("E", "P"):
                cur["pairs"].append((who, text.strip()))
    if cur:
        eps.append(cur)
    return eps


# episodes staged by hand (showcase builds); the generator keeps these files as-is
PRESERVE = {"FS-A69"}


def main():
    path = sys.argv[1]
    ultra = "--ultra" in sys.argv
    do_check = "--check" in sys.argv
    eps = parse_slate(path)
    os.makedirs(EPS_DIR, exist_ok=True)
    written, kept, failed = [], [], []
    for idx, ep in enumerate(eps):
        code = ep["code"]                       # FS-A57
        fname = "FS_" + code.split("-")[1] + ".py"
        dst = os.path.join(EPS_DIR, fname)
        if code in PRESERVE and os.path.exists(dst):
            kept.append(code); written.append(code); continue
        src = build_episode(code, ep["title"], ep["date"], ep["pairs"], ultra, idx)
        open(dst, "w", encoding="utf-8").write(src)
        written.append(code)
    note = f" (kept hand-built: {', '.join(kept)})" if kept else ""
    print(f"wrote {len(written) - len(kept)} / kept {len(kept)} episodes from {os.path.basename(path)}: {written[0]}..{written[-1]}{note}")
    if do_check:
        import importlib.util
        for code in written:
            fname = os.path.join(EPS_DIR, "FS_" + code.split("-")[1] + ".py")
            try:
                spec = importlib.util.spec_from_file_location("chk_" + code, fname)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                assert mod.EP["code"] == code, f"EP code is {mod.EP['code']!r}, expected {code!r}"
                assert len(mod.SHOTS) == len(mod.EP["lines"]), "shot/line mismatch"
                for x in [mod.HEADER] + list(mod.SCREEN_TEXT):
                    p = MS.lint(x)
                    if p:
                        raise ValueError(f"screen '{x}': {p}")
            except Exception as e:
                failed.append((code, str(e)))
        if failed:
            print(f"CHECK FAILED ({len(failed)}):")
            for c, e in failed:
                print(f"  {c}: {e}")
            sys.exit(1)
        print(f"check OK: {len(written)} episodes import, beats match lines, screen text is clean masri")


if __name__ == "__main__":
    main()
