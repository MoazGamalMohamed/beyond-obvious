# swap.sh DIR NAME : puts the new sound under the finished film (picture untouched) and checks it
O=/mnt/project-files/samples/fs_frontier/$2.mp4; T=/tmp/w/out/$2.mp4; mkdir -p /tmp/w/out
a=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $O)
ffmpeg -v error -y -i $O -i /tmp/w/$1/final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $T
b=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $T); [ "$a" = "$b" ] || echo "FRAMES $a $b"
ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $T | tr '\n' ' '; ffmpeg -nostats -i $T -vn -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep "I:\|Peak:" | tr -d '\n'
cp $T $O && cmp $T $O && echo " $2 replaced" && rm $T
