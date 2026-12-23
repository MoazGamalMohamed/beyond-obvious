# watch.py from to out.jpg : frames every 2 s out of the finished groups in segF (global time printed)
import sys,glob,re,subprocess,io
from PIL import Image,ImageDraw
a,b,o=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3];st=float(sys.argv[4]) if len(sys.argv)>4 else 2;D=sys.argv[5] if len(sys.argv)>5 else '/home/user/anim/segF'
G=sorted(int(re.findall(r'g_(\d+)\.mp4$',f)[0]) for f in glob.glob(D+'/g_*.mp4') if 'part' not in f);I=[];t=a
while t<b:
    f=int(t*24);g=max([x for x in G if x<=f],default=None)
    if g is not None:
        d=subprocess.run(['ffmpeg','-v','error','-ss',f'{(f-g)/24:.3f}','-i',f'{D}/g_{g:05d}.mp4','-frames:v','1','-vf','scale=480:-1','-f','image2pipe','-c:v','mjpeg','-q:v','3','-'],capture_output=True).stdout
        if d: x=Image.open(io.BytesIO(d)).convert('RGB');ImageDraw.Draw(x).text((4,4),f'{t:.1f}',fill='white',stroke_width=2,stroke_fill='black');I.append(x)
    t+=st
c=4;S=Image.new('RGB',(484*c,274*((len(I)+c-1)//c)))
for i,x in enumerate(I): S.paste(x,((i%c)*484,(i//c)*274))
S.save(o,quality=85);print(len(I))
