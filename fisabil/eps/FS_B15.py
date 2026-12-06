# -*- coding: utf-8 -*-
"""FS-B15 — السكر بيخلّي العيال تتنطط؟ (Set B, myth-buster). Facts: double-blind trials (sugar vs sweetener, nobody
told which) find no effect of sugar on children's behaviour (Wolraich et al. 1994/1995 meta-analysis). In a 1994
expectancy study, mothers told their child had sugar rated the child as more hyperactive even though it got none."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B15", kind="ليه", title="السكر بيخلّي العيال تتنطط؟ العِلْم بيقول حاجة تانية 🍬",
          hook="السكر بيخلّي العيال تتنطط؟", music=_m, credit=_c, lines=lines(
    ("E", "اوعى تدّي العيال سكر… هيتنططوا!"),
    ("P", "دي من أشهر الخرافات."),
    ("P", "تجارب كتير ادّت العيال سكر مرة، ومن غير سكر مرة… ومحدش عارف مين خد إيه."),
    ("P", "والنتيجة؟ مفيش فرق في النشاط."),
    ("E", "طب ليه شايفاهم بيتنططوا؟"),
    ("P", "عشان الأهالي فاكرين إن العيال خدت سكر… فبيشوفوهم أشقى."),
    ("E", "يعني المتهم مش السكر… المتهم عيد الميلاد!"),
))
HEADER = "السكر بيخلّي العيال تتنطط؟"
TAIL = 1.4
CAPTION = "السكر بيخلّي العيال تتنطط؟ التجارب قالت حاجة تانية خالص 🍬\n#فى_سبيل_العلم #خرافات #علوم #هل_تعلم"
PIN = "كنت مصدّق الخرافة دي؟ 🍬👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", arms="up", sticker=("هيتنططوا!", "هيتنططوا"),
         props=[P("1f36c", w="سكر", x=280, y=580, size=200, anim="pop"),
                P("1f9d2", w="العيال", x=820, y=560, size=220, anim="swing")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f36c", w=0, x=560, y=680, size=320, anim="fade")],
         labels=[("خرافة!", "الخرافات", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f36c", w="سكر", x=320, y=640, size=200, anim="pop"),
         P("1f9ea", w="ومن", x=560, y=640, size=200, anim="pop"), P("1f648", w="ومحدش", x=800, y=640, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2696_fe0f", w="فرق", x=560, y=680, size=320, anim="pulse")],
         labels=[("مفيش فرق", "مفيش", 540, 360)], kick="مفيش"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("بيتنططوا!", "بيتنططوا"),
         props=[P("1f9d2", w=0, x=820, y=560, size=200, anim="swing")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f440", w="فبيشوفوهم", x=420, y=640, size=240, anim="pop"),
         P("1f9d2", w="أشقى", x=760, y=680, size=240, anim="shake")], labels=[("الأهالي فاكرين", "الأهالي", 540, 360)]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("عيد الميلاد!", "الميلاد"),
         props=[P("1f382", w="عيد", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
