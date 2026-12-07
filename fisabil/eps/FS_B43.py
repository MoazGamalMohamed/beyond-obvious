# -*- coding: utf-8 -*-
"""FS-B43 — ليه الساعة ستين دقيقة؟ (Set B; Jan 18). Facts: the Babylonians (after the Sumerians) counted in base 60, which divides
by 2, 3, 4, 5, 6, 10, 12, 15, 20 and 30; one finger method: the thumb counts the 12 finger segments of one hand and the
other hand's 5 fingers keep the dozens, 12 x 5 = 60. The 360-degree circle comes from the same base-60 astronomy."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B43", kind="ليه", title="ليه الساعة ستين دقيقة… مش مِيَّة؟ ⏱️", hook="ليه ستين؟",
          music=_m, credit=_c, lines=lines(
    ("E", "ليه الساعة متقسمة لستين؟ ليه مش مِيَّة؟"),
    ("P", "البابليين كانوا بيعدوا بالستين… عشان الستين بتتقسم بسهولة."),
    ("P", "وبيعدوا على إيديهم: اتناشر عقلة في إيد… وخمسة في التانية!"),
    ("E", "استنى أجرب… اتناشر في خمسة… ستين بالظبط!"),
    ("P", "وعشان كده الدايرة كمان تلتمية وستين درجة!"),
    ("E", "طب ما كانوا عملوها مِيَّة… كنت هنام أكتر!"),
))
HEADER = "ليه ستين؟"
TAIL = 1.4
CAPTION = "ليه الساعة ستين دقيقة مش مِيَّة؟ الإجابة على صوابع إيدك ✋⏱️\n#فى_سبيل_العلم #ليه #تاريخ #رياضيات"
PIN = "جربت تعد لستين على صوابعك؟ نجحت؟ ✋👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("ليه مش ١٠٠؟", "مِيَّة"),
         props=[P("23f0", w=0, x=820, y=500, size=240, anim="shake"), P("1f4af", w="مِيَّة", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="ancient", who="P", props=[P("1f3fa", w="البابليين", x=380, y=720, size=250, anim="bob"),
         P("2797", w="بتتقسم", x=780, y=720, size=220, anim="pulse")], number=("٦٠", "بالستين", 540, 380, 180)),
    dict(shot="scene", bg="sky", who="P", props=[P("270b", w="إيديهم", x=360, y=720, size=260, anim="pop"),
         P("1f590_fe0f", w="وخمسة", x=780, y=720, size=260, anim="pop")], labels=[("١٢ عقلة", "عقلة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst2", sticker=("١٢ × ٥ = ٦٠", "ستين"),
         props=[P("270b", w="أجرب", x=820, y=560, size=220, anim="shake")], kick="بالظبط"),
    dict(shot="scene", bg="sky", who="P", props=[P("2b55", w="الدايرة", x=540, y=720, size=320, anim="spin")],
         number=("٣٦٠°", "تلتمية", 540, 380, 150)),
    dict(shot="react", who="E", mood="deadpan", bg="burst3", sticker=("كنت هنام أكتر!", "هنام"),
         props=[P("1f634", w="هنام", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
