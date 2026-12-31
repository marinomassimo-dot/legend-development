"""Litter split scoring on the disjoint set. Keep earlier 16 targets fixed."""
from holdout import config,network
from recognition import *
import contextlib,os,tempfile
def run(d):
    config();dest=Path.cwd()
    with tempfile.TemporaryDirectory(dir=d)as scratch,contextlib.chdir(scratch):
        work(d/'second')
        for f in Path('.').glob('recognition*.tsv'):
            f.replace(dest/('holdout_'+f.name))
    sums=[]
    for mode,c in product(('guide','state','coarse','strict'),('I','PV','E')):
        n,w,blocks=matrix(d/'second',mode,c)
        idx=[list(n).index(g) for g in refs]
        b=np.einsum('ml,flhr->fmhr',splits(),blocks[idx])
        for name,keep in [('all',slice(0,20)),('pump',slice(0,3)),('synapse',slice(3,13)),('energy',slice(13,20)),('no_pump',slice(3,20))]:
            for label,p,q in [('NT_ST',1,2),('ST_NT',2,1)]:
                x,y=norm(transform(b[0],p)[:,keep]),norm(transform(b[:,::-1],q)[:,:,keep])
                val=np.median((x*y).sum(-1),axis=1)
                i=refs.index('Atp6v0c')
                sums.append([mode,c,name,label,val[i],1+sum(val[1:]>val[i]),refs[1+np.argmax(val[1:])],max(val[1:]),val[0]])
    write('holdout_groups','mode site panel refs Atp6v0c rank leading med self',sums)
if __name__=='__main__':run(Path(sys.argv[1]))
