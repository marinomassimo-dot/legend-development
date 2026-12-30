"""Public cross-model sensitivity using published matrices. No inferential resampling."""
from region import tab,Path,sys,np,panel
from other_models import build
def compare(x,c,k):
    if min(x[c+k])<=0:return [None]*3
    y=np.log2(x,where=x>0,out=np.full_like(x,np.nan))
    f=lambda i:2.**(y[[j for j in k if j!=i]].mean()-y[[j for j in c if j!=i]].mean())
    diffs=[f(i) for i in c+k if min(len(c),len(k))>=2]
    return [f(-1),min(diffs,default=None),max(diffs,default=None)]
def main(root,p47,out):
    summary=[];checks=[]
    for acc,group,unit,d,c,k in build(root,p47):
        if min(len(c),len(k))<2:continue
        for g in panel:
            raw=d.get(g)
            if raw is None:continue
            summary.append([acc,group,unit,g,len(c),len(k),sum(raw[c]>0),sum(raw[k]>0),raw[c].mean(),raw[k].mean(),*compare(raw,c,k)])
        for first,second in [('SLC4A10','SLC4A8'),('SLC4A10','SLC4A7'),('SLC4A10','SLC4A4'),
                     ('KCNQ2','HCN2'),('KCNQ2','KCNQ3'),('ADORA1','ADK'),('SLC6A8','SLC16A7'),
                     ('CKMT1','MPC1'),('SLC16A7','MPC1')]+[(a,'SYN1 SNAP25 SYT1') for a in panel]:
            if any(g not in d for g in [first]+second.split()):continue
            ref=np.array([d[g] for g in second.split()])
            if np.min(ref[:,c+k])<=0:continue
            ratio=np.zeros_like(d[first])
            ratio[c+k]=d[first][c+k]/np.exp(np.log(ref[:,c+k]).mean(0))
            checks.append([acc,group,first,second.replace(' ','+'),len(c),len(k),*compare(ratio,c,k)])
    for data in [summary,checks]:
        for row in data:
            for j,v in enumerate(row):
                if v is None:row[j]='NA'
    tab(out/'models.tsv','GSE class unit gene n_C n_K positive_C positive_K mean_C mean_K geometric_fold omit_min omit_max',summary)
    tab(out/'ratios.tsv','GSE class numerator reference n_C n_K geometric_fold omit_min omit_max',checks)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
