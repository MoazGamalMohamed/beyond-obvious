# Film 17 «كرة تعبر الجدار» (quantum tunnelling, Nobel Prize in Physics 2025). Wed Feb 3 2027, 16:00Z.  Voices: N, A (the little particle), B (the wall)
# Facts and sources (looked up Dec 25 2026):
#  - "An everyday ball will bounce back every time it is thrown at a wall. A single particle will sometimes pass straight through an equivalent barrier" (nobelprize.org, popular background 2025).
#  - Tunnelling is "necessary for fusion to occur in our Sun, where the temperature and pressure are actually too low" for two protons to overcome their repulsion (scientific background 2025, kva.se);
#    core of the Sun 15.7 million kelvins, protons "hundreds of times too cool" (astronomy.com, Sep 2014).
#  - 1984 and 1985, Berkeley: Clarke (professor), Devoret (postdoc), Martinis (student). Chip about a centimetre; "billions of Cooper pairs"; "behave in unison, as if they are a single particle";
#    trapped in a state without voltage, "does not have enough energy to escape"; a voltage appears = it tunnelled. Millikelvin temperatures, copper powder filters. Many measurements.
#  - It is the whole current state that tunnels through a barrier of ENERGY (not a wall of stone): line 23 says so, the picture shows the energy valley.
#  - Nobel Prize 2025; circuits of this kind are the quantum bits of superconducting quantum computers.
#  - A person through a wall: the chance is not zero in the equations, but far too small for the age of the universe.
#  - Next film: the map of a whole adult fruit-fly brain, 139,255 neurons, 54.5 million connections (Nature, Oct 2024; sciencenews.org, nih.gov).
#  - Pictures: the wave is computed (time-dependent Schroedinger equation in 2D, sim/tun2d.py; escape from the energy valley in 1D, sim/tun1d.py).
import json
M="deep warm male narrator, quiet wonder";W="warm storyteller, amazed";C="calm storyteller, clear";S="soft, slow, suspense";X="excited storyteller, clear";ca="small cheeky cartoon voice, ";cb="deep heavy proud cartoon voice, slow, "
L=[
(1,'N',"اِرْمِ الْكُرَةَ عَلَى جِدَارْ... سَتَرْجِعُ إِلَيْكَ دَائِمًا!","ارم الكرة على جدار... سترجع إليك دائمًا!",C),
(2,'N',"وَلَكِنْ فِي الْعَالَمِ الصَّغِيرْ... يَحْدُثُ شَيْءٌ عَجِيبْ!","ولكن في العالم الصغير... يحدث شيء عجيب!",M),
(3,'B',"أَنَا جِدَارْ. لَا أَحَدَ يَمُرُّ مِنِّي... أَبَدًا!","أنا جدار. لا أحد يمر مني... أبدًا!",cb+"proud"),
(4,'A',"مَرْحَبًا يَا جِدَارْ... أَنَا خَلْفَكْ!","مرحبًا يا جدار... أنا خلفك!",ca+"teasing, happy"),
(5,'N',"هَكَذَا تَفْعَلُ الْجُسَيْمَاتْ... تَصِلُ إِلَى الْجِدَارْ... ثُمَّ تَظْهَرُ خَلْفَهْ!","هكذا تفعل الجسيمات... تصل إلى الجدار... ثم تظهر خلفه!",W),
(6,'N',"وَالْجِدَارُ سَلِيمْ... لَا ثُقْبَ فِيهْ!","والجدار سليم... لا ثقب فيه!",X),
(7,'N',"كَيْفْ؟ لِأَنَّ الْجُسَيْمَ لَيْسَ كُرَهْ فَقَطْ... إِنَّهُ مَوْجَهْ!","كيف؟ لأن الجسيم ليس كرة فقط... إنه موجة!",M),
(8,'N',"وَالْمَوْجُ لَا يَقِفُ عِنْدَ الْجِدَارْ... بَلْ يَضْعُفُ دَاخِلَهْ.","والموج لا يقف عند الجدار... بل يضعف داخله.",C),
(9,'N',"فَإِنْ كَانَ الْجِدَارُ رَقِيقًا... بَقِيَ مِنْهُ شَيْءٌ فِي الْجِهَةِ الْأُخْرَى!","فإن كان الجدار رقيقًا... بقي منه شيء في الجهة الأخرى!",W),
(10,'N',"وَأَحْيَانًا... نَجِدُ الْجُسَيْمَ هُنَاكْ!","وأحيانًا... نجد الجسيم هناك!",X),
(11,'N',"لَا تُصَدِّقْ؟ اِسْأَلِ الشَّمْسْ!","لا تصدق؟ اسأل الشمس!",X),
(12,'N',"قَلْبُ الشَّمْسِ مَلَايِينُ الدَّرَجَاتْ... وَهَذَا لَا يَكْفِي!","قلب الشمس ملايين الدرجات... وهذا لا يكفي!",W),
(13,'N',"نَوَى الْهِيدْرُوجِينِ تَتَنَافَرْ... وَبَيْنَهَا جِدَارٌ مِنَ الْكَهْرَبَاءْ.","نوى الهيدروجين تتنافر... وبينها جدار من الكهرباء.",C),
(14,'N',"لَكِنَّهَا تَعْبُرُهُ كَالشَّبَحْ... فَتُضِيءُ الشَّمْسْ!","لكنها تعبره كالشبح... فتضيء الشمس!",W),
(15,'N',"لَوْلَا هَذَا الْعُبُورْ... لَمَا كُنْتَ هُنَا.","لولا هذا العبور... لما كنت هنا.",M),
(16,'B',"الصَّغِيرُ يَمُرُّ بِسُهُولَةْ! أَمَّا الْكَبِيرُ فَلَا يَسْتَطِيعْ!","الصغير يمر بسهولة! أما الكبير فلا يستطيع!",cb+"laughing, sure of itself"),
(17,'N',"مَعَهُ حَقّْ. فَفِي كُرَتِكَ ذَرَّاتٌ لَا تُحْصَى.","معه حق. ففي كرتك ذرات لا تحصى.",C),
(18,'N',"أَنْ تَعْبُرَ كُلُّهَا مَعًا؟ مُسْتَحِيلْ!","أن تعبر كلها معًا؟ مستحيل!",M),
(19,'N',"فِي مُنْتَصَفِ الثَّمَانِينَاتْ... قَبِلَ التَّحَدِّيَ أُسْتَاذٌ وَبَاحِثَانْ.","في منتصف الثمانينات... قبل التحدي أستاذ وباحثان.",C),
(20,'N',"صَنَعُوا شَرِيحَةً بِحَجْمِ ظُفْرِكْ... وَبَرَّدُوهَا إِلَى أَبْرَدَ مِنَ الْفَضَاءْ!","صنعوا شريحة بحجم ظفرك... وبردوها إلى أبرد من الفضاء!",W),
(21,'N',"فِيهَا مِلْيَارَاتُ الْإِلِكْتُرُونَاتْ... تَرْقُصُ كَأَنَّهَا وَاحِدْ.","فيها مليارات الإلكترونات... ترقص كأنها واحد.",W),
(22,'A',"نَحْنُ مِلْيَارَاتْ... لَكِنَّنَا وَاحِدْ!","نحن مليارات... لكننا واحد!",ca+"proud, together"),
(23,'N',"وَأَمَامَهَا جِدَارٌ مِنَ الطَّاقَهْ... لَا تَقْدِرُ أَنْ تَقْفِزَ فَوْقَهْ.","وأمامها جدار من الطاقة... لا تقدر أن تقفز فوقه.",C),
(24,'N',"انْتَظَرُوا... وَالْمُؤَشِّرُ لَا يَتَحَرَّكْ.","انتظروا... والمؤشر لا يتحرك.",S),
(25,'N',"وَفَجْأَهْ... قَفَزَ الْمُؤَشِّرْ!","وفجأة... قفز المؤشر!",X),
(26,'N',"سَقَطَ الْمُسْتَحِيلْ... وَالْجِدَارُ لَمْ يَسْقُطْ!","سقط المستحيل... والجدار لم يسقط!",X),
(27,'B',"هَلْ عَبَرُوا؟ لَمْ أَشْعُرْ بِشَيْءٍ أَبَدًا!","هل عبروا؟ لم أشعر بشيء أبدًا!",cb+"shocked"),
(28,'N',"وَبَعْدَ أَرْبَعِينَ عَامًا... نَالُوا جَائِزَةَ نُوبِلْ.","وبعد أربعين عامًا... نالوا جائزة نوبل.",W),
(29,'N',"وَمِنْ دَوَائِرَ تُشْبِهُهَا... يَبْنُونَ الْيَوْمَ حَوَاسِيبَ الْكَمّْ.","ومن دوائر تشبهها... يبنون اليوم حواسيب الكم.",C),
(30,'N',"وَهَلْ تَعْبُرُ أَنْتَ الْجِدَارْ؟ لَنْ يَكْفِيَكَ عُمْرُ الْكَوْنْ!","وهل تعبر أنت الجدار؟ لن يكفيك عمر الكون!",M),
(31,'B',"لَا تُجَرِّبْ ذَلِكَ بِرَأْسِكَ أَبَدًا!","لا تجرب ذلك برأسك أبدًا!",cb+"funny warning"),
(32,'N',"تَابِعْنَا... فَالْمُسْتَحِيلُ الْقَادِمْ... خَرِيطَهْ لِدِمَاغٍ كَامِلْ!","تابعنا... فالمستحيل القادم... خريطة لدماغ كامل!",W),
(33,'N',"وَصَاحِبُهْ... رُبَّمَا يَقِفُ الْآنَ عَلَى طَعَامِكْ!","وصاحبه... ربما يقف الآن على طعامك!",M),
]
if __name__=='__main__':
    json.dump({'lines':[list(l) for l in L]},open('/tmp/w/t17/full.json','w'),ensure_ascii=False);print(len(L))
