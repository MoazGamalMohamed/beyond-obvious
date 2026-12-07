# -*- coding: utf-8 -*-
"""FS-B51 — ليه حواجبك مابتطولش؟ (Set B; Jan 26). Facts: every hair has its own growth phase (anagen) then rests and falls; on
the scalp it lasts 2-7 years, on the eyebrows only about 1-2 months, so brows stop at a short length."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B51", kind="ليه", title="ليه حواجبك مابتطولش زي شَعْرك؟ 🤨", hook="ليه حواجبك مابتطولش؟",
          music=_m, credit=_c, lines=lines(
    ("E", "ليه شَعْري بيطول… وحواجبي واقفة مكانها؟"),
    ("P", "كل شعرة ليها ميعاد… بتطول فيه وبعدين بتقع."),
    ("P", "شعرة الراس بتطول سنين… لكن شعرة الحاجب بتطول شهرين بس!"),
    ("E", "يعني مستحيل أعمل لحواجبي ضفيرة؟"),
    ("P", "ودي حاجة حلوة… وإلا كنا هنقصها كل يوم!"),
    ("E", "يا خبر… تخيل حواجب طويلة نلمها بتوكة!"),
))
HEADER = "ليه حواجبك مابتطولش؟"
TAIL = 1.4
CAPTION = "شعرك بيطول لحد كتفك… وحواجبك واقفة مكانها؟ السر في ميعاد كل شعرة 🤨\n#فى_سبيل_العلم #ليه #جسمك #شعر"
PIN = "تخيل لو حواجبك بتطول زي شعرك… هتعمل فيها إيه؟ 🤨👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="hips", sticker=("والحواجب؟", "وحواجبي"),
         props=[P("1f487", w=0, x=820, y=500, size=240, anim="bob"), P("1f928", w="وحواجبي", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("23f3", w="ميعاد", x=540, y=720, size=280, anim="spin")],
         labels=[("لكل شعرة ميعاد", "ميعاد", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f487", w="الراس", x=380, y=720, size=250, anim="bob"),
         P("1f928", w="الحاجب", x=780, y=720, size=230, anim="pop")], number=("شهرين بس!", "شهرين", 540, 380, 130), kick="شهرين"),
    dict(shot="react", who="E", mood="cry", bg="burst2", sticker=("مفيش ضفيرة؟!", "ضفيرة"),
         props=[P("1f380", w="ضفيرة", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2702_fe0f", w="هنقصها", x=540, y=720, size=280, anim="shake")],
         labels=[("كل يوم؟!", "يوم", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("حواجب بتوكة!", "بتوكة"),
         props=[P("1f380", w="بتوكة", x=820, y=560, size=220, anim="bob"), P("1f928", w="حواجب", x=250, y=560, size=190, anim="pop")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
