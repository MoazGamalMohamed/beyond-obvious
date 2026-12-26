# vw.sh CODE FILMN : one picture of the joined scene + its redrawn shots -> /tmp/hh/w_CODE.jpg (nothing if it isn't joined)
rm -f /tmp/hh/w_$1.jpg /tmp/hh/s_$1.jpg /tmp/hh/v_$1.jpg; ffprobe -v error /tmp/film/$1/full.mp4 || exit 1
bash /tmp/hh/sheet.sh $1; bash /tmp/hh/lk.sh $1 $2; convert /tmp/hh/s_$1.jpg \( /tmp/hh/v_$1.jpg -resize 1998x \) -append /tmp/hh/w_$1.jpg
