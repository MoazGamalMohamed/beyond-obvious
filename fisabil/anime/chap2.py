# chapters + music list for the description of case 2
import json,re
L={l['i']:l for l in json.load(open('ep2/tl.json'))['lines']}
C=[(None,'شبح في الأذن'),(19,'أطول من حافلة: ما هذه الأذن؟'),(25,'حتى أنت تهمس'),(32,'المتهم الأول: نيويورك'),(38,'المتهمة الثانية: حمامة'),(54,'المتهم الثالث: الأذن نفسها'),(62,'المتهم الأخير: السماء'),(82,'مكالمة هاتفية تقلب القضية'),(88,'النور آلة زمن'),(95,'الكون يعود إلى الوراء'),(105,'كيف صار الضوء همسًا؟'),(115,'الدليل في التلفاز القديم'),(120,'ذهب بين الفضلات'),(124,'ورقة نسيها الجميع'),(129,'صورة الكون وهو طفل'),(135,'القضية القادمة')]
o=[]
for i,n in C: t=0 if i is None else L[i]['t0']-.4;o.append(f'{int(t//60)}:{int(t%60):02d} {n}')
M=sorted(set(re.findall(r'^[\d.]+ [\d.]+ (\S+) [\d.]+$',open('/tmp/snd2.log').read(),re.M)))
N={'Pixel_Peeker_Polka_-_faster':'Pixel Peeker Polka - faster','Scheming_Weasel_faster':'Scheming Weasel (faster version)','Ibn_Al-Noor':'Ibn Al-Noor','Merry_Go':'Merry Go'}
p='pub/publish_case2.txt';s=open(p).read();s=s.replace('@@CHAPTERS@@','\n'.join(o)).replace('@@MUSIC@@','، '.join(f'"{N.get(m,m.replace("_"," "))}"' for m in M));open(p,'w').write(s);print(s[600:1700]);print(s[s.index('== الموسيقى'):][:900])
