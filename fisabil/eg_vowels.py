# -*- coding: utf-8 -*-
"""Word-by-word VOWEL check of a take against its verified Egyptian target.

target  : the verified Egyptian vocalization of every word (eg_lexicon) -> broad phoneme classes
heard   : wav2vec2 IPA phonemes of the take                             -> same broad classes
align   : global alignment (DP) with phonetic costs; then, per word, every interior vowel must
          come out in the right class (fatha=A, kasra=I, damma=U) and must not be dropped.
This is what catches تُضلم for تِضلم, مِستعمل for مُستعمل, لَفّات for لَفِّت, نَفْس for نَفَس.
"""
import os, re, unicodedata

FATHA, KASRA, DAMMA, SUKUN, SHADDA, TANWIN_F = "َ", "ِ", "ُ", "ْ", "ّ", "ً"
HARAKA = {FATHA: "A", KASRA: "I", DAMMA: "U"}
CONS = {"ب": "B", "ت": "T", "ث": "T", "ج": "K", "ح": "H", "خ": "K", "د": "T", "ذ": "S", "ر": "R", "ز": "S",
        "س": "S", "ش": "SH", "ص": "S", "ض": "T", "ط": "T", "ظ": "S", "ع": "H", "غ": "K", "ف": "F", "ق": "QQ",
        "ك": "K", "ل": "L", "م": "M", "ن": "N", "ه": "H", "و": "W", "ي": "J", "ء": "H", "أ": "H", "إ": "H",
        "ؤ": "H", "ئ": "H"}
SUN = set("تثدذرزسشصضطظلن")


EMPH = set("ضطصظقخغر")


# words where ق may stay a real /q/ (moaz: مستقيم, عميق are fine as written) -- any other ق must be the
# Egyptian glottal stop: a heard MSA /q/ there is an error (e.g. دقايق = da'aayi', never daqaayiq)
QFREE = {"القصة", "الإرهاق", "عملاق", "القرن", "مستقيم", "عميق", "قرآن", "القرآن", "قانون", "دقيق", "حقيقي", "الحقيقة", "تقريبا", "قارة"}
# words where ق MUST be a real /q/ (moaz, Dec 9: «بتنقذ» with ق, not a hamza; his own reading of B38/A39/B25 says
# n-q-z: bitinqiz, binqiz, binqizni). A glottal stop or a dropped ق there is an error. Spoken forms write ذ as ز,
# as he says it, so both spellings are listed.
QREQ = {"القاهرة", "والقاهرة", "للقاهرة", "بالقاهرة", "قاهرة", "مستقيم", "مستقيمة", "المستقيم", "مستقيمين", "والمستقيم", "ومستقيمة", "والقنبلة", "للقنبلتين", "الإنقاذ", "الإنقاز", "أنقذت", "أنقزت", "أنقذ", "أنقز", "قنبلتين", "قنبلة", "القنبلة", "قنابل", "انقذوها", "انقزوها", "أنقزوها", "أنقذوها", "انقاذها", "انقازها", "تنقذ", "تنقز", "هتنقذ", "ينقذ", "بتنقذ", "بينقذ", "بينقذني", "ينقذك", "هتنقذك", "بتنقز", "بينقز", "بينقزني", "ينقزك", "هتنقزك", "اتنقذوا", "اتنقزوا", "بينقذهم", "بينقزهم", "ينقذوا", "ينقزوا", "ينقذوهم", "ينقزوهم", "واتنقذوا", "واتنقزوا", "وأنقذ", "وأنقز", "وأنقذوا", "وأنقزوا", "اتنقذت", "اتنقزت", "تنقذهم", "تنقزهم", "ينقذها", "ينقزها", "إنقاذ", "إنقاز", "فأنقذ", "فأنقز", "أنقذها", "أنقزها", "أنقذوه", "أنقزوه", "أنقذوها", "أنقزوها", "اتنقذ", "اتنقز", "ينقذه", "ينقزه",
        # moaz Dec 19 01:30Z: «عمقها and all its derivatives should be with ق not hamza»
        "عمق", "العمق", "وعمق", "بعمق", "عمقها", "وعمقها", "عمقه", "وعمقه", "عمقهم", "أعمق", "اعمق", "لأعمق", "وأعمق", "الأعمق", "بأعمق"}   # Dec 17: T011/T012/T014 forms
