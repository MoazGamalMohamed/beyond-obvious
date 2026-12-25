# Film 21 «كتاب لا يُفتح» (the burnt Herculaneum scroll). Sat Feb 13 2027, 16:00Z.  Voices: N, A (the scroll, old and grumpy), B (a small hidden letter)
# Facts and sources (looked up Dec 25 2026):
#  - Vesuvius, 79 AD; a library in a villa, carbonized and buried under about 20 m of mud, dug out in the 1700s; so fragile that they turn to dust (scrollprize.org/firstletters)
#  - Earlier attempts to open them by hand destroyed parts of them; of PHerc. 1667 only a core of about 8 cm is left (scrollprize.org/firstscroll)
#  - Brent Seales worked for about twenty years on reading without opening (scientificamerican.com); scans with strong X-rays from a particle accelerator (scrollprize.org, esrf.fr)
#  - Black ink on black papyrus; Casey Handmer saw a "crackle pattern" after staring at the scans for hours; Luke Farritor, a 21-year-old student, taught a model to look for it; Aug 2023 the first whole word: porphyras, purple.
#    Youssef Nader found the same word on his own (scrollprize.org/firstletters)
#  - June 25 2026: PHerc. 1667 read from end to end without opening it: about 1.4 m, about 22 columns (only the lower parts), probably Stoic, on impulse and moral progress; author unknown (scrollprize.org/firstscroll; esrf.fr)
#  - More than 600 scrolls are still unopened (esrf.fr)
#  - Film 22 (next): the Vera Rubin Observatory films the whole southern sky for ten years (began June 30 2026; astronomy.com, energy.gov)
import json,re
M="deep warm male narrator, quiet wonder";W="warm storyteller, amazed";C="calm storyteller, clear";S="soft, slow, suspense";X="excited storyteller, clear";ca="old grumpy cartoon voice, ";cb="small cute cartoon voice, "
L=[
(1,'N',"قَبْلَ أَلْفَيْ عَامْ... انْفَجَرَ جَبَلْ.","قبل ألفي عام... انفجر جبل.",S),
(2,'N',"وَفِي سَاعَاتْ... دُفِنَتْ مَكْتَبَهْ كَامِلَهْ.","وفي ساعات... دفنت مكتبة كاملة.",M),
(3,'N',"احْتَرَقَتِ الْكُتُبْ... لَكِنَّهَا لَمْ تَخْتَفِ... صَارَتْ فَحْمًا!","احترقت الكتب... لكنها لم تختف... صارت فحمًا!",M),
(4,'A',"أَنَا كِتَابْ! لَسْتُ حَطَبًا!","أنا كتاب! لست حطبًا!",ca+"offended, funny"),
(5,'N',"وَمَنْ يَفْتَحْهُ... يَتَفَتَّتْ بَيْنَ يَدَيْهْ.","ومن يفتحه... يتفتت بين يديه.",S),
(6,'N',"فَكَيْفَ تَقْرَأُ كِتَابًا لَا يُفْتَحْ؟ بَدَا هَذَا مُسْتَحِيلًا!","فكيف تقرأ كتابًا لا يفتح؟ بدا هذا مستحيلًا!",M),
(7,'N',"جَرَّبُوا السِّكِّينْ... فَضَاعَتْ صَفَحَاتٌ إِلَى الْأَبَدْ.","جربوا السكين... فضاعت صفحات إلى الأبد.",C),
(8,'A',"آهْ! اتْرُكُونِي مَلْفُوفًا!","آه! اتركوني ملفوفًا!",ca+"annoyed, funny"),
(9,'N',"ثُمَّ قَالَ عَالِمْ... لَا نَفْتَحُهُ... بَلْ نَنْظُرُ مِنْ خِلَالِهْ!","ثم قال عالم... لا نفتحه... بل ننظر من خلاله!",W),
(10,'N',"وَظَلَّ يُحَاوِلُ عِشْرِينَ عَامًا.","وظل يحاول عشرين عامًا.",C),
(11,'N',"أَشِعَّهْ قَوِيَّهْ تَعْبُرُ الْكِتَابْ... وَتَرْسُمُ كُلَّ لَفَّةٍ فِيهْ.","أشعة قوية تعبر الكتاب... وترسم كل لفة فيه.",C),
(12,'N',"لَكِنَّ الْحِبْرَ أَسْوَدْ... وَالْوَرَقَ صَارَ أَسْوَدْ!","لكن الحبر أسود... والورق صار أسود!",S),
(13,'B',"أَنَا هُنَا! أَلَا يَرَانِي أَحَدْ؟","أنا هنا! ألا يراني أحد؟",cb+"calling, funny"),
(14,'N',"فَوَضَعُوا الصُّوَرَ أَمَامَ الْعَالَمْ... وَمَنْ يَقْرَأُ أَوَّلَ كَلِمَهْ... يَفُوزْ!","فوضعوا الصور أمام العالم... ومن يقرأ أول كلمة... يفوز!",X),
(15,'N',"وَحَدَّقَ رَجُلٌ فِي الشَّاشَهْ سَاعَاتٍ طَوِيلَهْ.","وحدق رجل في الشاشة ساعات طويلة.",C),
(16,'N',"فَرَأَى شُقُوقًا صَغِيرَهْ... كَطِينٍ جَفّْ.","فرأى شقوقًا صغيرة... كطين جف.",S),
(17,'N',"كَانَ ذَلِكَ هُوَ الْحِبْرْ!","كان ذلك هو الحبر!",X),
(18,'N',"فَعَلَّمَ طَالِبٌ حَاسُوبَهُ... أَنْ يَبْحَثَ عَنْ هَذِهِ الشُّقُوقْ.","فعلم طالب حاسوبه... أن يبحث عن هذه الشقوق.",C),
(19,'N',"وَفِي لَيْلَةِ صَيْفْ... ظَهَرَتْ أَمَامَهُ حُرُوفْ.","وفي ليلة صيف... ظهرت أمامه حروف.",S),
(20,'N',"كَلِمَهْ لَمْ يَقْرَأْهَا أَحَدْ... مُنْذُ أَلْفَيْ عَامْ!","كلمة لم يقرأها أحد... منذ ألفي عام!",W),
(21,'B',"أُرْجُوَانْ! نَحْنُ نَقُولُ أُرْجُوَانْ!","أرجوان! نحن نقول أرجوان!",cb+"very happy, shouting"),
(22,'N',"سَقَطَ الْمُسْتَحِيلْ... وَالْكِتَابُ مَا زَالَ مُغْلَقًا!","سقط المستحيل... والكتاب ما زال مغلقًا!",X),
(23,'N',"وَفِي صَيْفِ أَلْفَيْنِ وَسِتَّةٍ وَعِشْرِينْ... فَرَدُوا كِتَابًا مِنْ أَوَّلِهِ إِلَى آخِرِهْ... دُونَ أَنْ يُفْتَحْ.","وفي صيف ألفين وستة وعشرين... فردوا كتابًا من أوله إلى آخره... دون أن يفتح.",W),
(24,'N',"كَلَامٌ عَنِ الِانْدِفَاعْ... وَكَيْفَ يَصِيرُ الْإِنْسَانُ أَفْضَلْ.","كلام عن الاندفاع... وكيف يصير الإنسان أفضل.",C),
(25,'A',"أَخِيرًا! مَنْ يَسْمَعُنِي؟","أخيرًا! من يسمعني؟",ca+"moved, happy"),
(26,'N',"لَا نَعْرِفُ اسْمَ كَاتِبِهْ... وَلَا عُنْوَانَهْ.","لا نعرف اسم كاتبه... ولا عنوانه.",C),
(27,'N',"وَمَا زَالَتْ مِئَاتُ الْكُتُبْ... تَنْتَظِرْ.","وما زالت مئات الكتب... تنتظر.",M),
(28,'N',"فَكَمْ كَلَامًا ظَنَنَّا أَنَّهُ ضَاعْ... وَهُوَ يَنْتَظِرُ مَنْ يَقْرَؤُهْ؟","فكم كلامًا ظننا أنه ضاع... وهو ينتظر من يقرؤه؟",M),
(29,'B',"هَيَّا! بَقِيَ الْكَثِيرْ!","هيا! بقي الكثير!",cb+"cheering, happy"),
(30,'N',"تَابِعْنَا... فَالْمُسْتَحِيلُ الْقَادِمْ... فِيلْمٌ عَنِ السَّمَاءِ كُلِّهَا!","تابعنا... فالمستحيل القادم... فيلم عن السماء كلها!",W),
(31,'N',"عَشْرُ سَنَوَاتْ... بِأَكْبَرِ كَامِيرَا فِي الْعَالَمْ. فَمَاذَا سَتَرَى؟","عشر سنوات... بأكبر كاميرا في العالم. فماذا سترى؟",M),
]
json.dump({'lines':[list(x) for x in L]},open('/tmp/w/j21/full.json','w'),ensure_ascii=False)
for x in L:
    if re.search('ة[ٌُ]',x[2]): print('TU',x[0],x[3])
print(len(L))
