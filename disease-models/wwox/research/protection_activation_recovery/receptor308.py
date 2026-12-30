"""Public aggregate only. Run receptor308.py OUT from root with cycle 305 inputs."""
import csv,sys
import numpy as np
from pathlib import Path
from scipy.special import gammaln
from nucleus276 import load
from interaction249 import dump
from tissue176 import readtissue
from variant178 import counts,REGIONS
from sharing306 import baseline,coverage
HERE=Path(__file__).parent
GENES='GABRA1 GABRA2 GABRA3 GABRA4 GABRA5 GABRB2 GABRB3 GABRG2 GABRD NPTN SLC12A5 GPHN'.split()
TARGETS=GENES[:9]
def ratio(a,b):
    return a/b if b else np.nan

def detect(u,d,m):
    # P(any hit), exact sampling of m molecules without replacement
    assert np.min(d)>=m
    d=d[:,None]
    return np.where(u==0,0,np.where(d-u<m,1,-np.expm1(gammaln(d-u+1)-gammaln(d-u-m+1)+gammaln(d-m+1)-gammaln(d+1))))

def groups():
    name,z,d,ko,markers,unique,state=load(GENES)
    assert name[:len(GENES)]==GENES
    u=z[:,:len(GENES)]
    for lab in ['exc','inh']:
        h=markers[lab]
        for thr in [2,3]:
            for bins in [3,5,10]:
                for adjust in ([0,1] if lab=='exc' else [0]):
                    for floor in [500,1000,2000]:
                        use=unique&(d>=floor)&(h.sum(1)>=thr)
                        if not use.any():continue
                        key=np.searchsorted(np.quantile(d[use],np.arange(1,bins)/bins),d,side='right')
                        key=key*16+h@(2**np.arange(h.shape[1]))
                        if adjust:key=key*32+state@(2**np.arange(state.shape[1]))
                        cnt=[np.bincount(key[use&r],minlength=key.max()+1) for r in (~ko,ko)]
                        mass=np.minimum(*cnt)
                        if not mass.sum():continue
                        arms=[]
                        for arm,n in zip([~ko,ko],cnt):
                            ok=use&arm&(mass[key]>0)
                            k=key[ok];w=mass[k]/n[k]/mass.sum()
                            assert np.isclose(w.sum(),1)
                            arms.append((u[ok],d[ok],w,k))
                        yield [lab,thr,bins,adjust,floor,int(mass.sum())],arms

def nuclei(out):
    rows=[];ratios=[]
    with open(HERE/'matched305.tsv')as f:
        ref={tuple(z[k] for k in ('group','threshold','bins','state','gene')):z for z in csv.DictReader(f,delimiter='\t')if z['gene']in GENES}
    seen=[]
    for key,arms in groups():
        # sampling intensity and weighted conditional CPM among positive cells
        profiles=[]
        for u,d,w,k in arms:
            cp=(w/d)@u*1e6
            f=w@(u>0);p=w@detect(u,d,key[4])
            assert (p<=f+1e-8).all()and(p>=-1e-8).all()
            profiles.append([u.sum(0),cp,w@u*1e6/(w@d),f,p,
              np.divide(cp,f,out=np.full_like(cp,np.nan),where=f>0),
              np.divide(cp,p,out=np.full_like(cp,np.nan),where=p>0)])
        a,b=profiles
        for j,g in enumerate(GENES):
            if key[4]==500 and g in ('GABRA1','GABRA2','GABRG2','NPTN','SLC12A5','GPHN'):
                t=tuple(map(str,key[:4]+[g]));r=ref[t]
                for lab,v in [('ctrl_UMI',a[0][j]),('loss_UMI',b[0][j]),('ctrl_CPM',a[1][j]),('loss_CPM',b[1][j])]:
                    baseline(lab,v,float(r[lab]),axes=[('weight',key[-1])],reference_axes=[('weight',int(r['support']))],
                             settings=t,reference_settings=t,atol=1.1e-6)
                seen.append(t)
            rows.append(key+[g,len(arms[0][0]),len(arms[1][0]),int(a[0][j]),int(b[0][j]),a[1][j],b[1][j],
                             a[3][j],b[3][j],a[4][j],b[4][j]]+[ratio(b[i][j],a[i][j])for i in range(1,7)])
        for k in ['GABRA1','GABRA2','GABRA3','GABRA4','GABRD']:
            j=GENES.index(k)
            for refgene in ['GABRA1','GABRG2','GABRB2','GPHN','NPTN']:
                if k==refgene:continue
                l=GENES.index(refgene)
                aa,bb=[ratio(q[1][j],q[1][l])for q in profiles]
                ratios.append(key+[k,refgene,aa,bb,ratio(bb,aa)])
    audit=coverage('matched305/6 common genes',ref,seen,required=ref,available=seen)
    assert audit['status']=='complete'
    print(audit,flush=True)
    tag='group min_markers bins state floor support '
    dump(out/'detected308.tsv',tag+'gene n_control n_loss control_umi loss_umi control_cpm loss_cpm control_detect loss_detect control_rare loss_rare cpm_ratio pooled_ratio detection_ratio rare_ratio intensity_ratio rare_intensity_ratio',rows)
    dump(out/'alpha308.tsv',tag+'target denominator control loss relative',ratios)

def panels():
    for name,method,data,c,mat in readtissue(GENES+['SV2A','SYT1']):
        yield name,method,c,np.zeros(len(c)),data
    seq,t=counts()
    for r in REGIONS:
        take=np.array([i.startswith(r+'_')for i in seq])
        use=np.array(seq)[take]
        c=np.array(['P47T/P47T'not in s for s in use])
        sex=np.array(['_M'in s for s in use])
        yield 'GSE215425',r,c,sex,{g:t[g][take]for g in GENES+['SV2A','SYT1']}

def tissue(out):
    a=[];human=[]
    for study,method,ctrl,sex,values in panels():
        if study=='GSE156243':
            for key in GENES:
                v=values[key]
                human.append([key,sum(ctrl),sum(~ctrl),sum(v[ctrl]==0),sum(v[~ctrl]==0),sum(v[ctrl]),sum(v[~ctrl])])
        refs={g:values[g]for g in ['GABRA1','GABRG2','GABRB2','GPHN','NPTN']}
        refs['syn']=np.sqrt(values['SV2A']*values['SYT1'])
        for g in TARGETS:
            for name,r in refs.items():
                if g==name:continue
                x=values[g]
                def one(keep):
                    if (r[keep]<=0).any()or(x[keep]<=0).any():return np.nan
                    shifts=[]
                    for z in np.unique(sex):
                        p=keep&(sex==z)
                        if not(p&ctrl).any()or not(p&~ctrl).any():return np.nan
                        def v(s):return np.log(x[s]/r[s]).mean()
                        shifts.append(v(p&~ctrl)-v(p&ctrl))
                    return np.exp(np.mean(shifts))
                base=one(np.ones(len(x),bool))
                oth=[one(t)for t in ~np.eye(len(x),dtype=bool)]
                ok=[i for i in oth if np.isfinite(i)]
                a.append([study,method,g,name,sum(ctrl),sum(~ctrl),sum(x==0),sum(r==0),base,len(ok),min(ok,default=np.nan),max(ok,default=np.nan)])
    dump(out/'organoid308.tsv','gene control loss control_zero loss_zero control_sum loss_sum',human)
    dump(out/'context308.tsv','study method target denominator control loss target_zero ref_zero relative valid_omissions low high',a)

if __name__=='__main__':
    dest=Path(sys.argv[1]);nuclei(dest);tissue(dest)
