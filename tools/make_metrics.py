"""Measures how wide each letter is in the font, so build.py can check text fits.
Only needed if you change the font. Needs: pip install fonttools brotli"""
import json
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

STYLES = {"title": (900, 64), "bold": (700, 100), "body": (500, 100), "big": (900, 72), "small": (600, 100)}
out = {}
for name, (wght, wdth) in STYLES.items():
    f = instancer.instantiateVariableFont(TTFont(__import__("os").path.join(__import__("os").path.dirname(__file__), "archivo-sub.woff2")), {"wght": wght, "wdth": wdth})
    upm = f["head"].unitsPerEm
    cmap = f.getBestCmap()
    hmtx = f["hmtx"]
    out[name] = {"wght": wght, "wdth": wdth, "adv": {chr(c): hmtx[g][0] / upm for c, g in cmap.items()}}
json.dump(out, open(__import__("os").path.join(__import__("os").path.dirname(__file__), "metrics.json"), "w"))
print("wrote tools/metrics.json")
