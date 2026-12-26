# -*- coding: utf-8 -*-
"""FS-A143 — الأرض أحيانًا بتمسك قمر تاني صغير! 🌑 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A143", kind="معلومة", title="الأرض أحيانًا بتمسك قمر تاني صغير! 🌑", hook="الأرض أحيانًا بتمسك قمر تاني صغير",
          music=_m, credit=_c, lines=lines(
    ("E", "الأرض ليها قمر واحد بس… مش كده؟"),
    ("P", "معظم الوقت آه… لكن أحيانًا بيعدّي صخر صغيّر قريب."),
    ("P", "جاذبية الأرض بتمسكه فترة… يلفّ معانا كأنه قمر."),
    ("E", "يعني بيبقى عندنا قمرين لفترة؟!"),
    ("P", "لفترة قصيّرة… وبعدين يسيبنا ويكمّل طريقه."),
    ("E", "يبقى للأرض ضيف… بيزورها وبيمشي!"),
))
HEADER = "الأرض أحيانًا بتمسك قمر تاني صغير"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الأرض أحيانًا بتمسك قمر تاني صغير! 🌑\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "الأرض أحيانًا بتمسك قمر تاني صغير… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الأرض ليها قمر", "الأرض"), props=[P("1f311", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("23f3", w="الوقت", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="spin"), P("1f315", w="قمر", x=720, y=740, size=210, anim="spin")], labels=[("يلفّ معانا كأنه قمر", "يلفّ", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("عندنا قمرين لفترة", "يعني"), props=[P("1f315", w="قمرين", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f311", w=0, x=540, y=720, size=250, anim="bob")], labels=[("وبعدين يسيبنا ويكمّل طريقه", "وبعدين", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بيزورها وبيمشي", "يبقى"), confetti="يبقى", props=[P("1f30d", w="للأرض", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
