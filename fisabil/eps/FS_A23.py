# -*- coding: utf-8 -*-
"""FS-A23 — رواد الفضاء بيرجعوا أطول؟ (Set A). Facts: in microgravity the spinal discs decompress and astronauts
grow up to ~3% (about 5 cm); they return to normal height within days back on Earth. The ISS orbits every ~90
min, so the crew sees ~16 sunrises a day."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A23", kind="لو", title="رواد الفضاء بيرجعوا أطول… والسبب غريب 🚀",
          hook="لو عشت في محطة الفضاء؟", music=_m, credit=_c, lines=lines(
    ("E", "هعيش في محطة الفضاء… وأرجع أطول!"),
    ("P", "ده بيحصل فعلًا… رواد الفضاء بيطولوا كام سانتي هناك."),
    ("E", "إزاي؟!"),
    ("P", "مفيش جاذبية تضغط على ضهرهم… فالفقرات بتتمدد."),
    ("P", "وبيشوفوا الشمس بتطلع ستاشر مرة كل يوم!"),
    ("P", "بس لما بيرجعوا… طولهم بيرجع زي ما كان بعد كام يوم."),
    ("E", "يعني الطول ده… سلفة!"),
))
HEADER = "لو عشت في محطة الفضاء؟"
TAIL = 1.4
CAPTION = "رواد الفضاء بيرجعوا أطول من الأول… وده السبب 🚀\n#فى_سبيل_العلم #لو #الفضاء #جسم_الإنسان"
PIN = "لو تطول ٥ سانتي… تروح الفضاء؟ 😂🚀"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("أطول!", "أطول"),
         props=[P("1f6f0_fe0f", w="محطة", x=820, y=520, size=220, anim="bob"), P("1f4cf", w="أطول", x=280, y=580, size=200, anim="pop")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f468_200d_1f680", w="رواد", x=560, y=680, size=320, anim="stretch")],
         number=("+٥ سم", "سانتي", 820, 360, 110)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("إزاي؟!", "إزاي"),
         props=[P("1f914", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f9b4", w="فالفقرات", x=560, y=680, size=320, anim="stretch")],
         labels=[("الفقرات بتتمدد", "بتتمدد", 540, 330)]),
    dict(shot="scene", bg="space", who="P", props=[P("1f305", w="الشمس", x=560, y=680, size=320, anim="pulse")],
         number=("١٦ شروق", "ستاشر", 540, 360, 120)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4cf", w="طولهم", x=560, y=680, size=300, anim="squash")]),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("سلفة!", "سلفة"),
         props=[P("1f4cf", w="الطول", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
