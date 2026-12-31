"""Public P17 pooled nuclei. Deterministic overlap only. NUC OUT."""
from local388 import *
from itertools import combinations
def run(q,out):
    gs,idx,a,ko,hist=read(q)
    def ix(s):return [idx[k]for k in s.split()]
    d=a.sum(0);pos=a[idx['C3AR1']].astype(float)
    wrong=np.max(np.stack([(a[ix(s)]>0).sum(0) for k,s in blocks.items()if k!='myeloid']),0)
    markers=blocks['myeloid'].split()
    ids=np.array(ix(blocks['myeloid']))
    rows=[]
    for n in (8,6,4):
        for subset in combinations(range(8),n):
            count=(a[ids[list(subset)]]>0).sum(0)
            for gate in (2,3):
                for mixed in (1,gate,100):
                    good=(count>=gate)&(wrong<mixed)
                    if min((good&ko).sum(),(good&~ko).sum())<1:continue
                    for bins,extra in [(1,False),(5,False),(10,True)]:
                        depth=np.searchsorted(np.quantile(d[good],np.arange(1,bins)/bins),d)
                        code=depth+bins*count if extra else depth
                        ux=[code[good&(ko==v)]for v in [0,1]]
                        counts=np.stack([np.bincount(j,minlength=bins*9)for j in ux])
                        support=np.min(counts,0)
                        stat=[]
                        for i,j in enumerate(ux):
                            sel=good&(ko==i)
                            w=support[j]/counts[i,j]
                            z=pos[sel];u=d[sel]
                            stat.extend([len(z),sum(z),sum(z[w>0]),(w@(z/u))*1e6/sum(w)if w.sum()else np.nan,w@z*1e6/(w@u) if w.sum()else np.nan])
                        rows.append([n,'_'.join(markers[i]for i in subset),gate,mixed,bins,int(extra),support.sum(),*stat])
    dump(out/'depth389.tsv','n panel required exclude_at bins equal_detections overlap n_ctrl count_ctrl used_ctrl cpm_ctrl pooled_ctrl n_ko count_ko used_ko cpm_ko pooled_ko',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
