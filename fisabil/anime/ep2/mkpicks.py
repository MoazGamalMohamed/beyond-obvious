# picks.json for case 2: chosen take per line and the pause before each line (comic beats, scene changes, the title card after line 18)
import json,os,sys
import soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/full.json'));SC=J['scene'];tk={int(k):v for k,v in json.load(open(sys.argv[1])).items()}
gap={};prev=None
for l in J['lines']:
    i=l[0]
    if prev is not None and SC[i]!=SC[prev]: gap[i]=.6
    prev=i
gap.update({1:.45,2:.4,4:.5,5:.45,7:.7,10:.55,11:.45,14:.55,15:.6,16:.4,18:.45,19:3.0,21:.4,27:.4,28:.45,29:.55,31:.45,
 35:.45,36:3.3,37:.6,39:.4,41:.5,42:.65,43:.4,44:.6,46:.55,47:5.5,48:.8,49:.75,50:.5,51:.65,52:.5,53:4.8,55:.45,57:3.1,58:.45,59:.5,61:.5,
 63:.45,64:.5,66:.45,68:.45,69:.7,70:.4,71:.6,72:.6,73:.6,76:.45,78:.55,80:.7,81:.45,82:.85,84:.45,85:.45,86:.95,87:.5,
 92:.5,93:.6,94:.65,95:.45,97:.45,98:.45,99:.5,102:.6,103:4.6,106:.45,109:.45,110:.5,112:.45,113:.6,115:.45,117:.45,118:.55,119:.5,
 121:.45,122:.45,123:.45,126:.4,127:.65,128:.6,131:.5,132:.5,134:.6,136:.45,138:.45,139:.5,140:.45,141:.55,142:.45,143:.5,144:.4,145:.42,147:.55,148:.5,149:.55})
gap={k:(v+.1 if v<1.2 else v) for k,v in gap.items()} # a little more air: 8:30
json.dump(dict(take={str(k):v for k,v in tk.items() if v},lead=.55,g=.46,gap={str(k):v for k,v in gap.items()},tail=4.6,mus0=0),open(H+'/picks.json','w'))
d=sum(sf.info(f'{H}/w{tk[l[0]]}/raw_{l[0]:02d}.wav').duration for l in J['lines'] if l[0] in tk);G=sum(gap.get(l[0],.46) for l in J['lines'])
print('voices',round(d,1),'pauses',round(G,1),'film',round((d+G+5.15)/60,2),'min')
