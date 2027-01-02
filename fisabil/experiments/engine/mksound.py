# mksound.py XNN 'section starts and ends' 'answer lines' : sound.json. sections: 1-90 101-104 ... ; the section marked * is the measurement (Dreams), the last one runs to the end
import sys,json
X,secs,ans=sys.argv[1:4]; mu=[]; be=[["90-.3",[293.7,440],-17]]; A="Meditation_Impromptu_02"; B="Long_Note_Two"; D="Dreams_Become_Real"; off={A:0,B:28,D:8}; prev=B if int(X[1:])%2 else A; S=secs.split()
for i,s in enumerate(S):
    d=s.startswith('*'); a,b=s.strip('*').split('-'); last=i==len(S)-1; n=D if d or last else (A if prev==B else B); 
    if n!=D: prev=n
    mu.append([n,"0" if i==0 else a+"-.3","end" if last else b+(":e+1.2" if b=="90" else ":e+.6"),40 if last else off[n],-19 if last else -20 if d or i==0 else -21,.5 if i==0 else 1.2,2.4 if last else 1.9]); off[n]+=40
    if i: be.append([a+"-.4",[293.7,440],-17])
for a in ans.split(): be.append([a,[587.3,880],-16])
json.dump({"music":mu,"bells":be},open(f'{X}/sound.json','w'))
