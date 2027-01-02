# -*- coding: utf-8 -*-
"""moaz's word rulings as FAMILY rules, checked on what the gate's listener heard (fs_gate.split_words phones).

moaz Dec 17 17:52Z on FS-T004/T005 ("why the mistakes keeps repeating!!! PLEASE DON'T REPEAT MISTAKES"): the damma of
«تلتمية» had been ruled at 07:05Z, but the rule named only تلتمية, so «تسعمية» came back as tas-ʕa-miyya. Every rule
here covers the whole family of the word moaz named, not just the one word:

  HUNDREDS  تلتمية ربعمية خمسمية ستمية سبعمية تمنمية تسعمية (+ و/ب/ل, -ميت construct): tus-ʕu-miyya = the first vowel
            and the vowel before م are DAMMA (moaz: تلتمية 07:05Z, تسعمية 17:52Z)
  بدو       fatha on ب (badw-u, never b-duu)                                           (17:52Z)
  موجة      fatha on ج, said once (mōga): a doubled or vowel-less ج is the "sukun" he heard   (17:52Z)
  غَرَّق     transitive غرّق (flooded / drowned something) = shadda on ر: rr must be heard  (17:52Z)
  ماراثون   with ث (θ), never ت                                                          (17:52Z)

Light-vowel words (every fatha front, F2 >= LIGHT_MIN x the voice's plain /a/) are listed in LIGHT_WORDS and measured
by the gate's formant check (eg_emph.vowel_f2): رسمي (ر, 15:41Z), الجزاير (ج, 17:52Z).
"""
import re

HAR = re.compile(r"[\u064B-\u0652\u0670]")
U = {"u", "U", "uu", "UU", "o", "O", "oo"}
A = {"a", "A", "aa", "AA", "ae"}
VOW = U | A | {"i", "I", "ii", "II", "e", "ee"}
HUND = re.compile(r"^[وبلف]?(?:ال)?(تلت|ربع|أربع|اربع|خمس|ست|سبع|تمن|تسع)مي[ةته]$")
HUND_FIRST = {"تلت": "t", "ربع": "r", "أربع": "r", "اربع": "r", "خمس": "x", "ست": "s", "سبع": "s", "تمن": "t", "تسع": "t"}
LIGHT_WORDS = {"رسمي", "ورسمي", "رسميا", "الجزاير", "والجزاير", "للجزاير", "بالجزاير", "الجزائر", "والجزائر"}


def bare(w):
    return HAR.sub("", w).strip("؟!.،…:«»\"")


def _base(s):
    return s.rstrip("ʼ").lower().rstrip(":")


def hundreds(per, stem):
    """first vowel after the stem's first consonant and the vowel right before م must both be damma"""
    c = HUND_FIRST[stem]
    ph = [_base(x) for x in per]
    k = next((i for i, x in enumerate(ph) if x in (c, c + c)), None)
    out = []
    if k is not None:
        nxt = next((x for x in per[k + 1:] if _base(x) in {_base(v) for v in VOW}), None)
        if nxt is None or nxt not in U:
            out.append("first vowel not damma")
    m = max((i for i, x in enumerate(ph) if x in ("m", "mm")), default=None)   # the م of مية (خمس has its own m)
    if m is not None and m > 0:
        prv = per[m - 1]
        if prv in VOW and prv not in U:
            out.append("vowel before م not damma")
    return out


# --- SHADDA, every word (moaz Dec 20 01:09Z on film F01: "HONESTLY 90 PERCENT IS SHADDA PROBLEM SO BEFORE ANYTHING FIX
# THIS FOREVER"): بيدقّوا مسلّة شحنّا قطّعوه بيزقّوه جوّاه زيّك were all voiced from the BARE spelling (the voicer falls back to
# it after a failed take) and no check listened for the doubled letter. Two locks:
#   1. a word whose spoken form carries a shadda is never fed bare (fisabil_tts.has_shadda -> next_mode, fs_gate_voice)
#   2. the doubled sound must be HEARD (the listener writes a geminate as a doubled symbol: dd, ll, TT, nn ...).
# Calibrated on 4,798 finished takes: for ب ت د ر ز س ش ص ط ف ك ل م ن the listener writes the doubling in 80-95% of
# the words that have it -> missing = reject. For و ي ق(ء) ح خ غ ج ض ع ه it writes it too rarely to reject on
# (33-70%) -> missing only costs ranking points (shadda_soft), so the take in which it IS heard wins.
SH_SYM = {"ب": "b", "ت": "t T", "ث": "^ s t", "ج": "g j", "ح": "H", "خ": "x", "د": "d D", "ذ": "* z d", "ر": "r",
          "ز": "z Z", "س": "s S", "ش": "$", "ص": "S s", "ض": "D d", "ط": "T t", "ظ": "Z z D", "ع": "E", "غ": "g",
          "ف": "f", "ق": "q <", "ك": "k", "ل": "l", "م": "m", "ن": "n", "ه": "h", "و": "w", "ي": "y"}
