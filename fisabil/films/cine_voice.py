# -*- coding: utf-8 -*-
"""Sound-only voice chunks for the cinematic line («فيزياء الخطر», engine fisabil/cine on its own branch).

Each entry is voiced and gated exactly like a film chapter: code FS-F90<nn>, never rendered as a short. Single narrator,
the locked Mohammed voice (moaz, Dec 12 2026: "we only need one sound… use the one already done"). The picture engine
takes the verified wavs + word timings from fisabil/vo and retimes its scenes to them.
"""

CINE = {
    1: dict(  # Physics of Danger 1: lightning hits your car (picture script: cine/NEON_METHOD.md, section 7).
        # Reworded Dec 12 toward words moaz has read aloud (صاعقة -> البرق, تخرج -> تطلع, غريزتك بتقول -> مخك بيقولك,
        # بره -> برا, جوه -> جواها, جسم العربية -> الحديد, الشبابيك -> الشباك: the last three were slip-prone); 11 stems are still new to his reading and rely on the lexicon entries (source "author").
        title="البرق ضرب عربيتك… تطلع ولا تفضل جواها؟",
        comment="كنت هتطلع ولا هتفضل جواها؟ 👇",
        lines=[
            "البرق ضرب عربيتك وانت جواها.",
            "تلتميت مليون فولت… تهرب ولا تفضل جواها؟",
            "مخك بيقولك اطلع واجري.",
            "ودي الغلطة اللي ممكن تموتك.",
            "لو لمست المعدن ورجلك على الأرض… الكهربا هَتْعَدِّي من جسمك.",
            "خليك جواها… الكهربا بتمشي على الحديد من برا وتنزل الأرض.",
            "ده اسمه قفص فاراداي.",
            "ومش الكاوتش اللي بيحميك… المعدن هو اللي بيحميك.",
            "اركن على جنب وشغل الانتظار.",
            "اقفل الشباك… وابعد إيدك عن أي معدن.",
            "واستنى نص ساعة بعد آخر رعد.",
            "تابعنا… المرة الجاية: ليه البرق بيختار أطول حاجة؟",
        ]),
}

# episodes voiced a second time on the Kaggle GPU fast lane under the code FS-F91nn (see chunks.py)
GPU_COPY = [1]
