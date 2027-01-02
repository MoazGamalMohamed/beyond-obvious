# oldclicks.sh NAME... : rebuild the clean mix of a delivered film, compare, and where the encoder left a click put the sound in again (picture untouched)
cd /home/user/beyond-obvious/fisabil/mechanics; D=/mnt/project-files/studio/mechanics_course; X=/home/user/work/oldmix; mkdir -p $X
LIST="$*"; for L in $LIST; do case $L in L*) Q=Q${L#L};; *) Q=$L;; esac
 rm -rf $X/*; tar xf $D/_work/${L}_build.tar -C $X; B=$X/${L}_build; F=$D/$L/${L}_video.mp4
 for f in $B/lines/*.flac; do ffmpeg -v error -y -i $f -c:a pcm_s16le ${f%.*}.wav; done
 python3 engine/mix.py $Q $B/tl.json $B/lines /home/user/work/music $X/m.wav 2>&1 | tail -1; rm -rf $B
 cp $F $X/v.mp4; r=$(python3 /tmp/repair.py $X/m.wav $X/v.mp4); echo "$L before: $r"
 set -- $r; if python3 -c "import sys;sys.exit(0 if $1>-25 and $2<.003 and '$4'=='True' else 1)"; then
  ffmpeg -v error -y -i $X/v.mp4 -i $X/m.wav -map 0:v -map 1:a -c:v copy -c:a aac -aac_coder fast -aac_pns 0 -aac_is 0 -aac_tns 0 -b:a 256k -ar 48000 -movflags +faststart $X/n.mp4
  a=$(python3 /tmp/repair.py $X/m.wav $X/n.mp4); v1=$(ffmpeg -v error -i $X/v.mp4 -map 0:v -c copy -f md5 -); v2=$(ffmpeg -v error -i $X/n.mp4 -map 0:v -c copy -f md5 -)
  if [ "$v1" = "$v2" ]; then cp $X/n.mp4 $F; sleep 12; m1=$(ffmpeg -v error -i $X/n.mp4 -map 0 -c copy -f md5 -); m2=$(ffmpeg -v error -i $F -map 0 -c copy -f md5 -)
   if [ "$m1" = "$m2" ]; then echo "$L repaired: $a, folder copy same"; else cp $X/v.mp4 $X/n.mp4 /home/user/work/; echo "$L FOLDER COPY DIFFERS, both kept in work"; exit; fi; else echo "$L PICTURE DIFFERS, left alone"; fi; fi; done; rm -rf $X/*; echo END
