"""One module out, equal-litter and equal-age controls for cross-litter profile similarities."""
from recognition import *
def process(d):
    rows=[];rq=[];invest=[]
    for mode,c in product(('guide','state','coarse','strict'),('I','PV','E')):
        n,w,blocks=matrix(d,mode,c);idx=[list(n).index(g) for g in refs]
        blocks=blocks[idx];mat=splits()
        shift=w[idx]
        for rule in ('mass','litter'):
            b=np.einsum('ml,flhr->fmhr',mat,blocks/(np.maximum(1,shift)[:,:,None,None] if rule=='litter' else 1))
            for label,p,q in [('NT',1,1),('ST',2,2),('NT_ST',1,2),('ST_NT',2,1)]:
                x,y=transform(b[0],p),transform(b[:,::-1],q)
                for k,what in enumerate(['full',*readouts]):
                    keep=np.arange(len(readouts))!=k-1
                    score=(norm(x[:,keep])*norm(y[:,:,keep])).sum(axis=-1)
                    med=np.median(score,axis=1)
                    a=refs.index('Atp6v0c')
                    rows.append([mode,c,rule,label,what,med[a],np.sum(score[a]>0),1+np.sum(med[1:]>med[a]),med[0],refs[1+np.argmax(med[1:])]])
                if rule=='mass' and mode=='guide'and label in ('NT_ST','ST_NT'):
                    z=norm(x)*norm(y[a])
                    for j,what in enumerate(readouts):
                        rq.append([c,label,what,np.mean(x[:,j]),np.mean(y[a,:,j]),np.mean(z[:,j]),np.median(z[:,j]),np.sum(z[:,j]>0)])
                if rule=='mass' and label=='NT_ST':
                    for bkey,s in zip([refs[0],refs[a]],[0,a]):
                        for lit,v in enumerate(blocks[s]):
                            for j,what in enumerate(readouts):
                                invest.append([mode,c,bkey,lit,shift[s,lit],what,*v[:,j]])
    write('leverage','mode site rule refs omitted med pos rank self leading',rows)
    write('leverage_members','site refs term Wdiff Adiff mean_contrib median_contrib pos',rq)
    write('leverage_units','mode site guide litter_index weight term assigned_sum NT_sum ST_sum',invest)
if __name__=='__main__':process(Path(sys.argv[1]))
