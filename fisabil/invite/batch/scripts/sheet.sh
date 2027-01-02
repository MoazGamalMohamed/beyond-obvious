# sheet.sh N : finished film -> contact sheet of 30 even frames
cd /home/user/inv; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 film/FS-E$1.mp4); ffmpeg -v error -y -i film/FS-E$1.mp4 -vf "fps=30/$d,scale=216:-1,tile=10x3:padding=4:color=white" -frames:v 1 /tmp/ck/$1.jpg
