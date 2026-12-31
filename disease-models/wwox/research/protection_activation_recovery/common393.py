"""Public UCSC mosaic. Same inputs as cycle 391 plus features in common393.sha256."""
import couple391 as c
from couple391 import core,Path,sys,json,np,support,dump,hashlib
c.PANEL='Slc6a1 Slc6a11 Slc32a1 Gad2 Gad1 Syt2 Kcnb1 Kcnb2 Vapa Vapb'.split()
def main(cache,out):
    assert c.acquire(cache)==Path(__file__).with_suffix('.sha256').read_text()
    old=core.statecell.inputs
    try:
        core.statecell.inputs=lambda p:c.PANEL
        gs,targets,arms,depth,x,source,litter,cat,ctx,hip,exc,inh,pv,th,nn=core.statecell.load_arms(cache)
    finally:core.statecell.inputs=old
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    astro=cat[:,3]==[z for z,n in fields['predicted_subclass']['valCounts']].index('319 Astro-TE NN')
    present=(x[:,0]>0)&(x[:,7]>0)
    scores=[];touch=[]
    for group,mask in [('PV',ctx&pv),('otherI',ctx&inh&~pv),('astro',ctx&astro),('excitatory',ctx&exc),('hipI',hip&inh)]:
        for b in [5,10,1]:
            strata=support(mask,cat,arms,depth,b)
            if not strata:continue
            u=np.array([min(map(len,q))for q in strata],float)
            lit=np.array([litter[q[0][0]]for q in strata])
            src=np.array([source[q[0][0]]for q in strata])
            rates=[];counts=[];joint=[]
            for arm in [0,1,2]:
                vs=[q[arm]for q in strata]
                idx=np.concatenate(vs)
                rates.append(np.stack([np.mean(x[ii]/depth[ii,None],axis=0)*1e6 for ii in vs]))
                counts.append(x[idx].sum(0))
                seen=np.stack([[(x[y,0]>0).mean(),(x[y,7]>0).mean(),present[y].mean(),(present[y]&(x[y,3]>0)).mean()]for y in vs])
                touch.append([group,b,targets[arm],len(idx),len(set(src)),len(set(lit)),int(u.sum()),present[idx].sum(),*np.average(seen,axis=0,weights=u),np.average(seen[:,0]*seen[:,1],weights=u)])
            rates=np.stack(rates)
            groups=[np.ones(len(lit),bool)]+[lit!=i for i in sorted(set(lit))]
            means=np.stack([np.average(rates[:,m],axis=1,weights=u[m])for m in groups if m.any()])
            for arm in [1,2]:
                for j,k in enumerate(gs):
                    for den in ([None,2,3]if j in [0,7]else[None]):
                        r=means[:,:,[j,den] if den is not None else[j]]
                        with np.errstate(divide='ignore',invalid='ignore'):
                            d=r[:,0]/r[:,arm]
                            ratio=d[:,0]/d[:,1] if den is not None else d[:,0]
                        loss=ratio[1:];loss=loss[np.isfinite(loss)&(loss>0)]
                        scores.append([group,b,targets[arm],k,gs[den]if den is not None else'none',int(u.sum()),counts[0][j],counts[arm][j],means[0,0,j],means[0,arm,j],ratio[0] if np.isfinite(ratio[0]) else 'NA',len(loss),min(loss,default='NA'),max(loss,default='NA')])
    dump(out/'common393.tsv','class bins control gene reference support count_w count_c cpm_w cpm_c relative n_omit low high',scores)
    dump(out/'touch393.tsv','class bins group cells animals litters support positive_both slc6a1 kcnb2 both with_gad2 expected_independent',touch)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
