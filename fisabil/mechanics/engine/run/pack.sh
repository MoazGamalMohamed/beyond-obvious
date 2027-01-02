# pack.sh LNN... : a sent film encoded again at crf 21, compared, then put in place of the larger file
D=/mnt/project-files/studio/mechanics_course; O=/home/user/work/packed; mkdir -p $O
for L in "$@"; do f=$D/$L/${L}_video.mp4; o=$O/${L}_video.mp4
ffmpeg -v error -y -i $f -map 0 -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a copy -movflags +faststart $o || { echo "$L encode failed"; continue; }
a=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f); b=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $o)
ma=$(ffmpeg -v error -i $f -map 0:a -c copy -f md5 -); mb=$(ffmpeg -v error -i $o -map 0:a -c copy -f md5 -)
s=$(ffmpeg -v info -i $o -i $f -lavfi "[0:v]select='not(mod(n,150))'[x];[1:v]select='not(mod(n,150))'[y];[x][y]ssim" -an -f null - 2>&1 | grep -o "All:[0-9.]*")
echo "$L $(stat -c %s $f) -> $(stat -c %s $o) frames $a $b audio $([ "$ma" = "$mb" ] && echo same || echo DIFF) $s"; done
