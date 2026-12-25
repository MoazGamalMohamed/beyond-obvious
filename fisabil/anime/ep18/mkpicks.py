# picks.json for case 18: chosen take per line and the pause before each line
import json,os
import soundfile as sf
H='/home/user/anim/';J=json.load(open(H+'ep18/full.json'));SC=J['scene'];WP=H+'voice/ep18b/w'
tk={}
for k,v in {1: [8, 9, 54, 77, 83, 94, 100, 141, 153], 2: [1, 2, 5, 6, 18, 21, 25, 36, 37, 38, 44, 47, 48, 57, 58, 59, 65, 72, 81, 97, 113, 121, 126, 132, 138, 143, 144, 150, 154], 3: [49, 63, 91, 125], 4: [52, 78, 104, 105, 112, 122, 135], 6: [86], 8: [119], 11: [34], 12: [111]}.items():
    for i in v: tk[i]=k
gap={};prev=None
for l in [J['lines'][q] for q in J['order']]:
    i=l[0];w=l[1]
    if prev is not None:
        g=.46
        if SC[i]!=SC[prev[0]]: g=.72
        elif w!=prev[1]: g=.54 if w=='T' or prev[1]=='T' else .5
        if prev[3].endswith('؟'): g+=.06
        gap[i]=g
    prev=l
gap.update({13:2.6,144:3.4,145:.9})
f=float(os.environ.get('F','1')); gap={k:round(v*f,3) if v<1.2 else v for k,v in gap.items()}
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=.55,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'ep18/picks.json','w'))
def dur(i):
    p=f'{WP}{tk.get(i,0)}/raw_{i:02d}.wav'; return sf.info(p).duration if os.path.exists(p) else print('missing',p) or 2.5
d=sum(dur(l[0]) for l in J['lines']);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
