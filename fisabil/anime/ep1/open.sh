cd /home/user/anim; export NODE_PATH=$(npm root -g)
for n in 28 29 30 31 32 33 34 35 36 37; do K=$((n+1)); B=main$K.js timeout 60 node stills5.js ../ep$n/tl_mock.json .25 /tmp/o$n.jpg 0 .6 1.2 2>&1 | head -3; done
