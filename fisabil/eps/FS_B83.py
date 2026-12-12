# -*- coding: utf-8 -*-
"""FS-B83 — ليه الموبايل قبل النوم بيطيّر النوم؟ 📱 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B83", kind="ليه", title="ليه الموبايل قبل النوم بيطيّر النوم؟ 📱", hook="ليه الموبايل قبل النوم بيطيّر النوم؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بمسك الموبايل عشان أنام… ألاقي نفسي صاحية للفجر!"),
    ("P", "شاشة الموبايل فيها نور أزرق كتير."),
    ("P", "النور الأزرق ده بيقول لمخِّك إن الدنيا نهار… فيأجّل هرمون النوم."),
    ("E", "يعني الموبايل بيضحك على مخي؟"),
    ("P", "تقريبًا… واللي بتتفرجي عليه بيصحّيكِ كمان."),
    ("E", "خلاص… الموبايل هينام برّه الأوضة!"),
))
HEADER = "ليه الموبايل قبل النوم بيطيّر النوم؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الموبايل قبل النوم بيطيّر النوم؟ 📱\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الموبايل قبل النوم بيطيّر النوم؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بمسك الموبايل عشان", "بمسك"), props=[P("1f4f1", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4f1", w="الموبايل", x=380, y=720, size=230, anim="bob"), P("1f4a1", w="نور", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f634", w="النوم", x=380, y=720, size=230, anim="bob"), P("1f4a1", w="النور", x=720, y=740, size=210, anim="bob")], labels=[("فيأجّل هرمون النوم", "فيأجّل", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بيضحك على مخي", "يعني"), props=[P("1f4f1", w="الموبايل", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4f1", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("هينام برّه الأوضة", "خلاص"), confetti="خلاص", props=[P("1f4f1", w="الموبايل", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
