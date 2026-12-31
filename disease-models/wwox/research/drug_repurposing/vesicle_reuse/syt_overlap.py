"""Decompose P17 sparse signal by overlapping gates and shared state support."""
from adaptor import root,sys,Path,band,save,np
from paired_summary import read
sys.path.insert(0,str(root.parent/'vesicle_loading'))
import nuclear_balance as nb
def run(path):
    a=np.load(path/'nuclear.npz')
    z,d,names,arm=(a[k]for k in ('z','d','names','arm'));names=list(names)
    idx=lambda s:[names.index(g) for g in s.upper().split()]
    def pos(s):return (z[idx(s)]>0).sum(0)>=2
    keep=(d>=500)&~np.any([pos(u) for k,u in nb.groups.items()if k!='inh'],axis=0)
    i,j=pos('GAD1 GAD2'),pos(nb.DLX)
    out=[]
    for group,use in zip(('GAD','DLX','both','GADonly','DLXonly','union'),(i,j,i&j,i&~j,j&~i,i|j)):
        u=np.flatnonzero(use&keep)
        dep=band(d[u],6)
        mat=band(z[idx('SYN1 SNAP25 SYT1 STXBP1')][:,u].sum(0)/d[u],3)
        subtype=z[idx('LHX6 SST VIP')][:,u]>0
        for mode,code in [('all',[dep*0]),('state',[dep,*subtype]),('Tight',[dep,*subtype,mat])]:
            key=np.unique(np.stack(code,1),axis=0,return_inverse=True)[1].ravel()
            n=np.array([np.bincount(key[arm[u]==v],minlength=max(key)+1)for v in [0,1]])
            wm=n.min(0)
            for gene in ['SYT3','SYT7','SYT2','SYT1']:
                r=dict(group=group,mode=mode,gene=gene,mass=wm.sum())
                for v in [0,1]:
                    mask=(arm[u]==v)&(wm[key]>0)
                    t=u[mask];m=key[mask];y=z[idx(gene)[0],t];w=wm[m]/n[v,m]
                    cpm=(1e6*y/d[t])*w
                    est=cpm.sum()/w.sum() if len(w) else None
                    for k,h in dict(retained=len(t),detected=sum(y>0),umi=sum(y),mean=est,maxshare=cpm.max()/cpm.sum()if sum(y) else None).items():r[k+str(v)]=h
                r['ratio']=r['mean1']/r['mean0']if r['mean0']else None
                if group in ('GAD','DLX'):
                    ref=next(k for k in read('p17.tsv')if k['site']==group and k['floor']=='500' and k['mode']==mode and k['gene'].upper()==gene)
                    if ref['ratio']!='NA':assert np.isclose(float(ref['ratio']),r['ratio'])
                out.append(r)
    save('syt_overlap.tsv',out)
run(Path(sys.argv[1]))