SH_HARD = set("بتدرزسشصطفكلمن")
_SH_RE = re.compile(r"(.)[\u064B-\u0650\u0652]?\u0651")
_ART = re.compile(r"^(?:[وبفكل]?[اإ]?ل|[وبف]?لل|[وف]?بال)$")


def shaddas(tg):
    """[(letter, is_last)] of the doubled consonants of a spoken target. The article's sun letter (الشَّمس) and a
    word-initial doubling are sandhi, not a shadda of the word, and are left out."""
    w = tg.strip("؟!.،…:«»\"")
    out = []
    for m in _SH_RE.finditer(w):
        c = m.group(1); pre = re.sub(r"[\u064B-\u0652\u0670]", "", w[:m.start()])
        if pre == "" or _ART.match(pre) or c not in SH_SYM:
            continue
        rest = re.sub(r"[\u064B-\u0652\u0670]", "", w[m.end():])
        out.append((c, rest == ""))
    return out


# moaz Dec 25 22:22Z (P067 «بتعجّز»): shaddas he named, checked even on letters the listener hears unreliably.
MOAZ_SHADDA = {"بتعجز": "ج", "بيعجز": "ج", "تعجز": "ج", "يعجز": "ج", "وبتعجز": "ج"}


def has_shadda(tg):
    return bool(shaddas(tg))


def _heard2(c, per):
    return any((s + s) in per for s in SH_SYM[c].split())


def shadda_hard(tg, per):
    """letters whose shadda MUST be heard and is not (inside the word; reliable letters only)"""
    return [c for c, last in shaddas(tg) if c in SH_HARD and not last and not _heard2(c, per)]


def shadda_soft(tg, per):
    """shadda not written by the listener on a letter it hears unreliably, or at the very end of the word"""
    return [c for c, last in shaddas(tg) if (c not in SH_HARD or last) and not _heard2(c, per)]


