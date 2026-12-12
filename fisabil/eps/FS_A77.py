# -*- coding: utf-8 -*-
"""FS-A77 — زحل ممكن يعوم في المَيَّة! 🪐 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A77", kind="معلومة", title="زحل ممكن يعوم في المَيَّة! 🪐", hook="زحل ممكن يعوم في المَيَّة",
          music=_m, credit=_c, lines=lines(
    ("E", "كوكب يعوم؟ إزاي يعني؟"),
    ("P", "زحل كبير جدًا… بس معظمه غاز خفيف."),
    ("P", "لو جبنا حمام سباحة يكفّيه… زحل هيطفو على وش المَيَّة!"),
    ("E", "ده كوكب ولا بطة بلاستيك؟"),
    ("P", "هو الكوكب الوحيد اللي أخف من المَيَّة لو قسنا كل حتة منه."),
    ("E", "بس فين الحمام اللي يكفّيه ده؟!"),
))
HEADER = "زحل ممكن يعوم في المَيَّة"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "زحل ممكن يعوم في المَيَّة! 🪐\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "زحل ممكن يعوم في المَيَّة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("كوكب يعوم", "كوكب"), props=[P("1fa90", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w="زحل", x=540, y=720, size=250, anim="bob")], labels=[("بس معظمه غاز خفيف", "بس", 540, 380)]),
    dict(shot="scene", who="P", bg="space", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1fa90", w="زحل", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ولا بطة بلاستيك", "ده"), props=[P("1fa90", w="كوكب", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w="الكوكب", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("اللي يكفّيه ده", "بس"), confetti="بس", props=[P("1fa90", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
