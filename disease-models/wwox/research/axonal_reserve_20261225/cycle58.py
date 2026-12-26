"""Public references of glial development, projected only for probe selection. Aggregate outputs."""
import csv, gzip, hashlib, sys, re
from collections import Counter
import numpy as np
from pathlib import Path
from pv_transfer import save
import astrostate
cache,zfile,out=map(Path,sys.argv[1:4])
# https://ftp.ncbi.nlm.nih.gov/geo/series/GSE73nnn/GSE73721/suppl/GSE73721_Human_and_mouse_table.csv.gz
assert hashlib.sha256(zfile.read_bytes()).hexdigest()=='140f376a5162b4d739a0e4224ce5757e7399b24fb2fce1c5f9bf0eb438d2fcef'
with gzip.open(zfile,'rt',encoding='latin-1',newline='') as f:
    tab=csv.reader(f)
    h=[v.strip() for v in next(tab)[1:]]
    zdata=[(l[0].upper(),l[1:]) for l in tab if l]
names=Counter(k for k,v in zdata)
z={}
for k,v in zdata:
    if names[k]>1:continue
    try:z[k]=np.array(v,dtype=float)
    except ValueError:continue
zidx=[[i for i,s in enumerate(h) if re.search(p,s)] for p in [r'^Fetal ctx',r'yo ctx( [12])? astro$',r'ctx neuron$',r'ctx.*oligo$',r'ctx myeloid$',r'ctx endo$']]
assert list(map(len,zidx))==[6,12,1,5,3,2]
s={}
for line in Path(__file__).with_name('nrfwindow.sha256').read_text().splitlines():
    sha,name=line.split()
    assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==sha
    if not name.startswith('GSM'):continue
    gsm,src,tag,_,day=name.split('.')[0].split('_')
    with gzip.open(cache/name,'rt') as f:
        reader=csv.reader(f)
        assert next(reader)==['Gene','FPKM']
        pairs=[(g.upper(),float(v)) for g,v in reader]
    freq=Counter(g for g,v in pairs)
    s[gsm]=(src,tag,int(day.rstrip('b')),{g:v for g,v in pairs if freq[g]==1})
def select(line,lo,hi):
    return [k for k,(src,tag,day,data) in s.items() if tag=='Hepa' and lo<=day<=hi and (not line or src==line)]
sel=[select(src,lo,hi) for src in [None,'2242-1'] for lo,hi in [(80,150),(250,500)]]
focus='HAPLN1 BCAN ACAN HAPLN4 VCAN TNR ADAMTS4 ADAMTS5 MMP9 PLAT TIMP1 TIMP2 NCAN HAS3 SLC38A3 ATP1A2 SLC1A2 SLC7A11 NPTX2'.split()
panel={'early':[],'late':[]}
ref=[]
for g in sorted(set(z).intersection(*(set(data) for _,_,_,data in s.values()))):
    f,p,*other=[np.median(z[g][ix]) for ix in zidx]
    a,b,c,d=[np.median([s[k][-1][g] for k in ks]) for ks in sel]
    label='probe'
    if g not in focus and max(p,f)>=3*max(other) and min(max(p,f),max(a,b))>=1:
        if p>=2*f and b>=2*a and d>c:label='late'
        elif f>=2*p and a>=2*b and c>d:label='early'
        if label!='probe':panel[label].append(g)
    if label!='probe' or g in focus:ref.append([g,label,f,p,max(other),a,b,c,d])
print([len(k) for k in sel],{k:len(v) for k,v in panel.items()},'absent',[g for g in focus if g not in {x[0] for x in ref}])
save(out/'cycle58_reference.tsv','gene label fetal post highest_other_median early late line_early line_late',ref)
astrostate.PANEL=sorted(set(astrostate.PANEL+focus+panel['late']+panel['early']))
r,paths,d,x,arm=astrostate.read()
rows=[]
for name,idx,t,w in astrostate.designs(r,d,x,arm):
    for k in ['early','late','probe']:
        for g in (focus if k=='probe' else panel[k]):
            if g not in x:continue
            u=x[g][idx]
            raw=np.bincount(t,weights=u*(w>0))
            cpm=np.bincount(t,weights=u*w*1e6/d[idx])/np.bincount(t,weights=w)
            rows.append([name,k,g,w.sum()/2,*raw,*cpm,cpm[1]/cpm[0] if cpm[0]>0 else 'NA'])
save(out/'cycle58_transfer.tsv','gate group gene weight ctrl_umi loss_umi ctrl_cpm loss_cpm ratio',rows)
stats=[]
for gate in sorted({v[0] for v in rows}):
    for group in panel:
        for threshold in (5,20):
            vals=[v[-1] for v in rows if v[:2]==[gate,group] and sum(v[4:6])>=threshold and v[-1]!='NA']
            if vals:stats.append([gate,group,threshold,len(vals),np.median(vals),sum(v>1 for v in vals),sum(v<.5 for v in vals)])
save(out/'cycle58_modules.tsv','gate group min_total_umi genes median above_one below_half',stats)
# Post hoc attribution checks motivated by the state-matched PLAT contrast.
import tempfile,relay
ctrl=[]
for name,idx,t,w in astrostate.designs(r,d,x,arm):
    for g in 'PLAT HAPLN1 ATP1A2 SLC1A2 SLC7A11'.split():
        u=x[g][idx]
        a=np.bincount(t,weights=(u>0)*(w>0))
        v=np.bincount(t,weights=w*np.minimum(u,1)*1e6/d[idx])/np.bincount(t,weights=w)
        q=np.bincount(t,weights=w*u)/np.bincount(t,weights=w*d[idx])
        share=[]
        for i in [0,1]:
            z=(w*u/d[idx])[t==i]
            share.append(max(z)/sum(z) if sum(z)>0 else 'NA')
        ctrl.append([name,g,*a,*share,v[1]/v[0] if v[0] else 'NA',q[1]/q[0] if q[0] else 'NA'])
save(out/'cycle58_detection.tsv','gate gene ctrl_pos ko_pos ctrl_largest ko_largest cap_one pooled_cpm',ctrl)
relay.GENES='PLAT PLAU SERPINE1 SERPINI1 PLG LRP1 TIMP1 MMP9 HAPLN1 BCAN SLC7A11 ATP1A2 SLC1A2 GRIA1 GRIA4 NPTX2'.split()
relay.REFS=['raw','ALDH1L1 SOX9 HEPACAM','GAD1 GAD2 SLC32A1','SYN1 SNAP25 SYT1 MAP2']
with tempfile.TemporaryDirectory(dir=out) as folder:
    tmp=Path(folder)
    relay.tissue(paths,tmp)
    (tmp/'relay_tissue.tsv').replace(out/'cycle58_tissue.tsv')
