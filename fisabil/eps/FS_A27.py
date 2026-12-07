# -*- coding: utf-8 -*-
"""FS-A27 — لو نطيت على القمر؟ (Set A, what if; Jan 2). Facts: lunar surface gravity 1.62 m/s^2, about 1/6 of
Earth's 9.81, so the same take-off speed carries you ~6x higher (h = v^2/2g) and keeps you in the air ~6x longer
(t = 2v/g): a 0.5 m jump becomes ~3 m and lands in slow motion."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A27", kind="لو", title="لو نطيت على القمر… هتوصل لفين؟ 🌕", hook="لو نطيت على القمر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أنا هنط على القمر… وأوصل للنجوم!"),
    ("P", "الجاذبية هناك أضعف ست مرات من هنا."),
    ("P", "يعني نطة نص متر هنا… هناك تلاتة متر!"),
    ("E", "تلاتة متر بس؟ ده أنا كنت ناوية أوصل للنجوم!"),
    ("P", "وهتنزلي براحة أوي… زي الحركة البطيئة."),
    ("E", "حركة بطيئة؟ يبقى هصور فيديو… محدش هيصدقه!"),
))
HEADER = "لو نطيت على القمر؟"
TAIL = 1.4
CAPTION = "لو نطيت على القمر بكل قوتك… هتوصل لفين؟ 🌕\n#فى_سبيل_العلم #لو #القمر #فضاء"
PIN = "لو عندك نطة على القمر… هتعمل بيها إيه؟ 🚀👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="up", sticker=("هنط!", "هنط"),
         props=[P("1f315", w=0, x=820, y=500, size=280, anim="bob"), P("2b50", w="للنجوم", x=250, y=480, size=170, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w="هنا", x=320, y=700, size=300, anim="spin"),
         P("1f315", w="هناك", x=780, y=700, size=200, anim="bob")], number=("÷ ٦", "أضعف", 540, 380, 140)),
    dict(shot="scene", bg="space", who="P", props=[P("1f9d1_200d_1f680", w="نطة", x=540, y=820, size=230, anim="fly")],
         labels=[("٠٫٥ م", "نص", 300, 780)], number=("٣ متر!", "تلاتة", 700, 380, 130), kick="تلاتة"),
    dict(shot="react", who="E", mood="angry", bg="burst2", sticker=("بس؟!", "بس"),
         props=[P("1f31f", w="للنجوم", x=820, y=520, size=200, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f9d1_200d_1f680", w="وهتنزلي", x=540, y=600, size=260, anim="drop")],
         labels=[("حركة بطيئة", "البطيئة", 540, 360)]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("محدش هيصدق!", "محدش"),
         props=[P("1f3a5", w="فيديو", x=820, y=560, size=210, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
