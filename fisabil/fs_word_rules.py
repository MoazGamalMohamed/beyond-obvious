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


def check(tok, tg, per):
    """problems of ONE word: tok = script token, tg = its spoken target, per = phones heard for it (list)"""
    b = bare(tok); g = bare(tg); out = []
    if not per:
        return out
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
    return out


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
