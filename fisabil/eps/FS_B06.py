# -*- coding: utf-8 -*-
"""FS-B06 — ليه بطنك بتعمل صوت؟ (Set B). Facts: borborygmi = gut muscles squeezing food, fluid and gas along
(peristalsis; between meals the 'migrating motor complex' sweeps the empty gut clean). An empty gut has little to
muffle the sound, so it is louder when you are hungry."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B06", kind="ليه", title="بطنك بتعمل صوت لما تجوع… بس مش عشان بتطلب أكل 🥁",
          hook="ليه بطنك بتعمل صوت؟", music=_m, credit=_c, lines=lines(
    ("E", "بطني عملت صوت… في نص الاجتماع!"),
    ("P", "دي مصارينك بتنضّف نَفْسَها."),
    ("P", "العضلات بتعصر الأكل والغاز… وبتزقّهم لقدام طول الوقت."),
    ("E", "طب ليه الصوت بيعلى وأنا جعانة؟"),
    ("P", "عشان البطن فاضية… مفيش أكل يكتم الصوت، فيطلع زي الطبلة."),
    ("E", "يعني بطني فرقة موسيقى… وأنا آخر واحدة تعرف؟!"),
))
HEADER = "ليه بطنك بتعمل صوت؟"
TAIL = 1.4
CAPTION = "بطنك بتعمل صوت لما تجوع… بس مش عشان بتطلب أكل 🥁\n#فى_سبيل_العلم #هل_تعلم #علوم #جسم_الإنسان"
PIN = "إيه أكتر موقف محرج بطنك عملت فيه صوت؟ 😂"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("في نص الاجتماع!", "الاجتماع"),
         props=[P("1f941", w="صوت", x=800, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9f9", w="بتنضّف", x=760, y=640, size=260, anim="shake")],
         labels=[("بتنضّف نَفْسَها", "بتنضّف", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f354", w="الأكل", x=320, y=640, size=200, anim="fly"),
         P("1f4a8", w="والغاز", x=560, y=640, size=180, anim="fly"),
         P("27a1_fe0f", w="لقدام", x=800, y=640, size=200, anim="pop")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("جعانة!", "جعانة"),
         props=[P("1f924", w="جعانة", x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f941", w="الطبلة", x=560, y=680, size=340, anim="squash")],
         labels=[("فاضية", "فاضية", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("فرقة موسيقى!", "فرقة"),
         props=[P("1f3ba", w="فرقة", x=260, y=560, size=180, anim="bob"),
                P("1f3b7", w="موسيقى", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
