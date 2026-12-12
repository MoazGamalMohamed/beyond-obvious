# -*- coding: utf-8 -*-
"""FS-B95 — ليه بنشوف القمر بالنهار؟ 🌗 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B95", kind="ليه", title="ليه بنشوف القمر بالنهار؟ 🌗", hook="ليه بنشوف القمر بالنهار؟",
          music=_m, credit=_c, lines=lines(
    ("E", "القمر بتاع الليل… ليه شايفاه دلوقتي الضهر؟"),
    ("P", "القمر بيلف حوالين الأرض… فمعظم الشهر بيبقى في السما جزء من النهار."),
    ("P", "ونور الشمس اللي بيقع عليه قوي كفاية إنه يبان في السما الزرقا."),
    ("E", "يعني هو مش بتاع الليل بس؟"),
    ("P", "لأ… بيقضي في سما النهار تقريبًا قد ما بيقضي بالليل."),
    ("E", "يعني القمر بيشتغل شيفتين!"),
))
HEADER = "ليه بنشوف القمر بالنهار؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بنشوف القمر بالنهار؟ 🌗\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه بنشوف القمر بالنهار؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("القمر بتاع الليل", "القمر"), props=[P("1f317", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=380, y=720, size=230, anim="spin"), P("1f30d", w="الأرض", x=720, y=740, size=210, anim="spin")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=380, y=720, size=230, anim="drop"), P("1f4a1", w="ونور", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بتاع الليل بس", "يعني"), props=[P("1f317", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f317", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("القمر بيشتغل شيفتين", "يعني"), confetti="يعني", props=[P("1f315", w="القمر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
