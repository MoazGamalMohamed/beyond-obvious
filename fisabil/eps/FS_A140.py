# -*- coding: utf-8 -*-
"""FS-A140 — حلقات زحل الجميلة… بتختفي! ⭕ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A140", kind="معلومة", title="حلقات زحل الجميلة… بتختفي! ⭕", hook="حلقات زحل الجميلة… بتختفي",
          music=_m, credit=_c, lines=lines(
    ("E", "حلقات زحل دي ثابتة من الأول… مش كده؟"),
    ("P", "الحلقات دي معظمها قطع تلج صغيّرة بتلفّ حواليه."),
    ("P", "والتلج ده بيقع على زحل شويّة شويّة مع الوقت."),
    ("E", "يعني يوم ما… زحل هيبقى من غير حلقات؟"),
    ("P", "بعد ملايين السنين آه… لكن إحنا محظوظين نشوفها."),
    ("E", "يبقى نتفرّج عليها كويّس… قبل ما تروح!"),
))
HEADER = "حلقات زحل الجميلة… بتختفي"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "حلقات زحل الجميلة… بتختفي! ⭕\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "حلقات زحل الجميلة… بتختفي… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("حلقات زحل دي", "حلقات"), props=[P("2b55", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("2744_fe0f", w="تلج", x=540, y=720, size=250, anim="spin")]),
    dict(shot="scene", who="P", bg="space", props=[P("2744_fe0f", w="والتلج", x=380, y=720, size=230, anim="drop"), P("1fa90", w="زحل", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("غير حلقات", "يعني"), props=[P("1fa90", w="زحل", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="ملايين", number=("ملايين السنين", "ملايين", 540, 380, 120), props=[P("2b55", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("قبل ما تروح", "يبقى"), confetti="يبقى", props=[P("2b55", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
