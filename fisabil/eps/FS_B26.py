# -*- coding: utf-8 -*-
"""FS-B26 — لف رجلك وارسم ٦ (Set B, viewer self-experiment; Jan 1). Facts: circle your right foot clockwise, then
draw a "6" in the air with your right hand: the foot reverses. Drawing a 6 is a counter-clockwise movement, and the
brain strongly couples the rhythm/direction of limbs on the same side (same hemisphere), so the foot follows the hand
(classic limb-coupling demonstration; Kelso; Swinnen 2002)."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B26", kind="جرّب", title="لف رجلك ودوّر… وارسم ٦ بإيدك. جرّب! 🦶", hook="رجلك هتعصاك!",
          music=_m, credit=_c, lines=lines(
    ("E", "اقعد، ولف رجلك اليمين في دواير… مع عقارب الساعة."),
    ("E", "ودلوقتي بإيدك اليمين… ارسم ستة في الهوا!"),
    ("E", "إيه ده؟! رجلي غيرت اتجاهها لوحدها!"),
    ("P", "مخك بيحب الإيد والرجل اللي في نَفْس الناحية يتحركوا مع بعض."),
    ("P", "والستة بتترسم عكس عقارب الساعة… فرجلك بتمشي ورا إيدك!"),
    ("E", "طب هجربها تاني… المرة دي هتنجح!"),
))
HEADER = "رجلك هتعصاك!"
TAIL = 1.4
CAPTION = "جرّب دلوقتي: لف رجلك اليمين وارسم ٦ بإيدك اليمين… رجلك هتعمل إيه؟ 🦶\n#فى_سبيل_العلم #جرّب #المخ #تجربة"
PIN = "حد قدر يخلّي رجله تكمّل لفّ؟ قولنا 👇😂"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("لف رجلك!", "ولف"),
         props=[P("1f9b6", w=0, x=820, y=560, size=240, anim="spin"), P("1f504", w="عقارب", x=250, y=520, size=180, anim="spin")]),
    dict(shot="scene", bg="sky", who="E", props=[P("270d_fe0f", w="ارسم", x=760, y=680, size=260, anim="swing")],
         number=("٦", "ستة", 420, 560, 260)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("لوحدها!", "لوحدها"),
         props=[P("1f9b6", w="رجلي", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w="مخك", x=540, y=640, size=320, anim="pulse"),
         P("270b", w="الإيد", x=320, y=900, size=200, anim="pop"), P("1f9b6", w="والرجل", x=760, y=900, size=200, anim="pop")],
         labels=[("نَفْس الناحية", "الناحية", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f501", w="عكس", x=380, y=720, size=280, anim="spin"),
         P("1f9b6", w="فرجلك", x=780, y=740, size=230, anim="spin")], number=("٦", "والستة", 540, 400, 200)),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("المرة دي!", "المرة"),
         props=[P("1f624", w="هتنجح", x=820, y=560, size=210, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
