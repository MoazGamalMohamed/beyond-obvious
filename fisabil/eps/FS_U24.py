# -*- coding: utf-8 -*-
"""FS-U24 — قمة إفرست كانت قاع بحر! 🏔️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-U24", kind="معلومة", title="قمة إفرست كانت قاع بحر! 🏔️", hook="قمة إفرست كانت قاع بحر",
          music=_m, credit=_c, lines=lines(
    ("P", "قمة إفرست كانت قاع بحر… وفيها أصداف لحد النهارده!"),
    ("E", "يعني أعلى مكان في الدنيا… كان تحت البحر؟!"),
))
HEADER = "قمة إفرست كانت قاع بحر"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "قمة إفرست كانت قاع بحر! 🏔️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "قمة إفرست كانت قاع بحر… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("قمة إفرست كانت", "قمة"), props=[P("1f3d4_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("كان تحت البحر", "يعني"), confetti="يعني", props=[P("1f30a", w="البحر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
