"""Public P17 matched nuclear signal, with a physical gene-span sensitivity.
Run from the root with pinned GSE158684 and mouse Ensembl 92, pass output folder.
"""
from pathlib import Path
import gzip,sys,hashlib
import numpy as np
from collections import defaultdict
from pv_transfer import save

fasta=Path('files/reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz')
assert hashlib.sha256(fasta.read_bytes()).hexdigest()=='7d2fcb0cbe069c08eff61a77a056f76baadad5f112dcc4e9dd7888832084e3e7'
spans=defaultdict(list)
with gzip.open(fasta,'rt') as stream:
    for s in stream:
        if not s.startswith('>') or ' gene_symbol:' not in s or ' transcript_biotype:protein_coding ' not in s:continue
        pos=s.split()[2].split(':')
        if pos[:2]!=['chromosome','GRCm38']:continue
        name=s.split(' gene_symbol:')[1].split()[0].upper()
        spans[name].append(int(pos[4])-int(pos[3])+1)
from collections import Counter
import numpy as np
import astrostate,relay
from pv_transfer import save
from tempfile import TemporaryDirectory
out=Path(sys.argv[1])
extra='PROX1 WFS1 GRIK4 DCX SOX11 CALB1 PDGFRA CSPG4 OLIG1 OLIG2 SOX10'.split()
targets='MCU MICU1 TMEM65 SLC8B1 LETM1 MICU2 MICU3 MCUR1 SMDT1 MCUb NPTN SLC16A7 ATP2B1 ATP2B2 ATP2B4 SLC12A5 CKMT1 CKB MPC1 MPC2 SLC25A51 SIRT3 NPTX2'.upper().split()
astrostate.PANEL=sorted(set(astrostate.PANEL+extra+targets))
r,paths,d,x,a=astrostate.read()
def hits(s):return sum((x[g]>0).astype(int) for g in s.split())
keys={**r.CLASSES,'oligo':'OLIG1 OLIG2 SOX10'}
ng=sum((hits(s)>=2).astype(int) for s in keys.values())
features=[]
def data(arm):
    def read(key):return gzip.open(next(p for p in paths if '_'+arm+'_filtered_'+key in p.name),'rt')
    with read('features') as f:names=[line.split('\t')[1].upper().strip() for line in f]
    with read('matrix') as f:
        n,nc,nz=map(int,next(l for l in f if not l.startswith('%')).split())
        feat,cell,u=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3).T
    assert len(u)==nz and len(names)==n
    assert np.array_equal(np.bincount(cell-1,weights=u,minlength=nc),d[a==int(arm=='ko')])
    return names,feat-1,cell-1,u
arrays=[data(label) for label in ('ctrl','ko')]
names=arrays[0][0]
assert arrays[1][0]==names
freq=Counter(names)
unique=np.array([freq[n]==1 and bool(n) for n in names])
rows=[]
for need,stage in [(2,"all"),(3,"all"),(2,"early_detected"),(2,"early_undetected"),(2,"calb1_detected")]:
    use=(hits(keys['exc'])>=need)&(ng==1)&(d>=500)
    if stage=="early_detected":use&=hits("DCX SOX11")>0
    if stage=="early_undetected":use&=hits("DCX SOX11")==0
    if stage=="calb1_detected":use&=hits("CALB1")>0
    arm=a[use]
    flags=[x[g][use]>0 for g in keys['exc'].split()]+[hits(s)[use]>0 for s in ['PROX1','WFS1','GRIK4','DCX SOX11','CALB1']]
    level=np.searchsorted(np.quantile(d[use],np.arange(1,10)/10),d[use],side='right')
    k=np.unique(np.column_stack([level,*flags]),axis=0,return_inverse=True)[1].ravel()
    sizes=np.bincount(k*2+arm,minlength=2*(max(k)+1)).reshape(-1,2)
    wt=np.zeros(len(d))
    wt[use]=sizes.min(1)[k]/sizes[k,arm]
    def grouped(i):
        _,g,c,u=arrays[i]
        w=wt[a==i][c]
        cp=1e6*w*u/d[a==i][c]
        return [np.bincount(g,weights=s,minlength=len(names))/sum(wt[a==i]) for s in (cp,w)]
    (v0,f0),(v1,f1)=map(grouped,[0,1])
    mean=(v0+v1)/2
    detect=(f0+f1)/2
    valid=unique&(v0>0)&(v1>0)
    ratio=np.divide(v1,v0,out=np.full_like(v1,np.nan),where=valid)
    candidates=np.where(valid&(~np.isin(names,targets)))[0]
    length=np.array([max(spans.get(g,[0])) for g in names])
    ids=candidates[length[candidates]>0]
    for g in targets:
        if freq[g]!=1:continue
        j=names.index(g)
        if not valid[j] or not length[j]:continue
        for match in ['pooled','control','pooled_no_span']:
            val,det=(v0,f0) if match=='control' else (mean,detect)
            dist=np.log(val[ids]/val[j])**2+np.log(det[ids]/det[j])**2
            if match!='pooled_no_span':dist+=np.log(length[ids]/length[j])**2
            order=ids[np.argsort(dist,kind='stable')]
            for count in [100,300,600]:
                sel=order[:count]
                limit=lambda z:np.max(abs(np.log2(z[sel]/z[j])))
                rows.append([need,stage,g,match,count,int(sum(wt)/2+.5),length[j],v0[j],v1[j],ratio[j],np.median(ratio[sel]),int((ratio[sel]<=ratio[j]).sum()),limit(val),limit(det),limit(length)])
save(out/'cycle65_spans.tsv','hits state gene match n support span wt_cpm ko_cpm ratio median le max_abs_log2_abundance max_abs_log2_detection max_abs_log2_span',rows)
