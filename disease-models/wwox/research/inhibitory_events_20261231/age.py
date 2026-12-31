"""Public GSE150123 count tables only. Line- or label-matched aggregates, no donor assignment."""
import gzip,tarfile,sys,csv,math,re,statistics as st,hashlib
from pathlib import Path
from collections import defaultdict
from ordinals import save
from scipy.stats import spearmanr
def verified(p,h):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
def measure(x):
    def div(k,l):
        a,b=x[k],x[l]
        return a/b if b else None
    y={k:div(k,'total')for k in ('GABBR2','GABBR1','ADORA1','WWOX')}
    for k,l in [('GABBR2','GABBR1'),('SLC12A5','SLC12A2'),('GRIN2A','GRIN2B')]:
        y[k+'/'+l]=div(k,l)
    for k in ('SYP','SNAP25'):
        ref=[x[g]for g in ['SYN1','SYT1',k]]
        y['ADORA1/'+k]=x['ADORA1']/st.geometric_mean(ref) if min(ref)>0 else None
        y['GABBR2/'+k]=x['GABBR2']/st.geometric_mean(ref) if min(ref)>0 else None
    return y
def load(d,iso):
    m=d/'150123.gz';t=d/'GSE150123_RAW.tar'
    verified(m,'f02bfae912706f622f550ac94b31e79744e71a45a1a3f6d79fbfcf3ed793093c')
    verified(t,'347efe3e75ba167488cbe058645ffab1a1921869bc9ef161b6106a8374470a72')
    genes='GABBR2 GABBR1 ADORA1 WWOX SLC12A5 SLC12A2 GRIN2A GRIN2B SYN1 SYT1 SYP SNAP25'.split()
    ids={}
    with gzip.open(iso/'Homo_sapiens.GRCh38.113.gtf.gz','rt') as f:
        for l in f:
            if '\tgene\t' not in l:continue
            u=l.strip().split('\t');z=dict(re.findall(r'(\w+) "([^"]+)"',u[8]))
            if z.get('gene_name')in genes and (u[0].isdigit() or u[0]=='X'):ids[z['gene_id']]=z['gene_name']
    assert len(ids)==len(genes)==len(set(ids.values())),ids
    save('age_ids.tsv','gene id',sorted((v,k)for k,v in ids.items()))
    rows=[r for r in csv.reader(gzip.open(m,'rt'),delimiter='\t') if r]
    def get(label):return next(r[1:]for r in rows if r[0]==label)
    def col(k):return next([l.split(': ',1)[1]for l in r[1:]]for r in rows if r[0]=='!Sample_characteristics_ch1' and r[1].startswith(k+':'))
    samples={Path(f).name:(label,l,b,int(day))for f,label,l,b,day in zip(get('!Sample_supplementary_file_1'),get('!Sample_title'),col('iPSc line'),col('deletion.status'),col('differentiation day'),strict=True)}
    data=[]
    with tarfile.open(t)as tar:
        assert len(samples)==len(tar.getnames())==62 and set(samples)==set(tar.getnames())
        for name,(label,l,b,day)in samples.items():
            assert label.startswith(b+'_')and label.split('_')[0]==l and int(label.split('_')[2])==day
            f=csv.reader(gzip.open(tar.extractfile(name),'rt'))
            assert next(f)[1]==label
            z={};total=0
            for key,x in f:
                n=float(x);total+=n
                if key in ids:
                    assert ids[key]not in z
                    z[ids[key]]=n
            assert len(z)==len(genes)
            data.append((l,b,day,measure(z|{'total':total})))
    return data
def run(d,iso):
    raw=load(d,iso)
    def stage(t):
        if 50<=t<=100:return 'early'
        if 140<=t<=300:return 'next'
        if t>300:return 'late'
        return 'outside'
    a=[];b=[];c=[]
    gr=['GABBR2/GABBR1','SLC12A5/SLC12A2','GRIN2A/GRIN2B','ADORA1','ADORA1/SYP']
    for i,unit in enumerate(['line','composite']):
        ids=sorted({v[i]for v in raw})
        for when in ['early','next','late','outside']:
            panel=[v for v in raw if stage(v[2])==when]
            c.append([unit,when,len(panel),len(set(x[i]for x in panel)),len(ids)])
        z=defaultdict(dict)
        for k in raw[0][3]:
            cor=[]
            for g in ids:
                clips=[(v[2],v[3][k])for v in raw if v[i]==g and v[3][k]!=None]
                y=[(t,v)for t,v in clips if t>=50]
                if len({t for t,v in y})>=3:cor.append(spearmanr(*zip(*y)).statistic)
                h={m:st.median(v for t,v in clips if stage(t)==m) for m in set(stage(t)for t,v in clips)}
                for lo,hi in [('early','next'),('early','late'),('next','late')]:
                    if lo in h and hi in h and h[lo]>0 and h[hi]>0:z[lo,hi,k][g]=h[hi]/h[lo]
            b.append([unit,k,len(cor),st.median(cor)if cor else 'NA',sum(v>0 for v in cor)])
        for (lo,hi,k),vals in sorted(z.items()):
            v=list(vals.values());gm=st.geometric_mean(v)
            a.append([unit,lo,hi,k,len(v),gm,st.median(v),sum(x>1 for x in v),sum(x>=2 for x in v),min(v),max(v)])
    save('age_bins.tsv','unit period libraries groups total_groups',c)
    save('age_pairs.tsv','unit before after target n GM median higher doubled min max',a)
    save('age_order.tsv','unit target groups median_rho positive',b)
    j=[]
    for unit in ('line','composite'):
        for lo,hi in [('early','next'),('early','late'),('next','late')]:
            t=[r for r in raw if stage(r[2])in (lo,hi)]
            i=int(unit=='composite')
            p={l for l in {r[i]for r in t}if {stage(r[2])for r in t if r[i]==l}=={lo,hi}}
            x=[]
            for label in sorted(p):
                def dif(k):
                    def med(s):
                        u=[r[3][k]for r in t if r[i]==label and stage(r[2])==s and r[3][k]!=None]
                        return st.median(u)if u else None
                    v,w=med(lo),med(hi)
                    return w/v if v and w else None
                x.append([dif(k)for k in gr])
            valid=[v for v in x if all(v[:3])]
            pos=[v for v in valid if min(v[:3])>1]
            j.append([unit,lo,hi,len(p),len(valid),len(pos),sum(v[0]>=2 for v in pos),sum(v[3]!=None and v[3]<1 for v in pos),sum(v[4]!=None and v[4]<1 for v in pos)])
    save('age_joint.tsv','unit before after pairs valid3 higher3 higher3_doubleB2 higher3_lowerA1 higher3_lowerA1syn',j)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