def check(tok, tg, per, pause=False, after_word=False):
    """problems of ONE word: tok = script token, tg = its spoken target, per = phones heard for it (list),
    pause = a punctuation break follows the word (FT.line_targets brk)"""
    b = bare(tok); g = bare(tg); out = []
    if not per:
        # Jan 1 (cadence listener, P022 L7): a list number at the line start swallowed whole
        return [f"{b} not heard at all"] if re.fullmatch(r"[وف]?(?:اتنين|تلاتة|واحد)", b) else out
    for c in shadda_hard(tg, per):
        out.append(f"shadda on {c} not heard")
    for c in MOAZ_SHADDA.get(b, ()):                  # moaz named this shadda: hard even on a 'soft' letter
        if c not in SH_HARD and not _heard2(c, per):
            out.append(f"{b}: moaz wants shadda on {c} ({' '.join(per)})")
    # moaz Dec 20: «أسماء» = sukun at the end (asmaaʔ, no vowel after the hamza); «طريق» skimmed = its ii + ء must be heard
    if g.endswith("اء") and len(per) >= 2 and per[-1] in VOW and per[-2] == "<" and not pause:
        out.append("final hamza followed by a vowel (sukun at the end)")
    if re.fullmatch(r"[وبلف]?(?:ال|لل)?طريق", b):
        k = next((i for i, x in enumerate(per) if x in ("ii", "II")), None)
        if k is None or "<" not in per[k + 1:k + 3]:
            out.append("طريق skimmed (rii + ء not heard)")
    # moaz Dec 29 09:12Z («تنقذ» in the new PoD outro came out «تنأز»): the ق of the انقاذ family is a heavy q, not a hamza
    if re.fullmatch(r"[وبلف]?(?:[تيبنأاه]|بت|بي|هت|هي|ات)?[تأا]?نق[ذز].*|[وفبل]?(?:ال)?[إا]نقا[ذز].*", b) and not any(x in ("q", "qq") for x in per):
        out.append(f"انقاذ family: ق must be a heavy q, not a hamza ({' '.join(per)})")
    # Jan 1 (cadence listener, P022 L7 / P052 L7: list number «اتنين» swallowed or heard "min"): its t and n must be heard
    if re.fullmatch(r"[وف]?اتنين", b) and not (any(x in ("t", "tt", "T") for x in per) and any(x in ("n", "nn") for x in per)) and not ("^" in per and "n" in per):
        out.append(f"اتنين swallowed (t/n not heard: {' '.join(per)})")
    # Jan 2 2027: the professor talks to Mariam («إيدِك», «جسمِك»). Spelled -ِك but said -ak = said to a man (28 of 274
    # takes, both listeners agree; fs_second.confirmed drops the cases where only this listener writes the a)
    if re.search("\u0650\u0643$", tg):
        k = next((i for i in range(len(per) - 1, 0, -1) if per[i] in ("k", "kk")), None)
        if k and per[k - 1] in ("a", "aa", "A", "AA"):
            out.append(f"{b}: said to a man, -ak for -ik ({' '.join(per)})")
    # Jan 2 2027 (cadence listener, A30 «قارة» heard "kurra" like كرة): the first vowel is an a
    if re.fullmatch(r"[وبلف]?(?:ال|لل)?(?:قارة|قارات)", b):
        k = next((i for i, x in enumerate(per[:-1]) if x in ("q", "qq", "k", "<", "g")), None)
        if k is not None and per[k + 1] in ("u", "uu", "U", "UU"):
            out.append(f"{b}: first vowel heard as u ({' '.join(per)})")
    # Jan 1 (cadence listener, P084 L6 «وعينهم» heard like «عنهم»): the long ii of «عين» must be heard
    if re.fullmatch(r"[وبلف]?(?:ال|لل)?عين(?:ي|ك|كم|ه|ها|هم|نا|يه)?", b) and not any(x in ("ii", "II", "ee", "EE") for x in per):
        out.append(f"عين: long ii not heard ({' '.join(per)})")
    # Jan 1 (cadence listener, P050 L2 «لراسك» "rasat", P062 L6 «عمرك» "3umrat"): a final ك heard as t is a wrong word
    if g.endswith("ك") and per and per[-1] in ("t", "tt", "T") :
        out.append(f"final ك heard as t ({' '.join(per)})")
    # Jan 1 (cadence listener, P066 L4 heard "m oo a"): water «المية» = mayya; a long u/o after the م is a wrong word
    if re.fullmatch(r"[وبلف]?(?:ال|لل)?مي[ةه]", b):
        m = next((i for i, x in enumerate(per) if x in ("m", "mm", "M")), None)
        if m is not None and any(x in ("uu", "UU", "oo", "OO") for x in per[m + 1:m + 3]):
            out.append(f"مية said mooya ({' '.join(per)})")
    # moaz Jan 1 03:38Z (F01): «كور» = ku-war, 3 letters, no long aa
    if re.fullmatch(r"[وبلف]?(?:ال)?كور", b) and any(x in ("aa", "AA") for x in per):
        out.append(f"كور said with a long aa ({' '.join(per)})")
    # moaz Jan 1 03:38Z (2013/2018 «وتلاتاشر/وتمنتاشر», "as I mentioned many times"): the ت and ش of -taashar must be
    # said in full (t + long aa, then sh + a), never skimmed
    if re.fullmatch(r".*تاشر", b):
        kt = next((i for i in range(len(per) - 1, -1, -1) if _base(per[i]) in ("t", "T") and i + 1 < len(per) and per[i + 1] in ("aa", "AA")), None)
        ks = next((i for i in range(len(per)) if _base(per[i]) == "$" and i + 1 < len(per) and per[i + 1] in ("a", "A", "aa", "AA")), None)
        if kt is None or ks is None or ks < kt:
            out.append(f"-taashar skimmed: t+aa and sh+a must both be heard ({' '.join(per)})")
    # moaz Jan 1 03:38Z (F01 «ده اتبنى» heard «< i d b a n a»: "we don't pronounce the alif"): the alif of an ات- verb
    # (hamzat wasl: اتبنى اتشال اتقطع…) is silent after another word: da-tbana, never a glottal stop + i
    if after_word and re.fullmatch(r"ات[^ن].{1,}", b) and per and per[0] == "<":
        out.append(f"{b}: the alif is silent after a word (no glottal stop) ({' '.join(per)})")
    # moaz Dec 27 19:38Z (P036 outro «تنقذ» heard «تنقص»): a z the script wants (ز, or ذ spoken z) must not come out s/ص
    zs = [i for i, ch in enumerate(g) if ch == "ز"]
    if zs and not any(x in ("z", "zz", "Z", "ZZ") for x in per) and any(x in ("s", "S", "ss", "SS") for x in per):
        out.append(f"ز said as s/ص ({' '.join(per)})")
    # moaz Dec 27 19:51Z (P036): «جراج» = gaRAAʒ: first ج hard g, LAST ج soft like in «أكسجين» (j), long aa before it
    if re.fullmatch(r"[وبلف]?(?:ال|لل)?جراج", b):
        gj = [x for x in per if x in ("g", "gg", "j", "jj")]
        if len(gj) >= 1 and gj[-1] not in ("j", "jj"):
            out.append(f"جراج: last ج must be soft j like أكسجين ({' '.join(per)})")
        if "uu" in per or "UU" in per:
            out.append(f"جراج: raaj, not ruuj ({' '.join(per)})")
    # cadence Jan 2 (T017 «رقمه» heard "ra'amu"): رقم (number, record) keeps its ق in Egyptian, never a hamza
    if re.fullmatch(r"[وفبلك]?(?:ال|لل)?رقم(?:ه|ها|ك|ي)?", b) and not any(_base(x) in ("q", "g", "k") for x in per):
        out.append(f"{b}: the ق is kept, not a hamza ({' '.join(per)})")
    # cadence Dec 28 (P061 «الدرج» heard "ddurb"): a final ج must not come out as b
    if g.endswith("ج"):
        cons = [x for x in per if x not in ("a", "aa", "i", "ii", "u", "uu", "A", "AA", "I", "II", "U", "UU", "e", "ee", "o", "oo", "|", "<")]
        if cons and cons[-1] in ("b", "bb"):
            out.append(f"final ج heard as b ({' '.join(per)})")
        # cadence Jan 2 (A39 L5, B31 L0 «التلج» heard "et-talk" by both listeners): nor as k. Only the «تلج» family: on
        # other words (محتاج, هايج, تخرج) the phone listener writes k where all three word listeners hear ج correctly
        if b.endswith("تلج") and cons and cons[-1] in ("k", "kk"):
            out.append(f"final ج heard as k ({' '.join(per)})")
    m = HUND.match(b)
    if m:
        out += [f"hundreds: {p}" for p in hundreds(per, m.group(1))]
    if b in ("بدو", "وبدو", "البدو", "والبدو"):
        k = next((i for i, x in enumerate(per) if x in ("b", "bb")), None)
        if k is not None and (k + 1 >= len(per) or per[k + 1] not in A):
            out.append("بدو: fatha on ب missing")
    if b.endswith("موجة") or b.endswith("موجت"):
        k = next((i for i, x in enumerate(per) if x in ("g", "gg", "j", "jj")), None)
        if k is None:
            out.append("موجة: ج not heard")
        elif per[k] in ("gg", "jj") or k + 1 >= len(per) or per[k + 1] not in A:
            out.append("موجة: ج must carry a fatha, said once")
    if "غَرَّق" in tg or "غرّق" in tok:
        if not any(x in ("rr", "RR") for x in per):
            out.append("غرّق: shadda on ر not heard")
    if b.endswith("ماراثون"):
        if not any(x in ("^", "^^", "th", "v") for x in per):
            out.append("ماراثون: ث (θ) not heard")
    m_c = CICI.match(b)
    if m_c and re.search(r"^(?:[وف][\u064E\u0650])?[^\u064B-\u0652\u0670]ِ", tg):
        # moaz Dec 17 20:48Z «ومشي has kasra on meem not fatha»: the Egyptian CiCi past verbs (مِشِي نِسِي بِقِي لِقِي
        # جِرِي صِحِي, + و/ف/ب) carry KASRA after their first letter; fed bare the voice reads MSA «masha»
        cons = [i for i, x in enumerate(per) if x not in VOW]
        k = 1 if m_c.group(1) else 0                  # و/ف before the verb: its first letter is the 2nd consonant
        if len(cons) > k and (cons[k] + 1 >= len(per) or per[cons[k] + 1] not in I):
            out.append(f"{b}: kasra after the verb's first letter (Egyptian {tg})")
    if re.search(r"بْ[طتدكق]$", tg):
        # moaz Dec 17 20:48Z «منه بالظبط needs to be clear»: «بالظبط» came out «bil-zzaṭ», the ب of the final «bṭ» gone.
        # A word that ends in ب + a stop (ظَبْط, ضَبْط, سَبْت, خَبْط) must let the ب be heard: a b held into the stop
        # vanishes. (All final clusters were tried on 1,500 stored lines: the listener files many final sounds under
        # the next word, too noisy to gate on; the b+stop family is the one moaz heard.)
        q = list(per)
        while q and q[-1] in VOW:
            q.pop()                                  # an echo vowel after the word
        q = [x for i, x in enumerate(q) if i == 0 or x != q[i - 1]]      # «T T» = one held T
        f = max((i for i, x in enumerate(q) if x not in VOW), default=None)
        near = set() if f is None else {q[f]} | ({q[f - 1]} if f >= 1 else set()) | \
            ({q[f - 2]} if f >= 2 and q[f - 1] in SHORT else set())     # «zabaṭ»: an echo vowel inside the cluster
        if not near & {"b", "bb", "B"}:
            out.append(f"{b}: the ب before the final stop not heard ({' '.join(per)})")
    if b in FIH:
        # moaz Dec 15 (T001) + Dec 19 01:30Z (P017, "i'm pretty sure i corrected this error before"): فيه/فيها = fi-
        # KASRA on ف. The rule lived only in the lexicon, so a take that said «fah» passed the gate; now it is heard.
        k = next((i for i, x in enumerate(per) if x in ("f", "ff", "F")), None)
        if k is not None and (k + 1 >= len(per) or per[k + 1] not in I):
            out.append(f"{b}: kasra on ف (Egyptian فِيه) ({' '.join(per)})")
    if b in ("امسك", "وامسك", "فامسك"):
        # moaz Dec 19 01:31Z (P018 «امسك فيها»): sukun on the ك - no vowel slipped in before the next word
        if per[-1] in VOW and len(per) >= 2 and per[-2] in ("k", "kk", "K"):
            out.append(f"{b}: sukun on ك ({' '.join(per)})")
    if b.endswith("فرق") and b in ("فرق", "الفرق", "والفرق", "بفرق") and "فِرَق" not in tg:
        # moaz Dec 19 01:30Z (B15 «مفيش فرق»): sukun on ر (farq)
        k = next((i for i, x in enumerate(per) if x in ("r", "R", "rr")), None)
        if k is not None and k + 1 < len(per) and per[k + 1] in VOW:
            out.append(f"{b}: sukun on ر ({' '.join(per)})")
    if b in ("الهزة", "هزة", "والهزة", "الهزه"):
        # moaz Dec 19 01:30Z (P018): fatha on ه
        k = next((i for i, x in enumerate(per) if x in ("h", "H")), None)
        if k is not None and (k + 1 >= len(per) or per[k + 1] not in A):
            out.append(f"{b}: fatha on ه ({' '.join(per)})")
    if re.search(r"عمق", b):
        # moaz Dec 19 01:30Z (A15 «عمقها» and all its derivatives): ق, never the hamza
        if not any(x.lower().startswith("q") for x in per):
            out.append(f"{b}: ق (q) not heard - hamza? ({' '.join(per)})")
    if re.search(r"طْ[^\u064B-\u0652\s]", tg):
        # moaz Dec 20 07:14Z (P017 «فبيطلع» said «biTAlaʕ»): sukun on ط - no vowel between ط and the next letter.
        # Family: بيطلع/يطلع/هيطلع/بتطلع/فبيطلع/اطلع/مطلوب… any spoken target with «طْ» + a consonant.
        k = next((i for i, x in enumerate(per) if x in ("T", "TT")), None)      # the heavy T (a prefix ت is light)
        if k is None and "ت" not in bare(tg).split("ط")[0]:
            k = next((i for i, x in enumerate(per) if x in ("t", "tt")), None)
        if k is not None and k + 2 < len(per) and per[k + 1] in VOW and per[k + 2] not in VOW:
            out.append(f"{b}: sukun on ط, a vowel slipped in ({' '.join(per)})")
    # Dec 21 (moaz caught B16 «أهرش؟» said «أَهَرُ» with the ش gone): ANY final consonant right before a pause has no
    # next word to hide under, so its sound must be among the word's last two heard consonants.
    FIN = {"ش": ("$",), "س": ("s", "S"), "ص": ("S", "s"), "ز": ("z", "Z"), "ف": ("f",), "ك": ("k",), "ب": ("b",),
           "د": ("d", "D"), "ر": ("r",), "ل": ("l",), "م": ("m",), "ن": ("n",), "ح": ("H",), "خ": ("x",), "ط": ("T", "t")}
    if pause and b and b[-1] in FIN:
        q = [x.rstrip("0123456789")[:1] if len(x) == 2 and x[0] == x[1] else x for x in per if x not in VOW]
        if not any(x in FIN[b[-1]] for x in q[-2:]):
            out.append(f"{b}: final {b[-1]} before the pause not heard ({' '.join(per)})")
    # Jan 2 2027 (cadence listener, P043 L9 «تلاتة:» heard "alamat", P084 L8 "tana"; the word listeners repair it inside the
    # line): in the count word «تلاتة» the l is followed by a LONG aa and then by t/th (the listener's l/n mix-up is fine)
    if re.fullmatch(r"[وف]?تلاتة", b) and not re.sub(r"[\u064B-\u0652]+$", "", tg).endswith("ت"):
        k = next((i for i, x in enumerate(per) if i > 0 and x in ("l", "ll", "L", "n")), None)
        c = None if k is None else next((x for x in per[k + 1:] if x not in VOW), None)
        if k is None or k + 1 >= len(per) or per[k + 1] not in ("aa", "AA") or c not in ("t", "T", "tt", "TT", "^", "^^", "s", "d"):
            out.append(f"{b}: not said in full ({' '.join(per)})")
    # Dec 21 (B16 «الصغيرة بتنمو» said «…رَتِ»): a word ending in ة that is NOT written as a construct (target ends in
    # a/ه, not ت) must not end in a t sound.
    if b.endswith("ة") and len(b) > 1 and b[-2] not in "طت" and not re.sub(r"[\u064B-\u0652]+$", "", tg).endswith("ت") and per and \
            ((per[-1] in ("t", "T") ) or (len(per) > 1 and per[-2] in ("t", "T") and per[-1] in VOW)):
        out.append(f"{b}: ة read as a construct -t ({' '.join(per)})")
    # moaz Dec 23 16:35Z («صورة»/«حبة» "no need to make damma at the end … not just these two words"): a word ending in
    # ة is said with a plain -a (or -it in a construct), NEVER with a final damma: «صورةُ» / «حبةُ» is wrong everywhere.
    if b.endswith("ة") and per and (per[-1] in ("u", "U", "uu", "UU") or
                                    (len(per) > 1 and per[-1] in ("t", "T") and per[-2] in ("u", "U", "uu", "UU"))):
        out.append(f"{b}: final damma on ة ({' '.join(per)})")
    # Jan 2 2027 (cadence listener, P088 «راسه» "ra'su"): Egyptian «راس» has one long aa; a hamza in it is standard Arabic
    if re.fullmatch(r"[وفبل]{0,2}(?:ال)?راس(?:ي|ك|ه|ها|هم|نا)?", b) and "<" in per[1:]:
        out.append(f"{b}: hamza in راس (Egyptian raas) ({' '.join(per)})")
    if pause and b.endswith("ت"):
        # moaz Dec 17 23:00Z «حتى لو هي انت make sure the last taa is clear»: P015 L3 ended «ʔ i n», the t of «انت»
        # gone. A word that ends in ت right before a pause (end of line, comma, …) has no next word to hide its t
        # under: the t must be heard among the word's last two consonants (انت، بنت، وقت، تحت، وقعت، …).
        q = [x for x in per if x not in VOW]
        if not any(x in ("t", "T", "tt", "TT", "^") for x in q[-2:]):      # ^ = θ, the listener's t/θ class
            out.append(f"{b}: final ت before the pause not heard ({' '.join(per)})")
    if "فِرَق" in tg:
        # moaz Jan 1 20:08Z (F01 «شغالين في فرق», «زي فرق الكورة»): teams = «فِرَق», kasra on ف, fatha on ر
        kf = next((i for i, x in enumerate(per) if x in ("f", "ff")), None)
        kr = next((i for i, x in enumerate(per) if x in ("r", "R", "rr")), None)
        if kf is None or kf + 1 >= len(per) or per[kf + 1] not in ("i", "I", "e"):
            out.append(f"فرق (teams): moaz wants kasra on ف ({' '.join(per)})")
        if kr is None or kr + 1 >= len(per) or per[kr + 1] not in A:
            out.append(f"فرق (teams): moaz wants fatha on ر ({' '.join(per)})")
    else:
        out += moaz_vowels(b, per)
    # moaz Jan 1 20:08Z (F01): «مايل» light ي = maayil, a SHORT i after the ي (heard maayiil / mayl = wrong)
    if re.fullmatch(r"[وبلف]?(?:ال)?مايل[ةه]?", b):
        k = next((i for i, x in enumerate(per) if x in ("y", "yy", "Y")), None)
        if k is None or per[k] == "yy" or k + 1 >= len(per) or per[k + 1] not in ("i", "I", "e"):
            out.append(f"مايل: light ي with a short i (maayil) ({' '.join(per)})")
    # moaz Jan 1 20:08Z (F01): «شوية بشوية» - the first شوية ends in h/a, never t
    if b == "شوية" and tg == "شُوَيَّة" and per and per[-1] in ("t", "T", "d", "tt"):
        out.append(f"شوية: final ة said as t ({' '.join(per)})")
    if b in AUTO_VOW and AUTO_VOW[b][0] == tg and per:     # a context spelling (homograph) is not moaz's word
        _save = MOAZ_VOWELS.get(b); MOAZ_VOWELS[b] = AUTO_VOW[b][1]
        try: out += moaz_vowels(b, per)
        finally:
            if _save is None: MOAZ_VOWELS.pop(b, None)
            else: MOAZ_VOWELS[b] = _save
    return out


