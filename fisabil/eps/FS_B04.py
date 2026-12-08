# -*- coding: utf-8 -*-
"""FS-B04 — ليه السما زرقا؟ (Set B). Facts: Rayleigh scattering grows as 1/wavelength^4, so violet scatters even
more than blue. We still see blue because sunlight carries less violet (and some is absorbed high up) and human
eyes are far more sensitive to blue than to violet."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B04", kind="ليه", title="السما المفروض تبقى بنفسجي… أمال ليه بنشوفها زرقا؟ 💜",
          hook="ليه السما زرقا؟", music=_m, credit=_c, lines=lines(
    ("E", "مين قال إن السما زرقا؟ المفروض تبقى بنفسجي!"),
    ("P", "كلامها صح… تقريبًا."),
    ("P", "نور الشمس بيخبط في الهوا… والأزرق والبنفسجي بيتبعتروا في كل حتة."),
    ("E", "طب فين البنفسجي؟"),
    ("P", "نور الشمس فيه شوية بنفسجي بس… وعين البني آدم مش بتشوفه كويس."),
    ("E", "يعني السما فيها بنفسجي… وإحنا اللي مش واخدين بالنا!"),
))
HEADER = "ليه السما زرقا؟"
TAIL = 1.4
CAPTION = "السما المفروض تبقى بنفسجي… أمال ليه بنشوفها زرقا؟ 💜\n#فى_سبيل_العلم #هل_تعلم #علوم #فيزياء"
PIN = "كنت فاكر السما زرقا عشان بتعكس البحر؟ 😅👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", sticker=("بنفسجي!", "بنفسجي"),
         props=[P("1f499", w="زرقا", x=280, y=560, size=200, anim="shake"),
                P("1f49c", w="بنفسجي", x=800, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f914", w=0, x=760, y=620, size=240, anim="bob")],
         labels=[("تقريبًا", "تقريبًا", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("2600_fe0f", w="الشمس", x=300, y=420, size=240, anim="spin"),
         P("1f499", w="والأزرق", x=620, y=700, size=160, anim="fly"),
         P("1f49c", w="والبنفسجي", x=830, y=560, size=160, anim="fly"),
         P("1f499", w="حتة", x=760, y=860, size=130, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("فين البنفسجي؟", "البنفسجي"),
         props=[P("1f50d", w="فين", x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2600_fe0f", w="الشمس", x=300, y=520, size=220, anim="pulse"),
         P("1f441_fe0f", w="وعين", x=760, y=640, size=300, anim="pop")], labels=[("الأزرق أوضح", "كويس", 760, 400)]),
    dict(shot="react", who="E", mood="happy", bg="burst2", sticker=("مش واخدين بالنا!", "واخدين"),
         props=[P("1f440", w="وإحنا", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
