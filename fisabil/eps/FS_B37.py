# -*- coding: utf-8 -*-
"""FS-B37 — وجع الدماغ من الآيس كريم (Set B; Jan 12). Facts: "brain freeze" (sphenopalatine ganglioneuralgia): cold on
the palate makes blood vessels constrict then rapidly dilate; the trigeminal nerve reports it as forehead pain.
Pressing the warm tongue to the roof of the mouth rewarms it and ends it fast."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B37", kind="ليه", title="الآيس كريم وجّع دماغك؟ في حل في لحظة 🍦", hook="وجع الآيس كريم؟",
          music=_m, credit=_c, lines=lines(
    ("E", "آه يا دماغي! الآيس كريم ده كان غلطة!"),
    ("P", "البرد لمس سقف بُقِك… فالعروق اتقفلت واتفتحت مرة واحدة."),
    ("P", "والمخ بيفهمها غلط… كأنه وجع في الدماغ."),
    ("E", "طب أعمل إيه؟ مش قادرة!"),
    ("P", "حطي لسانِك على سقف بُقِك… هيدفيه بسرعة."),
    ("E", "يا سلام! الوجع راح… هات الآيس كريم بقى!"),
))
HEADER = "وجع الآيس كريم؟"
TAIL = 1.4
CAPTION = "أكلت آيس كريم بسرعة ودماغك وجعتك؟ ده السبب… والحل في لحظة 🍦\n#فى_سبيل_العلم #ليه #جسمك #آيس_كريم"
PIN = "جرّبت الحل ده قبل كده؟ ولا هتجربه أول مرة؟ 🍦👇"
BEATS = [
    dict(shot="hook", who="E", mood="cry", arms="up", sticker=("آه يا دماغي!", "دماغي"),
         props=[P("1f366", w=0, x=820, y=500, size=240, anim="shake"), P("1f635", w="غلطة", x=250, y=560, size=200, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ca", w="البرد", x=380, y=720, size=250, anim="pop"),
         P("1f444", w="سقف", x=780, y=720, size=250, anim="pulse")], labels=[("قفلت وفتحت", "اتقفلت", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w="والمخ", x=540, y=700, size=340, anim="shake")],
         labels=[("فهمها غلط!", "غلط", 540, 360)]),
    dict(shot="react", who="E", mood="cry", bg="burst2", sticker=("مش قادرة!", "قادرة"),
         props=[P("1f976", w="أعمل", x=820, y=560, size=210, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f445", w="لسانِك", x=540, y=720, size=320, anim="pop")],
         arrow=("سقف", 540, 520, 820, 880), labels=[("لسانك على سقف بقك", "حطي", 540, 340)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("راح!", "راح"),
         props=[P("1f366", w="الآيس", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
