# -*- coding: utf-8 -*-
"""FS-A44 — لو البرق ضرب في الرملة؟ (Set A; Jan 19). Facts: a lightning channel reaches ~30,000 K, about five times the Sun's
~5,800 K surface; striking sand it melts silica into hollow glass tubes called fulgurites ("petrified lightning"),
some several metres long."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A44", kind="لو", title="لو البرق ضرب في الرملة؟ ⚡", hook="لو البرق ضرب الرملة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "البرق ضرب في الرملة! يا ترى ساب إيه؟"),
    ("P", "ساب أنبوبة إزاز… مدفونة تحت الرمل!"),
    ("P", "البرق أسخن من سطح الشمس بكتير… فالرمل بيسيح ويتحول لإزاز!"),
    ("E", "يعني أعمل من البرق كوباية؟"),
    ("P", "اسمها البرق المتحجر… وفيه منها أنابيب أطول من باب الأوضة!"),
    ("E", "يعني البرق صنايعي إزاز… وببلاش!"),
))
HEADER = "لو البرق ضرب الرملة؟"
TAIL = 1.4
CAPTION = "البرق لما بيضرب في الرملة… بيسيب وراه حاجة محدش يتخيلها ⚡\n#فى_سبيل_العلم #لو #برق #طبيعة"
PIN = "شفت البرق المتحجر ده قبل كده؟ ⚡👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("ساب إيه؟", "ساب"),
         props=[P("26a1", w=0, x=820, y=500, size=250, anim="shake"), P("1f3d6_fe0f", w="الرملة", x=250, y=560, size=210, anim="pop")]),
    dict(shot="scene", bg="desert", who="P", props=[P("lightning_glass", w="أنبوبة", x=540, y=720, size=300, anim="drop")],
         labels=[("أنبوبة إزاز!", "أنبوبة", 540, 380)]),
    dict(shot="scene", bg="burst", who="P", props=[P("26a1", w="البرق", x=360, y=720, size=250, anim="shake"),
         P("2600_fe0f", w="الشمس", x=780, y=720, size=240, anim="pulse")], number=("× ٥", "بكتير", 540, 380, 160), kick="بيسيح"),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst2", sticker=("كوباية؟!", "كوباية"),
         props=[P("2615", w="كوباية", x=820, y=560, size=220, anim="pop")]),
    dict(shot="scene", bg="desert", who="P", props=[P("lightning_glass", w="أنابيب", x=380, y=660, size=380, anim="grow"),
         P("1f6aa", w="باب", x=780, y=730, size=240, anim="pop")], labels=[("البرق المتحجر", "المتحجر", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("وببلاش!", "وببلاش"),
         props=[P("1f911", w="وببلاش", x=820, y=560, size=220, anim="bob"), P("26a1", w="صنايعي", x=250, y=560, size=190, anim="pulse")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
