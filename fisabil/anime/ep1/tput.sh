# tput.sh N NAME : deliver a redrawn teaser: words in place, copy, compare streams, clean up
N=$1; F=/mnt/project-files/samples/fs_detective/$2; cd /home/user/anim; Z=ep$N/teaserZ.mp4
V=final; T=tl.json; [ $N = 4 ] && V=final2
VOD=$V TL=$T LINES=ep$N/full.json /home/user/voice/v/bin/python ep1/chkmix.py ep$N $Z 2>&1 | tail -1
cp $Z $F; sleep 10; a=$(ffmpeg -v error -i $Z -map 0:v -map 0:a -c copy -f md5 -); b=$(ffmpeg -v error -i $F -map 0:v -map 0:a -c copy -f md5 -); [ "$a" = "$b" ] && echo "copied teaser $N md5 $(md5sum < $F | cut -c1-32)" && rm -rf segT$N $Z
