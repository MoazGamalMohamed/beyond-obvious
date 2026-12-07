# -*- coding: utf-8 -*-
"""FS-A47 — لو الأرض كانت مكعب؟ (Set A; Jan 22). Facts: on a cube-shaped planet gravity pulls toward the centre, so "down" is
steepest near the edges: water and air would pool into a round sea in the middle of each face, and the edges and
corners would stick out above the atmosphere; walking toward an edge would feel like climbing an ever steeper hill."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A47", kind="لو", title="لو الأرض كانت مكعب؟ 🧊", hook="لو الأرض مكعب؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو الأرض كانت مكعب… أنا هقعد على الحرف!"),
    ("P", "الجاذبية هتشد كل حاجة لنص كل وش في المكعب."),
    ("P", "فالبحار كلها هتتلم في النص… والحروف هتكون برا الهوا!"),
    ("E", "يعني على الحرف مفيش هوا؟"),
    ("P", "ولو مشيتي من النص للحرف… هتحسي إنك طالعة أعلى جبل في الدنيا!"),
    ("E", "خلاص… أنا قاعدة في النص جنب البحر!"),
))
HEADER = "لو الأرض مكعب؟"
TAIL = 1.4
CAPTION = "لو الأرض كانت مكعب بدل كورة… البحر هيروح فين؟ والهوا؟ 🧊🌍\n#فى_سبيل_العلم #لو #الأرض #فيزيا"
PIN = "لو الأرض مكعب… تحب تسكن في النص ولا على الحرف؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="point", sticker=("هقعد على الحرف!", "الحرف"),
         props=[P("1f9ca", w=0, x=820, y=500, size=250, anim="spin"), P("1f30d", w="الأرض", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f9ca", w="المكعب", x=540, y=720, size=330, anim="pulse")],
         arrow=("لنص", 540, 700, 860, 520), labels=[("كل حاجة للنص!", "لنص", 540, 380)]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30a", w="فالبحار", x=540, y=760, size=260, anim="swing"),
         P("1f3d4_fe0f", w="والحروف", x=850, y=620, size=200, anim="grow"), P("1f3d4_fe0f", w="والحروف", x=230, y=620, size=200, anim="grow")],
         labels=[("برا الهوا!", "برا", 540, 380)], kick="برا"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("مفيش هوا؟!", "هوا"),
         props=[P("1f62e_200d_1f4a8", w="هوا", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6b6", w="مشيتي", x=360, y=760, size=230, anim="bob"),
         P("1f3d4_fe0f", w="جبل", x=780, y=700, size=280, anim="grow")], labels=[("أعلى جبل!", "أعلى", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("جنب البحر!", "البحر"),
         props=[P("1f3d6_fe0f", w="البحر", x=820, y=560, size=230, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
