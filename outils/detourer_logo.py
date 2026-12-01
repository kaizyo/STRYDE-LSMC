#!/usr/bin/env python3
"""Détoure le logo LSMC (fond blanc -> transparent) pour l'utiliser sur fond sombre.

Usage : python3 outils/detourer_logo.py outils/source/logo-original.png docs/.gitbook/assets/lsmc-logo-transparent.png
"""
import sys

import numpy as np
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
c = np.asarray(Image.open(src).convert("RGB")).astype(float)

WHITE = 253.0   # teinte du fond du fichier d'origine
D = 130.0       # écart au blanc à partir duquel un pixel est entièrement opaque
d = np.clip(WHITE - c, 0, None).max(-1)
a = np.clip(d / D, 0, 1)
a[a < 0.07] = 0                          # supprime le léger motif du fond
safe = np.where(a > 0, a, 1)[..., None]
col = np.clip((c - (1 - a[..., None]) * WHITE) / safe, 0, 255)   # retire le liseré blanc des bords

img = Image.fromarray(np.dstack([col, a * 255]).astype(np.uint8), "RGBA")
img = img.crop(img.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
w, h = img.size
side = max(w, h)
pad = int(side * 0.04)
out = Image.new("RGBA", (side + 2 * pad, side + 2 * pad), (0, 0, 0, 0))
out.paste(img, ((side - w) // 2 + pad, (side - h) // 2 + pad), img)
out.save(dst, optimize=True)
print(dst, out.size)
