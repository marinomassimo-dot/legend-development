"""Summarize within-trace baseline drift for the crossed-control pilot."""
from quad import *
if __name__=='__main__':
 p=next(r for j,r in selected() if r['pair_id']==114916)
 z=[]
 for m,a,b in paired(p):
    for name,y in zip(names[:4],a):
        z.append(dict(**m,route=name,early=round(mean(y,-90,-60),5),preceding=round(mean(y,-30,0),5),late=round(mean(y,410,550),5),pre_shift=round(mean(y,-30,0)-mean(y,-90,-60),5)))
 dump(Path(sys.argv[1])/'drift.tsv',z)
 print([r['pre_shift']for r in z if r['route']=='AX' and r['hold']==-55])
