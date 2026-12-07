# -*- coding: utf-8 -*-
"""FS-B53 — غمّض عينك والمس مناخيرك (Set B; Jan 28). Facts: proprioception, often called a "sixth sense": sensors in muscles
and tendons (muscle spindles, Golgi tendon organs) tell the brain where every body part is without looking; doctors
use the finger-to-nose test to check the cerebellum."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B53", kind="ليه", title="غمّض عينك والمس مناخيرك… إزاي عرفت مكانها؟ 👃", hook="غمّض والمس مناخيرك",
          music=_m, credit=_c, lines=lines(
    ("E", "غمضت عيني ولمست مناخيري… من أول مرة!"),
    ("P", "دي حاسة سادسة اسمها الحس العميق… وكلنا عندنا منها!"),
    ("P", "العضلات فيها حساسات صغيرة… بتقول للمخ مكان كل حتة بالظبط!"),
    ("E", "عشان كده بعرف آكل في الضلمة؟"),
    ("P", "والدكاترة بيستخدموا الحركة دي… عشان يكشفوا على المخ!"),
    ("E", "يبقى مخي عدّى الكشف… من أول مرة!"),
))
HEADER = "غمّض والمس مناخيرك"
TAIL = 1.4
CAPTION = "غمض عينك دلوقتي والمس مناخيرك… نجحت؟ يبقى عندك حاسة سادسة 👃\n#فى_سبيل_العلم #ليه #جسمك #جرب"
PIN = "جرّب وقولنا: لمستها من أول مرة؟ 👃👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("من أول مرة!", "أول"),
         props=[P("1f60c", w=0, x=820, y=500, size=240, anim="bob"), P("1f443", w="مناخيري", x=250, y=560, size=200, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w="حاسة", x=540, y=720, size=280, anim="pulse")],
         labels=[("الحاسة السادسة", "سادسة", 540, 380)], kick="سادسة"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4aa", w="العضلات", x=380, y=720, size=250, anim="pulse"),
         P("1f9e0", w="للمخ", x=780, y=720, size=230, anim="pop")], arrow=("بتقول", 700, 720, 470, 720)),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst2", sticker=("آكل في الضلمة!", "الضلمة"),
         props=[P("1f311", w="الضلمة", x=820, y=560, size=220, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f468_200d_2695_fe0f", w="والدكاترة", x=380, y=720, size=250, anim="bob"),
         P("1f443", w="الحركة", x=780, y=720, size=220, anim="pulse")], labels=[("كشف المخ", "يكشفوا", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("عدّيت الكشف!", "عدّى"),
         props=[P("2705", w="الكشف", x=820, y=560, size=220, anim="pop")], confetti="أول", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
