# -*- coding: utf-8 -*-
"""FS-A03 — لو حفرت نفق في الأرض؟ (Set A, what if). Facts: Cairo's antipode is in the South Pacific. A straight
tunnel through a non-rotating Earth with no air = 'gravity train': one-way fall ~38-42 min, top speed at the
centre (~8 km/s for uniform density), then you rise to the far side and, with no drag, oscillate forever."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A03", kind="لو", title="لو نطيت في نفق معدّي من جوّه الأرض… هتوصل إمتى؟ 🕳️",
          hook="لو حفرت نفق في الأرض؟", music=_m, credit=_c, lines=lines(
    ("E", "هحفر نفق من هنا… لحد الناحية التانية من الأرض!"),
    ("P", "هتطلع فين؟ في نص المحيط الهادي."),
    ("E", "طب والوقعة هتاخد قد إيه؟"),
    ("P", "حوالي أربعين دقيقة… وهتعدّي من قلب الأرض على آخر سرعة."),
    ("P", "ولو مفيش هوا، هترجع تاني… وتفضل رايح جاي زي البندول."),
    ("E", "يعني هفضل رايحة جاية لآخر العمر؟!"),
))
HEADER = "لو حفرت نفق في الأرض؟"
TAIL = 1.4
CAPTION = "نطيت في نفق معدّي من جوّه الأرض… هتوصل إمتى؟ 🕳️\n#فى_سبيل_العلم #لو #علوم #فيزياء"
PIN = "لو النفق جاهز… تنط ولا لأ؟ 😅"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("نفق!", "نفق"),
         props=[P("26cf_fe0f", w=0, x=820, y=560, size=220, anim="shake"),
                P("1f573_fe0f", w="نفق", x=280, y=600, size=240, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=540, y=720, size=520, anim="spin"),
         P("1f30a", w="المحيط", x=780, y=1000, size=200, anim="bob")],
         arrow=("المحيط", 760, 940, 1000, 1220), labels=[("المحيط الهادي", "المحيط", 540, 330)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("قد إيه؟", "قد"),
         props=[P("23f0", w="قد", x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=540, y=760, size=560, anim="spin"),
         P("1f9cd", w="وهتعدّي", x=540, y=760, size=160, anim="drop")],
         number=("٤٠ دقيقة", "أربعين", 540, 330, 120), kick="سرعة"),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=540, y=760, size=560, anim="spin"),
         P("1f9cd", w="هترجع", x=540, y=760, size=150, anim="swing"),
         P("1f501", w="رايح", x=880, y=420, size=160, anim="spin")], labels=[("زي البندول", "البندول", 540, 300)]),
    dict(shot="react", who="E", mood="dizzy", bg="burst3", sticker=("لآخر العمر!", "لآخر"),
         props=[P("1f635_200d_1f4ab", w="رايحة", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
