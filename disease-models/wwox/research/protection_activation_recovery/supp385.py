"""Apply the N6 public Repudi supplementary transformations to the priming panel, with the original input checks.
Use SUPPLEMENT_DIRECTORY OUT. Only summary data. See normalized.py for grouping."""
import sys
from pathlib import Path
src=Path(__file__).resolve().parents[1]/'inhibitory_window_20261231'
sys.path.insert(0,str(src))
import zipfile,xml.etree.ElementTree as ET,re,csv,hashlib
import numpy as np
from statistics import geometric_mean as gm
wanted=set('UNC13A UNC13B STXBP1 STXBP2 SYN2 SYN3 GAD1 GAD2 SLC32A1 SYN1 SYP SV2A PVALB KCNC1 KCNC2'.split())
from bulk import save
rows=[]
for N in [12,13]:
 p=next(Path(sys.argv[1]).rglob('*File0%d.xlsx'%N))
 assert hashlib.sha256(p.read_bytes()).hexdigest()=={12: 'fde8917f99c16b9353b5226e9b595fefdfd7236f8fe05c0555b70bdc528c8d0e', 13: 'aa56cc63d4b2888bbf47443fd4a313fb6f4f88392fb5fab57940832f8695e0d6'}[N]
 with zipfile.ZipFile(p) as f:
    txt=[''.join(z.itertext()) for z in ET.fromstring(f.read('xl/sharedStrings.xml'))]
    found={};loc={}
    for e,r in ET.iterparse(f.open('xl/worksheets/sheet1.xml')):
      if r.tag.endswith('}row'):
        fields={re.sub(r'\d','',c.get('r')):str(c.findtext('{*}v')) if c.get('t')!='s' else txt[int(c.findtext('{*}v'))] for c in r}
        if r.get('r')=='1':
            header={i:z for i,z in fields.items() if 'nrmlcount' in z.lower()}
            print(header)
        g=fields.get('B','').upper()
        if g in wanted:
            assert g not in found
            found[g]=np.array([float(fields[i]) for i in header])
            loc[g]=r.get('r')
        r.clear()
 for name,pre,region in ([('hip_S','S-','hippo'),('cortex_S','S-','cortex')] if N==12 else [('hip_global','','hippo'),('hip_N','N-','hippo'),('hip_S','S-','hippo')]):
    k,c=[[i for i,z in enumerate(header.values()) if z.upper().startswith(tuple(pre+t for t in tags)) and region in z.lower()] for tags in [('KO',),('WT','CTRL','CRTL')]]
    if min(len(k),len(c))<2:print('check',name,k,c);continue
    if wanted-set(found):raise ValueError(wanted-set(found))
    for g in sorted(wanted):
        for d in ['normalized','GAD1 GAD2 SLC32A1','SYN1 SYP SV2A','PVALB KCNC1 KCNC2','STXBP1']+(['DOC2B']if len(sys.argv)>3 else []):
            if g in d.split():continue
            val=found[g]
            if d!='normalized':
                ref=np.stack([found[v] for v in d.split()])
                if min(ref[:,k+c].flatten())<=0:continue
                val=val/np.exp(np.mean(np.log(ref),axis=0))
            if min(val[k+c])<=0:continue
            def ratio(ix):return gm(val[[j for j in k if j!=ix]])/gm(val[[j for j in c if j!=ix]])
            sub=[ratio(i) for i in k+c]
            rows.append([N,name,g,loc[g],d.replace(' ','+'),len(k),len(c),*[round(v,6)for v in [ratio(None),min(sub),max(sub)]]])
save(Path(sys.argv[2])/(sys.argv[3] if len(sys.argv)>3 else "supp385.tsv"),'file model gene row reference ko ctrl fold low high',rows)
