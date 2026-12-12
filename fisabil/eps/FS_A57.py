# -*- coding: utf-8 -*-
"""FS-A57 — لو مفيش قمر… الليل هيبقى عامل إزاي؟ 🌑 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A57", kind="لو", title="لو مفيش قمر… الليل هيبقى عامل إزاي؟ 🌑", hook="لو مفيش قمر… الليل هيبقى عامل إزاي؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو القمر اختفى… هنفتقد إيه غير النور؟"),
    ("P", "المد والجزر هيبقى أضعف بكتير… الشمس لوحدها اللي هتشد البحر."),
    ("P", "والليالي هتبقى ضلمة كحل طول الشهر."),
    ("E", "يعني الشط هيبقى هادي والليل ضلمة؟"),
    ("P", "وكمان ميل الأرض ممكن يتهز على مدى ملايين السنين… والفصول تتلخبط."),
    ("E", "خلاص… خلّي القمر مكانه، أنا مرتاحة كده!"),
))
HEADER = "لو مفيش قمر… الليل هيبقى عامل إزاي؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لو مفيش قمر… الليل هيبقى عامل إزاي؟ 🌑\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: لو مفيش قمر… الليل هيبقى عامل إزاي؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("لو القمر اختفى", "لو"), props=[P("1f311", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=380, y=720, size=230, anim="bob"), P("1f30a", w="البحر", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f311", w="ضلمة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("هادي والليل ضلمة", "يعني"), props=[P("1f311", w="ضلمة", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="ملايين", number=("ملايين السنين", "ملايين", 540, 380, 120), props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="shake")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أنا مرتاحة كده", "خلاص"), confetti="خلاص", props=[P("1f315", w="القمر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
