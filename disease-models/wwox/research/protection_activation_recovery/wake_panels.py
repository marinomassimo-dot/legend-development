"""Read the public PMID 39013907 source workbook. Only targeted wake panels, ZT12-18."""
import hashlib
import itertools
import io
import statistics as st
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

DIGEST = "13acdf157c27312ccc87d41f3664f1d8575b850f93535b16b4956d0054ccf819"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
data = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(data).hexdigest() != DIGEST:
    raise ValueError("Check Source Data workbook")
print("figure outcome pairs before after change positive median_change lo95 hi95 omit_min omit_max min_positive max_positive min_lo95 max_lo95".replace(" ", "\t"))
with zipfile.ZipFile(io.BytesIO(data)) as book:
    sheets = [s.attrib["name"] for s in ET.fromstring(book.read("xl/workbook.xml")).iter(NS+"sheet")]
    strings = ["".join(t.itertext()) for t in ET.fromstring(book.read("xl/sharedStrings.xml"))]
    for i in (2,3):
        assert sheets[i-1] == f"Fig. {i}"
        cells = {}
        for cell in ET.fromstring(book.read(f"xl/worksheets/sheet{i}.xml")).iter(NS+"c"):
            v = cell.findtext(NS+"v")
            if v:
                cells[cell.attrib["r"]] = strings[int(v)] if cell.attrib.get("t")=="s" else v
        for outcome,l,r in [("wake_pct","CQ","CR"),("wake_count","DS","DT"),("wake_s","EU","EV")]:
            assert cells[l+"2"] == "wake" and "ZT12-18" in cells[l+"1"]
            assert all(k+"9" not in cells for k in (l,r))
            # Paired analysis per legend. Row order is the only link, no animal IDs.
            a,b = [[float(cells[k+str(j)]) for j in range(4,9)] for k in (l,r)]
            d = [v-u for u,v in zip(a,b)]
            m = st.mean(d)
            h = 2.7764451051977987*st.stdev(d)/len(d)**0.5
            loo = [st.mean(d[:j]+d[j+1:]) for j in range(len(d))]
            # Which conclusions depend on linking rows correctly?
            bounds = []
            for perm in itertools.permutations(b):
                ds = [v-u for u,v in zip(a,perm)]
                bounds.append((sum(v>0 for v in ds),m-2.7764451051977987*st.stdev(ds)/len(ds)**0.5))
            row = [i,outcome,len(d),st.mean(a),st.mean(b),m,sum(v>0 for v in d),
                   st.median(d),m-h,m+h,min(loo),max(loo),
                   *[z for col in zip(*bounds) for z in (min(col),max(col))]]
            print("\t".join(str(round(v,5)) if isinstance(v,float) else str(v) for v in row))
