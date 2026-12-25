# two lanes
lane() { for n in "$@"; do if [ $n = 17 ]; then FILM=/home/user/anim/ep17/film17.mp4 TEASER=/home/user/anim/ep17/case17_teaser.mp4 bash /tmp/dhgo.sh 17; elif [ $n = 18 ]; then FILM=/home/user/anim/ep18/film18.mp4 TEASER=/home/user/anim/ep18/case18_teaser.mp4 bash /tmp/dhgo.sh 18; else bash /tmp/dhgo.sh $n; fi; done; }
lane 2 4 6 8 10 12 14 17 20 22 24 & lane 3 5 7 9 11 13 15 18 19 21 23 25 & wait; echo ALLDH > /tmp/dhq.done
