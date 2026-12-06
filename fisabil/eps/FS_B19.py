# -*- coding: utf-8 -*-
"""FS-B19 — ليه بتصحى قبل المنبه بدقيقة؟ (Set B). Facts: the body clock times waking; the stress-hormone axis
(ACTH -> cortisol) rises before habitual wake time. Born et al. (Nature, 1999): sleepers told they would be woken
early showed an ACTH rise (the hormone that drives cortisol) about an hour before the expected time, i.e. the body prepared
on its own; hence L4 says "their body beat it by an hour", not "cortisol"."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B19", kind="ليه", title="ليه بتصحى قبل المنبه بدقيقة؟ ⏰",
          hook="ليه بتصحى قبل المنبه؟", music=_m, credit=_c, lines=lines(
    ("E", "بصحى قبل المنبه بدقيقة… كل يوم!"),
    ("P", "جسمك فيه ساعة… حافظة ميعادك كل يوم."),
    ("P", "وإنت لسه نايم، بيطلع هرمون اسمه الكورتيزول… يجهز جسمك."),
    ("E", "طب جسمي عرف الساعة كام؟!"),
    ("P", "في تجربة، ناس عرفوا إن المنبه هيرن بدري… فجسمهم سبقه بساعة!"),
    ("E", "يعني جسمي عنده منبه… وأنا دافعة فلوس في المنبه ده؟!"),
))
HEADER = "ليه بتصحى قبل المنبه؟"
TAIL = 1.4
CAPTION = "بتصحى قبل المنبه بدقيقة؟ جسمك عنده منبه خاص بيه ⏰\n#فى_سبيل_العلم #هل_تعلم #علوم #النوم"
PIN = "بيحصلك إنك تصحى قبل المنبه؟ ⏰👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", sticker=("قبل المنبه!", "المنبه"),
         props=[P("23f0", w="المنبه", x=820, y=540, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f570_fe0f", w="ساعة", x=560, y=680, size=320, anim="pulse")],
         labels=[("ساعة جوّاك", "ساعة", 540, 330)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ea", w="هرمون", x=380, y=660, size=220, anim="pop"),
         P("1f305", w="يجهز", x=780, y=660, size=240, anim="grow")], labels=[("كورتيزول", "الكورتيزول", 540, 360)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("عرف الساعة؟", "الساعة"),
         props=[P("1f914", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f634", w="بدري", x=380, y=680, size=240, anim="bob"),
         P("23f0", w="سبقه", x=780, y=660, size=220, anim="shake")], labels=[("قبلها بساعة", "بساعة", 540, 360)]),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("دافعة فلوس!", "فلوس"),
         props=[P("1f4b8", w="فلوس", x=820, y=560, size=200, anim="fly")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
