import re
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def col_index(ref):
    letters = re.match(r"[A-Z]+", ref).group(0)
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n


def load(path):
    z = zipfile.ZipFile(path)
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in root.findall("m:si", NS):
            ss.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
    sheets = sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet"))
    out = {}
    for name in sheets:
        root = ET.fromstring(z.read(name))
        rows = {}
        for c in root.iter("{%s}c" % NS["m"]):
            ref = c.get("r")
            v = c.find("m:v", NS)
            if v is None:
                isel = c.find("m:is", NS)
                val = "".join(t.text or "" for t in isel.iter("{%s}t" % NS["m"])) if isel is not None else None
            elif c.get("t") == "s":
                val = ss[int(v.text)]
            else:
                val = v.text
            r = int(re.search(r"\d+", ref).group(0))
            rows.setdefault(r, {})[col_index(ref)] = val
        out[name] = rows
    return out


if __name__ == "__main__":
    data = load(sys.argv[1])
    mode = sys.argv[2] if len(sys.argv) > 2 else "labels"
    for name, rows in data.items():
        print("SHEET", name, "rows", len(rows), "max col", max(max(r) for r in rows.values()))
        if mode == "labels":
            for r in sorted(rows):
                print(r, "|", str(rows[r].get(1))[:120])
        else:
            want = [int(x) for x in mode.split(",")]
            for r in want:
                print(r, "|", [str(rows[r].get(c))[:40] for c in sorted(rows[r])][:60])
