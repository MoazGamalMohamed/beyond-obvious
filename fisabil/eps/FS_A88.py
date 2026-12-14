# -*- coding: utf-8 -*-
"""FS-A88 — البرق بيضرب الأرض أربعين مرة كل ثانية ⚡ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A88", kind="معلومة", title="البرق بيضرب الأرض أربعين مرة كل ثانية ⚡", hook="البرق بيضرب الأرض أربعين مرة!",
          music=_m, credit=_c, lines=lines(
    ("E", "البرق نادر… مش كل يوم يعني!"),
    ("P", "في الدنيا كلها البرق بيضرب حوالي أربعين لخمسين مرة كل ثانية!"),
    ("P", "يعني ملايين المرات كل يوم… ومعظمها فوق اليابسة مش البحر."),
    ("E", "طب وأنا ليه مش شايفاه؟"),
    ("P", "عشان الأرض كبيرة… وأكتر الأماكن اللي فيها برق بعيدة عننا."),
    ("E", "يعني إحنا محظوظين… البرق مش بيحب مصر!"),
))
HEADER = "البرق بيضرب الأرض أربعين مرة!"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "البرق بيضرب الأرض أربعين مرة كل ثانية ⚡\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "البرق بيضرب الأرض أربعين مرة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("البرق نادر", "البرق"), props=[P("26a1", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="أربعين", number=("أربعين لخمسين مرة", "أربعين", 540, 380, 120), props=[P("26a1", w="البرق", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30a", w="البحر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ليه مش شايفاه", "طب"), props=[P("26a1", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="bob"), P("26a1", w="برق", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مش بيحب مصر", "يعني"), confetti="يعني", props=[P("26a1", w="البرق", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
