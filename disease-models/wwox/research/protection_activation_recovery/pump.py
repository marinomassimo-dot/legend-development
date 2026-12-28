"""PMCA splice accounting and exploratory cross-model controls. Python 3 + NumPy.
Usage: python3 -B pump.py CACHE OUT from this directory. See pump.md.
"""
import csv,gzip,sys,re,itertools
from collections import defaultdict
from pathlib import Path
import numpy as np
from preservation import inputs,effect,REGIONS
cache,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True,parents=True)

def write(name,cols,rows):
    with (out/('pump_'+name+'.tsv')).open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split())
        for row in rows:
            w.writerow([round(float(x),7) if isinstance(x,(float,np.floating)) else x for x in row])

a,b,c='ENSMUST00000114479','ENSMUST00000088429','ENSMUST00000033744'
ann={}
seq={}
with gzip.open(cache/'Mus_musculus.GRCm38.cdna.all.fa.gz','rt') as f:
    for l in f:
        if l.startswith('>'):
            tid=l[1:].split('.')[0]
            m=re.search(r'gene_symbol:(\S+)',l)
            if m and m[1] in ('Xist','Ddx3y','Kdm5d','Eif2s3y','Uty'):ann[tid]=m[1]
        elif tid in (a,b,c):seq[tid]=seq.get(tid,'')+l.strip()
assert seq[a][:3711]+seq[a][3865:]==seq[b] and seq[b][:3711]==seq[c][:3711]
pos=defaultdict(list)
with gzip.open(cache/'gtf.gz','rt') as f:
    for l in f:
        if not (l.startswith('X\t') and 'gene_name "Atp2b3"' in l):continue
        row=l.split('\t')
        if row[2] not in ('exon','CDS'):continue
        t=re.search(r'transcript_id "(\w+)"',row[8])[1]
        pos[t,row[2]].append((int(row[3]),int(row[4])))
r=[]
for t in (a,b,c):
    xs=pos[t,'exon']
    assert len(seq[t])==sum(v-u+1 for u,v in xs)
    cds=sum(v-u+1 for u,v in pos[t,'CDS'])
    unique=sum(not any(seq[t][i:i+75] in seq[o] for o in (a,b,c) if o!=t) for i in range(len(seq[t])-74))
    r.append([t,len(seq[t]),cds//3,unique,str(xs[-2:])])
write('coding','transcript nt aa distinct_75nt last_exons',r)

micro=[];result=[]
for study in ('GSE158681','GSE158682'):
    vals=defaultdict(dict)
    with gzip.open(next(cache.glob(study+'*TPM*gz')),'rt') as f:
        reader=csv.reader(f,delimiter='\t')
        ids=next(reader)[3:]
        for row in reader:
            t=row[0].split('.')[0]
            if t not in ann and t not in seq:continue
            for i,num in zip(ids,row[3:]):
                vals[i][ann.get(t,t)]=vals[i].get(ann.get(t,t),0)+float(num)
    for model,co,ko in REGIONS[study]:
        rows=[i for i in ids if i.startswith((co,ko))]
        k=np.array([i.startswith(ko) for i in rows])
        va,vb,vc=map(np.array,zip(*[[vals[i][t] for t in (a,b,c)] for i in rows]))
        y=np.array([sum(vals[i].get(g,0) for g in ('Ddx3y','Kdm5d','Eif2s3y','Uty')) for i in rows])
        x=np.array([vals[i].get('Xist',0) for i in rows])
        p=va/(va+vb)
        for j,i in enumerate(rows):
            micro.append([model,i,va[j],vb[j],vc[j],p[j],x[j],y[j]])
        for label,v in [('inc',va),('skip',vb),('alt_end',vc),('sum',va+vb+vc),('fraction',p),('inc_over_all',va/(va+vb+vc))]:
            def contrast(z):return v[z].mean()-v[~z].mean()
            d=contrast(k)
            lo=[np.mean(v[k&(np.arange(len(v))!=i)])-np.mean(v[(~k)&(np.arange(len(v))!=i)]) for i in range(len(v))]
            perm=[contrast(np.isin(np.arange(len(v)),ix)) for ix in itertools.combinations(range(len(v)),k.sum())]
            result.append([model,label,v[~k].mean(),v[k].mean(),d,min(lo),max(lo),sum(abs(z)>=abs(d)-1e-10 for z in perm),len(perm)])
write('libraries','model library inc skip alt_end fraction Xist y_markers',micro)
write('shift','model quantity ctrl loss diff omit_min omit_max tail total',result)
rows=[]
for model,X,g,k,s in inputs(cache):
    for ref,ids in [('syn','SYN1 SNAP25 SYT1 MAP2'),('exc','SLC17A7 CAMK2A SATB2'),('inh','GAD1 GAD2 SLC32A1'),('calcium','ATP2B1 ATP2B2 ATP2B4')]:
        if not all(t in g for t in ids.split()):continue
        m=X[[g.index(i) for i in ids.split()]]
        if np.any(m<=0):continue
        for t in 'ATP2B1 ATP2B2 ATP2B3 ATP2B4 NPTN BSG EMB CKMT1 CKB SLC8A1 SLC8A2 SLC8A3 SYT7 PVALB SLC12A5 SLC16A7'.split():
            if t in ids.split() or t not in g or np.any(X[g.index(t)]<=0):continue
            rows.append([model,ref,t,*effect(np.log2(X[g.index(t)])-np.mean(np.log2(m),axis=0),k,s)[:3]])
write('panel','model ref gene ratio omit_min omit_max',rows)

# Reference panel was selected after seeing the candidate. Ranks are descriptive only.
with Path(__file__).with_name('ig1_screen.tsv').open() as f:
    data={(x['model'],x['event']):x for x in csv.DictReader(f,delimiter='\t') if x['mode']=='coding'}
pairs=[]
for (m,e),x in data.items():
    if m!='S_CTX' or ('S_HIP',e) not in data:continue
    y=data['S_HIP',e]
    pairs.append([e,x['gene'],float(x['ref_P15_minus_P7']),min(float(z['min_pair_tpm']) for z in [x,y]),float(x['change']),float(y['change'])])
write('background','event gene dev min_pair_tpm ctx hip',sorted(pairs))
