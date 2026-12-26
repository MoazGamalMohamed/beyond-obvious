# dlv.sh N NAME : deliver film + teaser + thumbnail + text of case N, compare streams, clean up
N=$1; X=$2; D=/mnt/project-files/samples/fs_detective; cd /home/user/anim; F=$D/case${N}_${X}_full_film.mp4; T=$D/case${N}_${X}_teaser_vertical.mp4
python3 chapg.py $N > /tmp/chap$N.txt; grep -q "@@" pub/publish_case$N.txt && { echo "TEXT NOT FILLED"; exit 1; }
cp ep$N/film$N.mp4 $F; TT=$(ls ep$N/case${N}_teaser.mp4 ep$N/teaser$N.mp4 2>/dev/null | head -1); cp $TT $T; cp pub/case${N}_thumbnail.jpg $D/; cp pub/publish_case$N.txt $D/case${N}_publish_text.txt; sleep 10
h(){ ffmpeg -v error -i $1 -map 0:v -map 0:a -c copy -f md5 - | cut -d= -f2; }
a=$(h ep$N/film$N.mp4); b=$(h $F); c=$(h $TT); d=$(h $T)
[ "$a" = "$b" ] && [ "$c" = "$d" ] || { echo DIFFERENT; exit 1; }
M=/mnt/project-files/studio/fs_detective_save/md5_clean_sound.txt; { echo "case${N}_${X}_full_film.mp4 $b"; echo "case${N}_${X}_teaser_vertical.mp4 $d"; } >> $M
echo "DELIVERED $N film $b teaser $d"; rm -rf segC$N segT$N ep$N/film$N.mp4 $TT ep$N/mix.wav ep$N/pre.wav ep$N/p2.wav ep$N/pre2.wav; df -h / | tail -1 | awk '{print $4}'
