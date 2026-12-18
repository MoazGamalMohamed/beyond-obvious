"""speakable(text): turn a narration line into what a person would actually SAY, before any TTS.

Shared by every English voice engine in the studio (Dec 7, moaz: "why do LOL and other short words get
spelled letter by letter?"):
  - Kokoro  : core.tts() in whatiflab/pipeline/core.py (Beyond Obvious, older What If Lab, long-form clips)
  - Chatterbox: vox_gen.py (What If Lab narration)
The script text stays as written (captions, covers, titles); only the string sent to the voice changes.
QA that compares Whisper with the script (vox_gen WER, bo_qa) should compare with speakable(text) too.

Rules (extend the tables; never patch single episodes):
  1. Chat slang: said as a word (LOL -> "lol") or expanded (OMG -> "oh my gosh", BTW -> "by the way").
  2. Acronyms people say as words (NASA, NATO, UNESCO, CERN, SCUBA, FIFA, COVID ...) are written in
     title case, so no engine spells them out.
  3. Real initialisms stay spelled (USA, UK, TV, DNA, CEO, BC ...). The few that Kokoro would read as a word
     (IQ -> "ick", SOS -> "sahs", US -> "us", LED -> "led", CO2 -> "co two") get their letters spaced out
     for Kokoro only (Chatterbox already spells capitals: it said "the U.S." for "the US").
  4. Words in capitals for emphasis (BIG, NEVER, WOW) are lowercased, so they are said, not spelled.
  5. Units after a number are said in full (5 km -> 5 kilometers, 35,000 V -> 35,000 volts, 90 mph ->
     90 miles per hour, 40 °C -> 40 degrees Celsius); vs -> versus, e.g. -> for example, OK -> okay, & -> and.
  6. Interjections and sounds are said as the reaction a person would voice, never letter by letter
     (Dec 7, moaz: "Mmph" was read out as letters). Vowel-less sounds get a pronounceable spelling
     (Mmph -> mumph, Hmph -> humph, Hmmm -> hmm, Mm-hmm -> uh-huh, Shh -> shush, Brr -> burr, Pfft -> puh,
     Zzz -> snore, Tsk -> tut), stretched words are said once (Sooo -> so, Noooo -> no, Ahhh -> ahh),
     laughs are split (Hahaha -> ha ha ha), and stage directions such as *gasp*, (sighs) or [laughs] are
     voiced (hah!, haah., ha ha!) instead of read as words. Real interjections that the engines already say
     well (ugh, ooh, whoa, phew, oops, yikes, huh, uh-oh, psst) are left alone.
  7. Roman numerals after a name: World War II -> World War Two, Apollo XI -> Apollo Eleven,
     Henry VIII -> Henry the Eighth (rulers in REGNAL get the ordinal).
Idiom Zoo lyrics are NOT passed through this (they are sung, and IZ-065 sings O.K. on purpose).
Self-test: python3 speakable.py
"""
import re

SLANG_WORD = {"LOL": "lol", "LMAO": "lmao", "YOLO": "yolo", "FOMO": "fomo"}
SLANG_EXPAND = {
    "OMG": "oh my gosh", "BTW": "by the way", "IDK": "I don't know", "TBH": "to be honest",
    "IMO": "in my opinion", "IMHO": "in my humble opinion", "BRB": "be right back",
    "ASAP": "as soon as possible", "TBD": "to be decided", "FAQ": "frequently asked questions",
    "AKA": "also known as", "OK": "okay", "VS": "versus", "DIY": "do it yourself",
}
SAID_AS_WORD = {
    "NASA": "Nasa", "NATO": "Nato", "UNESCO": "Unesco", "UNICEF": "Unicef", "CERN": "Cern",
    "SCUBA": "scuba", "LASER": "laser", "RADAR": "radar", "SONAR": "sonar", "FIFA": "Fifa",
    "COVID": "Covid", "OPEC": "Opec", "NOAA": "Noah", "GIF": "gif", "ZIP": "zip", "PIN": "pin",
    "AWOL": "Awol", "NIMBY": "nimby", "WASP": "wasp", "SWAT": "swat", "TASER": "taser", "EPCOT": "Epcot",
}
SPELL_SPACED = {"IQ": "I Q", "SOS": "S O S", "US": "U S", "LED": "L E D", "LEDs": "L E Ds", "CO2": "C O two",
                "UFO": "U F O", "UFOs": "U F Os", "ID": "I D"}
