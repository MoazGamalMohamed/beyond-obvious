# mkrep.py DIR "film:line film:line=tts|show ..." : small recording folder with lines of several films; map.json: id -> film, line
import sys,json,os
H='/home/user/anim/';D=sys.argv[1];os.makedirs(H+f'ep{D}',exist_ok=True);os.makedirs(H+f'voice/ep{D}b',exist_ok=True)
L=[];M={}
for k,x in enumerate(open(sys.argv[2]).read().strip().split('\n')):
    a,_,new=x.partition('=');n,i=map(int,a.split(':'));l=[q for q in json.load(open(H+f'ep{n}/full.json'))['lines'] if q[0]==i][0]
    tts,show=(new.split('|') if new else (l[2],l[3]));assert len(tts.split())==len(show.split())==len(l[3].split()),(x,l[3])
    w=f'{n}{l[1]}';src=H+f'voice/ep{n}b/{l[1]}_ref.wav';dst=H+f'voice/ep{D}b/{w}_ref.wav'
    if not os.path.exists(dst): os.symlink(os.path.realpath(src),dst)
    assert os.path.exists(dst),src
    L.append([k,w,tts,show,l[4] if len(l)>4 else '']);M[k]=[n,i,bool(new)]
json.dump({'lines':L,'order':list(range(len(L)))},open(H+f'ep{D}/full.json','w'),ensure_ascii=False);json.dump(M,open(H+f'ep{D}/map.json','w'));print(len(L))
