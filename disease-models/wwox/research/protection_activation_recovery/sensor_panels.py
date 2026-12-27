"""Source table contrasts, no unit-level exports. Run with source directory and output directory."""
import hashlib
from itertools import combinations
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
import xlrd

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"axonal_reserve_20261225"))
from pv_transfer import save

src,out = map(Path,sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)


def check(name,digest):
    p=src/name
    if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:
        raise ValueError(f"Check source file {name}")
    return p


def cells(fig,digest):
    sheet=xlrd.open_workbook(check("elife-71424-fig"+fig+".xls",digest)).sheet_by_index(0)
    return [sheet.row_values(i) for i in range(1,sheet.nrows)
            if re.match("^AK",str(sheet.cell_value(i,0)))]


results=[]


def compare(label,a,b):
    # All assignments conditional on group size. Descriptive exchangeability benchmark only.
    v=np.r_[a,b].astype(float)
    n,m=len(a),len(b)
    observed=np.mean(b)-np.mean(a)
    picks=np.array(list(combinations(range(n+m),n)))
    t=v[picks].sum(axis=1)
    contrasts=(v.sum()-t)/m-t/n
    ext=int((abs(contrasts)>=abs(observed)-1e-10).sum())
    loo=[np.delete(b,i).mean()-np.mean(a) for i in range(m)]
    loo.extend(np.mean(b)-np.delete(a,i).mean() for i in range(n))
    results.append([label,n,m,np.mean(a),np.mean(b),observed,np.median(a),np.median(b),
                    min(loo),max(loo),ext,len(t),ext/len(t)])


raw=cells("5-data4","c0c68877e37cc4db9ad5a288675bbd1af76982de762ab6d7dd7e54d1f56fd343")
assert len(raw)==19 and all(r[2]==1 and r[3]>0 for r in raw)
wt,ko=[np.array([r[3] for r in raw if r[1]==s]) for s in ("WT","Kcnj11 KO")]
assert (len(wt),len(ko))==(9,10)
compare("cortical_normalized_firing",wt,ko)
compare("cortical_log2_firing",np.log2(wt),np.log2(ko))

series=cells("5-data2","0fa9c15c73e4f8cb7827d786405ee0cfb971e0cc784a56747e12463e65d0a6e0")
block=cells("6-data2","5b768c2915b34a70fc5a7346a3dc53b7b00555d493291160d3e0e2bc727c64b0")
high={r[0]:r[8] for r in series if r[8]!=""}
assert all(np.isclose(high[r[0]],r[2]) for r in block)
rows=[]
for i,dose in enumerate([0.1,0.5,1,2,5,10,15],2):
    vals=[r[i] for r in series if r[i]!=""]
    rows.append([dose,len(vals),np.mean(vals),np.median(vals),sum(v>1 for v in vals),
                 sum(r[i]!="" and r[8]!="" for r in series)])
save(out/"sensor_series.tsv","lactate_mM cells mean median above_baseline also_at_15mM",rows)
print("Overlapping transport block rows",len(block),"of",len(high))

z=zipfile.ZipFile(check("pnas.2416578122.sd01.xlsx",
   "0266fec4dbd8a79c742576f3799b0ac300f8074132b6ed74c2e2450a7e0fda6e"))
ns="{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
names=[i.attrib["name"] for i in ET.fromstring(z.read('xl/workbook.xml')).iter(ns+"sheet")]
ss=[''.join(t.itertext()) for t in ET.fromstring(z.read("xl/sharedStrings.xml"))]


def table(n):
    for row in ET.fromstring(z.read(f"xl/worksheets/sheet{n}.xml")).iter(ns+"row"):
        vals={}
        for c in row.findall(ns+"c"):
            v=c.findtext(ns+"v")
            if v:
                vals[c.attrib["r"]]=ss[int(v)] if c.attrib.get("t")=="s" else v
        if vals:
            yield vals


columns="BCDEFGHIJLMNOPQRS"
ids=list(table(13))[1]
d={}
for i,letter,name in [(6,"C","pyruvate_m3"),(7,"D","lactate_m3"),(11,"H","glutamine_label"),
                      (13,"J","GABA_label"),(14,"K","glutamate_label")]:
    t=list(table(i))
    assert names[i-1]=="Fig 2"+letter and ids==t[1]
    assert t[3]["A4"]==("m+3" if i<8 else "m+")
    d[i]=np.array([float(t[3][k+"4"]) for k in columns])
    compare(name,d[i][:9],d[i][9:])
for i,j,name in [(13,14,"GABA_minus_glutamate_pp"),(13,11,"GABA_minus_glutamine_pp")]:
    values=d[i]-d[j]
    compare(name,values[:9],values[9:])
save(out/"sensor_contrasts.tsv",
     "readout ctrl_n loss_n ctrl_mean loss_mean difference ctrl_median loss_median omit_min omit_max extreme assignments fraction",results)
