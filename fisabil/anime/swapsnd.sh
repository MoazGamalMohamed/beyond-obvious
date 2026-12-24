# swapsnd.sh FILM.mp4 mix.wav [rate] [extra] : new sound under finished pictures
ffmpeg -v error -y -i $1 -i $2 -map 0:v -map 1:a -c:v copy -c:a aac -b:a ${3:-256k} ${4:-} -movflags +faststart ${1%.mp4}.new.mp4 && mv ${1%.mp4}.new.mp4 $1
ffmpeg -hide_banner -nostats -i $1 -map 0:a -af ebur128=peak=true:framelog=verbose -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 | tr '\n' ' '; for s in v a; do ffprobe -v error -select_streams $s -show_entries stream=duration -of csv=p=0 $1; done | tr '\n' ' '; echo $1
