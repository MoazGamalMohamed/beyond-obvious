# -*- coding: utf-8 -*-
"""FS-A127 — قلب الأرض سخن قد إيه؟ 🔥 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A127", kind="معلومة", title="قلب الأرض سخن قد إيه؟ 🔥", hook="قلب الأرض سخن قد إيه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "جوّه الأرض سخن… بس قد إيه يعني؟"),
    ("P", "كل ما تنزل لتحت الحرارة بتزيد شويّة شويّة."),
    ("P", "قلب الأرض وصل لسخونة سطح الشمس نَفْسه."),
    ("E", "جوّانا شمس تانية؟! إزاي عايشين فوقها؟"),
    ("P", "القشرة اللي تحتنا بتعزلنا… زيّ بطانية سميكة."),
    ("E", "يبقى إحنا ماشيين فوق نار… وساكتين!"),
))
HEADER = "قلب الأرض سخن قد إيه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "قلب الأرض سخن قد إيه؟ 🔥\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: قلب الأرض سخن قد إيه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("جوّه الأرض سخن", "جوّه"), props=[P("1f525", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f321_fe0f", w="الحرارة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="bob"), P("2600_fe0f", w="الشمس", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("إزاي عايشين فوقها", "جوّانا"), props=[P("2600_fe0f", w="شمس", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f525", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وساكتين", "يبقى"), confetti="يبقى", props=[P("1f525", w="نار", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
