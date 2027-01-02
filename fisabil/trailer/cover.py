"""cover.py OUT.jpg : the cover of the trailer, 1280 x 720: the two black holes a moment before they meet, and three words"""
import sys
from PIL import Image, ImageFilter
import trailer as T
c = T.Clip(T.FR % "whisper", 8.35, (.148, .168, .62), full=True, zoom=(1., 1.), tone=1.08)
im = c.frame(0, 1).convert("RGBA"); c.close()
import numpy as np
W, H = im.size
y = np.clip((np.arange(H) / H - .55) / .36, 0, 1)[:, None] ** 1.1 * np.ones((1, W)) * 240
d = Image.new("RGBA", (W, H), (*T.DARK, 0)); d.putalpha(Image.fromarray(y.astype(np.uint8))); im.alpha_composite(d)
o = T.golden("هذا صوتهما!", 300, c=((255, 246, 214), (255, 178, 58)), glow=1.6, pad=150)
T.put(im, o, W / 2, 890)
im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=93)
