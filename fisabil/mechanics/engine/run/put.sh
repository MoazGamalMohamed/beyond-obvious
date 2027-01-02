# put.sh SRC DEST : copy, wait, compare the streams
cat "$1" > "$2" && echo written || echo "WRITE ERROR $2"
sleep 11; a=$(ffmpeg -v error -i "$1" -map 0 -c copy -f md5 -); b=$(ffmpeg -v error -i "$2" -map 0 -c copy -f md5 -); [ "$a" = "$b" ] && echo "equal $(stat -c %s "$2")" || echo DIFF
