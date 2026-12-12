# -*- coding: utf-8 -*-
"""FS-A89 — السحابة دي وزنها قد مِيت فيل! ☁️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A89", kind="معلومة", title="السحابة دي وزنها قد مِيت فيل! ☁️", hook="السحابة دي وزنها قد مِيت فيل",
          music=_m, credit=_c, lines=lines(
    ("E", "السحاب ده خفيف وعايم… وزنه ولا حاجة!"),
    ("P", "سحابة صغيرة عادية فيها حوالي خمسمية طن مَيَّة!"),
    ("E", "خمسمية طن؟! أمال مابتقعش ليه؟"),
    ("P", "لأن المَيَّة فيها نقط صغيرة جدًا… ومتفرقة على مساحة كبيرة."),
    ("P", "والهوا الطالع من الأرض السخنة بيشيلها لفوق."),
    ("E", "يعني بنمشي تحت مِيت فيل عايمين!"),
))
HEADER = "السحابة دي وزنها قد مِيت فيل"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "السحابة دي وزنها قد مِيت فيل! ☁️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "السحابة دي وزنها قد مِيت فيل… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("السحاب ده خفيف", "السحاب"), props=[P("2601_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="خمسمية", number=("خمسمية طن مَيَّة", "خمسمية", 830, 470, 96), props=[P("2601_fe0f", w="سحابة", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="مية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أمال مابتقعش ليه", "خمسمية"), props=[P("2601_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")], labels=[("ومتفرقة على مساحة كبيرة", "ومتفرقة", 540, 380)]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a8", w="والهوا", x=540, y=430, size=150, anim="bob"), P("1f30d", w="الأرض", x=540, y=860, size=220, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مِيت فيل عايمين", "يعني"), confetti="يعني", props=[P("1f418", w="فيل", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