# moaz Dec 21 (B16 «للجلد» came back «lil-jald» after he asked for kasra on ج; the gate passed it because no rule
# looked at vowel QUALITY): every vowel moaz named on a word is checked on the heard phones. Key = bare word,
# value = list of (consonant letter, vowel class a/i/u/0) where 0 = sukun (no vowel may follow).
MV_PH = {"ب": ("b",), "ت": ("t", "T", "^"), "ج": ("g", "j"), "ح": ("H",), "خ": ("x",), "د": ("d", "D"), "ر": ("r", "R"),
         "ز": ("z", "Z"), "س": ("s", "S"), "ش": ("$",), "ص": ("S", "s"), "ط": ("T", "t"), "ع": ("E",), "ف": ("f",),
         "ق": ("q", "<"), "ك": ("k",), "ل": ("l", "L"), "م": ("m", "M"), "ن": ("n",), "ه": ("h",), "ء": ("<",), "أ": ("<",), "ض": ("D", "d"), "ظ": ("Z", "z"), "ذ": ("z", "d")}
MOAZ_VOWELS = {}
for _w, _rules in {
        "أهرش": [("ر", "u")], "وأهرش": [("ر", "u")], "اهرش": [("ر", "u")],
        "للجلد": [("ج", "i")], "الجلد": [("ج", "i")], "بالجلد": [("ج", "i")], "جلد": [("ج", "i")], "وجلدك": [("ج", "i")], "وجلد": [("ج", "i")], "والجلد": [("ج", "i")], "فالجلد": [("ج", "i")], "جلدنا": [("ج", "i")], "جلدهم": [("ج", "i")], "جلدك": [("ج", "i")], "جلده": [("ج", "i")], "وجلده": [("ج", "i")], "جلدها": [("ج", "i")], "بجلدك": [("ج", "i")],
        "هتعدي": [("ت", "0")], "عضلة": [("ع", "a"), ("ض", "a")], "العضلة": [("ع", "a"), ("ض", "a")], "عضلات": [("ع", "a"), ("ض", "a")],
        "حط": [("ح", "u")], "وحط": [("ح", "u")], "فحط": [("ح", "u")],
        "بتكبر": [("ك", "0")], "وبتكبر": [("ك", "0")], "تكبر": [("ك", "0")], "بيكبر": [("ك", "0")],
        "كور": [("ك", "u")], "مسلة": [("م", "i")], "طرة": [("ط", "u")], "بيرش": [("ر", "u")],
        "فرق": [("ر", "0")], "متر": [("ت", "0")], "امسك": [("س", "i"), ("ك", "0")],
        # moaz Dec 21 «بيبعت» + Dec 24 04:07Z «الموز بيبرد» (B20): sukun on the stem ب (bi-yib-rad, bi-yib-3at).
        "بيبرد": [("ب", "i"), ("ب", "0")], "عرقك": [("ع", "a"), ("ر", "a")], "وعرقك": [("ع", "a"), ("ر", "a")], "العرق": [("ع", "a"), ("ر", "a")], "بالعرق": [("ع", "a"), ("ر", "a")], "عرق": [("ع", "a"), ("ر", "a")], "هيبرد": [("ب", "0")], "يبرد": [("ب", "0")], "وبيبرد": [("ب", "i"), ("ب", "0")],
        "بيبردوها": [("ب", "i"), ("ب", "0")], "بيبعت": [("ب", "i"), ("ب", "0")], "وبيبعت": [("ب", "i"), ("ب", "0")],
        "هيبعت": [("ب", "0")], "يبعت": [("ب", "0")],
        # moaz Jan 1 03:38Z (F01): «نقلوا» fatha on ق; «الحجر» fatha on ح and ج (never damma); «هتغرز» kasra on ر
        "نقلوا": [("ق", "a")], "ونقلوا": [("ق", "a")], "حجر": [("ح", "a"), ("ج", "a")], "الحجر": [("ح", "a"), ("ج", "a")],
        "والحجر": [("ح", "a"), ("ج", "a")], "للحجر": [("ح", "a"), ("ج", "a")], "بالحجر": [("ح", "a"), ("ج", "a")], "فالحجر": [("ح", "a"), ("ج", "a")],
        "هتغرز": [("ر", "i")], "تغرز": [("ر", "i")], "بتغرز": [("ر", "i")], "وكور": [("ك", "u")]}.items():
    MOAZ_VOWELS[_w] = _rules


