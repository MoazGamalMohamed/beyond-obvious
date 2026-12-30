# joincheck.sh BLD LNN : join, decode the whole film, loudness
W=/home/user/work; . $W/bld$1.sh; F=$W/stage/$2/$2_video.mp4; sh engine/join.sh $W/film_$1 $W/mix_$1.wav $F 2>&1 | tail -2
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F | cut -d. -f1); q=$((D/4+1)); for i in 0 1 2 3; do ffmpeg -v error -ss $((i*q)) -t $((q+1)) -i $F -f null - 2>&1 & done; wait
ffmpeg -hide_banner -nostats -i $F -map 0:a -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
python3 /tmp/clicks.py $W/mix_$1.wav $F  # must stay below -30 dB
