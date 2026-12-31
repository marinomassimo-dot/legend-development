"""Public mouse deletion and P47T expression contrasts. Run from root with cycle 385 and 178 inputs. OUT."""
from synapsin385 import *
from variant178 import counts, REGIONS,labels
interest='C3 C3AR1 TREM2 GABBR1 GABBR2 CD33 C1QA C1QB C1QC AXL MERTK GRN CSF1R C4B AIF1 ITGAM CD68 P2RY12 GFAP SLC32A1 SLC17A7 GAD1 GAD2 PVALB SST SYP'.split()
panels={'resident':'P2RY12 TMEM119 CX3CR1 HEXB','myeloid':'ITGAM AIF1 TYROBP CSF1R','reactive':'CLEC7A APOE LPL CST7','astro':'ALDH1L1 SLC1A3 AQP4 SOX9','neuronal':'SNAP25 SYT1 SYN1 RBFOX3','inhib':'LHX6 ERBB4 GAD1 GAD2','phagocyte':'C1QA C1QB C1QC CD68'}
allgenes=set(interest+' '.join(panels.values()).split())
def analyze(study,scale,x,c,sex=None):
    rows=[]
    for g in interest:
        if g not in x:continue
        z=x[g]
        for tag,p in [('unscaled',''),*panels.items()]:
            if tag=='unscaled':
                den=np.ones(len(c)); valid=1
            else:
                keys=[i for i in p.split()if i!=g]
                if not all(i in x for i in keys):continue
                xx=np.stack([x[i]for i in keys])
                valid=(xx>0).all()
                den=np.exp(np.log(xx).mean(0)) if valid else np.zeros(len(c))
            if sex is None:
                grps=[np.ones(len(c),bool)]
            else:grps=[sex,~sex]
            def eff(keep):
                if not all((keep&u&c).any()and(keep&u&~c).any()for u in grps):return np.nan
                if not (den[keep]>0).all() or not (z[keep]>0).all():return np.nan
                y=np.zeros(len(c));y[keep]=np.log(z[keep]/den[keep])
                return np.exp(np.mean([y[u&~c&keep].mean()-y[u&c&keep].mean()for u in grps]))
            fold=eff(np.ones(len(c),bool));omit=np.array([eff(np.arange(len(c))!=j)for j in range(len(c))])
            keep=omit[np.isfinite(omit)]
            rows.append([study,scale,g,tag,sum(c),sum(~c),np.mean(z[c]),np.mean(z[~c]),np.min(z[c]),np.max(z[c]),np.min(z[~c]),np.max(z[~c]),fold,len(keep),min(keep)if len(keep)else np.nan,max(keep)if len(keep)else np.nan])
    return rows
def run(out):
    rows=[];missing=[]
    for study,c,data in design(pinned()[1],allgenes):
        for p in ('coding','all'):
            x={}
            for g in sorted(allgenes):
                nums=[v for gene,k,l,v in data.values()if gene==g and(p=='all'or k=='protein_coding')]
                if not nums:missing.append((study,p,g));continue
                x[g]=sum(nums)
            rows.extend(analyze(study,p,x,c))
    names,x=counts()
    for r in REGIONS:
        ix=np.array([s.startswith(r+'_')for s in names]);m,sex,w,o=labels(np.array(names)[ix])
        local={k:v[ix]for k,v in x.items()if k in allgenes}
        missing.extend((r,'deposited',g)for g in sorted(allgenes-set(local)))
        rows.extend(analyze(r,'deposited',local,~m,sex))
    dump(out/'immune388.tsv','source scale gene denom controls losses ctrl_mean loss_mean ctrl_min ctrl_max loss_min loss_max fold valid_omissions low high',rows)
    dump(out/'absent388.tsv','source scale missing',missing)
if __name__=='__main__':run(Path(sys.argv[1]))
