import sys, zipfile, re
import xml.etree.ElementTree as ET
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}

def load(path):
    z = zipfile.ZipFile(path)
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        r = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in r.findall("m:si", NS):
            ss.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
    wbx = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rid = {r.get("Id"): r.get("Target") for r in rels}
    sheets = {}
    for s in wbx.find("m:sheets", NS):
        t = rid[s.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")]
        t = t.lstrip("/")
        if not t.startswith("xl/"):
            t = "xl/" + t
        root = ET.fromstring(z.read(t))
        rows = []
        for row in root.iter("{%s}row" % NS["m"]):
            cells = {}
            for c in row.findall("m:c", NS):
                ref = c.get("r")
                col = re.match(r"[A-Z]+", ref).group(0)
                v = c.find("m:v", NS)
                val = None
                if c.get("t") == "inlineStr":
                    val = "".join(t.text or "" for t in c.iter("{%s}t" % NS["m"]))
                elif v is not None:
                    val = v.text
                    if c.get("t") == "s":
                        val = ss[int(val)]
                    else:
                        try:
                            val = float(val)
                        except Exception:
                            pass
                cells[col] = val
            rows.append((int(row.get("r")), cells))
        sheets[s.get("name")] = rows
    return sheets

if __name__ == "__main__":
    sh = load(sys.argv[1])
    if len(sys.argv) == 2:
        for k, v in sh.items():
            print(k, len(v))
    else:
        for rn, cells in sh[sys.argv[2]]:
            print(rn, cells)
