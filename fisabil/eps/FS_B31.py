# -*- coding: utf-8 -*-
"""FS-B31 — السيراميك أبرد من السجادة؟ (Set B; Jan 6). Facts: in the same room both are at room temperature. Tile
conducts heat out of your warm foot much faster (high thermal conductivity / effusivity), so it feels cold; carpet
traps air, a poor conductor, so it keeps your foot's heat and feels warm. Your skin senses heat flow, not
temperature."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B31", kind="ليه", title="السيراميك أبرد من السجادة؟ متأكد؟ 🦶", hook="مين أبرد؟",
          music=_m, credit=_c, lines=lines(
    ("E", "السيراميك بارد زي التلج… والسجادة دافية!"),
    ("P", "الاتنين حرارتهم واحدة بالظبط… زي حرارة الأوضة."),
    ("E", "إزاي؟ رجلي بتقول حاجة تانية!"),
    ("P", "السيراميك بياخد الدفا من رجلِك بسرعة… فبتحسي بالبرد."),
    ("P", "والسجادة فيها هوا محبوس… بيحمي رجلِك من البرد."),
    ("E", "يعني رجلي هي اللي بتبرد… مش الأرض؟!"),
))
HEADER = "مين أبرد؟"
TAIL = 1.4
CAPTION = "السيراميك اللي في بيتك أبرد من السجادة… ولا ده إحساس بس؟ 🦶🥶\n#فى_سبيل_العلم #ليه #الشتا #حرارة"
PIN = "قبل الفيديو… كنت فاكر مين أبرد؟ 🤔👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", arms="up", sticker=("زي التلج!", "بارد"),
         props=[P("1f976", w=0, x=820, y=520, size=230, anim="shake"), P("1f9f6", w="والسجادة", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f321_fe0f", w="حرارتهم", x=540, y=720, size=340, anim="pulse")],
         number=("٢٢° = ٢٢°", "واحدة", 540, 380, 120)),
    dict(shot="react", who="E", mood="angry", bg="burst2", sticker=("إزاي؟!", "إزاي"),
         props=[P("1f9b6", w="رجلي", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9b6", w="رجلِك", x=380, y=640, size=240, anim="pop"),
         P("1f9ca", w="السيراميك", x=760, y=760, size=260, anim="pop")], arrow=("بياخد", 700, 760, 420, 700),
         labels=[("بياخد الدفا", "الدفا", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9f6", w="والسجادة", x=380, y=740, size=280, anim="pop"),
         P("1f525", w="بيحمي", x=780, y=720, size=230, anim="pulse")], labels=[("هوا محبوس", "هوا", 540, 380)]),
    dict(shot="react", who="E", mood="shock", arms="point", bg="burst3", sticker=("رجلي هي!", "رجلي"),
         props=[P("1f976", w="بتبرد", x=820, y=560, size=210, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
