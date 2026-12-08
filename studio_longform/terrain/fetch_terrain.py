# -*- coding: utf-8 -*-
"""Download the real terrain for one fly-over shot and write the Blender inputs.

  python fetch_terrain.py <shot>        reads shots/<shot>.json, writes build/terrain/<shot>/{dem.npy,img.jpg,shot.json}

Sources (both public domain, U.S. Geological Survey):
  elevation  - 3DEP (The National Map) ImageServer, float32 metres
  imagery    - USGS The National Map orthoimagery (USGSImageryOnly MapServer)
A shot spec = the flyover.py shot fields plus
  "bbox": [west, south, east, north] (degrees), "dem_px": [w, h], "img_px": [w, h] (max 4096).
The map is drawn a little larger than what the camera sees, so its edges stay out of frame.
"""
import io, json, math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, requests
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
DEM = "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage"
IMG = "https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/export"
CREDIT = "3D fly-over rendered from USGS 3DEP elevation data and USGS National Map orthoimagery (public domain)"


def get(url, **params):
    for i in range(6):
        try:
            r = requests.get(url, params=params, timeout=240)
            if r.ok and len(r.content) > 10000:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(10 * (i + 1))
    raise SystemExit("download failed: " + url)


def main(name):
    spec = json.load(open(os.path.join(HERE, "shots", name + ".json")))
    out = os.path.join(HERE, "..", "build", "terrain", name); os.makedirs(out, exist_ok=True)
    if spec.get("kind") == "bio":                  # procedural shot (bio.py): nothing to download
        json.dump(spec, open(os.path.join(out, "shot.json"), "w"), indent=1); print(name, "bio"); return
    if spec.get("kind") == "polar":                # Antarctica (polar.py): NOAA ETOPO 2022 bed + ice surface
        import polar_data as pd
        px, st, bl = spec.get("px", [1000, 1000]), spec.get("stride", 2), spec.get("blur", 0.0)
        bed = pd.grid("bed", spec["bbox_m"], px, st, bl); np.save(os.path.join(out, "bed.npy"), bed)
        if spec.get("ice", True):
            np.save(os.path.join(out, "surf.npy"), pd.grid("surface", spec["bbox_m"], px, st, bl))
        json.dump(spec, open(os.path.join(out, "shot.json"), "w"), indent=1)
        print(name, "polar bed %.0f..%.0f m" % (bed.min(), bed.max())); return
    w, s, e, n = spec["bbox"]; bbox = f"{w},{s},{e},{n}"
    lat = math.radians((s + n) / 2)
    spec["km"] = [round((e - w) * 111.32 * math.cos(lat), 2), round((n - s) * 110.57, 2)]
    dw, dh = spec.get("dem_px", [1200, 1000]); iw, ih = spec.get("img_px", [4096, 3400])
    dem = Image.open(io.BytesIO(get(DEM, bbox=bbox, bboxSR=4326, imageSR=4326, size=f"{dw},{dh}", format="tiff",
                                    pixelType="F32", interpolation="RSP_BilinearInterpolation", f="image")))
    a = np.array(dem, dtype=np.float32); np.save(os.path.join(out, "dem.npy"), a)
    Image.open(io.BytesIO(get(IMG, bbox=bbox, bboxSR=4326, imageSR=4326, size=f"{iw},{ih}", format="jpg", f="image"))
               ).convert("RGB").save(os.path.join(out, "img.jpg"), quality=95)
    json.dump(spec, open(os.path.join(out, "shot.json"), "w"), indent=1)
    print(name, "dem", a.shape, "%.0f-%.0f m" % (np.nanmin(a), np.nanmax(a)), "km", spec["km"])


if __name__ == "__main__":
    main(sys.argv[1])
