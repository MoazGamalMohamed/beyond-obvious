# -*- coding: utf-8 -*-
"""FS-A37 — لو نطيت في قطر ماشي؟ (Set A; Jan 12). Facts: inside a moving train you already share its speed, so you land
where you jumped (Galilean relativity). Earth orbits the Sun at ~30 km/s: in one minute we cover ~1,800 km, more
than the length of Egypt."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A37", kind="لو", title="لو نطيت في قطر ماشي… هتقع ورا؟ 🚆", hook="لو نطيت في القطر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو نطيت في القطر وهو ماشي… القطر هيسيبني وراه!"),
    ("P", "لأ… هتنزلي في نَفْس مكانِك بالظبط!"),
    ("P", "عشان إنتي كمان ماشية بسرعة القطر… حتى وإنتي في الهوا."),
    ("E", "طب والأرض؟ دي كمان ماشية بسرعة!"),
    ("P", "الأرض بتجري حوالين الشمس… تلاتين كيلو في كل لحظة!"),
    ("E", "تلاتين كيلو؟! يبقى أنا لفيت مصر وأنا قاعدة!"),
))
HEADER = "لو نطيت في القطر؟"
TAIL = 1.4
CAPTION = "لو نطيت لفوق جوه قطر ماشي بسرعة… هتنزل فين؟ 🚆\n#فى_سبيل_العلم #لو #فيزيا #الأرض"
PIN = "جرّبتها في القطر أو المترو قبل كده؟ نزلت فين؟ 🚇👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", arms="up", sticker=("هيسيبني!", "هيسيبني"),
         props=[P("1f686", w=0, x=820, y=520, size=270, anim="fly")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f686", w=0, x=540, y=760, size=380, anim="bob"),
         P("1f4cd", w="مكانِك", x=540, y=480, size=170, anim="drop")], labels=[("نَفْس المكان", "بالظبط", 540, 340)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f686", w="بسرعة", x=540, y=760, size=380, anim="fly")],
         arrow=("ماشية", 900, 700, 300, 700)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("والأرض؟", "والأرض"),
         props=[P("1f30d", w="ماشية", x=820, y=560, size=230, anim="spin")]),
    dict(shot="scene", bg="space", who="P", props=[P("2600_fe0f", w="الشمس", x=360, y=720, size=260, anim="pulse"),
         P("1f30d", w="بتجري", x=780, y=640, size=220, anim="fly")], number=("٣٠ كم/ث", "تلاتين", 540, 380, 130), kick="لحظة"),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("لفيت مصر!", "لفيت"),
         props=[P("1fa91", w="قاعدة", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
