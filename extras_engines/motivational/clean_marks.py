"""Paint brand marks out of the March 2027 song photos (run once after fetch_imgs.py, before rendering).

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


FIX = {
    "iss063e087668": shirt_logo_glove,
    "iss074e0381633": agency_tag,
    "iss073e0420899": crew_shirts,
    "iss055e074781": cargo_decals,
    "KSC-2011-2128": truck_logo,
    "KSC-20230727-PH-FMX01_0004": boat_name,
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
