"""Audit witnesses and check which single discrepancy can remain after a common 5% floor.
python3 audit222.py .
"""
from bound222 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def run(out):
    x=references();t=endpoints()
    audits=read('continuous222.tsv')
    assert all(r['outcome']!='open'for r in audits)
    for r in audits:
        if r['outcome']!='witness':continue
        w=np.array([[float(r[group+'_'+k])for k in ('pv','sst','vip')]for group in ('loss','control')])
        assert np.allclose(w.sum(1),1) and w.min()>=float(r['min_weight'])-1e-6
        f=predicted(w,x[(r['light'],r['method'])])
        assert np.allclose(f,[float(r[k])for k in features],rtol=3e-5,atol=2e-6)
        err=abs(np.log2(f/t[r['model'],int(r['omit'])]))
        assert max(err[int(h)-1]for h in r['constraints'])<float(r['tolerance'])+2e-5
    for r in read('fit221.tsv'):
        if int(r['both_pass'])==0 or float(r['interior'])!=0:continue
        if float(r['tolerance']) not in (.10,.20)or int(r['omit'])!=-1:continue
        assert any(z['outcome']=='witness'and all(z[g]==r[h]for g,h in [('light','light'),('method','method'),('model','study'),('tolerance','tolerance'),('omit','omit')])and z['constraints']=='1234' and float(z['min_weight'])==0 for z in audits)
    result=[]
    for (model,j),y in t.items():
        for (case,op),mat in x.items():
            if j!=-1 and (case,op)!=('all','mean'):continue
            for k in range(4):
                z=solve(mat,y,[v for v in range(4)if k!=v],.1,.05)
                result.append([model,j,case,op,features[k],z[0],y[k],z[9+k],y[k]/z[9+k],*z[3:9]])
    save(out,'relax','model omit light method freed outcome observed example residual_factor ko_pv ko_sst ko_vip wt_pv wt_sst wt_vip',result)
if __name__=='__main__':run(Path(sys.argv[1]))
