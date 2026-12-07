# -*- coding: utf-8 -*-
"""FS-A05 — لو شربت مية البحر؟ (Set A). Facts: seawater ~3.5% salt; human kidneys can only make urine less salty
than that, so excreting the salt from one cup costs more water than the cup gave -> net dehydration.
Round-2 rewording (2026-12-06): Mohammed kept slipping on هتعطش/عشان/تطلّعه/بتصرف/بُق."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A05", kind="لو", title="لو تهت في البحر وعطشت… تشرب منه ولا لأ؟ 🌊",
          hook="لو شربت مية البحر؟", music=_m, credit=_c, lines=lines(
    ("E", "تايهة في البحر وعطشانة… هشرب من البحر!"),
    ("P", "لأ! مَيَّة البحر بتزوّد العطش… مش بتشيله."),
    ("E", "إزاي؟ ما هي مَيَّة زي أي مَيَّة!"),
    ("P", "فيها ملح كتير… والكلية بتاخد مَيَّة من جسمِك عشان تشيله."),
    ("P", "يعني تشربي كباية… تخسري أكتر منها!"),
    ("E", "بحر كامل قدامي… وهموت من العطش؟!"),
))
HEADER = "لو شربت مية البحر؟"
TAIL = 1.4
CAPTION = "تايه في البحر وعطشان… تشرب من البحر ولا لأ؟ 🌊\n#فى_سبيل_العلم #لو #علوم #جسم_الإنسان"
PIN = "لو تهت في البحر… هتعمل إيه عشان تشرب؟ 🤔"
BEATS = [
    dict(shot="hook", who="E", mood="panic", bg="burst2", sticker=("عطشانة!", "وعطشانة"),
         props=[P("1f3dd_fe0f", w=0, x=280, y=560, size=240, anim="bob"),
                P("1f30a", w="هشرب", x=800, y=600, size=240, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4a7", w="مية", x=380, y=700, size=260, anim="pop"),
         P("1f975", w="العطش", x=760, y=700, size=280, anim="shake")], kick="بتزوّد"),
    dict(shot="react", who="E", mood="shock", sticker=("مية!", "مية"),
         props=[P("1f4a7", w="مية", x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9c2", w="ملح", x=330, y=650, size=280, anim="shake"),
         P("1f4a7", w="بتاخد", x=760, y=650, size=240, anim="fade")], labels=[("ملح كتير", "ملح", 330, 400)]),
    dict(shot="scene", bg="desert", who="P", props=[P("1f4a7", w="تشربي", x=540, y=600, size=260, anim="fade"),
         P("1f335", w="تخسري", x=780, y=760, size=260, anim="grow")]),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("بحر كامل!", "بحر"),
         props=[P("1f30a", w=0, x=820, y=560, size=220, anim="bob")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
