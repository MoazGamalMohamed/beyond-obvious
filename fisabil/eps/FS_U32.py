# -*- coding: utf-8 -*-
"""FS-U32 — الفراشة بتدوق بـرجلها! 🦋 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-U32", kind="معلومة", title="الفراشة بتدوق بـرجلها! 🦋", hook="الفراشة بتدوق بـرجلها",
          music=_m, credit=_c, lines=lines(
    ("P", "الفراشة بتدوق الأكل برجلها… أول ما تقف عليه."),
    ("E", "يعني هي بتتذوّق وهي ماشية؟!"),
))
HEADER = "الفراشة بتدوق بـرجلها"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الفراشة بتدوق بـرجلها! 🦋\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #علوم #معلومة"
PIN = "الفراشة بتدوق بـرجلها… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("الفراشة بتدوق الأكل", "الفراشة"), props=[P("1f98b", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بتتذوّق وهي ماشية", "يعني"), confetti="يعني", props=[P("1f98b", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