# moaz Jan 1 (coordinator: "where the checker lets an old ruling through as a soft warning, make it a hard fail"):
# every lexicon word whose source is moaz now has its vowels CHECKED, not only fed to the voice (الحجر passed with a
# damma although the lexicon said fatha). Vowels on a و/ف/ب/ل prefix, the ال article and the word-final letter are
# left out (they move with the neighbours/pause). Hand-written MOAZ_VOWELS entries win.
H={'\u064e':'a','\u0650':'i','\u064f':'u','\u0652':'0'}
def _lex_vowels(diac, MV_PH):
    out=[]; s=diac
    i=0; pos=0
    letters=[]
    while i<len(s):
        ch=s[i]; i+=1
        if ch in H or ch=='\u0651' or ch in '\u064b\u064c\u064d': continue
        v=None; j=i
        while j<len(s) and (s[j] in H or s[j] in '\u0651\u064b\u064c\u064d'):
            if s[j] in H: v=H[s[j]]
            j+=1
        letters.append((ch,v))
    bare=''.join(c for c,_ in letters)
    start=0
    if bare[:1] in 'وفبل' and len(bare)>4: start=1
    if bare[start:start+2]=='ال': start+=2
    for k,(c,v) in enumerate(letters):
        if k<start or v is None or c not in MV_PH: continue
        if k==len(letters)-1: continue          # word-final vowel: pause-dependent
        out.append((c,v))
    return out

