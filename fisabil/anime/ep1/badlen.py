# badlen.py segO segN TL N [END frame, for a teaser] : after regroup.js: kept groups whose real frame count is not what the new list expects are removed, so render3.js draws them again
import re,sys,os,subprocess,json
o,n,t,N=sys.argv[1:5];X=sys.argv[5:];B='/home/user/anim/';E=int(X[0]) if X else round(json.load(open(f'{B}ep{N}/{t}'))['end']*24);g=[int(x) for x in re.findall(r'g_(\d+)\.mp4',open(B+n+'/list.txt').read())]
bad=[]
for a,b in zip(g,g[1:]+[E]):
    f=f'{B}{n}/g_{a:05d}.mp4'
    if os.path.exists(f):
        c=int(re.findall(r'\d+',subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout)[0])
        if c!=b-a: os.remove(f);bad.append((a,b-a,c))
print('wrong length, drawn again:',bad)
