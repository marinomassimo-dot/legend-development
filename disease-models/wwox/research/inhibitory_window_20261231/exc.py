"""Exploratory within-pool sensitivity for relative expression. No bootstrap animal claim."""
from bulk import save
from pathlib import Path
import numpy as np,sys
def run(folder,out,cache=None):
    if cache:
        d=np.load(cache)
        i={g:k for k,g in enumerate(d['genes'])}
        a=d['counts']
        ko=d['ko']
    else:
        from inputs import nu
        _,i,a,ko,_=nu.read(folder)
    assert a.shape==(31017,6102) and ko.sum()==2920 and a.sum()==35140164
    gene=lambda g:a[i[g]]
    h=lambda s:sum((gene(g)>0).astype(int) for g in s.split())
    n=a.sum(axis=0)
    dep=np.floor(2*np.log2(n)).astype(int)
    age=(h('DCX SOX11')>0)+2*h('CALB1')
    pos=['SLC17A7','CAMK2A','SATB2','NEUROD6']
    exc=h(' '.join(pos))
    pattern=sum(2**j*h(g) for j,g in enumerate(pos))
    inh=h('GAD1 GAD2 SLC32A1')
    strict=h('AQP4 ALDH1L1 PLP1 MOG PTPRC')
    dg=h('PROX1 C1QL2')>0
    ca=h('WFS1 PCP4 GRIK4 AMIGO2')>0
    group=dg.astype(int)+2*ca
    cut=(exc>=2)&(inh==0)
    cap={'base':cut,'three':cut&(exc>=3),'pair':cut&(h('SLC17A7 CAMK2A')==2),'clean':cut&(strict==0),'dg_only':cut&(group==1),'ca_only':cut&(group==2),'both':cut&(group==3),'neither':cut&(group==0)}
    genes='DOC2A DOC2B SYT7 SYT1 CPLX1 CPLX2 SNAP25 SYP SV2A SYN1 CAMK2A GRIA1'.split()
    output=[];rank=[]
    for typ,mask in cap.items():
        for rule,key in [('raw',0*dep),('age',4*dep+age),('mix',16*dep+4*age+group),('exact',256*dep+64*age+16*group+pattern)]:
            if typ not in ('base','three','pair','clean')and rule not in ('raw','age'):continue
            cnt=np.array([np.bincount(key[mask&(ko==v)],minlength=key.max()+1)for v in [0,1]])
            mass=cnt.min(axis=0)
            W=np.array([m.astype(float) if rule=='raw'else m*mass[key]/np.maximum(c[key],1) for m,c in zip([mask&~ko,mask&ko],cnt)])
            if np.min(W.sum(1))==0:continue
            def safe(x,y):return np.divide(x,y,out=np.full(np.broadcast_shapes(np.shape(x),np.shape(y)),np.nan),where=y>0)
            def value(t):
                return np.round(t,6) if np.isfinite(t)else '-'
            depth=W@n
            for g in genes:
                z=gene(g);q=W@z
                raw=[int(z[mask&(ko==v)].sum())for v in [0,1]]
                p=W@(z>0)
                cpm=q/depth*1e6
                det=p/W.sum(1)
                rate=safe(q,p)
                output.append([typ,rule,g,*np.sum(W>0,1),*np.round(W.sum(1),5),*raw,*map(value,[*q,*cpm,safe(cpm[1],cpm[0]),*det,*rate])])
            if typ=='base'and rule in ('mix','exact'):
                y=np.zeros((len(i),2))
                for j in range(0,len(i),512):y[j:j+512]=a[j:j+512]@W.T
                fold=safe(y[:,1]/depth[1],y[:,0]/depth[0])
                # Control pool only for matching by count and prevalence. No independence implied.
                for g in ['DOC2A','DOC2B','SYT7']:
                    x=i[g];det=np.zeros(len(i))
                    for j in range(0,len(i),512):det[j:j+512]=(a[j:j+512]>0)@W[0]
                    for tol in (1.15,1.3,1.6):
                        m=(y[:,0]>=y[x,0]/tol)&(y[:,0]<=y[x,0]*tol)&(det>=det[x]/tol)&(det<=det[x]*tol)
                        m[x]=False
                        rank.append([typ,rule,g,tol,int(m.sum()),int((fold[m]<=fold[x]).sum()),int((fold[m]>=fold[x]).sum()),value(fold[x]),*[value(z) for z in np.percentile(fold[m],[10,50,90])]])
    save(out/'exc.tsv','gate rule gene supported_ctrl supported_ko weight_ctrl weight_ko raw_ctrl raw_ko weighted_ctrl weighted_ko cpm_ctrl cpm_ko ratio pos_ctrl pos_ko per_ctrl per_ko',output)
    save(out/'excrank.tsv','gate rule gene factor other_genes at_most at_least ratio q10 median q90',rank)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
