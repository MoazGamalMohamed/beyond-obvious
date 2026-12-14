# -*- coding: utf-8 -*-
"""FS-A87 — عينك تقدر تشوف شمعة من بعيد قد إيه؟ 🕯️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A87", kind="معلومة", title="عينك تقدر تشوف شمعة من بعيد قد إيه؟ 🕯️", hook="عينك تقدر تشوف شمعة من بعيد قد إيه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو في ضلمة كحل… أقدر أشوف شمعة من بعيد قد إيه؟"),
    ("P", "تجربة قالت حوالي اتنين كيلو ونص!"),
    ("E", "اتنين كيلو؟ بشمعة واحدة؟"),
    ("P", "لأن عينِك في الضلمة بتبقى حساسة جدًا… بتحس بنور ضعيف أوي."),
    ("P", "بس لازم تقعدي في الضلمة شوية الأول… عينِك بتاخد وقت تتعود."),
    ("E", "يعني لو النور قطع… أنا نسر!"),
))
HEADER = "عينك تقدر تشوف شمعة من بعيد قد إيه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "عينك تقدر تشوف شمعة من بعيد قد إيه؟ 🕯️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: عينك تقدر تشوف شمعة من بعيد قد إيه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("لو في ضلمة", "لو"), props=[P("1f56f_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="اتنين", number=("اتنين كيلو ونص", "اتنين", 540, 380, 120), props=[P("1f56f_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("كيلو بشمعة واحدة", "اتنين"), props=[P("1f56f_fe0f", w="بشمعة", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f441_fe0f", w="عينك", x=380, y=720, size=230, anim="bob"), P("1f311", w="الضلمة", x=720, y=740, size=210, anim="bob")], labels=[("بتحس بنور ضعيف أوي", "بتحس", 540, 1180)]),
    dict(shot="scene", who="P", bg="space", props=[P("1f441_fe0f", w="عينك", x=380, y=720, size=230, anim="drop"), P("23f3", w="وقت", x=720, y=740, size=210, anim="bob")], labels=[("عينِك بتاخد وقت تتعود", "عينِك", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أنا نسر", "يعني"), confetti="يعني", props=[P("1f4a1", w="النور", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
