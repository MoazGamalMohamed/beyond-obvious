# -*- coding: utf-8 -*-
"""FS-B119 — ليه التثاؤب بيتعدّي من واحد للتاني؟ 😮 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B119", kind="ليه", title="ليه التثاؤب بيتعدّي من واحد للتاني؟ 😮", hook="ليه التثاؤب بيتعدّي من واحد للتاني؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أول ما حد يتثاءب قدّامي… أتثاءب على طول! ليه؟"),
    ("P", "مخّك عنده خلايا بتقلّد اللي بتشوفيه قدّامك."),
    ("P", "فلما تشوفي حد بيتثاءب… مخّك بيعمل زيّه."),
    ("E", "يعني أنا بقلّد من غير ما أحسّ؟"),
    ("P", "بالظبط… وده أكتر مع الناس اللي بتحبّيهم."),
    ("E", "يبقى التثاؤب… مُعدي زيّ الضحك!"),
))
HEADER = "ليه التثاؤب بيتعدّي من واحد للتاني؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه التثاؤب بيتعدّي من واحد للتاني؟ 😮\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه التثاؤب بيتعدّي من واحد للتاني؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("أول ما حد", "أول"), props=[P("1f62e", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f9a0", w="خلايا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f62e", w=0, x=540, y=720, size=250, anim="bob")], labels=[("مخّك بيعمل زيّه", "مخّك", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("غير ما أحسّ", "يعني"), props=[P("1f62e", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f465", w="الناس", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مُعدي زيّ الضحك", "يبقى"), confetti="يبقى", props=[P("1f602", w="الضحك", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