INITIALISMS = {  # spelled out by people AND by the engines already: keep as written
    "USA", "UK", "EU", "UN", "TV", "DNA", "RNA", "CEO", "FBI", "CIA", "BC", "AD", "BCE", "CE", "AI", "PC",
    "GPS", "ATM", "NBA", "NFL", "BBC", "CNN", "HQ", "VIP", "DJ", "MRI", "ICU", "ER", "PDF", "URL", "CPU",
    "GPU", "DVD", "CD", "MP", "PE", "PS", "ISS", "UV", "HIV", "ADHD", "NYC", "LA", "DC", "UAE", "USSR",
    "WHO", "WWI", "WWII", "IVF", "EV", "VR", "AR", "SUV", "BMX", "ESA", "CDC", "NHS", "UCLA", "MIT",
    "ATP", "MPH", "FYI", "RIP", "TNT", "PH",
}
# WHO is ambiguous (the organisation vs the word): emphasis "WHO" is rarer in our scripts than the WHO.
UNITS = [  # (regex after a number, singular, plural)
    (r"km/h|kph", "kilometer per hour", "kilometers per hour"),
    (r"mph", "mile per hour", "miles per hour"),
    (r"km", "kilometer", "kilometers"), (r"cm", "centimeter", "centimeters"), (r"mm", "millimeter", "millimeters"),
    (r"kg", "kilogram", "kilograms"), (r"mg", "milligram", "milligrams"), (r"lbs?", "pound", "pounds"),
    (r"ft", "foot", "feet"), (r"mi", "mile", "miles"), (r"m", "meter", "meters"), (r"g", "gram", "grams"),
    (r"°C|ºC", "degree Celsius", "degrees Celsius"), (r"°F|ºF", "degree Fahrenheit", "degrees Fahrenheit"),
    (r"kV", "kilovolt", "kilovolts"), (r"V", "volt", "volts"), (r"kW", "kilowatt", "kilowatts"),
    (r"MW", "megawatt", "megawatts"), (r"W", "watt", "watts"), (r"GHz", "gigahertz", "gigahertz"),
    (r"kHz", "kilohertz", "kilohertz"), (r"Hz", "hertz", "hertz"), (r"ms", "millisecond", "milliseconds"),
    (r"%", "percent", "percent"),
]
# 6. Interjections. Each pattern matches a whole word (case ignored); kokoro-only spellings fix what espeak
#    mis-reads (it says "Ow" like "owe" and spells "Mmm"); Chatterbox keeps the plain spelling there.
INTERJECTIONS = [   # (pattern, spoken, kokoro-only spoken or None)
    (r"m+m+-?h+m+|m+h+m+|uh+-?hu+h+", "uh-huh", None),       # Mm-hmm, Mhm, Mm-hm (yes)
    (r"h+m+p+h+|h+m+f+|hu+m+p+h+", "humph", None),             # Hmph (annoyed)
    (r"m{2,}p+h+|m{2,}f+|m{2,}p+f+", "mumph", None),           # Mmph (muffled); not "mph"
    (r"h+m+", "hmm", None),                                    # Hm, Hmm, Hmmmm (thinking)
    (r"m{2,}", "mmm", "hmm"),                                  # Mmm (hum)
    (r"p+f+t*|p+f+f+t*|p+t+h+", "puh", None),                  # Pfft, Pff (dismissive)
    (r"s+h{1,}", "shush", None),                               # Sh, Shh, Shhh
    (r"b+r{2,}", "burr", None),                                # Brr (cold)
    (r"g+r{2,}", "gurr", None),                                # Grr (growl)
    (r"z{3,}", "snore", None),                                 # Zzz
    (r"t+s+k+", "tut", None),                                  # Tsk
    (r"m+w+a+h*", "smooch", None),                             # Mwah (kiss)
    (r"e+w{1,}", "eeew", None),                                # Ew, Eww (gross)
    (r"o+w{1,}", "ow", "ouw"),                                 # Ow, Oww (pain)
    (r"o{2,}h*", "ooh", None),                                 # Ooo, Ooooh
    (r"a{2,}h*", "aah", None),                                 # Aaah (Ahhh -> ahh below)
]
_INTERJ_RES = [(re.compile(r"(?<![A-Za-z'\-])(?:" + rx + r")(?![A-Za-z'\-])", re.I), sp, ko)
               for rx, sp, ko in INTERJECTIONS]
