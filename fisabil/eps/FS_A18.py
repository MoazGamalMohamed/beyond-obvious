# -*- coding: utf-8 -*-
"""FS-A18 — لو نزلت على المشتري؟ (Set A). Facts: Jupiter is a gas giant with no solid surface; going down, the
hydrogen-helium atmosphere grows denser, hotter and higher-pressure until it would crush any probe (Galileo's
probe failed after ~58 min). Gravity at the cloud tops is ~2.4 times Earth's."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A18", kind="لو", title="لو نزلت على كوكب المشتري… هتقف فين؟ 🪐",
          hook="لو نزلت على المشتري؟", music=_m, credit=_c, lines=lines(
    ("E", "هنزل على المشتري… وأقف على سطحه!"),
    ("P", "مفيش سطح تقف عليه… المشتري كله غاز."),
    ("E", "طب هقع لحد فين؟"),
    ("P", "هتغطس في السحاب… والضغط والحرارة هيزيدوا لحد ما يعصروك."),
    ("P", "ولو قدرت تقف، وزنك هيبقى أكتر من الضعف."),
    ("E", "يعني رحلة للمشتري… والميزان كمان ضدي؟!"),
))
HEADER = "لو نزلت على المشتري؟"
TAIL = 1.4
CAPTION = "لو نزلت على كوكب المشتري… هتلاقي أرض تقف عليها؟ 🪐\n#فى_سبيل_العلم #لو #الفضاء #علوم"
PIN = "لو هتزور كوكب واحد… هتختار مين؟ 🪐👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("على المشتري!", "المشتري"),
         props=[P("1f7e0", w="المشتري", x=820, y=520, size=240, anim="spin")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f7e0", w=0, x=560, y=700, size=440, anim="spin")],
         labels=[("كله غاز!", "غاز", 540, 330)]),
    dict(shot="react", who="E", mood="panic", bg="burst2", sticker=("لحد فين؟", "فين"),
         props=[P("1f630", w=0, x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="night", who="P", props=[P("2601_fe0f", w="السحاب", x=540, y=520, size=300, anim="bob"),
         P("1f9cd", w="هتغطس", x=540, y=640, size=150, anim="drop"), P("1f975", w="والحرارة", x=820, y=820, size=180, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("2696_fe0f", w="وزنك", x=560, y=680, size=320, anim="squash")],
         number=("×٢٫٤", "الضعف", 540, 360, 120)),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("الميزان ضدي!", "والميزان"),
         props=[P("2696_fe0f", w="والميزان", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
