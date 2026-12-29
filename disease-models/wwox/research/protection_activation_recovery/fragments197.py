"""What positional information can perfect short single-end fragments carry?
python3 fragments197.py IG1_CACHE OUTPUT
"""
from junction197 import *
def main(cache,out):
    tx,groups,j=indexpaths(cache)
    tr=[groups[k]for k in range(1,9)]+[t for t in sorted(tx)if t not in groups.values()]
    xx=defaultdict(list)
    with gzip.open(cache/'gtf.gz','rt')as f:
        for l in f:
            if '\texon\t' not in l or 'gene_name "Slc25a25"' not in l:continue
            t=l.split('transcript_id "')[1].split('"')[0]
            a,b=map(int,l.split('\t')[3:5])
            xx[t].append((a,b))
    # Transcript-position witnesses, no sequencing errors, mappability or coverage model.
    seq=[tuple(k for a,b in sorted(xx[t],reverse=True) for k in range(b,a-1,-1))for t in tr]
    assert all(len(s)==len(set(s))for s in seq)
    summary=[];sig=[]
    for span in (35,75,150,216,217,250):
        d=defaultdict(int)
        for i,s in enumerate(seq):
            for k in range(len(s)-span+1):
                d[s[k:k+span]] |= 1<<i
        n=Counter(d.values())
        ind=np.array([[float(bool(key&(1<<i)))for i in range(len(seq))] for key in sorted(n)])
        v=ind[:,1]-ind[:,2]-ind[:,3]+ind[:,4]
        m=np.array([n[k]for k in sorted(n)])
        assert np.allclose(ind.T@m,np.array([max(0,len(s)-span+1)for s in seq]))
        # Compare full incidence against only junction-spanning fragments.
        spans=Counter(k for s,k in d.items()if s[0]-s[-1]+1>span)
        mask=np.array([spans[k]>0 for k in sorted(n)])
        for k,r,w in zip(sorted(n),ind,v):
            if w!=0:sig.append([span,','.join(str(h+1)for h in np.where(r>0)[0]),n[k],spans[k],int(w)])
        summary.append([span,len(d),np.linalg.matrix_rank(ind),np.linalg.matrix_rank(ind[mask]),m[v!=0].sum(),
             sum(spans[k]for k,w in zip(sorted(n),v)if w!=0),*[n[1<<i]for i in range(8)]])
    write(out,'witness','length union rank rank_spliced informative informative_spliced unique1 unique2 unique3 unique4 unique5 unique6 unique7 unique8',summary)
    write(out,'signature','length paths n spliced contrast',sig)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
