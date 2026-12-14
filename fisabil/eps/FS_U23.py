# -*- coding: utf-8 -*-
"""FS-U23 — جسمك بينوّر في الضلمة! ✨ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-U23", kind="معلومة", title="جسمك بينوّر في الضلمة! ✨", hook="جسمك بينوّر في الضلمة",
          music=_m, credit=_c, lines=lines(
    ("P", "جسمِك بينوّر في الضلمة بجد… بس النور أضعف من إن عينِك تشوفه!"),
    ("E", "يعني أنا لمبة… بس موفّرة أوي!"),
))
HEADER = "جسمك بينوّر في الضلمة"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "جسمك بينوّر في الضلمة! ✨\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "جسمك بينوّر في الضلمة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("جسمِك بينوّر في", "جسمِك"), props=[P("2728", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بس موفّرة أوي", "يعني"), confetti="يعني", props=[P("2728", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
