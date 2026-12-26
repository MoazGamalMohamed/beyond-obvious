# -*- coding: utf-8 -*-
"""FS-A126 — مين أكتر: الشجر على الأرض… ولا نجوم مجرتنا؟ 🌳 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A126", kind="معلومة", title="مين أكتر: الشجر على الأرض… ولا نجوم مجرتنا؟ 🌳", hook="مين أكتر: الشجر على الأرض… ولا نجوم مجرتنا؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أكيد النجوم أكتر… السما مليانة نجوم!"),
    ("P", "استنّي… عدّوا الشجر على الأرض وطلع رقم رهيب."),
    ("P", "الشجر على الأرض أكتر من نجوم مجرتنا كلها."),
    ("E", "الشجر أكتر من النجوم؟! مش متخيّلة!"),
    ("P", "بالظبط… غابة واحدة ممكن تكون فيها نجوم بحالها."),
    ("E", "يبقى كل ما تزرع شجرة… تكسب نجمة!"),
))
HEADER = "مين أكتر: الشجر على الأرض… ولا نجوم مجرتنا؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "مين أكتر: الشجر على الأرض… ولا نجوم مجرتنا؟ 🌳\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: مين أكتر: الشجر على الأرض… ولا نجوم مجرتنا؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("أكيد النجوم أكتر", "أكيد"), props=[P("1f333", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f333", w="الشجر", x=380, y=720, size=230, anim="bob"), P("1f30d", w="الأرض", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f333", w="الشجر", x=380, y=720, size=230, anim="bob"), P("1f30d", w="الأرض", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("النجوم مش متخيّلة", "الشجر"), props=[P("1f333", w="الشجر", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2b50", w="نجوم", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("تكسب نجمة", "يبقى"), confetti="يبقى", props=[P("1f332", w="شجرة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
