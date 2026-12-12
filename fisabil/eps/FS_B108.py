# -*- coding: utf-8 -*-
"""FS-B108 — ليه بتعطش بعد الأكل المالح؟ 🧂 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B108", kind="ليه", title="ليه بتعطش بعد الأكل المالح؟ 🧂", hook="ليه بتعطش بعد الأكل المالح؟",
          music=_m, credit=_c, lines=lines(
    ("E", "كلت ترمس ملّح… شربت إزازة مَيَّة كاملة!"),
    ("P", "الملح بيدخل الدم… والدم بيبقى أتقل من العادي."),
    ("P", "جسمِك بيحس بكده… فبيطلب مَيَّة عشان يرجّع التوازن."),
    ("E", "يعني العطش ده مخي اللي بيحسبه؟"),
    ("P", "بالظبط… فيه منطقة في مخِّك بتحس بالملح في الدم وتقولِك اشربي."),
    ("E", "يبقى الترمس والمَيَّة… لازم يتجوزوا!"),
))
HEADER = "ليه بتعطش بعد الأكل المالح؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بتعطش بعد الأكل المالح؟ 🧂\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه بتعطش بعد الأكل المالح؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("كلت ترمس ملّح", "كلت"), props=[P("1f9c2", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f9c2", w="الملح", x=380, y=720, size=230, anim="bob"), P("1fa78", w="الدم", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="مية", number=("مَيَّة", "مية", 540, 380, 120), props=[P("1f4a7", w="مية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مخي اللي بيحسبه", "يعني"), props=[P("1f9c2", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f9c2", w="بالملح", x=380, y=720, size=230, anim="bob"), P("1fa78", w="الدم", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("لازم يتجوزوا", "يبقى"), confetti="يبقى", props=[P("1f4a7", w="والمية", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
