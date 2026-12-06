# -*- coding: utf-8 -*-
"""FS-B13 — عينك بترف؟ (Set B, folk belief vs science). Facts: an eyelid twitch (eyelid myokymia) is a harmless
flicker of the orbicularis oculi muscle, linked to tiredness, caffeine, stress and eye strain; it usually stops on
its own within days. (A twitch lasting weeks, or spreading, is worth a doctor's visit.)"""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B13", kind="ليه", title="عينك بترف؟ يبقى حد بيجيب في سيرتك؟ 👁️",
          hook="ليه عينك بترف؟", music=_m, credit=_c, lines=lines(
    ("E", "عيني الشمال بترف… حد بيجيب في سيرتي!"),
    ("P", "محدش جاب سيرتك… دي عضلة صغيرة في جفنك تعبانة."),
    ("E", "تعبانة من إيه؟"),
    ("P", "من قلة النوم، أو القهوة الكتير، أو التوتر… أو قعدتك قدام الموبايل."),
    ("P", "وغالبًا بتروح لوحدها بعد كام يوم… أول ما ترتاح."),
    ("E", "يعني أنا مش مشهورة… أنا بس محتاجة أنام؟!"),
))
HEADER = "ليه عينك بترف؟"
TAIL = 1.4
CAPTION = "عينك بترف؟ مش عشان حد بيجيب سيرتك… ده السبب الحقيقي 👁️\n#فى_سبيل_العلم #هل_تعلم #علوم #جسم_الإنسان"
PIN = "عينك بترف دلوقتي؟ 😂👁️👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", sticker=("حد بيجيب سيرتي!", "سيرتي"),
         props=[P("1f441_fe0f", w="بترف", x=820, y=540, size=220, anim="shake"),
                P("1f5e3_fe0f", w="سيرتي", x=280, y=580, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f441_fe0f", w="عضلة", x=560, y=680, size=360, anim="shake")],
         labels=[("عضلة الجفن", "جفنك", 540, 360)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("تعبانة؟", "تعبانة"),
         props=[P("1f62b", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f634", w="النوم", x=250, y=640, size=190, anim="pop"),
         P("2615", w="القهوة", x=470, y=640, size=190, anim="pop"), P("1f62c", w="التوتر", x=690, y=640, size=190, anim="pop"),
         P("1f4f1", w="الموبايل", x=880, y=640, size=170, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f60c", w="ترتاح", x=560, y=680, size=320, anim="bob")],
         labels=[("بتروح لوحدها", "بتروح", 540, 360)]),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("محتاجة أنام!", "أنام"),
         props=[P("1f634", w="أنام", x=820, y=560, size=200, anim="bob")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
