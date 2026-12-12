# -*- coding: utf-8 -*-
"""FS-B115 — ليه الأكل الملوّن طعمه أحلى؟ 🍓 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B115", kind="ليه", title="ليه الأكل الملوّن طعمه أحلى؟ 🍓", hook="ليه الأكل الملوّن طعمه أحلى؟",
          music=_m, credit=_c, lines=lines(
    ("E", "نفس العصير… الأحمر طعمه أحلى من الشفاف! إزاي؟"),
    ("P", "مخِّك بيبدأ يحكم على الطعم من عينِك… قبل ما يوصل لسانِك."),
    ("P", "في تجارب… الناس حسّوا العصير الأحمر أحلى من نفس العصير من غير لون."),
    ("E", "يعني عيني بتدوق؟"),
    ("P", "تقريبًا… عشان كده بيقولوا العين بتاكل قبل البق."),
    ("E", "يبقى هلوّن الأكل قبل ما أعمله!"),
))
HEADER = "ليه الأكل الملوّن طعمه أحلى؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الأكل الملوّن طعمه أحلى؟ 🍓\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الأكل الملوّن طعمه أحلى؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("نَفَس العصير", "نفس"), props=[P("1f353", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f441_fe0f", w="عينك", x=540, y=720, size=250, anim="bob")], labels=[("قبل ما يوصل لسانِك", "قبل", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f465", w="الناس", x=380, y=720, size=230, anim="bob"), P("1f3a8", w="لون", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("يعني عيني بتدوق", "يعني"), props=[P("1f353", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f441_fe0f", w="العين", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("قبل ما أعمله", "يبقى"), confetti="يبقى", props=[P("1f353", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