HARAKAT_RE = re.compile("[\u064B-\u0652\u0670]")


def g2p(word):
    toks = _g2p(word)
    if "ق" in word:
        bw = HARAKAT_RE.sub("", word)
        cls = "QR" if bw in QREQ else ("Q" if bw in QFREE else "QH")
        toks = [("C", cls) if t == ("C", "QQ") else t for t in toks]
    letters = [c for c in word if c in CONS or c in "اآىة"]
    # crude: if the word contains an emphatic/uvular, its fatha vowels may be backed ([ɑ]/[ɔ])
    if any(c in EMPH for c in word) or (HARAKAT_RE.sub("", word) in HEAVY_MAYYA and "\u0645\u064e" in word):
        # (water مَيَّة has a HEAVY meem in Egyptian, moaz Dec 7: its fatha is backed like next to ص)
        toks = [("V", "A*") if t == ("V", "A") else t for t in toks]
    if "ع" in word or "ح" in word:
        toks = [("V", "I*") if t == ("V", "I") else t for t in toks]
    return toks


def _g2p(word):
    """fully diacritized Egyptian word -> list of tokens ('C',cls) / ('V',cls) ; '?' = any vowel."""
    w = word
    toks = []
    m = re.match(r"^([وفبكل]?)" + "([ً-ْ]?)" + r"(ال)(.*)$", w)
    if m and len(m.group(4)) > 1:                                   # (prefix +) definite article il-
        pre, pv, _, rest = m.groups()
        if pre:
            toks.append(("C", CONS[pre])); toks.append(("V", "?"))
        nxt = rest[0]
        if nxt in SUN:                                              # sun letter: il-sh-shams -> ish-shams
            toks.append(("V", "?"))
        else:
            toks += [("V", "?"), ("C", "L")]
        w = rest
    elif w[:1] == "و" and len(w) > 2 and w[1:2] in (KASRA, FATHA):  # conjunction wi-/wa-
        toks += [("C", "W"), ("V", "?")]; w = w[2:]
    i = 0
    chars = list(w)
    while i < len(chars):
        ch = chars[i]
        nx = chars[i + 1] if i + 1 < len(chars) else ""
        last_v = toks[-1][1] if toks and toks[-1][0] == "V" else None
        if ch in HARAKA:
            toks.append(("V", HARAKA[ch]))
        elif ch == SHADDA:
            for k in range(len(toks) - 1, -1, -1):                  # double the last consonant
                if toks[k][0] == "C":
                    toks.insert(k + 1, ("C2", toks[k][1])); break
        elif ch in (SUKUN,):
            pass
        elif ch == TANWIN_F:
            toks += [("V", "A"), ("C", "N")]
        elif ch == "ا":
            if i == 0:
                toks += [("C", "H")] if nx not in HARAKA else []
                if nx not in HARAKA:
                    toks.append(("V", "?"))
            elif last_v != "A":                                     # long a: fatha + alif = ONE vowel token
                toks.append(("V", "A"))
        elif ch == "آ":
            toks += [("C", "H"), ("V", "A")]
        elif ch in ("ى",):
            if last_v != "A":
                toks.append(("V", "A"))
        elif ch == "ة":
            if last_v is None:                                      # taa marbuta = -a only if no vowel already
                toks.append(("V", "A"))
        elif ch == "و" and last_v == "U" and nx not in HARAKA and nx != SHADDA:
            pass                                                    # long u (damma already there)
        elif ch == "ي" and last_v == "I" and nx not in HARAKA and nx != SHADDA:
            pass                                                    # long i (kasra already there)
        elif ch == "ي" and i == len(chars) - 1 and last_v is None:
            toks.append(("V", "I"))
        elif ch == "ه" and i == len(chars) - 1:
            prev = chars[i - 1] if i else ""
            if prev == SHADDA or (prev not in HARAKA and prev != SUKUN):
                toks.append(("V", "A"))                             # لِسَّه -> lissa
            else:
                toks.append(("C?", "H"))                            # دَه / عُمْرُه : final h silent
        elif ch in CONS:
            toks.append(("C", CONS[ch]))
        i += 1
    return toks


