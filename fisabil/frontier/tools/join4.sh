# join4.sh FRAMES SOUND.wav OUT.mp4 A B C ... : join the stretches and add the sound
cd /tmp/w/out/$1; W=$2; O=$3; shift 3; : > list.txt; for s in "$@"; do echo "file seg_$s.mp4" >> list.txt; done; ffmpeg -v error -y -f concat -safe 0 -i list.txt -i $W -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $O