_LAUGH = re.compile(r"(?<![A-Za-z])((?:ha){2,}h?|(?:he){2,}h?|(?:hi){2,}|tee-?hee)(?![A-Za-z])", re.I)
STAGE = {  # *gasp* / (sighs) / [laughs]: voiced, not read as a word; "" = silent
    "gasp": "hah!", "sigh": "haah.", "laugh": "ha ha!", "giggle": "hee hee!", "chuckle": "heh heh.",
    "groan": "ugh.", "gulp": "gulp.", "cough": "ahem.", "ahem": "ahem.", "shiver": "burr!",
    "snore": "snore.", "yawn": "ahh.", "scream": "aah!", "cry": "waah!", "sob": "waah!", "kiss": "smooch!",
    "sniff": "", "whistle": "", "clap": "", "pause": "", "beat": "",
}
_STAGE_RE = re.compile(r"[(\[]\s*(" + "|".join(STAGE) + r")(?:s|es)?\s*[)\]]|(?:^|(?<=[.!?,]\s)|(?<=[.!?,]))\*(" + "|".join(STAGE) + r")(?:s|es)?\*", re.I)
# *gasp* is voiced only in lower case and where a stage direction stands (line start or after . ! ? ,):
# "Try not to *yawn*" and the hook highlight *YAWN* are emphasis, not stage directions.
_STRETCH_WORDS = {"so", "no", "yes", "wow", "whoa", "oh", "ah", "ahh", "aah", "ooh", "oops", "ugh", "hey", "hi",
                  "what", "please", "cool", "nice", "wait", "help", "stop", "go", "boo", "yay", "yum", "huh",
                  "uh", "um", "phew", "whew", "woo", "woohoo", "yeah", "nope", "yep", "okay", "really", "now",
                  "too", "very", "bad", "good", "mine", "gross", "cute", "wee", "eek", "whee", "yikes", "me",
                  "hello", "bye", "nooo", "weird", "big", "long", "slow", "fast", "cold", "hot", "loud", "far"}
_ROMAN = re.compile(r"^[IVXLCDM]+$")


def _keep_case(src, rep):
    return rep[:1].upper() + rep[1:] if src[:1].isupper() else rep


def _stretch(m):
    w = m.group(0)
    if _ROMAN.match(w):            # World War III, Henry VIII
        return w
    two = re.sub(r"([A-Za-z])\1{2,}", r"\1\1", w)
    one = re.sub(r"([A-Za-z])\1{2,}", r"\1", w)
    for c in (two, one):
        if c.lower() in _STRETCH_WORDS:
            return c
    return two


def interjections(s, engine="kokoro"):
    s = _STAGE_RE.sub(lambda m: STAGE[(m.group(1) or m.group(2)).lower()]
                      if (m.group(1) or m.group(2).islower()) else m.group(0), s)
    s = _LAUGH.sub(lambda m: _keep_case(m.group(1), " ".join(
        [("ha" if m.group(1).lower().startswith("ha") else "heh" if m.group(1).lower().startswith("he") else "hee")]
        * max(2, min(4, len(re.findall(r"ha|he|hi|tee|hee", m.group(1), re.I)))))), s)
    for rx, sp, ko in _INTERJ_RES:
        rep = ko if (ko and engine == "kokoro") else sp
        s = rx.sub(lambda m, r=rep: _keep_case(m.group(0), r), s)
    return re.sub(r"\b[A-Za-z]*([A-Za-z])\1{2,}[A-Za-z]*\b", _stretch, s)


# 7. Roman numerals after a name are said the way people say them: World War II -> World War Two,
#    Apollo XI -> Apollo Eleven, Henry VIII -> Henry the Eighth (espeak says "Roman three" otherwise).
REGNAL = {"Henry", "Louis", "Elizabeth", "George", "Charles", "Edward", "Richard", "William", "James", "Mary",
          "Philip", "Peter", "Catherine", "Frederick", "Ramesses", "Ramses", "Napoleon", "Pius", "Benedict", "Leo",
          "Gregory", "John", "Paul", "Alexander", "Nicholas", "Ivan", "Constantine", "Ptolemy", "Amenhotep",
          "Thutmose", "Olav", "Harald", "Haakon", "Gustav", "Carl", "Felipe", "Juan", "Willem", "Victor", "Umberto",
          "Wilhelm", "Otto", "Rudolf", "Sobhuza", "Selim", "Mehmed", "Suleiman", "Cleopatra", "Darius", "Xerxes"}
_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen " \
        "seventeen eighteen nineteen".split()
_ONES_TH = "zeroth first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth " \
           "fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth".split()
_ROMAN_RE = re.compile(r"\b([A-Z][a-z]+)\s+(X{0,3}(?:IX|IV|V?I{0,3}))(?![A-Za-z'])")


