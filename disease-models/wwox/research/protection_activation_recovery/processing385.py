"""Post hoc public transcript benchmark. Requires the inputs of synapsin385.py. Run with OUT."""
from synapsin385 import *
from collections import defaultdict,Counter
def prepare():
    _,paths=pinned()
    genes=set()
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt')as f:
        for line in f:
            if not line.startswith('>'):continue
            g=re.search(r'gene_symbol:(\S+)',line)
            if g:genes.add(g[1].upper())
    return paths,sorted(genes)
def wordcheck(paths,out):
    seq=defaultdict(list);label={}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt')as f:
        t=None
        for line in f:
            if line.startswith('>'):
                g=re.search(r'gene_symbol:(\S+)',line)
                t=line[1:].split('.')[0]if g and g[1].upper()in focus else None
                if t:label[t]=g[1].upper()
            elif t:seq[t].append(line.strip())
    q={k:''.join(v)for k,v in seq.items()}
    keys={k:set(v[i:i+101] for i in range(len(v)-100))for k,v in q.items()}
    freq=Counter(w for r in keys.values()for w in r)
    return {k:[len(v),len(keys[k]),sum(freq[u]==1 for u in keys[k])]for k,v in q.items()}
def main(out):
    paths,genes=prepare()
    words=wordcheck(paths,out)
    roles=[];data=[];rows=[]
    for study,c,ts in design(paths,set(genes)):
        print(study,len(ts),flush=True)
        a=np.zeros((len(genes),4,len(c)));idx={g:i for i,g in enumerate(genes)}
        n=np.zeros((len(genes),2))
        for t,(g,b,l,y)in ts.items():
            i=idx[g];test=int(b=='protein_coding')
            a[i,0]+=y;a[i,2]+=y*l;n[i,test]+=1
            if test:a[i,1]+=y;a[i,3]+=y*l
            if g in focus:
                roles.append([study,g,b,t,l,*words[t],y[c].mean(),y[~c].mean(),*summary(y,c)])
        data.append((study,c,a,n))
    support=np.logical_and.reduce([a.min((1,2))>0 for _,_,a,n in data])
    gs=np.array(genes)[support].tolist()
    def build(sub):
        reps=[];effects=[]
        for study,c,allrows,n in sub:
            x=allrows[support];m=x[:,:,c].mean(-1)
            reps.extend([np.log(m[:,0]),m[:,1]/m[:,0],np.log(m[:,2]/m[:,0]),np.log1p(n[support,0]),np.log1p(n[support,1])])
            v=np.log(x);effects.append(v[:,:,~c].mean(-1)-v[:,:,c].mean(-1))
        z=np.stack(reps,1)
        return (z-z.mean(0))/z.std(0),np.stack(effects,2)
    for panel,which in [('neuronal',[0,3]),('all',[0,1,2,3])]:
        z,fx=build([data[j]for j in which])
        for item,reference in [('UNC13A','STXBP1'),('SYN2','SYN1'),('SYN3','SYN2'),('STXBP1','SYP')]:
            i=gs.index(item);k=gs.index(reference)
            dist=np.linalg.norm(z-z[i],axis=1)
            order=[m for m in np.argsort(dist,kind='stable')if m!=i and m!=k]
            for metric,v in [('all',fx[:,0]),('coding',fx[:,1]),('weighted',fx[:,2]),('weighted_coding',fx[:,3]),('coding_share',fx[:,1]-fx[:,0])]:
                d=v-v[k]
                for group,idx in [('all',order),('near100',order[:100])]:
                    h=d[idx]
                    rows.append([panel,item,reference,metric,group,len(h),np.exp(d[i].min()),np.exp(d[i].max()),int(sum(h.max(1)<0)),int(sum(h.max(1)<=d[i].max())),int(sum((h<=d[i]).all(1))),np.exp(np.median(h.max(1)))])
    dump(out/'model385.tsv','study gene class transcript effective_length length distinct101 unique_in_panel101 ctrl_mean loss_mean ratio omit_min omit_max',roles)
    dump(out/'benchmark385.tsv','studies gene reference outcome set n min_ratio max_ratio negative_all weaker_max lower_each median_max',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
