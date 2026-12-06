# -*- coding: utf-8 -*-
"""FS-B08 — بيضة متتكسرش؟ (Set B, viewer self-experiment). Facts: squeezed end-to-end, an egg acts as a dome/arch
and spreads the load around the shell, so most people can't crack it with one hand (no rings: a ring makes a point
load). A chick pecks from inside at one point, where the curved shell is weak."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B08", kind="ليه", title="البيضة دي مش هتتكسر في إيدك… جرّب 🥚",
          hook="بيضة متتكسرش؟", music=_m, credit=_c, lines=lines(
    ("E", "هكسر البيضة دي بإيد واحدة… ليه مش راضية؟!"),
    ("P", "من الطرفين… البيضة عاملة زي قبة."),
    ("P", "والقبة بتوزّع الضغط على القشرة كلها… زي قبة الجامع."),
    ("E", "طب إزاي الكتكوت بيكسرها ويطلع؟"),
    ("P", "من جوّه، الضغط بيبقى على نقطة واحدة… والقبة ضعيفة من الناحية دي."),
    ("E", "جرّبها في المطبخ… بس من غير خواتم، واكتبلنا حصل إيه!"),
))
HEADER = "بيضة متتكسرش؟"
TAIL = 1.4
CAPTION = "اضغط البيضة من الطرفين بإيد واحدة… هتتكسر؟ 🥚 جرّب وقولنا\n#فى_سبيل_العلم #جرّب #علوم #هل_تعلم"
PIN = "جرّبت؟ اتكسرت معاك ولا لأ؟ 🥚👇"
BEATS = [
    dict(shot="hook", who="E", mood="angry", sticker=("مش راضية!", "راضية"),
         props=[P("270a", w="بإيد", x=280, y=600, size=220, anim="squash"),
                P("1f95a", w="البيضة", x=800, y=560, size=240, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f95a", w=0, x=560, y=680, size=400, anim="pulse")],
         labels=[("قبة", "قبة", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f95a", w="بتوزّع", x=340, y=680, size=280, anim="pulse"),
         P("1f54c", w="الجامع", x=760, y=660, size=300, anim="pop")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("الكتكوت؟", "الكتكوت"),
         props=[P("1f423", w="الكتكوت", x=820, y=560, size=220, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f423", w="جوّه", x=560, y=680, size=380, anim="shake")],
         labels=[("نقطة واحدة", "نقطة", 540, 360)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("جرّبها!", "جرّبها"),
         props=[P("1f48d", w="خواتم", x=260, y=560, size=160, anim="shake"),
                P("1f95a", w=0, x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
