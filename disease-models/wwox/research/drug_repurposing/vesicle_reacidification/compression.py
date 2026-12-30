"""Sensitivity to duplicated starts and missing controls. Illustrative weights only."""
from organoids import *
def run():
    j=read('junctions.tsv')
    names=[r['sample']for r in read('human_verified.tsv')]
    rows=[];u=[];out=[];tipping=[]
    for f in ('Cleft','Cright','Cskip'):
        block=[r for r in j if r['junction']==f]
        assert [r['sample']for r in block]==names
        for r in block:
            n=int(r['reads']);d=int(r['offsets'])
            assert 0<d<=min(n,62)
            exp=62*(1-(61/62)**n)
            rows.append([r['sample'],f,n,d,exp,d/exp,n/d])
        u.append(np.array([[int(r[m])for r in block]for m in ['reads','offsets']]))
    save('collision.tsv','sample site reads starts ideal_mean observed_over_ideal reads_per_start',rows)
    idx=([0,1],[2,3,4,5])
    def weight(alpha):
        l,r,s=[a*(1-alpha)+b*alpha for a,b in u]
        frac=(l+r)/(l+r+2*s)
        c,k,*o=omit(frac,idx)
        return c,k,k-c,*o[3:]
    for a in np.arange(0,1.001,.05):out.append([a,*weight(a)])
    save('compression.tsv','discard ctrl KO diff diff_low diff_high',out)
    for i,desc in enumerate(['full','worst_drop','first_drop'],2):
        seq=np.array([r[i+1]for r in out])
        assert np.all(np.diff(seq)>0)
        if seq[0]<0 and seq[-1]>=0:
            l,r=0.,1.
            for j in range(40):
                q=(l+r)/2
                if weight(q)[i]>=0:r=q
                else:l=q
        else:r=np.nan
        tipping.append([desc,r])
    save('compression_threshold.tsv','analysis sign_change',tipping)
    rows=[]
    for row in read('junction_allocations.tsv'):
        if row['target']!='C':continue
        c,k=float(row['control']),float(row['loss'])
        for n in (1,2):
            s=(k*(2+n)-2*c)/n
            rows.append([row['metric'],n,c,k,s,k-(2*c+n)/(2+n),k-2*c/(2+n)])
    save('missing_ctrl.tsv','method additional retained_mean KO omitted_mean_break_even low high',rows)
if __name__=='__main__':run()
