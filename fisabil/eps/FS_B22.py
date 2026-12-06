# -*- coding: utf-8 -*-
"""FS-B22 — ليه ودانك بتتسد في الطيارة؟ (Set B). Facts: as cabin pressure changes, the air behind the eardrum
lags behind, so the drum bulges and hearing feels blocked. Swallowing, yawning or chewing opens the Eustachian
tube (middle ear to throat) and equalises the pressure ('pop')."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B22", kind="ليه", title="ليه ودانك بتتسد في الطيارة؟ وإزاي تفتحها؟ ✈️",
          hook="ليه ودانك بتتسد في الطيارة؟", music=_m, credit=_c, lines=lines(
    ("E", "ودني اتسدت في الطيارة!"),
    ("P", "الضغط برّه ودنك نزل… وجوه ودنك لسه زي ما هو."),
    ("P", "فالطبلة بتتنفخ لبرّه زي البالونة."),
    ("E", "طب أعمل إيه؟"),
    ("P", "ابلع ريقك وامضغ لبانة… فالأنبوبة اللي بين ودنك وزورك تتفتح، والضغط يتساوى."),
    ("E", "يعني اللبانة في الطيارة… مش رفاهية!"),
))
HEADER = "ليه ودانك بتتسد في الطيارة؟"
TAIL = 1.4
CAPTION = "ودانك بتتسد في الطيارة؟ ده السبب… والحل في بقك ✈️\n#فى_سبيل_العلم #هل_تعلم #علوم #جسم_الإنسان"
PIN = "إيه أكتر حاجة بتضايقك في الطيارة؟ ✈️👇"
BEATS = [
    dict(shot="hook", who="E", mood="hold", sticker=("ودني اتسدت!", "اتسدت"),
         props=[P("2708_fe0f", w="الطيارة", x=820, y=520, size=220, anim="fly"), P("1f442", w="ودني", x=280, y=580, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2708_fe0f", w="الضغط", x=380, y=560, size=220, anim="fly"),
         P("1f442", w="ودنك", x=760, y=680, size=280, anim="pulse")], labels=[("الضغط نزل", "نزل", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f941", w="فالطبلة", x=380, y=680, size=300, anim="squash"), P("1f388", w="البالونة", x=780, y=620, size=240, anim="pop")],
         labels=[("بتتنفخ لبرّه", "بتتنفخ", 540, 360)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أعمل إيه؟", "أعمل"),
         props=[P("1f914", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f62e", w="ابلع", x=320, y=640, size=210, anim="pop"), P("1f36c", w="لبانة", x=760, y=640, size=210, anim="pop")],
         labels=[("الضغط يتساوى", "يتساوى", 540, 360)]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("مش رفاهية!", "رفاهية"),
         props=[P("1f36c", w="اللبانة", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
