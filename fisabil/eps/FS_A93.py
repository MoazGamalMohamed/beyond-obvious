# -*- coding: utf-8 -*-
"""FS-A93 — الأهرامات مبنية من أصداف بحر! 🐚 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A93", kind="معلومة", title="الأهرامات مبنية من أصداف بحر! 🐚", hook="الأهرامات مبنية من أصداف بحر",
          music=_m, credit=_c, lines=lines(
    ("E", "حجر الهرم ده صخر عادي… صح؟"),
    ("P", "لو بصيتي قريب… هتلاقي جوه الحجر حاجات مدورة صغيرة زي العملة."),
    ("P", "دي أصداف كائنات بحرية عاشت من حوالي خمسين مليون سنة."),
    ("E", "يعني الجيزة كانت بحر؟"),
    ("P", "كانت تحت البحر… والأصداف اتكوّمت واتحوّلت صخر جيري."),
    ("E", "يعني الفراعنة بنوا الأهرامات من بحر قديم!"),
))
HEADER = "الأهرامات مبنية من أصداف بحر"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الأهرامات مبنية من أصداف بحر! 🐚\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "الأهرامات مبنية من أصداف بحر… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("حجر الهرم ده", "حجر"), props=[P("1f41a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f41a", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="خمسين", number=("خمسين مليون سنة", "خمسين", 540, 380, 120), props=[P("1f41a", w="أصداف", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الجيزة كانت بحر", "يعني"), props=[P("1f30a", w="بحر", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30a", w="البحر", x=380, y=720, size=230, anim="bob"), P("1f41a", w="والأصداف", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بحر قديم", "يعني"), confetti="يعني", props=[P("1f3db_fe0f", w="الأهرامات", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
