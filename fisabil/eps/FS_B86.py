# -*- coding: utf-8 -*-
"""FS-B86 — ليه المراية بتقلب شمال ويمين… مش فوق وتحت؟ 🪞 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B86", kind="ليه", title="ليه المراية بتقلب شمال ويمين… مش فوق وتحت؟ 🪞", hook="ليه المراية بتقلب شمال ويمين… مش فوق وتحت؟",
          music=_m, credit=_c, lines=lines(
    ("E", "المراية بتقلب إيدي اليمين شمال… أمال ليه مابتقلبش راسي لتحت؟"),
    ("P", "المراية في الحقيقة مش بتقلب شمال ويمين خالص!"),
    ("P", "هي بتقلب قدام وورا… اللي قريب منها يفضل قريب."),
    ("E", "أمال ليه حاسة إن إيدي اتغيّرت؟"),
    ("P", "عشان إنتِ بتتخيلي نفسِك بتلفي وتقفي مكانها… والقلبة دي في دماغِك."),
    ("E", "يعني المراية بريئة… وأنا اللي ملخبطة!"),
))
HEADER = "ليه المراية بتقلب شمال ويمين… مش فوق وتحت؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه المراية بتقلب شمال ويمين… مش فوق وتحت؟ 🪞\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه المراية بتقلب شمال ويمين… مش فوق وتحت؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("المراية بتقلب إيدي", "المراية"), props=[P("1fa9e", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1fa9e", w="المراية", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1fa9e", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("إن إيدي اتغيّرت", "أمال"), props=[P("1fa9e", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa9e", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("والقلبة دي في دماغِك", "والقلبة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وأنا اللي ملخبطة", "يعني"), confetti="يعني", props=[P("1fa9e", w="المراية", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
