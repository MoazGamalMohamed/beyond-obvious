# godet.sh 1NN [WORKERS] : detective Short: bundle, film, sound, join
n=$1; W=${2:-3}; cp /home/user/inv/tlv$n.json /home/user/anim/tlv$n.json; cd /home/user/anim; export NODE_PATH=$(npm root -g); npx esbuild srcv/v$n.js --bundle --outfile=out/v$n.js --log-level=error || exit 1
curl -s -o /dev/null localhost:8123/page.html || (setsid nohup python3 serve.py >/dev/null 2>&1 &) ; sleep 1; R=/home/user/inv/r$n; rm -rf $R
for i in $(seq $W); do node render3.js v$n.js tlv$n.json $R 1 60 16 > ${R}_$i.log 2>&1 & done; wait; grep -h ERR ${R}_*.log | sort | uniq -c
cd /home/user/inv; mkdir -p film; /tmp/w/vv/bin/python mixs.py tlv$n.json fin$n mus/Investigations.mp3 ${3:-3} film/$n.wav cue$n.py; sh join.sh $R $PWD/film/$n.wav $PWD/film/FS-E$n.mp4; rm -f film/$n.wav; echo "FILM $n"
