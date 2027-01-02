# -*- coding: utf-8 -*-
"""FS-A139 — أهدى أوضة في الدنيا… محدش استحمل يقعد فيها! 🔇 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A139", kind="معلومة", title="أهدى أوضة في الدنيا… محدش استحمل يقعد فيها! 🔇", hook="أهدى أوضة في الدنيا… محدش استحمل يقعد فيها",
          music=_m, credit=_c, lines=lines(
    ("E", "أوضة هادية؟ ده حلم… أنا نَفْسي في شويّة هدوء!"),
    ("P", "الأوضة دي بتمتصّ كل صوت… مفيش أي صدى فيها."),
    ("P", "الهدوء فيها رهيب لدرجة إنك تسمع دقّات قلبك."),
    ("E", "أسمع قلبي ودمّي؟! ده مرعب شويّة!"),
    ("P", "محدش قدر يقعد فيها كتير… الهدوء بيدوّخ."),
    ("E", "يبقى الهدوء الزيادة… دوشة بشكل تاني!"),
))
HEADER = "أهدى أوضة في الدنيا… محدش استحمل يقعد فيها"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "أهدى أوضة في الدنيا… محدش استحمل يقعد فيها! 🔇\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "أهدى أوضة في الدنيا… محدش استحمل يقعد فيها… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("أوضة هادية ده", "أوضة"), props=[P("1f507", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f50a", w="صوت", x=540, y=720, size=250, anim="bob")], labels=[("مفيش أي صدى فيها", "مفيش", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f507", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("ده مرعب شويّة", "أسمع"), props=[P("1f507", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f507", w=0, x=540, y=720, size=250, anim="drop")], labels=[("الهدوء بيدوّخ", "الهدوء", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("دوشة بشكل تاني", "يبقى"), confetti="يبقى", props=[P("1f507", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
