"""Within-panel response of NMN versus NAD, SBI-797812 source tables.
Run python3 -B salvage.py /path/to/41467_2019_11078_MOESM4_ESM.xlsx.
Each measurement vector is separate. Omission bounds do not assume pairing.
"""
from pathlib import Path
import sys,hashlib
from statistics import mean,median
from sheet import sheets
from fraction_tables import emit

raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='eef3d7c4488e8241af0e0783ae5e07153ab0fed836330bcdd8feaad785657438'
tabs=dict(sheets(raw))
def vector(tab,col,n):
    d=tabs[tab]
    v=[float(d[col+str(i)]) for i in range(5,41)
        if str(d.get('A'+str(i),'')).isdigit() and col+str(i) in d]
    assert len(v)==n and min(v)>0
    return v
def omit(v):
    return [mean(v[:i]+v[i+1:]) for i in range(len(v))]
def change(x,y):
    # Treated over vehicle, then two extreme independent leave-one-out values
    return [mean(x)/mean(y),min(omit(x))/max(omit(y)),max(omit(x))/min(omit(y)),median(x)/median(y)]
rows=[]
def contrast(model,arm,sheet,cols,ns):
    a,b,c,d=[vector(sheet,k,n) for k,n in zip(cols,ns)]
    u=change(a,b)
    v=change(c,d)
    values=[u[0],v[0],u[0]/v[0],u[1]/v[2],u[2]/v[1],u[3]/v[3]]
    rows.append([model,arm,cols,*ns,*[round(x,6)for x in values]])
for level,x,y,n in zip(('low','intermediate','high'),'CDE','HIJ',(8,12,20)):
    contrast('A549',level,'Fig. 4a, 4b, 4c',x+'B'+y+'G',[n,35,n,32])
    contrast('myotube',level,'4g, 4h',x+'B'+y+'G',[24]*4)
contrast('A549_label','high','Fig. 4f','IHLK',[5]*4)
contrast('A549_label','FK866','Fig. 4f','JHMK',[5]*4)
emit('salvage','system arm columns n1 n2 n3 n4 NMN_FC NAD_FC relative_FC omit_low omit_high relative_median',rows)

