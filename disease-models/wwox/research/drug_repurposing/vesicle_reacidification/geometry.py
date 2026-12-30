"""Reconcile marginals with a distinct, already public LEGEND centered estimator. Same reads throughout."""
from common import *
import sys,itertools
def rows(p):return list(csv.DictReader(open(p),delimiter='\t'))
def main(other):
    runs=rows('human_verified.tsv')
    names='WT1 WT2 KO1 KO2 KO3 KO4'.split()
    ids=[r['run'] for r in runs]
    assert [r['sample'].upper() for r in runs]==['C'+v for v in names]
    assert ids==['SRR1245354'+str(i) for i in range(6)]
    depth=np.array([float(r['reads']) for r in runs])/1.e6
    check={r['id']:int(r['reads']) for r in rows(other/'run_check.tsv') if r['panel']=='accepted'}
    assert [check[k] for k in ids]==[int(r['reads']) for r in runs]
    def comp(v):
        return v[2:].mean()-v[:2].mean()
    out=[];counts=[];cross=[];reversal=[]
    for mask in ['all','Q20']:
        a=[r for r in rows('junction_support.tsv') if r['metric']==('reads' if mask=='all' else mask)]
        assert [r['sample'] for r in a]==[r['sample'] for r in runs]
        left,right,s=[np.array([float(r[k])for r in a]) for k in ('left','right','skip')]
        u={'sided25':((left+right)/2,s)}
        w={}
        for side in ['Cleft','Cright']:
            h=[r for r in rows(other/'a1_inputs.tsv') if r['source']=='organoid_'+mask and r['contrast']==side]
            assert [r['library'] for r in h]==names
            w[side]=np.array([[int(r[k]) for r in h]for k in ('first','second')],float)
        assert np.all(w['Cleft'][1]==w['Cright'][1])
        u['wide']=(w['Cleft']+w['Cright'])/2
        h,=[r for r in rows(other/'hs_counts.tsv') if r['source']==mask and r['event']=='ATP6V0A1:17:42507627:42508572:42508589:42513861:+']
        assert h['arm'].split()==names
        u['center31']=tuple(np.array(h[k].split(','),float) for k in ('include','skip'))
        for label,(c,s) in u.items():
            f=c/(c+s)
            if label=='center31':
                rec,=[r for r in rows(other/'hs_order.tsv') if r['source']==mask]
                assert abs(100*comp(f)-float(rec['diff_pp']))<.000051
            omits=[100*(np.delete(f[2:],i-2).mean()-f[:2].mean() if i>=2 else f[2:].mean()-f[1-i])for i in range(6)]
            a1=comp(np.log2(c/depth));a2=comp(np.log2(s/depth))
            assert abs(a1-a2-comp(np.log2(c/s)))<1.e-9
            out.append([mask,label,f[:2].mean(),f[2:].mean(),100*comp(f),min(omits),max(omits),2**a1,2**a2,a1-a2])
            for i,j in enumerate(ids):counts.append([mask,label,j,c[i],s[i],depth[i],f[i]])
        for i,j in itertools.product(u,repeat=2):
            c=u[i][0];s=u[j][1];f=c/(c+s)
            cross.append([mask,i,j,100*comp(f)])
        for k in ('sided25','wide'):
            for j in ('center31',):
                x,y=[comp(np.log2(u[j][n]/u[k][n])) for n in (0,1)]
                reversal.append([mask,k,j,x,-y,x-y])
    save('geometry_estimates.tsv','mask estimator avgWT avgKO delta_pp omit_low omit_high C_per_depth skip_per_depth delta_log2_odds',out)
    save('geometry_units.tsv','mask estimator run C skip million frac',counts)
    save('geometry_cross.tsv','mask C_rule skip_rule delta_pp',cross)
    save('geometry_leverage.tsv','mask initial alternative log2_C_contribution log2_skip_contribution sum',reversal)
if __name__=='__main__':main(Path(sys.argv[1]))
