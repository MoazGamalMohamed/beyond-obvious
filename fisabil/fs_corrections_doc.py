# -*- coding: utf-8 -*-
"""Writes EGYPTIAN_CORRECTIONS.md: every pronunciation mistake found so far and how it is now prevented.
Built from the same files the gate enforces, so it is always current. Run: python -I fs_corrections_doc.py"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "EGYPTIAN_CORRECTIONS.md")
H = re.compile("[ً-ْٰ]")


def build():
    import json
    import eg_lexicon as L, eg_context as EC, eg_ref as R, eg_emph as EM, eg_corrections as C, eg_native as NV
    nat = json.load(open(NV.TABLE, encoding="utf-8")) if os.path.exists(NV.TABLE) else {}
    lex = L.LEX
    by = lambda src: sorted((k, v) for k, v in lex.items() if v[2] == src)
    out = ["# Egyptian pronunciation corrections (Fi Sabil)", "",
           "Every mistake found so far in the Arabic narration, and what now stops it from coming back. "
           "New videos inherit all of it automatically: every script is checked against these rules before "
           "voicing, and every take is listened to and refused unless it passes them.", "",
           "This file is generated from the rules the gate uses (`python -I fs_corrections_doc.py`, also run by "
           "every `fs_make <code> check`). Do not edit it by hand: add the fix to the lexicon or gate and a line to "
           "`eg_corrections.ERRORS`.", "",
           "## How a line is checked", "",
           "1. **Script check** (`fs_make <code> check`): every word must have a verified Egyptian vocalization; "
           "ambiguous words must carry tashkeel; every taa-marbuta + next-word pair must be decided (construct -it or "
           "plain -a); every word is compared with native Egyptian speech.",
           "2. **Every take is heard**: vowels and consonants word by word (phoneme model), the definite article, "
           "construct -it, MSA ق, heavy letters (vowel F2), the whole words (Whisper large-v3-turbo).",
           "3. **The shipped audio is heard again** after trimming, plus the pause audit (no gap inside a sentence, "
           "a real pause after a question or a full sentence).",
           "4. A line that fails is re-voiced with another input form; a line that never passes is reworded. "
           "Nothing renders while any line fails.", "",
           "## Mistakes found and fixed", "", "| Date | What was heard | Fix | Enforced in |", "|---|---|---|---|"]
    for d, what, fix, where in C.ERRORS:
        out.append(f"| {d} | {what} | {fix} | `{where}` |")
    out += ["", f"## moaz's own corrections ({len(by('moaz'))} words, never overridden)", "",
            "| Word | Say it | Note |", "|---|---|---|"]
    out += [f"| {k} | {v[0]} | {v[1]} |" for k, v in by("moaz")]
    out += ["", f"## Corrected against native Egyptian speech ({len(by('egref'))} words)", "",
            "Source: speech-conditioned tashkeel of ~81k native Egyptian utterances "
            "(Hugging Face `Rabe3/egyptian-arabic-tts-diacritized`).", "", "| Word | Say it | Natives say |", "|---|---|---|"]
    out += [f"| {k} | {v[0]} | " + ", ".join(f"{f} ×{n}" for f, n in R.examples(k, 2)) + " |" for k, v in by("egref")]
    out += ["", "## Spoken-only spellings (what the voice is fed; captions never change)", "",
            "| Word | Fed as (tried in order) | First take |", "|---|---|---|"]
    for k, alts in sorted(L.ALTS.items()):
        out.append(f"| {k} | {' / '.join(alts)} | {getattr(L, 'FIRST_MODE', {}).get(k, 'tashkeel')} |")
    out += ["", "## Words that must always carry tashkeel (two meanings)", "", "، ".join(sorted(L.AMBIG)), "",
            f"## Construct state (iḍāfa): {len(EC.CONSTRUCT)} pairs said with -it, {len(EC.PLAIN)} pairs kept -a", "",
            "Said with -it: " + "، ".join(f"{h} {n}" for h, n in sorted(EC.CONSTRUCT)), "",
            "## Heavy letters", "",
            f"Words with ص ض ط ظ, and water مَيَّة, must be heard heavy: the fatha next to the heavy letter must be "
            f"backed (its F2 at most {EM.HEAVY_MAX:.2f} × the voice's plain /a/; {EM.HEAVY_MAX_HARD:.2f} for moaz's "
            "words and water). Measured on every take and on the shipped audio.", "",
            "## Copied from native speakers (the same check run on real Egyptian recordings)", "",
            "When the check rejects a word, real native speakers saying the same word are run through the exact same "
            f"check (`eg_native`). If at least {int(NV.NATIVE_RATE * 100)}% of them (at least {NV.NATIVE_MIN} clips) "
            "get the same flag at the same place, that is how Egyptians say the word, so the flag is waived for that "
            "word. Never waived: moaz's words, minimal pairs, the article, construct -it, taa marbuta, MSA ق, gender "
            "endings.", "", "| Word | Target | Natives heard | Same as natives (waived) |", "|---|---|---|---|"]
    for w, e in sorted(nat.items()):
        ok = NV.waivers().get(w, ("", set()))[1]
        out.append(f"| {w} | {e['target']} | {e['n']} | " + (", ".join(f"{why} @{p}" for p, why in sorted(ok)) or
                                                              "none: natives pass, so the voice must too") + " |")
    out += ["",
            f"## Reviewed differences from the native corpus ({len(R.REVIEWED)} words kept on purpose)", "",
            "| Word | Why ours stays |", "|---|---|"]
    out += [f"| {k} | {why} |" for k, why in sorted(R.REVIEWED.items())]
    return "\n".join(out) + "\n"


def write():
    s = build()
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if s != old:
        open(OUT, "w", encoding="utf-8").write(s)
        return True
    return False


if __name__ == "__main__":
    print("updated" if write() else "unchanged", OUT)
