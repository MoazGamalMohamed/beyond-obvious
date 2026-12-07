# -*- coding: utf-8 -*-
"""FS-B47 — ليه جلدك بيقشعر من البرد؟ (Set B; Jan 22). Facts: goosebumps (piloerection) come from tiny arrector pili muscles that
pull each hair upright; in furry mammals this fluffs the coat to trap warm air (and look bigger when scared). Humans
kept the reflex after losing most body fur."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B47", kind="ليه", title="ليه جلدك بيقشعر من البرد؟ 🥶", hook="ليه جلدك بيقشعر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الجو برد أوي… وجلدي بقى زي جلد الفرخة!"),
    ("P", "دي عضلات صغيرة بتشد كل شعرة لفوق."),
    ("P", "زمان أجدادنا كان عندهم فرو… ولما يقف يحبس الدفا حوالين الجسم!"),
    ("E", "بس أنا مفيش عندي فرو!"),
    ("P", "عشان كده جسمِك لسه بيشد الشعرة لفوق… وهو ناسي إن الفرو راح!"),
    ("E", "يعني جسمي لسه مستني الفرو يرجع؟"),
))
HEADER = "ليه جلدك بيقشعر؟"
TAIL = 1.4
CAPTION = "جلدك بيعمل زي جلد الفرخة لما تبرد؟ جسمك فاكر حاجة إنت نسيتها من زمان 🥶\n#فى_سبيل_العلم #ليه #جسمك #برد"
PIN = "إيه بيقشعرك أكتر: البرد ولا أغنية حلوة؟ 🎵👇"
BEATS = [
    dict(shot="hook", who="E", mood="cry", arms="up", sticker=("جلد فرخة!", "الفرخة"),
         props=[P("1f976", w=0, x=820, y=500, size=240, anim="shake"), P("1f414", w="الفرخة", x=250, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4aa", w="عضلات", x=380, y=720, size=240, anim="pulse"),
         P("2b06_fe0f", w="لفوق", x=780, y=720, size=220, anim="pop")], labels=[("الشعرة بتقف!", "شعرة", 540, 380)]),
    dict(shot="scene", bg="ancient", who="P", props=[P("1f412", w="فرو", x=380, y=720, size=260, anim="bob"),
         P("1f525", w="الدفا", x=780, y=720, size=220, anim="pulse")], labels=[("فرو منفوش = دفا", "يحبس", 540, 380)]),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst2", sticker=("مفيش فرو!", "فرو"),
         props=[P("1f976", w="فرو", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w="ناسي", x=540, y=720, size=280, anim="spin")],
         labels=[("الفرو راح!", "راح", 540, 380)], kick="راح"),
    dict(shot="react", who="E", mood="deadpan", bg="burst3", sticker=("مستني الفرو!", "مستني"),
         props=[P("1f412", w="الفرو", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
