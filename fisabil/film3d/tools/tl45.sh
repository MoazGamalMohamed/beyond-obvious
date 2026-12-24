# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F45W /tmp/film/t$n/plan.json /tmp/film/t$n/final FS-Lq$n > /tmp/film/t$n/scene.log 2>&1 || echo "n$n FAILED $(tail -1 /tmp/film/t$n/scene.log)"; tail -1 /tmp/film/t$n/scene.log; done
