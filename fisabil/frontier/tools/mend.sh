# mend.sh RN DIR NAME : the redrawn scenes into the finished film + new sound -> out/NAME.mp4, checked, then it replaces the old one
R=$1;D=$2;O=/mnt/project-files/samples/fs_frontier/$3.mp4;T=/tmp/w/out/$3.mp4
v/bin/python tools/splice.py $R $O $T /tmp/w/$D/final.wav || exit 1
ffmpeg -nostats -i $T -vn -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep "I:\|Peak:" | tr -d '\n'
[ "$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $T)" = "$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $O)" ] || { echo FRAMES DIFFER; exit 1; }
cp $T $O && cmp $T $O && echo " $3 replaced" && rm $T
