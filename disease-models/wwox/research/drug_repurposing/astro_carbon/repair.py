"""MMUT support ratios versus normal development. No continuity offset or tests on nuclei."""
from pathlib import Path
import numpy as np
import sys,gzip,csv
from collections import defaultdict
import balance as ba
import stage as st
import reference as ref
P=Path(__file__).parent
pairs=[('Mmaa',g) for g in 'Mut Mmab Pcca Pccb Mcee'.split()]+[('Slc1a4','Phgdh'),('Slc13a5','Slc13a3'),('Mpc1','Mpc2'),('Glul','Slc38a3')]
pairs += [('Slc25a4',g) for g in 'Slc25a5 Atp5a1 Atp5b Cs Ndufs1 Vdac1 Pcx Atp1a2 Slc1a2 Slc1a3'.split()]
st.test=sorted(set(st.test+[s for p in pairs for s in p]))
def ratio(x,y):
    return float(x/y) if y>0 else np.nan
def clean(lst):
    return [round(float(v),5) if np.isfinite(v) else 'NA' for v in lst]
def series(inputs,additional):
    bins,z=ref.trap(inputs)
    ages=[('M7','M14','M35'),('F7','F14','F35')]
    yield 'GSE192490',(bins,z),ages
    with gzip.open(inputs/'GSE192490_data_Counts.tsv.gz','rt') as f:
        labs=next(csv.reader(f,delimiter='\t'))[1:]
    yield 'GSE192490_noS',({k:[j for j in v if '-S' not in labs[j]] for k,v in bins.items()},z),ages
    yield 'GSE161398',ref.ribo(inputs),[('P7','P14','P28')]
    with gzip.open(additional/'GSE272573_all_TPM.csv.gz','rt') as f:
        rd=csv.reader(f)
        labs=next(rd)[2:-1]
        z=defaultdict(lambda:np.zeros(len(labs)))
        for r in rd:
            if 'NA' not in r[2:-1]:
                z[ref.norm(r[-1])]+=np.array(r[2:-1],float)
    bins={k:[i for i,t in enumerate(labs) if t.startswith(k+'_')] for k in ['P7','P14','P28']}
    yield 'GSE272573',(bins,z),[('P7','P14','P28')]
def normal(inputs,additional):
    rows=[]
    for src,(bins,z),stages in series(inputs,additional):
        for first,mid,last in stages:
            for g,h in pairs:
                if g not in z or h not in z:continue
                for a,b in [(first,mid),(mid,last),(first,last)]:
                    A,B=bins[a],bins[b]
                    # Eligibility check on original positive RNA values.
                    ix=A+B
                    if min(z[g][ix])<=0 or min(z[h][ix])<=0:continue
                    log=np.log2(z[g][ix])-np.log2(z[h][ix])
                    n=len(A)
                    d=log[n:].mean()-log[:n].mean()
                    om=[log[n:].mean()-np.delete(log[:n],i).mean() for i in range(n)]
                    om += [np.delete(log[n:],j).mean()-log[:n].mean() for j in range(len(B))]
                    rows.append([src,g,h,a,b,len(A),len(B),*clean([2**d,2**min(om),2**max(om)])])
    st.e.save('normal_pair','study numerator denominator early late n_early n_late ratio omit_low omit_high',rows)
def audit(files):
    I,d,m,h,y=ba.prepare(st.prepare(files))
    rows=[]
    for gate,take in [('line3',h['line']>=3),('line4',h['line']>=4),('clean',h['flags']==0),('no_other',h['contam']==0)]:
        for mode in ['base','stage','mix','full','all']:
            for fold in (['all','a','b'] if mode=='full' else ['all']):
                w=dict(h)
                for prefix in ['early','late']:w[prefix+'all']=h[prefix+fold]
                z=ba.make(d,m,w,mode)
                def fit(keep):
                    weights,gap=ba.overlap(z[keep],y[keep])
                    out=np.zeros((2,len(y)))
                    out[:,keep]=weights
                    return out,gap
                weights,gap=fit(take)
                eff=1/(weights**2).sum(axis=1)
                dropped=[fit(take&(np.arange(len(take))!=j))[0] for j in np.flatnonzero(take)]
                drop=np.stack(dropped).reshape(-1,len(take))
                for g,t in pairs:
                    def difference(weights):
                        num=weights@m[g];den=weights@m[t]
                        return ratio(num[1]*den[0],num[0]*den[1])
                    a,b=difference(weights),difference(weights/(d-m['Ttr']))
                    top=[(weights[0]*m[g]).argmax(),(weights[1]*m[t]).argmax()]
                    bot=[(weights[0]*m[t]).argmax(),(weights[1]*m[g]).argmax()]
                    adversary=[]
                    for omit in (top,bot):
                        keep=take&~np.isin(np.arange(len(y)),omit)
                        adversary.append(difference(fit(keep)[0]))
                    x=(drop@m[g]).reshape(-1,2);v=(drop@m[t]).reshape(-1,2)
                    with np.errstate(divide='ignore',invalid='ignore'):
                        r=(x[:,1]*v[:,0])/(x[:,0]*v[:,1])
                    r=r[np.isfinite(r)]
                    counts=[int(m[k][take&(y==j)].sum()) for k in (g,t) for j in (0,1)]
                    rows.append([gate,mode,fold,g,t,*[int(sum(take&(y==j))) for j in (0,1)],*counts,
                         *clean([*eff,gap,a,b]),len(r),*clean([min(r,default=np.nan),max(r,default=np.nan),*adversary])])
    st.e.save('repair_ratio','gate mode stage_set numerator denominator n_ref n_loss num_ref num_loss den_ref den_loss eff_ref eff_loss imbalance ratio equal_cell omissions omit_low omit_high remove_high_ref_num_loss_den remove_high_ref_den_loss_num',rows)
if __name__=='__main__':
    normal(Path(sys.argv[2]),Path(sys.argv[3]))
    audit(Path(sys.argv[1]))
