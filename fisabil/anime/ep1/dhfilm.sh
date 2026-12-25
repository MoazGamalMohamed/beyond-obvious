#!/bin/bash
# dhfilm.sh N "skip lines" : cleaned clips into film N (cases 2-25), new sound, same pictures; film + teaser in epN/dh/
N=$1; cd /home/user/anim; P=/home/user/voice/v/bin/python; D=/mnt/project-files/samples/fs_detective; V=final; T=tl.json; case $N in 2|4) V=final2;; 3) V=final2; T=tl2.json;; esac
F=$(ls $D | grep "^case${N}_.*full_film.mp4"); U=$(ls $D | grep "^case${N}_.*teaser_vertical.mp4"); FF=${FILM:-$D/$F}; UU=${TEASER:-$D/$U}; mkdir -p ep$N/dh
[ -f ep$N/$V/pre_dh/vo.wav ] || cp ep$N/$V/vo.wav /tmp/vo_before_$N.wav
$P ep1/dhput.py ep$N $T $V /tmp/dk$N $2 || exit 1
(cd ep$N; $P sound.py $T $V > /tmp/snd$N.log 2>&1) || { tail -3 /tmp/snd$N.log; exit 1; }; rm -f ep$N/pre.wav ep$N/p2.wav
ffmpeg -v error -y -i $FF -vn -ac 1 -ar 8000 /tmp/oa_$N.wav; ffmpeg -v error -y -i ep$N/mix.wav -ac 1 -ar 8000 /tmp/na_$N.wav
$P - $N <<'Q'
import sys,numpy as np,soundfile as sf
n=sys.argv[1];a,_=sf.read(f'/tmp/oa_{n}.wav',dtype='float32');b,_=sf.read(f'/tmp/na_{n}.wav',dtype='float32');m=min(len(a),len(b));r=[]
for k in range(0,m-16000,16000):
    x,y=a[k:k+16000],b[k:k+16000];r.append((float((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()+1e-9)),k//8000))
print('film',n,'lengths',round(len(a)/8000,2),round(len(b)/8000,2),'old and new sound, 2 s pieces: median likeness %.3f'%np.median([q[0] for q in r]),'lowest',[(round(q,2),s) for q,s in sorted(r)[:5]])
Q
rm -f /tmp/oa_$N.wav /tmp/na_$N.wav
ffmpeg -v error -y -i $FF -i ep$N/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart ep$N/dh/$F && ffmpeg -v error -y -i $UU -i ep$N/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest ep$N/dh/$U || exit 1
for f in $F $U; do VOD=$V TL=$T LINES=ep$N/full.json $P ep1/chkmix.py ep$N ep$N/dh/$f | tail -1; [ "$f" = "$F" ] && q=$FF || q=$UU; for z in $q ep$N/dh/$f; do ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $z; done | tr '\n' ' '; done
rm -f ep$N/mix.wav; echo DHDONE $N
