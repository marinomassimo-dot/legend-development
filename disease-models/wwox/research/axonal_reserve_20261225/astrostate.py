"""Public P17 hippocampal astrocyte gates and cross-tissue Wwox RNA comparison."""
from pv_transfer import READER,save,load
import numpy as np
from pathlib import Path
import gzip,importlib.util,argparse
import contextlib,io

TARGETS='SLC7A11 NFE2L2 PGD SLC1A2 SLC1A3 SLC3A2 SLC1A1 SLC38A3 GJA1 KCNJ10 SLC2A1'.split()
ALT='SOX9 HEPACAM FGFR3 SLC1A2'.split()
EARLY='VIM FABP7 HES5 SOX2'.split()
MATURE='KCNJ10 GJB6 SLC1A2 SLC4A4'.split()
REACTIVE='GFAP SERPINA3N VIM LCN2 C3'.split()
OTHER='P2RY12 CX3CR1 PDGFRA CSPG4 PECAM1 CLDN5 RGS5 FOXJ1'.split()
PANEL=sorted(set(TARGETS+ALT+EARLY+MATURE+REACTIVE+OTHER+(
    'ALDH1L1 AQP4 GLUL ALDOC S100B SPARCL1 ACSBG1 ATP1A2 SLC6A11 LRP1 CKB CPE GPC5 '
    'GCLC GCLM GSS GSR NADK NQO1 KEAP1 G6PDX IDH1 ME1 HMOX1 GPX4 SLC16A1 SLC2A3 '
    'NADK2 NNT TXNRD1 SLC25A51 SOD2 GJA1 AIFM2 WWOX APOE MT1 MT2').split()))


def read():
    spec=importlib.util.spec_from_file_location('public_reader',READER)
    r=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths=r.check_inputs()
    required=(' '.join(r.CLASSES.values())).split()
    with gzip.open(next(p for p in paths if '_ko_filtered_features' in p.name),'rt') as f:
        names=[s.split('\t')[1].strip().upper() for s in f]
    genes=[g for g in sorted(set(PANEL+required)) if names.count(g)==1]
    d0,a=load(paths,'ctrl',genes)
    d1,b=load(paths,'ko',genes)
    d=np.r_[d0,d1]
    x={g:v for g,v in zip(genes,np.vstack([a,b]).T)}
    arm=(np.arange(len(d))>=len(d0)).astype(int)
    return r,paths,d,x,arm


def designs(r,d,x,arm):
    bits=lambda group:np.stack([x[g]>0 for g in group],axis=1)
    count=lambda group:bits(group).sum(1)
    flags=bits(r.CLASSES['astro'].split())
    other=np.any([count(v.split())>=2 for k,v in r.CLASSES.items() if k!='astro'],axis=0)
    base=(flags.sum(1)>=2)&(~other)&(d>=500)
    state=np.c_[flags,count(EARLY)>=2,count(MATURE)>=2,count(REACTIVE)>=1]
    # The state panel includes SLC1A2, so repeat without it for transporter outcomes.
    blind=np.c_[flags,count(EARLY)>=2,count([g for g in MATURE if g!='SLC1A2'])>=2,count(REACTIVE)>=1]
    for name,use,k,match in [
            ('raw',base,0,[]),('depth',base,10,[]),('exact',base,10,flags),
            ('strict',base&(flags.sum(1)>=3),10,flags),
            ('high_depth',base&(d>=1000),10,flags),
            ('expanded_exclusion',base&(count(OTHER)==0),10,flags),
            ('alternate',(d>=500)&(~other)&(count(ALT)>=2),10,bits(ALT)),
            ('state',base,10,state),('state5',base,5,state),('state20',base,20,state),
            ('no_eaat2',base,10,blind),('gfap_on',base&(x['GFAP']>0),5,flags),
            ('gfap_off',base&(x['GFAP']==0),5,flags),
            ('early',base&(count(EARLY)>=2),5,flags),('later',base&(count(EARLY)<2),5,flags)]:
        a=np.flatnonzero(use)
        y=arm[a]
        if not len(a) or len(set(y))!=2:continue
        w=np.ones(len(a))
        if k:
            depth=np.searchsorted(np.quantile(d[a],np.arange(1,k)/k),d[a],side='right')
            keys=depth[:,None] if not len(match) else np.c_[depth,match[a]]
            _,b=np.unique(keys,axis=0,return_inverse=True)
            b=b.ravel()
            sizes=np.bincount(b*2+y,minlength=2*(b.max()+1)).reshape(-1,2)
            w=sizes.min(1)[b]/sizes[b,y]
            assert np.isclose(w[y==0].sum(),w[y==1].sum())
        if w.sum()>0:
            yield name,a,y,w


def analyse(r,d,x,arm,out):
    rows=[]
    def ratio(u,v):return u/v if v>0 else 'NA'
    for name,a,y,w in designs(r,d,x,arm):
        n=np.bincount(y)
        weights=np.bincount(y,weights=w)
        support=np.bincount(y[w>0])
        for g in PANEL:
            if g not in x:continue
            u=x[g][a]
            total=np.bincount(y[w>0],weights=u[w>0]).astype(int)
            avg=lambda z:np.bincount(y,weights=w*z)/weights
            mean=avg(u*1e6/d[a])
            freq=avg(u>0)
            pseudo=avg(u)*1e6/avg(d[a])
            clipped=avg(np.minimum(u,2)*1e6/d[a])
            rows.append([name,g,*n,*support,*weights,*total,*mean,ratio(*mean[::-1]),
                         *freq,ratio(*freq[::-1]),ratio(*pseudo[::-1]),ratio(*clipped[::-1])])
    save(out/'astrostate_mouse.tsv','gate gene ctrl_n ko_n ctrl_support ko_support w0 w1 umi0 umi1 cpm0 cpm1 ratio det0 det1 det_ratio pooled_ratio capped_ratio',rows)


def tissue(r,paths,out):
    r.GENES=PANEL
    records={}
    r.write=lambda name,h,rows:records.update({name:rows})
    with contextlib.redirect_stdout(io.StringIO()):
        r.bulk(paths)
    loo={(m,g):[low,high] for m,g,v,low,high in records['deletion.tsv']}
    rows=[]
    for m,g,scope,x,y,fc,lo,hi,rel,ref in records['bulk.tsv']:
        rows.append([m,g,scope,x,y,fc,lo,hi,rel,*(loo.get((m,g),['NA','NA']) if scope=='coding' else ['NA','NA'])])
    save(out/'astrostate_tissue.tsv','series gene scope control loss ratio min max centred refit_min refit_max',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    out=p.parse_args().out
    r,paths,d,x,arm=read()
    analyse(r,d,x,arm,out)
    tissue(r,paths,out)
