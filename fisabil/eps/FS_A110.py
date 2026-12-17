# -*- coding: utf-8 -*-
"""FS-A110 — السنة أيام الديناصورات كانت ٣٧٢ يوم! 🦖 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A110", kind="معلومة", title="السنة أيام الديناصورات كانت ٣٧٢ يوم! 🦖", hook="السنة أيام الديناصورات كانت ٣٧٢ يوم",
          music=_m, credit=_c, lines=lines(
    ("E", "السنة طول عمرها تلتمية وخمسة وستين يوم… صح؟"),
    ("P", "لأ! من حوالي سبعين مليون سنة… السنة كانت حوالي تلتمية واتنين وسبعين يوم."),
    ("E", "الأرض كانت بتلف حوالين الشمس أبطأ؟"),
    ("P", "لأ… كانت بتلف حوالين نفسها أسرع، فاليوم كان أقصر بحوالي نص ساعة."),
    ("P", "والقمر هو اللي بيفرمل الأرض شوية بشوية… لحد النهارده."),
    ("E", "يعني اليوم بيطول؟ أخيرًا خبر حلو!"),
))
HEADER = "السنة أيام الديناصورات كانت ٣٧٢ يوم"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "السنة أيام الديناصورات كانت ٣٧٢ يوم! 🦖\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "السنة أيام الديناصورات كانت ٣٧٢ يوم… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("السنة طول عمرها", "السنة"), props=[P("1f996", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="سبعين", number=("سبعين مليون سنة", "سبعين", 540, 380, 120), props=[P("1f4c5", w="سنة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("حوالين الشمس أبطأ", "الأرض"), props=[P("1f30d", w="الأرض", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("23f0", w="ساعة", x=540, y=720, size=250, anim="spin")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="والقمر", x=380, y=720, size=230, anim="bob"), P("1f30d", w="الأرض", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أخيرًا خبر حلو", "يعني"), confetti="يعني", props=[P("1f4c6", w="اليوم", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
