# per shot: lines that make named empties + the anim lines that place them near a hand
import re,sys,glob
for f in sorted(glob.glob(f'/home/user/film3d/{sys.argv[1]}*.py')):
    s=open(f).read()
    for m in re.finditer(r'^def (s_\w+)\(.*?(?=^def |\Z)',s,re.M|re.S):
        b=m[0].split('\n'); A=[i for i,l in enumerate(b) if re.search(r'b_hand|Wrist|hands\(|hold\(',l)]
        if not A: continue
        print('##',f.split('/')[-1][:4],m[1])
        k=next((i for i,l in enumerate(b) if 'def anim' in l),0)
        for i,l in enumerate(b[:k]):
            if re.search(r'K\.empty\(|ziad\(|burghi\(|= \w+\.\w+\(None',l): print('  ',l.strip()[:135])
        for l in b[k+1:]:
            if re.search(r'hands\(|place\(|put\(|act\(|location|arms=|hold\(|matrix_world',l): print('   >',l.strip()[:190])