# ---------------------------------------------------------------- heard phonemes -> classes
VA = {"a", "æ", "ɑ", "ɐ", "ʌ"}
VI = {"i", "ɪ", "ɨ"}
VEe = {"e"}
VU = {"u", "ʊ", "ɵ"}
VO = {"o", "ɔ", "ɒ"}
VY = {"ɯ", "ɘ", "ʉ"}            # central/unrounded high vowel: between kasra and damma (kasra next to ض/ص)
CMAP = {"t": "T", "d": "T", "ts": "T", "dz": "T", "s": "S", "z": "S", "θ": "DH", "ð": "DH", "ʃ": "SH", "ʒ": "SH",
        "tʃ": "SH", "k": "K", "ɡ": "K", "g": "K", "q": "Q", "x": "K", "χ": "K", "ɣ": "K", "ʁ": "K", "c": "K",
        "ɟ": "K", "dʒ": "K", "h": "H", "ħ": "H", "ʕ": "H", "ʔ": "H", "ɦ": "H", "b": "B", "p": "B", "m": "M",
        "n": "N", "ŋ": "N", "f": "F", "v": "F", "l": "L", "ɫ": "L", "r": "R", "ɹ": "R", "ɾ": "R", "ʀ": "R",
        "w": "W", "ʋ": "W", "j": "J"}


def heard_classes(phones):
    out = []
    for tok in phones.split():
        t = "".join(c for c in unicodedata.normalize("NFD", tok) if not unicodedata.combining(c))
        t = t.replace("ː", "").replace("[", "").replace("ˤ", "").strip()
        if not t:
            continue
        if t in ("aɪ", "ai"):
            out += [("V", "A"), ("C", "J")]; continue
        if t in ("aʊ", "au"):
            out += [("V", "A"), ("C", "W")]; continue
        if t in ("eɪ", "ei"):
            out += [("V", "I"), ("C", "J")]; continue
        if t in ("oʊ", "ou"):
            out += [("V", "U"), ("C", "W")]; continue
        if t in VA:
            out.append(("V", "A"))
        elif t in VI:
            out.append(("V", "I"))
        elif t in VEe:
            out.append(("V", "e"))
        elif t in VU:
            out.append(("V", "U"))
        elif t in VO:
            out.append(("V", "O"))
        elif t in VY:
            out.append(("V", "Y"))
        elif t in ("ɛ", "œ"):
            out.append(("V", "E"))
        elif t in ("ə", "ɚ", "ɜ"):
            out.append(("V", "?"))
        elif t in CMAP:
            out.append(("C", CMAP[t]))
        elif len(t) > 1 and t[0] in CMAP:
            out.append(("C", CMAP[t[0]]))
    return out


HEAVY = set("صضطظ")
VCOST = {  # (target, heard) -> cost ; target A* = fatha next to an emphatic/uvular (backed in Egyptian)
    ("A", "A"): 0, ("A", "E"): .2, ("A", "e"): .5, ("A", "O"): .9, ("A", "U"): .9, ("A", "I"): .9,
    ("A*", "A"): 0, ("A*", "E"): .2, ("A*", "e"): .5, ("A*", "O"): .3, ("A*", "U"): .9, ("A*", "I"): .9,
    ("I", "I"): 0, ("I", "E"): .8, ("I", "e"): 0, ("I", "A"): .9, ("I", "U"): .9, ("I", "O"): .9,
    ("I*", "I"): 0, ("I*", "e"): 0, ("I*", "E"): .5, ("I*", "A"): .5, ("I*", "U"): .9, ("I*", "O"): .9,
    ("I", "Y"): .4, ("I*", "Y"): .3, ("U", "Y"): .4, ("A", "Y"): .7, ("A*", "Y"): .5,
    ("U", "U"): 0, ("U", "O"): 0, ("U", "e"): .9, ("U", "E"): .9, ("U", "A"): .9, ("U", "I"): .9,
}


