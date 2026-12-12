# -*- coding: utf-8 -*-
"""FS-B67 — ليه المروحة مابتبرّدش الأوضة؟ 🌀 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B67", kind="ليه", title="ليه المروحة مابتبرّدش الأوضة؟ 🌀", hook="ليه المروحة مابتبرّدش الأوضة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "المروحة شغالة من الصبح… والأوضة لسه حر!"),
    ("P", "المروحة مش بتبرّد الهوا… بتحرّكه بس."),
    ("P", "هي بتبرّدِك إنتِ… لأنها بتنشّف العرق من على جلدِك."),
    ("E", "يعني لو مفيش حد في الأوضة؟"),
    ("P", "يبقى شغالة على الفاضي… وموتورها كمان بيسخّن الأوضة حتة صغيرة."),
    ("E", "يعني أطفيها وأنا خارجة… فهمت!"),
))
HEADER = "ليه المروحة مابتبرّدش الأوضة؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه المروحة مابتبرّدش الأوضة؟ 🌀\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه المروحة مابتبرّدش الأوضة؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("المروحة شغالة من", "المروحة"), props=[P("1f300", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f300", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("بتحرّكه بس", "بتحرّكه", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1fa78", w="العرق", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("حد في الأوضة", "يعني"), props=[P("1f300", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f300", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("فهمت", "يعني"), confetti="يعني", props=[P("1f300", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
