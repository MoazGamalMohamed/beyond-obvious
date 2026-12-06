# -*- coding: utf-8 -*-
"""FS-B11 — ليه صوتك في التسجيل غريب؟ (Set B). Facts: you hear yourself through air AND through the bones of the
skull; bone conduction favours low frequencies, so your own voice sounds deeper/fuller to you. A recording carries
only the air-borne sound: the voice everyone else hears."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B11", kind="ليه", title="ليه صوتك في التسجيل غريب كده؟ 🎙️",
          hook="ليه صوتك في التسجيل غريب؟", music=_m, credit=_c, lines=lines(
    ("E", "ده صوتي أنا؟! مستحيل… ده صوت حد تاني!"),
    ("P", "ده صوتك الحقيقي… اللي الناس بتسمعه كل يوم."),
    ("E", "أمال اللي أنا بسمعه ده إيه؟"),
    ("P", "إنت بتسمع صوتك من جوه… من خلال عضم راسك."),
    ("P", "والعضم بيوصّل الصوت التخين أحسن… فبتسمع نَفْسَك أتقل وأحلى."),
    ("E", "يعني الناس طول عمرها بتسمع الصوت ده… ومحدش قالي؟!"),
))
HEADER = "ليه صوتك في التسجيل غريب؟"
TAIL = 1.4
CAPTION = "بتتكسف من صوتك في التسجيل؟ ده صوتك الحقيقي… وده السبب 🎙️\n#فى_سبيل_العلم #هل_تعلم #علوم #جسم_الإنسان"
PIN = "بتحب صوتك في التسجيل ولا بتقفله على طول؟ 😂🎙️"
BEATS = [
    dict(shot="hook", who="E", mood="disgust", sticker=("مستحيل!", "مستحيل"),
         props=[P("1f399_fe0f", w=0, x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f399_fe0f", w="صوتك", x=380, y=660, size=260, anim="pulse"),
         P("1f465", w="الناس", x=760, y=680, size=260, anim="pop")], labels=[("صوتك الحقيقي", "الحقيقي", 540, 360)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أمال ده إيه؟", "أمال"),
         props=[P("1f442", w="بسمعه", x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9b4", w="عضم", x=540, y=660, size=320, anim="pulse"),
         P("1f442", w="بتسمع", x=820, y=460, size=180, anim="pop")], labels=[("من جوه", "جوه", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f50a", w="التخين", x=380, y=660, size=240, anim="pulse"),
         P("1f60e", w="وأحلى", x=760, y=660, size=240, anim="pop")]),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("محدش قالي!", "قالي"),
         props=[P("1f62d", w="ومحدش", x=820, y=560, size=200, anim="bob")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
