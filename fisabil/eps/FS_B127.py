# -*- coding: utf-8 -*-
"""FS-B127 — ليه النعناع بيخلّي بقّك ساقع؟ 🌿 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B127", kind="ليه", title="ليه النعناع بيخلّي بقّك ساقع؟ 🌿", hook="ليه النعناع بيخلّي بقّك ساقع؟",
          music=_m, credit=_c, lines=lines(
    ("E", "النعناع ساقع في بقّي… من غير أي تلج! ليه؟"),
    ("P", "النعناع جوّاه مادة بتخدع حسّاس البرودة في بقّك."),
    ("P", "فمخّك بيفتكر إن فيه حاجة ساقعة… وهي مش موجودة."),
    ("E", "يعني البرودة دي كلها في دماغي؟"),
    ("P", "بالظبط… واشربي مَيَّة بعديها… هتحسّيها أبرد كمان."),
    ("E", "يبقى النعناع… بيغشّ تيرموميتر بقّي!"),
))
HEADER = "ليه النعناع بيخلّي بقّك ساقع؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه النعناع بيخلّي بقّك ساقع؟ 🌿\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه النعناع بيخلّي بقّك ساقع؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("النعناع ساقع في", "النعناع"), props=[P("1f33f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f33f", w="النعناع", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f33f", w=0, x=540, y=720, size=250, anim="bob")], labels=[("وهي مش موجودة", "وهي", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("كلها في دماغي", "يعني"), props=[P("1f33f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="مية", number=("مَيَّة", "مية", 540, 380, 120), props=[P("1f4a7", w="مية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بيغشّ تيرموميتر بقّي", "يبقى"), confetti="يبقى", props=[P("1f33f", w="النعناع", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
