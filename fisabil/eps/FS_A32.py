# -*- coding: utf-8 -*-
"""FS-A32 — لو الأرض لفّت أسرع؟ (Set A; Jan 7). Facts: at the equator the spin needed for zero apparent gravity is
orbital speed at the surface, 7.9 km/s, i.e. a day of ~84 minutes; a 75-minute day would fling you off. Today the
spin already trims ~0.3% off your weight at the equator (plus ~0.2% from the bulge): you weigh ~0.5% less there
than at the poles."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A32", kind="لو", title="لو الأرض لفّت أسرع… هنطير؟ 🌍", hook="لو الأرض لفت أسرع؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو الأرض لفت أسرع… اليوم يخلص بسرعة والإجازة تيجي على طول!"),
    ("P", "لو اليوم بقى ساعة وربع بس… هتطيري في الهوا!"),
    ("P", "عند خط الاستوا، اللف هيشد أي حاجة لبرّه… أكتر من الجاذبية!"),
    ("E", "أطير؟! من غير جناحات ومن غير طيارة؟"),
    ("P", "وحتى النهارده… وزنِك عند خط الاستوا أخف شوية بسبب اللف ده!"),
    ("E", "يبقى أنا مسافرة خط الاستوا… وأوزن نَفْسي هناك!"),
))
HEADER = "لو الأرض لفت أسرع؟"
TAIL = 1.4
CAPTION = "لو الأرض لفّت أسرع واليوم بقى أقصر… هيحصلنا إيه؟ 🌍\n#فى_سبيل_العلم #لو #الأرض #جاذبية"
PIN = "تفتكر وزنك أخف فين: في القاهرة ولا عند خط الاستوا؟ ⚖️👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("أسرع!", "أسرع"),
         props=[P("1f30d", w=0, x=820, y=520, size=260, anim="spin"), P("1f3d6_fe0f", w="والإجازة", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=540, y=760, size=360, anim="spin"),
         P("23f1_fe0f", w="ساعة", x=820, y=420, size=200, anim="shake")], number=("يوم = ١٫٢٥ ساعة", "ساعة", 470, 380, 96),
         kick="هتطيري"),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=420, y=760, size=380, anim="spin"),
         P("1f9cd", w="لبرّه", x=820, y=520, size=200, anim="fly")], arrow=("لبرّه", 860, 440, 600, 700),
         labels=[("خط الاستوا", "الاستوا", 420, 1020)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أطير؟!", "أطير"),
         props=[P("2708_fe0f", w="طيارة", x=820, y=560, size=210, anim="fly")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2696_fe0f", w="وزنك", x=540, y=720, size=340, anim="swing")],
         labels=[("أخف شوية!", "أخف", 540, 380)]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("على الاستوا!", "مسافرة"),
         props=[P("1f9f3", w="مسافرة", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
