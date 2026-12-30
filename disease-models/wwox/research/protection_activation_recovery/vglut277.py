"""Measure the marker that breaks common support and test its observability in nuclei.
python3 vglut277.py OUTPUT. Public P47T repeated tags and P17 neuronal-loss nuclei.
"""
from repeated216 import counts, REGIONS, tagsets, design, test
from nucleus276 import load,Path,sys,np
from interaction249 import dump
def run(out):
    names,data=counts();tags,shared=tagsets(names)
    a='SLC17A6'; b='SLC17A7'
    rows=[]
    for group,participants,reg in [('forebrain',tags,REGIONS[:3]),('complete',shared,REGIONS)]:
        k=design(names,participants,reg)
        for g in (a,b,'SLC4A8','SLC4A10'):
            for ref in [b if g!=b else a,'SYN1 SNAP25 SYT1 MAP2','DCX SOX11','GAD1 GAD2 SLC32A1']:
                m=np.stack([data[t][k]for t in (g+' '+ref).split()])
                assert np.min(m)>0
                x=np.log2(m);v=x[0]-x[1:].mean(0)
                for region,y in zip([*reg,'tag_average'],[*v,v.mean(0)]):
                    rows.append([group,len(participants),region,g,ref.replace(' ','-'),*test(y,participants)])
    dump(out/'vglut277.tsv','group n region marker ref ratio min_loo max_loo male female equal_sex extreme restricted_labels',rows)
    want,z,d,ko,markers,unique,state=load([a,b,'SLC4A8','SLC4A10'])
    res=[]
    for label,sel in [('all',d>0),('min500',d>=500)]+[(tag,(d>=500)&unique&(m.sum(1)>=2))for tag,m in markers.items()]:
        for grp,u in [('ctrl',~ko),('ko',ko)]:
            v=z[sel&u,:4]
            res.append([label,grp,len(v),*(v>0).sum(0),*v.sum(0)])
            res[-1].extend(((v[:,0]>0)&(v[:,j]>0)).sum()for j in range(1,4))
    dump(out/'detect277.tsv','gate group n v2_pos v1_pos a8_pos a10_pos v2_umi v1_umi a8_umi a10_umi v2_v1 v2_a8 v2_a10',res)
if __name__=='__main__':run(Path(sys.argv[1]))

def matched(out):
    want,z,d,ko,markers,unique,state=load(['SLC17A6','SLC17A7'])
    m=markers['exc']; assert m.shape[1]==4
    clean=np.sum([a.sum(1)>=2 for k,a in markers.items() if k!='exc'],axis=0)==0
    # Compare class definitions with and without Slc17a7 for selection.
    y=z[:,:2]
    rows=[]
    for req7 in (False,True):
        mat=m if req7 else np.delete(m,0,axis=1)
        if not req7:assert np.array_equal(m[:,0],y[:,1]>0)
        sel=(d>=500)&clean&(mat.sum(1)>=2)
        for nb in (5,10):
            b=np.searchsorted(np.quantile(d[sel],np.arange(1,nb)/nb),d,side='right')
            for g,h in [('depth',b),('pattern',16*b+mat@(2**np.arange(mat.shape[1])))]:
                both=h*32+state@(2**np.arange(5))
                for use in (False,True):
                    f=both if use else h
                    i=[np.flatnonzero(sel&t)for t in (~ko,ko)]
                    n=[np.bincount(f[r],minlength=max(f)+1)for r in i]
                    c=np.minimum(*n)
                    stats=[]
                    for ix,num in zip(i,n):
                        w=c[f[ix]]/num[f[ix]]/c.sum()
                        v=y[ix]
                        stats.append([*(w@(v/d[ix,None])*1e6),*(w@(v>0)),*v[w>0].sum(0)])
                    a,u=stats
                    rows.append([int(req7),nb,g,int(use),c.sum(),*a,*u,u[0]/a[0],u[1]/a[1],(u[0]/u[1])/(a[0]/a[1])])
    dump(out/'matchex277.tsv','gate_uses_v1 bins extra state overlap cv2 cv1 cdet2 cdet1 cu2 cu1 kv2 kv1 kdet2 kdet1 ku2 ku1 v2 v1 double',rows)
if __name__=='__main__':matched(Path(sys.argv[1]))
