#!/bin/bash
# case 1 = opening (1606 frames, own mix) + film: only the film part has cleaned clips
cd /home/user/anim; P=/home/user/voice/v/bin/python; D=/mnt/project-files/samples/fs_detective; mkdir -p ep1/dh; F=case1_newton_full_film.mp4; U=case1_newton_teaser_vertical.mp4
$P ep1/dhput.py ep1 tlF2.json finalF /tmp/dk1 $1 || exit 1
(cd ep1; $P sound2.py tlF2.json finalF > /tmp/snd1.log 2>&1) || { tail -3 /tmp/snd1.log; exit 1; }; rm -f ep1/pre.wav ep1/p2.wav
$P - <<'Q'
import numpy as np,soundfile as sf,subprocess
m,S=sf.read('ep1/mix_all2.wav',dtype='float32');n,_=sf.read('ep1/mix2.wav',dtype='float32');h=int(round(1606/24*S));o=m[h:];k=min(len(o),len(n));x,y=o[:k],n[:k];r=[];g=float((x*y).sum()/(y*y).sum())
for a in range(0,k-2*S,2*S): u,v=x[a:a+2*S].ravel(),y[a:a+2*S].ravel();r.append((float((u*v).sum()/np.sqrt((u*u).sum()*(v*v).sum()+1e-9)),a//S))
print('gain %.3f median likeness %.3f'%(g,np.median([q[0] for q in r])),'lowest',[(round(q,2),s) for q,s in sorted(r)[:5]],len(o)/S,len(n)/S)
w=m.copy();w[h:h+k]=g*y;f=int(.05*S);t=np.linspace(0,1,f)[:,None];w[h:h+f]=o[:f]*(1-t)+g*y[:f]*t;sf.write('ep1/mix_dh.wav',w,S,subtype='PCM_16')
d=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/mnt/project-files/samples/fs_detective/case1_newton_full_film.mp4','-vn','-ac','1','-ar','8000','-f','f32le','-'],stdout=subprocess.PIPE).stdout,np.float32);z=m.mean(1)[::6];j=min(len(d),len(z));print('mix_all2 is the sound of the delivered film: %.3f'%np.corrcoef(d[:j],z[:j])[0,1])
Q
ffmpeg -v error -y -i $D/$F -i ep1/mix_dh.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart ep1/dh/$F
VOD=finalF TL=tlF2.json $P ep1/chkmix.py ep1 ep1/dh/$F -66.92 | tail -1; for z in $D/$F ep1/dh/$F; do ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $z; done | tr '\n' ' '
rm -f ep1/mix2.wav; echo DHDONE 1
