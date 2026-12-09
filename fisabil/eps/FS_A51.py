# -*- coding: utf-8 -*-
"""FS-A51 — لو عندك عين صقر؟ (Set A; Jan 26). Facts: eagles see roughly 4-5 times sharper than people (acuity ~20/5), enough
to spot an ant from the top of a 10-storey building or a rabbit about 3 km away."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A51", kind="لو", title="لو عندك عين صقر؟ 🦅", hook="لو عندك عين صقر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "يا ريت عيني تكون زي عين الصقر!"),
    ("P", "ده بيشوف أوضح من البني آدم بأربع مرات!"),
    ("P", "لو عندِك عينه… هتشوفي نملة من فوق عمارة عشر أدوار!"),
    ("E", "يا سلام! يعني هقرا الكتاب من البيت اللي جنبنا؟"),
    ("P", "ويقدر يشوف أرنب من على بعد تلاتة كيلو!"),
    ("E", "تلاتة كيلو؟! وأنا مش شايفة الريموت اللي قدامي!"),
))
HEADER = "لو عندك عين صقر؟"
TAIL = 1.4
CAPTION = "الصقر بيشوف أوضح منك أربع مرات… لو عندك عينه هتشوف إيه؟ 🦅\n#فى_سبيل_العلم #لو #حيوانات #عين"
PIN = "لو عندك عين صقر… أول حاجة هتدور عليها إيه؟ 🦅👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="up", sticker=("عين صقر!", "الصقر"),
         props=[P("1f985", w=0, x=820, y=500, size=250, anim="fly"), P("1f441_fe0f", w="عيني", x=250, y=560, size=200, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f985", w=0, x=540, y=720, size=300, anim="bob")],
         number=("× ٤", "بأربع", 540, 380, 170), kick="أوضح"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f3e2", w="عمارة", x=360, y=700, size=300, anim="grow"),
         P("1f41c", w="نملة", x=780, y=860, size=120, anim="pop")], labels=[("١٠ أدوار", "أدوار", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst2", sticker=("من البيت؟!", "البيت"),
         props=[P("1f4d6", w="الكتاب", x=820, y=560, size=220, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f985", w="ويقدر", x=360, y=700, size=240, anim="fly"),
         P("1f407", w="أرنب", x=800, y=820, size=160, anim="bob")], number=("٣ كم", "تلاتة", 540, 380, 150)),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("الريموت فين؟!", "الريموت"),
         props=[P("1f4fa", w="الريموت", x=820, y=560, size=220, anim="shake"), P("1f50d", w="شايفة", x=250, y=560, size=190, anim="spin")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