AUTO_VOW = {}      # bare word -> (moaz's vowelled form, rules); applied only when the line's target IS that form
try:
    import eg_lexicon as _EL
    for _k, _v in _EL.LEX.items():
        if isinstance(_v, tuple) and len(_v) > 2 and str(_v[2]).startswith("moaz"):
            _kb = bare(_k)
            if _kb not in MOAZ_VOWELS:
                _r = _lex_vowels(_v[0], MV_PH)
                if _r: AUTO_VOW[_kb] = (_v[0], _r)
except Exception as _e:
    print("fs_word_rules: lexicon vowels not loaded:", _e)


def _base(x):
    return x[:1] if len(x) == 2 and x[0] == x[1] else x


def moaz_vowels(b, per):
    rules = MOAZ_VOWELS.get(b)
    if not rules or not per:
        return []
    out, k = [], 0
    for letter, v in rules:
        ph = MV_PH.get(letter, ())
        j = next((i for i in range(k, len(per)) if _base(per[i]) in ph), None)
        if j is None:
            continue                                  # consonant not heard: other rules report drops
        nxt = per[j + 1] if j + 1 < len(per) else None
        k = j + 1
        cls = "a" if nxt in A else "i" if nxt in I else "u" if nxt in U else "0"
        if nxt is None and v == "0":
            continue
        if cls != v:
            want = {"a": "fatha", "i": "kasra", "u": "damma", "0": "sukun"}[v]
            out.append(f"{b}: moaz wants {want} on {letter} ({' '.join(per)})")
    return out


