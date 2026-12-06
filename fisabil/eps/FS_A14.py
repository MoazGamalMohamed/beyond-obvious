# -*- coding: utf-8 -*-
"""FS-A14 — راس في شعاع بروتونات؟ (Set A, true story). Facts: 1978, Soviet scientist Anatoli Bugorski leaned into
the U-70 synchrotron's proton beam while checking faulty equipment. He saw a flash 'brighter than a thousand
suns', felt no pain, survived, completed his PhD; the left side of his face became paralysed and he lost most
hearing in the left ear."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A14", kind="لو", title="واحد دخّل راسه في شعاع بروتونات… وعاش 😳",
          hook="راس في شعاع بروتونات؟", music=_m, credit=_c, lines=lines(
    ("E", "حد حط راسه قدام شعاع بروتونات بجد؟!"),
    ("P", "آه… عالم روسي سنة تمانية وسبعين، كان بيصلّح جهاز وماخدش باله."),
    ("P", "الشعاع عدّى من راسه… وشاف نور أقوى من ألف شمس."),
    ("E", "ومات؟"),
    ("P", "لأ! عاش وكمّل الدكتوراه… بس نص وشه وقف."),
    ("E", "استنى… بروتونات؟ يعني إنت السبب؟!"),
))
HEADER = "راس في شعاع بروتونات؟"
TAIL = 1.6
CAPTION = "عالم دخّل راسه في شعاع بروتونات بالغلط… وده اللي حصل 😳\n#فى_سبيل_العلم #قصة_حقيقية #فيزياء #علوم"
PIN = "بروتون بريء ولا متهم؟ 😂⚛️"
BEATS = [
    dict(shot="hook", who="E", mood="shock", sticker=("بجد؟!", "بجد"),
         props=[P("26a1", w="شعاع", x=820, y=520, size=220, anim="shake")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f9d1_200d_1f52c", w="عالم", x=420, y=680, size=300, anim="bob"),
         P("1f527", w="بيصلّح", x=780, y=640, size=200, anim="shake")], number=("١٩٧٨", "تمانية", 540, 330, 130)),
    dict(shot="scene", bg="burst", who="P", props=[P("26a1", w="الشعاع", x=540, y=640, size=320, anim="pulse"),
         P("2600_fe0f", w="ألف", x=820, y=440, size=200, anim="spin")], labels=[("أقوى من ألف شمس", "ألف", 540, 300)]),
    dict(shot="react", who="E", mood="panic", bg="burst2", sticker=("ومات؟", "ومات"),
         props=[P("1f631", w=0, x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f393", w="الدكتوراه", x=360, y=640, size=260, anim="pop"),
         P("1fae4", w="وشه", x=760, y=660, size=240, anim="bob")], kick="عاش"),
    dict(shot="react", who="E", mood="angry", arms="point", bg="burst3", sticker=("إنت السبب؟!", "السبب"),
         props=[P("269b_fe0f", w="بروتونات", x=820, y=560, size=200, anim="spin")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
