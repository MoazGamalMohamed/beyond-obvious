"""third wording (takes 6..10) for the last lines; voice_job3 + text file in step"""
import json
R='/home/user/beyond-obvious/fisabil/film3d/jobs/M001K/'
L=json.load(open('/tmp/film/F1V/lines3.json'))
N={31:"زِيَادْ! صَارَ الصَّوْتُ أَسْرَعْ!",50:"زِيَادْ! هَذَا ثَلْجْ! هَلْ يَنْزِلُ الثَّلْجُ فِي الْبَحْرْ؟",68:"وَهَلْ أُشْبِهُ الْأَعْدَاءْ؟ كُنْتُ سَأُقَدِّمُ لَهُ الشَّايَ بِنَفْسِي!",
91:"لِأَنَّ فِي دَاخِلِهِ الْهَوَاءْ. وَالْهَوَاءُ لَا يَتَحَمَّلُ ضَغْطَ الْمَاءْ.",137:"زِيَادْ! عَادَ الصَّوْتْ! إِنَّهُ عَلَى بَابِنَا.",172:"اُنْظُرْ يَا بُرْغِي! هَذِهِ هِيَ الشَّمْسْ!",175:"وَمَا هِيَ الْقَضِيَّهْ؟",143:"كِيسْ؟ مُجَرَّدُ كِيسْ؟"}
for i,t in N.items(): L[i][1]=t
json.dump(L,open('/tmp/film/F1V/lines3.json','w'),ensure_ascii=False,indent=0)
json.dump(L,open(R+'film1_lines.json','w'),ensure_ascii=False,indent=0)
m=json.load(open('/tmp/film/F1V/mintake.json'));m.update({str(i):6 for i in N});json.dump(m,open('/tmp/film/F1V/mintake.json','w'))
json.dump(dict(code='F1',first=6,lines=[[i,*L[i]] for i in N]),open(R+'voice_job3.json','w'),ensure_ascii=False,indent=0)
