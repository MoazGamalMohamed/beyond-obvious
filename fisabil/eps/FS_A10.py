# -*- coding: utf-8 -*-
"""FS-A10 — لو الأرض اتضغطت قد البلية؟ (Set A). Facts: any mass squeezed inside its Schwarzschild radius becomes a
black hole. Earth's is ~9 mm (diameter ~1.8 cm, a small marble): its escape speed at the surface would exceed light."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A10", kind="لو", title="لو ضغطت الأرض لحد ما تبقى قد بلية… هيحصل إيه؟ 🌍",
          hook="لو الأرض بقت قد بلية؟", music=_m, credit=_c, lines=lines(
    ("E", "لو كبسنا الأرض كلها… في حجم بلية؟"),
    ("P", "هتتحول لحفرة سودا… بتشفط كل حاجة!"),
    ("E", "بلية صغيرة… وبتشفط كل حاجة؟!"),
    ("P", "كل ما تكبس حاجة أكتر… جاذبيتها عند سطحها بتزيد."),
    ("P", "والأرض في حجم البلية… حتى النور مش هيقدر يهرب منها."),
    ("E", "يعني أحط الأرض في جيبي… تبلعني أنا والجيب!"),
))
HEADER = "لو الأرض بقت قد بلية؟"
TAIL = 1.4
CAPTION = "لو ضغطت الأرض كلها لحد ما تبقى قد بلية… هتبقى إيه؟ 🌍\n#فى_سبيل_العلم #لو #الفضاء #فيزياء"
PIN = "خمّن: الشمس لازم تتضغط لحد قد إيه عشان تبقى ثقب أسود؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="angry", arms="up", sticker=("في حجم بلية!", "بلية"),
         props=[P("1f30d", w=0, x=800, y=560, size=240, anim="squash"),
                P("1f535", w="بلية", x=280, y=560, size=120, anim="pop")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f573_fe0f", w="لحفرة", x=560, y=680, size=420, anim="spin")],
         labels=[("ثقب أسود", "لحفرة", 540, 330)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("بلية؟!", "بلية"),
         props=[P("1f535", w=0, x=820, y=560, size=150, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w="تكبس", x=560, y=700, size=420, anim="grow")],
         labels=[("جاذبية أقوى", "جاذبيتها", 540, 330)], kick="بتزيد"),
    dict(shot="scene", bg="night", who="P", props=[P("1f535", w="البلية", x=560, y=700, size=150, anim="pulse"),
         P("1f4a1", w="النور", x=820, y=460, size=180, anim="fade")], number=("٩ مم", "البلية", 540, 360, 120)),
    dict(shot="react", who="E", mood="panic", bg="burst3", sticker=("تبلعني!", "تبلعني"),
         props=[P("1f456", w="جيبي", x=820, y=600, size=200, anim="shake")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
