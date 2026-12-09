# -*- coding: utf-8 -*-
"""FS-B33 — البرق بعيد قد إيه؟ (Set B, viewer self-experiment; Jan 8). Facts: light arrives almost instantly, sound travels
~343 m/s, i.e. ~1 km every ~3 seconds: count the seconds from flash to thunder and divide by 3 for kilometres."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B33", kind="جرّب", title="البرق ده بعيد عنك قد إيه؟ عدّ معايا ⚡", hook="البرق بعيد قد إيه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "شفت البرق؟ يلا بسرعة… واحد، اتنين، تلاتة…"),
    ("E", "الرعد وصل! طب ده معناه إيه؟"),
    ("P", "اقسم العدد على تلاتة… والناتج يبقى المسافة!"),
    ("E", "طب إزاي الحسبة دي بتطلع صح؟"),
    ("P", "النور بيوصلِك على طول… والصوت بيمشي كيلو كل تلات لحظات."),
    ("E", "يبقى لو عدّيت ستة… البرق بعيد اتنين كيلو، والحمد لله!"),
))
HEADER = "البرق بعيد قد إيه؟"
TAIL = 1.4
CAPTION = "شفت برق؟ عدّ لحد ما تسمع الرعد… وهتعرف هو بعيد عنك قد إيه ⚡\n#فى_سبيل_العلم #جرّب #البرق #الشتا"
PIN = "آخر برق شفته عدّيت كام لحد الرعد؟ ⚡👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("برق!", "البرق"),
         props=[P("1f329_fe0f", w=0, x=820, y=500, size=260, anim="shake")], number=("١… ٢… ٣…", "واحد", 540, 380, 120)),
    dict(shot="react", who="E", mood="panic", bg="burst2", sticker=("الرعد!", "الرعد"),
         props=[P("1f50a", w="الرعد", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="night", who="P", props=[P("2797", w="اقسم", x=540, y=720, size=300, anim="pop")],
         number=("÷ ٣ = كم", "تلاتة", 540, 400, 140)),
    dict(shot="react", who="E", mood="deadpan", bg="burst3", sticker=("إزاي؟", "إزاي"),
         props=[P("1f914", w="الحسبة", x=820, y=560, size=210, anim="bob")]),
    dict(shot="scene", bg="night", who="P", props=[P("26a1", w="النور", x=340, y=700, size=260, anim="pulse"),
         P("1f50a", w="والصوت", x=780, y=720, size=240, anim="fly")], labels=[("كيلو = ٣ لحظات", "لحظات", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("٢ كيلو!", "اتنين"),
         props=[P("26a1", w="البرق", x=820, y=560, size=220, anim="pulse")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
