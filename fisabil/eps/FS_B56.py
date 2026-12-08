# -*- coding: utf-8 -*-
"""FS-B56 — صوت الضافر على السبورة (Set B; Jan 31). Facts (Reuter & Oehler 2011, Acoustical Society of America; Kumar et al.
2012, J Neurosci): the most unpleasant part of the sound lies around 2,000-4,000 Hz, the range the ear canal amplifies
most and close to human screams; listeners rated it worse when told it was a chalkboard."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B56", kind="ليه", title="صوت الضافر على السبورة… بيقشعرك ليه؟ 😖", hook="صوت الضافر على السبورة",
          music=_m, credit=_c, lines=lines(
    ("E", "إيه ده؟! حد بيخربش على السبورة!"),
    ("P", "ودنِك بتعلّي الصوت ده بالذات!"),
    ("P", "ده زي الصريخ… فمخِك بيحس بخطر!"),
    ("E", "يعني مخي فاكر إنها صرخة؟"),
    ("P", "وفي تجربة… مجرد اسم السبورة خلّى الصوت أوحش!"),
    ("E", "خلاص… أنا هسد ودني وأنا في الفصل!"),
))
HEADER = "صوت الضافر على السبورة"
TAIL = 1.4
CAPTION = "صوت الضافر على السبورة بيقشعر جسمك كله؟ ودنك هي السبب 😖\n#فى_سبيل_العلم #ليه #ودن #صوت"
PIN = "إيه أكتر صوت بيضايقك في الدنيا؟ 😖👇"
BEATS = [
    dict(shot="hook", who="E", mood="angry", arms="up", sticker=("السبورة!", "السبورة"),
         props=[P("1f616", w=0, x=820, y=500, size=240, anim="shake"), P("1f3eb", w="السبورة", x=250, y=560, size=210, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f442", w="ودنِك", x=540, y=720, size=300, anim="pulse")],
         labels=[("ودنك بتعلّيه!", "بتعلّي", 540, 380)]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f631", w="الصريخ", x=380, y=720, size=240, anim="shake"),
         P("1f9e0", w="فمخِك", x=780, y=720, size=240, anim="pulse")], labels=[("خطر!", "بخطر", 540, 380)], kick="بخطر"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("صرخة؟!", "صرخة"),
         props=[P("1f9e0", w="مخي", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f465", w="تجربة", x=380, y=720, size=240, anim="pop"),
         P("1f3eb", w="السبورة", x=780, y=720, size=240, anim="shake")], labels=[("أوحش!", "أوحش", 540, 380)]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("هسد ودني!", "هسد"),
         props=[P("1f442", w="ودني", x=820, y=560, size=220, anim="pop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
