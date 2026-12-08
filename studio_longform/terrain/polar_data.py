# -*- coding: utf-8 -*-
"""Antarctic elevation for polar.py, from NOAA ETOPO 2022 (30 arc-second, public domain).

ETOPO 2022 comes in a "bed" version (rock under the ice sheets, from BedMachine Antarctica) and a "surface"
version (top of the ice). Both are read through NOAA's OPeNDAP server as a lat/lon window and resampled onto an
Antarctic Polar Stereographic grid (EPSG:3031, true scale at 71 S, WGS84), north/top = longitude 0.
Citation: NOAA National Centers for Environmental Information, ETOPO 2022 15 Arc-Second Global Relief Model (2022),
doi:10.25921/fd45-gt74.
"""
import math, re
import numpy as np, requests

A = 6378137.0; F = 1 / 298.257223563; E = math.sqrt(F * (2 - F))
BASE = ("https://www.ngdc.noaa.gov/thredds/dodsC/global/ETOPO2022/30s/30s_%s_elev_netcdf/"
        "ETOPO_2022_v1_30s_N90W180_%s.nc")
CREDIT = ("3D scene rendered from NOAA ETOPO 2022 elevation data (public domain; bedrock under the ice from "
          "BedMachine Antarctica)")
_PC = math.radians(71)
_TC = math.tan(math.pi / 4 - _PC / 2) / (((1 - E * math.sin(_PC)) / (1 + E * math.sin(_PC))) ** (E / 2))
_MC = math.cos(_PC) / math.sqrt(1 - E * E * math.sin(_PC) ** 2)


def fwd(lon, lat):
    """lon/lat (deg, southern hemisphere) -> EPSG:3031 x, y (metres)."""
    phi = -math.radians(lat); lam = math.radians(lon)
    t = math.tan(math.pi / 4 - phi / 2) / (((1 - E * math.sin(phi)) / (1 + E * math.sin(phi))) ** (E / 2))
    rho = A * _MC * t / _TC
    return rho * math.sin(lam), rho * math.cos(lam)


def inv(x, y):
    """EPSG:3031 x, y (arrays, metres) -> lon, lat (deg)."""
    t = np.hypot(x, y) * _TC / (A * _MC)
    phi = math.pi / 2 - 2 * np.arctan(t)
    for _ in range(6):
        phi = math.pi / 2 - 2 * np.arctan(t * ((1 - E * np.sin(phi)) / (1 + E * np.sin(phi))) ** (E / 2))
    return np.degrees(np.arctan2(x, y)), -np.degrees(phi)


def _blur(a, sigma):
    if sigma <= 0:
        return a
    r = int(3 * sigma); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2); k /= k.sum()
    p = np.pad(a, r, mode="edge")
    p = np.apply_along_axis(lambda v: np.convolve(v, k, "valid"), 1, p)
    return np.apply_along_axis(lambda v: np.convolve(v, k, "valid"), 0, p).astype(np.float32)


def grid(kind, bbox_m, px, stride=2, blur=0.0):
    """kind 'bed' | 'surface'; bbox_m = [x0, y0, x1, y1]; px = [w, h]. Returns float32 metres, row 0 = top."""
    x0, y0, x1, y1 = bbox_m; W, H = px
    X, Y = np.meshgrid(np.linspace(x0, x1, W), np.linspace(y1, y0, H))
    lon, lat = inv(X, Y)
    i0 = max(0, int((lat.min() - 0.05 + 89.99583333) * 120)); i1 = min(21599, int((lat.max() + 0.05 + 89.99583333) * 120) + 1)
    j0 = max(0, int((lon.min() - 0.05 + 179.99583333) * 120)); j1 = min(43199, int((lon.max() + 0.05 + 179.99583333) * 120) + 1)
    url = BASE % (kind, kind) + ".ascii?z[%d:%d:%d][%d:%d:%d]" % (i0, stride, i1, j0, stride, j1)
    for k in range(5):
        try:
            txt = requests.get(url, headers={"User-Agent": "lf-render/1.0"}, timeout=900).text
            body = txt.split("z.z[", 1)[1]
            break
        except Exception:
            if k == 4:
                raise
            import time; time.sleep(20 * (k + 1))
    nl, nc = map(int, re.match(r"(\d+)\]\[(\d+)\]", body).groups())
    Z = np.array([list(map(float, ln.split(",")[1:])) for ln in body.split("\n")[1:nl + 1]], np.float32)
    lats = -89.99583333 + (i0 + stride * np.arange(nl)) / 120.0
    lons = -179.99583333 + (j0 + stride * np.arange(nc)) / 120.0
    fi = np.clip((lat - lats[0]) / (lats[1] - lats[0]), 0, nl - 1.001)
    fj = np.clip((lon - lons[0]) / (lons[1] - lons[0]), 0, nc - 1.001)
    i = fi.astype(int); j = fj.astype(int); di = fi - i; dj = fj - j
    out = (Z[i, j] * (1 - di) * (1 - dj) + Z[i + 1, j] * di * (1 - dj)
           + Z[i, j + 1] * (1 - di) * dj + Z[i + 1, j + 1] * di * dj)
    return _blur(out.astype(np.float32), blur)