def _roman(r):
    v, last = 0, 0
    for ch in reversed(r):
        d = {"I": 1, "V": 5, "X": 10}[ch]
        v, last = (v - d, last) if d < last else (v + d, d)
    return v


def _num_word(n, ordinal=False):
    if n < 20:
        return (_ONES_TH if ordinal else _ONES)[n]
    tens, one = divmod(n, 10)
    t = ["", "", "twenty", "thirty"][tens]
    if one == 0:
        return (t[:-1] + "ieth") if ordinal else t
    return t + "-" + (_ONES_TH if ordinal else _ONES)[one]


def _roman_sub(m):
    name, r = m.group(1), m.group(2)
    if not r or (r == "I" and name != "War") or (r in ("V", "X") and name not in REGNAL):
        return m.group(0)
    n = _roman(r)
    if name in REGNAL:
        return f"{name} the {_num_word(n, True).capitalize()}"
    return f"{name} {_num_word(n).capitalize()}"


_NUM = r"(?P<n>\d[\d,]*(?:\.\d+)?)"
_UNIT_RES = [(re.compile(_NUM + r"\s?(?:" + rx + r")(?![A-Za-z0-9])"), s, p) for rx, s, p in UNITS]
_DOTTED = [(re.compile(r"\be\.g\.", re.I), "for example"), (re.compile(r"\bi\.e\.", re.I), "that is"),
           (re.compile(r"\betc\.", re.I), "et cetera"), (re.compile(r"\bvs\.?(?=\s)", re.I), "versus"),
           (re.compile(r"\bapprox\.", re.I), "about"), (re.compile(r"\bDr\.(?=\s+[A-Z])"), "Doctor"),
           (re.compile(r"\bMt\.(?=\s+[A-Z])"), "Mount")]
_TOKEN = re.compile(r"\b([A-Z][A-Za-z0-9]*[A-Z0-9][A-Za-z]?)\b")


def _unit(m, single, plural):
    n = m.group("n")
    return f"{n} {single if n in ('1', '1.0') else plural}"


def _caps(m, engine="kokoro"):
    tok = m.group(1)
    if tok in SLANG_WORD:
        return SLANG_WORD[tok]
    if tok in SLANG_EXPAND:
        return SLANG_EXPAND[tok]
    if tok in SAID_AS_WORD:
        return SAID_AS_WORD[tok]
    if tok in SPELL_SPACED:   # Kokoro reads these as words; Chatterbox already spells capitals
        return SPELL_SPACED[tok] if engine == "kokoro" else tok
    if re.fullmatch(r"X{0,3}(?:IX|IV|V?I{0,3})", tok):   # a bare Roman numeral: never lowercase it
        return tok
    core = tok[:-1] if tok.endswith("s") and tok[:-1].isupper() else tok
    if core in INITIALISMS or not tok.isupper() and not core.isupper():
        return tok
    if tok.isupper() and len(tok) >= 2 and re.search(r"[AEIOUY]", tok) and not re.search(r"\d", tok):
        return tok.lower()            # emphasis caps: BIG -> big, NEVER -> never
    return tok                        # no vowels (NFL-like) or digits: an initialism, engines spell it


def speakable(text, engine="kokoro"):
    """engine: "kokoro" (core.tts) or "chatterbox" (vox_gen.py)."""
    s = interjections(text, engine)
    s = _ROMAN_RE.sub(_roman_sub, s)
    for rx, rep in _DOTTED:
        s = rx.sub(rep, s)
    for rx, single, plural in _UNIT_RES:
        s = rx.sub(lambda m, a=single, b=plural: _unit(m, a, b), s)
    s = re.sub(r"(?<=\d)\s?(AM|PM)\b", lambda m: " " + m.group(1)[0].lower() + ".m", s)   # 9 PM -> 9 p.m.
    s = re.sub(r"(?<=\d)\+(?=\s|$|[.,!?])", "-plus", s)         # 20+ -> 20-plus
    s = re.sub(r"(?<=\d)\s?[x×](?=\s|$|[.,!?])", " times", s)   # 35x -> 35 times
    s = re.sub(r"~\s?(?=\d)", "about ", s)
    s = s.replace(" & ", " and ").replace("—", ", ").replace("…", "...")
    s = _TOKEN.sub(lambda m: _caps(m, engine), s)
    return re.sub(r"\s{2,}", " ", s).strip()


