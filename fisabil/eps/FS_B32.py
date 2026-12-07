# -*- coding: utf-8 -*-
"""FS-B32 — البيضة مسلوقة ولا نية؟ (Set B, viewer self-experiment; Jan 7). Facts: spin the egg, stop it briefly with a
finger and let go. A raw egg starts turning again because its liquid inside kept rotating and drags the shell; a
boiled egg is solid, so it stays stopped (it also spins faster and steadier)."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B32", kind="جرّب", title="تعرف البيضة مسلوقة من غير ما تكسرها؟ 🥚", hook="مسلوقة ولا نية؟",
          music=_m, credit=_c, lines=lines(
    ("E", "البيض اتلخبط… مين المسلوق ومين النيّ؟"),
    ("P", "لفّي البيضة على الترابيزة… وبعدين وقفيها لحظة."),
    ("P", "وسيبيها على طول… وركزي معاها!"),
    ("E", "بص بص! دي رجعت تلف لوحدها!"),
    ("P", "يبقى دي نَيَّة… السايل اللي فيها لسه بيلف، وشدها معاه!"),
    ("E", "والمسلوقة وقفت مكانها… زي الحجر!"),
))
HEADER = "مسلوقة ولا نية؟"
TAIL = 1.4
CAPTION = "تعرف البيضة مسلوقة ولا نية من غير ما تكسرها؟ 🥚 جرّبها في المطبخ!\n#فى_سبيل_العلم #جرّب #مطبخ #فيزيا"
PIN = "جربتها؟ طلعت مسلوقة ولا نية؟ 🥚👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", arms="up", sticker=("اتلخبط!", "اتلخبط"),
         props=[P("1f95a", w=0, x=820, y=520, size=220, anim="bob"), P("1f95a", w="ومين", x=250, y=560, size=220, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f95a", w="لفّي", x=540, y=740, size=300, anim="spin"),
         P("1f446", w="وقفيها", x=540, y=500, size=200, anim="drop")], labels=[("لف… وقّف", "لفّي", 540, 340)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f95a", w=0, x=540, y=740, size=300, anim="bob")],
         labels=[("سيبها!", "وسيبيها", 540, 380)], kick="وركزي"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("رجعت تلف!", "رجعت"),
         props=[P("1f95a", w="تلف", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f95a", w="نَيَّة", x=380, y=740, size=300, anim="spin"),
         P("1f300", w="السايل", x=780, y=720, size=240, anim="spin")], labels=[("نيّة!", "نَيَّة", 380, 420)]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("زي الحجر!", "الحجر"),
         props=[P("1faa8", w="الحجر", x=820, y=560, size=220, anim="drop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
