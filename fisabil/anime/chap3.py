# chapters + music list for the description of case 3
import json,re
L={l['i']:l for l in json.load(open('ep3/tl.json'))['lines']}
C=[(None,'رسالة كتبها الدجاج؟'),(8,'بغداد، قبل أكثر من ألف سنة'),(15,'القفل الذي لا يُكسر'),(23,'سبعة عشر متهمًا'),(29,'القناع لا يخفي العادة'),(42,'سباق الحروف'),(50,'سقط القناع الأول'),(58,'التوأمان'),(67,'سرّ الحمامة'),(75,'خلف النهر قبل الشروق'),(89,'ما حدث حقًّا'),(101,'الشفرة التي في هاتفك'),(113,'رسالة سرية لك أنت'),(120,'القضية القادمة')]
o=[]
for i,n in C: t=0 if i is None else L[i]['t0']-.4;o.append(f'{int(t//60)}:{int(t%60):02d} {n}')
M=sorted(set(re.findall(r'^[\d.]+ [\d.]+ (\S+) [\d.]+$',open('/tmp/snd3.log').read(),re.M)))
N={'Pixel_Peeker_Polka_-_faster':'Pixel Peeker Polka - faster','Scheming_Weasel_faster':'Scheming Weasel (faster version)','Ibn_Al-Noor':'Ibn Al-Noor','Merry_Go':'Merry Go'}
p='pub/publish_case3.txt';s=open(p).read();s=s.replace('@@CHAPTERS@@','\n'.join(o)).replace('@@MUSIC@@','، '.join(f'"{N.get(m,m.replace("_"," "))}"' for m in M));open(p,'w').write(s);print(s[600:1700]);print(s[s.index('== الموسيقى'):][:900])
