# -*- coding: utf-8 -*-
"""Labelled contact sheets of every photo a topic uses (QA for clarity and watermarks).
Writes build/qa/photos_<n>.png (20 tiles each). Run after fetch_media.py."""
import os, textwrap
from PIL import Image, ImageDraw
from lf_topic import queries, NAME
import lf_media as med

OUT = os.path.join(med.HERE, "build", "qa"); os.makedirs(OUT, exist_ok=True)
qs = [q for q, _ in queries() if not med.is_clip(q)]
tw, th, cols = 384, 216, 5
for page in range(0, len(qs), 20):
    chunk = qs[page:page + 20]
    rows = (len(chunk) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (tw + 6), rows * (th + 46)), "white")
    for i, q in enumerate(chunk):
        x, y = (i % cols) * (tw + 6), (i // cols) * (th + 46)
        if med.has(q):
            sheet.paste(Image.open(med.path_for(q)).convert("RGB").resize((tw, th)), (x, y))
        else:
            ImageDraw.Draw(sheet).rectangle((x, y, x + tw, y + th), fill=(200, 60, 60))
        ImageDraw.Draw(sheet).text((x + 2, y + th + 2), "\n".join(textwrap.wrap(q, 60)[:3]), fill=(0, 0, 0))
    sheet.save(os.path.join(OUT, "%s_photos_%02d.png" % (NAME, page // 20)))
print("missing:", [q for q in qs if not med.has(q)])
