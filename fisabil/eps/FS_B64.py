# -*- coding: utf-8 -*-
"""FS-B64 — ليه البصل بيحلى لما يتحمّر؟ 🧅 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B64", kind="ليه", title="ليه البصل بيحلى لما يتحمّر؟ 🧅", hook="ليه البصل بيحلى لما يتحمّر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "البصل لاذع… ليه لما يتحمّر طعمه بيبقى مسكّر؟"),
    ("P", "البصل جواه سكر أصلًا… بس الطعم الحامي مغطّيه."),
    ("P", "النار بتطيّر الطعم الحامي… والسكر بيتحمّر ويبقى كراميل."),
    ("E", "يعني البصل المحمّر حلويات؟"),
    ("P", "تقريبًا… وعشان كده الوردة بتفرق في أي أكلة."),
    ("E", "يا سلام… الكشري سره في الكراميل!"),
))
HEADER = "ليه البصل بيحلى لما يتحمّر؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه البصل بيحلى لما يتحمّر؟ 🧅\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "خمّن الأول: ليه البصل بيحلى لما يتحمّر؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("البصل لاذع", "البصل"), props=[P("1f9c5", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f9c5", w="البصل", x=540, y=720, size=250, anim="bob")], labels=[("بس الطعم الحامي مغطّيه", "بس", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f525", w="النار", x=540, y=720, size=250, anim="fly")], labels=[("والسكر بيتحمّر ويبقى كراميل", "والسكر", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("البصل المحمّر حلويات", "يعني"), props=[P("1f9c5", w="البصل", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f339", w="الوردة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("سره في الكراميل", "يا"), confetti="يا", props=[P("1f9c5", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
