# -*- coding: utf-8 -*-
"""FS-A21 — لو رميت عملة من فوق أطول برج؟ (Set A, myth-buster). Facts: a light flat coin tumbles; air drag caps
its speed (terminal velocity of a US penny ~40-80 km/h) within a few tens of metres, so dropped from a skyscraper
it stings but does not kill (MythBusters, 2003)."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A21", kind="لو", title="لو رميت عملة من فوق أطول برج في الدنيا… هتعوّر حد؟ 🪙",
          hook="لو رميت عملة من فوق برج؟", music=_m, credit=_c, lines=lines(
    ("E", "لو رميت جنيه من فوق أطول برج في الدنيا… هيقتل حد؟"),
    ("P", "لأ… هيخبط زي القرصة."),
    ("E", "إزاي؟! ده نازل من فوق خالص!"),
    ("P", "الهوا بيمسكه… والجنيه بيتقلب ويهدّي، فمبيوصلش لسرعة كبيرة."),
    ("P", "بعد كام متر بس… بيوصل لآخر سرعة عنده، ويفضل عليها."),
    ("E", "يعني الخطر الحقيقي… إني أضيّع الجنيه!"),
))
HEADER = "لو رميت عملة من فوق برج؟"
TAIL = 1.4
CAPTION = "عملة واقعة من فوق أطول برج في الدنيا… ممكن تقتل حد؟ 🪙\n#فى_سبيل_العلم #خرافات #فيزياء #علوم"
PIN = "كنت مصدّق الخرافة دي؟ 🪙👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", sticker=("من فوق البرج!", "برج"),
         props=[P("1f3d9_fe0f", w="برج", x=820, y=560, size=260, anim="pop"), P("1fa99", w="جنيه", x=280, y=520, size=180, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1fa99", w=0, x=540, y=600, size=200, anim="drop"),
         P("1f915", w="القرصة", x=780, y=820, size=200, anim="pop")], labels=[("زي القرصة", "القرصة", 540, 330)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("من فوق خالص!", "خالص"),
         props=[P("1f3d9_fe0f", w=0, x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4a8", w="الهوا", x=360, y=760, size=220, anim="fly"),
         P("1fa99", w="بيتقلب", x=700, y=600, size=200, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1fa99", w=0, x=560, y=640, size=200, anim="drop"),
         P("23f1_fe0f", w="لآخر", x=820, y=440, size=180, anim="shake")], labels=[("آخر سرعة", "لآخر", 540, 330)]),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("أضيّع الجنيه!", "أضيّع"),
         props=[P("1fa99", w="الجنيه", x=820, y=560, size=180, anim="spin")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
