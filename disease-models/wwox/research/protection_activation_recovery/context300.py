"""Public aggregate counts for SYT7 and two co-sensors. Run context300.py OUT."""
from tissue176 import readtissue,sys,Path,np
from interaction249 import dump
def run(out):
    refs={'syn':'SYN1 SNAP25 SYT1 MAP2','ves':'SV2A SYT1','gad':'GAD1 GAD2 SLC32A1',
          'fast':'SYT1','single':'SST','neu':'SNAP25','pc':'SLC17A7 CAMK2A SATB2'}
    genes=['SYT7','DOC2A','DOC2B']
    rows=[]
    for study,method,t,c,mat in readtissue(genes+' '.join(refs.values()).split()):
        positive=np.log2(mat[np.min(mat,axis=1)>0])
        base=np.median(positive-positive.mean(1,keepdims=True),axis=0)
        for tag in ['scaled',*refs]:
            if tag=='scaled':den=base
            else:
                r=np.array([t[g]for g in refs[tag].split()])
                if r.min()<=0:continue
                den=np.log2(r).mean(0)
            for gene in genes:
                if t[gene].min()<=0:continue
                a=np.log2(t[gene])-den
                f=lambda k:2**(a[k&~c].mean()-a[k&c].mean())
                d=[f(k)for k in ~np.eye(len(c),dtype=bool)]
                rows.append([study,method,gene,tag,sum(c),sum(~c),t[gene].min(),f(np.ones(len(c),bool)),min(d),max(d)])
    dump(out/'context300.tsv','panel method gene ref control loss minimum ratio low high',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
