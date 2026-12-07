# -*- coding: utf-8 -*-
"""FS-A26 — لو قررت تعدّ لمليار؟ (Set A, what if; Jan 1). Facts: one number per second with no sleep, 10^9 s =
31.7 years (10^9 / 31,557,600 s per year), so ~32 years; numbers in the hundreds of millions take several seconds to
say aloud, so the real count takes far longer."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A26", kind="لو", title="لو قررت تعدّ لمليار… هتخلص إمتى؟ 🎆", hook="لو عدّيت لمليار؟",
          music=_m, credit=_c, lines=lines(
    ("E", "السنة الجديدة دي… هعدّ لمليار وبعدين أحتفل!"),
    ("P", "لو عدّيتي عدد في اللحظة، من غير ما تنامي أبدًا…"),
    ("P", "هتخلصي بعد اتنين وتلاتين سنة!"),
    ("E", "اتنين وتلاتين سنة؟! يعني هحتفل وأنا تيتة؟!"),
    ("P", "وده لو كل عدد بياخد لحظة واحدة بس… والأعداد الكبيرة طويلة أوي!"),
    ("E", "خلاص… هحتفل النهارده، والمليار السنة الجاية!"),
))
HEADER = "لو عدّيت لمليار؟"
TAIL = 1.4
CAPTION = "لو قررت تعدّ لمليار من غير ما تنام… هتخلص إمتى؟ 🎆\n#فى_سبيل_العلم #لو #سنة_جديدة #أرقام"
PIN = "خمّن قبل ما تتفرج: كام سنة عشان تعدّ لمليار؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("لمليار!", "لمليار"),
         props=[P("1f386", w=0, x=820, y=520, size=260, anim="pulse"), P("1f389", w="أحتفل", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="night", who="P", props=[P("23f1_fe0f", w="اللحظة", x=330, y=700, size=280, anim="shake"),
         P("1f634", w="تنامي", x=780, y=700, size=240, anim="bob")], number=("١ … ٢ … ٣ …", "عدد", 540, 380, 110)),
    dict(shot="scene", bg="burst", who="P", props=[P("1f4c5", w=0, x=540, y=720, size=360, anim="spin")],
         number=("٣٢ سنة", "اتنين", 540, 400, 150), kick="سنة"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("وأنا تيتة؟!", "تيتة"),
         props=[P("1f475", w="تيتة", x=820, y=560, size=240, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f635_200d_1f4ab", w="الكبيرة", x=780, y=700, size=240, anim="spin")],
         number=("٧٩٩٬٩٩٩٬٩٩٩", "والأعداد", 540, 400, 96), labels=[("طويلة أوي!", "طويلة", 330, 760)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("هحتفل النهارده!", "هحتفل"),
         props=[P("1f973", w="النهارده", x=820, y=560, size=220, anim="bob")], confetti="النهارده", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
