# -*- coding: utf-8 -*-
"""FS-B28 — البقعة العمياء (Set B, viewer self-experiment; Jan 3). Facts: where the optic nerve leaves the retina
(optic disc) there are no photoreceptors, so each eye has a blind spot ~15 deg to the temporal side of fixation.
Close the left eye, fix the "+" with the right eye, move the screen closer: the dot on the right vanishes. The brain
fills the gap from the surroundings ("perceptual filling-in"), so we never notice a hole."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B28", kind="جرّب", title="في حتة في عينك مابتشوفش… وإنت مش واخد بالك 👁️", hook="عينك فيها خرم!",
          music=_m, credit=_c, lines=lines(
    ("E", "غمّض عينك الشمال… وبص على علامة الزائد بالعين التانية."),
    ("E", "قرّب الموبايل من وشك بالراحة… فين النقطة؟!"),
    ("P", "كل عين فيها حتة مابتشوفش… اسمها البقعة العمياء."),
    ("P", "في الحتة دي العصب بيخرج من العين… ومفيش هناك أي خلايا شايفة."),
    ("E", "طب ليه أنا مش شايفة خرم في الدنيا؟"),
    ("P", "عشان المخ بيرسم مكانه… وبيضحك علينا كلنا!"),
))
HEADER = "عينك فيها خرم!"
TAIL = 1.4
CAPTION = "غمّض عينك الشمال وبص على الـ + وقرّب الموبايل… النقطة راحت فين؟ 👁️\n#فى_سبيل_العلم #جرّب #العين #المخ"
PIN = "النقطة اختفت معاك على بعد قد إيه من الشاشة؟ 👇"
BEATS = [
    dict(shot="scene", bg="sky", who="E", props=[P("1f441_fe0f", w=0, x=820, y=420, size=200, anim="pulse"),
         P("2795", w="علامة", x=300, y=760, size=150, anim="pop"), P("1f534", w="علامة", x=800, y=760, size=110, anim="pop")]),
    dict(shot="scene", bg="sky", who="E", props=[P("1f4f1", w="قرّب", x=820, y=420, size=200, anim="grow"),
         P("2795", w=0, x=300, y=760, size=150, anim="pop")], arrow=("النقطة", 800, 760, 980, 1060)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f441_fe0f", w="عين", x=540, y=700, size=380, anim="pop")],
         labels=[("البقعة العمياء", "البقعة", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f441_fe0f", w=0, x=360, y=720, size=280, anim="bob"),
         P("1f573_fe0f", w="ومفيش", x=780, y=740, size=240, anim="grow")], arrow=("العصب", 420, 640, 160, 960)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("فين الخرم؟", "خرم"),
         props=[P("1f9d0", w="شايفة", x=820, y=560, size=210, anim="bob")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f9e0", w="المخ", x=380, y=720, size=300, anim="pulse"),
         P("1f3a8", w="بيرسم", x=780, y=720, size=260, anim="swing")], labels=[("بيرسم مكانه!", "مكانه", 540, 380)],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
