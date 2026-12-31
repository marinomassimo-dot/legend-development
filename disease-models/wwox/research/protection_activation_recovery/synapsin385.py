"""Mouse Ensembl release 92, GSE158681/GSE158682, pinned in redox_lipid_recovery_20261225.
Run with OUTPUT from a working directory containing the pinned files/. No offsets."""
from branch276 import design,pinned,np,gzip,Path,sys,re
from work373 import dump
focus='SYN1 SYN2 SYN3 UNC13A UNC13B STXBP1 STXBP2 SNAP25 STX1A SYP'.split()
ref={'vesicle':'SNAP25 STX1A SYP SV2A VAMP2','GABA':'GAD1 GAD2 SLC32A1','neural':'TUBB3 MAP2 RBFOX3','excit':'SLC17A7 CAMK2A','immature':'DCX SOX11','PV':'PVALB SYT2 KCNC1'}
genes=set(focus+' '.join(ref.values()).split())
def summary(y,c):
    if min(y)<=0:return ['NA']*3
    def gm(sel):
        return np.exp(np.mean(np.log(y[sel&~c]))-np.mean(np.log(y[sel&c])))
    v=[gm(np.arange(len(y))!=i)for i in range(len(y))]
    return [gm(c|~c),min(v),max(v)]
def calc(out):
    t=[];r=[];f=[]
    for study,c,data in design(pinned()[1],genes):
        ids={g:[k for k,(m,b,l,y)in data.items() if m==g and b=='protein_coding']for g in genes}
        assert all(ids.values())
        count={g:sum(data[k][3]for k in ks)for g,ks in ids.items()}
        for g in focus:
            q=count[g]
            major=max(ids[g],key=lambda k:data[k][3][c].mean())
            for k in sorted(ids[g]):
                y=data[k][3]
                t.append([study,g,k,int(k==major),y[c].mean(),y[~c].mean(),*summary(y,c),np.mean(y[c]/q[c]),np.mean(y[~c]/q[~c])])
            for label,y in [('coding',q),('reference_form',data[major][3]),('all',sum(w for m,b,l,w in data.values() if m==g))]:
                for tag,n in [('raw',''),*ref.items()]:
                    use=[u for u in n.split()if u!=g]
                    d=np.exp(np.mean(np.log([count[u]for u in use]),axis=0)) if use else np.ones(len(c))
                    assert np.all(d>0)
                    r.append([study,g,label,tag,sum(c),sum(~c),*summary(y/d,c)])
            if g in ('SYN2','SYN3','STXBP1','UNC13A'):
                for base in ('SYN1','SYN2','STXBP1','STXBP2','UNC13A','UNC13B'):
                    if base!=g:f.append([study,g,base,*summary(q/count[base],c)])
    dump(out/'forms385.tsv','study gene form control_major ctrl_mean loss_mean ratio omit_min omit_max fraction_ctrl fraction_loss',t)
    dump(out/'references385.tsv','study gene class reference n_ctrl n_loss ratio omit_min omit_max',r)
    dump(out/'contrasts385.tsv','study gene reference ratio omit_min omit_max',f)
if __name__=='__main__':calc(Path(sys.argv[1]))
