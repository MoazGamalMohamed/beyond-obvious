# th.sh N : draw the cover of case N to /tmp/thN.jpg
cd /home/user/anim; export NODE_PATH=$(npm root -g); npx esbuild src/thumb$1.js --bundle --outfile=out/thumb$1.js --log-level=error; cd ep$1; timeout 60 node ../th.js thumb$1.js tl_mock.json /tmp/th$1.jpg 1
