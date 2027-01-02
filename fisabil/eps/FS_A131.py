# -*- coding: utf-8 -*-
"""FS-A131 — لما تبصّ لنجمة… إنت بتبصّ لإمتى؟ ✨ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A131", kind="معلومة", title="لما تبصّ لنجمة… إنت بتبصّ لإمتى؟ ✨", hook="لما تبصّ لنجمة… إنت بتبصّ لإمتى؟",
          music=_m, credit=_c, lines=lines(
    ("E", "ببصّ للنجمة دلوقتي… يعني بشوفها دلوقتي؟"),
    ("P", "النجوم بعيدة أوي… ونورها بياخد سنين عشان يوصل."),
    ("P", "فاللي بتشوفيه ده نور قديم طلع من زمان بعيد."),
    ("E", "يعني ممكن النجمة دي مابقتش موجودة أصلًا؟"),
    ("P", "ممكن… إنتِ بتشوفي ماضيها… مش حاضرها."),
    ("E", "يبقى السما دي… ألبوم صور قديمة!"),
))
HEADER = "لما تبصّ لنجمة… إنت بتبصّ لإمتى؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لما تبصّ لنجمة… إنت بتبصّ لإمتى؟ ✨\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: لما تبصّ لنجمة… إنت بتبصّ لإمتى؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("ببصّ للنجمة دلوقتي", "ببصّ"), props=[P("2728", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("2b50", w="النجوم", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a1", w="نور", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مابقتش موجودة أصلًا", "يعني"), props=[P("2b50", w="النجمة", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2728", w=0, x=540, y=720, size=250, anim="bob")], labels=[("مش حاضرها", "مش", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ألبوم صور قديمة", "يبقى"), confetti="يبقى", props=[P("2728", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
