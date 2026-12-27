# chapters for the description: opening length + time of the first line of each part
import json
o=json.load(open('ep1/tl.json'))['end'];L={l['i']:l for l in json.load(open('ep1/tlF.json'))['lines']}
C=[(None,'الجريمة'),(94,'التحقيق مع نيوتن'),(103,'حيلة ابن الهيثم'),(0,'أول دليل: شكل البقعة'),(11,'المتهمون الأربعة'),(35,'الشاهد المنسي'),(41,'التجربة الحاسمة'),(53,'من لوّن الجدار؟'),(64,'سرّ قطرة المطر'),(113,'لماذا السماء زرقاء؟'),(66,'التفاحة والشاشة'),(117,'تلسكوب بلا عدسة'),(71,'ثلاثون سنة من الصبر'),(123,'بصمات الضوء'),(76,'العضو الخفي'),(133,'ما تراه النحلة'),(87,'القضية القادمة')]
out=[]
for i,n in C: t=0 if i is None else o+L[i]['t0']-.4;out.append(f'{int(t//60)}:{int(t%60):02d} {n}')
p='pub/publish_case1.txt';s=open(p).read();a='@@CHAPTERS@@'
if a in s: s=s.replace(a,'\n'.join(out));open(p,'w').write(s)
print('\n'.join(out))
