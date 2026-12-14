# -*- coding: utf-8 -*-
"""FS-B104 — ليه البطاطس بتخضرّ؟ 🥔 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B104", kind="ليه", title="ليه البطاطس بتخضرّ؟ 🥔", hook="ليه البطاطس بتخضرّ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "البطاطس في المطبخ بقى فيها حتة خضرا!"),
    ("P", "لما البطاطس تشوف نور… بتعمل مادة خضرا زي الشجر."),
    ("P", "ومعاها بتعمل مادة مُرّة ممكن تتعبِك لو أكلتي منها كتير."),
    ("E", "يعني أرميها؟"),
    ("P", "قشّري الحتة الخضرا كويس… ولو كتير ومُرّة، ارميها."),
    ("E", "يعني البطاطس مكانها الضلمة… مفهوم!"),
))
HEADER = "ليه البطاطس بتخضرّ؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه البطاطس بتخضرّ؟ 🥔\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #مطبخ #كيميا"
PIN = "خمّن الأول: ليه البطاطس بتخضرّ؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("البطاطس في المطبخ", "البطاطس"), props=[P("1f954", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f954", w="البطاطس", x=380, y=720, size=230, anim="bob"), P("1f333", w="الشجر", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="مرة", number=("مُرّة", "مرة", 540, 380, 120), props=[P("1f954", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("يعني أرميها", "يعني"), props=[P("1f954", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f954", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مفهوم", "يعني"), confetti="يعني", props=[P("1f954", w="البطاطس", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
