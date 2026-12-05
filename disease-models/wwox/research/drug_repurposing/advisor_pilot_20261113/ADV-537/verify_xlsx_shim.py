import sys, zipfile, re, types, runpy
import xml.etree.ElementTree as ET
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main", "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}


def col(ref):
    s = re.match(r"[A-Z]+", ref).group(0)
    n = 0
    for ch in s:
        n = n * 26 + ord(ch) - 64
    return n - 1


class Sheet:
    def __init__(self, rows):
        self.values = rows


class Book:
    def __init__(self, path):
        z = zipfile.ZipFile(path)
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
                ss.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        self.sheets = {}
        for s in wb.find("m:sheets", NS):
            tgt = rels[s.get("{%s}id" % NS["r"])].lstrip("/")
            tgt = tgt if tgt.startswith("xl/") else "xl/" + tgt
            rows = []
            for row in ET.fromstring(z.read(tgt)).iter("{%s}row" % NS["m"]):
                cells = {}
                for c in row.findall("m:c", NS):
                    v = c.find("m:v", NS)
                    t = c.get("t")
                    if v is None:
                        isel = c.find("m:is", NS)
                        val = "".join(x.text or "" for x in isel.iter("{%s}t" % NS["m"])) if isel is not None else None
                    elif t == "s":
                        val = ss[int(v.text)]
                    elif t in ("str", "inlineStr"):
                        val = v.text
                    else:
                        val = float(v.text)
                        val = int(val) if val == int(val) else val
                    cells[col(c.get("r"))] = val
                n = max(cells) + 1 if cells else 0
                rows.append(tuple(cells.get(i) for i in range(n)))
            self.sheets[s.get("name")] = Sheet(rows)

    def __getitem__(self, k):
        return self.sheets[k]


m = types.ModuleType("openpyxl")
m.load_workbook = lambda p, **kw: Book(p)
sys.modules["openpyxl"] = m
script, root = sys.argv[1], sys.argv[2]
sys.argv = [script, root]
runpy.run_path(script, run_name="__main__")
