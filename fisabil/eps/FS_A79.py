# -*- coding: utf-8 -*-
"""FS-A79 — جسمك بيعمل ملايين كرات دم كل ثانية 🩸 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A79", kind="معلومة", title="جسمك بيعمل ملايين كرات دم كل ثانية 🩸", hook="جسمك بيعمل ملايين كرات دم!",
          music=_m, credit=_c, lines=lines(
    ("E", "الدم ده بيتعمل إمتى؟"),
    ("P", "دلوقتي حالًا! عضمِك بيعمل حوالي اتنين مليون كرة دم حمرا كل ثانية."),
    ("E", "كل ثانية؟! وبيروحوا فين دول؟"),
    ("P", "كل كرة بتعيش حوالي أربع شهور… بتلف جسمِك آلاف المرات وبعدين تتجدد."),
    ("P", "يعني وإنتِ بتسمعي الجملة دي… اتعمل ملايين جداد!"),
    ("E", "أنا كده مصنع شغال من غير إجازة!"),
))
HEADER = "جسمك بيعمل ملايين كرات دم!"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "جسمك بيعمل ملايين كرات دم كل ثانية 🩸\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "جسمك بيعمل ملايين كرات دم… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الدم ده بيتعمل", "الدم"), props=[P("1fa78", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="اتنين", number=("اتنين مليون", "اتنين", 540, 380, 120), props=[P("1fa78", w="دم", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("وبيروحوا فين دول", "كل"), props=[P("23f1_fe0f", w="ثانية", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1fa78", w=0, x=540, y=720, size=250, anim="spin")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa78", w=0, x=540, y=720, size=250, anim="bob")], labels=[("اتعمل ملايين جداد", "اتعمل", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("غير إجازة", "أنا"), confetti="أنا", props=[P("1fa78", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
