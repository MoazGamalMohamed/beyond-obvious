# -*- coding: utf-8 -*-
"""FS-B87 — ليه العجلة مابتقعش وهي ماشية؟ 🚲 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B87", kind="ليه", title="ليه العجلة مابتقعش وهي ماشية؟ 🚲", hook="ليه العجلة مابتقعش وهي ماشية؟",
          music=_m, credit=_c, lines=lines(
    ("E", "العجلة واقفة بتقع… ماشية مابتقعش! ليه؟"),
    ("P", "الناس فاكرين إن السر في لف العجل بس… بس ده جزء صغير."),
    ("P", "السر الأكبر إنِك بتلفي الجادون ناحية الوقعة من غير ما تاخدي بالِك."),
    ("E", "يعني أنا بصلّحها طول الوقت؟"),
    ("P", "بالظبط… وشكل العجلة نفسها بيساعدها تتعدل لوحدها وهي سريعة."),
    ("E", "يعني أنا والعجلة فريق!"),
))
HEADER = "ليه العجلة مابتقعش وهي ماشية؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه العجلة مابتقعش وهي ماشية؟ 🚲\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه العجلة مابتقعش وهي ماشية؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("العجلة واقفة بتقع", "العجلة"), props=[P("1f6b2", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f465", w="الناس", x=540, y=720, size=250, anim="bob")], labels=[("بس ده جزء صغير", "بس", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f6b2", w=0, x=540, y=720, size=250, anim="spin")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بصلّحها طول الوقت", "يعني"), props=[P("23f3", w="الوقت", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f6b2", w="العجلة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أنا والعجلة فريق", "يعني"), confetti="يعني", props=[P("1f6b2", w="والعجلة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
