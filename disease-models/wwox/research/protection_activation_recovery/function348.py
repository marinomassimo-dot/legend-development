"""Public M1 Pvalb. Run python3 function348.py CACHE OUT on the cycle 265 cache."""
import sys
import csv
from pathlib import Path
import numpy as np
import join265 as src
from predict265 import features, col, countmean


def samples(cache,mode):
    src.labels['isi']='ISI coefficient of variation'
    extra='Kcns3 Kcnb1 Kcnb2 Kcnc1 Kcnc2 Kcnc3 Kcnc4 Pvalb Gria4 Acan Nptxr'.split()
    if extra[0] not in src.glist:
        src.glist[:0]=extra
    rows,files=src.read(cache,mode)
    manifest=dict(t.split()[::-1] for t in Path(src.__file__).with_suffix('.sha256').read_text().splitlines())
    assert files and all(manifest[k]==v for k,v in files.items())
    keep=[]
    for r in rows:
        if r['group']!='Pvalb' or r['r']<=0:continue
        if not all(np.isfinite(col([r],k)[0]) for k in ('age','reads','genes','quality','r','sag','v')):continue
        assert np.isclose(r['panel'],np.mean([r[x]for x in 'Gpx1 Gsr Gclc Gclm Gss'.split()]))
        keep.append(r)
    return keep


MODELS=['base','Kcns3','Kcnb1','Kcnb2','Kcnc1','Kcnc2','Kcnc3','Kcnc4','Pvalb',
        'Kcnq5','Gpx1','panel','Acan','Nptxr','Gria4','Acan+Nptxr+Gria4',
        'Kcns3+Kcnb1','Kcnq5+Gpx1','Kcnq5+panel','Kcnq5*Gpx1','Kcnq5*panel']


def fit(rows,endpoint,model,alpha):
    y=col(rows,endpoint)
    x,n=features(rows,'passive')
    ms=col(rows,'mouse')
    room=col(rows,'prep')=='room'
    assert not(set(ms[room])&set(ms[~room]))
    if model!='base':
        a=np.column_stack([col(rows,g) for g in model.replace('*','+').split('+')])
        x=np.column_stack([x[:,:n],a,x[:,n:]])
        n+=a.shape[1]
    def run(train,test):
        z=x-x[train].mean(axis=0)
        sd=z[train,:n].std(0)
        z[:,:n]/=np.where(sd<1e-8,1,sd)
        if '*' in model:
            prod=z[:,n-1]*z[:,n-2]
            z=np.column_stack([z,(prod-prod[train].mean())/max(prod[train].std(),1e-8)])
        u=z[train]
        baseline=y[train].mean()
        beta=np.linalg.solve(u.T@u+alpha*np.eye(u.shape[1]),u.T@(y[train]-baseline))
        return baseline+z[test]@beta,beta[-1] if '*' in model else beta[n-1]
    pred=np.full_like(y,np.nan)
    for m in np.unique(ms[room]):
        test=room&(ms==m)
        pred[test],_=run(room&~test,test)
    pred[~room],b=run(room,~room)
    assert np.isfinite(pred).all()
    return [countmean(((pred-y)**2)[u],ms[u]) for u in (room,~room)],b


def main(cache,out):
    with (out/'function348.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('mode endpoint alpha series cells mice model compare rmse_reference rmse_model fractional_mse_gain mice_improved training_last_slope'.split())
        for mode in ('exon','sum'):
            source=samples(cache,mode)
            for endpoint in ('isi','late','maximum','rheo'):
                rows=[r for r in source if np.isfinite(col([r],endpoint)[0])]
                for alpha in (1,10):
                    results={g:fit(rows,endpoint,g,alpha) for g in MODELS}
                    for g,(errors,slope) in results.items():
                        controls=['base']
                        if g.startswith('Kcnq5') and len(g)>6:
                            controls+=['Kcnq5',g[6:]]
                            if '*' in g:controls+=[g.replace('*','+')]
                        if g=='Kcns3+Kcnb1':controls+=['Kcns3','Kcnb1']
                        for c in controls:
                            for j,prep in enumerate(('room','warm')):
                                a=results[c][0][j]
                                b=errors[j]
                                n=sum(r['prep']==prep for r in rows)
                                stats=[a.mean()**.5,b.mean()**.5,1-b.mean()/a.mean()]
                                write([mode,endpoint,alpha,prep,n,len(b),g,c,*[round(float(v),8) for v in stats],
                                       int(sum(b<a)),round(float(slope),8) if g!='base' else 'NA'])


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
