"""Cross-section only. Aggregate separate age/region/class. Exact local joins under M21.
python3 age.py JOGLEKAR OUTPUT. Run fetch195.py and model195.py into JOGLEKAR first.
"""
from pathlib import Path
import numpy as np
from collections import defaultdict
from links import read,save
from resolution import edges
import sys,gzip,csv,hashlib,re
genes={
'Atp2b2':('30302','chr6_113755217_113755388_-'),
'Atp6v0a1':('19302','chr11_101049459_101049476_+'),
'Nptn':('32336','chr9_58618663_58619010_+'),
'Gabrg2':('20436','chr11_41913970_41913993_-'),
'Snap25':('27273','chr2_136770057_136770174_+')}
base=Path(__file__).parent
def readlong(d):
 for fname in ['model195.sha256','long195.sha256']:
    p=base.parent/'protection_activation_recovery'/fname
    if not p.exists():p=base/fname
    for ln in p.read_text().splitlines():
        h,f=ln.split()
        assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h
 selected={'ENSMUSG000000'+i:g for g,(i,_) in genes.items()}
 key=lambda s:s.split('.')[0]
 with gzip.open(d/'altExonUsage_devel_type.gz','rt') as f:
    obs=[r for r in csv.DictReader(f,delimiter='\t') if r['Exon'] in [s for _,s in genes.values()]]
 assert all(genes[selected[key(r['Gene'])]][1]==r['Exon'] for r in obs)
 direct={selected[key(r['Gene'])]:r for r in obs}
 assert len(direct)==len(obs)
 names={};ex=defaultdict(list)
 with gzip.open(d/'gencode.vM21.annotation.gtf.gz','rt') as f:
    for l in f:
        if '\texon\t' not in l:continue
        gid=key(l.split('gene_id "')[1].split('"')[0])
        if gid not in selected:continue
        k=(gid,l.split('transcript_name "')[1].split('"')[0])
        tx=(l.split('transcript_id "')[1].split('"')[0],l.split('transcript_type "')[1].split('"')[0])
        assert k not in names or names[k]==tx
        names[k]=tx
        a=l.split('\t',6)
        ex[k].append(tuple(map(int,a[3:5])))
 with gzip.open(d/'barcodes.tsv.gz','rt') as f:bar=[l.strip().split('::') for l in f]
 with gzip.open(d/'features.tsv.gz','rt') as f:feat=[(key(t[0]),t[1]) for t in csv.reader(f,delimiter='\t')]
 keep={str(i):k for i,k in enumerate(feat,1) if k[0] in selected}
 assert len(set(keep.values()))==len(keep)
 mat={k:np.zeros(len(bar)) for k in keep.values()}
 with gzip.open(d/'matrix.mtx.gz','rt')as f:
    a,b,c=map(int,next(l for l in f if not l.startswith('%')).split())
    assert (a,b)==(len(feat),len(bar))
    for n,l in enumerate(f,1):
        j,_,rest=l.partition(' ')
        if j in keep:
            ix,v=rest.split()
            mat[keep[j]][int(ix)-1]+=float(v)
    assert c==n
 maprows=[];classif={}
 for k,m in mat.items():
    g=selected[k[0]]
    p=sorted(ex[k])
    s={str(v)+':'+str(x) for (_,v),(x,_) in zip(p,p[1:])}
    hits=[r for r,w in edges[g].items()if w in s]
    cat=next((r for r in ('enter','skip','alt_enter','short_entry') if r in hits),'other')
    classif[k]=(g,cat)
    maprows.append([g,k[1],*names.get(k,('NA','NA')),cat,','.join(hits)or '-',m.sum()])
 return direct,bar,maprows,mat,classif
def run(d,o):
 direct,bar,m,mat,cl=readlong(d)
 save(o/'normal_map.tsv','gene label reference type arm junctions weight',sorted(m))
 rows=[]; by=[]
 for g in genes:
    for age,region,typ in sorted(set((r[0],r[2],r[4])for r in bar if r[4] in ['ExciteNeuron','InhibNeuron','Oligo','Astro'])):
        ii=[i for i,r in enumerate(bar)if (r[0],r[2],r[4])==(age,region,typ)]
        raw=direct.get(g,{}).get('_'.join([age,region,typ]),'NA')
        if raw!='NA':raw=float(raw)
        def num(ix):
            a=defaultdict(float)
            for k,(h,r) in cl.items():
                if h==g:a[r]+=mat[k][ix].sum()
            a1=a['enter'];b=a['skip']+a['alt_enter']+a['short_entry']
            return [a1,b,a['other'],a1/(a1+b) if a1+b>0 else 'NA']
        sub=[]
        for mouse in sorted(set(bar[i][1] for i in ii)):
            w=num([i for i in ii if bar[i][1]==mouse]);by.append([g,region,typ,age,mouse,*w])
            if w[-1]!='NA':sub.append(w[-1])
        rows.append([g,region,typ,age,raw,*num(ii),len(sub),min(sub,default='NA'),max(sub,default='NA')])
 save(o/'normal_by_label.tsv','gene area type age label A B other share',by)
 save(o/'normal.tsv','gene area type age exon A B other share labels min max',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
