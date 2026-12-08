# -*- coding: utf-8 -*-
"""FS-B35 — دخلت الأوضة ونسيت جاي ليه؟ (Set B; Jan 10). Facts: Radvansky et al. 2011 (QJEP): walking through a doorway
while carrying a task makes people forget more than walking the same distance within one room (an "event
boundary" closes the previous episode); going back to the first room helps recall (context reinstatement)."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B35", kind="ليه", title="دخلت الأوضة ونسيت إنت جاي ليه؟ الباب هو السبب 🚪", hook="نسيت إنت جاي ليه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "دخلت المطبخ… ونسيت أنا جاية ليه!"),
    ("P", "متزعليش… الباب هو اللي عملها!"),
    ("P", "لما بِتْعَدِّي من باب، المخ بيقفل المشهد اللي فات… ويفتح صفحة جديدة."),
    ("E", "يعني الباب ده بيمسح الذاكرة؟!"),
    ("P", "مش بيمسحها… بس ارجعي للأوضة اللي كنتي فيها، وهتفتكري على طول!"),
    ("E", "أيوه! كنت جاية أشرب مَيَّة!"),
))
HEADER = "نسيت إنت جاي ليه؟"
TAIL = 1.4
CAPTION = "دخلت المطبخ ونسيت إنت داخل ليه؟ العيب مش فيك… العيب في الباب 🚪\n#فى_سبيل_العلم #ليه #المخ #الذاكرة"
PIN = "آخر مرة دخلت أوضة ونسيت جاي ليه كانت إمتى؟ 😅👇"
BEATS = [
    dict(shot="hook", who="E", mood="dizzy", arms="up", sticker=("جاية ليه؟!", "جاية"),
         props=[P("1f373", w=0, x=820, y=520, size=230, anim="bob"), P("1f914", w="ونسيت", x=250, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6aa", w="الباب", x=540, y=720, size=360, anim="swing")],
         labels=[("الباب السبب!", "الباب", 540, 360)], kick="عملها"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6aa", w="باب", x=360, y=720, size=280, anim="swing"),
         P("1f4c4", w="صفحة", x=780, y=720, size=250, anim="fly")], labels=[("صفحة جديدة", "جديدة", 560, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("بيمسح الذاكرة؟!", "بيمسح"),
         props=[P("1f9e0", w="الذاكرة", x=820, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6aa", w="ارجعي", x=360, y=720, size=260, anim="swing"),
         P("1f4a1", w="وهتفتكري", x=780, y=660, size=250, anim="pulse")], arrow=("للأوضة", 300, 640, 620, 900)),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("افتكرت!", "أيوه"),
         props=[P("1f4a7", w="مَيَّة", x=820, y=560, size=210, anim="drop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
