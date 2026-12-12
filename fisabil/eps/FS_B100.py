# -*- coding: utf-8 -*-
"""FS-B100 — ليه الوقت بيجري لما نكبر؟ ⏳ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B100", kind="ليه", title="ليه الوقت بيجري لما نكبر؟ ⏳", hook="ليه الوقت بيجري لما نكبر؟ ⏳",
          music=_m, credit=_c, lines=lines(
    ("E", "الصيف وأنا صغيرة كان طويل… دلوقتي بيخلص في يوم!"),
    ("P", "لما كنتي صغيرة… كل حاجة كانت جديدة، والمخ بيسجّل تفاصيل كتير."),
    ("P", "لما بنكبر… الأيام بتتشابه، والمخ بيسجّل أقل."),
    ("E", "يعني الأيام مش أقصر؟"),
    ("P", "لأ… بس ذكرياتها أقل، فبتحسيها خلصت بسرعة."),
    ("E", "يبقى لازم أعمل حاجة جديدة كل يوم… عشان اليوم يطول!"),
))
HEADER = "ليه الوقت بيجري لما نكبر؟ ⏳"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الوقت بيجري لما نكبر؟ ⏳ ✨\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "ليه الوقت بيجري لما نكبر؟ ⏳… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("الصيف وأنا صغيرة", "الصيف"), props=[P("2728", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f9e0", w="والمخ", x=380, y=720, size=250, anim="pulse")], labels=[("والمخ بيسجّل تفاصيل كتير", "والمخ", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9e0", w="والمخ", x=380, y=720, size=250, anim="pulse")], labels=[("والمخ بيسجّل أقل", "والمخ", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الأيام مش أقصر", "يعني"), props=[P("2728", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2728", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("فبتحسيها خلصت بسرعة", "فبتحسيها", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("عشان اليوم يطول", "يبقى"), confetti="يبقى", props=[P("1f4c6", w="اليوم", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
