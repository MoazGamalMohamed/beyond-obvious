# -*- coding: utf-8 -*-
"""FS-A22 — لو الأسانسير وقع بيك؟ (Set A, myth-buster). Facts: jumping just before impact only subtracts your
small jump speed from a large fall speed, so it barely helps. Elisha Otis demonstrated the elevator safety brake in
1853-54: if the rope breaks, spring-loaded catches grip the guide rails; modern lifts add governors and buffers."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A22", kind="لو", title="لو الأسانسير وقع بيك… تنط في آخر لحظة؟ 🛗",
          hook="لو الأسانسير وقع بيك؟", music=_m, credit=_c, lines=lines(
    ("E", "الأسانسير بيقع! هنط في آخر لحظة!"),
    ("P", "النطة مش هتفرق… هتقلل سرعتك حاجة بسيطة أوي."),
    ("E", "يعني هموت؟!"),
    ("P", "أصلًا الأسانسيرات عندها فرامل أمان… من أكتر من مِيَّة وسبعين سنة."),
    ("P", "لو الحبل اتقطع، الفرامل بتمسك في القضبان… والأسانسير يقف."),
    ("E", "يعني أنا نطيت على الفاضي… والناس كلها بتبصلي!"),
))
HEADER = "لو الأسانسير وقع بيك؟"
TAIL = 1.4
CAPTION = "الأسانسير بيقع… النطة في آخر لحظة هتنقذك؟ 🛗\n#فى_سبيل_العلم #خرافات #فيزياء #علوم"
PIN = "بتخاف تركب الأسانسير لوحدك؟ 🛗👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("بيقع!", "بيقع"),
         props=[P("1f6d7", w="الأسانسير", x=820, y=540, size=240, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6d7", w=0, x=560, y=680, size=360, anim="drop")],
         labels=[("مش هتفرق", "مش", 540, 330)]),
    dict(shot="react", who="E", mood="cry", bg="burst2", sticker=("هموت؟!", "هموت"),
         props=[P("1f631", w=0, x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6d1", w="فرامل", x=560, y=680, size=300, anim="pop")],
         number=("+١٧٠ سنة", "مية", 540, 360, 110)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6d7", w=0, x=560, y=680, size=320, anim="pop"),
         P("1f6d1", w="الفرامل", x=820, y=500, size=180, anim="pulse")], kick="يقف"),
    dict(shot="react", who="E", mood="cry", arms="up", bg="burst3", sticker=("على الفاضي!", "الفاضي"),
         props=[P("1f440", w="بتبصلي", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
