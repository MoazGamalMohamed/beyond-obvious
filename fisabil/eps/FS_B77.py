# -*- coding: utf-8 -*-
"""FS-B77 — ليه الدبانة صعب تمسكها؟ 🪰 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B77", kind="ليه", title="ليه الدبانة صعب تمسكها؟ 🪰", hook="ليه الدبانة صعب تمسكها؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بحاول أضرب الدبانة… بتطير قبل ما إيدي توصل!"),
    ("P", "الدبانة بتشوف الدنيا أسرع منِك بحوالي أربع مرات."),
    ("P", "يعني إيدِك وهي جاية… بالنسبالها جاية بالبطيء."),
    ("E", "زي الفيديو السلو موشن؟"),
    ("P", "بالظبط… وكمان بتحدد اتجاه الطيران قبل ما تطير بجزء من الثانية."),
    ("E", "خلاص… الدبانة كسبت!"),
))
HEADER = "ليه الدبانة صعب تمسكها؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الدبانة صعب تمسكها؟ 🪰\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "خمّن الأول: ليه الدبانة صعب تمسكها؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بحاول أضرب الدبانة", "بحاول"), props=[P("1fab0", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="أربع", number=("أربع مرات", "أربع", 540, 380, 120), props=[P("1fab0", w="الدبانة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1fab0", w=0, x=540, y=720, size=250, anim="bob")], labels=[("بالنسبالها جاية بالبطيء", "بالنسبالها", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الفيديو السلو موشن", "زي"), props=[P("1fab0", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("23f1_fe0f", w="الثانية", x=540, y=720, size=250, anim="fly")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الدبانة كسبت", "خلاص"), confetti="خلاص", props=[P("1fab0", w="الدبانة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
