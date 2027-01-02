# go.sh N [WORKERS] : bundle, film, sound, join -> film/FS-E1NN.mp4 (lecture Shorts)
cd /home/user/inv; n=$1; W=${2:-3}; mkdir -p film; npx esbuild src/e$n.js --bundle --outfile=out/e$n.js --format=iife --global-name=SH --alias:timeline=./tl$n.json --alias:three=./node_modules/three --log-level=error || exit 1
rm -rf r$n; D=$(python3 -c "import json;d=json.load(open('tl$n.json'));assert 'fake' not in d;print(d['dur'])") || exit 1
for i in $(seq $W); do node render.js e$n r$n 24 $D > r${n}_$i.log 2>&1 & done; wait; grep -h ERR r${n}_*.log | sort | uniq -c
sh L/snd.sh $n
