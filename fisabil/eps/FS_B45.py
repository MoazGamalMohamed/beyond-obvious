# -*- coding: utf-8 -*-
"""FS-B45 — ليه بتدوخ بعد ما تلف؟ (Set B; Jan 20). Facts: the inner ear's three semicircular canals are filled with fluid
(endolymph); spinning sets it moving and after you stop it keeps swirling, so the brain still senses turning. Ballet
dancers "spot" a fixed point and train to damp the effect."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B45", kind="ليه", title="ليه بتدوخ بعد ما تلف حوالين نَفْسك؟ 😵‍💫", hook="ليه بتدوخ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "كل ما أَلِفّ حوالين نَفْسي… الدنيا كلها بتلف!"),
    ("P", "ودنِك فيها أنابيب صغيرة مليانة مَيَّة."),
    ("P", "لما بتلفي… المَيَّة دي بتلف معاكي، ولما تقفي بتكمل لف!"),
    ("E", "يعني مخي فاكر إني لسه بلف؟"),
    ("P", "عشان كده راقصين الباليه… بيبصوا على نقطة ثابتة!"),
    ("E", "خلاص… هبص على الحيطة وألف من الأول!"),
))
HEADER = "ليه بتدوخ؟"
TAIL = 1.4
CAPTION = "لفيت حوالين نفسك ودُخت؟ ده اللي بيحصل في ودنك 😵‍💫\n#فى_سبيل_العلم #ليه #جسمك #جرب"
PIN = "جرب تبص على نقطة واحدة وإنت بتلف… دخت أقل؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="dizzy", arms="up", sticker=("الدنيا بتلف!", "بتلف"),
         props=[P("1f635_200d_1f4ab", w=0, x=820, y=500, size=240, anim="spin"), P("1f300", w="أَلِفّ", x=250, y=560, size=200, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f442", w="ودنِك", x=380, y=720, size=260, anim="pop"),
         P("1f4a7", w="مَيَّة", x=780, y=720, size=220, anim="drop")], labels=[("أنابيب مَيَّة", "أنابيب", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f300", w="بتلفي", x=540, y=720, size=300, anim="spin")],
         labels=[("لسه بتلف!", "بتكمل", 540, 380)], kick="بتكمل"),
    dict(shot="react", who="E", mood="dizzy", bg="burst2", sticker=("مخي فاكر!", "فاكر"),
         props=[P("1f9e0", w="مخي", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1fa70", w="الباليه", x=380, y=720, size=250, anim="spin"),
         P("1f3af", w="نقطة", x=780, y=720, size=230, anim="pulse")], labels=[("بص على نقطة!", "نقطة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("من الأول!", "الأول"),
         props=[P("1f3af", w="الحيطة", x=820, y=560, size=220, anim="pulse"), P("1f300", w="وألف", x=250, y=560, size=200, anim="spin")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
