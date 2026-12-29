"""Descriptive control-only matching with unused control halves for evaluation."""
import sys,gzip
from scipy.io import mmread
from cross import Path,np,P,csv
from extract import line,probes,flags,stages,Counter
from nuclei import f,data,F
arms=f.st.prepare(F)
z,w=data(arms,'full')
v=w['s1.0.0']
assert list((v>0).sum(axis=1))==[195,168]
pool=[]
for k,arm in zip(('ctrl','ko'),arms):
    def op(e):return gzip.open(Path(sys.argv[1])/'geo/GSE158684'/('GSE158684_'+k+'_filtered_'+e+'.gz'))
    labels=[s.decode().strip().split('\t')[1] for s in op('features.tsv')]
    if pool:assert labels==genes
    genes=labels
    raw=mmread(op('matrix.mtx')).T.tocsr()
    sel,_=f.gate(*arm,'astro','full')
    if not pool:
        non=np.asarray(raw[~sel].sum(axis=0)).ravel()
        non[genes.index('Ttr')]=0
    pool.append(raw[sel])
hist=Counter(genes)
exclude=set(probes+line+' '.join(flags).split()+stages+'Ttr Serpina3n C3 Lcn2'.split())
allowed=np.array([hist[g]==1 and g not in exclude for g in genes])
i,j=genes.index('Atp1a2'),genes.index('Atp1b2')
control,loss=pool
p=v[0,:control.shape[0]]
q=v[1,control.shape[0]:]
ix=np.where(p>0)[0]
K=q@loss
C=p@control
assert abs((K[i]/K[j])/(C[i]/C[j])-.510)<.002
rng=np.random.default_rng(202612291)
det=control.sign()
rows=[]
for r in range(1024):
    train=rng.choice(ix,len(ix)//2,replace=False)
    pp=np.zeros_like(p);pp[train]=p[train]
    train_sum=pp@control
    train_sum[genes.index('Ttr')]=0
    hit=(pp@det)/pp.sum()
    I=train_sum/train_sum.sum()
    # Remaining control astrocytes are never used in choosing peers.
    den=(train_sum+non)/(train_sum.sum()+non.sum())
    rel=np.divide(I,den,where=den>0,out=np.zeros_like(I))
    test=np.maximum(0,(p-pp)@control)
    ratio=(K[i]/K[j])/(test[i]/test[j])
    for enriched in (0,1):
        def match(a):
            support=allowed&(I>=I[a]/2)&(I<=2*I[a])&(abs(hit-hit[a])<=.15)
            if enriched:support&=(rel>=rel[a]/2)&(rel<=2*rel[a])
            return np.flatnonzero(support)
        ii,jj=match(i),match(j)
        valid=(ii[:,None]!=jj[None,:])&(test[ii,None]>0)&(K[jj][None,:]>0)&(test[jj][None,:]>0)
        below=(K[ii,None]*test[jj][None,:]<=ratio*test[ii,None]*K[jj][None,:])
        n=valid.sum()
        tail=(below&valid).sum()/n if n else np.nan
        rows.append([r,enriched,round(ratio,5),len(ii),len(jj),n,round(tail,5),int(n>0 and min(len(ii),len(jj))>=5 and tail<=.1)])
with (P/'background.tsv').open('w') as stream:
    writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
    writer.writerow('draw enrichment ratio n_alpha_peers n_beta_peers eligible_pairs fraction_at_or_below success'.split())
    writer.writerows(rows)
for tag in (0,1):
    m=np.array(rows)[tag::2]
    print(tag,np.nanmedian(m,axis=0),m[:,-1].sum(),(np.min(m[:,3:5],axis=1)>=5).sum())
print('both',int(np.prod(np.array(rows)[:,-1].reshape(-1,2),axis=1).sum()))
