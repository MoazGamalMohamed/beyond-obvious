cd /home/user/anim; export NODE_PATH=$(npm root -g)
k=$1; node render3.js mainH.js tlF.json segF 1 150 18; node render3.js main.js tl.json segO 1 150 18; node render3.js tease.js tl.json segT 1 150 18; echo done $k