if __name__ == "__main__":
    cases = {
        "LOL, that was close!": "lol, that was close!",
        "OMG. Space is BIG!": "oh my gosh. Space is big!",
        "Today it's on UNESCO's list.": "Today it's on Unesco's list.",
        "At CERN, they smash lead atoms.": "At Cern, they smash lead atoms.",
        "NASA says the ISS is fine.": "Nasa says the ISS is fine.",
        "The USA has the bald eagle.": "The USA has the bald eagle.",
        "In 1867, the US bought Alaska.": "In 1867, the U S bought Alaska.",
        "A modern LED bulb?": "A modern L E D bulb?",
        "Your IQ and an SOS.": "Your I Q and an S O S.",
        "It's 5 km wide and 1 km deep.": "It's 5 kilometers wide and 1 kilometer deep.",
        "You can carry 35,000 V.": "You can carry 35,000 volts.",
        "It hit 90 mph at 40 °C.": "It hit 90 miles per hour at 40 degrees Celsius.",
        "Cats vs dogs, e.g. Rex.": "Cats versus dogs, for example Rex.",
        "OK, around 2,560 BC.": "okay, around 2,560 BC.",
        "Over 99% of data.": "Over 99 percent of data.",
        "It strikes 20+ times a year.": "It strikes 20-plus times a year.",
        "The DNA of a CEO.": "The DNA of a CEO.",
        "Step down by nine a.m. He didn't.": "Step down by nine a.m. He didn't.",
        "I NEVER said that.": "I never said that.",
        "Is IT real? I AM sure.": "Is it real? I am sure.",
        "Doors open at 9 PM.": "Doors open at 9 p.m.",
        "From 9 AM to noon.": "From 9 a.m to noon.",
        "Noodle and Pip": "Noodle and Pip",
        "Mmph! Mmph!": "Mumph! Mumph!",
        "MMPH.": "Mumph.",
        "Hmph. Fine.": "Humph. Fine.",
        "Hmmmm... maybe?": "Hmm... maybe?",
        "Mm-hmm, exactly.": "Uh-huh, exactly.",
        "Mmm, cookies.": "Hmm, cookies.",
        "Pfft, easy.": "Puh, easy.",
        "Shh! Listen.": "Shush! Listen.",
        "Brrr, it's cold.": "Burr, it's cold.",
        "Zzz...": "Snore...",
        "Ow! My toe!": "Ouw! My toe!",
        "Eww, gross.": "Eeew, gross.",
        "Hahaha, no way.": "Ha ha ha, no way.",
        "Sooo cold. Noooo!": "So cold. No!",
        "Ahhh, that's better.": "Ahh, that's better.",
        "WAIT. Whoaaa.": "wait. Whoa.",
        "*gasp* It moved!": "hah! It moved!",
        "(sighs) Fine.": "haah. Fine.",
        "[laughs] Okay.": "ha ha! Okay.",
        "Try not to *yawn*. *yawns* Okay. *YAWN*": "Try not to *yawn*. ahh. Okay. *yawn*",
        "Spoon? Spoon. Spoooon.": "Spoon? Spoon. Spoon.",
        "World War III began.": "World War Three began.",
        "Henry VIII had six wives; Ramesses II ruled long.": "Henry the Eighth had six wives; Ramesses the Second ruled long.",
        "Apollo XI landed after World War I and II.": "Apollo Eleven landed after World War One and II.",
        "Sir Nils Olav III. Am I late? Pepper X is hot.": "Sir Nils Olav the Third. Am I late? Pepper X is hot.",
        "Louis XIV and Apollo XXIV.": "Louis the Fourteenth and Apollo Twenty-four.",
        "Ugh. Oops. Phew. Yikes. Huh? Uh-oh. Psst.": "Ugh. Oops. Phew. Yikes. Huh? Uh-oh. Psst.",
        "Show me how. Shower. Owl. Hmmmm.": "Show me how. Shower. Owl. Hmm.",
        "Three coffee cups, a 1000-year tree.": "Three coffee cups, a 1000-year tree.",
    }
    bad = 0
    for src, want in cases.items():
        got = speakable(src)
        ok = got == want
        bad += not ok
        print(("ok  " if ok else "FAIL"), repr(src), "->", repr(got), "" if ok else f"(want {want!r})")
    for src, want in {"In 1867, the US bought Alaska.": "In 1867, the US bought Alaska.",
                      "LOL, the LED is BIG.": "lol, the LED is big.",
                      "Ow! Mmm, warm.": "Ow! Mmm, warm."}.items():
        got = speakable(src, "chatterbox"); ok = got == want; bad += not ok
        print(("ok  " if ok else "FAIL"), "[chatterbox]", repr(src), "->", repr(got))
    print("ALL PASS" if not bad else f"{bad} FAILED")
