# q6.sh : film 21 again (a bell stood on a word that is not there), after film 33
cd /home/user/work/eng; L() { echo "$(date +%T) $*" >> q.log; }; while [ ! -f tmpE33/DONE4 ]; do sleep 20; done
L E21 film again; sh film.sh E21 > tmpE21/filmsh.log 2>&1; [ -s tmpE21/out/E21_video.mp4 ] && touch tmpE21/DONE4; L E21 DONE4
