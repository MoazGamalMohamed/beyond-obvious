# tl3.sh "01 02 ..." : timelines of film 3 scenes from the chosen takes
cd /tmp/tools; for n in $1; do python3 scene2.py /tmp/film/F11W /tmp/film/R$n/plan.json /tmp/film/R$n/final FS-R$n > /tmp/film/R$n/scene.log 2>&1 || echo "R$n FAILED $(tail -1 /tmp/film/R$n/scene.log)"; tail -1 /tmp/film/R$n/scene.log; done
