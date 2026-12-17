# -*- coding: utf-8 -*-
"""Spellings that contradict moaz's own rulings.

moaz Dec 17 07:05Z: «وقعت» ق must carry a sukun. LEX had «وِقْعِت» since the morning, but FIRST_MODE sends the voice
ALTS[0] = «وِءَعِت» (a FATHA after the hamza): the voice was fed the very mistake he had corrected, and every take
said it. A rule is only real when every spelling the voice can be fed agrees with it.

For every LEX word, compare its verified vocalization with each spelling the voicer may feed instead (ALTS, and
FIRST_MODE alt0/alt1). Letters are aligned after folding ق/ء/أ/إ/ئ/ؤ (Egyptian ق = hamza) and ة/ت; a position where
both spellings carry a mark and the marks differ (sukun vs vowel, or fatha/kasra/damma) is a contradiction.

  python -I fs_rules_check.py            # all words, moaz's first
  python -I fs_rules_check.py --moaz     # only words moaz ruled on (exit 1 if any contradiction)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import eg_lexicon as L

MARKS = {"\u064e": "a", "\u064f": "u", "\u0650": "i", "\u0652": "0", "\u064b": "a", "\u064c": "u", "\u064d": "i"}
SHADDA = "\u0651"
FOLD = {"ق": "Q", "ء": "Q", "أ": "Q", "إ": "Q", "ئ": "Q", "ؤ": "Q", "ة": "ت", "ى": "ي", "آ": "ا", "ٱ": "ا"}


def units(s):
    """[(letter, mark or None)] — mark = a/i/u/0 (sukun); shadda kept apart (Egyptian takes often drop it)"""
    out = []
    for ch in s:
        if ch in MARKS:
            if out: out[-1][1] = MARKS[ch]
        elif ch == SHADDA or ch in "\u0670\u0640":
            continue
        elif "\u0600" <= ch <= "\u06ff":
            out.append([FOLD.get(ch, ch), None])
    return out


def contradictions(target, spelled):
    a, b = units(target), units(spelled)
    if [x for x, _ in a] != [x for x, _ in b]:
        return None                                   # letters differ (a respelling): not comparable letter by letter
    return [(i, x, m1, m2) for i, ((x, m1), (_, m2)) in enumerate(zip(a, b)) if m1 and m2 and m1 != m2]


def check(moaz_only=False):
    bad = []
    for w, alts in L.ALTS.items():
        e = L.LEX.get(w)
        if not e:
            continue
        tgt, src = e[0], e[2] if len(e) > 2 else ""
        if moaz_only and src != "moaz":
            continue
        mode = L.FIRST_MODE.get(w, "")
        for k, sp in enumerate(alts):
            c = contradictions(tgt, sp)
            if c:
                fed = mode == f"alt{k}"
                bad.append((src == "moaz", fed, w, tgt, sp, k, c))
    bad.sort(key=lambda x: (not x[0], not x[1]))
    return bad


if __name__ == "__main__":
    mo = "--moaz" in sys.argv
    bad = check(mo)
    for m, fed, w, tgt, sp, k, c in bad:
        print(f"{'MOAZ ' if m else ''}{'FED ' if fed else ''}{w}: LEX {tgt} vs ALTS[{k}] {sp}: "
              + ", ".join(f"letter {i + 1} {x}: {m1} vs {m2}" for i, x, m1, m2 in c))
    print(len(bad), "contradictions")
    sys.exit(1 if (mo and bad) else 0)
