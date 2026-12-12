# -*- coding: utf-8 -*-
"""FS-A104 — مخك صغير… بس بياكل خُمس أكلك! 🧠 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A104", kind="معلومة", title="مخك صغير… بس بياكل خُمس أكلك! 🧠", hook="مخك صغير… بس بياكل خُمس أكلك",
          music=_m, credit=_c, lines=lines(
    ("E", "المخ ده مش بيتحرك… بيصرف طاقة في إيه؟"),
    ("P", "مخِّك وزنه حوالي كيلو ونص بس… بس بياكل حوالي خُمس طاقة جسمِك!"),
    ("E", "خُمس؟! وأنا قاعدة مابعملش حاجة؟"),
    ("P", "حتى وإنتِ نايمة… مليارات الخلايا بتبعت إشارات لبعض طول الوقت."),
    ("P", "عشان كده لما تجوعي بتحسي إن تركيزِك راح."),
    ("E", "يعني الأكل ده عشان المذاكرة… مش عشان الطفاسة!"),
))
HEADER = "مخك صغير… بس بياكل خُمس أكلك"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "مخك صغير… بس بياكل خُمس أكلك! 🧠\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "مخك صغير… بس بياكل خُمس أكلك… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("المخ ده مش", "المخ"), props=[P("1f9e0", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="ونص", number=("ونص", "ونص", 540, 380, 120), props=[P("26a1", w="طاقة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("قاعدة مابعملش حاجة", "خُمس"), props=[P("1f9e0", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9a0", w="الخلايا", x=380, y=720, size=230, anim="bob"), P("23f3", w="الوقت", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f9e0", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مش عشان الطفاسة", "يعني"), confetti="يعني", props=[P("1f9e0", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
