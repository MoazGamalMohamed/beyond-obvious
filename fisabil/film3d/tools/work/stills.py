import re,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
import glob
F, LT = sys.argv[1], sys.argv[2]                       # stills.py FILM LETTER SCENE.. : two test pictures of every shot -> /tmp/hh/qNN.jpg
def one(i):
    f=sorted(glob.glob(f'/home/user/film3d/f{F}{i:02d}_*.py'))[0]; b=os.path.basename(f)[:-3]
    s=open(f).read(); s=s[s.index('def shots'):]; s=s[:s.index('\n\n\n')]
    sh=','.join(f'{b}.{n}' for n in re.findall(r'live\((\w+)\)',s))
    subprocess.run(['bash','/home/user/film3d/near/pv.sh',f'q{i:02d}',F,LT,sh,'[0.35,0.8]'])
with ThreadPoolExecutor(2) as e: list(e.map(one,[int(x) for x in sys.argv[3:]]))
open('/tmp/hh/f6look.done','w').write('x')
