# -*- coding: utf-8 -*-
"""FS-B82 — ليه ورق الشجر بيصفّر؟ 🍂 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B82", kind="ليه", title="ليه ورق الشجر بيصفّر؟ 🍂", hook="ليه ورق الشجر بيصفّر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الورق كان أخضر… فجأة بقى أصفر وبرتقاني!"),
    ("P", "الأخضر جاي من مادة اسمها الكلوروفيل… بتشتغل مع الشمس."),
    ("P", "لما النهار يقصر… الشجرة بتبطّل تعمل الكلوروفيل."),
    ("E", "والأصفر جه منين؟"),
    ("P", "كان موجود من الأول… بس الأخضر كان مغطّيه."),
    ("E", "يعني الورقة كانت لابسة جاكيت أخضر!"),
))
HEADER = "ليه ورق الشجر بيصفّر؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه ورق الشجر بيصفّر؟ 🍂\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه ورق الشجر بيصفّر؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("الورق كان أخضر", "الورق"), props=[P("1f342", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=540, y=720, size=250, anim="bob")], labels=[("بتشتغل مع الشمس", "بتشتغل", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f332", w="الشجرة", x=540, y=720, size=250, anim="bob")], labels=[("الشجرة بتبطّل تعمل الكلوروفيل", "الشجرة", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("والأصفر جه منين", "والأصفر"), props=[P("1f342", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f342", w=0, x=540, y=720, size=250, anim="bob")], labels=[("بس الأخضر كان مغطّيه", "بس", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("لابسة جاكيت أخضر", "يعني"), confetti="يعني", props=[P("1f342", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
