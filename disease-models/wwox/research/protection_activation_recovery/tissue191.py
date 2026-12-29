"""Cross-development markers across public Wwox mouse models and organoids.
From repo root: python3 path/to/tissue191.py OUT. No offsets.
"""
from variant178 import counts,labels,sys,Path,np,save
from tissue176 import readtissue
import itertools
panel="Wwox Ank1 Ank2 Ank3 Sptb Sptbn1 Sptbn4 Nrcam Cntn1 Cntnap1 Nfasc Kcnc1 Kcnc2 Kcna1 Kcna2 Kcnab1 Kcnab2 Scn1a Scn8a Cacna1g Pvalb Gad1 Gad2 Sst Acan Hapln1 Bcan Tnr Hba-a1 Hbb-bs Gypa Slc4a1 Kcnc3 Kcnc4 Slc32a1 Syt2 Syt1 Kcnj11 Kcnj6 Hcn2 Kcnq2 Atp1a3 Ckb Ckmt1 Snap25 Syn1 Map2".upper().split()
refs=dict(syn='SYN1 SNAP25 MAP2 SYT1',inhibitory='GAD1 GAD2 SLC32A1',pv='PVALB',other='ANK2 ANK3',net='ACAN BCAN HAPLN1 TNR',chain='ANK1 SPTB NRCAM KCNC1')
def groups():
    yield from readtissue(panel)
    names,counts0=counts()
    blank=np.zeros(len(names))
    for region in ('PFC','CTX','HPC','CB'):
        use=np.array([s.startswith(region+'_')for s in names])
        mut,sex,w,k=labels([v for v in names if v.startswith(region+'_')])
        yield 'GSE215425-'+region,'counts',{g:counts0.get(g,blank)[use] for g in panel},~mut,np.stack(list(counts0.values()))[:,use]

def ratios(out):
    rows=[]
    for study,scope,t,ctrl,mat in groups():
        n=len(ctrl)
        keep=np.arange(n)!=np.arange(-1,n)[:,None]
        size=[]
        for mask in keep:
            vals=mat[np.all(mat[:,mask]>0,axis=1)][:,mask]
            size.append(np.median(vals/np.exp(np.log(vals).mean(1))[:,None],axis=0))
        for name,genes in refs.items():
            t[name]=np.prod([t[k] for k in genes.split()],axis=0)**(1/len(genes.split()))
        for g in panel+list(refs):
            for ref in ['center','syn','inhibitory','pv','other','net','raw']:
                if g==ref:continue
                info=[study,scope,g,ref,sum(ctrl),sum(~ctrl),sum(t[g]>0),*map(lambda a:float(np.median(a)),(t[g][ctrl],t[g][~ctrl]))]
                if not np.all(t[g]>0) or (ref in t and not np.all(t[ref]>0)):
                    rows.append(info+['NA']*3);continue
                fc=[]
                for mask,s in zip(keep,size):
                    denom=s if ref=='center' else (t[ref][mask] if ref!='raw' else 1)
                    x=np.log2(t[g][mask]/denom)
                    c=ctrl[mask]
                    fc.append(2**(x[~c].mean()-x[c].mean()))
                rows.append(info+[fc[0],min(fc[1:]),max(fc[1:])])
    save(out/'tissue191.tsv','study scale gene ref controls loss positive median_ctrl median_loss ratio omit_low omit_high',rows)
if __name__=='__main__':ratios(Path(sys.argv[1]))
