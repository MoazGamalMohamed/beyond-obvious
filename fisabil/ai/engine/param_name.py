# param.py : after the first spoken «مقبض/مقابض» of each video, a line gives the standard name «العوامل المتغيّرة» + English "Parameters" (moaz Dec 27)
import re,glob,json
AR='وَاسْمُ هَذِهِ الْمَقَابِضِ فِي الْعِلْمْ: الْعَوَامِلُ الْمُتَغَيِّرَةْ.'
EN='In science these knobs are called the parameters.'
done={}
for f in sorted(glob.glob('/home/user/beyond-obvious/fisabil/ai/[LP][0-9][0-9]/script.txt')):
    L=f.split('/')[-2]; S=open(f).read().split('\n')
    if any('الْعَوَامِلُ الْمُتَغَيِّرَةْ' in l for l in S): continue
    ids={int(m.group(1)) for l in S if (m:=re.match(r'(\d+)\|',l))}
    for k,l in enumerate(S):
        m=re.match(r'(\d+)\|([^|]*)\|(.*)',l)
        if not m or m.group(3).startswith('en:'): continue
        b=re.sub('[\u064b-\u0652\u0670+]','',m.group(3))
        if not re.search('مقبض|مقابض',b): continue
        i=int(m.group(1)); n=i+50
        while n in ids or 9000+n in ids: n+=1
        g=m.group(2); S[k]=f'{m.group(1)}|0.5|{m.group(3)}'
        S[k+1:k+1]=[f'{n:03d}|0.25|{AR}',f'{9000+n}|{g}|en:Parameters.']
        open(f,'w').write('\n'.join(S))
        e=f.replace('script.txt','en.txt'); import os
        if not os.path.exists(e): done[L]=[i,n]; break
        E=open(e).read().split('\n'); 
        j=max(x for x,r in enumerate(E) if r.split('|')[0]==str(i))
        E[j+1:j+1]=[f'{n}|{EN}']; open(e,'w').write('\n'.join(E))
        done[L]=[i,n]; break
json.dump(done,open('/home/user/work/taa/param.json','w')); print(done)
