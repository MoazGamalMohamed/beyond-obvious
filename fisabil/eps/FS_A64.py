# -*- coding: utf-8 -*-
"""FS-A64 — النجمة اللي بتشوفها… ممكن تكون ماتت! ✨ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A64", kind="معلومة", title="النجمة اللي بتشوفها… ممكن تكون ماتت! ✨", hook="النجمة اللي بتشوفها… ممكن تكون ماتت",
          music=_m, credit=_c, lines=lines(
    ("E", "النجوم دي موجودة دلوقتي… صح؟"),
    ("P", "مش شرط! النور اللي داخل عينِك ده طلع من سنين طويلة."),
    ("P", "في نجوم نورها ماشي في الفضاء من قبل ما الأهرامات تتبني."),
    ("E", "يعني أنا بتفرج على صورة قديمة؟"),
    ("P", "بالظبط… وممكن النجمة نفسها تكون اختفت وإحنا لسه شايفينها."),
    ("E", "يعني السما دي ألبوم صور قديم!"),
))
HEADER = "النجمة اللي بتشوفها… ممكن تكون ماتت"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "النجمة اللي بتشوفها… ممكن تكون ماتت! ✨\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "النجمة اللي بتشوفها… ممكن تكون ماتت… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("النجوم دي موجودة", "النجوم"), props=[P("2728", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f441_fe0f", w="عينك", x=380, y=720, size=230, anim="bob"), P("1f4a1", w="النور", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("2b50", w="نجوم", x=380, y=720, size=230, anim="bob"), P("1f680", w="الفضاء", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("صورة قديمة", "يعني"), props=[P("2728", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2b50", w="النجمة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ألبوم صور قديم", "يعني"), confetti="يعني", props=[P("2728", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
