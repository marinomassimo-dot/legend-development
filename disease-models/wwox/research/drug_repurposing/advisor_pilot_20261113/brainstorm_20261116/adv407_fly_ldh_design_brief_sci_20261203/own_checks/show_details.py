"""Print the BDSC detail JSONs saved in an input directory as plain text (no network).
Usage: python3 -I show_details.py <dir with bdsc_det_*.json>
"""
import glob
import html
import json
import re
import sys

for f in sorted(glob.glob(sys.argv[1].rstrip("/") + "/bdsc_det_*.json")):
    d = json.load(open(f))
    for r in d["Data"]:
        out = {}
        for k, v in r.items():
            if isinstance(v, str):
                v = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", v))).strip()
            out[k] = v
        print(f.split("/")[-1], json.dumps(out)[:1500])
        print()
