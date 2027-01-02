import re,glob,json,subprocess,sys
from PIL import Image,ImageDraw
out=[]
for f in sorted(glob.glob('E*/scenes/s*.js')):
    E=f[:3]
    for ln in open(f):
        i=re.search(r"id = '(\d+)'",ln)
        if not i: continue
        c=[(m[1],float(m[2]),float(m[3])) for m in re.finditer(r"(?:W1|T1|wr)\(A`([^`]*)`, ?[-\d.]+, ?([-\d.]+), ?([\d.]+)",ln)]
        c+=[(m[1],float(m[3]),float(m[2])) for m in re.finditer(r"say\(A`([^`]*)`, ?\w+, ?[^,]+, ?([\d.]+), ?[^,]+, ?([\d.]+)\)",ln)]
        for t,y,z in c:
            if y+.27*z>1071: out.append((E,i[1],t,y,z))
ims=[]
for E,i,t,y,z in out:
    L=json.load(open(f'../../tmp{E}/tl.json'))['lines']
    if i not in L: continue
    s=L[i]['e']+.15
    v=f'/mnt/project-files/studio/fisabil_papers/{E}/{E}_video.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s),'-i',v,'-frames:v','1','-vf','crop=1920:210:0:870,scale=900:-1','/tmp/lw.png'])
    try: im=Image.open('/tmp/lw.png').convert('RGB').copy()
    except Exception: continue
    o=Image.new('RGB',(930,im.height+4),'red');o.paste(im,(30,0));ImageDraw.Draw(o).text((2,40),E+'\n'+i,fill='white');ims.append(o)
    print(len(ims),E,i,t,y,z)
h=max(i.height for i in ims);n=(len(ims)+1)//2
S=Image.new('RGB',(1870,h*n))
for k,i in enumerate(ims): S.paste(i,(935*(k%2),h*(k//2)))
S.save('/tmp/q1.jpg')
