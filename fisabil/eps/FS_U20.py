# -*- coding: utf-8 -*-
"""FS-U20 — البطريق عنده ركب! 🐧 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-U20", kind="معلومة", title="البطريق عنده ركب! 🐧", hook="البطريق عنده ركب",
          music=_m, credit=_c, lines=lines(
    ("P", "البطريق عنده ركب… بس مستخبية جوه جسمه!"),
    ("E", "يعني هو قاعد على طول وإحنا فاكرينه واقف؟!"),
))
HEADER = "البطريق عنده ركب"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "البطريق عنده ركب! 🐧\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "البطريق عنده ركب… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("البطريق عنده ركب", "البطريق"), props=[P("1f427", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وإحنا فاكرينه واقف", "يعني"), confetti="يعني", props=[P("1f427", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