FIH = {"فيه", "فيها", "فيهم", "وفيه", "وفيها", "وفيهم", "ففيه", "ففيها"}
CICI = re.compile(r"^([وف])?(مشي|نسي|بقي|لقي|جري|صحي|رضي)(ت|تي|نا|تم|وا)?$")    # Egyptian CiCi past verbs
I = {"i", "I", "ii", "II", "e", "ee"}
SHORT = {"a", "A", "i", "I", "u", "U", "e", "o"}


def hundreds_waw(text):
    """script rule (moaz 17:52Z «خمسمية و… don't forget it»): a hundreds word followed straight by another number word
    needs the و: «ألف خمسمية وتمنتاشر», «تسعمية وأربعة وتسعين». Returns the offending pairs."""
    toks = [bare(t) for t in re.findall(r"[\u0621-\u064A\u064B-\u0652\u0670]+", text)]
    nums = set(("واحد واحدة اتنين تلاتة تلات أربعة أربع خمسة خمس ستة ست سبعة سبع تمانية تمان تسعة تسع عشرة عشر "
                "حداشر اتناشر تلتاشر أربعتاشر اربعتاشر خمستاشر ستاشر سبعتاشر تمنتاشر تسعتاشر "
                "عشرين تلاتين أربعين خمسين ستين سبعين تمانين تسعين").split())
    bad = []
    for a, n in zip(toks, toks[1:]):
        if (HUND.match(a) or a in ("مية", "مِية")) and n in nums:
            bad.append((a, n))
    return bad
