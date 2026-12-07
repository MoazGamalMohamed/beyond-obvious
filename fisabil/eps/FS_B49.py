# -*- coding: utf-8 -*-
"""FS-B49 — اوزن نفسك في الأسانسير (Set B; Jan 24). Facts: a bathroom scale reads the push of the floor; while a lift speeds up
going up it reads more than your weight, while it speeds up going down it reads less (apparent weight = m(g + a));
your real weight does not change."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B49", kind="ليه", title="اوزن نَفْسك في الأسانسير… هتتخض 🛗", hook="اوزن نَفْسك في الأسانسير",
          music=_m, credit=_c, lines=lines(
    ("E", "وقفت على الميزان في الأسانسير… وزني زاد فجأة!"),
    ("P", "لما الأسانسير يبدأ يطلع… رجلِك بتضغط على الميزان أكتر!"),
    ("P", "ولما يبدأ ينزل بسرعة… وزنِك يبان أخف!"),
    ("E", "يعني الكيلوهات الزيادة دي كدابة؟!"),
    ("P", "وزنِك زي ما هو… الأسانسير هو اللي بيلخبط الميزان!"),
    ("E", "خلاص… هوزن نَفْسي وهو نازل بس!"),
))
HEADER = "اوزن نَفْسك في الأسانسير"
TAIL = 1.4
CAPTION = "وقفت على الميزان في الأسانسير؟ الرقم بيتغير لوحده… وده السبب 🛗⚖️\n#فى_سبيل_العلم #ليه #فيزيا #جرب"
PIN = "جرّبتها قبل كده؟ الميزان زاد كام؟ ⚖️👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("وزني زاد!", "زاد"),
         props=[P("2696_fe0f", w=0, x=820, y=500, size=240, anim="shake"), P("1f6d7", w="الأسانسير", x=250, y=560, size=210, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2b06_fe0f", w="يطلع", x=380, y=720, size=240, anim="pop"),
         P("2696_fe0f", w="الميزان", x=780, y=720, size=240, anim="shake")], labels=[("+ أتقل", "أكتر", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("2b07_fe0f", w="ينزل", x=380, y=720, size=240, anim="drop"),
         P("2696_fe0f", w="وزنِك", x=780, y=720, size=240, anim="bob")], labels=[("− أخف", "أخف", 540, 380)], kick="أخف"),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst2", sticker=("كدابة!", "كدابة"),
         props=[P("1f973", w="كدابة", x=820, y=560, size=220, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6d7", w="الأسانسير", x=540, y=720, size=300, anim="swing")],
         labels=[("وزنك زي ما هو", "وزنِك", 540, 380)]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("وهو نازل بس!", "نازل"),
         props=[P("2b07_fe0f", w="نازل", x=820, y=560, size=220, anim="drop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
