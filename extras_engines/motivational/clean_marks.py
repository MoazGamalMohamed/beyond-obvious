"""Paint brand marks out of the song photos (March 2027 on) (run once after fetch_imgs.py, before rendering).

NASA photos are public domain, but some show third-party brand marks (a shirt maker's logo, a boat maker's
name, the decals on a commercial cargo ship) or a NASA logo, which the lane keeps out of its videos.
Each mark is masked and filled from the surrounding pixels (OpenCV inpainting). Flags and mission patches stay.

usage: python3 clean_marks.py [img_dir=/home/user/mot/img]
The untouched download is kept in <img_dir>/_orig/<id>.jpg and every run starts again from it.
"""
import os, sys, shutil
import numpy as np, cv2

D = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MOT_IMG_DIR", "/home/user/mot/img")
O = os.path.join(D, "_orig")


def hsv(im):
    return cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)


def local_v(im, k):
    return cv2.blur(cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 2], (k, k)).astype(int)


def in_box(cond, box):
    x0, y0, x1, y1 = box
    m = np.zeros(cond.shape, np.uint8)
    m[y0:y1, x0:x1] = cond[y0:y1, x0:x1].astype(np.uint8) * 255
    return m


def shirt_logo_glove(im):
    """iss063e087668 (Little Wins): a white shirt logo touching a leather glove. The glove is hidden while
    filling so its colour does not bleed onto the shirt, then put back."""
    h = hsv(im)
    glove = ((h[..., 1] > 80) & (h[..., 2] > 60) & (h[..., 0] > 8) & (h[..., 0] < 35)).astype(np.uint8)
    glove = cv2.morphologyEx(glove, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    box = (1620, 1100, 1765, 1195)
    mask = cv2.dilate(in_box((h[..., 2] > 70) & (h[..., 1] < 70), box), np.ones((9, 9), np.uint8))
    mask[glove > 0] = 0
    g2 = np.zeros_like(mask)
    g2[1060:1235, 1580:1845] = glove[1060:1235, 1580:1845] * 255
    out = cv2.inpaint(im, cv2.bitwise_or(mask, g2), 12, cv2.INPAINT_TELEA)
    out[glove > 0] = im[glove > 0]
    return out


def agency_tag(im):
    """iss074e0381633 (Not Alone): white lettering, with an agency logo, on a blue fabric tag."""
    h = hsv(im)
    poly = np.array([[150, 120], [200, 95], [300, 150], [295, 255], [240, 250], [150, 190]]) + [780, 2200]
    reg = np.zeros(im.shape[:2], np.uint8)
    cv2.fillPoly(reg, [poly.astype(np.int32)], 255)
    m = ((h[..., 2] > 140) & (h[..., 1] < 110)).astype(np.uint8) * 255
    mask = cv2.dilate(cv2.bitwise_and(m, reg), np.ones((5, 5), np.uint8))
    return cv2.inpaint(im, mask, 7, cv2.INPAINT_TELEA)


def crew_shirts(im):
    """iss073e0420899 (Not Alone): three light shirt logos and brand names on dark fabric."""
    v = hsv(im)[..., 2]
    bright = (v - local_v(im, 21)) > 18
    mask = np.zeros(v.shape, np.uint8)
    for box in [(1795, 700, 1845, 730), (1112, 918, 1172, 940), (2088, 820, 2158, 843)]:
        mask = np.maximum(mask, in_box(bright, box))
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
    return cv2.inpaint(im, mask, 5, cv2.INPAINT_TELEA)


def cargo_decals(im):
    """iss055e074781 (Not Alone): the maker's and the ship's name decals on a cargo spacecraft."""
    mask = np.zeros(im.shape[:2], np.uint8)
    cv2.rectangle(mask, (1724, 881), (1826, 918), 255, -1)
    cv2.rectangle(mask, (1740, 920), (1824, 961), 255, -1)
    return cv2.inpaint(im, mask, 9, cv2.INPAINT_TELEA)


def truck_logo(im):
    """KSC-2011-2128 (Not Alone): a NASA logo and red lettering on a truck behind the crowd."""
    b, g, r = [im[..., i].astype(int) for i in range(3)]
    mask = np.zeros(im.shape[:2], np.uint8)
    cv2.ellipse(mask, (424, 519), (19, 30), 0, 0, 360, 255, -1)
    red = ((r - g) > 38) & ((r - b) > 38)
    m = cv2.dilate(in_box(red, (434, 486, 515, 540)), np.ones((7, 7), np.uint8))
    return cv2.inpaint(im, cv2.bitwise_or(mask, m), 8, cv2.INPAINT_TELEA)


def boat_name(im):
    """KSC-20230727-PH-FMX01_0004 (Not Alone): the boat maker's name and badge on a grey pontoon."""
    dark = (local_v(im, 25) - hsv(im)[..., 2]) > 22
    mask = cv2.dilate(in_box(dark, (1918, 1793, 2038, 1862)), np.ones((5, 5), np.uint8))
    return cv2.inpaint(im, mask, 7, cv2.INPAINT_TELEA)


def apple_cargo(im):
    """iss038e029073 (Thank You, Apr 2027): the ship's and the maker's name decals (two white labels with red
    lettering) on a cargo spacecraft behind a floating apple, and a round emblem on the robotic arm. All are filled
    from the surface around them."""
    mask = np.zeros(im.shape[:2], np.uint8)
    cv2.rectangle(mask, (1360, 640), (1449, 712), 255, -1)
    cv2.rectangle(mask, (1360, 752), (1449, 842), 255, -1)
    cv2.circle(mask, (1551, 606), 20, 255, -1)            # a round maker's emblem on the robotic arm
    return cv2.inpaint(im, mask, 11, cv2.INPAINT_TELEA)


def suit_logo(im):
    """iss061e011882 (Stay Curious, Apr 2027): a NASA logo on the spacewalker's backpack (the flag stays).
    Covered with plain fabric from the same panel just below it (Poisson blend), so no smudge is left."""
    r = 44
    src = im[1312 - r:1312 + r, 1615 - r:1615 + r].copy()
    mask = np.zeros(src.shape[:2], np.uint8)
    cv2.circle(mask, (r, r), r - 4, 255, -1)
    return cv2.seamlessClone(src, im, mask, (1615, 1232), cv2.NORMAL_CLONE)


def scan_border(im):
    """KSC-81PC-0418 (Speak Up, Apr 2027): a scanned print; trim its white paper border."""
    h, w = im.shape[:2]
    return im[6:h - 34, 8:w - 12].copy()


def _rects(im, rects, radius=4, grow=2, red=45, blue=25):
    """Inpaint only the printed marks inside each box: red print (R well above G and B) and blue print (B above R),
    grown by a couple of pixels. The hull, its warm light and its edges stay untouched."""
    b, g, r = [im[..., k].astype(int) for k in range(3)]
    ink = ((r - np.maximum(g, b)) > red) | ((b - r) > blue)
    mask = np.zeros(im.shape[:2], np.uint8)
    for x0, y0, x1, y1 in rects:
        mask[y0:y1 + 1, x0:x1 + 1] = ink[y0:y1 + 1, x0:x1 + 1].astype(np.uint8) * 255
    mask = cv2.dilate(mask, np.ones((2 * grow + 1, 2 * grow + 1), np.uint8))
    return cv2.inpaint(im, mask, radius, cv2.INPAINT_TELEA)


def _box(im, rects, radius=3):
    """Inpaint whole boxes (each kept a pixel or two inside the hull, so its edges stay straight)."""
    mask = np.zeros(im.shape[:2], np.uint8)
    for x0, y0, x1, y1 in rects:
        cv2.rectangle(mask, (x0, y0), (x1, y1), 255, -1)
    return cv2.inpaint(im, mask, radius, cv2.INPAINT_TELEA)


def _vfill(im, rects):
    """Fill each box by blending, column by column, from the row just above it to the row just below it. On an
    upright rocket this keeps the hull's edges and shading straight where a logo was."""
    out = im.copy()
    for x0, y0, x1, y1 in rects:
        top = im[y0 - 1, x0:x1 + 1].astype(float)
        bot = im[y1 + 1, x0:x1 + 1].astype(float)
        a = np.linspace(0, 1, y1 - y0 + 3)[1:-1][:, None, None]
        out[y0:y1 + 1, x0:x1 + 1] = np.clip((1 - a) * top[None] + a * bot[None], 0, 255).astype(np.uint8)
    return out


def sls_launch_07(im):
    """SLS_MAF_20260401_ArtemisIILaunch_07 (Speak Up, Apr 2027): the NASA logos on both boosters and on the
    capsule's launch-abort cover, the agency emblems under it, and the America 250 emblems on the boosters."""
    im = _vfill(im, [(1760, 622, 1794, 698), (1849, 622, 1877, 698),       # NASA lettering on the boosters
                     (1760, 537, 1794, 566), (1849, 537, 1877, 566)])      # America 250 emblems
    return _box(im, [(1794, 231, 1809, 238), (1817, 242, 1829, 255), (1817, 256, 1827, 261)])  # abort cover


def sls_launch_3(im):
    """KSC-04012026-Artemis II_Launch-3 (Stay Curious, Apr 2027): the same marks, closer up."""
    im = _vfill(im, [(1714, 1002, 1757, 1098), (1836, 1002, 1874, 1098),   # NASA lettering on the boosters
                     (1714, 880, 1757, 920), (1836, 880, 1874, 920)])      # America 250 emblems
    return _box(im, [(1768, 452, 1789, 461), (1799, 467, 1813, 486), (1799, 486, 1817, 496)])  # abort cover

FIX = {
    "iss063e087668": shirt_logo_glove,
    "iss074e0381633": agency_tag,
    "iss073e0420899": crew_shirts,
    "iss055e074781": cargo_decals,
    "KSC-2011-2128": truck_logo,
    "KSC-20230727-PH-FMX01_0004": boat_name,
    "iss038e029073": apple_cargo,
    "iss061e011882": suit_logo,
    "KSC-81PC-0418": scan_border,
    "SLS_MAF_20260401_ArtemisIILaunch_07": sls_launch_07,
    "KSC-04012026-Artemis II_Launch-3": sls_launch_3,
}

if __name__ == "__main__":
    os.makedirs(O, exist_ok=True)
    for nid, fn in FIX.items():
        p, po = os.path.join(D, nid + ".jpg"), os.path.join(O, nid + ".jpg")
        if not os.path.exists(po):
            if not os.path.exists(p):
                print("missing", nid, "(run fetch_imgs.py first)"); continue
            shutil.copy2(p, po)
        im = cv2.imread(po, cv2.IMREAD_COLOR)
        cv2.imwrite(p, fn(im), [cv2.IMWRITE_JPEG_QUALITY, 95])
        print("cleaned", nid)
