# -*- coding: utf-8 -*-
"""FS-A53 — لو الاحتكاك اختفى فجأة؟ (Set A; Jan 28). Facts: friction is what lets shoes push on the ground, keeps knots tied,
holds nails and screws in wood and keeps objects in place; without it you could not walk, knots and laces would slip
loose, nails would slide out, and everything would slide to the lowest point."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A53", kind="لو", title="لو الاحتكاك اختفى فجأة؟ 👟", hook="لو الاحتكاك اختفى؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو الاحتكاك اختفى فجأة… هنتزحلق كلنا على الأرض!"),
    ("P", "مش هتقدري تمشي… رجلِك هتتزحلق مع كل خطوة!"),
    ("P", "وأي فيونكة هتتفك لوحدها… والمسامير هتخرج من الحيطان!"),
    ("E", "طب مش مشكلة… هقعد مكاني ومش هتحرك!"),
    ("P", "حتى الكرسي هيتزحلق… وكل حاجة هتجري لأوطى مكان!"),
    ("E", "يعني الدنيا كلها زحليقة؟! أنا موافقة!"),
))
HEADER = "لو الاحتكاك اختفى؟"
TAIL = 1.4
CAPTION = "لو الاحتكاك اختفى من الدنيا لحظة واحدة… هيحصل إيه؟ 👟🧊\n#فى_سبيل_العلم #لو #فيزيا #احتكاك"
PIN = "إيه أول حاجة هتقع في بيتك لو الاحتكاك اختفى؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("هنتزحلق!", "هنتزحلق"),
         props=[P("1f427", w=0, x=820, y=500, size=240, anim="swing"), P("1f9ca", w="الأرض", x=250, y=560, size=200, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f45f", w="رجلِك", x=540, y=720, size=280, anim="swing")],
         labels=[("مش هتقدري تمشي!", "تمشي", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f380", w="فيونكة", x=360, y=720, size=240, anim="spin"),
         P("1f529", w="والمسامير", x=780, y=720, size=230, anim="drop")], kick="هتخرج"),
    dict(shot="react", who="E", mood="smug", arms="hips", bg="burst2", sticker=("مش هتحرك!", "هتحرك"),
         props=[P("1fa91", w="مكاني", x=820, y=560, size=220, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1fa91", w="الكرسي", x=380, y=720, size=240, anim="swing"),
         P("2b07_fe0f", w="لأوطى", x=780, y=720, size=220, anim="drop")], labels=[("كله بيتزحلق!", "هيتزحلق", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("الدنيا زحليقة!", "زحليقة"),
         props=[P("1f6dd", w="زحليقة", x=820, y=560, size=230, anim="bob")], confetti="موافقة", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
