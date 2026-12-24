#!/bin/bash
# Rebuild the working folder from public sources (all free for commercial use). Run inside fisabil/anime.
set -e
npm install --silent
mkdir -p vrm mus assets
for z in hairsample_male base_male; do curl -sL -A "Mozilla/5.0" -o /tmp/$z.zip https://opengameart.org/sites/default/files/$z.zip; unzip -oq /tmp/$z.zip -d /tmp/$z; done   # VRoid sample characters, CC0
find /tmp/hairsample_male -name '*.vrm' -exec cp {} vrm/HairSample_Male.vrm \; ; find /tmp/base_male -name '*.vrm' -exec cp {} vrm/Base_Male.vrm \;
curl -s -A "Mozilla/5.0" -o mus/Investigations.mp3 https://incompetech.com/music/royalty-free/mp3-royaltyfree/Investigations.mp3   # Kevin MacLeod, CC BY 4.0
(cd assets && python3 get.py Lantern_01 ArmChair_01 brass_candleholders GothicBed_01 wooden_bookshelf_worn book_encyclopedia_set_01 food_apple_01 fancy_picture_frame_01 wine_barrel_01 brass_vase_01)   # Poly Haven, CC0
# mo/*.vrma = the few motions used (Quaternius + KayKit, CC0, converted to VRMA; more: huggingface.co/datasets/Sanami/open-vrma)
echo "then: python3 serve.py &   ./b.sh   node render.js tl.json 0 100 out.mp4"
