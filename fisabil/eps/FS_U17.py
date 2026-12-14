# -*- coding: utf-8 -*-
"""FS-U17 — الموز فيه إشعاع! 🍌 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-U17", kind="معلومة", title="الموز فيه إشعاع! 🍌", hook="الموز فيه إشعاع",
          music=_m, credit=_c, lines=lines(
    ("P", "الموز فيه إشعاع طبيعي بجد… من البوتاسيوم اللي جواه، بس ضعيف جدًا ومايأذيش."),
    ("E", "يعني أنا كل يوم باكل حاجة مشعّة؟!"),
))
HEADER = "الموز فيه إشعاع"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الموز فيه إشعاع! 🍌\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #علوم #معلومة"
PIN = "الموز فيه إشعاع… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("الموز فيه إشعاع", "الموز"), props=[P("1f34c", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("باكل حاجة مشعّة", "يعني"), confetti="يعني", props=[P("1f4c6", w="يوم", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
