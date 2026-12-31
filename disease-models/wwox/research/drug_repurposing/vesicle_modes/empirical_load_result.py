"""Empirical completed-interval marginals, synthetic repeated use. Preserve shared baselines."""
from tools_vt import *
import numpy as np
from itertools import product
def run(root):
    labs=sorted(root.glob('*_4096.tsv'));assert len(labs)==4
    cases=[r for r in tsv('joint_benefit.tsv') if r['action']=='1' and r['eligible']=='1']
    assert len(cases)==347
    full=[];summary=[];checks=[];audit=[]
    for f in labs:
        d=load(f,'pool requests_s gap policy stage clock change')
        assert len(d)==19200
        label=f.name.split('_')[0]
        audit.append([label,len(d),sha(f)])
        for k in (0,1):
            data=[];errs=[]
            for r in cases:
                key=tuple(r[z]for z in ('pool','rate','gap','policy','clock'))
                block=[]
                for h in range(4):
                    a=[d[(*key[:4],str(h),str(int(key[4])+k),str(i))]for i in range(1,6)]
                    assert all(v['series']==label and v['n']=='4096' for v in a)
                    assert len({v['baseline']for v in a})==1
                    gain,se=np.array([[float(v['gain']),float(v['SE'])]for v in a]).T
                    # Maximum SE by triangle inequality for two paired changes.
                    val=[*gain[:3],gain[4]-gain[3],gain[0]-gain[1]-gain[2]]
                    err=[*se[:3],se[4]+se[3],se[:3].sum()]
                    block.append((val,err))
                    if label!='SidK':assert abs(gain[3])<1e-10
                x,e=np.array(block).transpose((1,0,2))
                data.append(x);errs.append(e)
                full.append([label,'EI'[k],*key,*x.ravel(),*e.ravel()])
            y=np.array(data);e=np.array(errs)
            lo=y-3*e;hi=y+3*e
            for b,h in enumerate(['first','early','late','whole']):
                for j,u in enumerate(['post','on','off','balanced','residual']):
                    v=y[:,b,j]
                    summary.append([label,'EI'[k],h,u,len(v),*np.quantile(v,[0,.25,.5,.75,1]),(lo[:,b,j]>0).sum(),(hi[:,b,j]<0).sum()])
                for j,t in enumerate(['post','on','off','balanced']):
                    if j==0:continue
                    flip=(y[:,b,0]*y[:,b,j]<0)
                    clear=((lo[:,b,0]>0)&(hi[:,b,j]<0))|((hi[:,b,0]<0)&(lo[:,b,j]>0))
                    checks.append([label,'EI'[k],h,t,len(flip),flip.sum(),clear.sum(),np.max(np.abs(y[:,b,j]-y[:,b,0])),((lo[:,b,j]>0)&(hi[:,3,j]<0)).sum(),((lo[:,b,0]>0)&(hi[:,3,0]<0)).sum()])
    write('empirical_load_audit','series n digest',audit)
    write('empirical_load_cases','series class pool rate gap policy clock '+' '.join(e+h+'_'+s for e in ('d_','se_') for h in ('first','early','late','whole') for s in ('post','on','off','balanced','residual')),full)
    write('empirical_load_summary','series class stage variant n min q25 q50 q75 max above below',summary)
    write('empirical_load_challenge','series class stage variant n switchNominal switchClear maxDiff upVsDownWhole postUpVsDownWhole',checks)
if __name__=='__main__':run(Path(sys.argv[1]))
