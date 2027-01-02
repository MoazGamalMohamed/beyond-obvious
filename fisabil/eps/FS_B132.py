# -*- coding: utf-8 -*-
"""FS-B132 — ليه ريحة المطر حلوة كده؟ 🌧️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B132", kind="ليه", title="ليه ريحة المطر حلوة كده؟ 🌧️", hook="ليه ريحة المطر حلوة كده؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أول ما المطر ينزل… ريحة حلوة بتملا الدنيا! منين؟"),
    ("P", "الريحة دي طالعة من الأرض نَفْسها… مش من المطر."),
    ("P", "كائنات صغيّرة في التراب بتعمل مادة ريحتها حلوة."),
    ("E", "يعني المطر بيطلّع ريحة الأرض؟"),
    ("P", "بالظبط… نقط المطر بتضرب الأرض فتطلّع الريحة لفوق."),
    ("E", "يبقى المطر… بيفتح برفان الأرض!"),
))
HEADER = "ليه ريحة المطر حلوة كده؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه ريحة المطر حلوة كده؟ 🌧️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه ريحة المطر حلوة كده؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("أول ما المطر", "أول"), props=[P("1f327_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="bob"), P("1f327_fe0f", w="المطر", x=720, y=740, size=210, anim="bob")], labels=[("مش من المطر", "مش", 540, 1180)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1fab4", w="التراب", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بيطلّع ريحة الأرض", "يعني"), props=[P("1f327_fe0f", w="المطر", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f327_fe0f", w="المطر", x=380, y=720, size=230, anim="bob"), P("1f30d", w="الأرض", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بيفتح برفان الأرض", "يبقى"), confetti="يبقى", props=[P("1f327_fe0f", w="المطر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
