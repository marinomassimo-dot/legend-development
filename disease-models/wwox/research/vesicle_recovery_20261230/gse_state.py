"""Public GSE158684 pooled P17 nuclei. No independent units within arms.
Does the selected shift also occur in other cell classes and in similar transcripts?"""
from inputs import np,sys,Path
from region import nu
from compare_guides import writer
from balance import pairs,build
def extra(a,idx,ko):
    u=a.sum(0)
    def hits(L):return (a[[idx[g] for g in L.split()]]>0).sum(axis=0)
    mb=hits('DLX1 DLX2 DLX5 DLX6 ERBB4 LHX6 ARX SOX6')
    neur=hits('SNAP25 RBFOX3 SYT1 STMN2')>=2
    ne=hits('SLC17A7 SLC17A6')==0
    base=(mb>=2)&ne&neur
    st=sum((a[idx[g]]>0).astype(int)*2**j for j,g in enumerate('PVALB SST VIP RELN'.split()))
    stage=(hits('DCX SOX11')>0).astype(int)+2*(a[idx['CALB1']]>0).astype(int)
    for name,pick,c in [
       ('I_free',base,0),('I_neuron',base,stage),('I_full',base,st*4+stage),
       ('I_early',base&(stage%2==1),st),('I_other',base&(stage%2==0),st),
       ('I_MGE',base&(hits('LHX6 SOX6')>=1),stage),
       ('I_DLX',base&(hits('DLX1 DLX2 DLX5 DLX6')>=1),stage),
       ('astro2',(hits('SLC1A3 ALDH1L1 AQP4 SOX9')>=2)&~neur,0),
       ('micro',(hits('C1QA P2RY12 CSF1R CX3CR1')>=2)&~neur,0),
       ('oligo',(hits('OLIG2 SOX10 PLP1 MBP')>=2)&~neur,0)]:
        code=np.floor(np.log2(u)*3).astype(int)*64+c
        n=np.stack([np.bincount(code[pick&mask],minlength=code.max()+1) for mask in [~ko,ko]])
        w=n.min(0)[code]/np.maximum(1,n[ko.astype(int),code])*pick
        if w.sum()>0:yield name,pick,code,w,u
if __name__=='__main__':
    genes,idx,a,ko,count=nu.read(Path(sys.argv[1]))
    assert a.shape==(31017,6102) and ko.sum()==2920
    keywords=sorted(set(g for y in pairs for t in y for g in t.split())|{'WWOX','ATP6V0C','GAD1','GAD2','NMNAT2'})
    assert all(count[g]==1 for g in keywords)
    w=writer('state','group kept_C kept_K weight_C weight_K marker UMI_C UMI_K CPM_C CPM_K ratio detection positive')
    c=writer('contrast','group numerator denominator ratio')
    cal=writer('coverage','group marker fold nearer at_or_below low median high')
    for s,pick,code,wt,u in [*nu.selections(a,idx,ko),*extra(a,idx,ko)]:
        W=np.stack([wt*(~ko),wt*ko])
        if min(W.sum(1))<=0:continue
        obs=(W>0)
        base=[s,*obs.sum(1),*np.round(W.sum(1),3)]
        f=W/W.sum(1)[:,None]
        # Two coverage variables for an empirical control on a similar scale.
        def calc(L):
            raw=a[L]
            return (raw@(f/u).T)*1e6,(raw>0)@f.T
        whole=s in ['I_free','I_full','E_state','astro2','oligo','total']
        if whole:
            cn,det=map(np.vstack,zip(*(calc(slice(k,k+256)) for k in range(0,len(a),256))))
        else:
            cn,det=calc([idx[g] for g in keywords])
        v={}
        for j,g in enumerate(keywords):
            ind=idx[g] if whole else j
            v[g]=cn[ind]
            x,y=cn[ind]
            p,q=det[ind]
            if min(x,y,p,q)>0:
                vals=list(np.round([y/x,q/p,(y/x)/(q/p)],6))
                if whole:
                    pool=(cn[:,0]>0)&(det[:,0]>0)&(np.arange(len(a))!=ind)
                    cand=np.flatnonzero(pool)
                    dist=np.log2(cn[cand,0]/x)**2+np.log2(det[cand,0]/p)**2
                    cand=cand[np.argsort(dist)[:100]]
                    r=cn[cand,1]/cn[cand,0]
                    cal([s,g,round(y/x,5),len(cand),int((r<=y/x).sum()),*np.quantile(r,[.05,.5,.95]).round(5)])
            else:vals=['NA']*3
            w([*base,g,*(obs@a[idx[g]].astype(int)),*np.round(cn[ind],5),*vals])
        for g,r,z in build(v):c([s,g,r,round(z[1]/z[0],6)])