def _sub(t, h):
    tk, tc = t; hk, hc = h
    tv, hv = tk == "V", hk == "V"
    if tv and hv:
        if tc in ("?", "ART") or hc == "?":
            return 0.2
        return VCOST.get((tc, hc), 0.9)
    if not tv and not hv:
        if tc == hc:
            return 0.0
        if tc == "QH":                       # Egyptian glottal ق
            return {"H": 0.0, "Q": 0.2, "K": 0.5}.get(hc, 0.7)   # Q aligns cheaply, flagged explicitly
        if tc == "Q":                        # whitelisted ق: q or glottal both fine
            return {"Q": 0.0, "H": 0.0, "K": 0.2}.get(hc, 0.7)
        if tc == "QR":                       # ق that must stay /q/ (QREQ): a glottal aligns, flagged explicitly
            return {"Q": 0.0, "K": 0.2, "H": 0.2}.get(hc, 0.7)
        if hc == "Q":
            return 0.3 if tc == "K" else 0.7
        if hc == "DH":                       # interdental: never Egyptian
            return 0.4 if tc in ("S", "T") else 0.7
        if {tc, hc} <= {"T", "S"} or "H" in (tc, hc):
            return 0.4
        return 0.7
    pair = {tc, hc}
    if pair in ({"J", "I"}, {"W", "U"}, {"W", "O"}):
        return 0.3
    return 1.2


def _del(t):
    k, c = t
    if k == "V":
        return 0.1 if c == "?" else 0.6
    if k in ("C2", "C?"):
        return 0.1
    return 0.15 if c in ("H", "QH", "Q", "QR") else 0.5


def _ins(h):
    k, c = h
    if k == "V":
        return 0.1 if c == "?" else 0.5
    return 0.6 if c in ("Q", "DH") else 0.4


