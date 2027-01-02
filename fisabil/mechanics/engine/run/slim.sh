# slim.sh NAME... : voice lines of a delivered film from FLAC to Opus 128 kb/s in _work (about a third of the size); every line compared in length before the old package is replaced
D=/mnt/project-files/studio/mechanics_course/_work; X=/home/user/work/slim; for L in "$@"; do rm -rf $X; mkdir -p $X; tar xf $D/${L}_build.tar -C $X; B=$X/${L}_build/lines; n=$(ls $B/*.flac | wc -l)
ls $B/*.flac | xargs -P 3 -I{} sh -c 'f={}; ffmpeg -v error -y -i $f -c:a libopus -b:a 128k ${f%.flac}.opus && a=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f) && b=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${f%.flac}.opus) && python3 -c "import sys;sys.exit(abs($a-$b)>.03)" && rm $f'
[ $(ls $B/*.opus | wc -l) = $n ] && ! ls $B/*.flac >/dev/null 2>&1 || { echo "$L not replaced"; continue; }
tar cf $X/new.tar -C $X ${L}_build; cp $X/new.tar $D/${L}_build.tar; sleep 11; cmp $X/new.tar $D/${L}_build.tar && echo "$L $n lines $(du -m $X/new.tar | cut -f1) MB"; done; rm -rf $X
