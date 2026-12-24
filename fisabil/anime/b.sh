#!/bin/bash
# b.sh code.js out.png W H
cd /home/user/anim; export NODE_PATH=$(npm root -g); npx esbuild src/test.js --bundle --outfile=out/test.js --log-level=error && timeout 110 node run.js $1 $2 $3 $4 | grep -v LookAt