def align(target, heard):
    n, m = len(target), len(heard)
    INF = 1e9
    D = [[INF] * (m + 1) for _ in range(n + 1)]; B = [[None] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if i and D[i - 1][j] + _del(target[i - 1][:2]) < D[i][j]:
                D[i][j] = D[i - 1][j] + _del(target[i - 1][:2]); B[i][j] = "d"
            if j and D[i][j - 1] + _ins(heard[j - 1]) < D[i][j]:
                D[i][j] = D[i][j - 1] + _ins(heard[j - 1]); B[i][j] = "i"
            if i and j:
                c = D[i - 1][j - 1] + _sub(target[i - 1][:2], heard[j - 1])
                if c < D[i][j]:
                    D[i][j] = c; B[i][j] = "s"
    path, i, j = [], n, m
    while i or j:
        b = B[i][j]
        if b == "s":
            path.append((i - 1, j - 1)); i -= 1; j -= 1
        elif b == "d":
            path.append((i - 1, None)); i -= 1
        else:
            path.append((None, j - 1)); j -= 1
    return D[n][m], path[::-1]


def _proclitic(w):
    """word starts with a one-letter proclitic (wi-/bi-/li-/fi-/ki-) on a stem of 3+ letters: its short vowel
    elides in natural Egyptian speech (b-surʕa, w-baʕdaha), so ONLY its dropping is not an error. A wrong or
    extra vowel there is still flagged."""
    letters = re.sub(r"[\u064b-\u0652\u0670]", "", w)
    return len(w) > 2 and w[0] in "وبلفك" and w[1] == "\u0650" and w[2] not in "اويى" and len(letters) >= 4


def check_line(words_diac, phones, strict=(), hard=None, construct=None, breaks=(), native="auto", trace=None):
    """words_diac: fully diacritized targets IN CONTEXT (construct heads already in their -it form, see
    eg_context / fisabil_tts.line_targets). strict: indexes of words where a DROPPED vowel is an error too
    (minimal pairs like نَفَس/نَفْس). construct: indexes of construct heads; breaks: indexes of words followed
    by punctuation (a phrase starts after them). Returns (n_bad, [(word, reasons)])."""
    bare = [HARAKAT_RE.sub("", w) for w in words_diac]
    if construct is None:                    # caller without context: old leniency for an -a head before ال
        construct = {i for i in range(len(bare) - 1) if bare[i].endswith("ة") and not bare[i].startswith("ال")
                     and bare[i + 1].startswith("ال")}
    construct = set(construct)
    tks = [g2p(w) for w in words_diac]
    for wi, w in enumerate(words_diac):      # the article vowel is REQUIRED at a phrase start and after a consonant
        has_art, _sun = _article(w)          # (naḥyit iš-šarʔ); after a vowel it elides (fi š-šams)
        if has_art and tks[wi] and tks[wi][0] == ("V", "?") and b_need_vowel(wi, tks, breaks, construct):
            tks[wi][0] = ("V", "ART")
    target = []
    for wi, tk in enumerate(tks):
        for p, t in enumerate(tk):
            target.append((t[0], t[1], wi, p, len(tk)))
    heard = heard_classes(phones)
    _, path = align([(t[0], t[1]) for t in target], heard)
    # construct state (iḍāfa): an indefinite noun in -a (taa marbuta) right before a definite word is said -it in
    # Egyptian (مَيِّت الأرض, فرقعِت البالونة); its final -a may be heard as [i]/[e] without that being a slip
    bad = {}

    def add(wi, pos, why):
        """record a flag; a vowel-level flag that most native Egyptians also get on this word at this place is how
        the word is said (eg_native, "copy the natives"), so it is waived, except on moaz's words / minimal pairs."""
        if trace is not None:
            trace.append((wi, pos, why))
        if native == "auto":                 # moaz's own reading of this line gets the same flag: that is how a
            import native_ref                # native says it, or a listener artifact on both voices (Dec 8)
            if native_ref.waive(words_diac, wi, why):
                return
        if native == "auto" and (hard is None or wi not in hard) and os.environ.get("FS_NATIVE", "1") != "0":
            import eg_native
            if eg_native.waivable(why) and eg_native.waived(words_diac[wi], pos, why):
                return
        bad.setdefault(wi, []).append(why)

    for ti, hj in path:
        if ti is None:
            continue
        kind, cls, wi, pos, L = target[ti]
        if kind != "V" and hj is None and cls == "QR":
            add(wi, pos, "q not said (moaz: بتنقذ = bitinqiz)")
            continue
        if kind != "V" and hj is not None:
            hc = heard[hj][1]
            if cls == "QH" and hc == "Q":
                add(wi, pos, "MSA q (Egyptian says a glottal stop)")
            elif cls == "QR" and hc not in ("Q", "K"):
                add(wi, pos, "glottal stop where Egyptians keep q (moaz: بتنقذ = bitinqiz)")
            elif hc == "DH":
                add(wi, pos, "interdental th/dh (not Egyptian)")
            continue
        if kind != "V" or cls in ("?", "ART"):
            continue
        edge = pos == 0 or pos == L - 1
        if hj is None:
            glide = ti > 0 and target[ti - 1][2] == wi and \
                ((cls.startswith("I") and target[ti - 1][1] == "J") or (cls.startswith("U") and target[ti - 1][1] == "W"))
            # [i] right after the glide [j] (or [u] after [w]) is spectrally continuous with it: the phoneme model
            # cannot hear it as a separate segment, so its "absence" is not evidence of a slip (دقايق = daʔaa-yeʔ)
            if wi in strict and not edge and not glide and not (pos == 1 and _proclitic(words_diac[wi])):
                add(wi, pos, f"dropped {cls}")
        elif wi in strict and not edge and heard[hj][0] != "V":
            add(wi, pos, f"{cls.strip('*')}->{heard[hj][1]} (vowel heard as consonant)")
        elif wi in strict and not edge and cls in ("I", "I*", "U") and heard[hj][0] == "V" \
                and _sub(("V", cls), heard[hj]) >= 0.35 \
                and not (hard is not None and wi not in hard and cls in ("I", "I*") and heard[hj][1] in ("E", "e")):
            # kasra/damma must be CLEAR; on ordinary words a kasra heard as [e] is the normal Cairene allophone
            # (ḥiss ~ ḥess), on moaz's words and minimal pairs ("hard") it must be a clear [i]
            add(wi, pos, f"{cls.strip('*')}->{heard[hj][1]} (unclear)")
        elif heard[hj][0] == "V" and pos == L - 2 and words_diac[wi].endswith("\u064e\u0643") \
                and cls.startswith("A") and heard[hj][1] in ("I", "e"):
            # 2nd-person ending -ak (masc.) heard as -ik/-ek: a gender slip a listener hears at once (راسَك -> راسِك)
            add(wi, pos, f"-ak heard as -{heard[hj][1].lower()}k (gender)")
        elif heard[hj][0] == "V" and pos == L - 2 and words_diac[wi].endswith("\u0650\u0643") \
                and cls.startswith("I") and heard[hj][1] == "A":
            add(wi, pos, "-ik heard as -ak (gender)")
        elif heard[hj][0] == "V" and _sub(("V", cls), heard[hj]) >= 0.8 and not (pos == L - 1 and cls.startswith("A") and heard[hj][1] in ("e", "E")) \
                and not (pos == L - 1 and cls.startswith("I") and heard[hj][1] in ("E", "e")) \
                and not (pos == L - 1 and cls.startswith("A") and wi in construct and heard[hj][1] in ("I", "e", "E")) \
                and not (wi not in strict and cls[0] in "IA" and heard[hj][1] in ("U", "O") and HEAVY & set(words_diac[wi])):
            # Dec 12: a kasra/fatha heard backed ([u]/[o]) in a word with a heavy letter is emphasis spreading, the normal
            # Egyptian sound: on moaz's own reading this flag fires 1.7x more often in such words (38 of the 53 swaps there
            # are exactly this), so outside his own words it only ranks takes (the every-word pass still reports it)
            # word-final vowels: Cairene fronting (-a ~ [e], -i ~ [e]) is fine, but a final -a heard as a clear [i]
            # (حتة -> حتي) or a final -i heard as [a] changes the word (Dec 7 re-listen) -> flagged
            add(wi, pos, f"{cls.strip('*')}->{heard[hj][1]}")
    # context rules on EVERY word, whatever the strict set (Dec 12 fast lane): on moaz's own reading of 999 lines they
    # are much quieter than the vowel rule (article 170 flags, ق 47, construct 17 lines, against 28% of all words for the
    # vowel rule), so a flag there is far more often a real slip than a "dropped" vowel is
    _context_rules(words_diac, target, heard, path, set(range(len(words_diac))), construct, breaks, bad)
    last = lastpos = None                                            # stray vowels INSIDE a strict word
    for k, (ti, hj) in enumerate(path):
        if ti is not None:
            last, lastpos = target[ti][2], target[ti][3]; continue
        if last is None or last not in strict or heard[hj][0] != "V" or heard[hj][1] == "?":
            continue
        nxt = next((target[p][2] for p, _ in path[k + 1:] if p is not None), None)
        if nxt == last:
            add(last, lastpos, f"extra vowel {heard[hj][1]}")
    if os.environ.get("FS_SUKUN", "1") != "0":
        _sukun_rule(words_diac, target, heard, path, strict, add)
    return len(bad), [(wi, words_diac[wi], why) for wi, why in sorted(bad.items())]


def _sukun_rule(words_diac, target, heard, path, strict, add):
    """moaz, Dec 8: «نَفْسَها» came out nafasha (heard n e f ɛ s e). A clear vowel heard INSIDE a word between two
    consonants that the script joins with a sukun (f-s) is an inserted vowel, on every word (before: only on minimal
    pairs). Searched in the stretch of heard phones the aligner gives the word (+-2), not on the alignment path
    itself: with a swallowed ending the aligner prefers to shift the vowels (Dec 8 trace). Not judged: a word-final
    cluster (Egyptian epenthesis, ʔabl ~ ʔabil), the article / a one-letter proclitic at the start of a word."""
    span = {}
    for ti, hj in path:
        if ti is not None and hj is not None:
            wi = target[ti][2]
            lo, hi = span.get(wi, (hj, hj))
            span[wi] = (min(lo, hj), max(hi, hj))
    byw = {}
    for t in target:
        byw.setdefault(t[2], []).append(t)
    for wi, tk in byw.items():
        if wi not in span:
            continue
        w = words_diac[wi]
        L = len(tk)
        cls = [(t[0], t[1]) for t in tk]
        triples = {(cls[p][1], cls[p + 2][1]) for p in range(L - 2) if cls[p + 1][0] == "V" and cls[p][0] != "V"}
        lo, hi = span[wi]
        lo, hi = max(0, lo - 2), min(len(heard) - 1, hi + 2)
        for p in range(L - 1):
            a, b = tk[p], tk[p + 1]
            if a[0] != "C" or b[0] != "C" or p + 1 >= L - 1 or a[1] == b[1]:
                continue
            if p <= 2 and (_article(w)[0] or _proclitic(w)):
                continue
            if (a[1], b[1]) in triples:                       # the word itself has a-V-b elsewhere
                continue
            for j in range(lo, hi - 1):
                if heard[j] == ("C", a[1]) and heard[j + 1][0] == "V" and heard[j + 1][1] != "?" \
                        and heard[j + 2] == ("C", b[1]):
                    add(wi, p, f"extra vowel {heard[j + 1][1]} where the script has a sukun")
                    break


# ---------------------------------------------------------------- context rules (moaz, Dec 7 re-listen)
HEAVY_MAYYA = {"مية", "المية", "والمية", "بالمية", "للمية", "ومية", "بمية", "ميت"}


def _article(w):
    """(has a bare article il- at token 0, its letter is a sun letter) for a diacritized word."""
    m = re.match(r"^([وفبكل]?)([\u064b-\u0652]?)(ال)(.*)$", w)
    if not m or len(m.group(4)) <= 1 or m.group(1):
        return False, False
    return True, m.group(4)[0] in SUN


def b_need_vowel(wi, tks, breaks, construct):
    if wi == 0 or (wi - 1) in breaks:
        return True
    if (wi - 1) in construct:                # surʕit iṣ-ṣarūx: -it and il- may share one vowel (surʕt iṣ-ṣ / surʕi tiṣ-ṣ)
        return False
    prev = tks[wi - 1]
    # after a word ending in the glide y/w (زي، جوّ) the article's i is spectrally continuous with the glide
    # (zayy iṣ-ṣarūx = [zajjisˤ...]): the phoneme model cannot hear it as a separate vowel, exactly like the
    # [i] after [j] inside a word (Dec 7: «زي الصاروخ» failed every shipped take while the raw take passed)
    return bool(prev) and prev[-1][0] in ("C", "C2") and prev[-1][1] not in ("J", "W")


def _context_rules(words_diac, target, heard, path, strict, construct, breaks, bad):
    """errors that depend on the word's neighbours or on consonants, all heard on the take itself:
    1. the definite article must be SAID: after a pause or a consonant its vowel is audible (ناحيت الشرق =
       naḥyit iš-šarʔ, never "naḥya šarʔ"); a moon-letter l (القمر = il-ʔamar) must be there in any context;
    2. construct heads say their taa (سرعة الصاروخ = surʕit iṣ-ṣarūx): the -it vowel must not be heard as -a,
       and the t must be heard;
    3. a taa marbuta that is NOT construct stays silent (البلحة الناشفة, never il-balaḥat);
    4. Egyptian ق is a glottal stop: a heard k/q anywhere in a word whose only velar/uvular is ق is the MSA /q/
       (القمر heard as "kamar");
    5. (water مَيَّة: heavy meem -> eg_emph, measured on the audio)"""
    nw = len(words_diac)
    owner, last = [], None
    for ti, hj in path:                         # every path entry belongs to a word (insertions: the word before)
        if ti is not None:
            last = target[ti][2]
        owner.append(last if last is not None else 0)
    entry = {}                                  # (word, token position) -> index in path
    for k, (ti, hj) in enumerate(path):
        if ti is not None:
            entry[(target[ti][2], target[ti][3])] = k
    toks_of = {}
    for t in target:
        toks_of.setdefault(t[2], []).append(t)

    def flag(wi, why):
        if why not in bad.get(wi, []):
            bad.setdefault(wi, []).append(why)

    for wi in range(nw):
        if wi not in strict or wi not in toks_of:
            continue
        w = words_diac[wi]; b = HARAKAT_RE.sub("", w); tk = toks_of[wi]; L = len(tk)
        # 1. definite article
        has_art, sun = _article(w)
        if has_art:
            k0 = entry.get((wi, 0))
            v_gone = k0 is None or path[k0][1] is None
            if tk[0][1] == "ART" and v_gone:
                flag(wi, "article il- not said (ال dropped)")
            first = HARAKAT_RE.sub("", w)[2:3]
            if not sun and first not in ("ج", "ك"):          # Egyptian may assimilate ج/ك (ig-gaww, ik-kubbaya)
                lo = max(0, (entry.get((wi, 0)) or 0) - 2)
                hi = entry.get((wi, 2), (entry.get((wi, 1)) or 0) + 1)
                if not any(path[k][1] is not None and heard[path[k][1]] == ("C", "L") for k in range(lo, hi + 1)):
                    flag(wi, "article l not said (ال dropped)")   # ʕala l-bēḍa: one l serves both words
            elif sun and b != "اللي" and v_gone and tk[0][1] != "ART" and (wi - 1) in construct:
                # after a construct head (naḥyit iš-šarʔ, surʕit iṣ-ṣarūx) the article's i must sound between the
                # head's t and the sun letter ("surʕit ṣarūx" = moaz's dropped ال); the head's own i may elide.
                pt = toks_of.get(wi - 1, [])
                kt = entry.get((wi - 1, len(pt) - 1))                     # the head's t
                ks = next((entry[(wi, p)] for p in range(1, L) if (wi, p) in entry and tk[p][0] in ("C", "C2")), None)
                if kt is not None and ks is not None and path[kt][1] is not None and not any(
                        path[k][1] is not None and heard[path[k][1]][0] == "V" for k in range(kt + 1, ks)):
                    flag(wi, "article il- not said (no vowel between the construct t and the sun letter)")
            # after a vowel (fi š-šams) the article is only the doubled sun letter: the phoneme model writes ONE token
            # for a geminate, so it cannot be judged there (Dec 7: every such flag in the December run was this)
        # 2. construct -it
        if wi in construct and L >= 2 and tk[-1][:2] == ("C", "T") and tk[-2][0] == "V":
            kv, kt = entry.get((wi, L - 2)), entry.get((wi, L - 1))
            hv = path[kv][1] if kv is not None else None
            if hv is not None and heard[hv][0] == "V" and heard[hv][1] in ("A", "O", "U"):
                flag(wi, "construct -it said as -a (the taa must be said: سرعة الصاروخ = surʕit)")
            if kt is None or path[kt][1] is None:
                flag(wi, "construct: final t not said")
            elif wi + 1 < nw and _article(words_diac[wi + 1])[0] and wi in bad:
                # surʕt iṣ-ṣarūx: the -it vowel may merge with the article's when the t is heard
                bad[wi] = [y for y in bad[wi] if not y.startswith("dropped I")] or bad.pop(wi) and None
                if wi in bad and bad[wi] is None:
                    bad.pop(wi)
        # 3. silent taa marbuta said as -at
        if b.endswith("ة") and wi not in construct:
            kl = entry.get((wi, L - 1))
            if kl is not None:
                for k in range(kl + 1, len(path)):
                    ti, hj = path[k]
                    if ti is not None:
                        break
                    if heard[hj] == ("C", "T"):
                        flag(wi, "taa marbuta said as -at (البلحة -> il-balaḥat)"); break
        # 4. heavy ق
        if any(t[1] == "QH" for t in tk) and not any(t[1] in ("K", "Q") for t in tk):
            for k, (ti, hj) in enumerate(path):
                if owner[k] == wi and hj is not None and heard[hj][0] == "C" and heard[hj][1] in ("K", "Q"):
                    flag(wi, "MSA q (Egyptian says a glottal stop)"); break
        # 5. water مَيَّة: its HEAVY meem is measured on the audio by eg_emph (vowel F2). The earlier proxy here
        # (a second y token) cannot work: the phoneme model writes one [j] for a geminate, even in heavy takes.
