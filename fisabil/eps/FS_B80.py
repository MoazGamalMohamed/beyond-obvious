# -*- coding: utf-8 -*-
"""FS-B80 — ليه النمل بيمشي ورا بعض؟ 🐜 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B80", kind="ليه", title="ليه النمل بيمشي ورا بعض؟ 🐜", hook="ليه النمل بيمشي ورا بعض؟",
          music=_m, credit=_c, lines=lines(
    ("E", "النمل ماشي في طابور… مين اللي بينظّمه؟"),
    ("P", "أول نملة بتلاقي الأكل… بترجع وهي بتسيب ريحة على الأرض."),
    ("P", "النمل التاني بيمشي على الريحة… وكل واحدة بتقوّيها."),
    ("E", "يعني دي خريطة ريحة؟"),
    ("P", "بالظبط… ولو مسحتي الأرض، النمل هيتوه شوية."),
    ("E", "يبقى أنا عرفت أمسح إيه بالظبط!"),
))
HEADER = "ليه النمل بيمشي ورا بعض؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه النمل بيمشي ورا بعض؟ 🐜\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "خمّن الأول: ليه النمل بيمشي ورا بعض؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("النمل ماشي في", "النمل"), props=[P("1f41c", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f41c", w="النمل", x=540, y=720, size=250, anim="bob")], labels=[("وكل واحدة بتقوّيها", "وكل", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("دي خريطة ريحة", "يعني"), props=[P("1f41c", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="bob"), P("1f41c", w="النمل", x=720, y=740, size=210, anim="bob")], labels=[("النمل هيتوه شوية", "النمل", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أمسح إيه بالظبط", "يبقى"), confetti="يبقى", props=[P("1f41c", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
