# -*- coding: utf-8 -*-
"""FS-B71 — ليه بتنام بعد الأكل التقيل؟ 😴 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B71", kind="ليه", title="ليه بتنام بعد الأكل التقيل؟ 😴", hook="ليه بتنام بعد الأكل التقيل؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بعد الفتة بنام في مكاني… ليه؟"),
    ("P", "الأكل التقيل بيخلّي جسمِك يركّز على الهضم."),
    ("P", "والنشويات الكتير بتأثر على مواد في المخ بتخلّيكِ تهدي."),
    ("E", "يعني الفتة بتنوّمني بقصد؟"),
    ("P", "تقريبًا… والنعسة دي بتبقى أقوى بعد الضهر لوحدها أصلًا."),
    ("E", "يبقى الغدا الساعة اتنين… والنوم الساعة تلاتة رسمي!"),
))
HEADER = "ليه بتنام بعد الأكل التقيل؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بتنام بعد الأكل التقيل؟ 😴\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه بتنام بعد الأكل التقيل؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("بعد الفتة بنام", "بعد"), props=[P("1f634", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f634", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9e0", w="المخ", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الفتة بتنوّمني بقصد", "يعني"), props=[P("1f634", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الضهر", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الساعة تلاتة رسمي", "يبقى"), confetti="يبقى", props=[P("23f0", w="الساعة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
