"""Illustrative sensitivity of a fixed-peak decay model, not an estimate of WWOX currents.
From this directory: python3 time183.py GTF_CACHE OUT [FASTA]
FASTA optional accessions U08261 through U08268, see cycle note.
"""
from iso181 import Path,sys,np,gzip,csv,write_table,check,itertools,digest
from collections import defaultdict
root=Path(__file__).parent

# PMID 22641781 Table 2, weighted time constants (ms) +/- SEM as printed.
# Rows N1 absent or present. Columns GluN1 C-terminal classes 1, 2, 3, 4.
avg=np.array([[2500,2300,3300,3500],[700,680,600,1100]])
se=np.array([[300,100,280,210],[36,59,50,230]])
codes=np.array([[61,62,65,67],[63,64,66,68]])
def audit(path,ids):
    lengths=defaultdict(int)
    for l in path.read_text().splitlines():
        if l.startswith('>'):i=int(l.split('|')[1][1:6])-8200
        else:lengths[i]+=len(l.strip())
    assert len(lengths)==8
    for (n,t),(_,size) in ids.items():assert lengths[codes[n,t]]==size+3

def weights(cache):
    check(cache)
    ids={}
    with open(root/'iso181_paths.tsv') as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['gene']=='Grin1':
                n,c,g=[int(r[j]) for j in ('N1_or_U','C1_or_A','long_or_full')]
                ids[n,2*(1-g)+(1-c)]=(r['transcript'],int(r['CDS_nt']))
    assert len(ids)==8
    values=[]
    for region,num,nc,nk in [('CTX',2,4,3),('HPC',1,2,3)]:
        path,=list(cache.glob('GSE15868'+str(num)+'*TPM*gz'))
        with gzip.open(path,'rt') as f:
            rd=csv.reader(f,delimiter='\t')
            names=next(rd)[3:3+nc+nk]
            keep={v[0] for v in ids.values()}
            data={r[0].split('.')[0]:np.array(r[1:3+nc+nk],float) for r in rd if r[0].split('.')[0] in keep}
        assert len(data)==8 and all('S_Ctrl' in n for n in names[:nc]) and all('S_KO' in n for n in names[nc:])
        a=np.array([[data[ids[i,j][0]] for j in range(4)] for i in range(2)])
        for label,vec in [('TPM',a[:,:,2:]),('mass_proxy',a[:,:,2:]*a[:,:,1,None])]:
            share=vec/vec.sum(axis=(0,1))
            values.append((region,label,share.transpose(2,0,1),nc))
    return ids,values

def estimate(x,tau):
    # Keep tail totals and global N1 fixed, vary their association.
    caps=x.sum(axis=1)
    n=x[:,1].sum(axis=1)
    baseline=caps@tau[0]
    diff=tau[1]-tau[0]
    def bound(order):
        take=n.copy()
        value=baseline.copy()
        for i in order:
            q=np.minimum(take,caps[:,i])
            value+=q*diff[i];take-=q
        assert np.max(np.abs(take))<1e-8
        return value
    order=np.argsort(diff)
    mid=(x*tau).sum(axis=(1,2))
    minv,maxv=bound(order),bound(order[::-1])
    assert np.all(minv<=mid+1e-6) and np.all(mid<=maxv+1e-6)
    return mid,minv,maxv

def run(cache,out,*genbank):
    ids,sets=weights(cache)
    if genbank:audit(genbank[0],ids)
    wr=[]
    for region,label,data,nc in sets:
        x=data[:nc].mean(0);y=data[nc:].mean(0)
        a,b,c=estimate(data,avg)
        first,last=a[:nc].mean(),a[nc:].mean()
        dl=b[nc:].mean()-c[:nc].mean()
        dh=c[nc:].mean()-b[:nc].mean()
        loo=[last-np.delete(a[:nc],i).mean() for i in range(nc)]+[np.delete(a[nc:],i).mean()-first for i in range(len(a)-nc)]
        stress=[]
        for s in itertools.product((-1,1),repeat=8):
            tau=avg+se*np.array(s).reshape(avg.shape)
            dt=((y-x)*tau).sum()
            stress.append(dt)
        wr.append([region,label,*[round(v,5) for v in [first,last,last-first,min(loo),max(loo),dl,dh,min(stress),max(stress),first/last]]])
    write_table(out/'time183.tsv','region weighting ctrl loss delta drop_low drop_high phase_low phase_high corner_low corner_high break_even_gain',wr)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
