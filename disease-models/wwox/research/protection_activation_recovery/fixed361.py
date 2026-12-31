"""Public M1 fixed-step extraction. CACHE SCRATCH OUT. Same source requirements as 357."""
from pathlib import Path
import numpy as np
from function348 import samples
from access277 import nwb
import join265 as src
from work357 import EXTRA
from predict265 import col
from collections import Counter
import csv,json,sys

def build(q,scratch,out):
    info=nwb(q)
    sha=Path(__file__).with_name('timing277.tsv').read_text().splitlines()[1].split()[-1]
    assert all(t[-1]==sha for t in info)
    extra='Kcns3 Kcnb1 Kcnb2 Kcnc1 Kcnc2 Kcnc3 Kcnc4 Pvalb Gria4 Acan Nptxr'.split()
    src.glist[:0]=list(dict.fromkeys(extra+EXTRA))
    assert len(set(src.glist))==len(src.glist)
    ref=dict(t.split()[::-1] for t in Path(src.__file__).with_suffix('.sha256').read_text().splitlines())
    with (out/'fixed361.tsv').open('w',newline='') as f,(out/'counts361.tsv').open('w',newline='') as j:
        wt=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        cov=csv.writer(j,delimiter='\t',lineterminator='\n').writerow
        wt('family prep pA denominator pulse positive_qc baseline_qc retained mice quiet_all middle_only late_only early_only both any_pre any_post'.split())
        cov('family prep pA method gene retained detected mice_total mice_detected'.split())
        for mode in ('exon','sum'):
            dat,files=src.read(q,mode)
            assert files and all(v==ref[k]for k,v in files.items())
            assert len({r['asset']for r in dat})==len(dat)
            rows=[]
            for r in dat:
                if r['r']<=0:continue
                if not all(np.isfinite(col([r],k)[0])for k in ('age','reads','genes','quality','r','sag','v')):continue
                sweeps=json.loads((q/'post'/(r['asset']+'.json')).read_text())['records']
                for p in (60,100,140):
                    w=[z for z in sweeps if z['amp']==p]
                    s={'asset':r['asset'],'group':r['group'],'prep':r['prep'],'mouse':r['mouse'],'pA':p,
                       'pulse':len(w)==1,'basic':False,'qc':False,'keep':False}
                    rows.append(s)
                    if len(w)!=1:continue
                    a=w[0]
                    s['basic']=-105<a['v']<-38 and abs(a['drift'])<5
                    s['qc']=s['basic'] and a['pre_max']<-20
                    s['keep']=s['qc'] and bool(r['good'])
                    s['pre']=a['pre_max']>=-20
                    s.update({k:r[k] for k in src.glist+['age','reads','genes','quality','r','v','sag','layer','kind','panel']})
                    s.update({k:a[k]for k in ('base','high','low','post','post_max','drift','noise')})
                    s['input_v']=a['v']
            (scratch/('fixed_'+mode+'.json')).write_text(json.dumps(rows,allow_nan=False))
            for typ in ('Pvalb','IT','Sst'):
                for prep in ('room','warm'):
                    for p in (60,100,140):
                        pool=[s for s in rows if s['group']==typ and s['pA']==p and s['prep']==prep]
                        use=[s for s in pool if s['keep']]
                        m=len(set(s['mouse'] for s in use))
                        key=[typ,prep,p]
                        if mode=='exon':
                            flags=Counter((0 if s['base'][0]==0 else 1+2*int(s['base'][3]>0)+int(s['base'][4]>0)) for s in use)
                            wt([*key,len(pool),*[sum(t[g]for t in pool)for g in ('pulse','basic','qc','keep')],m,
                                *[flags[i]for i in range(5)],sum(s.get('pre',False)for s in pool),sum(s['post']>0 for s in use)])
                        for g in src.glist:
                            ok=[s for s in use if s[g]>0]
                            cov([*key,mode,g,len(use),len(ok),m,len(set(s['mouse']for s in ok))])
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
