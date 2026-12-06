# -*- coding: utf-8 -*-
"""FS-B21 — ليه النحلة بتموت لما تقرص؟ (Set B). Facts: a worker honeybee's stinger is barbed; in thick mammal
skin it stays stuck and tears away with venom sac and gut, so the bee dies. Wasps (and bees stinging insects) have
smooth stingers and can sting again and again."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B21", kind="ليه", title="ليه النحلة بتموت لما تقرصك… والدبور لأ؟ 🐝",
          hook="ليه النحلة بتموت لما تقرص؟", music=_m, credit=_c, lines=lines(
    ("E", "النحلة قرصتني… وماتت!"),
    ("P", "الإبرة بتاعتها فيها سنان زي المنشار."),
    ("P", "بتغرز في جلدك ومتطلعش… فلما النحلة تطير، الإبرة بتتقطع من جسمها."),
    ("E", "طب والدبور؟"),
    ("P", "إبرة الدبور ناعمة… فيقرصك ويطلعها، ويرجع يقرصك تاني."),
    ("E", "يعني النحلة قرصة واحدة وخلاص… والدبور عامل اشتراك؟!"),
))
HEADER = "ليه النحلة بتموت لما تقرص؟"
TAIL = 1.4
CAPTION = "النحلة بتموت لما تقرصك… طب ليه الدبور بيقرص تاني؟ 🐝\n#فى_سبيل_العلم #هل_تعلم #حيوانات #علوم"
PIN = "اتقرصت من نحلة قبل كده ولا دبور؟ 🐝👇"
BEATS = [
    dict(shot="hook", who="E", mood="cry", sticker=("قرصتني!", "قرصتني"),
         props=[P("1f41d", w="النحلة", x=820, y=540, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f41d", w=0, x=380, y=660, size=240, anim="bob"),
         P("1fa9a", w="المنشار", x=780, y=660, size=240, anim="shake")], labels=[("زي المنشار", "المنشار", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f489", w="بتغرز", x=380, y=680, size=220, anim="pop"),
         P("1f41d", w="تطير", x=780, y=600, size=220, anim="fly")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("والدبور؟", "والدبور"),
         props=[P("1f41d", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f41d", w="الدبور", x=560, y=660, size=280, anim="bob"),
         P("1f501", w="تاني", x=820, y=440, size=180, anim="spin")], labels=[("إبرة ناعمة", "ناعمة", 540, 330)]),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("عامل اشتراك!", "اشتراك"),
         props=[P("1f501", w="اشتراك", x=820, y=560, size=200, anim="spin")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
