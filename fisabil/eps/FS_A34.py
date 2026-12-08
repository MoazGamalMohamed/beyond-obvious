# -*- coding: utf-8 -*-
"""FS-A34 — لو المحيطات نشفت؟ (Set A; Jan 9). Facts (USGS): the salt in the oceans, spread evenly over all land, would make
a layer more than 500 ft (~166 m) thick, about a 40-storey building. Rivers keep adding dissolved minerals from rocks."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A34", kind="لو", title="لو المحيطات نشفت… الملح هيروح فين؟ 🧂", hook="لو البحر نشف؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو المحيطات نشفت… هنمشي في البحر برجلينا!"),
    ("P", "وهيفضل الملح اللي كان فيها…"),
    ("P", "لو فرشناه على اليابسة كلها… هيعَلّيها أكتر من مِيَّة وستين متر!"),
    ("E", "مِيَّة وستين متر ملح؟! ده جبل!"),
    ("P", "عشان كده البحر مالح… والأنهار بتجيبله ملح من الصخور كل يوم."),
    ("E", "يبقى أنا هاخد شوية… للفشار!"),
))
HEADER = "لو البحر نشف؟"
TAIL = 1.4
CAPTION = "لو كل محيطات الدنيا نشفت… الملح اللي فيها هيعمل إيه؟ 🧂\n#فى_سبيل_العلم #لو #البحر #الأرض"
PIN = "تفتكر طبقة الملح هتبقى طولها قد إيه؟ خمّن قبل النهاية 👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("البحر نشف!", "نشفت"),
         props=[P("1f3dc_fe0f", w=0, x=820, y=520, size=260, anim="pop"), P("1f9b6", w="هنمشي", x=250, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9c2", w="الملح", x=540, y=720, size=360, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f30d", w="اليابسة", x=380, y=760, size=300, anim="spin"),
         P("1f9c2", w="هيعَلّيها", x=780, y=700, size=260, anim="grow")], number=("١٦٦ متر", "مِيَّة", 560, 380, 140), kick="متر"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("ده جبل!", "جبل"),
         props=[P("26f0_fe0f", w="جبل", x=820, y=560, size=240, anim="grow")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f30a", w="البحر", x=380, y=740, size=280, anim="swing"),
         P("1faa8", w="الصخور", x=780, y=740, size=240, anim="pop")], arrow=("والأنهار", 460, 640, 760, 760)),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("للفشار!", "للفشار"),
         props=[P("1f37f", w="للفشار", x=820, y=560, size=230, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
