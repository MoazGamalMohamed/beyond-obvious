# design.py OUT [NAMES]: make candidate reference voices from a description (VoxCPM2, no reference), 2 seeds each -> OUT/<name><k>.wav
import sys,os,torch
if not hasattr(torch.jit,'script'): torch.jit.script=lambda f=None,*a,**k: f if f else (lambda g:g)
torch.set_num_threads(int(os.environ.get('TH','4')))
from voxcpm import VoxCPM
import soundfile as sf
D={
# case 5 and 6 again: the first tries came out much too high
'5L':("A stern proud man in his fifties, low firm baritone voice, precise, speaking calmly, clear studio recording, standard Arabic",'الْقَلَمُ أَقْوَى مِنَ الْمِنْظَارْ! أَعْطُونِي الْوَرَقْ، وَسَأَقُولُ لَكُمْ أَيْنَ يَخْتَبِئُ الْكَوْكَبْ!'),
'6J':("A pompous old man, deep creaky slow bass voice, comic and grand, clear studio recording, standard Arabic",'أَنَا الْكِتَابُ الْعَظِيمْ! قَرَأَنِي الْجَمِيعْ، وَلَمْ يَسْأَلْنِي أَحَدْ!'),
'6H':("A jolly big strong man, very deep warm bass voice, friendly, clear studio recording, standard Arabic",'أَهْلًا بِكُمْ فِي بَيْتِي! أَنَا أَعْمَلُ لَيْلَ نَهَارْ، وَلَا آخُذُ أَيَّ إِجَازَهْ!'),
# case 7: Romer (young, quick, sure), Cassini (grand, strict), the light beam (vain, laughing)
'7R':("A young man in his twenties, quick bright tenor voice, clever and friendly, clear studio recording, standard Arabic",'اَلْقَمَرُ لَا يَتَأَخَّرُ أَبَدًا، يَا سَيِّدِي! وَأَنَا رَاقَبْتُهُ لَيْلَةً بَعْدَ لَيْلَهْ، وَعِنْدِي سِرٌّ صَغِيرْ!'),
'7C':("A grand strict man in his fifties, deep rich theatrical bass voice, proud and slow, clear studio recording, standard Arabic",'أَنَا مُدِيرُ الْمَرْصَدِ هُنَا! وَأَنَا لَا أُحِبُّ التَّأْخِيرْ، وَلَا أُحِبُّ الْمُفَاجَآتْ!'),
'7Z':("A fast playful young woman, bright laughing silvery voice, vain and charming, clear studio recording, standard Arabic",'أَنَا أَسْرَعُ مَنْ فِي الْكَوْنْ! أَدُورُ حَوْلَ الْأَرْضِ قَبْلَ أَنْ تُغْمِضَ عَيْنَيْكْ!'),
# case 8: Mendeleev, Lecoq, Gallium, Argon
'8D':("A big warm stormy man in his forties, deep rough powerful voice, passionate professor, clear studio recording, standard Arabic",'لَا تَتْرُكُوا الْكَرَاسِيَّ فَارِغَهْ! أَنَا أَعْرِفُ مَنْ سَيَجْلِسُ هُنَا، وَأَعْرِفُ وَزْنَهُ أَيْضًا!'),
'8Q':("An elegant proud French gentleman in his forties, smooth light baritone voice, polite and vain, clear studio recording, standard Arabic",'لَقَدْ وَجَدْتُهُ بِنَفْسِي، يَا سَادَهْ! وَمِيزَانِي لَا يُخْطِئُ أَبَدًا!'),
'8G':("A soft shy young boy, gentle melting tiny voice, clear studio recording, standard Arabic",'مَرْحَبًا! أَنَا صَغِيرٌ وَخَجُولْ، وَأَذُوبُ فِي الْيَدِ الدَّافِئَهْ!'),
'8A':("A bored sleepy nobleman, slow lazy low nasal voice, yawning, clear studio recording, standard Arabic",'نَحْنُ لَا نُكَلِّمُ أَحَدًا هُنَا، وَلَا نَمُدُّ يَدَنَا لِأَحَدْ، فَلَا تُزْعِجُونَا!'),
# case 9: al-Zahrawi, the oud, the foreman
'9S':("A wise surgeon about sixty years old, warm calm deep voice, exact and kind, clear studio recording, standard Arabic",'يَا أَبْنَائِي، لَا تَلْمِسُوا جَسَدًا لَا تَعْرِفُونَهْ، فَالْعِلْمُ قَبْلَ السِّكِّينِ دَائِمًا!'),
'9O':("A vain theatrical tenor opera singer, high dramatic trembling male voice, tearful, clear studio recording, standard Arabic",'أَنَا نَجْمُ هٰذِهِ الْمَدِينَهْ! وَالْآنَ، مَنْ يَسْمَعُنِي بَعْدَ الْيَوْمْ؟'),
'9W':("A loud cheerful construction foreman, strong quick hoarse male voice, friendly, clear studio recording, standard Arabic",'هَيَّا يَا رِجَالْ! اِحْمِلُوا هٰذَا إِلَى هُنَاكْ، وَلَا تَنْسَوُا الْبَابْ!'),
# case 10: Wegener, the professor, Mezo, Marie Tharp
'10V':("A brave warm explorer about fifty years old, bright friendly baritone voice, always smiling, clear studio recording, standard Arabic",'اُنْظُرُوا إِلَى هٰذِهِ الْخَرِيطَهْ! أَنَا أُحِبُّ الثَّلْجَ وَالرِّيحْ، وَأُحِبُّ السُّؤَالَ الصَّعْبْ!'),
'10P':("An old pompous angry professor, dry creaky arrogant male voice, clear studio recording, standard Arabic",'هٰذَا كَلَامٌ فَارِغْ! أَنَا أُدَرِّسُ هٰذَا الْعِلْمَ مُنْذُ أَرْبَعِينَ سَنَهْ!'),
'10Z':("A tiny dramatic cartoon creature, very high small squeaky voice, tearful and grand, clear studio recording, standard Arabic",'أَنَا صَغِيرٌ جِدًّا، لَكِنَّ قِصَّتِي كَبِيرَهْ! فَاسْمَعُونِي، أَرْجُوكُمْ!'),
'10H':("A calm exact woman in her thirties, clear low alto voice, quiet smile, confident, clear studio recording, standard Arabic",'أَنَا أَرْسُمُ مَا لَا يَرَاهُ أَحَدْ. رَقْمٌ بَعْدَ رَقْمْ، حَتَّى يَظْهَرَ السِّرّْ!'),
# case 11: Franklin, Gosling, the thread, Watson
'11F':("A brilliant woman of thirty, quick clear precise mezzo voice, confident, dry humour, clear studio recording, standard Arabic",'لَا تُخْبِرْنِي بِمَا تَظُنّْ، بَلْ أَخْبِرْنِي بِمَا تَرَاهُ فِي الصُّورَهْ!'),
'11G':("A cheerful hungry student about twenty four years old, warm youthful slightly nasal tenor, funny, clear studio recording, standard Arabic",'هَلْ يُمْكِنُنِي أَنْ آكُلَ الْآنْ؟ لَقَدْ وَقَفْتُ هُنَا مُنْذُ الصَّبَاحْ!'),
'11X':("A vain flamboyant movie star, silky theatrical countertenor voice, sighing, dramatic, funny cartoon, clear studio recording, standard Arabic",'لَا تُصَوِّرُونِي مِنْ هَذَا الْجَانِبْ! أَنَا أَجْمَلُ مِنْ هُنَاكْ!'),
'11W':("A very young excited man in his twenties, fast breathless light voice, over confident, clear studio recording, standard Arabic",'لَدَيَّ فِكْرَهْ! إِنَّهَا أَجْمَلُ فِكْرَةٍ فِي الْعَالَمْ، صَدِّقُونِي!'),
# case 12: Zewail, the horse, Sodium, Iodine, the student
'12A':("A warm charismatic professor in his forties, smooth friendly baritone voice, smiling and full of wonder, clear studio recording, standard Arabic",'اَلسُّؤَالُ الصَّغِيرْ، قَدْ يَفْتَحُ بَابًا كَبِيرًا! تَعَالَوْا، سَأُرِيكُمْ شَيْئًا لَمْ يَرَهُ أَحَدْ!'),
'12H':("A proud boastful comic cartoon character, deep nasal male voice, snorting and laughing, clear studio recording, standard Arabic",'أَنَا أَجْمَلُ مَنْ فِي السِّبَاقْ! وَمَنْ لَا يُصَدِّقْ، فَلْيَرْكُضْ مَعِي!'),
'12S':("A silly loving young man, light soft forgetful voice, always laughing, clear studio recording, standard Arabic",'لَقَدْ نَسِيتُ قُبَّعَتِي مَرَّةً أُخْرَى! لَكِنِّي سَأَعُودْ، أَعِدُكَ أَنِّي سَأَعُودْ!'),
'12I':("An elegant vain stage actor, velvety low tenor voice, sighing and dramatic, clear studio recording, standard Arabic",'اَلْأَضْوَاءُ مِنْ فَضْلِكُمْ! فَأَنَا لَا أَقِفُ أَمَامَ الْجُمْهُورِ فِي الظَّلَامْ!'),
'12P':("An excited out of breath young researcher, quick tenor voice, happy and shocked, clear studio recording, standard Arabic",'لَنْ تُصَدِّقَ مَا أَرَاهُ الْآنْ! تَعَالَ بِسُرْعَةٍ إِلَى الْمُخْتَبَرْ!'),
# case 13: Redi, the fly, the professor, the larva, Pasteur
'13R':("A curious witty physician in his forties, warm lively baritone voice, amused and exact, clear studio recording, standard Arabic",'سَأَنْتَظِرُ هُنَا حَتَّى الصَّبَاحْ، وَسَأَكْتُبُ كُلَّ مَا أَرَاهْ! فَالْعَيْنُ لَا تَكْذِبْ!'),
'13B':("A sly theatrical young woman, cartoon villain, buzzing vain alto voice, laughing, clear studio recording, standard Arabic",'مَنْ؟ أَنَا؟ لَقَدْ كُنْتُ نَائِمَهْ! اِسْأَلُوا جَارَتِي، فَهِيَ تَعْرِفُنِي جَيِّدَا!'),
'13O':("An old self satisfied professor, slow round nasal bass voice, certain of everything, clear studio recording, standard Arabic",'كُلُّ شَيْءْ مَكْتُوبْ فِي كِتَابِي! وَكِتَابِي لَا يُخْطِئُ أَبَدَا!'),
'13D':("A tiny little child girl about five years old, very small high sweet voice, sleepy and hungry, clear studio recording, standard Arabic",'أُرِيدُ أُمِّي! وَأُرِيدُ أَنْ آكُلَ الْآنْ! أَيْنَ ذَهَبَ الْجَمِيعْ؟'),
'13P':("A serious precise scientist in his forties, low clear firm voice, calm and proud, clear studio recording, standard Arabic",'أَرْجُوكُمْ، لَا تَلْمِسُوا الزُّجَاجْ! فَالتَّجْرِبَ لَمْ تَنْتَهِ بَعْدْ!'),
# case 14: Snow, the bad smell, the pump, Henry, the council man
'14S':("A quiet shy doctor in his forties, soft low husky voice, thoughtful and stubborn, clear studio recording, standard Arabic",'أَنَا لَا أُحِبُّ الْكَلَامَ الْكَثِيرْ. أُحِبُّ أَنْ أَسْأَلَ النَّاسْ، ثُمَّ أَعُدّْ.'),
'14M':("A pompous slimy comic villain, thick greasy bass voice, enjoying himself, funny cartoon, clear studio recording, standard Arabic",'كُلُّ الْمَدِينَ تَعْرِفُنِي! أَدْخُلُ مِنَ النَّافِذَهْ، وَلَا أَدُقُّ الْبَابَ أَبَدَا!'),
'14P':("A sweet old fashioned hostess, honeyed polite female voice, a little too kind, clear studio recording, standard Arabic",'تَفَضَّلُوا يَا أَحِبَّائِي! عِنْدِي كَأْسْ لِكُلِّ ضَيْفْ، وَالْبَابُ مَفْتُوحْ!'),
'14H':("A kind energetic young man in his twenties, warm open tenor voice, honest, clear studio recording, standard Arabic",'أَنَا أَعْرِفُ كُلَّ عَائِلَ فِي هَذَا الشَّارِعْ! دَعُونِي أَسْأَلُهُمْ بِنَفْسِي!'),
'14C':("A bored important official in his sixties, dry stiff baritone voice, impatient, clear studio recording, standard Arabic",'عِنْدِي اجْتِمَاعْ بَعْدَ قَلِيلْ! تَكَلَّمْ بِسُرْعَهْ، ثُمَّ أَغْلِقِ الْبَابْ!'),
# case 15: al-Idrisi, King Roger, captain Murjan, the silver dirham
'15I':("A wise well travelled scholar about fifty years old, warm calm deep storytelling voice, gentle smile, clear studio recording, standard Arabic",'سَأَلْتُ كُلَّ مُسَافِرْ مَرَّ مِنْ هُنَا. وَكُلُّ طَرِيقْ لَهُ حِكَايَهْ!'),
'15R':("A big generous king, booming curious bass voice, eager like a child, clear studio recording, standard Arabic",'أَخْبِرُونِي بِكُلِّ شَيْءْ! أُرِيدُ أَنْ أَرَى الْعَالَمَ قَبْلَ الْعَشَاءْ!'),
'15B':("A boastful old sailor, rough salty gravel voice, laughing, telling tall tales, clear studio recording, standard Arabic",'كَانَتِ الْمَوْجَ أَعْلَى مِنَ الْجَبَلْ! وَأَنَا؟ كُنْتُ أَشْرَبُ الشَّايْ!'),
'15N':("A tiny frightened cartoon creature, very thin small trembling male voice, whispering, clear studio recording, standard Arabic",'أَرْجُوكُمْ، لَا تُخْبِرُوا أَحَدَا! أَنَا صَغِيرْ جِدَّا، وَالْقَصْرُ كَبِيرْ!'),
# case 16: Mary Anning, the ichthyosaur, Cuvier, the dog Tray
'16M':("A brave bright young woman of twenty, clear warm mezzo voice, energetic and honest, clear studio recording, standard Arabic",'اِنْتَظِرُوا قَلِيلَا! الْمَدُّ يَصِلُ بَعْدَ سَاعَهْ، وَأَنَا أَسْمَعُ صَوْتَ الصَّخْرْ!'),
'16K':("A huge gentle old creature, very deep slow sleepy bass voice, polite and funny, clear studio recording, standard Arabic",'مَنْ أَنْتُمْ؟ وَلِمَاذَا هَذَا الضَّجِيجْ؟ كُنْتُ أَحْلُمُ بِسَمَكَهْ!'),
'16C':("A famous arrogant professor, sharp elegant ringing baritone voice, very sure of himself, clear studio recording, standard Arabic",'أَعْطُونِي سِنَّا وَاحِدَهْ، وَسَأَرْسُمُ لَكُمُ الْحَيَوَانَ كُلَّهْ!'),
'16D':("A playful loyal cartoon dog, friendly husky young male voice, breathless and cheerful, clear studio recording, standard Arabic",'هَلْ أَنْتُمْ أَصْدِقَاءْ؟ إِذَنْ، أَهْلَا وَسَهْلَا! لَكِنْ، لَا تَلْمِسُوا شَيْئَا!'),
}
o=sys.argv[1];os.makedirs(o,exist_ok=True);N=sys.argv[2].split(',') if len(sys.argv)>2 else list(D)
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False)
for n in N:
    for s in ((1,2,3) if n[:1] in '56' else (1,2)):
        p=f'{o}/{n}_{s}.wav'
        if os.path.exists(p): continue
        torch.manual_seed(77*s+sum(map(ord,n)));d,t=D[n];w=m.generate(text=f"({d}){t}",cfg_value=2.0,inference_timesteps=10,normalize=False,max_len=260);sf.write(p,w,m.tts_model.sample_rate);print(n,s,round(len(w)/m.tts_model.sample_rate,1),flush=True)
