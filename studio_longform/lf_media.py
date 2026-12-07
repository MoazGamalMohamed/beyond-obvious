# -*- coding: utf-8 -*-
"""Real-photo background layer for the long-form film.

Loads the free, commercially-licensed JPGs cached by ``fetch_media.py`` into
cairo surfaces and draws them full-bleed with a slow Ken Burns move plus a
cinematic grade, so real imagery carries the narration from beat to beat.
When a beat's image is missing this module reports ``has(...) == False`` and
``build.py`` draws the vector scene instead (graceful fallback — the film
always renders).
"""
import os, hashlib, cairo
from lf_core import W, H, ease, clamp

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "assets", "media")
_STRIDE = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, W)


def slug(q):
    return hashlib.sha1(q.encode()).hexdigest()[:14]


def path_for(query):
    return os.path.join(MEDIA, slug(query) + ".jpg")


def has(query):
    return bool(query) and os.path.exists(path_for(query))


_SURF = {}


def _surface(query):
    """Load a cached JPG -> cover-fit WxH -> cairo ARGB32 surface (cached).

    cairo FORMAT_ARGB32 is B,G,R,A in memory (little-endian); alpha is opaque
    so no premultiplication is needed.  The backing buffer is kept alive in
    ``_SURF`` for the surface's lifetime.
    """
    if query in _SURF:
        return _SURF[query][0]
    from PIL import Image
    im = Image.open(path_for(query)).convert("RGB")
    iw, ih = im.size
    if (iw, ih) != (W, H):                       # cover-fit (fetch_media already does this)
        scale = max(W / iw, H / ih)
        nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
        im = im.resize((nw, nh), Image.LANCZOS)
        l, t = (nw - W) // 2, (nh - H) // 2
        im = im.crop((l, t, l + W, t + H))
    r, g, b = im.split()
    opaque = Image.new("L", im.size, 255)
    bgra = Image.merge("RGBA", (b, g, r, opaque))   # bytes come out B,G,R,A
    buf = bytearray(bgra.tobytes())
    surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, _STRIDE)
    _SURF[query] = (surf, buf)
    return surf


def draw_photo(c, query, lt, dur, seed=0):
    """Full-bleed photo with a slow Ken Burns zoom + gentle diagonal pan."""
    surf = _surface(query)
    p = ease(clamp(lt / max(dur, 0.01), 0.0, 1.0))
    z = 1.06 + 0.09 * p                              # 1.06x -> 1.15x over the beat
    dirx = 1 if (seed % 2 == 0) else -1
    diry = 1 if (seed % 3 == 0) else -1
    head = 0.5 * (z - 1.0)                            # max pan that keeps the frame covered
    px = dirx * W * head * 0.55 * p
    py = diry * H * head * 0.45 * p
    c.save()
    c.translate(W / 2 + px, H / 2 + py)
    c.scale(z, z)
    c.translate(-W / 2, -H / 2)
    c.set_source_surface(surf, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BILINEAR)
    c.paint()
    c.restore()


def grade(c, key=None):
    """Cinematic grade over a photo: top scrim, subtle accent duotone, vignette.

    Unifies exposure across stock sources and keeps overlaid type legible.
    """
    # top scrim (sits under the chapter label chip)
    g = cairo.LinearGradient(0, 0, 0, H * 0.30)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.50)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    c.set_source(g); c.rectangle(0, 0, W, H * 0.30); c.fill()
    # subtle accent duotone -> ties every photo into the chapter palette
    if key:
        from lf_scenes import pal
        a = pal(key)[1]
        c.save(); c.set_operator(cairo.OPERATOR_MULTIPLY)
        c.set_source_rgba(a[0] * 0.5 + 0.5, a[1] * 0.5 + 0.5, a[2] * 0.5 + 0.5, 0.22)
        c.rectangle(0, 0, W, H); c.fill(); c.restore()
    # cinematic vignette
    rg = cairo.RadialGradient(W / 2, H / 2, H * 0.33, W / 2, H / 2, W * 0.72)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0.0)
    rg.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    c.set_source(rg); c.paint()
