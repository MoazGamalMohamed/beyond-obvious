# -*- coding: utf-8 -*-
"""FS-A69 — شعر راسك يشيل فيلين! (Set A; Feb 13). UPGRADED visual build: every line is STAGED to show what it says —
a weight hanging from one strand (مِيت جرام), a head of hair (مِيت ألف شعرة), and the payoff literally shows TWO
elephants hanging off a hair (عشرة طن = فيلين) via the tether rig. Fact: a single human hair holds ~100 g before it
snaps; a scalp has ~100,000 hairs, so a full head of hair could in principle hold ~10 tonnes, about two big elephants."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A69", kind="معلومة", title="شعر راسك يشيل فيلين! 💇", hook="شَعْر راسك يشيل فيلين",
          music=_m, credit=_c, lines=lines(
    ("E", "الشعر ده ضعيف… بيتقطع على طول!"),
    ("P", "الشعرة الواحدة تشيل حوالي مِيت جرام قبل ما تتقطع."),
    ("P", "وفي راسِك حوالي مِيت ألف شعرة."),
    ("E", "مِيت ألف في مِيت جرام… يعني كام؟"),
    ("P", "يعني حوالي عشرة طن… قد فيلين كبار!"),
    ("E", "أنا كده مش هشتكي من شعري تاني!"),
))
HEADER = "شَعْر راسك يشيل فيلين"
TAIL = 2.4
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "شعرة واحدة تشيل مِيت جرام… وراسك فيها مِيت ألف شعرة. يبقى شعرك كله يشيل حوالي عشرة طن — قد فيلين! 💇🐘\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #غرايب"
PIN = "شعر راسك يشيل فيلين… تخيّل! خمّن كام طن 👇"
BEATS = [
    # setup: Electron flicks a fragile strand
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بيتقطع على طول", "بيتقطع"),
         props=[P("1f9b1", w=0, x=820, y=520, size=230, anim="shake")]),
    # one strand HOLDS a 100 g weight, hanging on a tether
    dict(shot="scene", bg="sky", who="P", kick="تشيل",
         props=[P("1f9b1", w=0, x=540, y=430, size=150, anim="bob"),
                P("1faa8", w="تشيل", x=540, y=820, size=210, anim="bob")],
         rig=(540, 500, "تشيل"), number=("مِيت جرام", "مِيت", 830, 470, 96)),
    # a whole head of hair = 100,000 strands
    dict(shot="scene", bg="burst2", who="P",
         props=[P("1f9d1_200d_1f9b1", w=0, x=540, y=760, size=330, anim="bob")],
         number=("مِيت ألف", "مِيت", 540, 380, 120), labels=[("شعرة في راسك", "شعرة", 540, 1180)], kick="راسِك"),
    # Electron does the mental math
    dict(shot="react", who="E", mood="dizzy", bg="burst2", sticker=("يعني كام؟", "يعني"),
         props=[P("1f4ad", w="كام", x=820, y=560, size=180, anim="pulse")]),
    # PAYOFF: the hair literally holds TWO elephants (10 tonnes) on the tether
    dict(shot="scene", bg="burst3", who="P", kick="فيلين",
         props=[P("1f9b1", w=0, x=540, y=400, size=150, anim="bob"),
                P("1f418", w="فيلين", x=395, y=880, size=235, anim="bob"),
                P("1f418", w="فيلين", x=690, y=915, size=235, anim="bob")],
         rig=(540, 470, "فيلين"), number=("عشرة طن", "عشرة", 835, 470, 96),
         labels=[("قد فيلين كبار", "فيلين", 540, 1210)]),
    # delight
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing",
         sticker=("مش هشتكي تاني", "مش"), confetti="أنا",
         props=[P("1f9b1", w=0, x=820, y=560, size=200, anim="bob")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
