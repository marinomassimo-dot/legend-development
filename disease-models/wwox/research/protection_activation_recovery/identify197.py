"""Identifiability under an idealized additive junction model and start-specific bounds.
python3 identify197.py IG1_CACHE OUTPUT
"""
from junction197 import *
def main(cache,out):
    tx,groups,j=indexpaths(cache)
    events=sorted(set(u for q in tx.values()for u in q))
    tr=[groups[k]for k in range(1,9)]+[t for t in sorted(tx)if t not in groups.values()]
    m=np.array([[float(u in tx[t])for t in tr] for u in events])
    y=read('source196.tsv')
    coding={}
    with gzip.open(next(cache.glob('GSE158682*TPM*gz')),'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        ids=next(rd)[3:]
        for r in rd:
            k=r[0].split('.')[0]
            if k in tr:coding[k]=dict(zip(ids,map(float,r[3:])))
    h=np.array([[coding[t][i] for t in tr]for i in ids])
    assert np.all(h>=0)
    # Exact null vector for changes within complete starts.
    change=np.zeros(len(tr));change[1:5]=[1,-1,-1,1]
    assert np.allclose(m@change,0)
    v=np.eye(len(tr))
    objectives={'included_all':v[2]+v[4]+v[5],'skipped_all':v[0]+v[1]+v[3]+v[6]+v[7],
              'included_complete':v[2]+v[4],'skipped_complete':v[0]+v[1]+v[3],
              'start23':v[1]+v[2],'start45':v[3]+v[4],'start67':v[5]+v[6],
              'inc3':v[2],'inc5':v[4],'start8':v[7],'inc6':v[5]}
    # Partial row sets retain starts or all junctions overlapping the cassette.
    ps={a:j[a][0]for a in j}
    c=set([j[2][2],j[3][2],j[3][3]])
    mid=c|set(ps.values())
    scenarios={'cassette':c,'cassette_starts':mid,'all':set(events),'no_undetected':set(events)-{j[8][0]},
               'all_and_23phase':set(events)}
    cv=[]
    for scope,ss in scenarios.items():
        m0=m[[k for k,u in enumerate(events)if u in ss],:]
        if scope.endswith('phase'):m0=np.vstack([m0,v[2]])
        for label,vec in objectives.items():
            coef=np.linalg.lstsq(m0.T,vec,rcond=None)[0]
            norm=np.linalg.norm(coef@m0-vec)
            cv.append([scope,len(m0),len(tr),np.linalg.matrix_rank(m0),label,int(norm<1e-8),norm])
    write(out,'span','scope rows paths rank objective identifiable residual',cv)
    # A one-dimensional perturbation suffices to show ambiguity without data noise.
    def bounds(z):
        low=-np.minimum(z[:,1],z[:,4])
        high=np.minimum(z[:,2],z[:,3])
        a=z+low[:,None]*change
        b=z+high[:,None]*change
        assert min(a.min(),b.min())>=-1e-8
        assert np.allclose(a@m.T,b@m.T)
        return a,b
    bds=[];changes=[]
    a,b=bounds(h)
    for k,i in [(2,'inc3'),(4,'inc5')]:
        u=h[:,k-1]+h[:,k]
        x=h[:,k]/u
        left=np.minimum(a[:,k],b[:,k])/u
        right=np.maximum(a[:,k],b[:,k])/u
        for n,s in enumerate(ids):bds.append([s,i,x[n],left[n],right[n]])
        def avg(z,ii):return np.mean(z[ii])
        for omit in range(-1,len(ids)):
            p=[t for t in range(4)if t!=omit]
            q=[t for t in range(4,7)if t!=omit]
            changes.append([i,omit,avg(x,q)-avg(x,p),avg(left,q)-avg(right,p),avg(right,q)-avg(left,p)])
    write(out,'limits','sample objective estimated one_axis_min one_axis_max',bds)
    write(out,'changes','objective omit estimated one_axis_min one_axis_max',changes)
    att=[]
    for i,t in enumerate(tr):
        z=h[:,i]
        att.append([t,i+1,z[:4].mean(),z[4:].mean(),(z[:4]>0).sum(),(z[4:]>0).sum(),change[i]])
    write(out,'inputs','transcript number mean_control mean_loss pos_control pos_loss null_axis',att)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
