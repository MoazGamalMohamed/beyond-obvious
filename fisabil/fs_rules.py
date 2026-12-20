# -*- coding: utf-8 -*-
"""Fi Sabil (FS) binding rule loader — every Arabic production path imports this.

The human rule book is FS_RULES.md (beside this file); the machine-readable copy is fs_rules.json.
Call fs_rules.assert_binding() at the START of every voicer / gate / render / publish entry point so a
run refuses to proceed if the rule book is missing, prints where it is, and makes the hard invariants
(voices, trained models, banned words, per-line language, published-video policy) available in code.

  import fs_rules
  fs_rules.assert_binding()                 # loud banner; raises if FS_RULES.md is absent
  for bad in fs_rules.banned_in(line):      # reuse the one canonical banned list
      raise SystemExit(f"banned word {bad!r} — see FS_RULES.md §3")
  probs = fs_rules.check_script("FS-A02", [t for _, t, _ in ep["lines"]])

It does not re-implement the pronunciation gate (that is eg_lexicon / eg_vowels / fs_gate_*). It is the single
source of truth for the rules those gates don't carry, and the proof that the rule book is present and loaded.
"""
import os, json, re

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.join(HERE, "FS_RULES.md")
MANIFEST = os.path.join(HERE, "fs_rules.json")

# ----- hard invariants (kept in step with fs_rules.json; the JSON is the portable copy) -----
VOICES = {"P": "Mohammed", "E": "Mariam"}          # Proton (male) / Electron (female); no third voice
TRAINED_MODELS = {"P": "merged860", "E": "mergedM3"}  # Mohammed r1..r5 ; Mariam round-3 (never r5)
# which lane speaks which language, keyed by the letter after "FS-"
LANGUAGE_BY_PREFIX = {
    "A": "egyptian", "B": "egyptian", "P": "egyptian", "T": "egyptian",
    "U": "egyptian", "F": "egyptian",
    "H": "msa", "Q": "msa",          # line 6: how-it's-built / puzzle (standard Arabic)
    "L": "silent",                   # lab line: music + on-screen text, no narration
    "V": "silent",                   # line 7 «شوف بعينك»: 3D what-if, music + on-screen text
}
PUBLISHED_POLICY = ("Already-live videos stay as they are; the rules apply to everything not yet "
                    "published (moaz, 2026-12-19).")
# fallback banned list (the live source is eg_lexicon.BANNED; this is used only if that import fails)
_BANNED_FALLBACK = {
    "لهوي": "moaz, Dec 8: never «يا لهوي»; say «يا خبر!» / «يا نهار أبيض!»",
    "كاوتش": "moaz, Dec 12: say «كوتش»", "الكاوتش": "moaz, Dec 12: say «كوتش»",
    "شردقت": "moaz, Dec 12: choking is «شرقت», no د",
}


def banned_words():
    """The canonical banned map {word: reason}. Prefers eg_lexicon.BANNED so there is one list."""
    try:
        import eg_lexicon
        if getattr(eg_lexicon, "BANNED", None):
            return dict(eg_lexicon.BANNED)
    except Exception:
        pass
    return dict(_BANNED_FALLBACK)


_AR = re.compile(r"[\u0600-\u06ff]+")


def _bare(tok):
    return "".join(ch for ch in tok if "\u0621" <= ch <= "\u064a")  # strip tashkeel/punct


def banned_in(text):
    """Banned words present in a line (bare-letter match, so tashkeel doesn't hide them)."""
    bad = banned_words()
    bare = {_bare(k): v for k, v in bad.items()}
    hits = []
    for tok in _AR.findall(text or ""):
        b = _bare(tok)
        if b in bare:
            hits.append((tok, bare[b]))
    # water written as «في المية» (percent reading) — moaz's recurring one
    if re.search(r"في\s*ال?مي[ّ]?ة", text or ""):
        hits.append(("في المية", "moaz: never «في المية» for water — reword (e.g. «جوه المية»)"))
    return hits


def language_of(code):
    """'egyptian' | 'msa' | 'silent' for an FS-XNN code; 'egyptian' if unknown (the default lane)."""
    try:
        letter = code.split("-")[1][:1].upper()
    except Exception:
        return "egyptian"
    return LANGUAGE_BY_PREFIX.get(letter, "egyptian")


def check_script(code, texts):
    """Cheap, reliable, language-agnostic checks every lane can run before voicing.
    Returns a list of problem strings (empty = clean for these checks). The full pronunciation gate
    (eg_* / fs_gate_*) still runs on top of this for the Egyptian lanes."""
    probs = []
    for i, t in enumerate(texts or []):
        for tok, why in banned_in(t):
            probs.append(f"line {i}: banned «{tok}» — {why} (FS_RULES.md §3)")
    return probs


def manifest():
    """The portable invariants, from fs_rules.json if present, else from this module."""
    if os.path.exists(MANIFEST):
        try:
            return json.load(open(MANIFEST, encoding="utf-8"))
        except Exception:
            pass
    return {"voices": VOICES, "trained_models": TRAINED_MODELS,
            "language_by_prefix": LANGUAGE_BY_PREFIX, "published_policy": PUBLISHED_POLICY}


def assert_binding(strict=True):
    """Prove the rule book is present and loaded. Prints a one-line banner naming it.
    strict=True raises SystemExit if FS_RULES.md is missing (a run must not proceed without the rules)."""
    if not os.path.exists(DOC):
        msg = (f"FS_RULES.md not found at {DOC} — the Fi Sabil rule book is binding on every FS path. "
               f"Merge fisabil/FS_RULES.md (+ fs_rules.py, fs_rules.json) into this branch before running.")
        if strict:
            raise SystemExit(msg)
        print("  [FS RULES] WARNING:", msg)
        return False
    print(f"  [FS RULES] bound to {os.path.relpath(DOC)} — voices {VOICES['P']}/{VOICES['E']}, "
          f"trained models only, published-live stays, see §0-§9", flush=True)
    return True


if __name__ == "__main__":
    import sys
    ok = assert_binding(strict=False)
    print(json.dumps(manifest(), ensure_ascii=False, indent=2))
    # optional: `python -I fs_rules.py path/to/script.txt` lints lines for banned words
    if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
        lines = [l.rstrip("\n") for l in open(sys.argv[1], encoding="utf-8")]
        probs = check_script("FS-A00", lines)
        print("\n".join(probs) if probs else "no banned words found")
    raise SystemExit(0 if ok else 1)
