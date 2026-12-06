# -*- coding: utf-8 -*-
"""FS-B17 — جرّب تزغزغ نفسك (Set B, viewer self-experiment). Facts: you cannot tickle yourself because the
cerebellum predicts the sensory result of your own movement and dampens it (Blakemore, Wolpert & Frith 1998-2000);
being tickled by someone else is unpredictable, so the full sensation gets through."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B17", kind="ليه", title="جرّب تزغزغ نَفْسَك دلوقتي… هتضحك؟ 🤭",
          hook="ليه منقدرش نزغزغ نَفْسنا؟", music=_m, credit=_c, lines=lines(
    ("E", "زغزغ نَفْسَك كده… مش هتضحك!"),
    ("P", "عشان مخك عارف إنك إنت اللي بتزغزغ."),
    ("P", "المخ بيتوقع حركة إيدك قبل ما تحصل… فبيهدّي الإحساس."),
    ("E", "طب والزغزغة من حد تاني؟"),
    ("P", "مخك مش عارف هيحصل إيه… والمفاجأة هي اللي بتضحّكك."),
    ("E", "جرّب كده دلوقتي… وقولنا ضحكت ولا لأ!"),
))
HEADER = "ليه منقدرش نزغزغ نَفْسنا؟"
TAIL = 1.4
CAPTION = "جرّب تزغزغ نفسك دلوقتي… هتضحك؟ وده السبب 🤭\n#فى_سبيل_العلم #جرّب #علوم #المخ"
PIN = "جرّبت؟ ضحكت ولا لأ؟ 😂👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("مش هتضحك!", "هتضحك"),
         props=[P("1fab6", w="زغزغ", x=820, y=540, size=220, anim="swing")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w="مخك", x=560, y=680, size=340, anim="pulse")],
         labels=[("المخ عارف!", "عارف", 540, 330)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w=0, x=360, y=640, size=240, anim="pulse"),
         P("270b", w="إيدك", x=780, y=660, size=240, anim="shake")], labels=[("بيتوقع", "بيتوقع", 540, 360)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("من حد تاني؟", "تاني"),
         props=[P("1fab6", w="والزغزغة", x=820, y=560, size=200, anim="swing")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f632", w="والمفاجأة", x=380, y=660, size=240, anim="pop"),
         P("1f923", w="بتضحّكك", x=780, y=660, size=260, anim="shake")]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("جرّب دلوقتي!", "جرّب"),
         props=[P("1f923", w="ضحكت", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
