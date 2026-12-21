"""python script_lint.py EPISODE.json -> refuses a script that repeats an error moaz already caught.
Every rule here comes from one of his notes (see RULES.md). Exit 1 if any line breaks a rule."""
import json
import re
import sys

MARK = "[\u064b-\u0652\u0670]"
FATHATAN = re.compile(r"\S*(\u064b|\u0651\u064b|\u064b\u0651)\S*")   # written tanween: «جَافًّا», «طُنًّا»
PAUSE = re.compile(r"(\.\.\.|…|[.,،!؟?:])")
NUMBER_WORDS = ("وَاحِد", "اِثْنَ", "ثَلَاث", "أَرْبَع", "خَمْس", "سِتّ", "سَبْع", "ثَمَانِي", "تِسْع", "عَشَر", "عِشْر")
COLLOQUIAL = ("يعني", "فيديو", "تشفط", "دلوقتي", "كده", "عشان", "بتاع", "إزاي", "ليه")
PROVEN = ("بروكلين", "النيتروجين")   # names whose bare spelling both listeners heard right (Dec 19)
PREPS = ("مِنْ", "مِنَ", "فِي", "عَلَى", "إِلَى", "عَنْ")


def bare(w):
    return re.sub(MARK, "", w)


def lint(text):
    bad = []
    words = text.split()
    for i, w in enumerate(words):
        b = bare(w).strip(".,،!؟?:…")
        # 1 tanween the voice cannot say: it drops it mid-sentence and garbles «ـًّا» (moaz Dec 19: جافًّا, طنًّا)
        if re.search("\u0651\u064b|\u064b\u0651|\u0651\u0627\u064b", w):
            bad.append(f"«{w}»: shadda + tanween. The voice garbles it («طُنًّا» came out «طُنَنَّا»); rephrase.")
        elif re.search("\u064b", w) and not PAUSE.search(w):
            bad.append(f"«{w}»: tanween with no pause after it. The voice drops it mid-sentence; rephrase.")
        # 2 every non-function word fully vowelled, foreign names included (moaz Dec 19: نيويورك read badly)
        if len(b) > 2 and not re.search(MARK, w) and b not in PROVEN:
            bad.append(f"«{w}»: no vowel marks; write the full reading (names too: «نِيُويُورْكْ»).")
        # 3 no pause inside one number phrase (moaz Dec 19: «ثمانية... ونصف»)
        if PAUSE.search(w) and i + 1 < len(words) and words[i + 1].startswith("وَ") and \
                any(n in w for n in NUMBER_WORDS) and bare(words[i + 1])[1:] in ("نصف", "ربع", "ثلث"):
            bad.append(f"«{w} {words[i + 1]}»: a pause inside one number; say it in one breath.")
        # 4 standard words only (moaz Dec 19)
        if b in COLLOQUIAL:
            bad.append(f"«{w}»: not standard Arabic.")
        # 5 after a preposition the noun is genitive: it must carry kasra (moaz Dec 19 07:16, 11:01)
        compound = i + 2 < len(words) and bare(words[i + 2]).startswith(("عشر", "عشرة"))   # 11-19: fixed fatha
        if w in PREPS and i + 1 < len(words) and not compound:
            nx = words[i + 1].rstrip(".,،!؟?:…")
            last = re.findall(MARK, nx)
            bn = bare(nx)
            exempt = bn in ("ذلك", "تلك", "هذا", "هذه", "هؤلاء", "الذي", "التي", "الذين", "أين", "حيث", "متى", "كيف", "ما", "من") or bn.endswith(("ين", "ون")) or (len(bn) == 4 and bn[0] == "أ")   # plural -īna; diptote af'al
            if not exempt and last and last[-1] in ("\u064e", "\u064f", "\u064b", "\u064c") and not bare(nx).endswith(("ي", "ى", "ا")):
                bad.append(f"«{w} {nx}»: a noun after a preposition takes kasra.")
    return bad


PRONOUN_HA = set("نفسه مثله وحده مكانه قبله أمامه اهتزازه بعده خلفه سبقته فوقه قبعته تحته خطوته كله غيره".split())


def ta_as_ha(show, tts):
    w = show.strip("،,.:؟?!…")
    t = re.sub("[،,.:؟?!…\u0652\u0651]", "", tts)
    return (w.endswith("ه") and t.endswith("\u064eه") and w not in PRONOUN_HA
            and not re.search("(ون|وا|ي)ه$", w) and not w.startswith(("ي", "ت", "ن")) or w == "المرساه")


def main():
    E = json.load(open(sys.argv[1], encoding="utf-8"))
    n = 0
    for i, ln in enumerate(E["lines"]):
        for msg in lint(ln["tts"]):
            print(f"line {i:02d}: {msg}")
            n += 1
        # 6 on-screen spelling: a pausal ta marbuta («ـَهْ» in the voice line) is written ة on screen (Dec 21 audit)
        for sw, tw in zip(ln.get("show", "").split(), ln["tts"].split()):
            if ta_as_ha(sw, tw):
                print(f"line {i:02d}: «{sw}» on screen: pausal ta marbuta must be written ة, not ه.")
                n += 1
    print("LINT", "CLEAN" if n == 0 else f"{n} problem(s)")
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main()
