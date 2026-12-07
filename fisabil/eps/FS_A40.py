# -*- coding: utf-8 -*-
"""FS-A40 — لو فتحت باب التلاجة عشان تبرّد الأوضة؟ (Set A; Jan 15). Facts: a fridge is a heat pump: it moves heat from the
food to the coils at the back, and its compressor adds the heat of the electricity it uses, so with the door open
the room ends up warmer, not cooler (energy conservation)."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A40", kind="لو", title="لو فتحت باب التلاجة عشان تبرّد الأوضة؟ 🥶", hook="لو فتحت التلاجة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الجو حر نار… هفتح التلاجة وأقعد قدامها!"),
    ("P", "هتبردي شوية… وبعدين الأوضة كلها هتسخن أكتر!"),
    ("P", "التلاجة مش بتعمل برد… بتاخد الحرارة من الأكل وترميها من ورا!"),
    ("E", "يعني التلاجة بتسخن الأوضة وهي بتبرد الأكل؟!"),
    ("P", "وكمان الموتور بيشتغل زيادة… فبيطلع حرارة فوق الحرارة!"),
    ("E", "خلاص… هدخل أنام في التلاجة جنب الجبنة!"),
))
HEADER = "لو فتحت التلاجة؟"
TAIL = 1.4
CAPTION = "فتحت باب التلاجة عشان تبرّد الأوضة في الحر؟ اللي بيحصل عكس اللي إنت فاكره 🥶\n#فى_سبيل_العلم #لو #فيزيا #تلاجة"
PIN = "جربت تقعد قدام التلاجة في الحر؟ اعترف 😅👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="up", sticker=("حر نار!", "حر"),
         props=[P("1f975", w=0, x=820, y=500, size=240, anim="shake"), P("1f9ca", w="التلاجة", x=250, y=560, size=210, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2744_fe0f", w="هتبردي", x=360, y=720, size=230, anim="spin"),
         P("1f321_fe0f", w="هتسخن", x=780, y=720, size=260, anim="grow")], labels=[("هتسخن أكتر!", "هتسخن", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9c0", w="الأكل", x=360, y=740, size=220, anim="pop"),
         P("1f525", w="وترميها", x=800, y=720, size=240, anim="pulse")], arrow=("وترميها", 760, 720, 440, 740)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("بتسخن الأوضة؟!", "بتسخن"),
         props=[P("1f92f", w="الأوضة", x=820, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="burst", who="P", props=[P("2699_fe0f", w="الموتور", x=380, y=720, size=280, anim="spin"),
         P("1f525", w="حرارة", x=780, y=720, size=260, anim="grow")], kick="فوق"),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("جنب الجبنة!", "الجبنة"),
         props=[P("1f9c0", w="الجبنة", x=820, y=560, size=220, anim="bob"), P("1f6cc", w="أنام", x=250, y=560, size=200, anim="pop")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
