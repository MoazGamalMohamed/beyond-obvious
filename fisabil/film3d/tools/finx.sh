# finx.sh FILMDIR SCENE.py CODE NN : tween + join, copy, md5, delete frames. Refuses when a frame part is missing.
bash /tmp/fin1.sh $2 $3 > /tmp/fin_$3.log 2>&1
tr '\r' '\n' < /tmp/fin_$3.log | grep -qE "^[0-9]+ [0-9]+ \[\]" || { echo "MISSING FRAMES $3" >> /tmp/fin_$3.log; exit 1; }
N=$(tr '\r' '\n' < /tmp/fin_$3.log | grep -E "^[0-9]+ [0-9]+ \[\]" | tail -1 | cut -d' ' -f2); G=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 /tmp/film/$3/full.mp4)
[ "$G" -ge $((N-3)) ] || { echo "SHORT FILM $3: $G of $N" >> /tmp/fin_$3.log; exit 1; }
F=/tmp/film/$3/full.mp4; D=/mnt/project-files/samples/fs_films_msa/$1/scene$4.mp4
cp $F $D && a=$(ffmpeg -v error -i $F -c copy -f md5 - </dev/null) && b=$(ffmpeg -v error -i $D -c copy -f md5 - </dev/null) && echo $a $b >> /tmp/fin_$3.log && [ "$a" = "$b" ] && find /tmp/film/$3/fr \( -name '*.png' -o -name recolored \) -delete
