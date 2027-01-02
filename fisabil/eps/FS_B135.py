# -*- coding: utf-8 -*-
"""FS-B135 — ليه المغناطيس بيشدّ الحديد بس؟ 🧲 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B135", kind="ليه", title="ليه المغناطيس بيشدّ الحديد بس؟ 🧲", hook="ليه المغناطيس بيشدّ الحديد بس؟",
          music=_m, credit=_c, lines=lines(
    ("E", "المغناطيس بيلزق في الحديد… ويسيب حاجات تانية! ليه؟"),
    ("P", "جوّه الحديد فيه مناطق صغيّرة شبه مغناطيسات مبعثرة."),
    ("P", "المغناطيس بيرصّها في اتجاه واحد… فتشدّ مع بعضها."),
    ("E", "يعني هو بيرتّب الحديد من جوّه؟"),
    ("P", "بالظبط… ومعادن تانية مفيهاش المناطق دي… فمبتتأثّرش."),
    ("E", "يبقى الحديد… عنده مغناطيس نايم جوّاه!"),
))
HEADER = "ليه المغناطيس بيشدّ الحديد بس؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه المغناطيس بيشدّ الحديد بس؟ 🧲\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #علوم #معلومة"
PIN = "خمّن الأول: ليه المغناطيس بيشدّ الحديد بس؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("المغناطيس بيلزق في", "المغناطيس"), props=[P("1f9f2", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f529", w="الحديد", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9f2", w=0, x=540, y=720, size=250, anim="bob")], labels=[("فتشدّ مع بعضها", "فتشدّ", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الحديد من جوّه", "يعني"), props=[P("1f529", w="الحديد", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f9f2", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مغناطيس نايم جوّاه", "يبقى"), confetti="يبقى", props=[P("1f529", w="الحديد", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
